"""`mset <mob> <stat> <value>` (wave 7, Task 16a).

Stock do_mset (act_wiz.c 3367-3445) checks a new str, int, wis, dex or
con against get_max_train(victim, stat). Stock get_max_train (handler.c
753-758) takes any character: `if (IS_NPC(ch) || ch->level >
LEVEL_IMMORTAL) return 25;`. So a mob's stat can be set from 3 to 25.

The port kept get_max_train on Pc only, so `mset <mob> str 18` raised
AttributeError: the immortal saw nothing, and the boundary guard posted
the error to Discord.
"""
import pytest

from helpers import _room, make_pc, run, spawn_mob
from rom24 import merc

ROOM = 3008
CITYGUARD = 3068

STATS = [
    ("str", merc.STAT_STR, "Strength range is 3 to 25\n."),
    ("int", merc.STAT_INT, "Intelligence range is 3 to 25.\n"),
    ("wis", merc.STAT_WIS, "Wisdom range is 3 to 25.\n"),
    ("dex", merc.STAT_DEX, "Dexterity range is 3 to 25.\n"),
    ("con", merc.STAT_CON, "Constitution range is 3 to 25.\n"),
]


@pytest.fixture
def imm_and_mob(booted_world):
    imm = make_pc(name="Msetmobimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    yield imm, mob
    mob.extract(True)
    imm.extract(True)


@pytest.mark.parametrize("field,stat,_range", STATS)
def test_mset_sets_a_mob_stat(discord, imm_and_mob, field, stat, _range):
    imm, mob = imm_and_mob
    assert run(imm, "mset cityguard %s 21" % field) == ""
    assert mob.perm_stat[stat] == 21
    assert discord.drain() == []


@pytest.mark.parametrize("field,stat,range_line", STATS)
def test_a_mob_stat_tops_out_at_25(discord, imm_and_mob, field, stat, range_line):
    imm, mob = imm_and_mob
    before = mob.perm_stat[stat]
    assert run(imm, "mset cityguard %s 26" % field) == range_line
    assert mob.perm_stat[stat] == before
    assert discord.drain() == []
