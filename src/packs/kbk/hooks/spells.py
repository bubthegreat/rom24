"""What KBK changes of stock's spells (magic.c) without a copy of them: the
affects they put on, their damage, who may cast them at what (rom24.hooks,
"spells"), and what counts as good and evil. Their numbers (mana, beats,
target, words) are rows of skill_table.json. A spell that does something else
in KBK is in spells/."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal, NamedTuple, cast

from rom24 import api, game_utils, handler_game, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    import types
    from collections.abc import Callable

    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.living import Living


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


@api.hook(api.hooks.alignment_side)
def alignment_side(ch: Living) -> Literal["good", "neutral", "evil"]:
    """KBK merc.h IS_GOOD, IS_EVIL and IS_NEUTRAL 3262-3264: any alignment
    above or below 0."""
    return "good" if ch.alignment > 0 else "evil" if ch.alignment < 0 else "neutral"


# --- who may cast it ------------------------------------------------------------------


@api.hook(api.hooks.spell_stopped)
def spell_stopped(ch: Living, sn: str, target: Living | Items | None) -> Literal[True] | None:
    """KBK's own tests in stock's spells, with their lines in magic.c. (Its
    cure disease also refuses a monk, a class that KBK has not.)"""
    at = cast("Living", target) if target is not None and not target.is_item else None  # Living: no item
    listener, text = ch, ""
    if sn == "detect hidden":
        text = "That's not a spell!"  # spell_null 4358: KBK has it as a skill (the command detect)
    elif sn == "bless" and at is None:
        text = "Uh, what are you thinking?"  # 1208
    elif sn == "invisibility":  # 4078-4087
        if ch.is_affected("faerie fog") or ch.is_affected("faerie fire"):
            text = "You can't turn invisible while revealed."
        elif at is None:
            text = "You must be crazy."
    elif sn == "lightning bolt" and ch.is_affected("grounding"):
        text = "The electricity fizzles at your feet."  # 4187
    elif sn == "fly" and ch.is_affected("bolo toss") and at is not None and not at.is_affected(AffectFlag.FLYING):
        text = "Your magic cannot overcome the weight of the bolo twisted around your torso."  # 3427: after "already airborne"
    elif sn == "protection evil" and at is not None and at.is_evil():
        listener, text = at, "Your soul rejects the purity."  # 4586
    elif sn == "protection good" and at is not None and at.is_good():
        listener, text = at, "Your soul rejects the corruption."  # 4626
    elif sn == "dispel evil" and at is not None:  # 2705-2709: stock's "Mota protects $N."
        struck = ch if not ch.is_npc() and ch.is_evil() else at
        if struck.is_good():
            handler_game.act("$N is protected.", ch, None, struck, merc.TO_ROOM)
            return True
    if not text:
        return None
    listener.send(text + "\n")
    return True


# --- the affects ----------------------------------------------------------------------


class Change(NamedTuple):
    """What KBK changes of an affect: what `affects` says it does, and its
    kind (None: a communer's supplication, else a spell: state.spell_aftype)."""

    msg: str = ""
    aftype: int | None = None


AFT_SPELL, AFT_COMMUNE = 0, 4  # lib/state.py's, which a table here cannot reach
AFFECTS = {
    "armor": Change(),
    "bless": Change(aftype=AFT_COMMUNE),
    "change sex": Change("modifies anatomy", AFT_SPELL),
    "detect evil": Change("allows you to distinguish evil hearts", AFT_COMMUNE),
    "detect good": Change("allows you to distinguish light-hearts"),
    "detect invis": Change("grants the ability to detect the invisible"),
    "detect magic": Change("grants the ability to detect magical auras"),
    "fly": Change("grants flight"),
    "frenzy": Change(aftype=AFT_COMMUNE),
    "giant strength": Change(),
    "invisibility": Change("grants invisibility", AFT_SPELL),
    "pass door": Change("grants the ability to pass through doors"),
    "protection evil": Change(),
    "protection good": Change(),
    "shield": Change("reduces damage taken by 5%"),
    "stone skin": Change("reduces damage taken by 20%"),
}
AC_PER_ONE_PERCENT_DECREASE_DAMAGE = -75  # KBK merc.h 1244


@api.hook(api.hooks.spell_affects)
def spell_affects(ch: Living, sn: str, target: Living | Items, paf: AFFECT_DATA) -> list[AFFECT_DATA] | None:
    """KBK's kind and words of each affect, and its own strength: an armor of
    1%, a shield and a stone skin that take a share of the damage (no armor),
    a giant's blows, a protection that says what it does."""
    change = AFFECTS.get(sn)
    if change is None:
        return None
    state = _state()
    held = state.affect(paf)
    held.aftype = state.spell_aftype(ch) if change.aftype is None else change.aftype
    held.affect_list_msg = change.msg
    if sn == "armor":
        paf.modifier = AC_PER_ONE_PERCENT_DECREASE_DAMAGE
    elif sn in ("shield", "stone skin"):
        paf.location, paf.modifier = merc.APPLY_NONE, 0
        if sn == "shield":
            paf.duration = 14 + paf.level
    elif sn == "bless" and paf.level < 8:
        paf.modifier = 1 if paf.location == merc.APPLY_HITROLL else -1
    elif sn == "frenzy" and paf.location == merc.APPLY_AC:
        paf.modifier = 150
    elif sn == "giant strength":
        handler = api.pack_module("kbk/lib/sys_handler.py")
        return [
            paf,
            handler.init_affect(
                sn, paf.level, paf.duration, location=state.APPLY_ENHANCED_MOD, modifier=2, aftype=held.aftype
            ),
        ]
    elif sn in ("protection evil", "protection good"):
        handler = api.pack_module("kbk/lib/sys_handler.py")
        msg = "reduces damage from %s opponents by 25%%" % sn.split()[1]
        return [
            paf,
            handler.init_affect(sn, paf.level, paf.duration, bitvector=paf.bitvector, aftype=held.aftype, msg=msg),
        ]
    return [paf]


# --- the damage -----------------------------------------------------------------------

# KBK magic.c spell_shocking_grasp: stronger than stock's at levels 4 to 6.
_GRASP = {4: 16, 5: 18, 6: 20}


@api.hook(api.hooks.spell_damage)
def spell_damage(ch: Living, victim: Living, sn: str, level: int, roll: Callable[[], int]) -> int | None:
    """KBK's dice of stock's spells, and what spellcraft adds (check_spellcraft
    draws a number, before the dice or after, as KBK's C does)."""
    magic = api.pack_module("kbk/lib/magic.py")
    if sn in ("magic missile", "lightning bolt"):
        dam = roll()
        return dam + level if magic.check_spellcraft(ch, sn) else dam
    if sn == "chill touch":
        dam = roll() * 2
        return dam * 2 if magic.check_spellcraft(ch, sn) else dam
    if sn == "shocking grasp":
        most = _GRASP.get(level)
        return game_utils.number_range(most // 2, most * 2) if most else roll()
    if sn == "acid blast":
        return (
            cast("int", magic.spellcraft_dam(level, 9)) if magic.check_spellcraft(ch, sn) else game_utils.dice(level, 8)
        )
    if sn == "flamestrike":
        return (
            cast("int", magic.spellcraft_dam(6 + game_utils.c_div(level, 2), 8))
            if magic.check_spellcraft(ch, sn)
            else roll()
        )
    if sn in ("acid breath", "lightning breath"):
        return min(ch.hit // 9 + game_utils.dice(level, 4 if sn == "acid breath" else 5), ch.hit)
    return None
