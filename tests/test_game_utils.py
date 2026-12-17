"""Unit tests for small arithmetic helpers in game_utils.

c_div backs Task 17 "fix round 1": stock ROM's C integer division (`/`)
truncates toward zero, but Python's `//` floors toward negative infinity.
Those two agree whenever both operands share a sign, and disagree whenever
exactly one operand is negative and the division is not exact.
"""

from rom24 import game_utils


def test_c_div_matches_floor_division_for_positive_operands():
    assert game_utils.c_div(7, 2) == 7 // 2 == 3
    assert game_utils.c_div(9, 3) == 9 // 3 == 3


def test_c_div_matches_floor_division_for_both_negative_operands():
    # Both operands negative: C and Python agree (quotient is positive).
    assert game_utils.c_div(-7, -2) == (-7) // (-2) == 3


def test_c_div_truncates_toward_zero_for_mixed_signs():
    # C: -7 / 2 == -3 (truncate toward zero). Python: -7 // 2 == -4 (floor).
    assert game_utils.c_div(-7, 2) == -3
    assert (-7) // 2 == -4, "sanity check: Python // floors, as expected"

    assert game_utils.c_div(7, -2) == -3
    assert 7 // (-2) == -4, "sanity check: Python // floors, as expected"


def test_c_div_exact_mixed_sign_division_has_no_remainder_to_round():
    assert game_utils.c_div(-8, 2) == -4
    assert game_utils.c_div(8, -2) == -4


def test_c_div_zero_numerator():
    assert game_utils.c_div(0, 5) == 0
    assert game_utils.c_div(0, -5) == 0


def test_interpolate_truncates_toward_zero_for_negative_slope():
    # Task 8: stock interpolate() is
    # ``value_00 + level * (value_32 - value_00) / 32`` with a truncating
    # `/`. value_32 is below value_00 at almost every call site (e.g. thac0
    # improves below 0 as level rises), so level * (value_32 - value_00) is
    # usually negative, and Python's floor `//` used to disagree with it.
    # level=10, value_00=20, value_32=-4: level * (value_32 - value_00)
    # == 10 * -24 == -240. -240 / 32 truncates to -7 (240 // 32 == 7),
    # but -240 // 32 floors to -8.
    assert game_utils.interpolate(10, 20, -4) == 20 + -7
    assert 10 * (-4 - 20) // 32 == -8, "sanity check: Python // floors here"
