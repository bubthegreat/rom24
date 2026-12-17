"""tools/convert_tables.py reads KBK's C tables as a C compiler would."""

import importlib
import json
import os
import pathlib
import sys

import pytest

from rom24 import flags, registry

PACK = pathlib.Path(__file__).parents[1]
KBK_SRC = pathlib.Path.home() / "Development" / "kbk" / "src"

MERC_H = """
#define A 1
#define B 2
#define C 4
#define D 8
#define H 128
#define J 512
#define K 1024
#define L 2048
#define M 4096
#define R 131072
#define T 524288
#define V 2097152
#define AFF_INFRARED (J)
#define AFF_FLYING (T)
#define RES_POISON (L) /* a comment */
#define VULN_DROWNING (R)
#define TAR_IGNORE 0
#define TAR_CHAR_SELF 3
#define POS_STANDING 8
#define SIZE_MEDIUM 2
#define SIZE_TINY 0
#define OBJ_VNUM_SCHOOL_SWORD 3702
#define OBJ_VNUM_SCHOOL_DAGGER 3701
#define CLASS_CASTER 0
#define CLASS_COMMUNER 1
#define CLASS_SING 2
#define CLASS_FIGHTER 3
#define CLASS_WARRIOR 0
#define CMD_NONE 0
#define CMD_SPELL 1
#define CMD_COMMUNE 2
#define CMD_POWER 3
#define CMD_BOTH 4
#define ALIGN_NONE 0
#define ALIGN_G 1
#define ALIGN_N 2
#define ALIGN_GN 3
#define ALIGN_E 4
#define ALIGN_GE 5
#define ALIGN_NE 6
#define ALIGN_ANY 7
#define MAX_LEVEL 60
#define MAX_CLASS 2
"""

CONST_C = """
#include "include.h"
const struct race_type race_table[] =
    {
        {"null", FALSE, 0, 0, 0, 0, 0, 0, 0, 0},
        {"human", TRUE, 0, 0, 0, 0, 0, 0, A | H | M | V, A | B | C | D},
        {"dwarf", TRUE,
         0, AFF_INFRARED, 0,
         0, RES_POISON, VULN_DROWNING,
         A | H | M | V, A | B},
        {"bat", FALSE, 0, AFF_FLYING, 0, 0, 0, 0, A, A | K},
        {NULL, 0, 0, 0, 0, 0, 0}};

const struct pc_race_type pc_race_table[] =
    {
        {"null race", "", 0, 0, {""}, {0, 0}, {13, 13, 13, 13, 13}, {18, 18, 18, 18, 18}, 0, FALSE},
        {"human", "Human", ALIGN_ANY, 0, {""}, {1, 1}, {0, 0, 0, 0, 00}, {20, 20, 20, 20, 20}, SIZE_MEDIUM, FALSE},
        {"dwarf", "Dwarf", ALIGN_GN, 250, {"berserk", "lore"}, {1, 0}, {2, -2, 1, -1, 3}, {22, 18, 22, 16, 25}, SIZE_MEDIUM, TRUE},
};

const struct class_type class_table[MAX_CLASS] =
    {
        {// 0
         "warrior", "War", ALIGN_ANY, 0, OBJ_VNUM_SCHOOL_SWORD, {3022, 8818, 20408}, 75, 20, -10, 8, 19, FALSE,
         "class basics", "class default", CLASS_FIGHTER},
        {// 1
         "necromancer", "Nec", ALIGN_E, 100, OBJ_VNUM_SCHOOL_DAGGER, {3363}, 75, 20, -2, 7, 15, TRUE,
         "class  basics", "class default", CLASS_CASTER},
};

#define SLOT(n) n
const struct skill_type skill_table[MAX_SKILL] =
    {
        {"reserved", {99, 99}, {99, 99}, 0, TAR_IGNORE, POS_STANDING, NULL, SLOT(0), 0, 0, "", "", "", CMD_NONE},
        {"absorb",
         {53, 33},
         {1, 1},
         spell_absorb,
         TAR_CHAR_SELF,
         POS_STANDING,
         &gsn_absorb,
         SLOT(551),
         100,
         12,
         "",
         "The shimmering " "fields fade.",
         "$p's field fades.",
         CMD_SPELL},
        {"fireball", {53, 27}, {1, 2}, spell_fireball, TAR_IGNORE, POS_STANDING, NULL, SLOT(26), 15, 12, "fireball", "!Fireball!", "", CMD_BOTH},
        {"haggle", {14}, {2, 2}, spell_null, TAR_IGNORE, POS_STANDING, &gsn_haggle, SLOT(0), 0, 0, "", "!Haggle!", "", CMD_NONE},
        {"awareness", {53, 1}, {1, 1}, spell_null, TAR_IGNORE, POS_STANDING, &gsn_awareness, 0, 0, 0, "", "It lessens.", 0},
        /* {"commented", {1, 1}, {1, 1}, spell_null, 0, 0, NULL, 0, 0, 0, "", "", "", 0}, */
        {"absorb", {1, 1}, {1, 1}, spell_null, TAR_IGNORE, POS_STANDING, NULL, SLOT(0), 0, 0, "", "", "", CMD_NONE},
};

const struct group_type group_table[MAX_GROUP] =
    {
        {"class basics", {0, 0}, {"fireball", "", "haggle"}},
        {"class default", {0, 0}, {""}},
        {"lich", {0}, {"minion tactics"}},
};
"""

