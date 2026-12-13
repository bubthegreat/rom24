"""What KBK's special procedures (special.c) share: the target they pick, the
spell they cast by name, the yell of one they hurt, and the like. Shared code
of the pack (README, "Shared code"): get it inside the function that uses it,

    helpers = api.pack_module("kbk/lib/specials_helpers.py")
    victim = helpers.attacker(mob)
    helpers.cast("acid blast", mob.level, mob, victim)

Each roll is game_utils' (number_bits, number_percent, number_range), called
where KBK's C calls it, so the draws come in KBK's order.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast

from rom24 import api, const, fight, game_utils, handler_game, hooks, instance, merc, nanny, special
from rom24.flags import CommFlag

if TYPE_CHECKING:
    from rom24.const import SpellFun
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living


def _state() -> Any:  # noqa: ANN401 the module lib/state.py
    return api.pack_module("kbk/lib/state.py")


# --- who is here ------------------------------------------------------------------------------


def people(room: Room | None) -> list[Living]:
    """KBK ``for (vch = room->people; vch; vch = vch->next_in_room)``: who is
    in the room, the newest arrival first, as the loop starts. One that a blow
    of the loop has taken out of the game is left out when its turn comes
    (``present``)."""
    if room is None:
        return []
    return [instance.characters[i] for i in list(room.people) if i in instance.characters]


def present(ch: Living) -> bool:
    """``ch`` is still in the game (not extracted by a blow of the loop)."""
    return ch.instance_id in instance.characters and ch.in_room is not None


def characters() -> list[Living]:
    """KBK ``for (vch = char_list; vch; vch = vch->next)``: every character,
    the newest first (stock update.c's order, as the engine's npc_update)."""
    return list(reversed(list(instance.characters.values())))


def attacker(ch: Living, bits: int = 2) -> Living | None:
    """KBK special.c's usual pick: the first in the room who fights ``ch``
    and wins ``number_bits(bits) == 0``. Only those who fight ``ch`` draw."""
    for vch in people(ch.in_room):
        if vch.fighting is ch and game_utils.number_bits(bits) == 0:
            return vch
    return None


def first_attacker(ch: Living) -> Living | None:
    """KBK special.c's other pick: the first in the room who fights ``ch``
    (no draw)."""
    return next((vch for vch in people(ch.in_room) if vch.fighting is ch), None)


def by_id(number: int | None) -> Living | None:
    """The character of that instance id, if it is still in the game."""
    return instance.characters.get(number) if number else None


def master(ch: Living) -> Living | None:
    """KBK ch->master."""
    return by_id(ch.master)


def leader(ch: Living) -> Living | None:
    """KBK ch->leader."""
    return by_id(ch.leader)


def last_fought(ch: Living) -> Living | None:
    """KBK ch->last_fought (sections.py Char.last_fought, an instance id). KBK
    sets it in violence_update (fight.c 247); a character taken out of the
    game is none."""
    return by_id(cast("int", _state().char(ch).last_fought))


def same_cabal(ch: Living, victim: Living) -> bool:
    """KBK ``ch->cabal == victim->cabal`` (0 == 0 for two of no cabal)."""
    state = _state()
    return cast("bool", state.char(ch).cabal == state.char(victim).cabal)


def vnum(ch: Living) -> int:
    """KBK ch->pIndexData->vnum of a mob; 0 for a player."""
    return cast("int", _state().mob_vnum(ch))


def spec(name: str, ch: Living) -> bool:
    """KBK ``spec_x(ch)`` called by another special procedure: the one of
    that name in the table now (a pack's, or stock's)."""
    run = special.spec_table.get(name)
    return bool(run(cast("Npc", ch))) if run else False


# --- spells -----------------------------------------------------------------------------------


def known(name: str) -> bool:
    """KBK ``skill_lookup(name) >= 0`` (and ``> 0``: no special procedure
    asks for "reserved", skill 0): the name is a skill or a spell."""
    return name in const.skill_table


def cast_spell(name: str, level: int, ch: Living, victim: Living | None, as_sn: str | None = None) -> None:
    """KBK ``(*skill_table[sn].spell_fun)(sn, level, ch, victim, target)``:
    the spell of that name, through the skill table, so that it works as
    soon as a part of the port gives it its code. One with no code yet does
    nothing (KBK's spell_null only tells the caster "That's not a spell!").

    ``as_sn`` is the sn the spell is told, where KBK's C passes another
    spell's (spec_beholder, spec_hydra). The target is always TARGET_CHAR:
    where KBK passes TAR_CHAR_OFFENSIVE (1, which is TARGET_OBJ) or the
    skill's target, its spells read the character as a character, but a
    spell that tests TARGET_OBJ (poison, curse) would read it as an object."""
    row = const.skill_table.get(name)
    if row is None or not row.spell_fun:
        return
    cast("SpellFun", row.spell_fun)(as_sn or name, level, ch, victim, merc.TARGET_CHAR)


def absorbed(ch: Living, victim: Living, name: str) -> bool:
    """KBK magic.c check_absorb: the victim's absorb takes the spell."""
    return cast("bool", api.pack_module("kbk/lib/fight.py").check_absorb(ch, victim, name))


def affect(
    ch: Living,
    name: str | int,
    *,
    level: int,
    duration: int,
    location: int = merc.APPLY_NONE,
    modifier: int = 0,
    bitvector: int = 0,
    aftype: int | None = None,
    label: str = "",
    strippable: bool = True,
) -> None:
    """KBK init_affect, the fields set, affect_to_char. ``label`` is KBK's
    af.name (what `affects` calls it)."""
    paf = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS, type=name, level=level, duration=duration, location=location, modifier=modifier,
        bitvector=bitvector,
    )
    kbk = _state().affect(paf)
    kbk.aftype = _state().AFT_SPELL if aftype is None else aftype
    kbk.name = label
    kbk.strippable = strippable
    ch.affect_add(paf)


