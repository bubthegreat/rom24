"""XP gain parity - Task 17.

``fight.xp_compute`` used to start with ``return 5000``, a leftover stub, so
every kill granted a flat 5,000 XP regardless of level, alignment, or group
size. The real formula below the stub was unreachable but already matched
stock ``fight.c: xp_compute`` once dead code is removed. ``fight.group_gain``
also enforced a "too high/low for this group" level filter that stock has
commented out (fight.c ~1737): "Taken out, add it back if you want it."

Every test uses names unique to itself: ``make_pc``'s default room is shared
across the whole test session, so a generic name could collide with a
leftover character from another test file.
"""
import random

from helpers import make_pc, spawn_mob, run
from rom24 import merc, fight, update, settings, handler_pc


def _pin_randint_low(monkeypatch):
    """Stock's number_range(a, b) is random.randint(a, b). Pin it to the low
    end of the range so xp_compute's output is a single deterministic value
    instead of a range."""
    monkeypatch.setattr(random, "randint", lambda a, b: a)


def test_xp_compute_follows_stock_level_range_table(booted_world, monkeypatch):
    """Base xp climbs with level_range, per stock's switch table in xp_compute.

    Killer is level 20 (clear of both the <6 and >35 special-case bands) and
    the victim carries ACT_NOALIGN, so the alignment branches never fire and
    base_exp passes through untouched aside from the time/randomize/group
    scaling that stock always applies.
    """
    _pin_randint_low(monkeypatch)

    killer = make_pc(name="Taskxpkiller", level=20)
    killer.alignment = 0

    def kill_vs(victim_level):
        victim = spawn_mob(3068, killer.in_room, level=victim_level)
        victim.act.set_bit(merc.ACT_NOALIGN)
        # total_levels=21 makes the final "adjust for grouping" step in
        # xp_compute a no-op (xp * 20 // 20), isolating the level-range table.
        return fight.xp_compute(killer, victim, 21)

    xp_below = kill_vs(17)  # level_range = -3 -> base_exp 33
    xp_equal = kill_vs(20)  # level_range =  0 -> base_exp 83
    xp_above = kill_vs(23)  # level_range = +3 -> base_exp 143

    assert (xp_below, xp_equal, xp_above) == (3, 9, 17)
    assert xp_below < xp_equal < xp_above


def test_xp_compute_good_on_good_reduces_xp(booted_world, monkeypatch):
    """A good killer slaying a good victim gets less xp than a neutral kill.

    gch.alignment > 500 puts the killer in the "goodie two shoes" branch;
    victim.alignment > 750 there divides base_exp by 4 (fight.c ~1857-1858).
    """
    _pin_randint_low(monkeypatch)

    baseline_killer = make_pc(name="Taskxpneutral", level=20)
    baseline_killer.alignment = 0
    baseline_victim = spawn_mob(3068, baseline_killer.in_room, level=20)
    baseline_victim.act.set_bit(merc.ACT_NOALIGN)
    baseline_xp = fight.xp_compute(baseline_killer, baseline_victim, 21)

    good_killer = make_pc(name="Taskxpgood", level=20)
    good_killer.alignment = 1000
    good_victim = spawn_mob(3068, good_killer.in_room, level=20)
    good_victim.alignment = 1000
    good_xp = fight.xp_compute(good_killer, good_victim, 21)

    assert good_xp < baseline_xp


def test_group_gain_splits_xp_by_level(booted_world, monkeypatch):
    """Two grouped killers of different levels get different xp for the same
    kill, per stock's per-member scaling in xp_compute (level_range relative
    to each member, then xp * gch.level // (total_levels - 1)).
    """
    _pin_randint_low(monkeypatch)

    high = make_pc(name="Taskxphigh", level=20)
    low = make_pc(name="Taskxplow", level=10, room_vnum=high.in_room.vnum)

    run(low, "follow taskxphigh")
    run(high, "group taskxplow")

    mob = spawn_mob(3068, high.in_room, level=20)
    mob.act.set_bit(merc.ACT_NOALIGN)

    fight.group_gain(high, mob)

    # gain_exp floors ch.exp at exp_per_level(points), so assert on the raw
    # per-kill amount group_gain reports (and grants via gain_exp) instead of
    # the post-floor ch.exp.
    assert "You receive 6 experience points." in "".join(high.captured)
    assert "You receive 30 experience points." in "".join(low.captured)