POSES = """
const struct pose_table_type pose_table[] =
    {
        {{"You sizzle with energy.",
          "$n sizzles with energy."}},
        {{"Blue sparks fly from your fingers.",
          "Blue sparks fly from $n's fingers."}}};

void do_pose(CHAR_DATA *ch, char *argument)
{
    level = UMIN(ch->level, sizeof(pose_table) / sizeof(pose_table[0]) - 1);
}
"""

HOMETOWNS = """
const struct hometown_type hometown_table[MAX_HOMETOWN] =
    {
        {"", 0, 0, ALIGN_NONE, ETHOS_NONE, 0},
        {"Midgaard", 3054, 3010, ALIGN_ANY, ETHOS_ANY, 0},
};
"""


def _titles():
    levels = ",\n".join('{"%s %d", "%s %d"}' % (who, level, who, level) for level in range(61) for who in ("Man",))
    return "char *const title_table[MAX_CLASS][MAX_LEVEL + 1][2] =\n{\n{%s},\n{%s}};\n" % (
        levels,
        levels.replace("Man", "Nec"),
    )


@pytest.fixture(scope="module")
def tool():
    """The tool as a module. It loads the pack's flags and sections (through
    convert_areas): both go again afterwards."""
    before, bring_back = set(registry.sources()), flags._note()
    sys.path.insert(0, str(PACK / "tools"))
    yield importlib.import_module("convert_tables")
    sys.path.remove(str(PACK / "tools"))
    for name in ("convert_tables", "convert_areas"):
        sys.modules.pop(name, None)
    registry.change([], gone=set(registry.sources()) - before)
    bring_back()


@pytest.fixture
def src(tmp_path):
    for name, text in (
        ("merc.h", MERC_H),
        ("const.c", CONST_C),
        ("act_comm.c", POSES),
        ("tables.c", HOMETOWNS),
        ("titles.c", _titles()),
    ):
        (tmp_path / name).write_text(text, encoding="latin-1")
    return tmp_path


@pytest.fixture
def tables(tool, src):
    return tool.convert(tool.read_kbk(str(src)), {"fireball": "core"}, {"fireball", "haggle", "reserved"}).files