# --- words ------------------------------------------------------------------------------------


def do(ch: Living, command: str, argument: str = "") -> None:
    """KBK ``do_<command>(ch, argument)``: the command, if the game has it yet
    (the skills of other parts of the port: palm, throw, tail, shove...)."""
    run = getattr(ch, "do_" + command, None)
    if run is not None:
        run(argument)


def say(ch: Living, text: str) -> None:
    """KBK do_say(ch, text)."""
    do(ch, "say", text)


def _garble(ch: Living, text: str) -> str:
    """KBK act_comm.c 799-823: one under garble says random letters."""
    if not ch.is_affected("garble"):
        return text
    out = []
    for letter in text:
        if "A" <= letter <= "Z":
            out.append(chr(game_utils.number_range(65, 90)))
        elif "a" <= letter <= "z":
            out.append(chr(game_utils.number_range(97, 122)))
        else:
            out.append(letter)
    return "".join(out)


def myell(ch: Living, text: str) -> None:
    """KBK act_comm.c do_myell 1358-1413: a yell the game makes for ``ch``
    (one who is attacked, a guard who spots a criminal). KBK's enforcers hear
    "yells in panic"; no one is in a cabal here yet, so all hear the yell.
    (commands/cmds_world_skills.py and cmds_world_obj1.py have the same yell
    of their own.)"""
    if ch.invis_level >= merc.LEVEL_HERO:
        return
    if ch.comm & CommFlag.NOSHOUT:
        ch.send("You can't yell.\n")
        return
    if not text:
        ch.send("Yell what?\n")
        return
    if ch.is_affected("tigerclaw"):
        ch.send("Your throat constricts too painfully.\n")
        return
    if ch.is_affected("gag"):
        ch.send("You find difficultly talking.\n")
        return
    text = _garble(ch, text)
    if ch.is_affected("deafen"):
        text = text.upper()
    handler_game.act("You yell '$t'", ch, text, None, merc.TO_CHAR)
    area = cast("Room", ch.in_room).area
    for d in merc.descriptor_list:
        other = cast("Living", d.character)  # Living: a playing descriptor holds its character
        if (
            d.is_connected(nanny.con_playing)
            and other is not ch
            and other.in_room is not None
            and other.in_room.area == area
            and not other.comm & CommFlag.QUIET
        ):
            text = _garble(ch, text)
            handler_game.act("$n yells '$t'", ch, text, other, merc.TO_VICT)


# --- moves ------------------------------------------------------------------------------------


def move_to(ch: Living, room: Room) -> None:
    """KBK char_from_room, char_to_room."""
    here = ch.in_room
    if here is not None:
        cast("Any", here).get(ch)
    room.put(ch)


def raw_kill(ch: Living, victim: Living) -> None:
    """KBK fight.c raw_kill(ch, victim): ``victim`` dies by ``ch``, with no
    experience for it. KBK's raw_kill_new is not ported yet: this is the
    engine's death, after the death's event (character_died), which the
    pack's ghosts and limits hear."""
    hooks.character_died(victim, ch)
    if victim.in_room is None:
        return  # a handler took it out of the game
    fight.raw_kill(victim)


def wait(ch: Living, beats: int) -> None:
    """KBK tracerah.c WAIT_STATE 618-628: ``ch`` waits at least so many
    beats; one of the highest trust never waits."""
    if ch.trust == merc.MAX_LEVEL:
        beats = 0
    ch.wait = max(ch.wait, beats)


def add_wait(ch: Living, beats: int) -> None:
    """KBK tracerah.c ADD_WAIT_STATE 609-616: so many beats more."""
    wait(ch, ch.wait + beats)


def mob(ch: Living) -> Npc:
    """``ch`` as a mob, for a special procedure's own mob."""
    return cast("Npc", ch)
