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
import tempfile

from helpers import make_pc, run, spawn_mob

from rom24 import fight, handler_ch, handler_pc, merc, settings
from rom24.flags import AffectFlag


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


def test_gtell_does_not_echo_to_sender_or_scold_a_solo_sender(booted_world):
    """Task 10 carry-in 10: stock do_gtell (act_comm.c ~1905-1929) only ever
    calls act_new(...TO_VICT...) over is_same_group members; TO_VICT never
    sends to ch itself (comm.c's act_new excludes `to == ch`), and there is
    no "You do not have a group." message for a solo sender. The port added
    both; neither is in stock."""
    leader = make_pc(name="Taskgteller", level=10)
    follower = make_pc(name="Taskgtellfollow", level=10, room_vnum=leader.in_room.vnum)
    run(follower, "follow taskgteller")
    run(leader, "group taskgtellfollow")

    out = run(leader, "gtell hello there")
    assert out == "", "sender should get no TO_CHAR echo of its own gtell: %r" % out

    solo = make_pc(name="Taskgtellsolo", level=10)
    solo_out = run(solo, "gtell anyone there")
    assert solo_out == "", (
        "stock has no 'You do not have a group.' message for gtell: %r" % solo_out
    )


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
    mob.affected_by |= AffectFlag.CHARM

    out = run(owner, "order taskocharmling say hi")
    assert "says" in out.lower() and "hi" in out.lower(), out


def test_group_kill_by_follower_splits_xp(booted_world):
    """group_gain's `lch` lookup resolves ch.leader (an id) to an object.

    The other kill test always has the leader land the blow, so ch.leader is
    None there and `lch` just falls back to `ch` - the `instance.characters[
    ch.leader]` branch never runs. Here the *follower* lands the kill, so
    ch.leader is the leader's id and that branch is actually exercised.
    """
    leader = make_pc(name="Taskflleader", level=50)
    follower = make_pc(name="Taskflfollow", level=50, room_vnum=leader.in_room.vnum)
    follower.hitroll = 300
    follower.damroll = 300

    run(follower, "follow taskflleader")
    run(leader, "group taskflfollow")

    mob = spawn_mob(3068, leader.in_room, level=1)  # cityguard, killable

    fight.set_fighting(follower, mob)
    fight.set_fighting(mob, follower)
    for _ in range(300):
        fight.multi_hit(follower, mob, merc.TYPE_UNDEFINED)
        if mob.position == merc.POS_DEAD or mob.hit < 0:
            break

    assert any("experience points" in line for line in leader.captured), leader.captured
    assert any("experience points" in line for line in follower.captured), follower.captured
    assert leader.exp > 0
    assert follower.exp > 0


def test_charmed_pet_survives_master_extract(booted_world):
    """Extracting a master must not leave dangling ids on its followers.

    Living.extract() used to skip stock's die_follower(ch) call entirely.
    Without it, a charmed pet's `master` kept pointing at an instance id that
    no longer existed in instance.characters, and any later unguarded
    `instance.characters[ch.master]` read (e.g. fight.is_safe) would raise
    KeyError instead of just treating the pet as ownerless.
    """
    owner = make_pc(name="Taskeowner", level=10)
    room = owner.in_room
    mob = spawn_mob(3068, room, level=1)
    handler_ch.add_follower(mob, owner)
    mob.affected_by |= AffectFlag.CHARM
    assert mob.master == owner.instance_id

    owner.extract(True)

    assert mob.master is None, "pet still points at its extracted master"

    bystander = make_pc(name="Taskebystander", level=10, room_vnum=room.vnum)
    # Must not raise KeyError resolving a dangling master id.
    fight.is_safe(mob, bystander)


def test_leader_master_pet_cleared_on_load(booted_world):
    """Stock never persists master/leader, and saves pets separately.

    The port persists master/leader/pet as raw ids in player.json. Those ids
    are stale the instant the player logs back in (nothing on the other end
    survived the reboot under the same instance id), so load must reset all
    three to None. Pet persistence across reboots is a later Wave 2 feature;
    for now a reloaded player always comes back petless.
    """
    orig_dir = settings.PLAYER_DIR
    settings.PLAYER_DIR = tempfile.mkdtemp()
    try:
        pc = make_pc(name="Taskpersist", level=10)
        pc.leader = 999999  # stale id, as if this player were mid-group at save time
        pc.master = 999998
        pc.pet = 999997
        pc.save(force=True)

        loaded = handler_pc.Pc.load("Taskpersist")

        assert loaded is not None, "load returned nothing"
        assert loaded.leader is None, "leader survived a save/load round trip"
        assert loaded.master is None, "master survived a save/load round trip"
        assert loaded.pet is None, "pet survived a save/load round trip"
    finally:
        settings.PLAYER_DIR = orig_dir
