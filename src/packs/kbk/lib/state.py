"""KBK's state of a character and an affect, and the small lookups that KBK's
code uses everywhere. Shared code of the pack (README, "Shared code"): get it
with ``api.pack_module("kbk/lib/state.py")`` inside the function that uses it.

    state = api.pack_module("kbk/lib/state.py")
    state.char(ch).dam_mod -= 20          # KBK char_data and pc_data
    state.affect(paf).aftype = state.AFT_MALADY
    if state.skill(ch, "enhanced damage II") > 0: ...
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast

from rom24 import api, const, flags, instance, merc

if TYPE_CHECKING:
    import enum

    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.living import Living

# KBK merc.h AFT_*: what kind of thing an affect is (affect.aftype).
AFT_SPELL, AFT_SKILL, AFT_POWER, AFT_MALADY, AFT_COMMUNE, AFT_INVIS = range(6)
# KBK tables.c hometown_table: a character's hometown is its number here.
HOMETOWNS = ("", "Midgaard", "New Thalos", "Arkham", "Naiadia", "Asgard")
# KBK merc.h WEAPON_*: a weapon's value[0] as KBK numbers it (warrior_specs).
WEAPON_NAMES = ("weapon", "sword", "dagger", "spear", "mace", "axe", "flail", "whip", "polearm", "staff", "hand to hand")
DED_TWOHAND, DED_SHIELD = 1, 2  # pc_data dedication
# KBK merc.h APPLY_*: the locations of KBK's affects that stock lacks.
APPLY_REGENERATION, APPLY_DAM_MOD, APPLY_ATTACK_MOD, APPLY_ENHANCED_MOD, APPLY_SIZE = 27, 28, 29, 30, 31
# KBK tables.c apply_locations: how `affects` names a location.
APPLY_NAMES = {
    0: "none", 1: "strength", 2: "dexterity", 3: "intelligence", 4: "wisdom", 5: "constitution", 6: "sex",
    7: "class", 9: "age", 10: "none", 11: "none", 12: "mana", 13: "health", 14: "moves", 15: "none", 16: "none",
    17: "armor class", 18: "hitroll", 19: "damroll", 20: "saves", 21: "save vs rod", 22: "save vs petrification",
    23: "save vs breath", 24: "save vs spell", 25: "none", 27: "regeneration", 28: "% damage received",
    30: "% damage dealt", 29: "number of attacks", 31: "size",
}


def char(ch: Living) -> Any:  # noqa: ANN401 sections.py's Player or Mob: both are Char, whose fields are KBK's char_data
    """KBK's char_data of a player or a mob (sections.py Char); of a player,
    also its pc_data (Player)."""
    return cast("Pc | Npc", ch).packs["kbk"]


def affect(paf: AFFECT_DATA) -> Any:  # noqa: ANN401 sections.py's Affect
    """KBK's part of an affect: aftype, name, owner_name, affect_list_msg,
    dispel_at_death, strippable, wait (sections.py Affect)."""
    return paf.packs["kbk"]


def original_name(ch: Living) -> str:
    """KBK ch->original_name: one's own name, whatever a disguise or a cloak
    shows (the engine's true_name)."""
    return ch.true_name


CLOAKED_NAME = "cloaked figure"  # KBK act_move.c 3448, comm.c 2532


def cloak(ch: Living) -> None:
    """KBK act_move.c do_cloak 3419-3452 and comm.c 2499-2537: the cloak's
    affects, and the name "cloaked figure"; the true name stays."""
    from rom24 import handler_game

    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS, type="cloak", level=ch.level, duration=-1, location=merc.APPLY_NONE, modifier=0,
        bitvector=flags.AffectFlag.SNEAK,
    )
    affect(af).aftype = AFT_POWER
    affect(af).affect_list_msg = "grants silent movement and a shrouded disguise"
    ch.affect_add(af)
    affect(af).affect_list_msg = ""
    for location, modifier in (
        (merc.APPLY_HIT, ch.level * 5),
        (merc.APPLY_MOVE, ch.level * 2),
        (merc.APPLY_MANA, ch.level * 2),
        (merc.APPLY_DAMROLL, 5),
        (merc.APPLY_HITROLL, 5),
    ):
        af.location, af.modifier = location, modifier
        ch.affect_add(af)
    ch.true_name = ch.true_name  # the name of its file, before it changes
    ch.name = CLOAKED_NAME
    char(ch).cloaked = 1


def do_cloak(ch: Living, arg: str) -> None:
    """KBK act_move.c do_cloak 3394-3460: uncovers one who is cloaked (with
    no word when ``arg`` is "auto"), else tries to cloak."""
    from rom24 import game_utils

    if ch.is_affected("cloak"):
        ch.affect_strip("cloak")
        ch.name = ch.true_name
        if ch.is_affected("eye of the predator"):
            ch.affect_strip("eye of the predator")
        if arg.lower() != "auto":
            ch.send("You throw your cloak to the side, exposing yourself.\n")
        char(ch).cloaked = 0
        return
    if game_utils.number_percent() < ch.get_skill("cloak"):
        cloak(ch)
        improve(ch, "cloak", True, 6)
        ch.send("You cloak your presence.\n")
    else:
        improve(ch, "cloak", False, 3)
        ch.send("You fail to cloak yourself.\n")


