"""KBK's one walk (lib/sys_world.py move_char, KBK act_move.c move_char
61-578) with each affect of a room that a walk meets: hurricane,
randomizer, snare, drag snare, tripwire (handler.c char_to_room) and alarm.
Each test walks by a typed direction, so the walk is KBK's (hooks.char_moves)."""

import pytest
from helpers import run

from rom24 import api, fight, game_utils, handler_game, instance, merc
from rom24.flags import ExitFlag

DIRS = ("north", "east", "south", "west", "up", "down")


def raffects():
    return api.pack_module("kbk/lib/room_affects_helpers.py")


def kbk(thing):
    return thing.packs["kbk"]


def move_to(ch, room):
    ch.in_room.get(ch)
    room.put(ch)


def ways(room):
    """The open ways (no door) out of an inside room to another inside room
    that leads back."""
    found = []
    for door in range(6):
        pexit = room.exit[door]
        if pexit is None or not pexit.to_room or pexit.exit_info & (ExitFlag.ISDOOR | ExitFlag.CLOSED):
            continue
        other = instance.rooms[pexit.to_room]
        back = other.exit[merc.rev_dir[door]]
        if other is room or back is None or back.to_room != room.instance_id:
            continue
        if other.room_flags or other.sector_type != merc.SECT_INSIDE or (other.in_area and kbk(other.in_area).explore):
            continue
        found.append((door, other))
    return found


def hall(count=1):
    """An inside room with ``count`` such ways out."""
    return next(
        room
        for room in sorted(instance.rooms.values(), key=lambda room: room.vnum)
        if not room.room_flags and room.sector_type == merc.SECT_INSIDE and len(ways(room)) >= count
    )


@pytest.fixture
def pc(players):
    """pc(name): a player who is no newbie, of no cabal, in a hall."""

    def make(name, **more):
        ch = players(name, **more)
        kbk(ch).newbie = False
        move_to(ch, hall(2))
        return ch

    return make


@pytest.fixture
def draws(monkeypatch):
    """Each number_range(a, b) of the walk, in order; pin it with ``rolls``."""
    seen, rolls = [], {}
    real = game_utils.number_range

    def number_range(a, b):
        seen.append((a, b))
        return rolls[(a, b)] if (a, b) in rolls else real(a, b)

    monkeypatch.setattr(game_utils, "number_range", number_range)
    return seen, rolls


def lay(room, sn, level=20, owner="", **more):
    raffects().affect_to_room(room, raffects().new_affect(sn, level, 5, owner=owner, **more))


def mark(ch, sn):
    """The maker's own affect of a snare or a wire."""
    af = handler_game.AFFECT_DATA(where=merc.TO_AFFECTS, type=sn, level=ch.level, duration=5)
    ch.affect_add(af)


def test_a_hurricane_ahead_knocks_one_down(pc, said, draws):
    """KBK act_move.c 107-120: level * 2 + number_range(1, 5); the walk
    ends before the randomizer could draw."""
    ch = pc("Mvhurr")
    room = ch.in_room
    door, ahead = ways(room)[0]
    lay(ahead, "hurricane", level=20)
    lay(room, "randomizer", bitvector=raffects().AFF_ROOM_RANDOMIZER)
    seen, rolls = draws
    rolls[(1, 5)] = 3
    out = run(ch, DIRS[door])
    assert out.startswith("A billowing wind knocks you down, preventing you from heading that way!\n")
    assert ch.in_room is room and ch.wait == 2 * merc.PULSE_VIOLENCE and ch.hit < 1000
    assert seen[0] == (1, 5) and (0, 5) not in seen


def test_a_hurricane_here_knocks_one_down(pc, said, draws):
    """KBK act_move.c 122-135: the hurricane one stands in, level * 1."""
    ch, other = pc("Mvhurr2"), pc("Mvwatch")
    room = ch.in_room
    move_to(other, room)
    lay(room, "hurricane", level=20)
    draws[1][(1, 5)] = 1
    said(other)
    assert run(ch, DIRS[ways(room)[0][0]]).startswith("A billowing wind knocks you down")
    assert "A billowing wind knocks Mvhurr2 down!\n" in said(other) and ch.in_room is room


def test_an_immortal_walks_through_a_hurricane(pc):
    """KBK act_move.c 107: !IS_IMMORTAL(ch)."""
    ch = pc("Mvimm", level=merc.MAX_LEVEL)
    door, ahead = ways(ch.in_room)[0]
    lay(ahead, "hurricane")
    run(ch, DIRS[door])
    assert ch.in_room is ahead


