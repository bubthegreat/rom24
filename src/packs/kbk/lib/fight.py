"""KBK's combat core (KBK fight.c): damage and the blows of a round.

Shared code of the pack. A KBK skill or spell gets it at the time it runs:

    fight = api.pack_module("kbk/lib/fight.py")
    fight.damage(ctx.ch, victim, dam, ctx.sn, api.DAM_FIRE)
    fight.damage_new(ch, victim, dam, "bash", api.DAM_BASH, True, fight.HIT_UNBLOCKABLE, 0, fight.HIT_NOMULT, "bash")
    fight.one_hit_new(ch, victim, api.TYPE_UNDEFINED, fight.HIT_NOSPECIALS, fight.HIT_UNBLOCKABLE, 0, 150, "lunge")

The engine asks this module too (hooks/combat.py): every fight.damage of the
engine and of core's spells is KBK's ``damage``, and every round of a fight
KBK's ``multi_hit``.

A ``dt`` is a skill's name ("bash"), a blow (merc.TYPE_HIT and up, the
attack's number in attack_table.json) or merc.TYPE_UNDEFINED; KBK's numbers
for skills are names here. Where KBK's C reads a skill or an affect that is
not here yet, it reads 0 or nothing (state.skill), so those parts wait for
their skill. The defenses that KBK's own skills give (parry, dodge, shield
block, spin, distance and the rest) are in ``defended``, KBK's own.

The arithmetic is KBK's: C's int and float rules (``times``, ``times_f``),
checked against KBK's C compiled with gcc (tests/in_game/test_combat.py).
"""

from __future__ import annotations

import struct
from typing import TYPE_CHECKING, Any, cast

from rom24 import (
    api,
    const,
    effects,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    handler_magic,
    instance,
    merc,
    state_checks,
)
from rom24.flags import ActFlag, AffectFlag, ImmFlag, OffFlag, WeaponFlag, WizFlag
from rom24.game_utils import c_div
from rom24.miniboa import terminal

if TYPE_CHECKING:
    import types

    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.living import Living

# KBK merc.h 1964-1973: what one_hit_new and damage_new are told.
HIT_UNBLOCKABLE, HIT_BLOCKABLE = False, True
HIT_NOSPECIALS, HIT_SPECIALS = False, True
HIT_NOMULT = 1  # a multiplier of 1 is none; another is a percent (115: 15% more, near enough)
HIT_NOADD = 0
SINGULAR, PLURAL = False, True
DAM_NOT_POSSESSIVE, DAM_POSSESSIVE = False, True
TYPE_TRUESTRIKE = -3  # a dt: a blow that strikes true
DAM_TRUESTRIKE = 20  # a damage type that no armor, sanctuary or skin lessens
MAX_DAMAGE_MESSAGE = 63
DAM_EARTH, DAM_WIND = 21, 22  # KBK merc.h 982-983: damage types the engine lacks
CAP = 3000  # KBK's "residual loopholes": no blow deals more
IMPERIAL_OFFENSE, IMPERIAL_NONE, IMPERIAL_DEFENSE = 1, 0, -1
DARKSHOUT_MEPHISTOPHELES = 4
OBJ_VNUM_AVENGER, OBJ_VNUM_DRAGONPLATE = 2906, 4506
MOB_VNUM_CENTURION = 8102
# KBK fight.c con_multiplier: constitution to the share of damage it lets through.
CON_SHARE = {
    25: 0.955,
    24: 0.96,
    23: 0.965,
    22: 0.97,
    21: 0.975,
    20: 0.98,
    19: 0.985,
    18: 0.99,
    17: 0.995,
    16: 1,
    15: 1.02,
    14: 1.04,
    13: 1.06,
    12: 1.08,
    11: 1.1,
    10: 1.12,
    9: 1.14,
    8: 1.16,
    7: 1.18,
    6: 1.2,
    5: 1.22,
    4: 1.24,
    3: 1.26,
    2: 1.35,
    1: 1.45,
}
# What damage dealt by these makes no one pause (dam_message).
NO_PAUSE = ("poison", "plague", "hunger", "dehydrated")


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


# --- C's arithmetic ---------------------------------------------------------------


def f32(x: float) -> float:
    """``x`` as a C float."""
    return cast("float", struct.unpack("f", struct.pack("f", x))[0])


def times(dam: int, factor: float) -> int:
    """C ``dam *= factor`` for an int and a double: truncated toward 0."""
    return int(dam * factor)


def times_f(dam: int, factor: float) -> int:
    """C ``dam *= factor`` for an int and a float: reckoned in single precision."""
    return int(f32(f32(dam) * f32(factor)))


def con_multiplier(con: int, dam: int) -> int:
    """KBK fight.c con_multiplier 1328-1413: constitution lets more or less of
    the damage through; below 1 it is doubled."""
    return int(f32(f32(dam) * CON_SHARE.get(con, 2)))


def reduced(dam: int) -> int:
    """KBK fight.c damage_newer 1557-1563: of damage past 85, 80% counts."""
    if dam > 85:
        dam = c_div((dam - 85) * 8, 10) + 85
    return dam


def is_blow(dt: int | str) -> bool:
    """``dt >= TYPE_HIT || dt == gsn_dual_wield``: a weapon's blow."""
    return dt == "dual wield" or (isinstance(dt, int) and dt >= merc.TYPE_HIT)


# --- damage ----------------------------------------------------------------------------


def damage(ch: Living, victim: Living, dam: int, dt: int | str, dam_type: int, show: bool = True) -> bool:
    """KBK fight.c damage and damage_old 1318-1326: a blockable hit, with no
    addition, no multiplier and the usual noun."""
    return damage_new(ch, victim, dam, dt, dam_type, show, HIT_BLOCKABLE, HIT_NOADD, HIT_NOMULT, None)


def damage_new(
    ch: Living,
    victim: Living,
    dam: int,
    dt: int | str,
    dam_type: int,
    show: bool,
    blockable: bool,
    addition: int,
    multiplier: int,
    dnoun: str | None,
) -> bool:
    """KBK fight.c damage_new 1929-1932: damage_newer, plural, with ``ch``'s name."""
    return damage_newer(
        ch, victim, dam, dt, dam_type, show, blockable, addition, multiplier, dnoun, PLURAL, DAM_POSSESSIVE, None, False
    )


def named_blow(ch: Living, victim: Living, dam: int, dam_type: int, noun: str, multiplier: int = HIT_NOMULT) -> bool:
    """KBK damage_new(ch, victim, dam, TYPE_UNDEFINED, dam_type, TRUE,
    HIT_UNBLOCKABLE, HIT_NOADD, multiplier, noun), as its progs and special
    procedures call it. No defense stops it, and as it has a noun, is_safe is
    not asked."""
    return damage_new(
        ch, victim, dam, merc.TYPE_UNDEFINED, dam_type, True, HIT_UNBLOCKABLE, HIT_NOADD, multiplier, noun
    )


def damage_newer(
    ch: Living,
    victim: Living,
    dam: int,
    dt: int | str,
    dam_type: int,
    show: bool,
    blockable: bool,
    addition: int,
    multiplier: int,
    dnoun: str | None,
    plural: bool,
    show_name: bool,
    by_affect: AFFECT_DATA | None,
    keep_invisible: bool,
) -> bool:
    """KBK fight.c damage_newer 1433-1927. True when the victim was hurt.

    ``addition`` is added and ``multiplier`` (not HIT_NOMULT) multiplies after
    the cap; ``dnoun`` names the attack in the message (one that ends in "*"
    starts no fight); ``plural`` picks "burn" or "burns"; ``show_name``
    "Bob's fireball" over "The fireball"; ``by_affect``: an affect (poison)
    deals it, and a kill counts for its owner; ``keep_invisible``: the
    attacker stays hidden."""
    state = _state()
    # Not KBK's: a blow that was to hurt does 1 at least. Each cut drops a
    # fraction, and at the low levels (no one had them in KBK) nothing was left.
    least = int(dam > 0 and is_blow(dt))
    dam = con_multiplier(victim.stat(merc.STAT_CON), dam)
    dam = max(least, api.hooks.armor_cut(victim, dam, dam_type))  # KBK's: hooks/armor.py

    owner = None
    if by_affect:
        owner = state.owner(by_affect)
        ch = victim
    if victim.position == merc.POS_DEAD:
        return False
    if ch.is_npc() and spellbaned(ch, victim, dt):
        return False
    if ch.is_affected("valiant wrath"):
        dnoun = "valiant wrath"
        if isinstance(dt, int):
            dt += merc.DAM_SOUND  # KBK adds a damage type to the attack's number
    if state.skill(ch, "elemental affinity") > 75:
        dam = c_div(23 * dam, 20)
    if not dnoun and fight.is_safe(ch, victim):
        return False

    if dam > CAP and isinstance(dt, int) and dt >= merc.TYPE_HIT:
        dam = CAP
    dam += addition
    if multiplier != HIT_NOMULT:
        dam = times(dam, multiplier / 100.1)
    if ch.is_pc and ch.act & state.flag(api.PlrFlag, "moron"):
        dam = times(dam, 0.5)

    quiet = bool(dnoun) and dnoun.endswith("*")  # an attack named so starts no fight
    if victim != ch and ch.in_room == victim.in_room:
        fight.check_killer(ch, victim)
        if victim.position > merc.POS_STUNNED and not (
            (ch.is_same_group(victim) or fight.is_safe(ch, victim)) and quiet
        ):
            if not victim.fighting:
                fight.set_fighting(victim, ch)
            if victim.timer <= 4:
                victim.position = merc.POS_FIGHTING
        if victim.position > merc.POS_STUNNED and not ch.fighting:
            if not ((ch.is_same_group(victim) or fight.is_safe(ch, victim)) and quiet):
                fight.set_fighting(ch, victim)
        if victim.master == ch.instance_id and not quiet:
            handler_ch.stop_follower(victim)

    if is_blow(dt) and ch != victim and blockable and ch.in_room == victim.in_room and dam > 0:
        if defended(ch, victim, dt):
            return False

    if state.char(ch).enhanced_dam_mod >= 0:
        dam = times_f(dam, f32(f32(state.char(ch).enhanced_dam_mod) / f32(100)))
    if victim.is_affected("static charge"):
        victim.affect_strip("static charge")
        damage(victim, ch, victim.level * game_utils.number_range(6, 8), "static charge", merc.DAM_LIGHTNING, True)
    dam = reduced(dam)
    # soul channel: KBK counts its levels from 0 to 0, so it changes nothing.
    dam = max(least, lessened(ch, victim, dam, dam_type))
    if check_ward_diminution(victim, ch, dam, dam_type, dt):
        dam = 1
    if not keep_invisible:
        reveal(ch)
    if dam > 1 and victim.is_affected(AffectFlag.SANCTUARY) and dam_type != DAM_TRUESTRIKE:
        dam = c_div(dam, 2) if not victim.is_affected("shroud") else times(dam, 0.4)

    immune = False
    if check_absorb(ch, victim, dt):
        return False
    resists = victim.check_immune(dam_type)
    if resists == merc.IS_IMMUNE:
        immune, dam = True, 0
    elif resists == merc.IS_RESISTANT:
        dam -= c_div(dam, 3)
    elif resists == merc.IS_VULNERABLE:
        dam += c_div(dam, 4)
    vnum = state.mob_vnum(victim)
    if 28003 < vnum < 28012 and not victim.is_affected(AffectFlag.SANCTUARY):  # the Obsidian Palace
        dam = c_div(dam, 2)
    if vnum == 28006 and dam > 10 and dam_type != merc.DAM_MENTAL:
        dam = game_utils.number_range(5, 25)
    wield = state.second_weapon(ch) if dt == "dual wield" else ch.get_eq("main_hand")
    if wield and victim.vuln_flags & ImmFlag.IRON and wield.material == "iron":
        dam += c_div(dam, 3)
    if wield and victim.vuln_flags & ImmFlag.SILVER and wield.material == "silver":
        dam += c_div(dam, 3)
    dam = transferred(ch, victim, dam, dt, dam_type)

    if show:
        dam_message(ch, victim, dam, dt, immune, dnoun, plural, show_name)
    if is_blow(dt) and ch != victim and victim.is_affected("self immolation") and dam > 0:
        handler_game.act("$N is burned by the flames engulfing $n!", victim, None, ch, merc.TO_NOTVICT)
        handler_game.act("$N is burned by the flames engulfing you!", victim, None, ch, merc.TO_CHAR)
        handler_game.act("You are burned by the flames engulfing $n!", victim, None, ch, merc.TO_VICT)
        damage(victim, ch, game_utils.number_range(20, 60), "flames", merc.DAM_FIRE, True)
    if dam <= 0:
        return False
    hurt(ch, victim, dam, dam_type)
    return after(ch, victim, dam, dt, owner)


