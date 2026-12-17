"""KBK's necromancer spells of necro.c, but animate dead (spell_animate_dead.py):
hex, dark summons, banshee call, the minion spells, maledict corpse, decay
corpse, preserve, the golems, mummify and animate skeleton. Their rows
(target, position, slot, mana, beats, messages) are KBK const.c's."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    handler_magic,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import ActFlag, AffectFlag, ExtraFlag, OffFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living


def _helpers() -> types.ModuleType:
    return api.pack_module("kbk/lib/classes_helpers.py")


def _room(ch: Living) -> Room:
    return cast("Room", ch.in_room)  # Room: a caster stands somewhere


def _serve(mob: Npc, ch: Living) -> None:
    """KBK: char_to_room is done; add_follower(mob, ch), mob->leader = ch."""
    handler_ch.add_follower(mob, ch)
    mob.leader = ch.instance_id


# --- hex, dark summons ------------------------------------------------------------------------


@api.spell(
    "hex",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=100,
    beats=24,
    noun_damage="hex",
)
def spell_hex(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_hex 38-100: a curse that may also blind, plague and
    poison; the worse it strikes, the more of the caster's health it
    takes."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    victim = cast("Living", ctx.target)  # TAR_CHAR_OFFENSIVE: a character
    if victim.is_affected(sn):
        ch.send("They are already hexed.\n")
        return
    handler_game.act(
        "$n grins maniacally and spits out an archaic word, unleashing a hex upon $N!",
        ch,
        None,
        victim,
        merc.TO_NOTVICT,
    )
    handler_game.act(
        "$n grins maniacally and spits out an archaic word, unleashing a hex upon you!", ch, None, victim, merc.TO_VICT
    )
    handler_game.act(
        "You grin maniacally and spit out an archaic word, unleashing a hex upon $N!", ch, None, victim, merc.TO_CHAR
    )
    if handler_magic.saves_spell(level + 4, victim, merc.DAM_NEGATIVE) and game_utils.number_percent() > 35:
        handler_game.act("$n staggers for a moment, but resists the hex.", victim, None, None, merc.TO_ROOM)
        handler_game.act(
            "You stagger as the power of the hex strikes you, but manage to resist it.",
            victim,
            None,
            None,
            merc.TO_CHAR,
        )
        return
    hex_af = handler.init_affect(
        sn,
        level,
        level // 4,
        location=merc.APPLY_SAVING_SPELL,
        modifier=10,
        bitvector=AffectFlag.CURSE,
        owner=state.original_name(ch),
    )
    severity = 1
    if game_utils.number_percent() > 75:
        hex_af.bitvector |= AffectFlag.BLIND
        severity += 1
    victim.affect_add(hex_af)
    if game_utils.number_percent() > 70:
        hex_af.location, hex_af.modifier, hex_af.bitvector = merc.APPLY_STR, -5, AffectFlag.PLAGUE
        victim.affect_add(hex_af)
        severity += 1
    if game_utils.number_percent() > 66:
        hex_af.location, hex_af.modifier, hex_af.bitvector = merc.APPLY_STR, -6, AffectFlag.POISON
        victim.affect_add(hex_af)
        severity += 1
    if 1 < severity < 4:
        handler_game.act("$n sags as the hex strikes him powerfully!", victim, None, None, merc.TO_ROOM)
        handler_game.act("You slump as the hex strikes you powerfully.", victim, None, None, merc.TO_CHAR)
    if severity == 4:
        handler_game.act(
            "$n screams in utter agony as the full power of the hex strangles $s soul!",
            victim,
            None,
            None,
            merc.TO_ROOM,
        )
        handler_game.act(
            "You scream in utter agony as the full power of the hex strangles your soul!",
            victim,
            None,
            None,
            merc.TO_CHAR,
        )
    handler_game.act("You feel drained from the power of your hex.", ch, None, None, merc.TO_CHAR)
    ch.hit = int(ch.hit * ((98 - (severity * 3.0)) / 100.1))


@api.spell(
    "dark summons",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=250,
    beats=24,
    msg_off="You feel able to call your minions to you again.",
)
def spell_dark_summons(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_black_circle 102-136: one's undead and golems,
    wherever they are, come to the black circle."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = _helpers()
    ch, sn = ctx.ch, ctx.sn
    if ch.is_affected(sn):
        ch.send("You cannot summon your minions again yet.\n")
        return
    handler_game.act(
        "$n draws a black circle on the ground and falls into deep concentration.", ch, None, None, merc.TO_ROOM
    )
    handler_game.act(
        "You draw a black circle on the ground and fall into deep concentration.", ch, None, None, merc.TO_CHAR
    )
    found = False
    golems = (helpers.MOB_VNUM_L_GOLEM, helpers.MOB_VNUM_G_GOLEM)
    for pet in list(instance.characters.values()):
        if (
            pet.is_npc()
            and pet.is_affected(AffectFlag.CHARM)
            and (pet.act & ActFlag.UNDEAD or state.mob_vnum(pet) in golems)
            and helpers.is_master(pet, ch)
        ):
            fight.stop_fighting(pet, True)
            handler_game.act("$n disappears suddenly.", pet, None, None, merc.TO_ROOM)
            state.move(pet, _room(ch))
            handler_game.act("$n arrives suddenly, kneeling before $N outside the circle.", pet, None, ch, merc.TO_ROOM)
            found = True
    if not found:
        ch.send("Your summonings went unanswered.\n")
        return
    ch.affect_add(
        handler.init_affect(
            sn, ch.level, 10, owner=state.original_name(ch), msg="unable to perform the summoning ritual"
        )
    )


# --- banshee call -----------------------------------------------------------------------------


@api.spell(
    "banshee call",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=913,
    min_mana=300,
    beats=36,
    msg_off="You feel ready to summon more banshees.",
)
def spell_banshee_call(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_banshee_call 138-192: banshee spirits rise until
    five undead serve the caster."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    helpers = _helpers()
    ch = ctx.ch
    count = sum(
        1
        for check in list(instance.characters.values())
        if check.is_npc()
        and check.is_affected(AffectFlag.CHARM)
        and check.act & ActFlag.UNDEAD
        and helpers.is_master(check, ch)
    )
    if count >= 5:
        ch.send("You already control an army of banshees.\n")
        return
    if ch.is_affected("banshee call"):
        ch.send("You cannot yet summon an army of banshees.\n")
        return
    while count < 5:
        zombie = object_creator.create_mobile(instance.npc_templates[helpers.MOB_VNUM_ZOMBIE])
        z_level = game_utils.number_range(47, 49)
        zombie.level = z_level
        zombie.max_hit = game_utils.dice(z_level, 15) + z_level * 20
        zombie.hit = zombie.max_hit
        zombie.damroll += z_level * 7 // 10
        zombie.alignment = -1000
        zombie.name = "banshee spirit"
        zombie.short_descr = "a banshee spirit"
        zombie.long_descr = "A banshee spirit is standing here.\n"
        _room(ch).put(zombie)
        zombie.affected_by |= AffectFlag.CHARM
        _serve(zombie, ch)
        handler_game.act("A banshee rises from the earth before $n.", ch, None, None, merc.TO_ROOM)
        handler_game.act("A banshee rises from the earth before you.", ch, None, None, merc.TO_CHAR)
        count += 1
    ch.affect_add(handler.init_affect("banshee call", 0, 35, msg="unable to summon an army of banshees"))


# --- the minion spells ----------------------------------------------------------------------------


def _minions(ch: Living, vnums: tuple[int, ...]) -> list[Living]:
    """KBK necro.c 198-206 (each minion spell): the charmed mobs of those
    vnums in ``ch``'s group here that serve ``ch``."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = _helpers()
    return [
        gch
        for gch in state.people(_room(ch))
        if ch.is_same_group(gch)
        and gch.is_npc()
        and gch.is_affected(AffectFlag.CHARM)
        and state.mob_vnum(gch) in vnums
        and helpers.is_master(gch, ch)
    ]