def test_a_randomized_room_sends_one_by_a_random_way(pc, draws):
    """KBK act_move.c 162-174: number_range(0, 5) until a way one sees."""
    ch = pc("Mvrand")
    room = ch.in_room
    (typed, _), (sent, there) = ways(room)[:2]
    lay(room, "randomizer", bitvector=raffects().AFF_ROOM_RANDOMIZER)
    draws[1][(0, 5)] = sent
    run(ch, DIRS[typed])
    assert ch.in_room is there and draws[0][0] == (0, 5)


@pytest.fixture
def unsafe(monkeypatch):
    monkeypatch.setattr(fight, "is_safe", lambda ch, victim: False)


def test_a_snare_holds_one_and_goes_when_followers_came(pc, said, unsafe):
    """KBK act_move.c 421-447 and 530-531: the snare holds one of another
    cabal; a follower comes in after; then the snare is gone."""
    ranger, ch, friend = pc("Mvranger"), pc("Mvsnared"), pc("Mvfriend")
    door, ahead = ways(ch.in_room)[0]
    move_to(ranger, ahead)
    move_to(friend, ch.in_room)
    lay(ahead, "snare", owner="Mvranger")
    kbk(ch).cabal = "outlaw"
    friend.master = ch.instance_id
    said(ranger), said(friend)
    out = run(ch, DIRS[door])
    assert "A tangled mass of vines descends upon you, entangling you and rendering you immobile!\n" in out
    assert ch.in_room is ahead and ch.is_affected("snare")
    assert "You hear a loud cracking noise as Mvsnared stumbles into your snares.\n" in said(ranger)
    # the follower came while the snare was still there; of its maker's cabal (none), it held not
    assert friend.in_room is ahead and "You follow Mvsnared." in said(friend) and not friend.is_affected("snare")
    assert not raffects().room_affected(ahead, "snare")


def test_a_snare_spares_one_of_its_makers_cabal(pc, unsafe):
    """KBK handler.c is_same_cabal: two of no cabal share one (cabal 0 is
    not independent)."""
    ranger, ch = pc("Mvranger2"), pc("Mvspared")
    door, ahead = ways(ch.in_room)[0]
    move_to(ranger, ahead)
    lay(ahead, "snare", owner="Mvranger2")
    run(ch, DIRS[door])
    assert not ch.is_affected("snare") and raffects().room_affected(ahead, "snare")


def test_a_drag_snare_pulls_one_to_its_maker(pc, said):
    """KBK act_move.c 449-469: the walk ends with the maker; KBK strips the
    drag snare of the room one left, so the one stepped in stays."""
    ranger, ch = pc("Mvdragger"), pc("Mvdragged")
    room = ch.in_room
    door, ahead = ways(room)[0]
    far = next(other for _door, other in ways(ahead) if other is not room) if len(ways(ahead)) > 1 else room
    move_to(ranger, far)
    mark(ranger, "drag snare")
    mark(ch, "drag snare")  # one's own goes with a step (act_move.c 339-340)
    lay(ahead, "drag snare", level=0, owner="Mvdragger")
    said(ranger)
    out = run(ch, DIRS[door])
    assert "You feel a pull on your foot and suddenly you're somewhere else!\n" in out
    assert ch.in_room is far and ch.wait == merc.PULSE_VIOLENCE and not ch.is_affected("drag snare")
    assert said(ranger).endswith(
        "You feel someone step into your snare and give it a sharp pull!\nMvdragged is dragged into the room on the end of your rope!\n"
    )
    assert not ranger.is_affected("drag snare") and raffects().room_affected(ahead, "drag snare")


def test_one_who_flies_is_not_dragged(pc):
    """KBK act_move.c 459: !IS_AFFECTED(ch, AFF_FLYING)."""
    ranger, ch = pc("Mvdragger2"), pc("Mvflier")
    door, ahead = ways(ch.in_room)[0]
    mark(ranger, "drag snare")
    lay(ahead, "drag snare", level=0, owner="Mvdragger2")
    ch.affect_add(
        handler_game.AFFECT_DATA(where=merc.TO_AFFECTS, type="fly", duration=5, bitvector=api.AffectFlag.FLYING)
    )
    run(ch, DIRS[door])
    assert ch.in_room is ahead and ranger.is_affected("drag snare")