def test_the_races(tables):
    races = tables["race_table.json"]
    assert list(races) == [
        "human",
        "dwarf",
        "bat",
        "null",
    ]  # a mob may be "null" (race 0): last, so no prefix finds it first
    assert races["null"] == {
        "name": "null",
        **{field: [] for field in ("act", "aff", "off", "imm", "res", "vuln", "form", "parts")},
    }
    assert races["bat"] == {
        "name": "bat",
        "act": [],
        "aff": ["flying"],
        "off": [],
        "imm": [],
        "res": [],
        "vuln": [],
        "form": ["edible"],
        "parts": ["head", "eye"],
    }
    dwarf = races["dwarf"]
    assert (dwarf["aff"], dwarf["res"], dwarf["vuln"], dwarf["parts"]) == (
        ["infrared"],
        ["poison"],
        ["drowning"],
        ["head", "arms"],
    )
    assert dwarf["form"] == ["edible", "sentient", "biped", "mammal"]
    assert {
        key: dwarf[key] for key in ("who_name", "points", "class_mult", "skills", "size", "align", "xpadd", "classes")
    } == {
        "who_name": "Dwarf",
        "points": 0,
        "class_mult": {},
        "skills": ["berserk", "lore"],
        "size": 2,
        "align": "gn",
        "xpadd": 250,
        "classes": ["warrior"],
    }
    assert dwarf["stats"] == dwarf["max_stats"] == [22, 18, 22, 16, 25]  # comm.c 2099: the most, at creation
    assert not dwarf["new_characters"] and races["human"]["new_characters"]  # set_race
    assert races["human"]["skills"] == []


def test_the_classes(tables):
    warrior, necromancer = tables["guild_table.json"].values()
    assert {key: warrior[key] for key in warrior if key not in ("titles", "poses", "skills")} == {
        "name": "warrior",
        "who_name": "War",
        "attr_prime": 0,
        "weapon": 3702,
        "guild_rooms": [3022, 8818, 20408],
        "skill_adept": 75,
        "thac0_00": 20,
        "thac0_32": -10,
        "hp_min": 8,
        "hp_max": 19,
        "fMana": False,
        "base_group": "class basics",
        "default_group": "class default",
        "align": "any",
        "xpadd": 0,
        "ctype": "fighter",
    }
    assert warrior["poses"] == [
        ["You sizzle with energy.", "$n sizzles with energy."],
        ["Blue sparks fly from your fingers.", "Blue sparks fly from $n's fingers."],
    ]
    assert necromancer["poses"] == []  # past the columns of pose_table
    assert necromancer["base_group"] == "class basics" and necromancer["attr_prime"] == 1
    assert (necromancer["align"], necromancer["xpadd"], necromancer["ctype"], necromancer["fMana"]) == (
        "e",
        100,
        "caster",
        True,
    )
    assert len(necromancer["titles"]) == 61 and necromancer["titles"][5] == ["Nec 5", "Nec 5"]
    # A spell that code registers has its levels in each class's row.
    assert (warrior["skills"], necromancer["skills"]) == ({"fireball": [53, 1]}, {"fireball": [27, 2]})


def test_the_skills(tables):
    skills = tables["skill_table.json"]
    assert tables["skill_order.json"] == ["reserved", "absorb", "fireball", "haggle", "awareness"]
    assert list(skills) == ["reserved", "absorb", "fireball", "haggle", "awareness"]
    assert skills["fireball"] == {  # core's code, KBK's numbers
        "__override__": True,
        "target": 0,
        "minimum_position": 8,
        "slot": 26,
        "min_mana": 15,
        "beats": 12,
        "noun_damage": "fireball",
        "msg_off": "!Fireball!",
        "msg_obj": "",
    }
    assert skills["absorb"] == {
        "name": "absorb",
        "skill_level": {"warrior": 53, "necromancer": 33},
        "rating": {"warrior": 1, "necromancer": 1},
        "spell_fun": "NULL",
        "target": 3,
        "minimum_position": 8,
        "pgsn": None,
        "slot": 551,
        "min_mana": 100,
        "beats": 12,
        "noun_damage": "",
        "msg_off": "The shimmering fields fade.",
        "msg_obj": "$p's field fades.",
    }  # the second "absorb" row is not read: skill_lookup finds the first
    assert skills["reserved"]["spell_fun"] == "NULL" and skills["haggle"]["spell_fun"] is None
    assert skills["haggle"]["skill_level"] == {"warrior": 14, "necromancer": 0}  # C fills the short list with 0
    assert (skills["awareness"]["msg_off"], skills["awareness"]["msg_obj"]) == ("It lessens.", "")  # C's 0 is NULL
    assert tables["kbk_skills.json"]["absorb"] == {"function": "spell_absorb", "ctype": "spell", "stock": False}
    assert tables["kbk_skills.json"]["fireball"] == {"function": "spell_fireball", "ctype": "both", "stock": True}
    assert tables["kbk_skills.json"]["awareness"]["ctype"] == "none"  # left out: C's 0


