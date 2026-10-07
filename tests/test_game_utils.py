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
