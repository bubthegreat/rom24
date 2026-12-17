"""KBK's races, classes, skills and groups in a running game (tools/convert_tables.py)."""

import json
import os

import pytest
from helpers import run

from rom24 import const, hooks, interp, loading, merc

KBK_CLASSES = [
    "warrior",
    "thief",
    "zealot",
    "paladin",
    "anti-paladin",
    "ranger",
    "druid",
    "channeler",
    "assassin",
    "necromancer",
    "elementalist",
    "bard",
    "healer",
]
# const.c pc_race_table 437-486, without row 0 ("null race").
KBK_PC_RACES = [
    "human",
    "dwarf",
    "elf",
    "svirfnebli",
    "dark-elf",
    "centaur",
    "troll",
    "cloud",
    "gnome",
    "draconian",
    "ethereal",
    "changeling",
    "arial",
    "fire",
    "duergar",
    "storm",
    "lich",
    "angel",
    "wood-elf",
    "illithid",
    "vuuhu",
    "ruugrah",
    "malefisti",
]
SET_RACES = {"changeling", "lich", "angel", "vuuhu", "ruugrah", "malefisti"}  # set_race: no new character picks one


def test_kbks_races_and_classes_and_no_others(booted_world):
    assert list(const.pc_race_table) == KBK_PC_RACES
    assert list(const.races_to_pick()) == [name for name in KBK_PC_RACES if name not in SET_RACES]
    assert (
        len(const.race_table) == 50
        and "null" in const.race_table
        and "giant" not in const.race_table
        and "bat" in const.race_table
    )
    assert list(const.guild_table) == KBK_CLASSES and const.first_guild().name == "warrior"
    assert "mage basics" not in const.group_table and len(const.group_table) == 35


def test_a_race_row(booted_world):
    """const.c 191-194 and 441."""
    dwarf = const.pc_race_table["dwarf"]
    assert type(dwarf).__name__ == "KbkPcRace"
    assert (dwarf.align, dwarf.xpadd, dwarf.classes) == ("gn", 250, ["warrior", "zealot", "paladin", "healer"])
    assert dwarf.stats == dwarf.max_stats == [22, 18, 22, 16, 25] and dwarf.skills == ["berserk"]
    assert dwarf.aff & const.AffectFlag.INFRARED and dwarf.vuln & const.ImmFlag.DROWNING
    assert dwarf.stat_cap(merc.STAT_CON, False) == 25 and dwarf.train_cap(merc.STAT_DEX, True) == 16
    human = const.pc_race_table["human"]
    assert (human.stat_cap(merc.STAT_STR, True), human.stat_cap(merc.STAT_STR, False)) == (23, 20)


def test_a_class_row(booted_world):
    """const.c 489-505 and titles.c."""
    warrior = const.guild_table["warrior"]
    assert (warrior.who_name, warrior.align, warrior.xpadd, warrior.ctype) == ("War", "any", 0, "fighter")
    assert (warrior.weapon, warrior.guild_rooms, warrior.thac0_32, warrior.hp_max) == (
        3702,
        [3022, 8818, 20408],
        -10,
        19,
    )
    assert warrior.titles[1] == ["Swordpupil", "Swordpupil"] and len(warrior.titles) == merc.MAX_LEVEL + 1
    paladin = const.guild_table["paladin"]
    assert (paladin.align, paladin.xpadd, paladin.ctype, paladin.fMana) == ("g", 500, "communer", True)
    assert const.guild_table["zealot"].base_group == "class basics"  # its C row says "class  basics"


