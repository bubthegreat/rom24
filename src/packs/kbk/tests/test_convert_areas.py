"""tools/convert_areas.py reads KBK's .are files as KBK does."""

import importlib
import pathlib
import sys

import pytest

from rom24 import area_files, flags, merc, registry

PACK = pathlib.Path(__file__).parents[1]
MATERIALS = {"gold": [125, 95, 135, 80, 115], "iron": [110, 85, 120, 60, 110], "none": [100] * 5}

AREA = """#AREADATA
Name The Test Land~
Builders Someone~
VNUMs 1 9
Credits {R.I.P} Diku    Test~
Security 9
Xplore 1
End

#MOBDATA
#3
NAME  guard~
SHORT the {Rred{x guard~
LONG  He guards.
~
DESCR
He is 100%d percent {{odd~ RACE  human~
ACT   ABDZ
AFF   Le
OFF   AH
IMM   0
RES   0
VULN  NS
WSPEC AC
ALIGN -1000
GROUP 0
LEVEL 12
HROLL 5
ENHA  125.00%
MATER none~
HDICE 2d6+30
MDICE 1d1+99
DDICE 1d8+2
REGEN 5
DTYPE divi
AC    -4 -4 -4 2
POS   stand sleep
SEX   female
GOLD  100
FORM  AHMV
PARTS AB
SIZE  giant
DMOD  80
AMOD  2
QUEST 1
CABAL enf
End

#0

#OBJDATA
#1
NAME   blade~
SHORT  a blade~
DESCR
A blade lies here.~
MAT    gold~
TYPE   weapon sword 10 11 light ADFG
EXTRA  1 5 0 5251
WEAR   AN
LEVEL  65
WEIGHT 25
COST   20000
COND   100
Affect A 0 0 DF
Affect O 19 15 0
Affect O 28 5 0
EDESC first~
One.
~
EDESC second~
Two.~
LIMIT  1
RESTR  Cc
End

#2
NAME   vest~
SHORT  a vest~
DESCR  ~
MAT    iron~
TYPE   armor AEF B 3|4 -2 0
EXTRA  2 2 0 -2147483648 1 4194304
WEAR   AD
LEVEL  20
WEIGHT 7
COST   20
COND   100
End

#4
NAME   potion~
SHORT  a potion~
DESCR  A potion.~
MAT    unknown~
TYPE   potion 12 'cure light' armor reserved ''
EXTRA  0 0
WEAR   A
LEVEL  1
WEIGHT 1
COST   2
COND   0
End

#0

#ROOMDATA
#5
NAME   A Hall~
DESCR
A hall.
~
FLAGS  ADU
Sect   1
DOOR 1
A door.
~
door oak~
A|4096 3120 6
MHRATE 140 130
CABAL knight
EDESC sign~
It says ~
End

#6
NAME   ~
DESCR
~
FLAGS  0
Sect   0
End

#0

#SPECIALS
* a line of words
M 3 spec_guard   the gate
S

#RESETS
M 0 3 1 5 2  a guard
E 0 1 0 16
E 0 1 1 18
G 0 2 0
O 0 4 0 5
P 0 4 1 2 1
D 0 5 1 1
R 0 6 4
S

#SHOPS
3 5 9 0 0 0 150 50 6 22  a shop
0

#IMPROGS
I 1 sac_prog sac_prog_blade
I 1 wear_prog wear_prog_blade
M 3 death_prog death_prog_guard
R 5 entry_prog rprog_entry_hall
E

#HELPS
-1 BLADE 'HOLY SWORD'~
A blade.
~
0 $~

#SOCIALS

watch
You watch.
$n watches.
$
$n watches $N.
#

nod 0 0
You nod.
#

#0

#$
"""


@pytest.fixture(scope="module")
def tool():
    """The tool as a module. It loads the pack's flags and sections: both go
    again afterwards."""
    before, bring_back = set(registry.sources()), flags._note()
    sys.path.insert(0, str(PACK / "tools"))
    yield importlib.import_module("convert_areas")
    sys.path.remove(str(PACK / "tools"))
    del sys.modules["convert_areas"]
    registry.change([], gone=set(registry.sources()) - before)
    bring_back()


