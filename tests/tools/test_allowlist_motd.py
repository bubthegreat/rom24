"""The MOTD's Allow (tools/difftest/allowlist.py): the port's one line that
says it runs in Python, in every scenario, and nothing beside it."""

from tools.difftest import allowlist
from tools.difftest.normalize import Hunk

LINE = "* Now running in Python, ported from the original C code."


def test_the_python_line_is_covered_in_every_scenario():
    for scenario in ("smoke", "help_keywords"):
        assert allowlist.find(scenario, Hunk("port only", [LINE], [])) is not None


def test_nothing_beside_the_python_line_is_covered():
    for hunk in (
        Hunk("port only", [LINE, "* Another line"], []),
        Hunk("port only", [LINE.replace("Python", "Perl")], []),
        Hunk("changed", [LINE], ["* Use the delete command to erase unwanted characters"]),
    ):
        assert allowlist.find("smoke", hunk) is None


def test_the_login_screen_line_is_covered_only_where_help_shows_that_screen():
    hunk = Hunk("port only", ["         Now running in Python, ported from the original C code", ""], [])
    assert allowlist.find("help_keywords", hunk, step="Helpmort: help GREETING") is not None
    assert allowlist.find("help_keywords", hunk, step="Helpmort: help MOTD") is None
    assert allowlist.find("smoke", hunk, step="Helpmort: help GREETING") is None