@pytest.mark.parametrize(
    "skill, guild, level, rating",
    [
        ("absorb", "channeler", 33, 1),  # const.c 950: a spell with no code here
        ("absorb", "warrior", 53, 1),
        ("acid needles", "necromancer", 51, 1),
        ("embalm", "necromancer", 15, 1),  # a skill
        ("backstab", "thief", 1, 1),  # stock's skill, KBK's row
        ("backstab", "warrior", 53, 0),
        ("haggle", "thief", 8, 2),
        ("haggle", "healer", 0, 2),  # its C row has 12 levels; C makes the 13th 0
        ("cure light", "zealot", 3, 1),  # stock's spell: core's code, KBK's levels
        ("cure light", "healer", 1, 1),
        ("cure light", "warrior", 53, 1),
        ("fireball", "elementalist", 27, 1),
        ("vampiric touch", "necromancer", 35, 1),  # this pack's spell
    ],
)
def test_a_skills_level_and_rating_for_a_class(booted_world, skill, guild, level, rating):
    row = const.skill_table[skill]
    assert (const.guild_table[guild].level_of(row), const.guild_table[guild].rating_of(row)) == (level, rating)


def test_stock_spells_keep_cores_code_and_the_others_are_gone(booted_world):
    assert const.SPELLS.source("cure light").startswith("core/spells/")
    assert const.SPELLS.source("fireball").startswith("kbk/spells/")  # KBK's own fireball
    assert const.SPELLS.source("animate dead").startswith("kbk/spells/")
    assert "farsight" not in const.skill_table and "nexus" not in const.skill_table  # KBK has no such spell
    assert list(const.skill_table)[:3] == ["reserved", "absorb", "acid blast"]  # KBK's order, for prefixes


def _kbk_skills():
    with open(os.path.join(os.path.dirname(__file__), "..", "..", "kbk_skills.json"), encoding="utf-8") as fp:
        return json.load(fp)


def test_a_spell_with_no_code_loads_and_is_told(players, said, monkeypatch):
    # A spell of KBK's that no part has written yet: the first in the table,
    # or, when every one is written, the first that is, made unwritten here.
    kbk = _kbk_skills()
    unwritten = [
        name
        for name, row in const.skill_table.items()
        if row.spell_fun is const.SPELL_FUN_NULL
        and row.slot
        and kbk.get(name, {}).get("function") not in (None, "NULL")
    ]
    name = unwritten[0] if unwritten else next(n for n, r in const.skill_table.items() if r.slot and n in _kbk_skills())
    if not unwritten:
        monkeypatch.setitem(
            const.skill_table, name, const.skill_table[name].model_copy(update={"spell_fun": const.SPELL_FUN_NULL})
        )
    ch = players("Tablecast", guild="channeler", level=40)
    ch.learned[name] = 100
    assert "You don't know any spells of that name." in run(ch, "cast '%s'" % name)
    hooks.boot_finished(4000, 5, 1.0)
    told = loading.report.missing["kbk skills"]
    assert "spell %r: KBK's %s is not written yet" % (name, _kbk_skills()[name]["function"]) in told
    assert not any("no code uses it" in line for line in told)
    assert not any("'backstab'" in line or "'fireball'" in line or "'reserved'" in line for line in told)


@pytest.mark.parametrize(
    "race, guild, choices",
    [
        ("human", "warrior", {"g": 1000, "n": 0, "e": -1000}),  # comm.c 2152: any and any
        ("human", "zealot", {"g": 1000, "e": -1000}),  # any and GE
        ("dwarf", "warrior", {"g": 1000, "n": 0}),  # GN and any
        ("dwarf", "paladin", {"g": 1000}),
        ("dwarf", "zealot", {}),  # GN and GE: no test of comm.c takes it
        ("svirfnebli", "thief", {"n": 0}),
        ("elf", "ranger", {"g": 1000}),
        ("human", "necromancer", {"e": -1000}),
    ],
)
def test_the_alignments_a_race_and_a_class_allow(booted_world, race, guild, choices):
    assert hooks.alignment_choices(const.pc_race_table[race], const.guild_table[guild]) == choices


def test_a_new_dwarf_picks_only_kbks_classes(new_player):
    d, type_in = new_player()
    for line in ("Kbkdwarf", "y", "secret1", "secret1", "dwarf"):
        type_in(line)
    assert "Your race may be one of these classes:\r\nwarrior zealot paladin healer \r\n" in type_in("m")
    assert "Your race may only be one of these classes:" in type_in("thief")
    type_in("warrior")
    told = type_in("")  # KBK's creation (hooks/creation.py): a Return for the stats
    assert "You may be good or neutral.\nWhich alignment (G/N)? " in told.replace("\r", "")
    assert "That's not a valid alignment." in type_in("e")
    assert "Which ethos (L/N/C)?" in type_in("n")
    assert (d.character.guild.name, d.character.alignment) == ("warrior", 0)