@pytest.fixture
def area(tool):
    return tool.parse("test", AREA, 7, MATERIALS)


def test_the_area(area):
    assert area_files.dump(area.area) == {
        "name": "The Test Land",
        "credits": "{R.I.P} Diku    Test",
        "file_name": "test.are",
        "index": 7,
        "min_vnum": 1,
        "max_vnum": 9,
        "packs": {"kbk": {"builders": "Someone", "security": 9, "explore": True}},
    }


def test_a_mob(area):
    (mob,) = area.mobiles
    assert area_files.dump(mob) == {
        "vnum": 3,
        "name": "guard",
        "short_descr": "the red guard",
        "long_descr": "He guards.\n",
        "description": "He is 100%d percent {odd",
        "race": "human",
        "sex": 2,
        "level": 12,
        "alignment": -1000,
        "act": ["npc", "sentinel", "inner_guardian", "outer_guardian"],
        "affected_by": ["looking_glass", "camouflage"],
        "off_flags": ["area_attack", "fast"],
        "vuln_flags": ["holy", "light"],
        "form": ["edible", "sentient", "biped", "mammal"],
        "parts": ["head", "arms"],
        "hitroll": 5,
        "hit_dice": [2, 6, 30],
        "mana_dice": [1, 1, 99],
        "dam_dice": [1, 8, 2],
        "dam_type": 20,
        "armor": [-40, -40, -40, 20],
        "start_pos": 8,
        "default_pos": 4,
        "wealth": 100,
        "size": 5,
        "material": "none",
        "spec_fun": "spec_guard",
        "packs": {
            "kbk": {
                "cabal": "enforcer",
                "damage_percent": 80,
                "enhanced_percent": 125,
                "attacks": 2,
                "regen": 5,
                "quest_credits": 1,
                "specs": ["cheap_shot", "assassin"],
                "progs": {"death": "death_prog_guard"},
            }
        },
    }


def test_a_weapon(area):
    blade = area.objects[0]
    assert blade.value == ["sword", 10, 11, 40, 1 | 8 | 32 | 64]  # 40: this pack's "light"
    assert set(flags.Names(flags.ExtraFlag).write(blade.extra_flags)) == {
        "glow",
        "hum",
        "no_drop",
        "anti_evil",
        "no_remove",
    }
    assert flags.Names(flags.WearFlag).write(blade.wear_flags) == ["take", "wield"]
    # The last in the file is the first in the list, as KBK links them. KBK's
    # own locations (28: % of damage received) are among them: the pack's
    # affect_location answers for them when the blade is worn.
    assert [(paf.location, paf.modifier, paf.where, paf.level, paf.bitvector) for paf in blade.affects] == [
        (28, 5, merc.TO_OBJECT, 65, 0),
        (19, 15, merc.TO_OBJECT, 65, 0),
        (0, 0, merc.TO_AFFECTS, 65, 1 << 3 | 1 << 5),
    ]
    assert [ed.keyword for ed in blade.extra_descr] == ["second", "first"]
    assert blade.packs == {
        "kbk": {
            "limit": 1,
            "restrict": ["elf", "newbie"],
            "progs": {"sac": "sac_prog_blade", "wear": "wear_prog_blade"},
        }
    }
    # 0.5 (a sword) * 1.5 (F: two-handed) * 1.15 (gold) * 30 = 25.875
    assert blade.weight == 25


def test_kbks_armor_is_worked_out_from_material_and_level(area):
    """db.c 4993-5069: body 1.466 * -75 * protection / (1.5 * 51 * 51), times
    the level squared, and the other way round: 12.4, 9.6, 13.5, 6.8."""
    vest = area.objects[1]
    assert vest.value == [12, 9, 13, 6, 0]
    assert vest.weight == 33  # 1 (body) * 1.10 (iron) * 30
    assert vest.description == ""


