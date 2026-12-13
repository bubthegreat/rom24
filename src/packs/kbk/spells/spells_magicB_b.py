"""KBK magic.c spells, second half, slice B: spiritblade to shock sphere.
None of them is a stock spell."""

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
    nanny,
    object_creator,
    state_checks,
)
from rom24.flags import AffectFlag, ExtraFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

MOB_VNUM_UNICORN, MOB_VNUM_DRAGON, MOB_VNUM_SLAVE = 2912, 2913, 2924  # KBK merc.h 847, 848, 860
# KBK merc.h 1267-1274: the cabal items, which transfer object will not send.
CABAL_ITEMS = (5801, 5701, 3801, 4502, 9902, 8800, 8101, 4521)


def _learned(ch: Living, sn: str) -> int:
    """KBK ch->pcdata->learned[sn]. A mob has no pcdata (KBK's C would crash
    there); here it knows nothing."""
    return cast("Pc", ch).learned.get(sn, 0) if ch.is_pc else 0


def _myell(ch: Living, argument: str) -> None:
    """KBK act_comm.c do_myell 1358-1413: a yell for help, heard in the area.
    Garble changes it once for the yeller and again for each listener but an
    enforcer, who hears it "in panic"."""
    state = api.pack_module("kbk/lib/state.py")
    comm = api.pack_module("kbk/commands/cmds_info_comm.py")
    if ch.invis_level >= merc.LEVEL_HERO:
        return
    if ch.comm & api.CommFlag.NOSHOUT:
        ch.send("You can't yell.\n")
        return
    if not argument:
        ch.send("Yell what?\n")
        return
    if ch.is_affected("tigerclaw"):
        ch.send("Your throat constricts too painfully.\n")
        return
    if ch.is_affected("gag"):
        ch.send("You find difficultly talking.\n")
        return
    argument = cast("str", comm.garble(ch, argument))  # str: cmds_info_comm.garble
    if ch.is_affected("deafen"):
        argument = cast("str", comm.upstring(argument))  # str: cmds_info_comm.upstring
    handler_game.act("You yell '$t'", ch, argument, None, merc.TO_CHAR)
    area = cast("Room", ch.in_room).area
    for d in merc.descriptor_list:
        other = cast("Living | None", d.character)
        if (
            d.is_connected(nanny.con_playing)
            and other is not None
            and other is not ch
            and other.in_room is not None
            and other.in_room.area == area
            and not other.comm & api.CommFlag.QUIET
        ):
            if state.char(other).cabal != "enforcer":
                argument = cast("str", comm.garble(ch, argument))  # str: cmds_info_comm.garble
                handler_game.act("$n yells '$t'", ch, argument, other, merc.TO_VICT)
            else:
                handler_game.act("$n yells in panic '$t'", ch, argument, other, merc.TO_VICT)