def test_a_new_dwarf_zealot_is_not_asked(new_player):
    d, type_in = new_player()
    for line in ("Kbkzealot", "y", "secret1", "secret1", "dwarf", "f", "zealot"):
        type_in(line)
    told = type_in("") + type_in("")  # the stats, then KBK's Return for an alignment not asked
    assert "alignment" not in told and "Which ethos (L/N/C)?" in told
    assert d.character.alignment == 0


def test_a_pose_of_a_class_kbk_gives_none(players, said):
    """KBK act_comm.c pose_table has columns for the first four classes."""
    assert const.guild_table["necromancer"].poses == [] and len(const.guild_table["warrior"].poses) == 17
    ch = players("Tablepose", guild="necromancer")
    run(ch, "pose")
    assert said(ch) == ""
    assert const.guild_table["warrior"].poses[0] == ["You sizzle with energy.", "$n sizzles with energy."]


def test_the_lich_and_the_necromancer(booted_world):
    lich = const.race_table["lich"]
    assert type(lich).__name__ == "Lich" and not lich.new_characters and lich.classes == ["necromancer"]
    necromancer = const.guild_table["necromancer"]
    assert (necromancer.align, necromancer.xpadd, necromancer.attr_prime) == ("e", 100, merc.STAT_INT)
    assert {"animate dead", "vampiric touch", "chill touch"} <= set(const.group_table["class basics"].spells)


# KBK's skills that KBK's own C never reads: no command, no spell, and no
# gsn_ use outside const.c and db.c (check_block, do_iron_resolve and
# do_quiet_movement exist but nothing calls them). They are table rows only.
KBK_NEVER_USED = {
    "mutilated left hand",
    "mutilated right hand",
    "mutilated left arm",
    "mutilated right arm",
    "mutilated left leg",
    "mutilated right leg",
    "icy wind",
    "mind sear",
    "counter",
    "quiet movement",
    "iron resolve",
    "tactics",
    "strange form",
    "bite",
    "block",
    "deathblow",
    "unarmed offense",
    "bear call",
    "prevent",
    "dark blessing",
    "rage of Dioxide",
    "body of steel",
    "body of clay",
    "body of wood",
    "body of iron",
    "artic fury",
    "body reconstruction",
    "integrate style",
    "savants armor",
    "mystic affinity",
}


def _pack_source() -> str:
    pack = os.path.join(os.path.dirname(__file__), "..", "..")
    text = []
    for root, dirs, files in os.walk(pack):
        dirs[:] = [d for d in dirs if d not in ("tests", "__pycache__")]
        text.extend(open(os.path.join(root, f), encoding="utf-8").read() for f in files if f.endswith(".py"))
    return "\n".join(text)


def test_every_passive_skill_is_used_by_pack_code():
    """A KBK skill with no spell, no command and no stock code is read by name
    in the pack's code (get_skill, check_improve, an affect), unless KBK's own
    C never reads it either."""
    source = _pack_source()
    passive = [
        name
        for name, kbk in _kbk_skills().items()
        if name in const.skill_table
        and name != "reserved"
        and const.skill_table[name].spell_fun is None
        and not kbk["stock"]
        and name not in interp.cmd_table
    ]
    unused = sorted(n for n in passive if '"%s"' % n not in source and "'%s'" % n not in source)
    assert unused == sorted(KBK_NEVER_USED & set(passive))


def test_a_row_whose_kbk_function_is_null_is_not_told():
    """KBK rows such as 'icelance wound' have no function in KBK's C either
    (const.c: NULL): they name an affect. The load report does not call them
    unwritten."""
    from rom24 import api

    told = api.pack_module("kbk/hooks/skills_named.py").unwritten()
    assert not any("KBK's NULL" in line for line in told)