def test_the_sums_are_those_of_a_c_float(tool):
    """KBK's school shield 3760: the double 99.999999 is 100 as a float."""
    words = "#OBJDATA\n#1\nNAME x~\nMAT wood~\nTYPE armor 0 0 0 0 0\nWEAR AJ\nLEVEL 51\nEnd\n#0\n#$\n"
    (shield,) = tool.parse("test", words, 0, {"wood": [80, 60, 95, 50, 70]}).objects
    assert shield.value[:4] == [100, 75, 118, 62]


def test_the_last_bit_of_a_mask_is_a_sign(area):
    """newbit.c: tar_mask is an int. The second number is the mask's place."""
    assert flags.Names(flags.ExtraFlag).write(area.objects[1].extra_flags) == ["maledicted", "bit_54"]


def test_spells_in_a_potion(area):
    assert area.objects[2].value == [12, "cure light", "armor", "", ""]


def test_a_material_the_list_lacks_is_none(area):
    """lookup.c find_material_by_name."""
    assert area.objects[2].material == "none"
    assert area.objects[2].weight == 9  # 0.3 (worn nowhere) * 30


def test_a_type_the_engine_lacks(tool):
    words = "#OBJDATA\n#1\nNAME x~\nMAT wood~\nTYPE instrument 1 2 3 4 5\nEnd\n#0\n#$\n"
    (harp,) = tool.parse("test", words).objects
    assert (harp.item_type, harp.value) == ("trash", [1, 2, 3, 4, 5]) and harp.packs == {
        "kbk": {"item_type": "instrument"}
    }


def test_rooms(area):
    hall, plain = area.rooms
    assert area_files.dump(hall) == {
        "vnum": 5,
        "name": "A Hall",
        "description": "A hall.\n",
        "sector_type": 1,
        "room_flags": ["dark", "indoors", "no_gate"],
        "heal_rate": 130,
        "mana_rate": 140,
        "exits": {
            "east": {
                "to": 6,
                "description": "A door.\n",
                "keyword": "door oak",
                "key": 3120,
                "flags": ["isdoor", "nobash"],
            }
        },
        "extra_descr": [{"keyword": "sign", "description": "It says "}],
        "packs": {"kbk": {"cabal": "knight", "progs": {"entry": "rprog_entry_hall"}}},
    }
    assert area_files.dump(plain) == {"vnum": 6, "name": "", "description": "", "sector_type": 0}


def test_the_rest(area):
    # KBK's second hand (WEAR_DUAL_WIELD, 18) is the pack's place "dual_wield".
    assert [tuple(area_files.dump(reset).values()) for reset in area.resets] == [
        ("M", 3, 1, 5, 2),
        ("E", 1, -1, 16),
        ("E", 1, 1, 18, "dual_wield"),
        ("G", 2, -1, 0),
        ("O", 4, 0, 5),
        ("P", 4, 1, 2, 1),
        ("D", 5, 1, 1),
        ("R", 6, 4, 0),
    ]
    assert area_files.dump(area.shops[0]) == {
        "keeper": 3,
        "buy_type": [5, 9, 0, 0, 0],
        "profit_buy": 150,
        "profit_sell": 50,
        "open_hour": 6,
        "close_hour": 22,
    }
    assert [dict(one) for one in area.helps] == [{"keyword": "BLADE 'HOLY SWORD'", "level": -1, "text": "A blade.\n"}]
    assert [area_files.dump(one) for one in area.socials] == [
        {
            "name": "watch",
            "char_no_arg": "You watch.",
            "others_no_arg": "$n watches.",
            "others_found": "$n watches $N.",
        },
        {"name": "nod", "char_no_arg": "You nod."},
    ]


def test_the_count_of_the_source_is_the_same(tool, area):
    assert (
        tool.count_source(AREA)
        == tool._counts(area)
        == {
            "rooms": 2,
            "mobiles": 1,
            "objects": 3,
            "resets": 8,
            "shops": 1,
            "specials": 1,
            "helps": 1,
            "progs": 4,
        }
    )


def test_saved_files_load(tool, area, tmp_path):
    tool.save(area, str(tmp_path / "test"))
    for name, cls in (("rooms", area_files.RoomRow), ("mobiles", area_files.MobRow), ("objects", area_files.ObjectRow)):
        assert area_files.load(str(tmp_path / "test" / (name + ".json")), cls) == getattr(area, name)


