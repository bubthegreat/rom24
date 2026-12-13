"""Small pieces of KBK's C that the spells of magic.c (second half) use.
Shared code of the pack (README, "Shared code"): get it with
``api.pack_module("kbk/lib/spells_magicB_helpers.py")`` inside the function
that uses it. It registers nothing and keeps no state.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, merc, nanny, registry, state_checks
from rom24.flags import AffectFlag, CommFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_room import Room
    from rom24.living import Living

MIN_LEVEL_TO_PK = 10  # KBK merc.h 2015
ROOM_VNUM_TEMPLE = 3001  # KBK merc.h 1763
# KBK tables.c 136-146 hometown_table: each hometown's recall room (Char.hometown is the index).
HOMETOWN_RECALL = (0, 3054, 9609, 768, 20463, 1213)


def _state() -> types.ModuleType:
    return registry.module_of("kbk/lib/state.py")


def spell_aftype(ch: Living) -> int:
    """KBK extra.c get_spell_aftype 1240-1251: a communer's spells are
    communes; everyone else's (a mob's too: its class is 0, a warrior) are
    spells."""
    state = _state()
    guild = ch.guild if ch.is_pc else None
    return cast("int", state.AFT_COMMUNE if getattr(guild, "ctype", "") == "communer" else state.AFT_SPELL)


def affect(
    sn: str,
    level: int,
    duration: int,
    *,
    location: int = merc.APPLY_NONE,
    modifier: int = 0,
    bitvector: int = 0,
    where: int = merc.TO_AFFECTS,
    aftype: int = 0,
    name: str = "",
    owner: str = "",
    msg: str = "",
) -> handler_game.AFFECT_DATA:
    """KBK handler.c init_affect 1198-1217 and the fields a spell then sets:
    an affect with KBK's aftype, name, owner_name and affect_list_msg."""
    af = handler_game.AFFECT_DATA(
        where=where, type=sn, level=level, duration=duration, location=location, modifier=modifier, bitvector=bitvector
    )
    kbk = _state().affect(af)
    kbk.aftype, kbk.name, kbk.owner_name, kbk.affect_list_msg = aftype, name, owner, msg
    return af


def is_neutral(ch: Living) -> bool:
    """KBK merc.h IS_NEUTRAL: neither good nor evil (alignment 0)."""
    state = _state()
    return not state.is_good(ch) and not state.is_evil(ch)


def can_pk(ch: Living, victim: Living) -> bool:
    """KBK handler.c can_pk 1089-1108."""
    if ch is victim:
        return True
    if ch.is_npc() or victim.is_npc() or is_ghost(ch) or is_ghost(victim):
        return False
    if ch.level < MIN_LEVEL_TO_PK or victim.level < MIN_LEVEL_TO_PK:
        return False
    state = _state()
    return not state.char(victim).newbie and not state.char(ch).newbie


def is_ghost(ch: Living) -> bool:
    """KBK's ch->ghost > 0: this pack's permanent ghost (hooks/ghosts.py)."""
    return bool(ch.is_pc and _state().char(ch).ghost)


def room_cabal(room: Room) -> str:
    """KBK room->cabal: the cabal a room belongs to ("": none)."""
    return cast("str", api.pack_module("kbk/lib/cabals_helpers.py").of(room))


def is_explore(room: Room | None) -> bool:
    """KBK merc.h IS_EXPLORE 3245: the room's area counts for exploration."""
    area = room.in_area if room is not None else None
    return bool(area is not None and area.packs["kbk"].explore)


def myell(ch: Living, argument: str) -> None:
    """KBK act_comm.c do_myell 1358-1413: a yell the game makes a victim
    give, heard in its area. Garble changes it once for the yeller and again
    for each listener but an enforcer, who hears it "in panic"."""
    comm = registry.module_of("kbk/commands/cmds_info_comm.py")
    state = _state()
    if ch.invis_level >= merc.LEVEL_HERO:
        return
    if ch.comm & CommFlag.NOSHOUT:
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
    argument = cast("str", comm.garble(ch, argument))
    if ch.is_affected("deafen"):
        argument = cast("str", comm.upstring(argument))
    handler_game.act("You yell '$t'", ch, argument, None, merc.TO_CHAR)
    area = cast("Room", ch.in_room).area  # Room: the yeller is somewhere
    for d in merc.descriptor_list:
        other = cast("Living | None", d.character)
        if (
            d.is_connected(nanny.con_playing)
            and other is not None
            and other is not ch
            and other.in_room is not None
            and other.in_room.area == area
            and not other.comm & CommFlag.QUIET
        ):
            if state.char(other).cabal != "enforcer":
                argument = cast("str", comm.garble(ch, argument))
                handler_game.act("$n yells '$t'", ch, argument, other, merc.TO_VICT)
            else:
                handler_game.act("$n yells in panic '$t'", ch, argument, other, merc.TO_VICT)


