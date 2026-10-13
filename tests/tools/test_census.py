"""The census scenarios' helper (tools/difftest/scenarios/_census.py, parity
wave 4, Task 9): the stock area parser and the census Allow. Pure Python:
a small area file stands in for the git-ignored stock areas."""

from tools.difftest import allowlist
from tools.difftest.normalize import Hunk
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
B 0 0 0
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


def test_census_allow_covers_only_ostats_bare_lf_lines(monkeypatch):
    """act_wiz.c 1448-1499: do_ostat's bare \\n lines, under the "Line
    ends" ruling. A \\n\\r line ("Adds resistance to ...") is not covered.
    The Allows join the runner's list only when a census starts."""
    monkeypatch.setattr(allowlist, "ALLOWS", [])
    _census.register_allows()
    _census.register_allows()
    assert allowlist.ALLOWS == _census.ALLOWS

    def hunk(port, stock):
        return Hunk(kind="changed", stock=[stock], port=[port])

    covered = ["Adds invisible affect.", "Adds sharp vorpal weapon flags.", "Adds glow object flag.", "Adds immunity to fire."]
    for line in covered:
        assert allowlist.find("census_objs_1", hunk(line, line + "⏎LF")) is not None
    assert allowlist.find("census_objs_1", hunk("Adds resistance to fire.", "Adds resistance to fire.⏎LF")) is None
    assert allowlist.find("census_rooms_01", hunk(covered[0], covered[0] + "⏎LF")) is None
    assert allowlist.find("census_objs_1", hunk("Adds invisible affect.", "Adds invisible affect.")) is None
