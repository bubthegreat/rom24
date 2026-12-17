"""KBK's races and classes (const.c pc_race_table 437, class_table 489): what
their rows hold that stock's do not, and the rules of creation that read it
(comm.c CON_GET_NEW_CLASS 2035-2096, CON_GET_ALIGNMENT 2151-2245). The rows are
race_table.json and guild_table.json, from tools/convert_tables.py."""

from __future__ import annotations

import json
import os
from typing import TYPE_CHECKING, cast, override

from rom24 import api, const, handler_game, merc

if TYPE_CHECKING:
    from rom24.living import Living

_PACK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class KbkPcRace(api.PcRace):
    """A KBK player race. Its race_table.json row adds an alignment rule, an experience cost and the classes it may take.
    The attribute caps are the race's own max_stats."""

    align: str  # merc.h ALIGN_*: "any", "gn", "ne", "ge", "g", "n" or "e"
    xpadd: int  # what each level costs more (skills.c exp_per_level)
    classes: list[str]  # the classes one of this race may take

    @override
    def stat_cap(self, stat: int, prime: bool) -> int:
        """KBK handler.c get_curr_stat 1007: the race's most, past which no
        affect raises it."""
        return self.max_stats[stat]

    @override
    def train_cap(self, stat: int, prime: bool) -> int:
        """KBK handler.c get_max_train 1043."""
        return self.max_stats[stat]


class KbkHuman(KbkPcRace):
    """KBK handler.c get_curr_stat 1009-1021 and get_max_train 1045-1055: a
    human goes to 23 in the attribute of its class."""

    @override
    def stat_cap(self, stat: int, prime: bool) -> int:
        return 23 if prime else super().stat_cap(stat, prime)

    @override
    def train_cap(self, stat: int, prime: bool) -> int:
        return 23 if prime else super().train_cap(stat, prime)


@api.race("lich")
class Lich(KbkPcRace):
    """KBK const.c 267 and 470. A lich is made from a character, not picked by
    a new one."""

    @override
    def shrugs_off(self, ch: Living, skill: str, tick: bool = False) -> bool:
        """KBK magic.c 1263 (blindness: the caster only fails) and 4495, and
        update.c 1049 and 1121."""
        if skill == "poison" and not tick:
            handler_game.act("$n ignores the poison completely.", ch, None, None, merc.TO_ROOM)
            ch.send("You ignore the poison completely.\n")
        elif skill == "poison":
            ch.send("Your undead body ignores the poison.\n")
        elif skill == "plague" and tick:
            ch.send("You ignore the plague completely.\n")
        return skill in ("poison", "plague", "blindness")


class KbkGuild(api.Guild):
    """A KBK class. Its guild_table.json row adds an alignment rule, an experience cost and a kind (caster, communer, sing or fighter)."""

    align: str  # as a race's
    xpadd: int
    ctype: str  # merc.h CLASS_*: "caster", "communer", "sing" or "fighter"


def _rows(table: str) -> dict[str, dict[str, object]]:
    with open(os.path.join(_PACK, table + ".json"), encoding="utf-8") as fp:
        return cast("dict[str, dict[str, object]]", json.load(fp))  # the converter writes it so


def _over_another(sources: list[str]) -> bool:
    """Does another pack have a class for that row (core: the human, the thief)?"""
    return any(not source.startswith("kbk/") for source in sources)


for _name, _row in _rows("race_table").items():
    if "xpadd" in _row and _name != "lich":
        mine = KbkHuman if _name == "human" else KbkPcRace
        api.race(_name, override=_over_another([layer.source for layer in const.RACES.layers(_name)]))(mine)
for _name in _rows("guild_table"):
    api.guild(_name, override=_over_another([layer.source for layer in const.GUILDS.layers(_name)]))(KbkGuild)


# --- creation -----------------------------------------------------------------------

_GOOD, _NEUTRAL, _EVIL = {"g": 1000}, {"n": 0}, {"e": -1000}


@api.hook(api.hooks.may_choose_class)
def may_choose_class(race: const.PcRace, guild: const.Guild) -> bool | None:
    """comm.c 2060: the race's classes."""
    return guild.name in race.classes if isinstance(race, KbkPcRace) else None


@api.hook(api.hooks.alignment_choices)
def alignment_choices(race: const.PcRace, guild: const.Guild) -> dict[str, int] | None:
    """comm.c 2151-2245, in its order. A pair that none of its tests takes (a
    dwarf zealot: GN and GE) is not asked, and stays neutral."""
    if not isinstance(race, KbkPcRace) or not isinstance(guild, KbkGuild):
        return None
    pair = {race.align, guild.align}
    if pair == {"any"}:
        return _GOOD | _NEUTRAL | _EVIL
    for both, choices in (("ge", _GOOD | _EVIL), ("gn", _GOOD | _NEUTRAL), ("ne", _NEUTRAL | _EVIL)):
        if pair in ({both}, {"any", both}):
            return choices
    if "g" in pair:
        return _GOOD
    if "n" in pair or pair == {"gn", "ne"}:
        return _NEUTRAL
    if "e" in pair:
        return _EVIL
    return {}