def lessened(ch: Living, victim: Living, dam: int, dam_type: int) -> int:
    """KBK fight.c damage_newer 1565-1620: the skins, shields, rage, the
    protections and the gear that change damage, and the victim's dam_mod."""
    state = _state()
    true = dam_type == DAM_TRUESTRIKE
    for name, share in (("stone skin", 0.8), ("wraithform", 0.65), ("shield", 0.95), ("barrier", 0.5), ("aura", 0.7)):
        if victim.is_affected(name) and not true:
            dam = times(dam, share)
    if ch.is_affected("rage") and not true:
        dam = times(dam, 1.25)
    if (
        dam > 1
        and (
            (victim.is_affected(AffectFlag.PROTECT_EVIL) and ch.is_evil())
            or (victim.is_affected(AffectFlag.PROTECT_GOOD) and ch.is_good())
        )
        and not true
    ):
        dam -= c_div(dam, 4)
    if _vnum(ch.get_eq("body")) == OBJ_VNUM_DRAGONPLATE and not victim.is_affected(AffectFlag.SANCTUARY) and not true:
        dam = times(dam, 0.75)
    if _vnum(victim.get_eq("about_body")) == 28015:  # an armored carapace
        dam = times(dam, 0.6)
    if _vnum(victim.get_eq("body")) == 28017 and dam_type in (merc.DAM_HOLY, merc.DAM_NEGATIVE):  # aura of darkness
        dam = times(dam, 0.4)
    if _vnum(victim.get_eq("waist")) == 28016 and dam_type == merc.DAM_FIRE:  # a fire demon's belt
        dam = times(dam, 0.4)
    dam_mod = cast("int", state.char(victim).dam_mod)
    return times(dam, 0.2) if dam_mod < 20 else times(dam, dam_mod / 100.01)


def _vnum(obj: Items | None) -> int:
    return obj.vnum if obj else 0


def transferred(ch: Living, victim: Living, dam: int, dt: int | str, dam_type: int) -> int:
    """KBK fight.c damage_newer 1665-1683: a divine transferrer gives half to
    the one it is bound to, if that one is here."""
    state = _state()
    paf = state_checks.affect_find(victim.affected, "divine transferrer")
    if not paf:
        return dam
    other = state.owner(paf)
    if other and other.in_room == ch.in_room and other.is_affected("divine transferree"):
        damage_newer(
            ch,
            other,
            c_div(dam, 2),
            dt,
            dam_type,
            True,
            HIT_UNBLOCKABLE,
            HIT_NOADD,
            HIT_NOMULT,
            "the divine transferrance",
            PLURAL,
            DAM_NOT_POSSESSIVE,
            None,
            False,
        )
        dam = c_div(dam, 2)
    return dam