def trusts(ch: Living, victim: Living) -> bool:
    """KBK extra.c trusts 1329-1336: only a player trusts, and only itself."""
    if ch.is_npc() or victim.is_npc():
        return False
    return ch is victim


def un_camouflage(ch: Living) -> None:
    """KBK act_move.c un_camouflage 2289-2298."""
    camouflage = _state().flag(AffectFlag, "camouflage")
    if ch.is_affected(camouflage):
        ch.affected_by &= ~camouflage
        handler_game.act("$n steps out from their cover.", ch, None, None, merc.TO_ROOM)
        ch.send("You step out from your cover.\n")


def un_hide(ch: Living) -> None:
    """KBK act_move.c un_hide 2314-2323."""
    if ch.is_affected(AffectFlag.HIDE):
        ch.affected_by &= ~AffectFlag.HIDE
        handler_game.act("$n steps out of the shadows.", ch, None, None, merc.TO_ROOM)
        ch.send("You step out of the shadows.\n")


def un_sneak(ch: Living) -> None:
    """KBK act_move.c un_sneak 2337-2349. KBK's races 3, 4 and 5 (the elves)
    move quietly anyway."""
    if ch.race.name in ("elf", "dark-elf", "drow"):
        return
    if ch.is_affected(AffectFlag.SNEAK):
        ch.affect_strip("sneak")
        ch.affected_by &= ~AffectFlag.SNEAK
        ch.send("You trample around loudly again.\n")


def un_earthfade(ch: Living) -> None:
    """KBK act_move.c un_earthfade 2351-2364."""
    if ch.is_affected("earthfade"):
        ch.affect_strip("earthfade")
        handler_game.act("$n slowly emerges from the ground.", ch, None, None, merc.TO_ROOM)
        ch.send("You slowly emerge from the ground.\n")
        state_checks.WAIT_STATE(ch, 8)


def saves_dispel(dis_level: int, spell_level: int, duration: int) -> bool:
    """KBK magic.c saves_dispel 304-314: no draw for a permanent affect."""
    if duration == -1:
        return True
    save = max(20, min(68 + (spell_level - dis_level) * 5, 80))
    return game_utils.number_percent() < save


def check_dispel(dis_level: int, victim: Living, sn: str) -> bool:
    """KBK magic.c check_dispel 10479-10503: the first affect of ``sn`` that
    fails its save goes, all of that spell with it. A save costs nothing
    (stock's lowers the affect's level)."""
    for af in victim.affected[:]:
        if af.type == sn and not saves_dispel(dis_level, af.level, af.duration):
            victim.affect_strip(sn)
            if sn in const.skill_table and const.skill_table[sn].msg_off:
                victim.send(const.skill_table[sn].msg_off + "\n")
            return True
    return False


# KBK magic.c check_spellcraft 8033-8078: how each spell's chance moves.
_SPELLCRAFT_SHIFT = {
    "windwall": None, "tsunami": None,
    "fireball": -12, "iceball": -12, "cone of cold": -12,
    "acid blast": -10, "concatenate": -10,
    "magic missle": 10, "chill touch": 10, "firestream": 10, "color spray": 10,  # KBK's spellings
    "fire and ice": -6, "earthmaw": -11,
}


def check_spellcraft(ch: Living, sn: str) -> bool:
    """KBK magic.c check_spellcraft 8033-8078: a player's spellcraft lifts
    the spell's damage."""
    state = _state()
    if ch.is_npc():
        return False
    chance = state.skill(ch, "spellcraft")
    guild = ch.guild
    if chance == 0 or guild is None or ch.level < guild.level_of(const.skill_table["spellcraft"]):
        return False
    chance //= 5
    shift = _SPELLCRAFT_SHIFT.get(sn, 0)
    chance = 0 if shift is None else chance + shift
    chance += game_utils.c_div(state.hitroll(ch), 5)
    if game_utils.number_percent() > chance:
        state.improve(ch, "spellcraft", False, 6)
        return False
    state.improve(ch, "spellcraft", True, 6)
    if state_checks.IS_IMMORTAL(ch):
        ch.send("Spellcraft boost now!\n")
    return True


def spellcraft_dam(num: int, die: int) -> int:
    """KBK magic.c spellcraft_dam 8080-8095: about the most of ``num`` dice
    of ``die``."""
    if num == 0 or die == 0:
        return 0
    if die == 1:
        return num
    if die == 2:
        return num * 2
    if die == 3:
        return num * game_utils.number_range(2, 3)
    return (num * die) // 2 + game_utils.dice(num // 2, die)
