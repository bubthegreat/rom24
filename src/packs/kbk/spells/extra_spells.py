"""The spells of KBK's extra.c: randomizer, divine aid, rejuvenate,
spiderhands, looking glass, barrier and aura. Their rows (levels, mana,
messages) are KBK's const.c rows, as tools/convert_tables.py reads them.

What these affects do later is read elsewhere: the aura and the barrier in
KBK's damage (lib/fight.py), the sticky hands where one is disarmed, the
looking glass where it is read."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, merc, state_checks
from rom24.flags import AffectFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.living import Living


def _affect(sn: str, aftype: int, **fields: object) -> handler_game.AFFECT_DATA:
    """KBK init_affect, then the fields: an affect of ``sn`` of that kind."""
    state = api.pack_module("kbk/lib/state.py")
    paf = handler_game.AFFECT_DATA(type=sn, where=merc.TO_AFFECTS, **fields)
    state.affect(paf).aftype = aftype
    return paf


@api.spell(
    "randomizer",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=25,
    beats=12,
    msg_off="You feel your randomness regenerating.",
)
def spell_randomizer(ctx: api.SpellCtx) -> None:
    """KBK extra.c 270-339 (Outlaw's): the room sends each who walks out by
    a random exit (hooks/room_affects.py move_direction), and costs the
    caster up to 200 hit points."""
    state = api.pack_module("kbk/lib/state.py")
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if ch.is_affected(sn):
        ch.send("Your power of randomness has been exhausted for now.\n")
        return
    if cast("Room", ch.in_room).room_flags & RoomFlag.LAW:  # Room: a caster stands somewhere
        ch.send("This room is far too orderly for your powers to work on it.\n")
        return
    if raffects.is_affected_room(ch.in_room, sn):
        ch.send("This room has already been randomized.\n")
        return
    if game_utils.number_bits(1) == 0:
        ch.send("Despite your efforts, the universe resisted chaos.\n")
        paf = _affect(sn, state.AFT_SPELL, level=ch.level, duration=game_utils.c_div(level, 10))
        state.affect(paf).affect_list_msg = "prevents usage of randomizer"
        ch.affect_add(paf)
        return
    raffects.affect_to_room(
        ch.in_room,
        raffects.new_affect(
            sn, ch.level, game_utils.c_div(level, 15), aftype=state.AFT_POWER, bitvector=raffects.AFF_ROOM_RANDOMIZER
        ),
    )
    ch.affect_add(_affect(sn, state.AFT_POWER, level=ch.level, duration=game_utils.c_div(level, 5)))
    ch.send("The room was successfully randomized!\n")
    ch.send("You feel very drained from the effort.\n")
    ch.hit -= min(200, game_utils.c_div(ch.hit, 2))
    handler_game.act("The room starts to randomize exits.", ch, None, None, merc.TO_ROOM)


@api.spell(
    "divine aid",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=553,
    min_mana=20,
    beats=17,
    noun_damage="divine aid",
    msg_off="!Divine Aid!",
)
def spell_divine_aid(ctx: api.SpellCtx) -> None:
    """KBK extra.c 2899-2959: an angel (a good caster) or a demon (an evil
    one) strikes three times; a neutral caster gets either, and less."""
    state = api.pack_module("kbk/lib/state.py")
    kfight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    dam = level * 3
    if state.is_good(ch):
        angel = True
    elif state.is_evil(ch):
        angel = False
    else:
        angel = game_utils.number_range(0, 1) == 0
        dam -= level + 25
    if angel:
        who, dt, dam_type = "an angel", "wrath", merc.DAM_HOLY
    else:
        who, dt, dam_type = "a demon", "dark wrath", merc.DAM_NEGATIVE
    handler_game.act("$n summons forth %s to aid $m!" % who, ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n summons forth %s to aid $m!" % who, ch, None, victim, merc.TO_VICT)
    handler_game.act("You summon forth %s to aid you!" % who, ch, None, victim, merc.TO_CHAR)
    for _strike in range(3):
        kfight.damage(ch, victim, dam + game_utils.number_percent(), dt, dam_type, True)


@api.spell(
    "rejuvenate",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=28,
    min_mana=80,
    beats=12,
    msg_off="!Rejuvenate!",
)
def spell_rejuvenate(ctx: api.SpellCtx) -> None:
    """KBK extra.c 3453-3462: 300 hit points back."""
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character
    victim.hit = min(victim.hit + 300, victim.max_hit)
    fight.update_pos(victim)
    victim.send("A very warm feeling fills your body.\n")
    if ch is not victim:
        ch.send("Ok.\n")


@api.spell(
    "spiderhands",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=17,
    msg_off="The melding with your weapon fades.",
)
def spell_spiderhands(ctx: api.SpellCtx) -> None:
    """KBK extra.c 3598-3626: sticky hands, which keep one's weapon (KBK's
    disarm reads the affect)."""
    state = api.pack_module("kbk/lib/state.py")
    ch, sn = ctx.ch, ctx.sn
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character
    if victim is not ch:
        ch.send("You cannot cast this power on another.\n")
        return
    if victim.is_affected(sn):
        ch.send("Your hands are already covered in a sticky coating.\n")
        return
    victim.affect_add(_affect(sn, state.AFT_POWER, level=ctx.level, duration=10))
    victim.send("Your hands are covered in a sticky coating.\n")


@api.spell(
    "looking glass",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=599,
    min_mana=50,
    beats=12,
    msg_off="You pass back through the looking glass.",
)
def spell_looking_glass(ctx: api.SpellCtx) -> None:
    """KBK extra.c 583-600."""
    state = api.pack_module("kbk/lib/state.py")
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    looking_glass = state.flag(AffectFlag, "looking_glass")
    duration = game_utils.number_range(3, 7)
    victim.affect_add(_affect(ctx.sn, state.AFT_SPELL, level=ctx.level, duration=duration, bitvector=looking_glass))
    victim.send("You pass through a looking glass and everything seems suddenly strange.\n")
    handler_game.act("$n passed through the looking glass to the world beyond.", victim, None, None, merc.TO_ROOM)


@api.spell(
    "barrier",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=12,
    msg_off="The magical barrier surrounding you fades away.",
)
def spell_barrier(ctx: api.SpellCtx) -> None:
    """KBK extra.c 689-724: 50 armor, on oneself only (an immortal may give
    it); sanctuary makes it fade."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character
    if victim.is_affected("barrier"):
        ch.send("A mystical barrier already surrounds ")
        ch.send("you.\n" if victim is ch else "them.\n")
        return
    if not state_checks.IS_IMMORTAL(ch):
        victim = ch
    if victim.is_affected(AffectFlag.SANCTUARY) and not state_checks.IS_IMMORTAL(ch):
        ch.send("The interference of your sanctuary causes the magical barrier to flicker and fade away.\n")
        handler_game.act(
            "The interference of $n's sanctuary causes $s magical barrier to flicker and fade away.",
            ch, None, None, merc.TO_ROOM,
        )
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        ch.mana -= 20
        return
    victim.affect_add(
        _affect("barrier", state.AFT_SPELL, level=ctx.level, location=merc.APPLY_AC, modifier=-50, duration=8)
    )
    handler_game.act("$n is surrounded by a mystical barrier.", victim, None, None, merc.TO_ROOM)
    victim.send("You are surrounded by a mystical barrier.\n")


