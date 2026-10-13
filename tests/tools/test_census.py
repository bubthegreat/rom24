"""The census scenarios' helper (tools/difftest/scenarios/_census.py, parity
wave 4, Task 9): the stock area parser. Pure Python:
a small area file stands in for the git-ignored stock areas."""

from tools.difftest.scenarios import _census

AREA = """#AREA
mini.are~
Mini~
{ 5 10} Tester  A mini area~
100 199

#MOBILES
#100
oldstyle smith jim~
Jim~
Jim is here.
~
A smith.
~
human~
B 0 0 0
1 0 1d1+1 1d1+1 1d1+1 pound
0 0 0 0
0 0 0 0
stand stand male 0
0 0 medium 0
#101
guard~
a guard~
A guard is here.
~
A guard.
~
human~
BV 0 0 0
1 0 1d1+1 1d1+1 1d1+1 pound
0 0 0 0
0 0 0 0
stand stand male 0
0 0 medium 0
#0

#OBJECTS
#110
chest box~
a chest~
A chest is here.~
wood~
container 0 0
0 0 0 0 0
1 10 100 P
#111
ring gold~
a ring~
A ring is here.~
gold~
jewelry O AB
0 0 0 0 0
1 10 100 P
A
1 2
E
ring~
A ring of gold.
E
~
E
inscription~
It says nothing.
~
#0

#ROOMS
#120
A room~
A room.
~
0 0 0
S
#121
Another room~
Another.
~
0 0 0
H 110 M 120
D0
A door north.
E
~
door~
1 -1 120
E
sign plaque~
The sign reads: E
S
~
E
plaque brass~
A brass plaque.
~
S
#0

#RESETS
M 0 100 1 120 1	* jim
G 1 111 -1	* a ring
O 0 110 1 121	* a chest
P 1 111 1 110 1	* a ring in the chest
M 0 101 2 121 1	* a guard
S

#SHOPS
100 0 0 0 0 0 100 100 0 23
0

#$
"""


def _area_dir(tmp_path):
    (tmp_path / "area.lst").write_text("mini.are\n$\n")
    (tmp_path / "mini.are").write_text(AREA, encoding="latin-1")
    return tmp_path


def test_load_areas_reads_rooms_mobs_objects_resets_and_shops(tmp_path):
    (area,) = _census.load_areas(_area_dir(tmp_path))
    assert area.file == "mini.are"
    assert area.rooms == [120, 121]
    assert area.mobs == [(100, "oldstyle"), (101, "guard")]
    # (vnum, first keyword, takeable, nopurge): the ring is takeable (A)
    # and ITEM_NOPURGE (O); the chest is neither.
    assert area.objs == [(110, "chest", False, False), (111, "ring", True, True)]
    assert area.obj_types == {110: "container", 111: "jewelry"}
    assert area.room_mobs == {120: [100], 121: [101]}
    assert area.room_objs == {121: [110]}
    assert area.put_into == {110}
    assert area.shops == {100}


def test_room_keyword_skips_oldstyle():
    assert _census.room_keyword("oldstyle smith jim") == "smith"
    assert _census.room_keyword("guard") == "guard"
    assert _census.room_keyword("oldstyle") == "oldstyle"


def test_the_census_helper_keeps_no_allow_of_its_own():
    """Fix round 1, I1: the census's ostat lines are covered by the exact
    LineEndAllow in allowlist.ALLOWS (tests/tools/test_allowlist_line_ends.py),
    not by a regex Allow that the census adds at run time."""
    assert not hasattr(_census, "ALLOWS")
    assert not hasattr(_census, "register_allows")


def test_load_areas_reads_extra_description_keywords(tmp_path):
    """Fix round 1, M1: the 'E' blocks of rooms (db.c load_rooms) and
    objects (db2.c load_objects), in file order. A door's description,
    or a description, that holds a line "E" or "S" is not a block."""
    (area,) = _census.load_areas(_area_dir(tmp_path))
    assert area.rooms == [120, 121]
    assert area.room_eds == {121: ["sign plaque", "plaque brass"]}
    assert area.obj_eds == {111: ["ring", "inscription"]}


def test_ed_keyword_skips_a_word_a_later_block_shadows():
    """Stock puts each 'E' block at the head of the list, so the last block
    in the file is tried first, and is_name matches a prefix."""
    keywords = ["sign plaque", "plaque brass"]
    assert _census.ed_keyword(keywords, 0) == "sign"
    assert _census.ed_keyword(keywords, 1) == "plaque"
    # "plaq" would be found by the later "plaque brass" block first.
    assert _census.ed_keyword(["plaq board", "plaque"], 0) == "board"
    # No word is free: the first one stays (both servers show the same).
    assert _census.ed_keyword(["rose", "rose bush"], 0) == "rose"


def test_load_areas_reads_act_nopurge(tmp_path):
    """Fix round 2: ACT_NOPURGE (V) mobs, which a plain purge spares."""
    (area,) = _census.load_areas(_area_dir(tmp_path))
    assert area.mob_nopurge == {101}


def test_look_arg_reaches_a_keyword_with_a_dot():
    """number_argument (interp.c 663-683) splits at the first dot, so
    "1.4.picture" is the first "4.picture" (room 9501)."""
    assert _census.look_arg("4.picture") == "1.4.picture"
    assert _census.look_arg("1.1picture") == "1.1.1picture"
    assert _census.look_arg("plaque") == "plaque"


def test_shadows_is_a_prefix_match_on_any_name_word():
    """get_char_room's is_name: "bar" catches "oldstyle bartender"."""
    assert _census.shadows("oldstyle bartender", ["bar"])
    assert _census.shadows("Brother John", ["joh"])
    assert not _census.shadows("oldstyle bartender", ["barrel"])
    assert not _census.shadows("guard", ["sign", "plaque"])
