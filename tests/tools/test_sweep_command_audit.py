"""Every mortal command of stock's cmd_table is typed by a sweep (parity
wave 5, Task 12).

The audit (tools/difftest/command_audit.py) reads stock interp.c's
cmd_table and the scenario sources. A mortal entry is one below
LEVEL_IMMORTAL. The gate fails while any of them is never typed as a
scenario step. The tests that read stock's source skip when the
git-ignored reference tree is not there. The reader's own tests use small
scenario files in tmp_path."""

import textwrap

import pytest

from tools.difftest import command_audit

INTERP_C = command_audit.STOCK_SRC / "interp.c"
needs_ref = pytest.mark.skipif(not INTERP_C.is_file(), reason="stock ROM 2.4b6 reference source not present")


@needs_ref
def test_every_mortal_command_is_typed_by_a_sweep():
    untyped = command_audit.untyped_mortal_entries()
    assert untyped == [], "mortal cmd_table entries no scenario types: %s" % ", ".join(untyped)


@needs_ref
def test_the_table_has_stock_entries_and_levels():
    table = command_audit.cmd_table()
    levels = dict(table)
    names = [name for name, _ in table]
    _, immortal = command_audit.stock_levels()
    assert immortal == 52  # merc.h: MAX_LEVEL 60, LEVEL_IMMORTAL MAX_LEVEL - 8
    assert names[:6] == ["north", "east", "south", "west", "up", "down"]
    assert names[-1] == "prefix"
    assert levels["murder"] == 5 and levels["shout"] == 3
    assert levels["goto"] == 52 and levels["wizhelp"] == 52 and levels["at"] == 54
    assert levels["advance"] == 60 and levels["deny"] == 59
    # A commented-out entry is not in the table: "channels", "at", "goto",
    # "groups" and "auction" each have one.
    for name in ("channels", "at", "goto", "groups", "auction", "sockets"):
        assert names.count(name) == 1, name
    mortal = command_audit.mortal_entries()
    assert "murder" in mortal and "'" in mortal and "murde" in mortal
    assert "goto" not in mortal and "wizhelp" not in mortal and "holylight" not in mortal


def test_the_command_word_is_stock_interprets():
    """interp.c 400-413: punctuation is a one-character word."""
    word = command_audit.command_word
    assert word("'hello there") == "'"
    assert word(",grins.") == ","
    assert word("  Murde bob") == "murde"
    assert word("look") == "look"
    assert word("") is None and word("   ") is None


def _audit(tmp_path, **sources):
    for name, text in sources.items():
        (tmp_path / ("%s.py" % name)).write_text(textwrap.dedent(text))
    return command_audit.StepLines(sorted(tmp_path.glob("*.py"))).typed_words()


def test_prose_and_strings_that_reach_no_step_are_not_typed(tmp_path):
    words = _audit(
        tmp_path,
        prose='''
        """consider the gain; murder is not typed here."""
        # outfit noloot
        ANSWERS = {"Your choice": "compact"}
        UNUSED = "combine all"

        def steps(s):
            s.login("Bob", answers={"race": "rent"})
            s.cmd("Bob", "look")
        ''',
    )
    assert words == {"look"}


def test_an_abbreviation_types_only_its_own_entry(tmp_path):
    words = _audit(
        tmp_path,
        a="""
        def steps(s):
            s.cmd("Bob", "murde bob")
            s.send("Bob", "qui")
            s.final("Imp", "'hello")
        """,
    )
    assert words == {"murde", "qui", "'"}


def test_built_lines_give_their_command_word(tmp_path):
    words = _audit(
        tmp_path,
        _shared="""
        WORD = "noloot"
        """,
        b="""
        from tools.difftest.scenarios import _shared
        from tools.difftest.scenarios._shared import WORD as OTHER

        VERBS = ("consider", "compare")
        TABLE = {"outfit": 1}

        def run(s, who, line):
            s.cmd(who, line)

        def blocks():
            out = []

            def add(line):
                out.append(("Bob", line))

            add("gain list")
            return out

        def steps(s, name="Bob"):
            s.cmd(name, "kill %s" % name)
            s.cmd(name, "%s %s" % ("murder", name))
            s.cmd(name, f"bug {name} here")
            s.cmd(name, "typo " + name)
            s.cmd(name, "{} x".format("combine"))
            s.cmd(name, "rent" if name else "alia")
            for verb in VERBS:
                s.cmd(name, verb)
            for index, verb in enumerate(("nosummon",)):
                s.cmd(name, verb)
            for verb, _ in TABLE.items():
                s.cmd(name, verb)
            for who, line in blocks():
                s.cmd(who, line)
            run(s, name, "delet")
            s.cmd(name, _shared.WORD)
            s.cmd(name, OTHER)
        """,
    )
    assert words == {
        "kill",
        "murder",
        "bug",
        "typo",
        "combine",
        "rent",
        "alia",
        "consider",
        "compare",
        "nosummon",
        "outfit",
        "gain",
        "delet",
        "noloot",
    }


def test_a_line_from_an_unknown_source_gives_no_word(tmp_path):
    words = _audit(
        tmp_path,
        c="""
        def steps(s, lines):
            for line in lines:
                s.cmd("Bob", line)
            s.cmd("Bob", "%sbs" % lines)
            s.cmd("Bob", f"{lines}")
        """,
    )
    assert words == set()


def test_a_method_reads_only_its_own_class_callers(tmp_path):
    words = _audit(
        tmp_path,
        d="""
        class Base:
            def block(self, who, line):
                self.s.cmd(who, line)

            def go(self):
                self.block("Bob", "outfit")

        class Other:
            def block(self, who, spell):
                pass

            def go(self):
                self.block("Bob", "consider")

        def steps(s):
            other = Other()
            other.block("Bob", "gain")
            base = Base()
            base.block("Bob", "rent")
        """,
    )
    assert words == {"outfit", "rent"}
