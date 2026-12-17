"""tools/play_check.py's walk through an area, to find a mob that wanders."""

import json

from tools.play_check import ROOT, enforcer_ways, streets, tour


def room(vnum, flags=(), **exits):
    return {"vnum": vnum, "room_flags": list(flags), "exits": {d: {"to": to} for d, to in exits.items()}}


def test_the_tour_sees_every_room_and_ends_where_it_began():
    ways = {1: {"north": 2, "east": 3}, 2: {"south": 1, "east": 4}, 3: {"west": 1}, 4: {"west": 2}}
    steps = tour(ways, 1)
    seen, at = {1}, 1
    for direction, to in steps:
        assert ways[at][direction] == to
        at = to
        seen.add(to)
    assert seen == {1, 2, 3, 4} and at == 1


def test_streets_keep_only_open_ways_both_ways_between_rooms_a_mob_may_walk():
    rooms = [
        room(1, north=2, east=3, south=4, west=5, up=2),
        room(2, south=1),
        room(3, ["no_mob"], west=1),
        room(4),  # no way back
        room(5, east=1),
        room(6, west=1),  # 1 has no way to it
    ]
    rooms[4]["exits"]["east"]["flags"] = ["isdoor"]
    assert streets(rooms) == {1: {"north": 2}, 2: {"south": 1}}


def test_streets_take_stairs_too():
    assert streets([room(1, up=2), room(2, down=1)]) == {1: {"up": 2}, 2: {"down": 1}}


def test_the_hunt_looks_at_the_altar_where_the_enforcer_may_be_stuck():
    """He resets in the temple (3001). No mob may walk into it, so if he goes
    north to the altar (3054), whose one way out is the temple, he stays."""
    rooms = json.loads((ROOT / "src/packs/kbk/areas/midgaard/rooms.json").read_text(encoding="utf-8"))
    ways = enforcer_ways(rooms)
    for start in (3001, 3054, 3014):
        assert {3001, 3054, 3005, 3014, 3359} <= {start} | {vnum for _, vnum in tour(ways, start)}