@api.spell(
    "aura",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=16384,  # KBK's SLOT(O): the flag O, 1 << 14
    min_mana=75,
    beats=24,
    noun_damage="Placeholder",
    msg_off="The magical aura fades away.",
)
def spell_aura(ctx: api.SpellCtx) -> None:
    """KBK extra.c 4048-4088: 30% less damage taken (KBK's damage reads it)."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character
    if victim.is_affected("aura"):
        if victim is ch:
            ch.send("You are already protected by a magical aura.\n")
        else:
            victim.send("You are already protected by a magical aura.\n")
            ch.send("They are already protected by a magical aura\n")
        return
    paf = _affect("aura", state.AFT_SPELL, duration=ctx.level // 6)
    state.affect(paf).affect_list_msg = "reduces damage taken by 30%"
    state.affect(paf).owner_name = state.original_name(ch)
    victim.affect_add(paf)
    if victim is ch:
        handler_game.act("$n is surrounded by a magical aura.", ch, None, None, merc.TO_ROOM)
        ch.send("You are surrounded by a magical aura.\n")
    else:
        handler_game.act("$N is surrounded by a magical aura.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$N is surrounded by a magical aura.", ch, None, victim, merc.TO_CHAR)
        victim.send("You are surrounded by a magical aura.\n")