def own_name_back(ch: Living, paf: AFFECT_DATA) -> None:
    """KBK handler.c affect_remove 1590-1596: the end of a disguise, or of
    any affect of the cloak, gives one's own name back; the cloak's also
    ends the cloaked state."""
    if paf.type == "disguise":
        ch.name = ch.true_name
    elif paf.type == "cloak":
        ch.name = ch.true_name
        char(ch).cloaked = 0


def by_name(name: str) -> Living | None:
    """KBK lookup.c find_char_by_name: the player (else the mob) of that name."""
    if not name:
        return None
    found = [ch for ch in instance.characters.values() if original_name(ch).lower() == name.lower()]
    return next((ch for ch in found if ch.is_pc), found[0] if found else None)


def skill(ch: Living, name: str) -> int:
    """KBK get_skill: 0 for a skill that is not here yet (the engine's
    get_skill would log each such name as a bug)."""
    return ch.get_skill(name) if name in const.skill_table else 0


def improve(ch: Living, name: str, success: bool, multiplier: int) -> None:
    """KBK check_improve: a player may learn from it; a mob never does."""
    if ch.is_pc and name in const.skill_table:
        cast("Pc", ch).check_improve(name, success, multiplier)


def flag[F: enum.IntFlag](family: type[F], name: str) -> F:
    """A flag of KBK's by its name; nothing (0) while no file adds it."""
    return flags.lookup(family, name) or family(0)


def weapon_stat(weapon: Items, name: str) -> bool:
    """KBK IS_WEAPON_STAT, by the flag's name: "sharp", "shadowbane"."""
    return bool(weapon.weapon_flags & flag(flags.WeaponFlag, name))


def hitroll(ch: Living) -> int:
    """KBK merc.h GET_HITROLL: one's hitroll alone (stock adds strength)."""
    return ch.hitroll


def damroll(ch: Living) -> int:
    """KBK merc.h GET_DAMROLL: one's damroll alone (stock adds strength)."""
    return ch.damroll


def second_weapon(ch: Living) -> Items | None:
    """What ``ch`` wields in its second hand (KBK WEAR_DUAL_WIELD). The
    engine has no such place: the weapon is carried, and the section keeps
    its id (Char.dual_wield)."""
    number = cast("int", char(ch).dual_wield)
    if not number or number not in ch.inventory or number not in instance.items:
        return None
    weapon = instance.items[number]
    return None if weapon.equipped_to else weapon


def count_hands(ch: Living) -> int:
    """KBK tracerah.c count_hands: the hands that hold something. A two-handed
    weapon (for one smaller than large), a staff, a polearm or a spear takes
    both."""
    count = 0
    if ch.get_eq("light"):
        count += 1
    weapon = ch.get_eq("main_hand")
    if weapon:
        count += 1
        kind = weapon.value[0]
        if (ch.size < merc.SIZE_LARGE and weapon.weapon_flags & flags.WeaponFlag.TWO_HANDED) or kind in (
            "staff", "polearm", "spear",
        ):
            count += 1
    count += bool(ch.get_eq("held")) + bool(ch.get_eq("off_hand")) + bool(second_weapon(ch))
    return count


def is_good(ch: Living) -> bool:
    """KBK merc.h IS_GOOD: any alignment above 0 (stock: 350 and up)."""
    return ch.alignment >= 1


def is_evil(ch: Living) -> bool:
    """KBK merc.h IS_EVIL: any alignment below 0 (stock: -350 and down)."""
    return ch.alignment <= -1


def mob_vnum(ch: Living) -> int:
    """A mob's index vnum (ch->pIndexData->vnum); a player's 0."""
    return cast("int", getattr(ch, "vnum", 0)) if ch.is_npc() else 0


def cabal_guard(ch: Living) -> bool:
    """KBK merc.h IS_CABAL_GUARD: a mob with the inner_guardian flag."""
    return bool(ch.is_npc() and ch.act & flag(flags.ActFlag, "inner_guardian"))


def cabal_outer_guard(ch: Living) -> bool:
    """KBK merc.h IS_CABAL_OUTER_GUARD: a mob with the outer_guardian flag."""
    return bool(ch.is_npc() and ch.act & flag(flags.ActFlag, "outer_guardian"))


def cabal_down(ch: Living, cabal: str, show: bool) -> bool:
    """KBK act_obj.c cabal_down_new: whether ``ch``'s cabal has lost its
    power (lib/cabals_helpers.py)."""
    return cast("bool", api.pack_module("kbk/lib/cabals_helpers.py").cabal_down(ch, cabal, show))