@pytest.mark.parametrize(
    "old, new, told",
    [
        ("Sect   1", "Sekt   1", "unknown word Sekt in room 5"),
        ("SIZE  giant", "SIZE  huj", "no size 'huj'"),
        ("DOOR 1", "DOOR 7", "room 5 has bad door number 7"),
        ("TYPE   potion", "TYPE   poshun", "object 4: no item type 'poshun'"),
        ("LEVEL 12", "LEVEL twelve", "expected a number, not 'twelve"),
        ("#SHOPS", "#SHOPZ", "bad section name SHOPZ"),
        ("#0\n\n#$\n", "#0\n\nwatch", "# not found"),
    ],
)
def test_a_word_kbk_does_not_know_stops_the_area(tool, old, new, told):
    with pytest.raises(tool.KbkError) as caught:
        tool.parse("test", AREA.replace(old, new, 1))
    assert told in str(caught.value) and str(caught.value).startswith("test line ")


def test_who_may_use_an_object_is_named_by_its_bit(tool):
    """merc.h *_ONLY: bit D is BARD_ONLY and N PALADIN_ONLY (tables.c lists them in another order)."""
    assert tool._bits(tool._RESTRICT, 1 << 3 | 1 << 4 | 1 << 13 | 1 << 25 | 1 << 30) == [
        "bard",
        "drow",
        "paladin",
        "healer",
        "sylvan",
    ]


def test_the_login_screen_takes_the_place_of_the_greeting(tool, tmp_path):
    """KBK db.c 1096-1113: sys/login.txt beside the area folder is what a new
    connection sees, not the help GREETING (".")."""
    (tmp_path / "area").mkdir()
    (tmp_path / "sys").mkdir()
    (tmp_path / "sys" / "login.txt").write_text("  Hello.\n\nBy what name do you wish to be known? \n")
    screen = tool.login_screen(str(tmp_path / "area"))
    assert screen == "  Hello.\n\nBy what name do you wish to be known? "
    helps = [
        area_files.HelpRow(keyword="GREETING", level=0, text=".\n"),
        area_files.HelpRow(keyword="X", level=0, text="x"),
    ]
    assert [row.text for row in tool.with_login_screen(helps, screen)] == [screen, "x"]
    (tmp_path / "bare" / "area").mkdir(parents=True)
    assert tool.with_login_screen(helps, tool.login_screen(str(tmp_path / "bare" / "area"))) == helps


def test_a_fix_changes_a_help(tool):
    """area_fixes.json's "helps": what the pack's own help says beyond KBK's."""
    helps = [
        area_files.HelpRow(keyword="MOTD", level=0, text="Hi.\nBye.\n"),
        area_files.HelpRow(keyword="X", level=0, text="Hi."),
    ]
    fix = {"keyword": "MOTD", "was": "Hi.\n", "now": "Hi.\nPython.\n", "why": "-"}
    assert [row.text for row in tool.with_help_fixes(helps, [fix])] == ["Hi.\nPython.\nBye.\n", "Hi."]


def test_a_fix_may_give_a_help_new_keywords(tool):
    helps = [area_files.HelpRow(keyword="NEW", level=0, text="Hi.\n")]
    (row,) = tool.with_help_fixes(
        helps, [{"keyword": "NEW", "keywords": "NEW INFO", "was": "Hi", "now": "Ho", "why": "-"}]
    )
    assert (row.keyword, row.text) == ("NEW INFO", "Ho.\n")


@pytest.mark.parametrize("change", [{"keyword": "Y"}, {"was": "Gone."}])
def test_a_help_fix_whose_source_changed_stops_the_converter(tool, change):
    """No such help, or its text is not what the fix was made for."""
    helps = [area_files.HelpRow(keyword="MOTD", level=0, text="Hi.\n")]
    with pytest.raises(tool.KbkError):
        tool.with_help_fixes(helps, [{"keyword": "MOTD", "was": "Hi.", "now": "Ho.", "why": "-", **change}])