def test_group_gain_has_no_level_filter(booted_world, monkeypatch):
    """A member 6 levels above the group's leader still gets xp.

    Stock commented out the "too high/low for this group" check in
    group_gain (fight.c ~1737-1749); the port must not enforce it either.
    """
    _pin_randint_low(monkeypatch)

    leader = make_pc(name="Taskxpleader", level=10)
    member = make_pc(name="Taskxpmember", level=16, room_vnum=leader.in_room.vnum)

    run(member, "follow taskxpleader")
    run(leader, "group taskxpmember")

    mob = spawn_mob(3068, leader.in_room, level=16)
    mob.act.set_bit(merc.ACT_NOALIGN)

    # member lands the kill: ch=member in group_gain, member.leader=leader's
    # id, so lch resolves to leader (level 10) - member.level - lch.level = 6.
    fight.group_gain(member, mob)

    assert not any("too high" in line.lower() for line in member.captured)
    assert not any("too low" in line.lower() for line in member.captured)
    assert any("experience points" in line for line in member.captured)
    assert member.exp > 0


def test_xp_compute_negative_alignment_truncates_toward_zero(booted_world, monkeypatch):
    """The neutral alignment branch must truncate toward zero like C, not
    floor like Python `//`, when the killer's alignment is negative.

    Fix round 1 finding: stock's
        change = gch->alignment * base_exp/500 * gch->level/total_levels;
    uses C division (truncates toward zero). The port used Python `//`
    (floors toward -infinity), which differs whenever the running product
    is negative and not an exact multiple of the next divisor.

    Concretely, with gch.alignment=-1000, base_exp=9 (level_range=-6),
    gch.level=10, total_levels=11: -1000*9//500*10//11 (Python //) gives
    -17, but C's -1000*9/500*10/11 gives -16 (the last step, -180/11,
    truncates to -16 instead of flooring to -17). That 1-point-of-alignment
    difference is exactly what src/rom24/game_utils.c_div fixes.
    """
    _pin_randint_low(monkeypatch)

    killer = make_pc(name="Taskxpnegalign", level=10)
    killer.alignment = -1000

    # victim.level - killer.level == -6 -> base_exp 9. victim.alignment is
    # chosen so align = victim.alignment - killer.alignment (= 400) stays
    # inside (-500, 500): the neutral "else" branch, not the >500/<-500 ones
    # (which only ever multiply non-negative operands and were never buggy).
    victim = spawn_mob(3068, killer.in_room, level=4)
    victim.alignment = -600
    assert not victim.act.is_set(merc.ACT_NOALIGN)

    xp = fight.xp_compute(killer, victim, 11)

    assert killer.alignment == -984, (
        "alignment adjustment did not truncate toward zero like stock C; "
        f"got {killer.alignment}, expected -984 (-983 is the old floor-divide bug)"
    )
    assert xp == 1


def test_gain_exp_levels_up_only_at_stock_threshold(booted_world, monkeypatch):
    """A player gains a level only after reaching exp_per_level * (level+1).

    This guards against the old 5000-xp stub, which blew straight through
    several levels on a single kill. Save is redirected to a tempdir so this
    does not touch real player data.
    """
    orig_dir = settings.PLAYER_DIR
    import tempfile

    settings.PLAYER_DIR = tempfile.mkdtemp()
    try:
        pc = make_pc(name="Taskxpleveler", level=5)
        epl = pc.exp_per_level(pc.points)
        pc.exp = epl * pc.level

        threshold = epl * (pc.level + 1)
        short_of_threshold = threshold - pc.exp - 1
        update.gain_exp(pc, short_of_threshold)
        assert pc.level == 5, "leveled up before reaching the stock threshold"

        update.gain_exp(pc, 1)
        assert pc.level == 6, "did not level up exactly at the stock threshold"
    finally:
        settings.PLAYER_DIR = orig_dir
