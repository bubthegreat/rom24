"""KBK moremagic.c spells, part 3 (part spells_more): the holy shields and
the spells of moremagic.c 2190-3159. Each is KBK's own; stock has none of
them."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, handler_magic, merc, state_checks
from rom24.flags import AffectFlag, ExitFlag, ImmFlag, PlrFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.living import Living

ROOM_VNUM_VENUEPORT = 9302  # KBK merc.h 1766
DAM_WIND = 22  # KBK merc.h 983: a damage type the engine lacks
DIRECTIONS = ("north", "east", "south", "west", "up", "down")  # KBK merc.h DIR_*
HURRICANE_TRIES = 1000  # see spell_hurricane


def _victim(ctx: api.SpellCtx) -> Living:
    """A TAR_CHAR_* spell's target is a character (see SpellCtx.target)."""
    return cast("Living", ctx.target)


def _room(ch: Living) -> Room:
    """A caster stands somewhere."""
    return cast("Room", ch.in_room)


def _class_name(ch: Living) -> str:
    """KBK class_table[ch->class].name: a mob's class is 0, the warrior."""
    return ch.guild.name if ch.is_pc and ch.guild is not None else "warrior"


# --- the holy shields --------------------------------------------------------------------

HOLY_SHIELDS = ("shield of purity", "shield of redemption", "shield of justice", "shield of truth")
# KBK moremagic.c 2190-2269, each holy shield: its power's name and what the
# caster is told.
_HOLY = {
    "shield of purity": (
        "Purity",
        "Your god guides your shield, protecting you from harm.",
    ),
    "shield of redemption": (
        "Redemption",
        "Your god channels his energy through your shield to strike down the unfaithful.",
    ),
    "shield of justice": (
        "Justice",
        "Your god channels his energy through your shield to crush the unholy.",
    ),
    "shield of truth": (
        "Truth",
        "Your god channels his energy through your shield to protect you.",
    ),
}