def test_the_pack_has_the_help_each_fix_says(tool):
    """A re-run of the converter gives the same helps.json."""
    helps = area_files.load(str(PACK / "areas" / "_global" / "helps.json"), area_files.HelpRow)
    fixes = tool.read_fixes()["helps"]
    for fix in fixes:
        assert fix["why"]
        keyword = fix.get("keywords", fix["keyword"])
        assert sum(fix["now"] in row.text for row in helps if row.keyword == keyword) == 1


def test_an_older_aff_is_a_bitmask(tool):
    """air.are and the other areas KBK's area.lst leaves out were saved when
    a mob's AFF was a bitmask, as an object's EXTRA is (newbit.c
    load_bitmask: how many masks, how many bits, then each mask)."""
    old = AREA.replace("AFF   Le", "AFF   1 2 0 536", 1)
    (mob,) = tool.parse("test", old, 0, MATERIALS).mobiles
    assert flags.Names(flags.AffectFlag).write(mob.affected_by) == ["detect_invis", "detect_magic", "infrared"]
    (bare,) = tool.parse("test", AREA.replace("AFF   Le", "AFF   0 0", 1), 0, MATERIALS).mobiles
    assert bare.affected_by == flags.AffectFlag(0)


def test_a_fix_changes_an_exit(tool, area):
    fix = {
        "room": 5,
        "exit": "east",
        "was": {"key": 3120},
        "now": {"key": 1, "flags": ["isdoor", "closed"]},
        "why": "-",
    }
    assert tool.apply_fixes(area, [fix]) == [fix]
    door = area.rooms[0].exits.east
    assert door.key == 1 and flags.Names(flags.ExitFlag).write(door.flags) == ["isdoor", "closed"]
    assert door.to == 6 and door.keyword == "door oak"


def test_a_fix_may_add_an_exit(tool, area):
    fix = {"room": 6, "exit": "west", "was": None, "now": {"to": 5}, "why": "-"}
    tool.apply_fixes(area, [fix])
    assert area_files.dump(area.rooms[1])["exits"] == {"west": {"to": 5}}


def test_a_fix_for_a_room_of_another_area_is_not_used(tool, area):
    assert tool.apply_fixes(area, [{"room": 99, "exit": "east", "was": None, "now": {"to": 5}, "why": "-"}]) == []


@pytest.mark.parametrize(
    "fix",
    [
        {"room": 5, "exit": "east", "was": {"key": 7}, "now": {"key": 1}, "why": "-"},
        {"room": 5, "exit": "east", "was": None, "now": {"key": 1}, "why": "-"},
        {"room": 5, "exit": "west", "was": {"key": 3120}, "now": {"key": 1}, "why": "-"},
    ],
)
def test_a_fix_whose_source_changed_stops_the_area(tool, area, fix):
    """The source is not what the fix was made for: it must be looked at again."""
    with pytest.raises(tool.KbkError):
        tool.apply_fixes(area, [fix])


def test_the_fixes_file_names_the_areas_kbk_left_out(tool):
    """Every .are file that area.lst leaves out, but social2.are: its 223
    socials are social.are's, word for word."""
    fixes = tool.read_fixes()
    assert fixes["areas"] == [
        "air",
        "astral",
        "catacomb",
        "drow",
        "marsh",
        "moria",
        "newcity",
        "nirvana",
        "pyramid",
        "sewer",
    ]
    assert all(set(fix) == {"room", "exit", "was", "now", "why"} and fix["why"] for fix in fixes["exits"])


def test_the_pack_has_what_each_fix_says(tool):
    """The rooms in areas/ are the converter's, with the fixes applied: a
    re-run gives the same files."""
    rooms = {}
    for path in (PACK / "areas").glob("*/rooms.json"):
        rooms.update({row.vnum: row for row in area_files.load(str(path), area_files.RoomRow)})
    for fix in tool.read_fixes()["exits"]:
        door = getattr(rooms[fix["room"]].exits, fix["exit"])
        assert door is not None, fix
        have = door.model_dump(mode="json")
        assert {field: have[field] for field in fix["now"]} == fix["now"], fix
