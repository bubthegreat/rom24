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

from rom24 import api, const, game_utils, instance, special

if TYPE_CHECKING:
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


def absorbed(ch: Living, victim: Living, name: str) -> bool:
    """KBK magic.c check_absorb: the victim's absorb takes the spell."""
    return cast("bool", api.pack_module("kbk/lib/fight.py").check_absorb(ch, victim, name))


# --- words ------------------------------------------------------------------------------------


def say(ch: Living, text: str) -> None:
    """KBK do_say(ch, text)."""
    _state().do(ch, "say", text)


# --- moves ------------------------------------------------------------------------------------


def mob(ch: Living) -> Npc:
    """``ch`` as a mob, for a special procedure's own mob."""
    return cast("Npc", ch)