def test_a_tripwire_trips_one_who_walks_in(pc, said):
    """KBK handler.c char_to_room 1963-2006, inside the walk's char_to_room."""
    maker, ch = pc("Mvwirer"), pc("Mvtripped")
    door, ahead = ways(ch.in_room)[0]
    move_to(maker, ahead)
    mark(maker, "tripwire")
    lay(ahead, "tripwire", level=75, owner="Mvwirer")
    kbk(ch).cabal = "outlaw"
    said(maker)
    out = run(ch, DIRS[door])
    assert "As you walk into the room, you stumble and fall over a concealed tripwire!\n" in out
    assert "Mvtripped wanders into your tripwire!\n" in said(maker)
    assert ch.wait == 2 * merc.PULSE_VIOLENCE and not maker.is_affected("tripwire")
    assert not raffects().room_affected(ahead, "tripwire")


def test_an_alarm_tells_its_caster_once(pc, said):
    """KBK act_move.c 552-564."""
    caster, ch = pc("Mvalarm"), pc("Mvintruder")
    room = ch.in_room
    door, ahead = ways(room)[0]
    kbk(caster).alarm = ahead.vnum
    said(caster)
    run(ch, DIRS[door])
    assert said(caster).endswith("Mvintruder has entered %s.\n" % ahead.name) and kbk(caster).alarm == 0
    run(ch, DIRS[merc.rev_dir[door]])
    ch.wait = 0
    run(ch, DIRS[door])
    assert "has entered" not in said(caster)


# --- tracks (KBK act_move.c 383-387, 536-537 and track_char 2723-2752) ------------------------

CITYGUARD = 3060


@pytest.fixture
def hunter(pc):
    """A player who walked one way out of a hall, and a mob in the hall that
    hunts it (last_fought)."""
    from helpers import spawn_mob

    made = []

    def make(**flags):
        ch = pc("Trackprey")
        start = ch.in_room
        door, other = ways(start)[0]
        mob = spawn_mob(CITYGUARD, start)
        mob.act |= flags.get("act", 0)
        mob.off_flags |= flags.get("off", 0)
        kbk(mob).last_fought = ch.instance_id
        made.append(mob)
        run(ch, DIRS[door])
        assert ch.in_room is other
        return ch, mob, start, door, other

    yield make
    for mob in made:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def test_a_walk_leaves_tracks(hunter):
    """A player's walk marks the room it left with the way it went (door + 1),
    and the room it came to with 0. KBK never saves them."""
    ch, _mob, start, door, other = hunter()
    assert kbk(ch).track_dir[start.vnum] == door + 1 and kbk(ch).track_dir[other.vnum] == 0
    assert "track_dir" not in kbk(ch).model_dump()
    run(ch, DIRS[merc.rev_dir[door]])
    assert kbk(ch).track_dir[other.vnum] == merc.rev_dir[door] + 1 and kbk(ch).track_dir[start.vnum] == 0


def test_a_mob_follows_the_tracks_and_attacks(hunter, said, monkeypatch):
    """KBK update.c track_update 1673-1706: the mob checks the ground, walks
    the way its foe went, and once it sees its foe it yells and attacks."""
    ch, mob, _start, _door, other = hunter()
    yells = []
    monkeypatch.setattr(api.pack_module("kbk/lib/extra_helpers.py"), "myell", lambda who, text: yells.append(text))
    said(ch)
    api.pack_module("kbk/lib/sys_update.py").track_update()
    assert mob.in_room is other and yells == ["Trackprey, now you die!"] and mob.fighting is ch
    ch.fighting = None


@pytest.mark.parametrize(
    "flags", [{"act": api.ActFlag(1 << 11)}, {"off": api.OffFlag(1 << 22)}, {"charm": True}, {"aprat": True}]
)
def test_a_mob_that_does_not_track_stays(hunter, flags, monkeypatch):
    """KBK act_move.c track_char 2727-2740: no aprat, no charmed mob, no
    static tracker (OFF static_tracking) and no ACT no_track follows tracks."""
    ch, mob, start, _door, _other = hunter(**flags)
    if flags.get("charm"):
        mob.affected_by |= api.AffectFlag.CHARM
    if flags.get("aprat"):
        monkeypatch.setattr(api.pack_module("kbk/lib/state.py"), "mob_vnum", lambda one: 2949)
    api.pack_module("kbk/lib/sys_update.py").track_char(mob, ch)
    assert mob.in_room is start


