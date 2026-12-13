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
    assert not raffects().is_affected_room(ahead, "snare")


def test_a_snare_spares_one_of_its_makers_cabal(pc, unsafe):
    """KBK handler.c is_same_cabal: two of no cabal share one (cabal 0 is
    not independent)."""
    ranger, ch = pc("Mvranger2"), pc("Mvspared")
    door, ahead = ways(ch.in_room)[0]
    move_to(ranger, ahead)
    lay(ahead, "snare", owner="Mvranger2")
    run(ch, DIRS[door])
    assert not ch.is_affected("snare") and raffects().is_affected_room(ahead, "snare")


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
    assert not ranger.is_affected("drag snare") and raffects().is_affected_room(ahead, "drag snare")


def test_one_who_flies_is_not_dragged(pc):
    """KBK act_move.c 459: !IS_AFFECTED(ch, AFF_FLYING)."""
    ranger, ch = pc("Mvdragger2"), pc("Mvflier")
    door, ahead = ways(ch.in_room)[0]
    mark(ranger, "drag snare")
    lay(ahead, "drag snare", level=0, owner="Mvdragger2")
    ch.affect_add(handler_game.AFFECT_DATA(where=merc.TO_AFFECTS, type="fly", duration=5, bitvector=api.AffectFlag.FLYING))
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
    assert not raffects().is_affected_room(ahead, "tripwire")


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