def hurt(ch: Living, victim: Living, dam: int, dam_type: int) -> None:
    """KBK fight.c damage_newer 1709-1772: the blow lands. A mana shield takes
    it while it can; fire and acid leave wounds that regeneration does not
    heal; an immortal keeps 1 hit point."""
    state = _state()
    if victim.is_affected("mana shield") and victim.mana > dam:
        victim.mana -= dam
    elif victim.is_affected("mana shield"):
        handler_game.act(
            "Your mana shield cannot withstand the force of $n's attack and shatters!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act("The mana shield around $N crumbles under your attack!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("The mana shield around $N crumbles under $n's attack!", ch, None, victim, merc.TO_NOTVICT)
        victim.hit -= dam - victim.mana
        victim.mana = 0
        victim.affect_strip("mana shield")
        timer = handler_game.AFFECT_DATA(type="mental exhaustion", duration=c_div(ch.level, 5))
        state.affect(timer).aftype = state.AFT_MALADY
        state.affect(timer).affect_list_msg = "prevents usage of mana shield"
        victim.affect_add(timer)
    else:
        victim.hit -= dam
    held = state.char(victim)
    if dam_type in (merc.DAM_FIRE, merc.DAM_ACID):
        held.noregen_dam += dam
    held.noregen_dam = min(held.noregen_dam, victim.max_hit)
    if victim.is_pc and victim.level >= merc.LEVEL_IMMORTAL and victim.hit < 1:
        victim.hit = 1
    fight.update_pos(victim)
    fight.tell_wounds(victim, dam)
    if not state_checks.IS_AWAKE(victim) and ch != victim:
        fight.stop_fighting(victim, False)


def after(ch: Living, victim: Living, dam: int, dt: int | str, owner: Living | None) -> bool:
    """KBK fight.c damage_newer 1777-1925: a death, or a flight."""
    if victim.position == merc.POS_DEAD:
        fight.slain(owner or ch, victim)  # the engine's payoff: experience, corpse, the death's hooks
        return True
    if victim == ch or ch.in_room != victim.in_room or dt == "parting blow":
        return True
    if victim.is_npc() and dam > 0 and victim.wait < merc.PULSE_VIOLENCE // 2:
        master = instance.characters.get(victim.master or 0)
        if (
            victim.act & ActFlag.WIMPY and game_utils.number_bits(2) == 0 and victim.hit < c_div(victim.max_hit, 5)
        ) or (
            victim.is_affected(AffectFlag.CHARM)
            and master is not None
            and master.in_room != victim.in_room
            and _state().mob_vnum(victim) != MOB_VNUM_CENTURION
            and dt not in ("parting blow", "cutoff")
        ):
            victim.do_flee("")
    if (
        victim.is_pc
        and 0 < victim.hit <= victim.wimpy
        and victim.wait < merc.PULSE_VIOLENCE // 2
        and dt != "parting blow"
    ):
        victim.do_flee("")
    return True


def raw_kill(ch: Living, victim: Living, cry: bool = True, look: bool = True) -> None:
    """KBK fight.c raw_kill 4362-4365, and raw_kill_new 3964-4360 with its
    deathCry (``cry``) and fLook (``look``): ``victim`` dies at once by
    ``ch``'s deed and looks about where it wakes. The immortals are told
    (4139-4150). No experience: KBK gives that in damage. The
    engine's death, with the pack's answers to it (hooks/skills_fight_death.py,
    ghosts.py): what may stop it, the death's events, the corpse, and what
    comes after. Every death in the pack that KBK's C gives to raw_kill comes
    here; the engine's own raw_kill has none of these events."""
    if fight.is_saved(victim, ch):
        return
    api.hooks.character_died(victim, ch)
    if victim.in_room is None:
        return  # a handler took it out of the game
    killer = api.pack_module("kbk/lib/sys_fight.py").killer_of(ch)
    names = [terminal.as_typed(one.short_descr if one.is_npc() else one.true_name) for one in (victim, killer)]
    handler_game.wiznet(
        "%s died to %s at %s [[room %d]]" % (*names, victim.in_room.name, victim.in_room.vnum),
        None,
        None,
        WizFlag.MOBDEATHS if victim.is_npc() else WizFlag.DEATHS,
        0,
        0,
    )
    held = None if victim.is_npc() else _state().char(victim)
    if held is not None:
        held.look_at_recall = look
    fight.raw_kill(victim, cry=cry, killer=ch)
    api.hooks.character_dead(victim, ch)
    if held is not None:
        held.look_at_recall = True


def damage_calculate(
    ch: Living,
    victim: Living,
    dt: int | str,
    dam_type: int,
    show: bool,
    blockable: bool,
    addition: int,
    multiplier: int,
) -> int:
    """KBK fight.c damage_calculate 1934-2136: the damage a blow of ``ch`` at
    ``victim`` would deal, dealing none (a skill shows it, or uses it)."""
    state = _state()
    wield = ch.get_eq("main_hand")
    sn = ch.get_weapon_sn()
    skill = 20 + ch.get_weapon_skill(sn)
    dam = rolled(ch, wield, sn, skill, kbk_unarmed=False)
    dam = enhanced(ch, dam)
    dam += c_div(state.damroll(ch) * min(100, skill), 100)
    if dam > CAP and isinstance(dt, int) and dt >= merc.TYPE_HIT:
        dam = CAP
    dam += addition
    if multiplier != HIT_NOMULT:
        dam = times(dam, multiplier / 100.1)
    if ch.is_pc and ch.act & state.flag(api.PlrFlag, "moron"):
        dam = times(dam, 0.5)
    if state.char(ch).enhanced_dam_mod >= 0:
        dam = times_f(dam, f32(f32(state.char(ch).enhanced_dam_mod) / f32(100)))
    dam = reduced(dam)
    true = dam_type == DAM_TRUESTRIKE
    for name, share in (("stone skin", 0.8), ("shield", 0.95), ("barrier", 0.5)):
        if victim.is_affected(name) and not true:
            dam = times(dam, share)
    if ch.is_affected("rage") and not true:
        dam = times(dam, 1.25)
    if (
        dam > 1
        and (
            (victim.is_affected(AffectFlag.PROTECT_EVIL) and ch.is_evil())
            or (victim.is_affected(AffectFlag.PROTECT_GOOD) and ch.is_good())
        )
        and not true
    ):
        dam -= c_div(dam, 4)
    if _vnum(ch.get_eq("body")) == OBJ_VNUM_DRAGONPLATE and not victim.is_affected(AffectFlag.SANCTUARY) and not true:
        dam = times(dam, 0.75)
    if _vnum(victim.get_eq("about_body")) == 28015:
        dam = times(dam, 0.6)
    if _vnum(victim.get_eq("body")) == 28017 and dam_type in (merc.DAM_HOLY, merc.DAM_NEGATIVE):
        dam = times(dam, 0.4)
    if _vnum(victim.get_eq("waist")) == 28016 and dam_type == merc.DAM_FIRE:
        dam = times(dam, 0.4)
    if not true:
        dam = times(dam, state.char(victim).dam_mod / 100.01)
    if check_ward_diminution(victim, ch, dam, dam_type, dt):
        dam = 1
    if dam > 1 and victim.is_affected(AffectFlag.SANCTUARY) and not true:
        dam = c_div(dam, 2)
    vnum = state.mob_vnum(victim)
    if 28003 < vnum < 28012 and not victim.is_affected(AffectFlag.SANCTUARY):
        dam = c_div(dam, 2)
    if vnum == 28006 and dam > 10 and dam_type != merc.DAM_MENTAL:
        dam = game_utils.number_range(5, 25)
    wield = state.second_weapon(ch) if dt == "dual wield" else ch.get_eq("main_hand")
    # KBK takes a third off here where damage_newer adds a third: as KBK.
    if wield and victim.vuln_flags & ImmFlag.IRON and wield.material == "iron":
        dam -= c_div(dam, 3)
    if wield and victim.vuln_flags & ImmFlag.SILVER and wield.material == "silver":
        dam -= c_div(dam, 3)
    return dam


# --- the parts of damage that KBK's skills and spells give --------------------------------


def defended(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c damage_newer 1540-1571: the victim's defenses against a
    blow, in KBK's order. Each is KBK's function of that name, below."""
    for check in (
        check_shield_magnetism,
        check_spin,
        check_distance,
        check_ironhands,
        check_unarmed_defense,
    ):
        if check(ch, victim, dt):
            return True
    if check_parry(ch, victim, dt):
        check_restrike(ch, victim)
        return True
    return check_shield_block(ch, victim, dt) or check_dodge(ch, victim, dt) or check_questdodge(ch, victim, dt)


def _ratio(ch: Living, victim: Living) -> float:
    """KBK's "for simplicity" hitrolls (fight.c check_parry 2588-2595 and
    the rest): each at least 1, the attacker's over the defender's, as a C
    float."""
    state = _state()
    mine, theirs = max(state.hitroll(ch), 1), max(state.hitroll(victim), 1)
    return f32(mine / theirs) if theirs < mine else 0.0


def _hit_ratio(chance: float, ch: Living, victim: Living, most: float) -> float:
    """KBK check_parry 2597-2604 and the rest: an attacker with more hitroll
    than the defender raises the chance, by the ratio, at most ``most``."""
    ratio = _ratio(ch, victim)
    if ratio:
        chance = f32(chance * most) if ratio > most else f32(chance * ratio)
    return chance


def imperial_training(ch: Living) -> int:
    """KBK morecabal.c check_imperial_training 1429-1444."""
    return affect_modifier(ch, "imperial training", IMPERIAL_NONE)


def _moron(ch: Living) -> bool:
    return ch.is_pc and bool(ch.act & _state().flag(api.PlrFlag, "moron"))


def weapon_name(kind: object) -> str:
    """KBK handler.c weapon_name_lookup 158-169: a weapon kind's name, or
    "weapon" for one not in weapon_table (exotic)."""
    names = ("sword", "mace", "dagger", "axe", "spear", "flail", "whip", "polearm", "staff", "hand to hand")
    return cast("str", kind) if kind in names else "weapon"


def attack_modifier(ch: Living, dt: int | str) -> int:
    """KBK const.c attack_table[get_attack_number(ch, dt)].modifier: only the
    "infinite" attack (infinite darkness) has one, -30 (get_attack_number
    10191)."""
    wield = _state().second_weapon(ch) if dt == "dual wield" else ch.get_eq("main_hand")
    number = cast("int", wield.value[3]) if wield else ch.dam_type
    if not 0 < number < MAX_DAMAGE_MESSAGE:
        number = 1
    row = const.attack_table.get(number)
    return -30 if row is not None and row.name == "infinite" else 0


# KBK fight.c check_parry 2685-2709, check_shield_block 2948-2992, check_spin
# 3362-3406: what strength and dexterity add.
_PARRY_STR = {25: 10, 24: 8, 23: 6, 22: 4, 21: 3, 20: 2, 19: 1}
_BLOCK_STR = {25: 13, 24: 10, 23: 9, 22: 7, 20: 4, 19: 2}
_BLOCK_DEX = {25: 8, 24: 7, 23: 6, 22: 5, 20: 4, 19: 3}
_SPIN_DEX = {25: 6, 24: 5, 23: 4, 22: 3, 20: 2, 19: 1}
# KBK check_parry 2631-2683: the attacker's weapon, the defender's.
_PARRY_THEIRS = {"sword": 5, "dagger": -5, "mace": -5, "axe": -5, "flail": 10, "whip": 10, "polearm": -5}
_PARRY_MINE = {
    "sword": 10,
    "dagger": -20,
    "spear": 15,
    "staff": 15,
    "mace": -5,
    "axe": -5,
    "flail": -10,
    "whip": -10,
    "polearm": 10,
}


def _graded(chance: float, roll: int, lines: tuple[tuple[str, str], ...]) -> tuple[str, str]:
    """KBK's five messages of a defense, by how far the roll fell short:
    40 and more, 30, 20, 10, less."""
    for most, line in zip((40, 30, 20, 10), lines, strict=False):
        if chance - roll >= most:
            return line
    return lines[-1]


def _blocked(ch: Living, victim: Living, lines: tuple[str, str]) -> None:
    """KBK's act(buf1, ch, 0, victim, TO_VICT); act(buf2, ..., TO_CHAR)."""
    handler_game.act(lines[0], ch, None, victim, merc.TO_VICT)
    handler_game.act(lines[1], ch, None, victim, merc.TO_CHAR)


def check_parry(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c check_parry 2576-2791: ``victim`` parries with its weapon
    (a mob without one at half the chance), by hitroll, haste, size, both
    weapons, flourintine with a sword, imperial training and strength."""
    state = _state()
    if not state_checks.IS_AWAKE(victim):
        return False
    chance = float(c_div(state.skill(victim, "parry"), 2))
    chance = _hit_ratio(chance, ch, victim, 1.25)
    if victim.get_eq("main_hand") is None:
        if not victim.is_npc():
            return False
        chance = f32(chance / 2)
    if victim.is_affected(AffectFlag.BLIND):
        chance = f32(chance * 0.75)
    if victim.is_affected(AffectFlag.HASTE):
        chance += 20
    if ch.is_affected(AffectFlag.HASTE):
        chance -= 15
    chance = f32(chance - 5 * abs(ch.size - victim.size))
    wield = state.second_weapon(ch) if dt == "dual wield" else ch.get_eq("main_hand")
    if wield is not None:
        chance += _PARRY_THEIRS.get(cast("str", wield.value[0]), 0)
    mine = victim.get_eq("main_hand")
    flourintine = 0
    if mine is not None:
        chance += _PARRY_MINE.get(cast("str", mine.value[0]), 0)
        flourintine = int(mine.value[0] == "sword")
    if state.skill(victim, "flourintine") > 0 and flourintine == 1:
        state.improve(victim, "flourintine", True, 1)
        chance += c_div(state.skill(victim, "flourintine"), 7)
    if imperial_training(ch) == IMPERIAL_OFFENSE:
        chance -= 20
    if imperial_training(victim) == IMPERIAL_DEFENSE:
        chance += 20
    if imperial_training(victim) == IMPERIAL_OFFENSE:
        chance -= 20
    if imperial_training(ch) == IMPERIAL_DEFENSE:
        chance += 20
    if _moron(victim):
        chance = f32(chance / 2)
    chance += _PARRY_STR.get(victim.stat(merc.STAT_STR), 0)
    chance += attack_modifier(ch, dt)
    chance = min(f32(chance), 95.0)
    attack = attack_noun(ch, dt)
    roll = game_utils.number_percent()
    if roll >= chance:
        return False
    tool = weapon_name(mine.value[0]) if mine is not None else "hands"
    _blocked(
        ch,
        victim,
        _graded(
            chance,
            roll,
            (
                (
                    "You masterfully deflect $n's %s with your %s." % (attack, tool),
                    "$N masterfully deflects your %s with $S %s." % (attack, tool),
                ),
                (
                    "You gracefully parry $n's %s with your %s." % (attack, tool),
                    "$N gracefully parries your %s with $S %s." % (attack, tool),
                ),
                ("You parry $n's %s with your %s." % (attack, tool), "$N parries your %s with $S %s." % (attack, tool)),
                (
                    "You manage to parry $n's %s with your %s." % (attack, tool),
                    "$N manages to parry your %s with $S %s." % (attack, tool),
                ),
                (
                    "You barely manage to parry $n's %s with your %s." % (attack, tool),
                    "$N barely manages to parry your %s with $S %s." % (attack, tool),
                ),
            ),
        ),
    )
    state.improve(victim, "parry", True, 2)
    return True


def check_shield_block(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c check_shield_block 2903-3067: ``victim`` blocks with its
    shield. A shield of purity helps; a shield of justice hinders, and
    strikes back at 200%."""
    state = _state()
    if not state_checks.IS_AWAKE(victim):
        return False
    if victim.level < state.skill_level(victim, "shield block"):
        return False
    chance = float(c_div(state.skill(victim, "shield block"), 4) + 15)
    chance = _hit_ratio(chance, ch, victim, 1.35)
    if imperial_training(ch) == IMPERIAL_OFFENSE:
        chance -= 10
    if imperial_training(victim) == IMPERIAL_DEFENSE:
        chance += 10
    if imperial_training(victim) == IMPERIAL_OFFENSE:
        chance -= 20
    if imperial_training(ch) == IMPERIAL_DEFENSE:
        chance += 20
    shield = victim.get_eq("off_hand")
    purity = bool(victim.is_affected("shield of purity"))
    justice = bool(victim.is_affected("shield of justice"))
    if purity and shield is not None:
        chance += 30
    if justice and shield is not None:
        chance -= 30
    chance += _BLOCK_STR.get(victim.stat(merc.STAT_STR), 0)
    chance += _BLOCK_DEX.get(victim.stat(merc.STAT_DEX), 0)
    chance = f32(chance)
    if shield is None:
        return False
    roll = game_utils.number_percent()
    if roll >= chance:
        return False
    attack = attack_noun(ch, dt)
    if not purity and not justice:
        lines = ("You block $n's %s with your shield." % attack, "$N shield blocks your %s." % attack)
    elif purity:
        lines = (
            "Your god guides your shield into the path of $n's %s." % attack,
            "$N gracefully deflects your %s with his divine shield." % attack,
        )
    else:
        lines = (
            "Blocking $n's %s with your divine shield, you execute a powerful counterattack!" % attack,
            "Blocking your %s with his divine shield, $N executes a powerful counterattack!" % attack,
        )
    _blocked(ch, victim, lines)
    if justice:
        one_hit_new(
            victim, ch, merc.TYPE_UNDEFINED, HIT_NOSPECIALS, HIT_UNBLOCKABLE, HIT_NOADD, 200, "strike of justice"
        )
    state.improve(victim, "shield block", True, 4)
    return True


def _dex_bonus(dex: int, mid: int, high: tuple[int, int]) -> int:
    """KBK check_dodge 3111-3120 (and its kin): what dexterity adds, in ints:
    nothing to 5, half to 10, two thirds to 15, then ``mid`` (a share of
    dex in tenths), then high[0] * dex / high[1]."""
    if dex <= 5:
        return 0
    if dex <= 10:
        return c_div(dex, 2)
    if dex <= 15:
        return c_div(2 * dex, 3)
    if dex <= 20:
        return c_div(mid * dex, 10)
    return c_div(high[0] * dex, high[1])


def check_dodge(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c check_dodge 3073-3194: ``victim`` dodges, by dexterity,
    hitroll (only one with more than the attacker gains), size, wilderness
    familiarity, imperial training, sight, haste and slow."""
    state = _state()
    if not state_checks.IS_AWAKE(victim):
        return False
    chance = float(c_div(3 * state.skill(victim, "dodge"), 10))
    dex, dexa = victim.stat(merc.STAT_DEX), ch.stat(merc.STAT_DEX)
    mine, theirs = max(state.hitroll(victim), 1), max(state.hitroll(ch), 1)
    if mine > theirs:
        ratio = f32(mine / theirs)
        chance = f32(chance * 1.5) if ratio > 1.5 else f32(chance * ratio)
    chance += _dex_bonus(dex, 10, (3, 2))
    chance += dex - dexa
    chance += (ch.size - victim.size) * 5
    fam = state.skill(victim, "wilderness familiarity")
    if fam > 0 and api.pack_module("kbk/lib/sys_world.py").in_wilderness(victim):
        chance += c_div(fam, 2)
    if imperial_training(ch) == IMPERIAL_OFFENSE:
        chance -= 20
    if imperial_training(ch) == IMPERIAL_DEFENSE:
        chance += 20
    if imperial_training(victim) == IMPERIAL_OFFENSE:
        chance -= 20
    if imperial_training(victim) == IMPERIAL_DEFENSE:
        chance += 20
    chance = f32(chance)
    if not victim.can_see(ch):
        chance = f32(chance / 2)
    if _moron(victim):
        chance = f32(chance / 2)
    if victim.is_affected(AffectFlag.HASTE):
        chance += 20
    if victim.is_affected(AffectFlag.SLOW):
        chance -= 20
    if ch.is_affected(AffectFlag.HASTE):
        chance -= 20
    if ch.is_affected(AffectFlag.SLOW):
        chance += 20
    chance = min(f32(chance), 95.0)
    roll = game_utils.number_percent()
    if roll >= chance:
        return False
    attack = attack_noun(ch, dt)
    lines = _graded(
        chance,
        roll,
        (
            ("You deftly dodge $n's %s." % attack, "$N deftly dodges your %s." % attack),
            ("You gracefully sidestep $n's %s." % attack, "$N gracefully sidesteps your %s." % attack),
            ("You dodge $n's %s." % attack, "$N dodges your %s." % attack),
            ("You manage to avoid $n's %s." % attack, "$N manages to avoid your %s." % attack),
            ("You barely escape $n's %s." % attack, "$N barely escapes your %s." % attack),
        ),
    )
    if api.pack_module("kbk/lib/sys_world.py").in_wilderness(victim) and api.pack_module(
        "kbk/lib/skills_fight_helpers.py"
    ).check_fam(victim, attack):
        return True
    _blocked(ch, victim, lines)
    state.improve(victim, "dodge", True, 5)
    return True


def check_shield_magnetism(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c check_shield_magnetism 10994-11043: a ward of magnetism
    turns a metal weapon away; a heavy one less often, a mob's far less."""
    if not state_checks.IS_AWAKE(victim) or not victim.is_affected("ward of magnetism"):
        return False
    weapon = _state().second_weapon(ch) if dt == "dual wield" else ch.get_eq("main_hand")
    if weapon is None or weapon.material.lower() not in (
        "iron",
        "metal",
        "tin",
        "titanium",
        "mithril",
        "copper",
        "silver",
        "steel",
        "bronze",
    ):
        return False
    chance = 80.0
    if not ch.is_npc():
        chance -= weapon.weight * 3
    else:
        chance -= weapon.weight * 6
        chance = max(chance, 15.0)
    chance = f32(chance + ch.stat(merc.STAT_STR) * 1.5)
    chance = min(chance, 95.0)
    if game_utils.number_percent() > chance:
        return False
    attack = attack_noun(ch, dt)
    _blocked(
        ch,
        victim,
        (
            "$n's %s is repelled by your ward of magnetism." % attack,
            "Your %s is repelled by $N's ward of magnetism." % attack,
        ),
    )
    return True


def check_spin(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c check_spin 3290-3453: one who wields a staff or a spear
    spins it to turn the blow."""
    state = _state()
    chance = float(c_div(state.skill(victim, "spin"), 2))
    if chance == 0:
        return False
    chance = _hit_ratio(chance, ch, victim, 1.25)
    wield = victim.get_eq("main_hand")
    if wield is None:
        return False
    if wield.value[0] == "staff":
        chance += c_div(state.skill(victim, "staff"), 10)
    elif wield.value[0] == "spear":
        chance += c_div(state.skill(victim, "spear"), 10)
    else:
        return False
    if not state_checks.IS_AWAKE(victim):
        return False
    if victim.is_affected(AffectFlag.BLIND):
        chance = f32(chance * 0.75)
    if victim.is_affected(AffectFlag.HASTE):
        chance += 20
    if ch.is_affected(AffectFlag.HASTE):
        chance -= 15
    chance += _BLOCK_STR.get(victim.stat(merc.STAT_STR), 0)
    chance += _SPIN_DEX.get(victim.stat(merc.STAT_DEX), 0)
    chance = f32(chance)
    roll = game_utils.number_percent()
    if roll >= chance:
        state.improve(victim, "spin", False, 2)
        return False
    attack = attack_noun(ch, dt)
    tool = weapon_name(wield.value[0])
    _blocked(
        ch,
        victim,
        _graded(
            chance,
            roll,
            (
                (
                    "You masterfully spin your %s, blocking $n's %s." % (tool, attack),
                    "$N masterfully spins $S %s, blocking your %s." % (tool, attack),
                ),
                (
                    "You gracefully deflect $n's %s with a defensive spin." % attack,
                    "$N gracefully deflects your %s with a defensive spin." % attack,
                ),
                (
                    "You spin your %s and fend off $n's %s." % (tool, attack),
                    "$N spins $S %s, fending off your %s." % (tool, attack),
                ),
                (
                    "You manage to spin and deflect $n's %s." % attack,
                    "$N manages to spin and deflect your %s." % attack,
                ),
                (
                    "You barely deflect $n's %s with a defensive spin." % attack,
                    "$N barely deflects your %s with a defensive spin." % attack,
                ),
            ),
        ),
    )
    state.improve(victim, "spin", True, 2)
    return True


def check_distance(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c check_distance 3455-3538: one who wields a polearm keeps
    the attacker at bay; at a quarter of the chance it strikes back at 75%
    and knocks the attacker off balance."""
    state = _state()
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    if not state_checks.IS_AWAKE(victim) or state.skill(victim, "distance") < 5:
        return False
    chance = float(c_div(state.skill(victim, "distance"), 4) + 15)
    chance = _hit_ratio(chance, ch, victim, 1.35)
    if imperial_training(ch) == IMPERIAL_OFFENSE:
        chance -= 10
    if imperial_training(victim) == IMPERIAL_DEFENSE:
        chance += 10
    if imperial_training(victim) == IMPERIAL_OFFENSE:
        chance -= 20
    if imperial_training(ch) == IMPERIAL_DEFENSE:
        chance += 20
    chance += 20 * (victim.size - ch.size)
    chance += 10 * (victim.stat(merc.STAT_STR) - ch.stat(merc.STAT_STR))
    if victim.is_affected(AffectFlag.HASTE):
        chance += 15
    if ch.is_affected(AffectFlag.HASTE):
        chance -= 15
    wield = victim.get_eq("main_hand")
    if wield is None or wield.value[0] != "polearm":
        return False
    chance += helpers.drain(victim) + victim.level - (helpers.drain(ch) + ch.level)
    chance = max(5.0, min(f32(chance), 65.0))
    if game_utils.number_percent() >= chance:
        return False
    attack = attack_noun(ch, dt)
    if game_utils.number_percent() < f32(chance / 4):
        handler_game.act(
            "You keep $n at bay with your $p, knocking $m off balance with a counter strike.",
            ch,
            wield,
            victim,
            merc.TO_VICT,
        )
        handler_game.act(
            "$N keeps you at bay with $S $p, knocking you off balance with a counter strike.",
            ch,
            wield,
            victim,
            merc.TO_CHAR,
        )
        handler_game.act(
            "$N keeps $n at bay with $S $p, knocking $m off balance with a counter strike.",
            ch,
            wield,
            victim,
            merc.TO_NOTVICT,
        )
        one_hit_new(victim, ch, "distance", HIT_SPECIALS, HIT_UNBLOCKABLE, HIT_NOADD, 75, None)
        state_checks.WAIT_STATE(ch, int(merc.PULSE_VIOLENCE * 1.5))
        return True
    buf1 = "You keep $n's %s at bay with your polearm." % attack
    buf2 = "$N keeps your %s at bay with $s polearm." % attack
    percent = state.flag(api.WizFlag, "percent")
    if victim.is_pc and cast("Pc", victim).wiznet & percent:
        buf1 = "You keep $n's %s at bay with your polearm. (%.0f%%)" % (attack, chance)
    if ch.is_pc and cast("Pc", ch).wiznet & percent:
        buf2 = "$N keeps your %s at bay with $S polearm. (%.0f%%)" % (attack, chance)
    _blocked(ch, victim, (buf1, buf2))
    state.improve(victim, "distance", True, 2)
    return True


def check_ironhands(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c check_ironhands 10004-10074: a player with bare hands and
    no shield parries with them, by strength and both levels."""
    state = _state()
    strength = victim.stat(merc.STAT_STR)
    if not state_checks.IS_AWAKE(victim) or victim.is_npc():
        return False
    chance = float(c_div(state.skill(victim, "ironhands"), 3))
    if chance == 0:
        return False
    if victim.get_eq("main_hand") is not None or victim.get_eq("off_hand") is not None:
        return False
    if not ch.can_see(victim):
        chance = 0.0  # KBK: chance *= number_range(6 / 10, 3 / 4), which is 0 and draws nothing
    chance = _hit_ratio(chance, ch, victim, 1.1)
    if strength <= 5:
        pass
    elif strength <= 10:
        chance += c_div(strength, 2)
    elif strength <= 15:
        chance += strength
    elif strength <= 20:
        chance += c_div(6 * strength, 5)
    else:
        chance += c_div(3 * strength, 2)
    chance = f32(chance)
    if game_utils.number_percent() >= f32(f32(chance + (victim.level + ch.level) - 40) / 2):
        state.improve(victim, "ironhands", False, 5)
        return False
    attack = attack_noun(ch, dt)
    _blocked(ch, victim, ("You parry $n's %s." % attack, "$N parries your %s." % attack))
    state.improve(victim, "ironhands", True, 6)
    return True


def check_unarmed_defense(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c check_unarmed_defense 10076-10154: a player with bare
    hands avoids the blow, by dexterity, sight and haste."""
    state = _state()
    dex = victim.stat(merc.STAT_DEX)
    if not state_checks.IS_AWAKE(victim) or victim.is_npc():
        return False
    chance = float(c_div(state.skill(victim, "unarmed defense"), 2))
    if chance == 0:
        return False
    chance = _hit_ratio(chance, ch, victim, 1.25)
    if victim.get_eq("main_hand") is not None:
        return False
    chance += _dex_bonus(dex, 10, (3, 2))
    chance = f32(chance)
    if not ch.can_see(victim):
        chance = f32(chance / 2)
    chance += victim.stat(merc.STAT_DEX) - ch.stat(merc.STAT_DEX)
    if victim.is_affected(AffectFlag.HASTE):
        chance += 10
    if ch.is_affected(AffectFlag.HASTE):
        chance -= 10
    if game_utils.number_percent() >= f32(chance):
        state.improve(victim, "unarmed defense", False, 5)
        return False
    attack = attack_noun(ch, dt)
    _blocked(ch, victim, ("You deftly avoid $n's %s." % attack, "$N deftly avoids your %s." % attack))
    state.improve(victim, "unarmed defense", True, 6)
    return True


def check_questdodge(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c check_questdodge 3200-3286. KBK's gsn_questdodge points
    at two rows (const.c 6483 "questdodge" and 6498 "agility"); the later
    one wins when db.c sets the gsns, so the skill is "agility"."""
    state = _state()
    if not state_checks.IS_AWAKE(victim) or state.skill(victim, "agility") == 0:
        return False
    chance = float(c_div(3 * state.skill(victim, "agility"), 7))
    chance = _hit_ratio(chance, ch, victim, 1.3)
    dex, dexa = victim.stat(merc.STAT_DEX), ch.stat(merc.STAT_DEX)
    chance += _dex_bonus(dex, 8, (1, 1))
    chance += dex - dexa
    chance += (ch.size - victim.size) * 5
    if ch.is_affected("executioners grace"):
        chance += 30
    chance = f32(chance)
    roll = game_utils.number_percent()
    if roll >= chance:
        return False
    attack = attack_noun(ch, dt)
    _blocked(
        ch,
        victim,
        _graded(
            chance,
            roll,
            (
                ("You deftly evade $n's %s." % attack, "$N deftly evades your %s." % attack),
                ("You gracefully dart around $n's %s." % attack, "$N gracefully darts around your %s." % attack),
                ("You evade $n's %s." % attack, "$N evades your %s." % attack),
                ("You manage to evade $n's %s." % attack, "$N manages to evade your %s." % attack),
                ("You barely evade $n's %s." % attack, "$N barely evades your %s." % attack),
            ),
        ),
    )
    state.improve(victim, "agility", True, 5)
    return True


def check_restrike(ch: Living, victim: Living) -> None:
    """KBK morefight.c check_restrike 1045-1101: after ``victim`` parries,
    ``ch`` turns its dagger midway and strikes."""
    state = _state()
    chance = state.skill(ch, "restrike")
    if chance == 0:
        return
    wield = ch.get_eq("main_hand")
    if wield is None:
        return
    if wield.value[0] != "dagger":
        chance -= 30
        wield = state.second_weapon(ch)
    if wield is None or wield.value[0] != "dagger":
        return
    dex = victim.stat(merc.STAT_DEX)
    if dex <= 5:
        pass
    elif dex <= 10:
        chance += c_div(dex, 5)
    elif dex <= 15:
        chance += c_div(dex, 4)
    elif dex <= 20:
        chance += c_div(dex, 3)
    else:
        chance += c_div(dex, 2)
    chance = c_div(chance, 3)
    if ch.is_affected(AffectFlag.HASTE):
        chance += 10
    if ch.is_affected(AffectFlag.SLOW):
        chance -= 20
    chance = max(1, min(chance, 75))
    if game_utils.number_percent() < chance:
        handler_game.act("You rapidly redirect your dagger midway through $N's parry.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n rapidly redirects $s dagger midway through your parry.", ch, None, victim, merc.TO_VICT)
        one_hit_new(ch, victim, "restrike", HIT_NOSPECIALS, HIT_UNBLOCKABLE, HIT_NOADD, HIT_NOMULT, None)
        state.improve(ch, "restrike", True, 1)
        return
    state.improve(ch, "restrike", False, 3)


def check_ward_diminution(victim: Living, ch: Living, dam: int, dam_type: int, dt: int | str) -> bool:
    """KBK fight.c check_ward_diminution 10350-10405: a ward of diminution
    takes the pain of a blow of bash, pierce or slash (damage types 1-3)
    into itself, until it holds half its bearer's health."""
    state = _state()
    if not victim.is_affected("ward of diminution"):
        return False
    if game_utils.number_percent() > 35:
        return False
    if victim == ch or dam_type > 3:
        return False
    ward = state_checks.affect_find(victim.affected, "ward of diminution")
    if ward is None:
        return False
    mod, duration = ward.modifier, ward.duration
    if mod >= c_div(victim.max_hit, 2):
        handler_game.act(
            "Your ward of diminution crumbles under the force of $N's attack.", victim, None, ch, merc.TO_CHAR
        )
        handler_game.act(
            "$n's ward of diminution crumbles under the force of your attack.", victim, None, ch, merc.TO_VICT
        )
        handler_game.act(
            "$n's ward of diminution crumbles under the force of $N's attack.", victim, None, ch, merc.TO_NOTVICT
        )
        victim.affect_strip("ward of diminution")
        return False
    victim.affect_strip("ward of diminution")
    new = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="ward of diminution",
        level=51,
        duration=duration,
        location=0,
        modifier=mod + dam,
    )
    state.affect(new).aftype = state.AFT_POWER
    victim.affect_add(new)
    handler_game.act("Your ward absorbs the pain of $N's attack!", victim, None, ch, merc.TO_CHAR)
    handler_game.act("$n's ward absorbs the pain of your attack!", victim, None, ch, merc.TO_VICT)
    handler_game.act("$n's ward absorbs the pain of $N's attack!", victim, None, ch, merc.TO_NOTVICT)
    return True


def check_absorb(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK magic.c check_absorb 862-900: the absorb spell's shield takes an
    offensive spell (not a supplication), and gives its caster's mana to the
    victim. KBK reads a mob victim's pcdata (a crash): a mob learns nothing."""
    magic = api.pack_module("kbk/lib/magic.py")
    if not isinstance(dt, str) or dt not in const.skill_table:
        return False
    spell = const.skill_table[dt]
    if spell.target != merc.TAR_CHAR_OFFENSIVE or not victim.is_affected("absorb"):
        return False
    kind = magic.skill_kinds().get(dt, "none")
    if kind == "commune" or (kind == "both" and _state().class_kind(ch) == "communer"):
        return False
    if ch is victim:
        return False
    mana = spell.min_mana if ch.is_npc() else handler_magic.stock_mana_cost(ch, spell)  # no cut by intelligence
    learned = 0 if victim.is_npc() else cast("Pc", victim).learned.get("absorb", 0)
    if game_utils.number_percent() < victim.level * 2 + c_div(learned, 2) and game_utils.number_percent() > 40:
        handler_game.act("The air about $N shimmers as it absorbs $n's spell.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("The air about you shimmers as it absorbs $n's spell.", ch, None, victim, merc.TO_VICT)
        handler_game.act("The air about $N shimmers as it absorbs your spell.", ch, None, victim, merc.TO_CHAR)
        victim.mana += mana
        victim.send("You feel mana surge through you!\n")
        return True
    return False


def spellbaned(caster: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c spellbaned 7345: the victim's spellbane turns a spell back."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = _state()
    if cabals.cabal_down(victim, "rager", False) or not victim.is_affected("spellbane"):
        return False
    if game_utils.number_percent() < 26:
        return False
    if not isinstance(dt, str) or dt not in const.skill_table or not const.skill_table[dt].slot:
        return False  # a blow, or no spell
    if victim.position == merc.POS_SLEEPING or caster == victim:
        return False
    spell = const.skill_table[dt]
    if spell.target == merc.TAR_CHAR_DEFENSIVE:
        status = True
    else:
        chance = max(10, min(50, 50 + (victim.level - caster.level) * 2 - victim.saving_throw))
        if state.mob_vnum(victim) == 5700:  # MOB_VNUM_RAGER
            chance += 25
        status = game_utils.number_percent() < chance
    if status:
        handler_game.act("$n's spellbane reflects $N's spell!", victim, None, caster, merc.TO_NOTVICT)
        handler_game.act("Your spellbane reflects $N's spell!", victim, None, caster, merc.TO_CHAR)
        handler_game.act("$n's spellbane reflects your spell!", victim, None, caster, merc.TO_VICT)
        if spell.target != merc.TAR_CHAR_OFFENSIVE:
            damage(victim, caster, game_utils.dice(caster.level, 2), "spellbane", merc.DAM_ENERGY, True)
    return status


def reveal(ch: Living) -> None:
    """KBK fight.c damage_newer 1655-1663: an attacker comes out of hiding."""
    world = api.pack_module("kbk/lib/sys_world.py")
    world.un_camouflage(ch)
    world.un_earthfade(ch)
    world.un_hide(ch)
    world.un_invis(ch)
    world.un_sneak(ch)
    world.un_duo(ch)


# --- the message ----------------------------------------------------------------------------

_WORDS = (
    (2, "scratch", "scratches"),
    (4, "graze", "grazes"),
    (7, "hit", "hits"),
    (11, "injure", "injures"),
    (15, "wound", "wounds"),
    (20, "maul", "mauls"),
    (25, "decimate", "decimates"),
    (30, "devastate", "devastates"),
    (37, "maim", "maims"),
    (45, "MUTILATE", "MUTILATES"),
    (55, "EVISCERATE", "EVISCERATES"),
    (65, "DISMEMBER", "DISMEMBERS"),
    (85, "MASSACRE", "MASSACRES"),
    (100, "MANGLE", "MANGLES"),
    (135, "*** DEMOLISH ***", "*** DEMOLISHES ***"),
    (160, "*** DEVASTATE ***", "*** DEVASTATES ***"),
    (250, "=== OBLITERATE ===", "=== OBLITERATES ==="),
    (330, ">>> ANNIHILATE <<<", ">>> ANNIHILATES <<<"),
    (380, "<<< ERADICATE >>>", "<<< ERADICATES >>>"),
)


def words(dam: int) -> tuple[str, str]:
    """KBK fight.c dam_message 4669-4785: the verb for so much damage, for
    "you" and for another."""
    if dam < 0:
        return "fail to harm", "fails to harm"
    if dam == 0:
        return "miss", "misses"
    return next(
        ((vs, vp) for most, vs, vp in _WORDS if dam <= most), ("do UNSPEAKABLE things to", "does UNSPEAKABLE things to")
    )


def attack_noun(ch: Living, dt: int | str) -> str:
    """KBK fight.c get_attack_noun 10161: the noun of ``ch``'s blows."""
    if ch.is_affected("valiant wrath"):
        return "valiant wrath"
    wield = _state().second_weapon(ch) if dt == "dual wield" else ch.get_eq("main_hand")
    number = cast("int", wield.value[3]) if wield else ch.dam_type
    return const.attack_table[number if 0 < number < MAX_DAMAGE_MESSAGE else 17].noun


def dam_message(
    ch: Living, victim: Living, dam: int, dt: int | str, immune: bool, dnoun: str | None, plural: bool, show_name: bool
) -> None:
    """KBK fight.c dam_message 4646-4988: the hit as each one in the room sees
    it, with the damage in brackets. KBK's colours are left out, as the area
    converter leaves them out. A blow makes both pause (Char.pause)."""
    state = _state()
    if victim.is_affected("mana shield") and victim.mana > dam:
        vs = vp = "is absorbed by the mana shield around"
    else:
        if victim.is_affected("mana shield"):
            dam -= victim.mana
        vs, vp = words(dam)
        dam = max(dam, 0)
    punct = "." if dam <= 25 else "!"
    if dt == "dual wield":
        wield = state.second_weapon(ch)
        dt = merc.TYPE_HIT + (cast("int", wield.value[3]) if wield else ch.dam_type)
    others = [instance.characters[number] for number in (victim.in_room.people if victim.in_room else [])]
    others = [gch for gch in others if gch != ch and gch != victim]
    buf2 = buf3 = ""
    if dt == merc.TYPE_HIT:
        if ch == victim:
            buf2 = "You %s yourself%s [%d]" % (vs, punct, dam)
        else:
            for gch in others:
                line = "$n's %s %s%s [%d]" % (vp, state_checks.PERS(victim, gch), punct, dam)
                handler_game.act(line, ch, None, gch, merc.TO_VICT)
            buf2 = "You %s $N%s [%d]" % (vs, punct, dam)
            buf3 = "$n %s you%s [%d]" % (vp, punct, dam)
    else:
        if isinstance(dt, str):
            skill = const.skill_table.get(dt)
            attack = skill.noun_damage if skill else dt
        elif merc.TYPE_HIT <= dt < merc.TYPE_HIT + MAX_DAMAGE_MESSAGE and dt - merc.TYPE_HIT in const.attack_table:
            attack = const.attack_table[dt - merc.TYPE_HIT].noun
        else:
            attack = const.attack_table[0].noun
        attack = dnoun or attack
        verb = vp if plural else vs
        if immune:
            if ch == victim:
                buf2 = "Luckily, you are immune to that."
            elif show_name:
                buf2 = "$N is unaffected by your %s!" % attack
                buf3 = "$n's %s is powerless against you." % attack
            else:
                buf2 = "$N is unaffected by %s!" % attack
                buf3 = "%s is powerless against you." % attack
        elif ch == victim:
            for gch in others:
                line = ("$n's %s %s $m%s [%d]" if show_name else "%s %s $n%s [%d]") % (attack, verb, punct, dam)
                handler_game.act(line, ch, None, gch, merc.TO_VICT)
            buf2 = ("Your %s %s you%s [%d]" if show_name else "%s %s you%s [%d]") % (attack, verb, punct, dam)
        else:
            for gch in others:
                seen = state_checks.PERS(victim, gch)
                line = ("$n's %s %s %s%s [%d]" if show_name else "%s %s %s%s [%d]") % (attack, verb, seen, punct, dam)
                handler_game.act(line, ch, None, gch, merc.TO_VICT)
            buf2 = ("Your %s %s $N%s [%d]" if show_name else "%s %s $N%s [%d]") % (attack, verb, punct, dam)
            buf3 = ("$n's %s %s you%s [%d]" if show_name else "%s %s you%s [%d]") % (attack, verb, punct, dam)
    if ch == victim:
        handler_game.act(buf2, ch, None, None, merc.TO_CHAR, merc.POS_INCAP)
    else:
        handler_game.act(buf2, ch, None, victim, merc.TO_CHAR)
        handler_game.act(buf3, ch, None, victim, merc.TO_VICT)
    if dt not in NO_PAUSE:
        if not state_checks.IS_IMMORTAL(ch):
            state.char(ch).pause = 1 if victim.is_npc() else 10
        if not state_checks.IS_IMMORTAL(victim):
            # KBK sets the attacker's pause when a mob hits a player: as KBK.
            state.char(victim if ch.is_pc else ch).pause = 10 if ch.is_pc else 1


# --- blows ---------------------------------------------------------------------------------------


def one_hit(ch: Living, victim: Living, dt: int | str) -> None:
    """KBK fight.c one_hit 800-803: one blow, with its specials, blockable."""
    one_hit_new(ch, victim, dt, HIT_SPECIALS, HIT_BLOCKABLE, HIT_NOADD, HIT_NOMULT, None)


def _attack_type(number: int) -> int:
    kind = const.attack_table[number].damage if number in const.attack_table else -1
    return merc.DAM_BASH if kind == -1 else kind


def one_hit_new(
    ch: Living,
    victim: Living,
    dt: int | str,
    specials: bool,
    blockable: bool,
    addition: int,
    multiplier: int,
    dnoun: str | None,
) -> None:
    """KBK fight.c one_hit_new 805-1296: one blow of ``ch`` at ``victim``.
    ``specials``: the ripostes and lucky blows of skills may come of it;
    ``blockable``: the victim's defenses may stop it; ``addition`` and
    ``multiplier`` as damage_newer; ``dnoun`` names the blow. TYPE_TRUESTRIKE
    strikes true. The dual wield skill's name is a blow of the second weapon."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = _state()
    first_dt = dt
    if victim == ch:
        return
    truestrike = dt == TYPE_TRUESTRIKE
    if truestrike:
        dt = merc.TYPE_UNDEFINED
    if victim.position == merc.POS_DEAD or ch.in_room != victim.in_room or fight.is_safe(ch, victim):
        return
    wield = ch.get_eq("main_hand")
    if dt == merc.TYPE_UNDEFINED:
        dt = merc.TYPE_HIT + (
            cast("int", wield.value[3]) if wield and wield.item_type == merc.ITEM_WEAPON else ch.dam_type
        )
    if ripostes(ch, victim, dt, first_dt, specials):
        return
    if state.mob_vnum(ch) == 3011:
        truestrike = True
    if state.skill(victim, "backfist") != 0 and specials:
        if game_utils.number_percent() < c_div(state.skill(victim, "backfist"), 4) and state.count_hands(victim) < 2:
            handler_game.act(
                "$n steps in quickly to strike $N with a quick backfist!", victim, None, ch, merc.TO_NOTVICT
            )
            handler_game.act("You step in quickly to strike $N with a quick backfist!", victim, None, ch, merc.TO_CHAR)
            handler_game.act("$n steps in quickly to strike you with a quick backfist!", victim, None, ch, merc.TO_VICT)
            damage(victim, ch, state.damroll(victim), "backfist", merc.DAM_BASH, True)
            state.improve(victim, "backfist", True, 2)
        elif state.count_hands(victim) < 2:
            state.improve(victim, "backfist", False, 5)
    if victim.is_affected("shield of redemption") and victim.get_eq("off_hand") and game_utils.number_percent() > 40:
        damage_new(
            victim,
            ch,
            game_utils.number_range(20, 30),
            merc.TYPE_UNDEFINED,
            merc.DAM_HOLY,
            True,
            HIT_UNBLOCKABLE,
            HIT_NOADD,
            HIT_NOMULT,
            "shield of redemption",
        )
    dam_type = _attack_type(cast("int", wield.value[3]) if wield else ch.dam_type)
    sn = ch.get_weapon_sn()
    skill = 20 + ch.get_weapon_skill(sn)
    if dt == "dual wield":
        wield = state.second_weapon(ch)
        # KBK reads attack_table[dt - TYPE_HIT] with dt the skill's number, a
        # place before the table; the second weapon's attack is meant.
        dam_type = _attack_type(cast("int", wield.value[3]) if wield else ch.dam_type)
        kind = wield.value[0] if wield else None
        sn = kind if kind in ("sword", "dagger", "spear", "mace", "axe", "flail", "whip", "polearm") else -1
        skill = 10 + ch.get_weapon_skill(sn)
    if truestrike:
        dam_type = DAM_TRUESTRIKE
    if parried_back(ch, victim, dt, specials) or faded(ch, victim, dt):
        return

    dam = rolled(ch, wield, sn, skill, kbk_unarmed=True)
    dam = enhanced(ch, dam)
    if not state_checks.IS_AWAKE(victim):
        dam *= 2
    elif victim.position < merc.POS_FIGHTING:
        dam = c_div(dam * 3, 2)
    levels = ch.level + state.char(ch).drain_level
    if dt == "backstab" and wield:
        dam *= 2 + (c_div(levels, 10) if wield.value[0] != "dagger" else c_div(levels, 8))
    if dt == "ambush":
        dam *= 2 + c_div(levels, 6)  # KBK: 5 / 2, in ints
    dam += c_div(state.damroll(ch) * min(100, skill), 100)
    dam = lucky(ch, victim, wield, dam, specials)
    dam = max(dam, 1)
    bulwark(ch, victim, dam)

    if (
        state.char(ch).cabal == "knight"
        and state.skill(ch, "truestrike")
        and game_utils.number_percent() < c_div(state.skill(ch, "truestrike") - 40, 5) - 3
        and not cabals.cabal_down(ch, "knight", False)
        and specials
    ):
        handler_game.act(
            "$n unleashes a blow of true accuracy, striking through your defenses!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "$n unleashes a blow of true accuracy, striking through $N's defenses!", ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act(
            "You unleash a blow of true accuracy, striking through $N's defenses!", ch, None, victim, merc.TO_CHAR
        )
        dam = times(dam, 1.5)
        result = damage_new(ch, victim, dam, dt, DAM_TRUESTRIKE, True, blockable, addition, multiplier, None)
        state.improve(ch, "truestrike", True, 1)
    else:
        result = damage_new(ch, victim, dam, dt, dam_type, True, blockable, addition, multiplier, dnoun)
    if result and wield:
        weapon_effects(ch, victim, wield, dt)


def ripostes(ch: Living, victim: Living, dt: int | str, first_dt: int | str, specials: bool) -> bool:
    """KBK fight.c one_hit_new 847-863: the executioner's grace strikes, or
    turns the blow back. True: this blow is over."""
    if (
        ch.is_affected("executioners grace")
        and game_utils.number_percent() < 5
        and specials
        and first_dt == merc.TYPE_UNDEFINED
    ):
        handler_game.act("$n darts forward and gracefully strikes you!", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n darts forward and gracefully strikes $N!", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("Moving fluidly, you dart forward and gracefully strike $N!", ch, None, victim, merc.TO_CHAR)
        one_hit_new(ch, victim, merc.TYPE_UNDEFINED, HIT_NOSPECIALS, HIT_UNBLOCKABLE, HIT_NOADD, HIT_NOMULT, None)
        return True
    if (
        victim.is_affected("executioners grace")
        and game_utils.number_percent() < 7
        and dt not in ("flurry", "drum")
        and specials
    ):
        handler_game.act(
            "$n smoothly redirects $N's attack, unleashing a deadly riposte!", victim, None, ch, merc.TO_NOTVICT
        )
        handler_game.act(
            "You smoothly redirect $N's attack, and unleash a deadly riposte!", victim, None, ch, merc.TO_CHAR
        )
        handler_game.act(
            "$n smoothly redirects your attack, unleashing a deadly riposte!", victim, None, ch, merc.TO_VICT
        )
        one_hit_new(victim, ch, merc.TYPE_UNDEFINED, HIT_NOSPECIALS, HIT_UNBLOCKABLE, HIT_NOADD, HIT_NOMULT, None)
        return True
    return False


def parried_back(ch: Living, victim: Living, dt: int | str, specials: bool) -> bool:
    """KBK fight.c one_hit_new 950-972: a knight's blademaster parries and
    strikes back."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = _state()
    if state.char(victim).cabal != "knight" or state.skill(victim, "blademaster") <= 0 or not specials:
        return False
    # KBK adds 2 for haste and takes 5 for slow by is_affected(victim, AFF_*),
    # which looks for a skill of that number: never.
    if game_utils.number_percent() >= 3 + c_div(state.skill(victim, "blademaster") - 75, 3):
        return False
    attack = attack_noun(ch, dt)
    if cabals.cabal_down(victim, "knight", False):
        return True
    handler_game.act(
        "$n parries $N's %s, and skillfully unleashes an attack of $s own!" % attack, victim, None, ch, merc.TO_NOTVICT
    )
    handler_game.act(
        "You parry $N's %s and skillfully unleash an attack of your own!" % attack, victim, None, ch, merc.TO_CHAR
    )
    handler_game.act(
        "$n parries your %s and skillfully unleashes an attack of $s own!" % attack, victim, None, ch, merc.TO_VICT
    )
    one_hit_new(victim, ch, dt, HIT_NOSPECIALS, HIT_UNBLOCKABLE, HIT_NOADD, HIT_NOMULT, attack_noun(victim, dt))
    state.improve(victim, "blademaster", True, 5)
    return True


def faded(ch: Living, victim: Living, dt: int | str) -> bool:
    """KBK fight.c one_hit_new 974-996: a mob that fades, or one displaced,
    is not where the blow lands."""
    if not ((victim.is_npc() and cast("Npc", victim).off_flags & OffFlag.FADE) or victim.is_affected("displacement")):
        return False
    chance = 25 + (victim.level - ch.level)
    if ch.is_affected(AffectFlag.HASTE):
        chance -= 8
    if victim.is_affected(AffectFlag.HASTE):
        chance += 5
    if game_utils.number_percent() >= chance:
        return False
    attack = attack_noun(ch, dt)
    handler_game.act("$N's %s lands on empty air near $n." % attack, victim, None, ch, merc.TO_NOTVICT)
    handler_game.act("$N's %s lands on empty air near you." % attack, victim, None, ch, merc.TO_CHAR)
    handler_game.act("Your %s lands on empty air near $n." % attack, victim, None, ch, merc.TO_VICT)
    if not ch.fighting and not victim.fighting:
        fight.set_fighting(ch, victim)
    return True


def rolled(ch: Living, wield: Items | None, sn: str | int, skill: int, kbk_unarmed: bool) -> int:
    """KBK fight.c one_hit_new 998-1047 (damage_calculate 1946-1996): the
    damage of the dice, by the weapon, or by the mob's dice or level.
    ``kbk_unarmed``: one_hit_new's bare hand (damroll in the roll) or
    damage_calculate's (a fifteenth of the damroll added)."""
    state = _state()
    levels = ch.level + state.char(ch).drain_level
    if ch.is_npc() and (not cast("Npc", ch).new_format or wield is None):
        mob = cast("Npc", ch)
        if not mob.new_format:
            dam = game_utils.number_range(c_div(levels, 2), c_div(levels * 3, 2))
            if wield:
                dam += c_div(dam, 2)
            return dam + c_div(levels, 8)
        return game_utils.dice(mob.damage[merc.DICE_NUMBER], mob.damage[merc.DICE_TYPE]) + c_div(levels, 8)
    if sn != -1:
        state.improve(ch, cast("str", sn), True, 5)
    if wield:
        low, high = cast("int", wield.value[1]), cast("int", wield.value[2])
        if wield.new_format:
            dam = c_div(game_utils.dice(low, high) * skill, 100)
        else:
            dam = game_utils.number_range(c_div(low * skill, 100), c_div(high * skill, 100))
        if not ch.get_eq("off_hand"):
            dam = c_div(dam * 11, 10)
        above = wield.level - levels
        for most, share in ((35, 6), (25, 7), (15, 8), (5, 9)):
            if above >= most:
                dam = c_div(dam * share, 10)
                break
        if wield.weapon_flags & WeaponFlag.SHARP and game_utils.number_percent() <= c_div(skill, 8):
            dam = times(dam, 1.2)
    elif kbk_unarmed:
        dam = game_utils.number_range(
            1 + c_div(state.damroll(ch), 12) + c_div(7 * skill, 100), c_div((ch.level - 5) * skill, 100)
        )
    else:
        dam = game_utils.number_range(1 + c_div(7 * skill, 100), c_div((ch.level - 5) * skill, 100))
        dam += c_div(state.damroll(ch), 15)
    return dam + c_div(levels, 8)


def enhanced(ch: Living, dam: int) -> int:
    """KBK fight.c one_hit_new 1055-1083: enhanced damage, its second and
    third; without it a blow deals 70%."""
    state = _state()
    first = state.skill(ch, "enhanced damage")
    if first <= 0:
        return c_div(dam * 7, 10)
    roll = game_utils.number_percent()
    second = state.skill(ch, "enhanced damage II")
    if second > 0:
        roll2 = game_utils.number_percent()
        if roll2 < second and roll2 < first:
            state.improve(ch, "enhanced damage II", True, 5)
            roll = roll2 + 5
    third = state.skill(ch, "enhanced damage III")
    if third > 0:
        state.improve(ch, "enhanced damage III", True, 3)
        roll += c_div(third, 3)
    if roll <= first:
        state.improve(ch, "enhanced damage", True, 6)
        dam += c_div(dam * roll, 125)
    return dam


def lucky(ch: Living, victim: Living, wield: Items | None, dam: int, specials: bool) -> int:
    """KBK fight.c one_hit_new 1104-1143: a vorpal blade's glow, the
    avenger's flare, a rager's devastating blow."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = _state()
    if wield and wield.weapon_flags & WeaponFlag.VORPAL and game_utils.number_percent() < 20:
        handler_game.act("$p emits a fierce red glow as it lashes violently at $N!", ch, wield, victim, merc.TO_CHAR)
        handler_game.act("$p emits a fierce red glow as it lashes violently at You!", ch, wield, victim, merc.TO_VICT)
        handler_game.act("$p emits a fierce red glow as it lashes violently at $N!", ch, wield, victim, merc.TO_NOTVICT)
        dam = times(dam, 1.2)
    if wield and wield.vnum == OBJ_VNUM_AVENGER:
        for name, chance, share in (("shadowbane", 7, 1.5), ("lightbringer", 10, 1.7)):
            if state.weapon_stat(wield, name) and game_utils.number_percent() < chance:
                handler_game.act("$p flares and sears $N!", ch, wield, victim, merc.TO_CHAR)
                handler_game.act("$p flares and sears you!", ch, wield, victim, merc.TO_VICT)
                handler_game.act("$p flares and sears $N!", ch, wield, victim, merc.TO_NOTVICT)
                dam = times(dam, share)
    rager = state.char(ch).cabal == "rager"
    if (
        ch.is_pc
        and rager
        and not cabals.cabal_down(ch, "rager", False)
        and game_utils.number_percent() <= 5
        and specials
    ):
        ch.send("You land an especially devastating blow!\n")
        handler_game.act("$n lands an especially devastating blow!", ch, None, None, merc.TO_ROOM)
        dam = times(dam, 3.5)
    if (
        ch.is_npc()
        and rager
        and game_utils.number_percent() < 15
        and specials
        and (state.cabal_outer_guard(ch) or state.cabal_guard(ch))
    ):
        ch.send("You land an especially devastating blow!\n")
        handler_game.act("$n lands an especially devastating blow!", ch, None, None, merc.TO_ROOM)
        dam = times(dam, 3)
    return dam


def bulwark(ch: Living, victim: Living, dam: int) -> None:
    """KBK fight.c one_hit_new 1149-1183: a bulwark of blades dices the
    attacker; with blade mastery it may make it bleed."""
    state = _state()
    if not victim.is_affected("bulwark of blades"):
        return
    mastery = state.skill(victim, "blade mastery") >= 1
    if game_utils.number_percent() >= (50 if mastery else 30):
        return
    handler_game.act("The blade barrier around $N dices your flesh as your strike $M!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("The blade barrier around $N dices into $n's flesh!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act(
        "The blade barrier around you dices into $n's flesh as $e strikes you!", ch, None, victim, merc.TO_VICT
    )
    damage_newer(
        victim,
        ch,
        c_div(dam, 3 if mastery else 6),
        merc.TYPE_UNDEFINED,
        merc.DAM_SLASH,
        True,
        HIT_UNBLOCKABLE,
        HIT_NOADD,
        HIT_NOMULT,
        "the dicing blades",
        SINGULAR,
        DAM_NOT_POSSESSIVE,
        None,
        False,
    )
    if mastery and game_utils.number_percent() < 10 and not ch.is_affected("dicing wounds"):
        handler_game.act(
            "The blades dig deep into $n's flesh, unleashing a mist of blood!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "The blades dig deep into $n's flesh, unleashing a mist of blood!", ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act(
            "The blades dig deep into your flesh, unleashing a spray of blood!", ch, None, victim, merc.TO_CHAR
        )
        bleed = handler_game.AFFECT_DATA(type="dicing wounds", duration=3, level=victim.level)
        state.affect(bleed).aftype = merc.TO_AFFECTS  # as KBK: TO_AFFECTS, 0, which is AFT_SPELL
        state.affect(bleed).owner_name = state.original_name(victim)
        state.affect(bleed).affect_list_msg = "bleeding uncontrollably"
        ch.affect_add(bleed)


def weapon_effects(ch: Living, victim: Living, wield: Items, dt: int | str) -> None:
    """KBK fight.c one_hit_new 1199-1292: the poison, the drain, the flame,
    the frost and the shock of a weapon that has them."""
    state = _state()
    if ch.fighting == victim and wield.weapon_flags & WeaponFlag.POISON:
        poison = state_checks.affect_find(wield.affected, "poison")
        level = poison.level if poison else wield.level
        if not handler_magic.saves_spell(c_div(level, 2), victim, merc.DAM_POISON) and not victim.is_affected(
            AffectFlag.POISON
        ):
            victim.send("You feel poison coursing through your veins.\n")
            handler_game.act("$n is poisoned by the venom on $p.", victim, wield, None, merc.TO_ROOM)
            af = handler_game.AFFECT_DATA(
                where=merc.TO_AFFECTS,
                type="poison",
                level=c_div(level * 3, 4),
                duration=c_div(level, 10),
                location=merc.APPLY_STR,
                modifier=-6,
                bitvector=AffectFlag.POISON,
            )
            state.affect(af).aftype = state.AFT_MALADY
            state.affect(af).owner_name = state.original_name(ch)
            victim.affect_join(af)
        if poison:
            poison.level = max(0, poison.level - 2)
            poison.duration = max(0, poison.duration - 1)
    if ch.fighting == victim and wield.weapon_flags & WeaponFlag.VAMPIRIC and game_utils.number_percent() < 8:
        dam = game_utils.number_range(c_div(wield.level, 2), wield.level)
        handler_game.act("$p draws life from $n.", victim, wield, None, merc.TO_ROOM)
        handler_game.act("You feel $p drawing your life away.", victim, wield, None, merc.TO_CHAR)
        damage(ch, victim, dam, dt, merc.DAM_NEGATIVE, False)
        ch.hit = min(ch.hit + dam, ch.max_hit)
    for flag, chance, size, add, kind in (
        (WeaponFlag.FLAMING, 15, 4, 1, merc.DAM_FIRE),
        (WeaponFlag.FROST, 15, 6, 2, merc.DAM_COLD),
        (WeaponFlag.SHOCKING, 15, 5, 2, merc.DAM_LIGHTNING),
    ):
        if ch.fighting == victim and wield.weapon_flags & flag and game_utils.number_percent() < chance:
            dam = game_utils.number_range(1, c_div(wield.level, size) + add)
            if kind == merc.DAM_FIRE:
                handler_game.act("$n is burned by $p.", victim, wield, None, merc.TO_ROOM)
                handler_game.act("$p sears your flesh.", victim, wield, None, merc.TO_CHAR)
                effects.fire_effect(victim, c_div(wield.level, 2), dam, merc.TARGET_CHAR)
            elif kind == merc.DAM_COLD:
                handler_game.act("$p freezes $n.", victim, wield, None, merc.TO_ROOM)
                handler_game.act("The cold touch of $p surrounds you with ice.", victim, wield, None, merc.TO_CHAR)
                effects.cold_effect(victim, c_div(wield.level, 2), dam, merc.TARGET_CHAR)
            else:
                handler_game.act("$n is struck by lightning from $p.", victim, wield, None, merc.TO_ROOM)
                handler_game.act("You are shocked by $p.", victim, wield, None, merc.TO_CHAR)
                effects.shock_effect(victim, c_div(wield.level, 2), dam, merc.TARGET_CHAR)
            damage(ch, victim, dam, dt, kind, False)


# --- a round ----------------------------------------------------------------------------------------


def affect_modifier(ch: Living, name: str, none: int) -> int:
    """KBK morecabal.c check_imperial_training, tracerah.c check_darkshout:
    the modifier of ``ch``'s affect of that name, else ``none``."""
    paf = state_checks.affect_find(ch.affected, name)
    return paf.modifier if paf else none


def check_critical_strike(ch: Living, victim: Living, dt: int | str) -> None:
    """KBK fight.c check_critical_strike 11045-11126: a sixth of the skill's
    chance at a strike of 115%, which makes the victim bleed (an edge) or
    breaks its bones (a blunt weapon)."""
    skills = api.pack_module("kbk/lib/skills_fight_helpers.py")
    state = _state()
    learned = cast("Pc", ch).learned.get("critical strike", 0) if ch.is_pc else 0
    if game_utils.number_percent() >= c_div(learned, 6):
        return
    edged = ("sword", "axe", "dagger", "spear", "polearm", "exotic")
    blunt = ("flail", "mace", "staff", "whip")
    if not any(skills.is_wielded(ch, kind, skills.WIELD_PRIMARY) for kind in edged + blunt):
        return
    handler_game.act("You deliver a critical strike!", ch, None, None, merc.TO_CHAR)
    handler_game.act("$n delivers a critical strike!", ch, None, None, merc.TO_ROOM)
    one_hit_new(ch, victim, dt, HIT_NOSPECIALS, HIT_UNBLOCKABLE, HIT_NOADD, 115, "critical strike")
    if victim.is_affected("critical strike"):
        return
    if any(skills.is_wielded(ch, kind, skills.WIELD_PRIMARY) for kind in edged):
        handler_game.act(
            "$n's critical strike tears open an immense gash in your body!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "$n's critical strike tears open an immense gash in $N's body!", ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act(
            "Your critical strike tears open an immense gash in $N's body!", ch, None, victim, merc.TO_CHAR
        )
        level = next(
            (
                lv
                for kind, lv in (("sword", 3), ("axe", 4), ("dagger", 2), ("polearm", 5), ("spear", 6))
                if skills.is_wielded(ch, kind, skills.WIELD_PRIMARY)
            ),
            10,
        )
        bleed = handler_game.AFFECT_DATA(type="critical strike", duration=3, level=level)
        state.affect(bleed).aftype = state.AFT_SKILL
        state.affect(bleed).affect_list_msg = "induces major bleeding"
        state.affect(bleed).owner_name = state.original_name(ch)
        victim.affect_add(bleed)
        return
    handler_game.act(
        "You feel your bones shatter under the force of $n's critical strike!", ch, None, victim, merc.TO_VICT
    )
    handler_game.act("$n's critical strike shatters $N's bones!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("Your critical strike shatters $N's bones!", ch, None, victim, merc.TO_CHAR)
    loss = (("flail", -3), ("mace", -4), ("staff", -3), ("whip", -2))
    modifier = next((mod for kind, mod in loss if skills.is_wielded(ch, kind, skills.WIELD_PRIMARY)), -1)
    for location in (merc.APPLY_STR, merc.APPLY_DEX):
        shatter = handler_game.AFFECT_DATA(
            type="critical strike", duration=3, level=1, location=location, modifier=modifier
        )
        state.affect(shatter).aftype = state.AFT_SKILL
        state.affect(shatter).owner_name = state.original_name(ch)
        victim.affect_add(shatter)


def multi_hit(ch: Living, victim: Living, dt: int | str) -> None:
    """KBK fight.c multi_hit 354-626: a round of ``ch``'s blows at ``victim``.
    A mob's are mob_hit's. A player's: haste's, the second, third and fourth
    attacks, each with a blow of the second weapon when it may fight with two,
    and the extra attacks of its num_attacks (20 at most)."""
    state = _state()
    candual = (
        bool(state.second_weapon(ch))
        or state.count_hands(ch) == 0
        or (bool(ch.get_eq("main_hand")) and state.count_hands(ch) == 1)
    )
    if ch.is_affected("timestop"):
        ch.fighting = None
        return
    if ch.desc is None:
        ch.wait = max(0, ch.wait - merc.PULSE_VIOLENCE)
        ch.daze = max(0, ch.daze - merc.PULSE_VIOLENCE)
    if ch.level == merc.MAX_LEVEL:
        ch.daze = 0
    if ch.in_room != victim.in_room:
        ch.fighting = victim.fighting = None
        ch.position = victim.position = merc.POS_STANDING
        fight.update_pos(ch)
        fight.update_pos(victim)
        return
    if victim.is_affected("snare") and game_utils.number_percent() < 80 and victim.fighting:
        handler_game.act("In the chaos of combat, the snare holding $n comes loose.", victim, None, None, merc.TO_ROOM)
        handler_game.act("In the chaos of combat, the snare holding you comes loose.", victim, None, None, merc.TO_CHAR)
        victim.affect_strip("snare")
    if ch.position < merc.POS_RESTING:
        return
    if ch.is_npc():
        mob_hit(ch, victim, dt)
        return
    if guard_throws_out(ch, victim):
        return
    if state.cabal_guard(victim) and state.char(ch).cabal == state.char(victim).cabal:
        state.do(victim, "cb", "How DARE you attack me, %s!" % ch.name)

    one_hit(ch, victim, dt)
    if ch.fighting != victim or dt in ("backstab", "ambush"):
        return
    if ch.is_affected(AffectFlag.HASTE) and (ch.is_npc() or state.skill(ch, "third attack") > 5):
        one_hit(ch, victim, dt)
    hitroll = state.hitroll(ch)
    chance = c_div(state.skill(ch, "second attack"), 2) + c_div(hitroll, 5)
    dual_chance = c_div(state.skill(ch, "dual wield"), 2) + c_div(hitroll, 5)
    if ch.is_affected("mantle of maehslin") and game_utils.number_percent() < 20:
        handler_game.act(
            "The amber aura around $n intenses and their movements become more fluid!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "$n's amber aura intenses and their movements become more fluid!", ch, None, None, merc.TO_NOTVICT
        )
        handler_game.act("Your amber aura intenses and your movements become more fluid!", ch, None, None, merc.TO_CHAR)
        one_hit_new(ch, victim, dt, HIT_NOSPECIALS, HIT_UNBLOCKABLE, HIT_NOADD, HIT_NOMULT, None)
    check_critical_strike(ch, victim, dt)
    if affect_modifier(ch, "darkshout", -1) == DARKSHOUT_MEPHISTOPHELES and game_utils.number_percent() < 40:
        damage_new(
            ch,
            victim,
            250,
            merc.TYPE_UNDEFINED,
            merc.DAM_FIRE,
            True,
            HIT_UNBLOCKABLE,
            HIT_NOADD,
            HIT_NOMULT,
            "infernal wrath",
        )
    if ch.is_affected("shield of truth") and ch.get_eq("off_hand"):
        healed(ch)
    if ch.is_affected(AffectFlag.HASTE):
        chance, dual_chance = times(chance, 1.25), times(dual_chance, 1.25)
    if ch.is_affected(AffectFlag.SLOW):
        chance, dual_chance = c_div(chance, 2), c_div(dual_chance, 2)
    imperial = affect_modifier(ch, "imperial training", IMPERIAL_NONE)
    if imperial == IMPERIAL_DEFENSE:
        chance, dual_chance = int(chance / 2.5), int(dual_chance / 2.5)
    # KBK writes the three alike: its numbers for each, and what each teaches.
    for attack, divisor, hit_divisor, slowed, hasted, dual_hasted, (gain, dual_gain, dual_loss) in (
        ("second attack", 2, 5, "", 0.0, 0.0, (5, 3, 3)),
        ("third attack", 4, 10, "none", 1.3, 1.2, (6, 3, 3)),
        ("fourth attack", 5, 15, "half", 1.3, 1.2, (6, 6, 5)),
    ):
        if attack != "second attack":
            chance = c_div(state.skill(ch, attack), divisor) + c_div(hitroll, hit_divisor)
            if slowed and ch.is_affected(AffectFlag.SLOW):
                chance = 0 if slowed == "none" else c_div(chance, 2)
            if hasted and ch.is_affected(AffectFlag.HASTE):
                chance = times(chance, hasted)
        if game_utils.number_percent() < chance:
            one_hit(ch, victim, dt)
            state.improve(ch, attack, True, gain)
            if ch.fighting != victim:
                return
        if attack != "second attack":
            dual_chance = c_div(state.skill(ch, "dual wield"), 4) + c_div(hitroll, hit_divisor)
            if dual_hasted and ch.is_affected(AffectFlag.HASTE):
                dual_chance = times(dual_chance, dual_hasted)
        if candual and state.learned(ch, attack) > 10:
            if game_utils.number_percent() < dual_chance:
                one_hit(ch, victim, "dual wield")
                state.improve(ch, "dual wield", True, dual_gain)
                if ch.fighting != victim:
                    return
            else:
                state.improve(ch, "dual wield", False, dual_loss)
    if imperial == IMPERIAL_OFFENSE and state.skill(ch, "third attack") > 80:
        one_hit(ch, victim, dt)
    for _extra in range(min(state.char(ch).num_attacks, 20)):
        one_hit(ch, victim, dt)


def healed(ch: Living) -> None:
    """KBK fight.c multi_hit 432-447: the shield of truth heals its bearer."""
    roll = game_utils.number_percent()
    if roll <= 65:
        handler_game.act(
            "The power of your god flows through your body, revitalizing you.", ch, None, None, merc.TO_CHAR
        )
        handler_game.act("$n looks more at peace as his wounds seem to heal.", ch, None, None, merc.TO_ROOM)
    # KBK casts cure critical with the number of cure serious.
    spell = "cure serious" if roll < 45 else "cure critical" if roll < 57 else "heal" if roll <= 65 else ""
    if spell in const.skill_table and const.skill_table[spell].spell_fun:
        cast("Any", const.skill_table[spell].spell_fun)(
            "cure serious" if spell != "heal" else "heal", 51, ch, ch, merc.TARGET_CHAR
        )


def guard_throws_out(ch: Living, victim: Living) -> bool:
    """KBK fight.c multi_hit 405-426: a cabal's guard throws a newbie or a
    ghost (the pack's own, or KBK's short one: lib/sys_fight.py) out of the
    room, and it is a short ghost for a tick."""
    state = _state()
    held = state.char(ch)
    if not state.cabal_guard(victim) or not (held.newbie or held.ghost or held.ghost_timer > 0):
        return False
    for _attempt in range(6):
        door = game_utils.number_door()
        here = ch.in_room
        pexit = here.exit[door] if here else None
        there = instance.rooms.get(pexit.to_room) if pexit and pexit.to_room is not None else None
        if there is None or there.packs["kbk"].cabal:
            continue
        handler_game.act("$N growls with rage and throws you out of the room!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$N growls with rage and throws $n out of the room!", ch, None, victim, merc.TO_ROOM)
        cast("Any", here).get(ch)
        there.put(ch)
        ch.do_look("auto")
        held.ghost_timer = 1
        fight.stop_fighting(victim, True)
        return True
    return False


def mob_hit(ch: Living, victim: Living, dt: int | str) -> None:
    """KBK fight.c mob_hit 628-797: a mob's round. Its blow, an area attack,
    haste, the second and third attacks (and blows of a second weapon), the
    Obsidian Palace's extra hits, one skill by its off flags when it may act,
    and the extra attacks of its num_attacks (Mob.num_attacks: the area
    file's AMOD)."""
    state = _state()
    mob = cast("Npc", ch)
    one_hit(ch, victim, dt)
    if ch.fighting != victim:
        return
    if mob.off_flags & OffFlag.AREA_ATTACK:
        for vch_id in fight._char_list_from_room_head(cast("Any", ch.in_room)):
            vch = instance.characters.get(vch_id)
            if vch is not None and vch != victim and vch.fighting == ch:
                one_hit(ch, vch, dt)
    slow = ch.is_affected(AffectFlag.SLOW)
    if ch.is_affected(AffectFlag.HASTE) or (mob.off_flags & OffFlag.FAST and not slow):
        one_hit(ch, victim, dt)
    if ch.fighting != victim or dt == "backstab":
        return
    chance = c_div(state.skill(ch, "second attack"), 2)
    dual_chance = c_div(ch.level * 2, 3)
    if slow and not mob.off_flags & OffFlag.FAST:
        dual_chance, chance = c_div(dual_chance, 2), c_div(chance, 2)
    if game_utils.number_percent() < chance:
        one_hit(ch, victim, dt)
        if ch.fighting != victim:
            return
    # KBK: dual_chance *= 6 / 4, in ints: 1.
    if game_utils.number_percent() < dual_chance and state.second_weapon(ch):
        one_hit(ch, victim, "dual wield")
        if ch.fighting != victim:
            return
    chance = c_div(state.skill(ch, "third attack"), 4)
    dual_chance = 0  # KBK: dual_chance *= 2 / 3, in ints: 0
    if slow and not mob.off_flags & OffFlag.FAST:
        chance = 0
    if game_utils.number_percent() < chance:
        one_hit(ch, victim, dt)
        if ch.fighting != victim:
            return
    if game_utils.number_percent() < dual_chance and state.second_weapon(ch):
        one_hit(ch, victim, "dual wield")
        if ch.fighting != victim:
            return
    if 28000 <= mob.vnum <= 28011:
        for _hit in range(game_utils.number_range(1, 2)):
            one_hit(ch, victim, dt)
            if ch.fighting != victim:
                return
    if ch.wait > 0:
        return
    mob_skill(mob)
    for _extra in range(min(state.char(ch).num_attacks, 20)):
        one_hit(ch, victim, dt)


def mob_skill(mob: Npc) -> None:
    """KBK fight.c mob_hit 727-790: one of ten, by the mob's off flags."""
    state = _state()
    off = mob.off_flags
    undead_drain = state.flag(OffFlag, "undead_drain")
    number = game_utils.number_range(0, 9)
    if number == 0:
        if off & OffFlag.BASH:
            state.do(mob, "bash")
        elif off & OffFlag.TAIL:
            state.do(mob, "tail")
    elif number == 1:
        if off & OffFlag.BERSERK and not mob.is_affected(AffectFlag.BERSERK):
            state.do(mob, "berserk")
    elif number == 2:
        if off & OffFlag.DISARM or (
            mob.get_weapon_sn() != "hand to hand" and mob.act & (ActFlag.WARRIOR | ActFlag.THIEF)
        ):
            state.do(mob, "disarm")
    elif number == 3:
        if off & OffFlag.KICK:
            state.do(mob, "kick")
    elif number == 4:
        if off & OffFlag.DIRT_KICK:
            state.do(mob, "dirt")
    elif number == 5:
        if off & OffFlag.TAIL:
            state.do(mob, "tail")
    elif number == 6:
        if off & OffFlag.TRIP:
            state.do(mob, "trip")
    elif number == 7:
        if off & OffFlag.CRUSH:
            state.do(mob, "crush")
    elif number == 8:
        if off & OffFlag.BACKSTAB:
            state.do(mob, "backstab")
        elif off & undead_drain:
            state.do(mob, "undead_drain")
    elif number == 9:
        if off & undead_drain:
            state.do(mob, "undead_drain")
