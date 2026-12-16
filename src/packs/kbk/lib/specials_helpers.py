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

from rom24 import api, const, game_utils, instance, merc, special

if TYPE_CHECKING:
    from rom24.const import SpellFun
    from rom24.handler_npc import Npc
    from rom24.living import Living


def _state() -> Any:  # noqa: ANN401 the module lib/state.py
    return api.pack_module("kbk/lib/state.py")


# --- who is here ------------------------------------------------------------------------------


def present(ch: Living) -> bool:
    """``ch`` is still in the game (not extracted by a blow of the loop)."""
    return ch.instance_id in instance.characters and ch.in_room is not None


def attacker(ch: Living, bits: int = 2) -> Living | None:
    """KBK special.c's usual pick: the first in the room who fights ``ch``
    and wins ``number_bits(bits) == 0``. Only those who fight ``ch`` draw."""
    for vch in cast("list[Living]", _state().people(ch.in_room)):
        if vch.fighting is ch and game_utils.number_bits(bits) == 0:
            return vch
    return None


def first_attacker(ch: Living) -> Living | None:
    """KBK special.c's other pick: the first in the room who fights ``ch``
    (no draw)."""
    return next((vch for vch in _state().people(ch.in_room) if vch.fighting is ch), None)


def last_fought(ch: Living) -> Living | None:
    """KBK ch->last_fought (sections.py Char.last_fought, an instance id). KBK
    sets it in violence_update (fight.c 247); a character taken out of the
    game is none."""
    return cast("Living | None", _state().by_id(_state().char(ch).last_fought))


def same_cabal(ch: Living, victim: Living) -> bool:
    """KBK ``ch->cabal == victim->cabal`` (0 == 0 for two of no cabal)."""
    state = _state()
    return cast("bool", state.char(ch).cabal == state.char(victim).cabal)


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


def myell(ch: Living, text: str) -> None:
    """KBK act_comm.c do_myell 1358-1413: a yell that the game makes, heard
    in the area; an enforcer hears it "in panic" (lib/extra_helpers.py, the
    one port of it)."""
    api.pack_module("kbk/lib/extra_helpers.py").myell(ch, text)


# --- moves ------------------------------------------------------------------------------------


def raw_kill(ch: Living, victim: Living) -> None:
    """KBK fight.c raw_kill(ch, victim): ``victim`` dies by ``ch``, with no
    experience for it: KBK's death (lib/fight.py raw_kill)."""
    api.pack_module("kbk/lib/fight.py").raw_kill(ch, victim)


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