def test_the_groups(tables):
    groups = tables["group_table.json"]
    assert groups["class basics"] == {
        "name": "class basics",
        "rating": {"warrior": 0, "necromancer": 0},
        "spells": ["fireball", "haggle"],
    }
    assert groups["class default"]["spells"] == [] and groups["lich"]["rating"] == {"warrior": 0, "necromancer": 0}


def test_the_count_of_the_source_is_the_same(tool, src):
    tables = tool.convert(tool.read_kbk(str(src)), {}, set())
    assert (
        tool.count_source(str(src))
        == tool.counts(tables)
        == {
            "races": 4,
            "pc races": 2,
            "classes": 2,
            "titles": 122,
            "skills": 5,
            "groups": 3,
            "hometowns": 1,
        }
    )
    assert tool.main(["--check", str(src)]) == 0


def test_the_c_reader(tool):
    defines = tool.Defines("#define A 1\n#define B (A << 3) | 2 /* x */\n#define NEG -(B + 1)\n#define F(x) x\n")
    assert (defines["B"], defines["NEG"], defines["TRUE"]) == (10, -11, 1)
    assert "F" not in defines.text  # a macro with arguments is no constant
    found = tool.initializer('int t[] = {{"a" "b", 0x10, NULL, &gsn_kick, spell_x, -2 * 3}};', "t", defines)
    assert found == [["ab", 16, None, tool.Gsn("kick"), tool.Name("spell_x"), -6]]
    with pytest.raises(tool.CError):
        tool.initializer("int t[] = {1, @};", "t", defines)


def test_the_code_that_has_spells(tool):
    found = tool.registered_spells()
    assert (found["cure light"], found["vampiric touch"], found["fireball"]) == (
        "core",
        "kbk",
        "kbk",
    )  # KBK's fireball differs
    assert {"fireball", "backstab"} <= tool.stock_skills()


def test_the_pack_has_all_of_kbks_tables():
    """The files this pack ships: the counts of KBK's const.c."""

    def load(name):
        with open(PACK / name, encoding="utf-8") as fp:
            return json.load(fp)

    races, guilds = load("race_table.json"), load("guild_table.json")
    assert len(races) == 50 and sum("xpadd" in row for row in races.values()) == 23
    assert len(guilds) == 13 and sum(len(row["titles"]) for row in guilds.values()) == 13 * 61
    order, skills = load("skill_order.json"), load("skill_table.json")
    assert len(order) == len(load("kbk_skills.json")) == 637
    assert set(skills) | set(guilds["warrior"]["skills"]) == set(order)
    assert len(load("group_table.json")) == 35


@pytest.mark.skipif(not (KBK_SRC / "const.c").is_file(), reason="KBK's source is not on this machine")
def test_the_pack_is_what_the_tool_makes_of_kbk(tool, tmp_path):
    assert tool.main(["--check", str(KBK_SRC)]) == 0
    made = tmp_path / "kbk"
    made.mkdir()
    assert tool.main([str(KBK_SRC), str(made)]) == 0
    assert len(os.listdir(made)) == 6
    for name in os.listdir(made):
        assert (made / name).read_text(encoding="utf-8") == (PACK / name).read_text(encoding="utf-8"), name