@api.spell(
    "spiritblade",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=597,
    min_mana=30,
    beats=12,
    noun_damage="spiritblade",
    msg_off="",
    msg_obj="",
)
def spell_spiritblade(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_spiritblade 6274-6300 (arcana's)."""
    state = api.pack_module("kbk/lib/state.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if state.cabal_down(ch, "arcana", True):
        return
    handler_game.act("A shadowy blade appears above $n and strikes down!", victim, None, None, merc.TO_ROOM)
    victim.send("A shadowy blade manifests above you and suddenly descends!\n")
    dam = game_utils.dice(level, 5)
    if handler_magic.saves_spell(level, victim, merc.DAM_ENERGY):
        dam //= 2
    if game_utils.number_percent() < (level + _learned(ch, ctx.sn)) // 10:
        handler_game.act("$n's spiritblade brutally cleaves $N!", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("Your spiritblade brutally cleaves $N!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n's spiritblade brutally cleaves you!", ch, None, victim, merc.TO_VICT)
        dam += game_utils.dice(level, 2)
        dam += game_utils.dice(level // 2, 2)
    kbk_fight.damage(ch, victim, dam, ctx.sn, merc.DAM_ENERGY, True)


@api.spell(
    "iceball",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=616,
    min_mana=20,
    beats=12,
    noun_damage="iceball",
    msg_off="",
    msg_obj="",
)
def spell_iceball(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_iceball 6302-6338. It strikes all in the room but
    one's group and cabal. KBK draws a cry for each victim and never uses it;
    the draw is kept."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    room = cast("Room", ch.in_room)  # Room: a caster stands somewhere
    dam = game_utils.number_range(125, 135)
    if helpers.check_spellcraft(ch, ctx.sn):
        dam += helpers.spellcraft_dam(level, 3)
    else:
        dam += game_utils.dice(level, 3)
    handler_game.act("$n conjures an shattering iceball into the room!", ch, None, None, merc.TO_ROOM)
    handler_game.act("You conjure a shattering iceball into the room!", ch, None, None, merc.TO_CHAR)
    cabal = state.char(ch).cabal
    for vch_id in room.people[:]:
        vch = instance.characters.get(vch_id)
        if vch is None or vch.in_room is not room:
            continue
        if vch.is_same_group(ch):
            continue
        # KBK handler.c is_same_cabal: cabal 0 ("") is independent, never the same.
        if cabal and state.char(vch).cabal == cabal:
            continue
        handler_game.act("You are engulfed by shards from $n's iceball!", ch, None, vch, merc.TO_VICT)
        game_utils.number_range(0, 2)  # KBK's unused cry
        hurt = dam // 2 if handler_magic.saves_spell(level, vch, merc.DAM_COLD) else dam
        kbk_fight.damage(ch, vch, hurt, ctx.sn, merc.DAM_COLD, True)


@api.spell(
    "familiar",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=595,
    min_mana=75,
    beats=12,
    noun_damage="",
    msg_off="You feel up to summoning a new familiar.",
    msg_obj="",
)
def spell_familiar(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_familiar 7018-7087: a unicorn for the good, a dragon
    for the others, who may refuse a weak will."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    room = cast("Room", ch.in_room)  # Room: a caster stands somewhere
    if ch.is_affected(ctx.sn):
        ch.send("You aren't up to calling another familiar yet.\n")
        return
    for check in instance.characters.values():
        if check.is_npc() and check.master == ch.instance_id and state.mob_vnum(check) in (MOB_VNUM_UNICORN, MOB_VNUM_DRAGON):
            ch.send("You already have a familiar under your command.\n")
            return
    ch.affect_add(
        helpers.affect(ctx.sn, level, 24, aftype=state.AFT_SPELL, msg="prevents summoning of another familiar")
    )
    vnum = MOB_VNUM_UNICORN if state.is_good(ch) else MOB_VNUM_DRAGON
    familiar = object_creator.create_mobile(instance.npc_templates[vnum])
    familiar.alignment = ch.alignment
    handler_game.act("$n calls forth a familiar to aid $s!", ch, None, None, merc.TO_ROOM)
    ch.send("You call forth for a familiar from the astral planes!\n")
    familiar.level = ch.level
    familiar.damroll += level // 2
    familiar.max_hit = ch.max_hit
    familiar.hit = familiar.max_hit
    familiar.max_move = ch.max_move
    familiar.move = familiar.max_move
    room.put(familiar)
    if not state.is_good(ch):
        chance = _learned(ch, ctx.sn) * 9 // 10
        if game_utils.number_percent() > chance:
            handler_game.act("$n says, 'I do not follow such weak willed mortals!'", familiar, None, None, merc.TO_ROOM)
            _myell(ch, "Help! I'm being attacked by %s!" % familiar.short_descr)
            kbk_fight.multi_hit(familiar, ch, merc.TYPE_UNDEFINED)
            return
    handler_ch.add_follower(familiar, ch)
    familiar.leader = ch.instance_id
    familiar.affected_by |= AffectFlag.CHARM


@api.spell(
    "slave of purgatory",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=596,
    min_mana=100,
    beats=12,
    noun_damage="",
    msg_off="You feel your summoning power return.",
    msg_obj="",
)
def spell_slave_of_purgatory(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_slave_of_purgatory 9820-9896: under cloak form, a
    slave as strong as oneself. KBK sets its master without add_follower."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch, level = ctx.ch, ctx.level
    room = cast("Room", ch.in_room)  # Room: a caster stands somewhere
    if not ch.is_affected("cloak form"):
        ch.send("You may only invoke that power while concealed.\n")
        return
    if ch.is_affected(ctx.sn):
        ch.send("You feel too weak to summon a Slave of Purgatory now.\n")
        return
    ch.send("You attempt to summon a Slave of Purgatory.\n")
    handler_game.act("$n attempts to summon a Slave of Purgatory.", ch, None, None, merc.TO_ROOM)
    for gch in instance.characters.values():
        if (
            gch.is_npc()
            and gch.is_affected(AffectFlag.CHARM)
            and gch.master == ch.instance_id
            and state.mob_vnum(gch) == MOB_VNUM_SLAVE
        ):
            ch.send("Two Slave of Purgatories are more than you can control!\n")
            return
    slave = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_SLAVE])
    slave.perm_stat = list(ch.perm_stat)
    slave.max_hit = min(ch.max_hit if ch.is_npc() else cast("Pc", ch).perm_hit, 30000)
    slave.hit = slave.max_hit
    slave.max_mana = ch.max_mana
    slave.mana = slave.max_mana
    slave.level = ch.level
    for i in range(3):
        slave.armor[i] = game_utils.interpolate(slave.level, 100, -100)
    slave.armor[3] = game_utils.interpolate(slave.level, 100, 0)
    slave.gold = 0
    slave.timer = 0
    slave.damage[merc.DICE_NUMBER] = game_utils.number_range(level // 15, level // 10)
    slave.damage[merc.DICE_TYPE] = game_utils.number_range(level // 3, level // 2)
    slave.damage[merc.DICE_BONUS] = 0
    room.put(slave)
    ch.send("A Slave of Purgatory rises from the shadows!\n")
    handler_game.act("A Slave of Purgatory rises from the shadows!", ch, None, None, merc.TO_ROOM)
    ch.send("A Slave of Purgatory kneels before you.")
    handler_game.act("A Slave of Purgatory kneels before $n!", ch, None, None, merc.TO_ROOM)
    ch.affect_add(helpers.affect(ctx.sn, level, 18, aftype=state.AFT_POWER))
    slave.affected_by |= AffectFlag.CHARM
    slave.master = slave.leader = ch.instance_id


@api.spell(
    "shroud",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=597,
    min_mana=100,
    beats=12,
    noun_damage="",
    msg_off="You feel your shroud fades.",
    msg_obj="",
)
def spell_shroud(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_shroud 9898-9941 (ancient's): damroll, hitroll,
    saves, and protection from good."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch, level, sn = ctx.ch, ctx.level, ctx.sn
    if state.cabal_down(ch, "ancient", True):
        return
    if ch.is_affected(sn):
        ch.send("You are still shrouded.\n")
        return
    for location, modifier in ((merc.APPLY_DAMROLL, 5), (merc.APPLY_HITROLL, 5), (merc.APPLY_SAVING_SPELL, -5)):
        ch.affect_add(helpers.affect(sn, level, 24, location=location, modifier=modifier, aftype=state.AFT_POWER))
    ch.affect_add(
        helpers.affect(
            "protection good", level, 24, bitvector=AffectFlag.PROTECT_GOOD, aftype=state.AFT_POWER,
            msg="reduces damage from good opponents by 25%",
        )
    )
    ch.send("You become shrouded in darkness.\n")


def _bolt(ctx: api.SpellCtx, size: int, to_self: tuple[str, str], to_other: tuple[str, str, str]) -> Living:
    """The start of frostbolt and icelance: the messages, then ``size``
    dice of cold, halved by a save."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if victim is ch:
        handler_game.act(to_self[0], ch, None, None, merc.TO_ROOM)
        ch.send(to_self[1])
    else:
        handler_game.act(to_other[0], ch, None, victim, merc.TO_NOTVICT)
        handler_game.act(to_other[1], ch, None, victim, merc.TO_VICT)
        handler_game.act(to_other[2], ch, None, victim, merc.TO_CHAR)
    dam = game_utils.dice(level, size)
    if handler_magic.saves_spell(level, victim, merc.DAM_COLD):
        dam //= 2
    kbk_fight.damage(ch, victim, dam, ctx.sn, merc.DAM_COLD, True)
    return victim


@api.spell(
    "frostbolt",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=780,
    min_mana=25,
    beats=12,
    noun_damage="frostbolt",
    msg_off="",
    msg_obj="",
)
def spell_frostbolt(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_frostbolt 8876-8897."""
    _bolt(
        ctx,
        7,
        ("$n is blasted with a bolt of ice!", "You are blasted by a bolt of ice!\n"),
        (
            "$n points at $N and a bolt of ice flies forth!",
            "$n points at you and a bolt of ice flies forth!",
            "You point at $N and a bolt of ice flies forth!",
        ),
    )


@api.spell(
    "icelance",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=781,
    min_mana=24,
    beats=12,
    noun_damage="icelance",
    msg_off="",
    msg_obj="",
)
def spell_icelance(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_icelance 8899-8936: and three times in ten, a wound
    that bleeds."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch = ctx.ch
    victim = _bolt(
        ctx,
        6,
        ("$n throws out a shard of sharp ice!", "You are struck by your shard of ice!\n"),
        (
            "$n throws forth a shard of sharp ice at $N!",
            "$n throws forth a shard of sharp ice at you!",
            "You point at $N and throw forth a shard of ice!",
        ),
    )
    if game_utils.number_percent() < 30 and not victim.is_affected("icelance"):
        handler_game.act(
            "A fine mist of blood sprays forth from $N as $n's icelance pierces deep into $S chest!", ch, None, victim,
            merc.TO_NOTVICT,
        )
        handler_game.act(
            "A mist of blood sprays forth as $n's icelance pierces deep into your chest!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "A fine mist of blood sprays forth from $N as your icelance pierces deep into $S chest!", ch, None, victim,
            merc.TO_CHAR,
        )
        victim.affect_add(
            helpers.affect(
                "icelance", ch.level, 5, aftype=state.AFT_SKILL, name="icelance wound", owner=state.original_name(ch),
                msg="induces major bleeding",
            )
        )


@api.spell(
    "earthfade",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=782,
    min_mana=100,
    beats=12,
    noun_damage="",
    msg_off="You slowly emerge from the earth.",
    msg_obj="",
)
def spell_earthfade(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_earthfade 8938-8980: one melds with the ground."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch, level = ctx.ch, ctx.level
    room = cast("Room", ch.in_room)  # Room: a caster stands somewhere
    if ch.is_affected(ctx.sn):
        ch.send("You are already melded with the ground.\n")
        return
    if room.sector_type in (merc.SECT_WATER_SWIM, merc.SECT_WATER_NOSWIM, merc.SECT_AIR):
        ch.send("There isn't enough natural earth to meld with here.\n")
        return
    if ch.is_affected("faerie fog") or ch.is_affected("faerie fire"):
        ch.send("You are glowing too much to hide in the ground.\n")
        return
    if state.char(ch).pause > 3:
        ch.send("You are breathing too heavily to hide in the ground.\n")
        return
    handler_game.act("$n vanishes into the ground!", ch, None, None, merc.TO_ROOM)
    ch.send("You vanish into the ground!\n")
    ch.affect_add(
        helpers.affect("earthfade", level, level // 5, aftype=state.AFT_SPELL, msg="grants improved invisibility")
    )


@api.spell(
    "forget",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="Your memories return..",
    msg_obj="",
)
def spell_forget(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_forget 8982-9015. What the affect does to one's
    skills is the work of the code that reads it (not here yet)."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if victim.is_affected(ctx.sn):
        if victim is ch:
            ch.send("You are already as senile as you can get.\n")
        else:
            ch.send("They are already affected by a forget spell.\n")
        return
    if handler_magic.saves_spell(level - 3, victim, merc.DAM_OTHER):
        ch.send("Spell failed.\n")
        return
    victim.affect_add(
        helpers.affect(
            ctx.sn, level, level // 10, aftype=state.AFT_SPELL, msg="induces memory loss of skills and spells"
        )
    )
    victim.send("You feel your memories slip away.\n")
    handler_game.act("$n suddenly looks disoriented.", victim, None, None, merc.TO_ROOM)


@api.spell(
    "earthbind",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=784,
    min_mana=20,
    beats=12,
    noun_damage="",
    msg_off="Your feet no longer feel bound to the ground.",
    msg_obj="",
)
def spell_earthbind(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_earthbind 9017-9045. KBK's affect has no flag: what
    keeps one from flying is the work of the code that reads it."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if victim.is_affected(ctx.sn) or not victim.is_affected(AffectFlag.FLYING):
        ch.send("Their feet are already on the ground.\n")
        return
    if handler_magic.saves_spell(level, victim, merc.DAM_OTHER):
        ch.send("Spell failed.\n")
        return
    victim.affect_add(helpers.affect("earthbind", level, level // 5, aftype=state.AFT_SPELL))
    victim.send("Your feet suddenly become heavy and earthbound.\n")
    handler_game.act("$n suddenly drops to the ground.", victim, None, None, merc.TO_ROOM)


@api.spell(
    "divine touch",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=786,
    min_mana=30,
    beats=12,
    noun_damage="",
    msg_off="Your hands lose their divine touch.",
    msg_obj="",
)
def spell_divine_touch(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_divine_touch 9047-9067."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch, level = ctx.ch, ctx.level
    if ch.is_affected(ctx.sn):
        ch.send("You are already blessed with a divine touch.\n")
        return
    ch.affect_add(helpers.affect(ctx.sn, level, level // 5, aftype=state.AFT_SPELL))
    ch.send("Your hands are surrounded in holy energy.\n")
    handler_game.act("$n's hands seem to glow with an inner energy.", ch, None, None, merc.TO_ROOM)


@api.spell(
    "transfer object",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=787,
    min_mana=30,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_transfer_object(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_transfer_object 9069-9138: `cast 'transfer object'
    <object> <player>` sends something one carries to a player anywhere."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    rest, arg1 = game_utils.read_word(handler_magic.target_name)
    handler_magic.target_name = rest
    _, arg2 = game_utils.read_word(rest)
    if not arg1 or not arg2:
        ch.send("Send what to whom?\n")
        return
    obj = ch.get_item_carry(arg1, ch)
    if obj is None:
        ch.send("You are not carrying that.\n")
        return
    victim = ch.get_char_world(arg2)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim.is_npc():
        ch.send("They wouldn't want that sent to them.\n")
        return
    if victim is ch:
        ch.send("Why not just hold it in your other hand?\n")
        return
    if state_checks.IS_IMMORTAL(victim) and not state_checks.IS_IMMORTAL(ch):
        ch.send("You can't send to an immortal.\n")
        return
    if obj.extra_flags & ExtraFlag.NO_DROP:
        ch.send("You can't seem to remove it from yourself to prepare for transfer.\n")
        return
    if victim.carry_number >= victim.can_carry_n() or victim.carry_weight >= victim.can_carry_w() or obj.vnum in CABAL_ITEMS:
        handler_game.act("$p glows softly but nothing happens.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p glows softly but nothing happens.", ch, obj, None, merc.TO_ROOM)
        return
    if victim.act & state.flag(api.PlrFlag, "no_transfer"):
        ch.send("They wouldn't want them sent to them.\n")
        return
    handler_game.act("$p glows softly and vanishes!", ch, obj, None, merc.TO_CHAR)
    handler_game.act("$p glows softly and vanishes!", ch, obj, None, merc.TO_ROOM)
    ch.get(obj)
    victim.put(obj)
    handler_game.act("You suddenly feel heavier as $p pops into your inventory!", victim, obj, None, merc.TO_CHAR)
    handler_game.act("$p suddenly appears from nowhere and pops into $n's possession!", victim, obj, None, merc.TO_ROOM)


def _limit_bonus(limit: int) -> int:
    """KBK magic.c 9165-9174: a rarer object resists disintegration more."""
    if limit == 1:
        return 15
    if 0 < limit <= 3:
        return 10
    if 0 < limit <= 10:
        return 5
    if 0 < limit <= 15:
        return 3
    return 1 if limit > 0 else 0


@api.spell(
    "disintegrate",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=788,
    min_mana=100,
    beats=12,
    noun_damage="disintegration",
    msg_off="",
    msg_obj="",
)
def spell_disintegrate(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_disintegrate 9140-9195: three saves, or the victim
    dies at once, and up to nine of what it carries go with it."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if (
        handler_magic.saves_spell(level - 1, victim, merc.DAM_ENERGY)
        or handler_magic.saves_spell(level - 4, victim, merc.DAM_ENERGY)
        or handler_magic.saves_spell(level + 12, victim, merc.DAM_ENERGY)
    ):
        handler_game.act("$n shudders and spasms momentarily.", victim, None, None, merc.TO_ROOM)
        victim.send("You feel a sudden intense pain throughout your body!\n")
        dam = game_utils.dice(level, 10)
        hurt = dam // 2 if handler_magic.saves_spell(level, victim, merc.DAM_ENERGY) else dam
        kbk_fight.damage(ch, victim, hurt, ctx.sn, merc.DAM_ENERGY, True)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        return
    handler_game.act("$n vaporizes in a cloud of bloody red mist!", victim, None, None, merc.TO_ROOM)
    victim.send("You feel a sudden intense pain as your body vaporizes into a red mist!\n")
    count = 0
    for obj_id in victim.inventory[:]:
        obj = instance.items.get(obj_id)
        if obj is None:
            continue
        obj_save = obj.level or 51
        template = instance.item_templates.get(obj.vnum)
        obj_save += _limit_bonus(template.packs["kbk"].limit if template else 0)
        obj_save = obj_save * 2 - 2 * level + 55
        if game_utils.number_percent() > obj_save and count < 9:
            handler_game.act("$p disintergrates in a flash of light!", ch, obj, None, merc.TO_ROOM)
            handler_game.act("$p disintergrates in a flash of light!", ch, obj, None, merc.TO_CHAR)
            obj.extract()
            count += 1
    fight.raw_kill(victim)  # KBK raw_kill: the engine's death (README: raw_kill_new waits for its port)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 3)


@api.spell(
    "grounding",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=789,
    min_mana=70,
    beats=12,
    noun_damage="",
    msg_off="You lose your grounding against electricty.",
    msg_obj="",
)
def spell_grounding(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_grounding 9197-9219. Its immunity is the work of the
    code that reads the affect (not here yet)."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch, level = ctx.ch, ctx.level
    if ch.is_affected(ctx.sn):
        ch.send("Your body is already at a ground potential.\n")
        return
    ch.send("Your body loses all affinity to electricity.\n")
    ch.affect_add(
        helpers.affect(
            ctx.sn, level, ch.level // 8, aftype=state.AFT_SPELL, msg="provides immunity to lightning-based spells"
        )
    )


@api.spell(
    "shock sphere",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=790,
    min_mana=20,
    beats=12,
    noun_damage="shock sphere",
    msg_off="The ringing in your ears dies away.",
    msg_obj="",
)
def spell_shock_sphere(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_shock_sphere 9221-9268. KBK's first test reads
    ``is_affected(victim, gsn_shock_sphere || is_affected(victim, gsn_deafen))``:
    the ``||`` makes it sn 1, which is absorb; that is kept. The affect's
    line for `affects` is set after it is given, so it has none."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level, sn = ctx.ch, ctx.level, ctx.sn
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    handler_game.act(
        "A sphere of crackling energy detonates around $n with explosive sound!", victim, None, None, merc.TO_ROOM
    )
    victim.send("A sphere of fierce energy detonates around you with deafening sound!\n")

    def strike(size: int) -> None:
        dam = game_utils.dice(level, size)
        hurt = dam // 2 if handler_magic.saves_spell(level, victim, merc.DAM_SOUND) else dam
        kbk_fight.damage(ch, victim, hurt, sn, merc.DAM_SOUND, True)

    if victim.is_affected("absorb"):
        strike(3)
        return
    if handler_magic.saves_spell(level, victim, merc.DAM_SOUND):
        strike(5)
        return
    strike(7)
    if victim.is_affected("deafen"):
        return
    victim.affect_add(
        helpers.affect("shock sphere", level, 2, location=merc.APPLY_HITROLL, modifier=-2, aftype=state.AFT_SPELL)
    )
    handler_game.act("$n appears deafened.", victim, None, None, merc.TO_ROOM)
    victim.send("You can't hear a thing!\n")
