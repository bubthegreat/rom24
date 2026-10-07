"""Groups, followers, and `order` (id vs object) - Task 5.

`master`, `leader`, and `pet` all hold an *instance id* (int) or None, never a
live object. `do_group`/`do_order` used to compare those ids against Living
objects, so grouping and ordering silently never matched.

Every test uses names/keywords unique to itself: `make_pc`'s default room is
shared and accumulates characters across the whole test session (including
other gameplay test files), so a common name like "leader" or "guard" could
match a leftover character from elsewhere in the suite instead of the one
this test just spawned.
"""
from helpers import make_pc, spawn_mob, run
from rom24 import merc, fight, handler_ch


def test_follow_then_group_lists_both(booted_world):
    leader = make_pc(name="Taskleader", level=10)
    follower = make_pc(name="Taskfollow", level=10, room_vnum=leader.in_room.vnum)

    out = run(follower, "follow taskleader")
    assert "You now follow Taskleader" in out, out

    out = run(leader, "group taskfollow")
    assert "joins your group" in out, out

    out = run(leader, "group")
    assert "Taskleader" in out
    assert "Taskfollow" in out


def test_group_unknown_target_says_not_here(booted_world):
    pc = make_pc(name="Tasksolo", level=10)
    out = run(pc, "group nobody")
    assert "They aren't here." in out


def test_gtell_reaches_group_member(booted_world):
    leader = make_pc(name="Taskgleader", level=10)
    follower = make_pc(name="Taskgfollow", level=10, room_vnum=leader.in_room.vnum)

    run(follower, "follow taskgleader")
    run(leader, "group taskgfollow")

    start = len(follower.captured)
    run(leader, "gtell hello there")
    heard = "".join(follower.captured[start:])
    assert "hello there" in heard, heard


def test_group_kill_splits_xp(booted_world):
    leader = make_pc(name="Taskkleader", level=50)
    follower = make_pc(name="Taskkfollow", level=50, room_vnum=leader.in_room.vnum)
    leader.hitroll = 300
    leader.damroll = 300

    run(follower, "follow taskkleader")
    run(leader, "group taskkfollow")

    mob = spawn_mob(3068, leader.in_room, level=1)  # cityguard, killable

    fight.set_fighting(leader, mob)
    fight.set_fighting(mob, leader)
    for _ in range(300):
        fight.multi_hit(leader, mob, merc.TYPE_UNDEFINED)
        if mob.position == merc.POS_DEAD or mob.hit < 0:
            break

    assert any("experience points" in line for line in leader.captured), leader.captured
    assert any("experience points" in line for line in follower.captured), follower.captured
    assert leader.exp > 0
    assert follower.exp > 0


def test_order_charmed_mob_speaks(booted_world):
    owner = make_pc(name="Taskowner", level=10)
    mob = spawn_mob(3068, owner.in_room, level=1)  # "cityguard guard"
    mob.name = "taskocharmling cityguard guard"  # unique keyword, avoids room-wide collisions
    handler_ch.add_follower(mob, owner)
    mob.affected_by.set_bit(merc.AFF_CHARM)

    out = run(owner, "order taskocharmling say hi")
    assert "says" in out.lower() and "hi" in out.lower(), out