def test_a_mob_does_not_follow_tracks_out_of_its_area(hunter):
    """KBK act_move.c track_char 2742-2749: only to a room of its own area."""
    ch, mob, _start, _door, _other = hunter()
    edge, door = next(
        (room, door)
        for room in sorted(instance.rooms.values(), key=lambda room: room.vnum)
        for door in range(6)
        if room.exit[door] is not None
        and room.exit[door].to_room in instance.rooms
        and instance.rooms[room.exit[door].to_room].in_area not in (None, room.in_area)
    )
    move_to(mob, edge)
    kbk(ch).track_dir[edge.vnum] = door + 1
    api.pack_module("kbk/lib/sys_update.py").track_char(mob, ch)
    assert mob.in_room is edge


def test_a_flyer_goes_up_from_temple_square_into_air(players):
    """area_fixes.json gives back stock's way into air.are: Temple Square
    (3005) up to "In the air..." (3057), up again to air's 1017, and down
    the same way."""
    from rom24.flags import AffectFlag
    from rom24.handler_room import get_room_by_vnum

    ch = players("Skyward")
    ch.affected_by |= AffectFlag.FLYING
    move_to(ch, get_room_by_vnum(3005))
    run(ch, "up")
    assert ch.in_room.vnum == 3057
    run(ch, "up")
    assert ch.in_room.vnum == 1017
    run(ch, "down")
    run(ch, "down")
    assert ch.in_room.vnum == 3005


@pytest.mark.parametrize(
    ("near", "way", "far", "back"),
    [
        (1036, "up", 7700, "down"),  # air to astral
        (7747, "up", 9000, "down"),  # astral to nirvana
        (6524, "down", 2001, "up"),  # the dwarves' barracks to the catacombs
        (6527, "down", 2065, "up"),  # their wine cellar to the same
        (17223, "up", 5100, "down"),  # the Vast Corridor to the drow city
        (26128, "south", 8301, "north"),  # Sywilm's muddy path to the marsh
        (3052, "north", 3900, "south"),  # the trail around Midgaard, west
        (3053, "north", 3908, "south"),  # and east
        (6562, "west", 4000, "east"),  # the dwarves' mountains to Moria's hills
        (3500, "up", 4000, "down"),  # the plains to the same hills
        (9026, "west", 9039, "east"),  # Nirvana's west wing
        (5057, "east", 8700, "west"),  # the nomads' tent to the pyramid's desert
        (3030, "down", 7030, "up"),  # the Dump to the sewers
        (3002, "down", 7026, None),  # the guilds' wells: no way back up
        (3019, "down", 7017, None),
        (3023, "down", 7048, None),
        (3029, "down", 7043, None),
    ],
)
def test_the_ways_into_the_areas_kbk_left_out(players, near, way, far, back):
    """area_fixes.json joins the areas area.lst leaves out to the world."""
    from rom24.flags import AffectFlag
    from rom24.handler_room import get_room_by_vnum

    ch = players("Wayfarer")
    ch.affected_by |= AffectFlag.FLYING
    for start, go, end in ((near, way, far), (far, back, near)):
        if go is None:
            continue
        move_to(ch, get_room_by_vnum(start))
        run(ch, "open %s" % go)
        run(ch, go)
        assert ch.in_room.vnum == end


def test_a_pathfinder_walks_in_the_wild(players):
    """KBK act_move.c 271-275, 299-303: pathfinding makes the wild cost fewer
    moves, and the step itself is as any other."""
    ch = players("Pathwalk")
    start = next(
        room
        for room in sorted(instance.rooms.values(), key=lambda room: room.vnum)
        if room.sector_type == merc.SECT_FOREST
        and (way := room.exit[merc.DIR_NORTH])
        and way.to_room
        and not way.exit_info
        and instance.rooms[way.to_room].sector_type == merc.SECT_FOREST
        and not room.room_flags
        and not instance.rooms[way.to_room].room_flags
        and not kbk(room.in_area).explore
    )
    there = instance.rooms[start.exit[merc.DIR_NORTH].to_room]
    cost = {}
    for skill in (0, 100):
        ch.learned["pathfinding"] = skill
        move_to(ch, start)
        ch.move = 500
        run(ch, "north")
        assert ch.in_room is there
        cost[skill] = 500 - ch.move
    assert cost[100] < cost[0]
