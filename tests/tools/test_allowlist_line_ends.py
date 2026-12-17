"""The "same text apart from stock's bare LF" Allow form (parity wave 4,
Task 9 fix round 1, finding I1).

The Global Constraints ruling "Line ends": the port sends every line end
as "\\r\\n"; stock's occasional bare "\\n" (for example act_wiz.c
1448-1499) is not copied. normalize marks a bare LF as "⏎LF" at the end
of stock's line. A LineEndAllow covers a "changed" hunk only when each
port line equals its paired stock line with that mark removed: the line
counts match and nothing else differs.
"""

import pytest

from tools.difftest import allowlist
from tools.difftest.normalize import BARE_LF, Hunk
from tools.difftest.scenarios import _census

LINE_ENDS = 'The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied".'


def _hunk(port, stock, kind="changed"):
    return Hunk(kind=kind, port=list(port), stock=list(stock))


def _shipped():
    """Every Allow a census run can use: the runner's list, and any that
    the census helper still keeps on its own (the old regex Allow)."""
    return list(allowlist.ALLOWS) + list(getattr(_census, "ALLOWS", []))


def test_same_text_apart_from_the_bare_lf_mark_is_covered():
    allow = allowlist.LineEndAllow("census_*", LINE_ENDS)
    hunk = _hunk(
        ["Adds invisible affect.", "Adds flying affect."], ["Adds invisible affect.⏎LF", "Adds flying affect.⏎LF"]
    )
    assert allowlist.find("census_objs_1", hunk, [allow]) is allow


@pytest.mark.parametrize(
    "port, stock",
    [
        # The reviewer's pairs: a different bit name with a bare LF.
        ("Adds flying affect.", "Adds invisible affect.⏎LF"),
        ("Adds none affect.", "Adds haste affect.⏎LF"),
        ("Adds invisible affect.", "Adds flying affect.⏎LF"),
        # One more character on the port's line.
        ("Adds flying affect.x", "Adds flying affect.⏎LF"),
        ("Adds flying affect. ", "Adds flying affect.⏎LF"),
        # The same text with no mark is not a line-end difference.
        ("Adds flying affect.", "Adds flying affect."),
        # The mark on the port's side.
        ("Adds flying affect.⏎LF", "Adds flying affect."),
        # The mark anywhere but at the end of stock's line.
        ("Adds flying affect.", "Adds flying⏎LF affect."),
    ],
)
def test_any_other_difference_is_not_covered(port, stock):
    allow = allowlist.LineEndAllow("census_*", LINE_ENDS)
    assert allowlist.find("census_objs_1", _hunk([port], [stock]), [allow]) is None


def test_a_line_count_mismatch_is_not_covered():
    allow = allowlist.LineEndAllow("census_*", LINE_ENDS)
    hunk = _hunk(["Adds flying affect.", "Extra line."], ["Adds flying affect.⏎LF"])
    assert allowlist.find("census_objs_1", hunk, [allow]) is None
    assert allowlist.find("census_objs_1", _hunk([], []), [allow]) is None


def test_only_changed_hunks_in_matching_scenarios_are_covered():
    allow = allowlist.LineEndAllow("census_*", LINE_ENDS)
    pair = (["Adds flying affect."], ["Adds flying affect.⏎LF"])
    assert allowlist.find("smoke", _hunk(*pair), [allow]) is None
    assert allowlist.find("census_objs_1", _hunk(*pair, kind="port only"), [allow]) is None


def test_the_reason_must_quote_the_line_ends_ruling():
    with pytest.raises(ValueError):
        allowlist.LineEndAllow("census_*", "stock sends a bare LF here")
    # A real quote of another ruling is not enough: the form exists for
    # the "Line ends" ruling only.
    with pytest.raises(ValueError):
        allowlist.LineEndAllow("census_*", 'Ruling: "Sweep scenarios wait out lag" applies.')


def test_the_census_uses_the_line_end_form_from_the_runners_list():
    """I1: the census's old regex Allow checked each side on its own, so a
    wrong bit name counted as allowed. Now only the exact form covers
    the census's ostat lines, and it is in allowlist.ALLOWS."""
    good = _hunk(["Adds flying affect."], ["Adds flying affect.⏎LF"])
    assert isinstance(allowlist.find("census_objs_1", good), allowlist.LineEndAllow)
    assert isinstance(allowlist.find("census_objs_2", good), allowlist.LineEndAllow)
    for port, stock in (
        ("Adds flying affect.", "Adds invisible affect.⏎LF"),
        ("Adds none affect.", "Adds haste affect.⏎LF"),
        ("Adds invisible affect.", "Adds flying affect.⏎LF"),
    ):
        assert allowlist.find("census_objs_1", _hunk([port], [stock]), _shipped()) is None, (port, stock)


def test_the_mark_is_the_one_normalize_writes():
    assert BARE_LF == "⏎LF"


@pytest.mark.parametrize("scenario", ["smoke", "idle", "census_objs_1"])
def test_the_shipped_line_end_allow_covers_every_scenario(scenario):
    """Fix round 2 (controller ruling): the "Line ends" ruling holds for
    every scenario, so the shipped LineEndAllow's glob is "*". It still
    refuses anything but the bare-LF difference."""
    good = _hunk(["Adds flying affect."], ["Adds flying affect.⏎LF"])
    assert isinstance(allowlist.find(scenario, good), allowlist.LineEndAllow)
    for port, stock in (
        ("Adds flying affect.", "Adds invisible affect.⏎LF"),
        ("Adds none affect.", "Adds haste affect.⏎LF"),
        ("Adds invisible affect.", "Adds flying affect.⏎LF"),
    ):
        assert allowlist.find(scenario, _hunk([port], [stock])) is None, (scenario, port, stock)