def _holy_shield(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shield_of_purity 2190-2208 and its three
    brothers to 2269: the god works through one's shield for 6 hours (what
    each does is KBK's fight code, lib/fight.py). One at a time, and only
    with a shield worn."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, sn = ctx.ch, ctx.sn
    power, told = _HOLY[sn]
    if any(ch.is_affected(name) for name in HOLY_SHIELDS):
        ch.send("Your god already guides your shield.\n")
        return
    if ch.get_eq("off_hand") is None:
        ch.send("You must be wearing a shield to call upon the power of your god.\n")
        return
    af = magic.affect(
        sn, ctx.level, 6, aftype=state.AFT_COMMUNE, msg="channels the power of %s through your shield" % power
    )
    ch.affect_add(af)
    ch.send(told + "\n")


@api.spell(
    "shield of purity",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=200,
    beats=24,
    noun_damage="",
    msg_off="You feel more vulnerable as the power of your god leaves your shield.",
    msg_obj="",
)
def spell_shield_of_purity(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shield_of_purity 2190-2208."""
    _holy_shield(ctx)


@api.spell(
    "shield of redemption",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=200,
    beats=24,
    noun_damage="",
    msg_off="You feel less zealous as the power of your god leaves your shield.",
    msg_obj="",
)
def spell_shield_of_redemption(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shield_of_redemption 2210-2228."""
    _holy_shield(ctx)


@api.spell(
    "shield of justice",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=200,
    beats=24,
    noun_damage="",
    msg_off="You feel less zealous as the power of your god leaves your shield.",
    msg_obj="",
)
def spell_shield_of_justice(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shield_of_justice 2230-2248."""
    _holy_shield(ctx)


@api.spell(
    "shield of truth",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=200,
    beats=24,
    noun_damage="",
    msg_off="You feel more vulnerable as the power of your god leaves your shield.",
    msg_obj="",
)
def spell_shield_of_truth(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shield_of_truth 2250-2269."""
    _holy_shield(ctx)


@api.spell(
    "water breathing",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=100,
    min_mana=15,
    beats=9,
    noun_damage="",
    msg_off="You can no longer breathe underwater.",
    msg_obj="",
)
def spell_water_breathing(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_water_breathing 2271-2301. As in KBK, it asks
    whether the caster (not the target) breathes water already, and the
    caster's drowning ends. A druid and an elementalist cast it only on
    themselves."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    guild = _class_name(ch)
    if ch.is_affected("water breathing"):
        ch.send("You can already breathe underwater.\n")
        return
    if guild == "druid" and victim is not ch:
        ch.send("You cannot commune this supplication on another.\n")
        return
    if guild == "elementalist" and victim is not ch:
        ch.send("You cannot cast this spell on another.\n")
        return
    aftype = state.AFT_COMMUNE if guild in ("druid", "healer") else state.AFT_SPELL
    af = magic.affect("water breathing", ctx.level, 9, aftype=aftype, msg="allows you to breath underwater")
    victim.affect_add(af)
    if ch.is_affected("drowning"):
        ch.affect_strip("drowning")
    if ch is not victim:
        handler_game.act("$N is able to breathe water as $E would air.\n", ch, None, victim, merc.TO_CHAR)
    victim.send("You feel able to breathe water as you would air.\n")


# --- mana ----------------------------------------------------------------------------------


@api.spell(
    "mana disruption",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=1,
    beats=24,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_mana_disruption(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_mana_disruption 2303-2338: `cast 'mana
    disruption' <whom> <mana>`: the target loses three quarters of the mana
    channelled, and takes it as damage that nothing lessens."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch = ctx.ch
    handler_magic.target_name, arg1 = game_utils.read_word(handler_magic.target_name)
    _rest, arg2 = game_utils.read_word(handler_magic.target_name)
    victim = ch.get_char_room(arg1)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if not arg2:
        ch.send("How much mana will you channel?\n")
        return
    channel = game_utils.atoi(arg2)
    if channel <= 0:
        ch.send("You must channel more than 0 mana!\n")
        return
    if ch.mana < channel:
        ch.send("You do not have that much mana to channel.\n")
        return
    handler_game.act("You channel your mana through $N, disrupting his mind!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n channels $s mana through you, disrupting your mind!", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n channels $s mana through $N, disrupting $S mind!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act(
        "You lose control of your mental faculties and the mana runs rampant through your body!", ch, None, victim, merc.TO_VICT
    )
    handler_game.act(
        "$N loses control of $S mental faculties and the mana runs rampant through $S body!", ch, None, victim, merc.TO_CHAR
    )
    handler_game.act(
        "$N loses control of $S mental faculties and the mana runs rampant through $S body!", ch, None, victim, merc.TO_NOTVICT
    )
    victim.mana -= game_utils.c_div(channel * 3, 4)
    ch.mana -= channel
    ch.mana = max(ch.mana, 0)
    victim.mana = max(victim.mana, 0)
    kbk_fight.damage_new(
        ch, victim, game_utils.c_div(channel * 3, 4), merc.TYPE_UNDEFINED, kbk_fight.DAM_TRUESTRIKE, True,
        kbk_fight.HIT_UNBLOCKABLE, kbk_fight.HIT_NOADD, kbk_fight.HIT_NOMULT, "mana disruption",
    )


@api.spell(
    "mana shield",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=1005,
    min_mana=100,
    beats=24,
    noun_damage="",
    msg_off="You lose your focus on the mana shield surrounding you.",
    msg_obj="",
)
def spell_mana_shield(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_mana_shield 2340-2360: one's mana takes the
    blows (lib/fight.py), until it runs out."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if ch is not victim:
        ch.send("You cannot cast that on another.\n")
        return
    if ch.is_affected("mental exhaustion"):
        ch.send("Your mind is not yet ready to conjure another mana shield.\n")
        return
    af = magic.affect(
        "mana shield", ch.level, game_utils.c_div(ch.level, 5), aftype=state.AFT_SPELL,
        msg="substitutes mana damage for hp damage",
    )
    ch.affect_add(af)
    handler_game.act("You use your mana as a shield from attacks.", ch, None, None, merc.TO_CHAR)
    handler_game.act("$n concentrates and the air around $m quivers slightly.", ch, None, None, merc.TO_ROOM)


@api.spell(
    "doublecast",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=50,
    beats=36,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_doublecast(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_doublecast 2362-2389: `cast doublecast <spell>
    <target> <spell> <target>`: two casts (KBK's cast, each with its own
    price)."""
    helpers = api.pack_module("kbk/lib/specials_helpers.py")
    ch = ctx.ch
    rest, spell1 = game_utils.read_word(handler_magic.target_name)
    rest, target1 = game_utils.read_word(rest)
    rest, spell2 = game_utils.read_word(rest)
    _rest, target2 = game_utils.read_word(rest)
    handler_game.act("Drawing an arcane rune in the air, you channel your mana to cast two spells!", ch, None, None, merc.TO_CHAR)
    handler_game.act("Drawing an arcane rune in the air, $n channels $s mana to cast two spells!", ch, None, None, merc.TO_ROOM)
    if not spell1:
        ch.send("You need to specify a first spell to doublecast.\n")
        return
    if not target1:
        ch.send("Cast the first spell on whom?\n")
        return
    if not spell2:
        ch.send("You need to specify a second spell to doublecast.\n")
        return
    if not target2:
        ch.send("Cast the second spell on whom?\n")
        return
    helpers.do(ch, "cast", "'%s' %s" % (spell1, target1))
    helpers.do(ch, "cast", "'%s' %s" % (spell2, target2))


# --- the group ------------------------------------------------------------------------------


@api.spell(
    "group sanctuary",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=1008,
    min_mana=350,
    beats=24,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_group_sanctuary(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_group_sanctuary 2391-2405: sanctuary on each of
    one's group here (players for a player, mobs for a mob) who has none."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    more = api.pack_module("kbk/lib/spells_more_helpers.py")
    ch = ctx.ch
    room = ch.in_room
    for gch in magic.people(room):
        if not magic.still_here(gch, room):
            continue
        if (
            ch.is_npc() == gch.is_npc()
            and more.is_same_group(ch, gch)
            and not gch.is_affected(AffectFlag.SANCTUARY)
            and not gch.is_affected("sanctuary")
        ):
            magic.cast_spell("sanctuary", ctx.level, ch, gch, merc.TARGET_CHAR)


@api.spell(
    "group recall",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=1007,
    min_mana=200,
    beats=24,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_group_recall(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_group_recall 2407-2421: word of recall on each
    of one's group here, then on oneself. KBK walks the room's list while
    recall moves people out of it; this takes them all as they stood."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    more = api.pack_module("kbk/lib/spells_more_helpers.py")
    ch = ctx.ch
    room = ch.in_room
    for gch in magic.people(room):
        if magic.still_here(gch, room) and more.is_same_group(ch, gch) and gch is not ch:
            magic.cast_spell("word of recall", ctx.level, ch, gch, merc.TARGET_CHAR)
    magic.cast_spell("word of recall", ctx.level, ch, ch, merc.TARGET_CHAR)


def _gate_fails(ch: Living, victim: Living | None, level: int) -> bool:
    """KBK moremagic.c spell_group_gate 2441: where a group gate cannot go,
    in KBK's order (the save draws only when all before it pass)."""
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    more = api.pack_module("kbk/lib/spells_more_helpers.py")
    here = _room(ch)
    if victim is None or victim is ch or victim.in_room is None:
        return True
    there = victim.in_room
    cabal = helpers.room_cabal(there)
    return bool(
        here.room_flags & RoomFlag.NO_RECALL
        or not ch.can_see_room(there)
        or (cabal and cabal != "arcana")
        or more.guild_room(here)
        or more.guild_room(there)
        or (victim.is_npc() and victim.imm_flags & ImmFlag.SUMMON)
        or there.room_flags & RoomFlag.SAFE
        or there.room_flags & RoomFlag.PRIVATE
        or there.room_flags & RoomFlag.SOLITARY
        or there.room_flags & RoomFlag.NO_RECALL
        or victim.level >= level + 9
        or handler_magic.saves_spell(level, victim, merc.DAM_OTHER)
        or (not victim.is_npc() and not helpers.can_pk(ch, victim) and victim.act & PlrFlag.NOSUMMON)
    )


@api.spell(
    "group gate",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=1006,
    min_mana=250,
    beats=24,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_group_gate(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_group_gate 2423-2514: the caster and its group
    here (not fighting) step through to one anywhere. Each of the group
    arrives there, waits in the venueport (room 9302) and joins the
    caster when it has come."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    more = api.pack_module("kbk/lib/spells_more_helpers.py")
    ch = ctx.ch
    if state_checks.affect_find(ch.affected, "insectswarm") is not None:
        ch.send(
            "You attempt to transport yourself to safety but lose your concentration as you are bitten by yet another insect.\n"
        )
        return
    last_to_venue = ch
    victim = ch.get_char_world(handler_magic.target_name)
    if _gate_fails(ch, victim, ctx.level):
        ch.send("You failed.\n")
        return
    victim = cast("Living", victim)  # Living: _gate_fails is true for none
    there = _room(victim)
    here = _room(ch)
    if there is here:
        ch.send("You are already there.\n")
        return
    venueport = more.room_of(ROOM_VNUM_VENUEPORT)
    numb = 1
    for group in magic.people(here):
        if not magic.still_here(group, here):
            continue
        if not more.is_same_group(group, ch) or group.fighting is not None or group is ch:
            continue
        numb += 1
        group.affect_strip("ambush")
        group.send(
            "%s closes his eyes momentarily and a massive tear in space explodes into the room and consumes you!\n"
            % (ch.name if not ch.is_npc() else ch.short_descr)
        )
        group.send("Your stomach lurches as the gate disappears, leaving you somewhere else.\n")
        here.get(group)
        there.put(group)
        handler_game.act("$n arrives through a gate in the fabric of reality.", group, None, None, merc.TO_ROOM)
        if venueport is not None:
            there.get(group)
            venueport.put(group)
        last_to_venue = group
        if group.is_affected("earthfade"):
            group.affect_strip("earthfade")
    handler_game.act("$n closes his eyes and a massive tear in space explodes into the room and consumes $m!", ch, None, None, merc.TO_ROOM)
    ch.send("You close your eyes momentarily and a massive tear in space explodes into the room and consumes you!\n")
    ch.send("Your stomach lurches as the gate disappears, leaving you somewhere else.\n")
    here.get(ch)
    there.put(ch)
    handler_game.act("$n arrives through a gate in the fabric of reality.", ch, None, None, merc.TO_ROOM)
    helpers.un_earthfade(ch)
    if last_to_venue is ch:
        ch.do_look("auto")
        return
    waiting = last_to_venue.in_room
    for arrival in magic.people(waiting):
        if arrival is ch or not magic.still_here(arrival, waiting):
            continue
        if more.is_same_group(arrival, ch):
            cast("Room", waiting).get(arrival)
            there.put(arrival)
    for arrival in magic.people(there):
        arrival.do_look("auto")
        numb -= 1
        if numb == 0:
            break


# --- protection -------------------------------------------------------------------------------

# KBK moremagic.c 2530-2545: what coalesce resistance grants, one affect each.
COALESCED = (
    ImmFlag.FIRE,
    ImmFlag.COLD,
    ImmFlag.LIGHTNING,
    ImmFlag.MENTAL,
    ImmFlag.ACID,
    ImmFlag.NEGATIVE,
    ImmFlag.MAGIC,
    ImmFlag.WEAPON | ImmFlag.BASH | ImmFlag.PIERCE | ImmFlag.SLASH,
)


@api.spell(
    "coalesce resistance",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=300,
    beats=24,
    noun_damage="",
    msg_off="Your resistances fade.",
    msg_obj="",
)
def spell_coalesce_resistance(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_coalesce_resistance 2516-2556: resistance to
    the elements, the mind, the dark, magic and weapons. As in KBK, the
    room line goes to the one blessed too."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if victim.is_affected("coalesce resistance"):
        ch.send("They are already resistant.\n")
        return
    af = magic.affect(
        "coalesce resistance", 0, game_utils.c_div(ch.level, 13), where=merc.TO_RESIST, aftype=state.AFT_COMMUNE
    )
    for bits in COALESCED:
        af.bitvector = bits
        victim.affect_add(af)
    if ch is not victim:
        handler_game.act("You feel much more resistant as $n's god grants you their favor.", ch, None, victim, merc.TO_VICT)
        handler_game.act("Your god smiles upon $N and grants $M their favor.", ch, None, victim, merc.TO_CHAR)
    else:
        handler_game.act("You feel much more resistant as your god grants you their favor.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$N looks much more resistant to damage.", ch, None, victim, merc.TO_ROOM)


@api.spell(
    "bulwark of blades",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=150,
    beats=12,
    noun_damage="bulwark of blades",
    msg_off="The barrier of blades around you fades away.",
    msg_obj="",
)
def spell_bulwark_of_blades(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_bulwark_of_blades 2558-2580: blades cut those
    who strike one up close (lib/fight.py bulwark)."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if ch is not victim:
        ch.send("You cannot cast that on another.\n")
        return
    if ch.is_affected("bulwark of blades"):
        ch.send("You are already surrounding by a blade barrier.\n")
        return
    af = magic.affect(
        "bulwark of blades", 0, game_utils.c_div(ch.level, 8), aftype=state.AFT_COMMUNE,
        msg="causes considerable harm to close-range attackers",
    )
    ch.affect_add(af)
    handler_game.act("Blades fade into existence and form a protective barrier around you.", ch, None, None, merc.TO_CHAR)
    handler_game.act("A barrier of blades fades into existence around $n.", ch, None, None, merc.TO_ROOM)


@api.spell(
    "resurrect",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=1500,
    beats=60,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_resurrect(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_resurrect 2582-2642. Port stub: it raises one
    of KBK's short ghosts (ch->ghost, the time just after a death) when its
    ritual ends (KBK update.c resurrect 2434). Neither the short ghosts nor
    that end are here yet. It does nothing."""
    api.pack_module("kbk/lib/spells_magicA_helpers.py").not_yet(
        ctx.ch, ctx.sn, "KBK's short ghosts and the end of its ritual"
    )


@api.spell(
    "divine transferrance",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=400,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_divine_transferrance(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_divine_transferrance 2644-2692: a bond by which
    the caster takes half of what the other is dealt. The share itself is
    KBK fight.c damage_newer 1716-1731, not here yet: the bond's affects
    are laid and last."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if ch is victim:
        ch.send("You can only cast that on others.\n")
        return
    if ch.is_affected("divine transferrance timer"):
        ch.send("You are unable to form a bond yet.\n")
        return
    if victim.is_affected("divine transferrer"):
        ch.send("They are already protected.\n")
        return
    if ch.is_affected("divine transferree"):
        ch.send("You are already using your faith to protect one individual.\n")
        return
    af = magic.affect(
        "divine transferrer",
        0,
        game_utils.c_div(ch.level, 10),
        aftype=state.AFT_COMMUNE,
        msg="transfers half of all damage received to %s" % state.original_name(ch),
        owner=state.original_name(ch),
    )
    kbk = state.affect(af)
    kbk.name = "divine transferrance"
    victim.affect_add(af)
    af.type = "divine transferree"
    kbk.affect_list_msg = "receiving half of all damage taken by %s" % state.original_name(victim)
    kbk.owner_name = state.original_name(victim)
    ch.affect_add(af)
    af.type = "divine transferrance timer"
    kbk.affect_list_msg = "prevents usage of divine transferrance"
    af.duration = game_utils.c_div(ch.level, 5)
    ch.affect_add(af)
    handler_game.act("Using your faith, you produce a bond between yourself and $N to share pain!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("Using $s faith, $n produces a bond between you to share pain!", ch, None, victim, merc.TO_VICT)
    handler_game.act("Using $s faith, $n produces a bond between $mself and $N to share pain!", ch, None, victim, merc.TO_NOTVICT)


# --- the elements ---------------------------------------------------------------------------

# KBK moremagic.c 2714-2807: the shields a bastion of elements lays, in order,
# each with the words of its immunity and its own word.
BASTION = (
    ("shield of flames", "fire and heat attacks", "flames"),
    ("shield of wind", "wind attacks", "wind"),
    ("shield of frost", "cold attacks", "frost"),
    ("shield of lightning", "lightning attacks", "lightning"),
    ("shield of dust", "dust and dirt attacks", "dust"),
    ("shield of bubbles", "drowning attacks", "bubbles"),
)


@api.spell(
    "bastion of elements",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=250,
    beats=24,
    noun_damage="",
    msg_off="Your bastion of the elements fades away.",
    msg_obj="",
)
def spell_bastion_of_elements(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_bastion_of_elements 2694-2808: 18% less damage
    taken, and each elemental shield one lacks, for 8 hours. KBK's last
    "already surrounded by a shield of lightning" line names no one who
    acts (act with no ch), so nobody sees it."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if victim.is_affected("bastion of elements"):
        ch.send("They are already protected by a bastion of elements.\n")
        return
    af = magic.affect("bastion of elements", 0, 8, state.APPLY_DAM_MOD, -18)
    kbk = state.affect(af)
    kbk.name = "bastion of elements"
    victim.affect_add(af)
    if ch is not victim:
        handler_game.act("$N is now protected by a bastion of elements.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("You are now protected by a bastion of elements.", ch, None, victim, merc.TO_VICT)
    handler_game.act("$N is now protected by a bastion of elements.", ch, None, victim, merc.TO_NOTVICT)
    af.location, af.modifier = merc.APPLY_NONE, 0
    for sn, immunity, word in BASTION:
        if not victim.is_affected(sn):
            af.type = sn
            kbk.affect_list_msg = "grants immunity to %s" % immunity
            victim.affect_add(af)
            if ch is not victim:
                handler_game.act("$N is surrounded by a shield of %s." % word, ch, None, victim, merc.TO_CHAR)
            handler_game.act("You are surrounded by a shield of %s." % word, ch, None, victim, merc.TO_VICT)
        else:
            if ch is not victim:
                handler_game.act("$N is already surrounded by a shield of %s." % word, ch, None, victim, merc.TO_CHAR)
            if sn != "shield of lightning":
                handler_game.act("You are already surrounded by a shield of %s." % word, ch, None, victim, merc.TO_VICT)


@api.spell(
    "maelstrom",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=150,
    beats=24,
    noun_damage="elemental maelstrom",
    msg_off="",
    msg_obj="",
)
def spell_maelstrom(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_maelstrom 2810-2835: for 10 hours the elements
    hurt the victim more, whatever it resists (KBK handler.c check_immune,
    hooks/spells_more_immune.py)."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if victim.is_affected("maelstrom"):
        ch.send("They are already affected by the elemental maelstrom.\n")
        return
    if handler_magic.saves_spell(ch.level, victim, merc.DAM_OTHER):
        handler_game.act("You resist the effects of $n's elemental maelstrom.", ch, None, victim, merc.TO_VICT)
        ch.send("They resisted the effects of your maelstrom.\n")
        return
    handler_game.act(
        "You unleash an elemental maelstrom upon $N, leaving $M defenseless to the elements!", ch, None, victim, merc.TO_CHAR
    )
    handler_game.act(
        "$n unleashes an elemental maelstrom upon $N, leaving $M defenseless to the elements!", ch, None, victim, merc.TO_NOTVICT
    )
    handler_game.act(
        "$n unleashes an elemental maelstrom upon you, leaving you defenseless to the elements!", ch, None, victim, merc.TO_VICT
    )
    af = magic.affect(
        "maelstrom", 0, 10, aftype=state.AFT_MALADY,
        msg="afflicted with a vulnerability to all elemental damage, bypassing immunities and resistances",
    )
    victim.affect_add(af)


@api.spell(
    "shatter armor",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=100,
    beats=12,
    noun_damage="shatter armor",
    msg_off="Your armor regains its effectiveness.",
    msg_obj="",
)
def spell_shatter_armor(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shatter_armor 2837-2875: nine tenths of the
    victim's armor gone for 5 hours (unless saved), and a quarter of it as
    damage."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    fighting = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch, victim = ctx.ch, _victim(ctx)
    saved = False
    if victim.is_affected("shatter armor"):
        handler_game.act("$S armor is already shattered.", ch, None, victim, merc.TO_CHAR)
        return
    if handler_magic.saves_spell(ch.level, victim, merc.DAM_PIERCE):
        handler_game.act("You partially resist $n's shatter armor spell!", ch, None, victim, merc.TO_VICT)
        handler_game.act("$N partially resists your shatter armor spell!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$N partially resists $n's shatter armor spell!", ch, None, victim, merc.TO_NOTVICT)
        saved = True
    modifier = abs(game_utils.c_div(-9 * fighting.get_ac(victim, merc.AC_EXOTIC), 10))
    if not saved:
        victim.affect_add(magic.affect("shatter armor", 0, 5, merc.APPLY_AC, modifier))
    handler_game.act("You clench your hand into a fist and will $N's armor to shatter around $M!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n clenches $s hand into a fist and wills your armor to shatter around you!", ch, None, victim, merc.TO_VICT)
    handler_game.act(
        "$n clenches $s hand into a fist and wills $N's armor to shatter around $M!", ch, None, victim, merc.TO_NOTVICT
    )
    kbk_fight.damage_newer(
        ch, victim, game_utils.c_div(modifier, 4), merc.TYPE_UNDEFINED, merc.DAM_PIERCE, True, kbk_fight.HIT_UNBLOCKABLE,
        kbk_fight.HIT_NOADD, kbk_fight.HIT_NOMULT, "the shattered armor fragments", kbk_fight.SINGULAR,
        kbk_fight.DAM_NOT_POSSESSIVE, None, False,
    )


def _blown_out(ch: Living, rch: Living) -> None:
    """KBK moremagic.c spell_hurricane 2923-3005: the winds push ``rch``
    through an open exit of the caster's room, drawn at random, until it
    leaves. KBK counts no try (throw_attempts stays 0), so it never throws
    one to the ground, and it would draw for ever while ``rch`` cannot move
    (asleep, held). This stops after HURRICANE_TRIES draws and leaves it be.
    As in KBK, a draw follows the move that succeeds."""
    here = _room(ch)
    tries = 0
    exits = game_utils.number_range(0, 5)
    while tries < HURRICANE_TRIES:
        tries += 1
        ex = here.exit[exits]
        if ex is not None and not ex.exit_info & ExitFlag.CLOSED:
            was_in = rch.in_room
            run = getattr(rch, "do_" + DIRECTIONS[exits])
            run("")
            if rch.in_room is not was_in:
                handler_game.act("$N is violently blown out of the room by the billowing winds!", ch, None, rch, merc.TO_ROOM)
                handler_game.act("$N is violently blown out of the room by the billowing winds!", ch, None, rch, merc.TO_CHAR)
                handler_game.act("You are violently blown out of the room by the billowing winds!", rch, None, None, merc.TO_CHAR)
                game_utils.number_range(0, 5)
                return
        exits = game_utils.number_range(0, 5)


@api.spell(
    "hurricane",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=500,
    beats=24,
    noun_damage="",
    msg_off="You feel able to summon another hurricane.",
    msg_obj="",
)
def spell_hurricane(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_hurricane 2877-3021: wind at a player, and every
    other mortal player here is blown out of the room. KBK then lays the
    hurricane on the room for 3 hours (it slows who moves in or out,
    act_move.c 107-135); the engine has no affects on rooms yet, so that
    part is not here, and no room counts as having one already."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, victim = ctx.ch, _victim(ctx)
    if victim.is_npc():
        ch.send("Their movements are too erratic for you to summon a hurricane around.\n")
        return
    if ch is victim:
        ch.send("Something tells you that would be a bad idea.\n")
        return
    if ch.is_affected("hurricane"):
        ch.send("You aren't ready to summon another hurricane.\n")
        return
    here = _room(ch)
    if not any(ex is not None and not ex.exit_info & ExitFlag.CLOSED for ex in here.exit):
        ch.send("You have no room to form a hurricane here.\n")
        return
    handler_game.act("Focusing intently on the wind, $n conjures a powerful hurricane!", ch, None, None, merc.TO_ROOM)
    handler_game.act("Focusing intently on the wind, you conjure a powerful hurricane!", ch, None, None, merc.TO_CHAR)
    kbk_fight.damage_newer(
        ch, victim, ch.level * game_utils.number_range(2, 3), merc.TYPE_UNDEFINED, DAM_WIND, True,
        kbk_fight.HIT_UNBLOCKABLE, kbk_fight.HIT_NOADD, kbk_fight.HIT_NOMULT, "hurricane", kbk_fight.PLURAL,
        kbk_fight.DAM_POSSESSIVE, None, False,
    )
    for rch in magic.people(here):
        if not magic.still_here(rch, here):
            continue
        if rch.is_npc() or rch is ch or rch is victim or rch.is_immortal():
            continue
        _blown_out(ch, rch)


# KBK moremagic.c 3040-3060, the place a vorpal bolt burns (number_range(0, 3)).
VORPAL = ("head", "legs", "arms", "chest")
VORPAL_SN = ("vorpal bolt head", "vorpal bolt leg", "vorpal bolt arm", "vorpal bolt chest")


@api.spell(
    "vorpal bolt",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=150,
    beats=24,
    noun_damage="vorpal bolt",
    msg_off="",
    msg_obj="",
)
def spell_vorpal_bolt(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_vorpal_bolt 3023-3118: black lightning, and a
    burn where it passed, if there is none there yet: the arms lose one's
    hitroll and a third of one's strength, the legs the hitroll and a
    third of one's dexterity, the head a third of one's mana; the chest
    burns (each tick, KBK update.c 1208-1218, not here yet)."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    kind = game_utils.number_range(0, 3)
    handler_game.act("$n brings $s arms together and thrusts them powerfully towards $N!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act(
        "In a flash of light, a bolt of black lightning streaks out of $n's hands and passes through $N!", ch, None, victim, merc.TO_NOTVICT
    )
    handler_game.act("$n brings $s arms together and thrusts them powerfully towards you!", ch, None, victim, merc.TO_VICT)
    handler_game.act(
        "In a flash of light, a bolt of black lightning streaks out of $n's hands and passes through you!", ch, None, victim, merc.TO_VICT
    )
    handler_game.act("You bring your arms together and thrust them powerfully towards $N!", ch, None, victim, merc.TO_CHAR)
    handler_game.act(
        "In a flash of light, a bolt of black lightning streaks out of your hands and passes through $N!", ch, None, victim, merc.TO_CHAR
    )
    kbk_fight.damage_new(
        ch, victim, ch.level * game_utils.number_range(4, 6), merc.TYPE_UNDEFINED, merc.DAM_LIGHTNING, True,
        kbk_fight.HIT_UNBLOCKABLE, kbk_fight.HIT_NOADD, kbk_fight.HIT_NOMULT, "vorpal bolt",
    )
    sn = VORPAL_SN[kind]
    if victim.is_affected(sn):
        return
    buf = "$N yells out in agony as the bolt penetrates through $S %s!" % VORPAL[kind]
    handler_game.act(buf, ch, None, victim, merc.TO_NOTVICT)
    handler_game.act(buf, ch, None, victim, merc.TO_CHAR)
    handler_game.act("You yell out in agony as the bolt penetrates through your %s!" % VORPAL[kind], ch, None, victim, merc.TO_VICT)
    af = magic.affect(sn, 0, 5)
    if sn == "vorpal bolt arm":
        af.location, af.modifier = merc.APPLY_HITROLL, -state.hitroll(victim)
        victim.affect_add(af)
        af.location, af.modifier = merc.APPLY_STR, game_utils.c_div(-victim.perm_stat[merc.STAT_STR], 3)
        victim.affect_add(af)
    elif sn == "vorpal bolt head":
        af.location, af.modifier = merc.APPLY_MANA, game_utils.c_div(-victim.mana, 3)
        victim.affect_add(af)
    elif sn == "vorpal bolt leg":
        af.location, af.modifier = merc.APPLY_HITROLL, -state.hitroll(victim)
        victim.affect_add(af)
        af.location, af.modifier = merc.APPLY_DEX, game_utils.c_div(-victim.perm_stat[merc.STAT_DEX], 3)
        victim.affect_add(af)
    else:
        kbk = state.affect(af)
        kbk.owner_name = state.original_name(ch)
        kbk.affect_list_msg = "induces severe burns"
        victim.affect_add(af)


@api.spell(
    "ward of magnetism",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=150,
    beats=24,
    noun_damage="",
    msg_off="Your ward of magnetism fades, leaving you able to handle metal objects again.",
    msg_obj="",
)
def spell_ward_of_magnetism(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_ward_of_magnetism 3120-3159: metal weapons are
    repelled (lib/fight.py check_shield_magnetism). Not with more than 5
    metal things, or more than 20 pounds of them, carried or worn."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    more = api.pack_module("kbk/lib/spells_more_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if ch.is_affected(ctx.sn):
        ch.send("You are already surrounded by a field of electromagnetic energy.\n")
        return
    metal = [obj for obj in more.carrying(ch) if more.is_metal(obj)]
    if len(metal) > 5 or sum(obj.weight for obj in metal) > 20:
        ch.send("It would be dangerous to cast this spell while handling so many metal objects.\n")
        return
    af = magic.affect(
        ctx.sn, ctx.level, game_utils.c_div(ctx.level, 5), location=0, aftype=state.AFT_SPELL,
        msg="provides a ward of magnetism",
    )
    victim.affect_add(af)
    handler_game.act(
        "You feel a strange pull as an invisible field of electromagnetic energy forms around you.", ch, None, victim, merc.TO_CHAR
    )
