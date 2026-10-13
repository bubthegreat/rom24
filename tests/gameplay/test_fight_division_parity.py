"""Task 8: fight.one_hit's thac0/AC math must truncate toward zero.

Stock one_hit (fight.c ~464-485) computes thac0 and victim_ac with C's `/`,
which truncates toward zero. GET_HITROLL/GET_AC/GET_DAMROLL can all be
negative (cursed gear, good armor), and thac0 itself can go negative, so a
plain Python `//` (which floors) used to disagree with stock whenever the
dividend was negative and not an exact multiple of the divisor.

This test pins GET_AC to -5 (any armor slot) and the "to-hit" die roll
(diceroll) to 14, with everything else chosen so the only non-exact,
sign-sensitive division left is ``GET_AC(victim, ...) // 10``:

    victim_ac = c_div(-5, 10) == 0          (truncate toward zero)
    floor:    -5 // 10 == -1                (what the old buggy code gave)

thac0 for this NPC (level 10, no class flags, 0 hitroll, weapon skill 60)
works out to a clean 14 (see the inline arithmetic below), so:

    fixed:  diceroll(14) < thac0(14) - victim_ac(0)  == 14 < 14  -> False -> HIT
    buggy:  diceroll(14) < thac0(14) - victim_ac(-1) == 14 < 15  -> True  -> MISS

A hit always leaves the victim with less hit than before (damage floors at
1); a miss leaves hit unchanged. So the hit/miss outcome at diceroll=14 is a
direct, deterministic witness of truncating vs. floor division.
"""
from helpers import _room, make_pc, pin_bits, spawn_mob
from rom24 import fight, game_utils, merc, state_checks


def test_one_hit_ac_division_truncates_toward_zero(monkeypatch, booted_world):
    room = _room(merc.ROOM_VNUM_LIMBO)
    attacker = spawn_mob(3068, room, level=10)
    attacker.act.rem_bit(merc.ACT_WARRIOR)
    attacker.act.rem_bit(merc.ACT_THIEF)
    attacker.act.rem_bit(merc.ACT_CLERIC)
    attacker.act.rem_bit(merc.ACT_MAGE)
    attacker.new_format = False

    victim = make_pc(name="Targetdummy", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    victim.position = merc.POS_STANDING
    victim.max_hit = victim.hit = 1000

    monkeypatch.setattr(state_checks, "GET_HITROLL", lambda ch: 0)
    monkeypatch.setattr(state_checks, "GET_AC", lambda ch, ptype: -5)
    monkeypatch.setattr(state_checks, "GET_DAMROLL", lambda ch: 0)

    widths = []
    real_bits = game_utils.number_bits

    def fake_bits(width):
        widths.append(width)
        if len(widths) == 1:
            return 14  # the diceroll: one_hit's first number_bits(5) (fight.c 499)
        return real_bits(width)

    pin_bits(monkeypatch, fake_bits)

    try:
        fight.one_hit(attacker, victim, merc.TYPE_UNDEFINED)

        assert widths[0] == 5, "the diceroll is one_hit's first number_bits(5)"
        assert victim.hit < 1000, (
            "diceroll=14 should be a HIT once GET_AC's division truncates "
            "toward zero (victim_ac=0); the old floor division "
            "(victim_ac=-1) made this a miss instead"
        )
    finally:
        attacker.extract(True)
        victim.extract(True)