def _zombies(ch: Living) -> list[Living]:
    return _minions(ch, (_helpers().MOB_VNUM_ZOMBIE,))


def _cast(name: str, level: int, ch: Living, victim: Living) -> None:
    api.pack_module("kbk/lib/magic.py").cast_spell(name, level, ch, victim, merc.TARGET_CHAR)


@api.spell(
    "minion tactics",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=1,
    min_mana=100,
    beats=17,
    msg_off="You feel less tactical.",
)
def spell_minion_tactics(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_minion_tactics 194-216: one's zombies learn to bash,
    trip and crush."""
    ch = ctx.ch
    for gch in _zombies(ch):
        handler_game.act("$n's eyes widen with newly-acquired tactics.", gch, None, None, merc.TO_ROOM)
        gch.send("Your eyes widen with newly-acquired tactics.\n")
        mob = cast("Npc", gch)
        mob.off_flags |= OffFlag.BASH | OffFlag.TRIP | OffFlag.CRUSH
    ch.send("Ok.\n")


@api.spell(
    "minion sanc",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=1,
    min_mana=100,
    beats=17,
    msg_off="You are no longer surrounded by a white aura.",
)
def spell_minion_sanc(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_minion_sanc 218-238: sanctuary on one's zombies."""
    ch = ctx.ch
    for gch in _zombies(ch):
        _cast("sanctuary", ch.level, ch, gch)
    ch.send("Ok.\n")


@api.spell(
    "minion flight",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=1,
    min_mana=100,
    beats=17,
    msg_off="You slowly float to the ground.",
)
def spell_minion_flight(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_minion_flight 240-260: fly on one's zombies."""
    ch = ctx.ch
    for gch in _zombies(ch):
        _cast("fly", ch.level, ch, gch)
    ch.send("Ok.\n")


@api.spell(
    "minion sneak",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=1,
    min_mana=100,
    beats=17,
    msg_off="You trample around loudly again.",
)
def spell_minion_sneak(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_minion_sneak 262-282: one's zombies move silently.
    As KBK, the room is told the caster does too."""
    ch = ctx.ch
    for gch in _zombies(ch):
        handler_game.act("$n begins moving silently.", gch, None, None, merc.TO_ROOM)
        gch.send("You begin moving silently.\n")
        gch.affected_by |= AffectFlag.SNEAK
    handler_game.act("$n begins moving silently.", ch, None, None, merc.TO_ROOM)


@api.spell(
    "minion recall",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=1,
    min_mana=100,
    beats=17,
    msg_off="You can recall again.",
)
def spell_minion_recall(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_minion_recall 284-311: word of recall, and one's
    zombies and golems follow."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = _helpers()
    ch = ctx.ch
    room = _room(ch)
    _cast("word of recall", ch.level, ch, ch)
    vnums = (helpers.MOB_VNUM_ZOMBIE, helpers.MOB_VNUM_G_GOLEM, helpers.MOB_VNUM_L_GOLEM)
    for gch in state.people(room):
        if (
            ch.is_same_group(gch)
            and gch.is_npc()
            and gch.is_affected(AffectFlag.CHARM)
            and state.mob_vnum(gch) in vnums
            and helpers.is_master(gch, ch)
        ):
            api.pack_module("kbk/lib/state.py").move(gch, _room(ch))
            handler_game.act("$n appears in the room.", gch, None, None, merc.TO_ROOM)
    ch.send("Ok.\n")


@api.spell(
    "minion haste",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=1,
    min_mana=100,
    beats=17,
    msg_off="You slow down.",
)
def spell_minion_haste(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_minion_haste 313-333: haste on one's zombies."""
    ch = ctx.ch
    for gch in _zombies(ch):
        _cast("haste", ch.level, ch, gch)
    ch.send("Ok.\n")


@api.spell(
    "minion trans",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=1,
    min_mana=100,
    beats=17,
    msg_off="You feel solid again.",
)
def spell_minion_trans(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_minion_trans 335-355: pass door on one's zombies,
    each its own caster."""
    ch = ctx.ch
    for gch in _zombies(ch):
        _cast("pass door", ch.level, gch, gch)
    ch.send("Ok.\n")


# --- corpses: maledict, decay, preserve ---------------------------------------------------------


@api.spell(
    "maledict corpse",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=300,
    beats=36,
)
def spell_maledict_corpse(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_maledict_corpse 672-703: a curse on a player's
    corpse (the extra flag "maledicted")."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if not handler_magic.target_name:
        ch.send("Maledict which corpse?\n")
        return
    corpse = ch.get_item_here(handler_magic.target_name)
    if corpse is None:
        ch.send("You don't see that here.\n")
        return
    if corpse.vnum != _helpers().OBJ_VNUM_CORPSE_PC:
        ch.send("You can only maledict player corpses.\n")
        return
    handler_game.act("You kneel down and pronounce a maledictive curse upon $p.", ch, corpse, None, merc.TO_CHAR)
    handler_game.act("$n kneels down and pronounces a maledictive curse upon $p.", ch, corpse, None, merc.TO_ROOM)
    corpse.extra_flags |= state.flag(ExtraFlag, "maledicted")


def _empty(corpse: Items, room: Room) -> None:
    """KBK: what the corpse holds falls to the floor."""
    for item_id in corpse.inventory[:]:
        item = instance.items[item_id]
        corpse.get(item)
        room.put(item)


@api.spell(
    "decay corpse",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=804,
    min_mana=15,
    beats=0,
)
def spell_decay_corpse(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_decay_corpse 705-775: a corpse's flesh rots off, and
    a skeleton (object 2925, KBK's item type "skeleton") is left."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = _helpers()
    ch, sn = ctx.ch, ctx.sn
    if not handler_magic.target_name:
        ch.send("Decay which corpse?\n")
        return
    corpse = ch.get_item_here(handler_magic.target_name)
    if corpse is None:
        ch.send("You can't find that object.\n")
        return
    if corpse.item_type not in (merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC):
        ch.send("You can't decay that.\n")
        return
    room = _room(ch)
    _empty(corpse, room)
    if game_utils.number_percent() > state.skill(ch, sn):
        handler_game.act("Your decaying becomes uncontrolled and you destroy $p.", ch, corpse, None, merc.TO_CHAR)
        handler_game.act("$n tries to decay $p but reduces it to a puddle of slime.", ch, corpse, None, merc.TO_ROOM)
        corpse.extract()
        return
    handler_game.act("$n decays the flesh off $p.", ch, corpse, None, merc.TO_ROOM)
    handler_game.act("You decay the flesh off $p and reduce it to a skeleton.", ch, corpse, None, merc.TO_CHAR)
    skeleton = object_creator.create_item(instance.item_templates[helpers.OBJ_VNUM_SKELETON], 1)
    room.put(skeleton)
    skeleton.level = corpse.level
    name = helpers.whose(corpse.short_descr)
    corpse.extract()
    skeleton.short_descr = "the skeleton of %s" % name
    skeleton.description = "A skeleton of %s is lying here in a puddle of decayed flesh." % name
    skeleton.packs["kbk"].item_type = "skeleton"


@api.spell(
    "preserve",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=805,
    min_mana=10,
    beats=0,
)
def spell_preserve(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_preserve 777-813: a body part rots more slowly. As
    KBK, the chance is the skill times 90, so it fails only at 0."""
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    obj = cast("Items", ctx.target)  # TAR_OBJ_INV: an object
    if obj.vnum not in _helpers().BODY_PARTS:
        ch.send("You can't preserve that.\n")
        return
    if obj.timer > 10:
        ch.send("It's already in very well preserved condition.\n")
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
        return
    chance = state.skill(ch, sn) * 90
    if game_utils.number_percent() > chance:
        handler_game.act("$n destroys $p.", ch, obj, None, merc.TO_ROOM)
        handler_game.act("You fail and destroy $p.", ch, obj, None, merc.TO_CHAR)
        obj.extract()
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
        return
    handler_game.act("You surround $p with necromantic magic to slow it's decay.", ch, obj, None, merc.TO_CHAR)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    obj.timer += game_utils.number_range(level // 2, level)


# --- golems -----------------------------------------------------------------------------------


def _has_golem(ch: Living, vnum: int) -> bool:
    state = api.pack_module("kbk/lib/state.py")
    helpers = _helpers()
    return any(
        check.is_npc() and helpers.is_master(check, ch) and state.mob_vnum(check) == vnum
        for check in list(instance.characters.values())
    )


@api.spell(
    "lesser golem",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=591,
    min_mana=70,
    beats=24,
    msg_off="You feel up to fashioning another golem.",
)
def spell_lesser_golem(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_lesser_golem 815-914: a flesh golem from the body
    parts one carries; the more parts (to level / 5), the stronger."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    helpers = _helpers()
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if ch.is_affected(sn):
        ch.send("You aren't up to fashioning another golem yet.\n")
        return
    if _has_golem(ch, helpers.MOB_VNUM_L_GOLEM):
        ch.send("You already have a golem under your command.\n")
        return
    carried = [instance.items[n] for n in ch.inventory[:] if n in instance.items]
    parts = [part for part in carried if part.vnum in helpers.BODY_PARTS]
    if not parts:
        ch.send("You don't have any body parts to animate.\n")
        return
    if len(parts) <= 1:
        ch.send("You don't have enough parts to build a flesh golem.\n")
        return
    for part in parts:
        part.extract()
    count = min(len(parts), ch.level // 5)
    lvl = level - 3 + count
    ch.affect_add(handler.init_affect(sn, level, 35, msg="unable to summon a lesser golem"))
    handler_game.act("$n fashions a flesh golem!", ch, None, None, merc.TO_ROOM)
    ch.send("You fashion a flesh golem to serve you!\n")
    golem = object_creator.create_mobile(instance.npc_templates[helpers.MOB_VNUM_L_GOLEM])
    golem.level = lvl
    golem.damroll += level // 2 + count
    size = 10 if count <= 3 else {4: 12, 5: 13, 6: 15, 7: 18}.get(count, 20)
    golem.max_hit = lvl * lvl // 2 + game_utils.dice(lvl, size)
    golem.hit = golem.max_hit
    golem.max_move = ch.max_move
    golem.move = golem.max_move
    _room(ch).put(golem)
    golem.affected_by |= AffectFlag.CHARM
    _serve(golem, ch)


@api.spell(
    "greater golem",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=591,
    min_mana=70,
    beats=24,
    msg_off="You feel up to fashioning another iron golem.",
)
def spell_greater_golem(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_greater_golem 916-963: an iron golem of one's own
    level."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    helpers = _helpers()
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if ch.is_affected(sn):
        ch.send("You aren't up to fashioning another golem yet.\n")
        return
    if _has_golem(ch, helpers.MOB_VNUM_G_GOLEM):
        ch.send("You already have a golem under your command.\n")
        return
    ch.affect_add(handler.init_affect(sn, level, 35, msg="unable to summon a greater golem"))
    handler_game.act("$n fashions an iron golem!", ch, None, None, merc.TO_ROOM)
    ch.send("You fashion an iron golem to serve you!\n")
    golem = object_creator.create_mobile(instance.npc_templates[helpers.MOB_VNUM_G_GOLEM])
    golem.level = ch.level
    golem.damroll = 5 + 2 * level // 3
    golem.max_hit = level * level
    golem.hit = golem.max_hit
    golem.max_move = ch.max_move
    golem.move = golem.max_move
    _room(ch).put(golem)
    golem.affected_by |= AffectFlag.CHARM
    _serve(golem, ch)


# --- mummify, animate skeleton ----------------------------------------------------------------


def _charmed_by(mob: Npc, af: handler_game.AFFECT_DATA) -> None:
    """KBK necro.c 1241-1244 and 1342-1345: the undead's charm is an affect
    of "animate dead" that never ends."""
    af.type = "animate dead"
    af.duration = -1
    af.bitvector = AffectFlag.CHARM
    mob.affect_add(af)


@api.spell(
    "mummify",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=780,
    min_mana=150,
    beats=24,
    msg_off="You feel you power over the dead return.",
)
def spell_mummify(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_mummify 1108-1250: a corpse rises as a mummy. Level
    70 and up (a mob's cast) takes the corpse at hand and leaves no
    timer."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = _helpers()
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if (ch.is_affected("animate dead") or ch.is_affected(sn)) and level < 70:
        ch.send("You have not yet regained your powers to over the dead.\n")
        return
    control, _ = helpers.undead_control(ch)
    if helpers.too_many_undead(ch, control):
        ch.send("You already control as many undead as you can.\n")
        return
    name = "corpse" if level >= 70 else handler_magic.target_name
    if not name:
        ch.send("Attempt to mummify which corpse?\n")
        return
    corpse = ch.get_item_here(name)
    if corpse is None:
        ch.send("You can't mummify that.\n")
        return
    if corpse.item_type not in (merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC):
        ch.send("You can't mummify and animate that.\n")
        return
    if corpse.extra_flags & state.flag(ExtraFlag, "corpse_no_animate"):
        ch.send("That corpse does not have the stability to be animated anymore.\n")
        return
    room = _room(ch)
    _empty(corpse, room)
    af = handler.init_affect(sn, level, 20)
    if level < 70:
        ch.affect_add(af)
    chance = state.skill(ch, sn)
    if ch.level < corpse.level:
        chance += 2 * ch.level
        chance -= 2 * corpse.level
    chance = max(10, min(chance, 90))
    if game_utils.number_percent() > chance:
        handler_game.act("You fail and destroy $p", ch, corpse, None, merc.TO_CHAR)
        handler_game.act("$n tries to mummify $p but destroys it.", ch, corpse, None, merc.TO_ROOM)
        corpse.extract()
        return
    handler_game.act("$n utters an incantation and $p slowly stumbles to it's feet.", ch, corpse, None, merc.TO_ROOM)
    handler_game.act("$p shudders and slowly stumbles to it's feet!", ch, corpse, None, merc.TO_ROOM)
    handler_game.act("You invoke the powers of death and $p slowly rises to it's feet.", ch, corpse, None, merc.TO_CHAR)
    mummy = object_creator.create_mobile(instance.npc_templates[helpers.MOB_VNUM_MUMMY])
    z_level = game_utils.c_umax(1, lambda: corpse.level - game_utils.number_range(0, 2))
    mummy.level = z_level
    mummy.max_hit = game_utils.dice(z_level, 25) + z_level * 25
    mummy.hit = mummy.max_hit
    mummy.damroll += z_level * 4 // 5
    mummy.alignment = -1000
    whose = helpers.whose(corpse.short_descr)
    corpse.extract()
    mummy.short_descr = "the mummy of %s" % whose
    mummy.long_descr = "A torn and shredded mummy of %s is standing here.\n" % whose
    room.put(mummy)
    _serve(mummy, ch)
    _charmed_by(mummy, af)


@api.spell(
    "animate skeleton",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=779,
    min_mana=50,
    beats=12,
    msg_off="You feel your power over the dead return.",
)
def spell_animate_skeleton(ctx: api.SpellCtx) -> None:
    """KBK necro.c spell_animate_skeleton 1252-1398: a skeleton (KBK's item
    type, from decay corpse) rises; three at most. As KBK, the charm's
    affect is the timer's, of aftype 0."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = _helpers()
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if ch.is_affected(sn):
        ch.send("You have not yet regained your powers to animate bones.\n")
        return
    control, skeletons = helpers.undead_control(ch)
    if helpers.too_many_undead(ch, control):
        ch.send("You already control as many undead as you can.\n")
        return
    if skeletons >= 3:
        ch.send("You cannot control any more skeletons.\n")
        return
    if not handler_magic.target_name:
        ch.send("Animate which skeleton?\n")
        return
    corpse = ch.get_item_here(handler_magic.target_name)
    if corpse is None or corpse.packs["kbk"].item_type != "skeleton":
        ch.send("You can't animate that.\n")
        return
    if corpse.extra_flags & state.flag(ExtraFlag, "corpse_no_animate"):
        ch.send("That skeleton does not have the stability to be animated anymore.\n")
        return
    room = _room(ch)
    _empty(corpse, room)
    chance = state.skill(ch, sn)
    if ch.level < corpse.level:
        chance += 4 * ch.level
        chance -= 3 * corpse.level
    chance = max(10, min(chance, 95))
    if game_utils.number_percent() > chance:
        handler_game.act("You fail and destroy $p", ch, corpse, None, merc.TO_CHAR)
        handler_game.act("$n tries to animate a skeleton but destroys it.", ch, None, None, merc.TO_ROOM)
        corpse.extract()
        return
    handler_game.act("$n utters an incantation and $p slowly stumbles to it's feet.", ch, corpse, None, merc.TO_ROOM)
    handler_game.act("$p shudders and slowly stumbles to it's feet!", ch, corpse, None, merc.TO_ROOM)
    handler_game.act("You invoke the powers of death and $p slowly rises to it's feet.", ch, corpse, None, merc.TO_CHAR)
    skeleton = object_creator.create_mobile(instance.npc_templates[helpers.MOB_VNUM_SKELETON])
    z_level = game_utils.c_umax(1, lambda: corpse.level - game_utils.number_range(6, 11))
    skeleton.level = z_level
    skeleton.max_hit = game_utils.dice(z_level, 12) + z_level * 15
    skeleton.hit = skeleton.max_hit
    skeleton.damroll += z_level * 2 // 3
    skeleton.alignment = -1000
    whose = helpers.whose(corpse.short_descr)
    corpse.extract()
    skeleton.short_descr = "the skeleton of %s" % whose
    skeleton.long_descr = "A skeleton of %s is standing here.\n" % whose
    room.put(skeleton)
    _serve(skeleton, ch)
    af = handler.init_affect(sn, level, 8)
    ch.affect_add(af)
    _charmed_by(skeleton, af)
