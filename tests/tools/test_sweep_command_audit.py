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

from tools.difftest import command_audit, step_lines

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
    word = step_lines.command_word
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
            other.go()
            base = Base()
            base.block("Bob", "rent")
            base.go()
        """,
    )
    assert words == {"outfit", "rent"}


# --- the four shapes that could pass the gate falsely (wave-6 backlog,
# Tests and harness 21) ------------------------------------------------------


def test_a_glued_line_counts_only_a_word_that_ends_in_its_piece(tmp_path):
    """A word counts only when it ends inside the piece it came from: the
    next text starts with a space, or the line ends. "murde" + "r" types
    "murder", not `murde`; a word glued to text the reader cannot follow
    gives nothing."""
    words = _audit(
        tmp_path,
        g="""
        WORD = "murde"

        def steps(s, target="bob"):
            s.cmd("Bob", "murde" + "r")
            s.cmd("Bob", "murde" + "r " + target)
            s.cmd("Bob", WORD + "r")
            s.cmd("Bob", f"{WORD}r {target}")
            s.cmd("Bob", "%sr" % WORD)
            s.cmd("Bob", "{}r".format(WORD))
            s.cmd("Bob", "rent" + str(target))
            s.cmd("Bob", "typo " + str(target))
            s.cmd("Bob", "alia" + " x")
        """,
    )
    assert words == {"murder", "typo", "alia"}


def test_only_code_reachable_from_steps_counts(tmp_path):
    """A step call counts only in code that steps(s) can run: not in a
    function nothing calls, not in a method of a class nothing makes, not
    from a caller that never runs, and not in a branch whose test is
    known to be false or after a return."""
    words = _audit(
        tmp_path,
        _lib="""
        def unused(s):
            s.cmd("Bob", "murder")

        def used(s, line):
            s.cmd("Bob", line)
        """,
        r="""
        from tools.difftest.scenarios import _lib

        DEBUG = False

        def helper(s):
            s.cmd("Bob", "rent")

        def never(s):
            _lib.used(s, "gain")
            helper(s)

        class Unmade:
            def go(self):
                self.s.cmd("Bob", "outfit")

        def steps(s):
            _lib.used(s, "look")
            if False:
                s.cmd("Bob", "qui")
            if DEBUG:
                helper(s)
            else:
                s.cmd("Bob", "score")
            while 0:
                s.cmd("Bob", "delet")
            return
            s.cmd("Bob", "bs")
        """,
    )
    assert words == {"look", "score"}


def test_only_the_session_receiver_counts(tmp_path):
    """Only a call on the session (`s`, or `self.s` in a helper class)
    types a step line: not `self.cmd`, not another object's `send`, not
    the session under another name."""
    words = _audit(
        tmp_path,
        q="""
        class Fake:
            def __init__(self, s):
                self.s = s
                self.log = []

            def cmd(self, who, line):
                self.log.append(line)

            def go(self):
                self.s.cmd("Bob", "outfit")
                self.cmd("Bob", "murder")
                self.log.send("Bob", "rent")

        def steps(s):
            fake = Fake(s)
            fake.go()
            fake.cmd("Bob", "gain")
            other = s
            other.cmd("Bob", "qui")
            s.send("Bob", "look")
            s.final("Bob", "quit")
        """,
    )
    assert words == {"outfit", "look", "quit"}


def test_an_if_expression_counts_only_a_branch_it_can_decide(tmp_path):
    """A run types one branch of an if-expression. When the test is a
    constant (or a module constant), only its branch counts; when the
    reader cannot decide it, neither branch counts."""
    words = _audit(
        tmp_path,
        i="""
        FAST = True

        def steps(s, name="Bob"):
            s.cmd(name, "rent" if name else "alia")
            s.cmd(name, "gain" if True else "outfit")
            s.cmd(name, "murder" if not FAST else "consider")
            s.cmd(name, ("qui" if name else "delet") + " x")
        """,
    )
    assert words == {"gain", "consider"}


def test_a_method_runs_on_the_classes_its_callers_make(tmp_path):
    """``self.block`` runs the override of the class the caller made. A
    subclass's override counts only when some live code makes that
    subclass and runs the method on it."""
    words = _audit(
        tmp_path,
        m="""
        class Base:
            def __init__(self, s):
                self.s = s

            def go(self):
                self.block("Bob")

            def block(self, who):
                self.s.cmd(who, "look")

        class Loud(Base):
            def block(self, who):
                self.s.cmd(who, "yell hi")

        class Quiet(Base):
            def block(self, who):
                self.s.cmd(who, "murder")

        def steps(s):
            Base(s).go()
            loud = Loud(s)
            loud.go()
            Quiet(s)
        """,
    )
    assert words == {"look", "yell"}


def test_the_reader_stops_with_an_error_when_its_rounds_run_out(tmp_path, monkeypatch):
    """The reader grows the reachable functions round by round. If they
    have not settled after MAX_ROUNDS rounds, the audit fails loudly; it
    never loops on. Here the second round is needed to see that `helper`
    reaches nothing new."""
    source = """
    def helper(s):
        s.cmd("Bob", "look")

    def steps(s):
        helper(s)
    """
    monkeypatch.setattr(step_lines, "MAX_ROUNDS", 1)
    with pytest.raises(command_audit.AuditError, match="did not settle in 1 rounds"):
        _audit(tmp_path, a=source)
    monkeypatch.setattr(step_lines, "MAX_ROUNDS", 2)
    assert _audit(tmp_path, a=source) == {"look"}


# --- the five shapes that could still pass the gate falsely (wave-7
# backlog, Tests and harness 24) ---------------------------------------------


def test_a_statement_after_an_if_whose_branches_all_end_is_dead(tmp_path):
    """An if/else whose live branches all end (return, raise, break or
    continue) ends its block too, so a statement after it never runs. A
    decided test counts only its own branch. An if with no else does not
    end its block, but a run can skip what follows it (see the
    early-exit tests): open_branch's run returns first."""
    words = _audit(
        tmp_path,
        e="""
        def both(s, flag):
            if flag:
                return
            else:
                raise ValueError(flag)
            s.cmd("Bob", "murder")

        def nested(s, flag):
            if flag:
                return
            elif flag is None:
                raise ValueError(flag)
            else:
                if flag:
                    return
                else:
                    return
            s.cmd("Bob", "gain")

        def decided(s):
            if True:
                return
            s.cmd("Bob", "outfit")

        def looped(s, flag):
            for _ in ("a", "b"):
                if flag:
                    break
                else:
                    continue
                s.cmd("Bob", "rent")

        def open_branch(s, flag):
            if flag:
                return
            s.cmd("Bob", "look")

        def steps(s):
            both(s, True)
            nested(s, True)
            decided(s)
            looped(s, True)
            open_branch(s, True)
            s.cmd("Bob", "score")
        """,
    )
    assert words == {"score"}


def test_a_lambda_counts_only_when_it_is_called_or_passed_on(tmp_path):
    """A lambda is its own unit, like a function: its body counts only
    when a live call runs it, or live code passes it on. A lambda bound
    to a name runs when that name is called or passed. Its parameters
    are its own: they read its callers, not a name of the function
    around it. A lambda that is one part of an ``or`` is not reached
    through the name: a run can get the other part."""
    words = _audit(
        tmp_path,
        lam="""
        def keep(func):
            func()

        def steps(s):
            cb = lambda: s.cmd("Bob", "murder")
            lambda: s.cmd("Bob", "gain")
            go = lambda: s.cmd("Bob", "look")
            go()
            keep(lambda: s.cmd("Bob", "rent"))
            (lambda: s.cmd("Bob", "outfit"))()
            line = "qui"
            say = lambda line: s.cmd("Bob", line)
            say("typo")
            later = None or (lambda: s.cmd("Bob", "score"))
            keep(later)
        """,
    )
    assert words == {"look", "rent", "outfit", "typo"}


def test_a_name_gives_only_the_values_that_reach_the_line(tmp_path):
    """A name bound more than once gives only the bindings that reach the
    step line in statement order. A function reads a module name as the
    module's code leaves it. When more than one binding can reach the line
    (the branches of an if, a loop, a name a nested function reads from
    the function around it), the name gives nothing, unless every one
    assigns the same constant. After a loop, its target holds an element
    the reader does not pick."""
    words = _audit(
        tmp_path,
        o="""
        WORD = "murder"
        WORD = "look"

        def steps(s, name="Bob"):
            line = "qui"
            line = "score"
            s.cmd(name, line)
            s.cmd(name, WORD)
            for line in ("rent",):
                s.cmd(name, line)
            for line in ("delet",):
                pass
            text = "gain"
            if name:
                text = "outfit bob"
            else:
                text = "outfit tom"
            s.cmd(name, text)
            other = "alia"
            if name:
                other = "bs"
            s.cmd(name, other)
            word = "typo "
            word += name
            s.cmd(name, word)
            tail = "rem"
            s.cmd(name, tail + "ove")
            tail += "x"
            note = "wake"

            def inner():
                s.cmd(name, note)

            inner()
            note = "sleep"
            for last in ("nosummon", "noloot"):
                pass
            s.cmd(name, last)
        """,
    )
    assert words == {"score", "look", "rent", "typo", "remove"}


def test_a_step_line_in_a_branch_the_reader_cannot_decide_does_not_count(tmp_path):
    """A run takes one branch of an if whose test the reader cannot
    decide, so a step line in such a branch does not count, even when
    every branch types the same word: each branch can type it on other
    runs (see the next test). A call in such a branch reaches nothing,
    and neither does a step line in a branch of an if-expression or after
    the first part of an ``and``/``or``."""
    words = _audit(
        tmp_path,
        b="""
        def helper(s):
            s.cmd("Bob", "murder")

        def steps(s, flag=None):
            if flag:
                s.cmd("Bob", "rent")
            if flag:
                s.cmd("Bob", "look")
                s.cmd("Bob", "gain")
            else:
                s.cmd("Bob", "look x")
            if flag:
                helper(s)
            if flag:
                if flag > 1:
                    s.cmd("Bob", "score")
                else:
                    s.cmd("Bob", "score 2")
            elif flag is None:
                s.cmd("Bob", "score")
            else:
                s.cmd("Bob", "score now")
            s.cmd("Bob", "qui") if flag else None
            flag and s.cmd("Bob", "outfit")
            s.cmd("Bob", "typo")
        """,
    )
    assert words == {"typo"}


def test_branches_that_type_a_word_on_different_runs_count_nothing(tmp_path):
    """Both branches type murder and look, but each run of f types only
    look: the run with flag False types b, the run with flag True types a.
    A branch's words come from every caller, so the reader cannot pair a
    branch with the runs that take it."""
    words = _audit(
        tmp_path,
        bp="""
        def f(s, flag, a, b):
            if flag:
                s.cmd("Bob", a)
            else:
                s.cmd("Bob", b)

        def steps(s):
            f(s, False, "murder", "look")
            f(s, True, "look", "murder")
            s.cmd("Bob", "score")
        """,
    )
    assert words == {"score"}


def test_a_name_bound_in_both_branches_gives_nothing(tmp_path):
    """x holds a on the runs that take the first branch and b on the
    others. Each binding gives values from every caller, so x gives
    nothing; every run types score here, never murder. A name that every
    branch binds to the same constant gives that constant."""
    words = _audit(
        tmp_path,
        bb="""
        def f(s, flag, a, b):
            if flag:
                x = a
                same = "look"
            else:
                x = b
                same = "look"
            s.cmd("Bob", x)
            s.cmd("Bob", same)

        def steps(s):
            f(s, False, "murder", "score")
            f(s, True, "score", "murder")
        """,
    )
    assert words == {"look"}


def test_a_loop_body_counts_only_when_the_loop_runs(tmp_path):
    """A for body counts only when the reader can see that its iterable is
    not empty: a non-empty literal (also through a name, enumerate, a
    dict's items, or an if-expression whose test it can decide), a list
    with a live append, or a range of known positive numbers. A while
    body counts only when its test is a constant true."""
    words = _audit(
        tmp_path,
        lp="""
        NAMES = ("Bob",)
        EMPTY = ()

        def lines():
            out = []
            out.append("bug x")
            return out

        def steps(s, extra=(), chosen=None):
            for who in NAMES:
                s.cmd(who, "look")
            for who in EMPTY:
                s.cmd(who, "murder")
            for line in extra:
                s.cmd("Bob", "rent")
            for line in lines():
                s.cmd("Bob", line)
            for _ in range(3):
                s.cmd("Bob", "score")
            for _ in range(0):
                s.cmd("Bob", "qui")
            for who, times in (("Bob", 2), ("Ann", 1)):
                for _ in range(times):
                    s.cmd(who, "gain")
            for who in NAMES if chosen is None else chosen:
                s.cmd(who, "typo")
            n = 0
            while n < 2:
                s.cmd("Bob", "delet")
                n += 1
        """,
    )
    assert words == {"look", "bug", "score", "gain", "typo"}


def test_a_line_after_an_early_return_or_raise_does_not_count(tmp_path):
    """A return or raise in an if whose test the reader cannot decide, or
    in a loop, can end the function early, so a run can skip every
    statement after it."""
    words = _audit(
        tmp_path,
        er="""
        def go(s, flag):
            s.cmd("Bob", "look")
            if flag:
                return
            s.cmd("Bob", "murder")

        def looped(s, flag):
            for _ in ("a",):
                if flag:
                    return
            s.cmd("Bob", "rent")

        def raised(s, flag):
            if flag:
                raise ValueError(flag)
            s.cmd("Bob", "gain")

        def steps(s):
            go(s, True)
            looped(s, True)
            raised(s, False)
        """,
    )
    assert words == {"look"}


def test_a_line_after_a_break_does_not_count_nor_the_loop_target(tmp_path):
    """A break the reader cannot rule out ends the loop early: a run can
    skip the statements after it, and can stop before the later elements,
    so the loop target gives nothing. A line before the break still runs
    on the first pass."""
    words = _audit(
        tmp_path,
        eb="""
        def steps(s, flag=None):
            for line in ("look", "murder"):
                s.cmd("Bob", "score")
                s.cmd("Bob", line)
                if flag:
                    break
                s.cmd("Bob", "rent")
            for word in ("gain", "qui"):
                s.cmd("Bob", word)
                break
        """,
    )
    assert words == {"score"}


def test_a_line_after_a_continue_does_not_count(tmp_path):
    """A continue the reader cannot rule out skips the rest of the body on
    some passes. The loop still runs over every element, so the target
    still gives each one."""
    words = _audit(
        tmp_path,
        ec="""
        def steps(s, flag=None):
            for line in ("look", "score"):
                s.cmd("Bob", line)
                if flag:
                    continue
                s.cmd("Bob", "murder")
        """,
    )
    assert words == {"look", "score"}


def test_a_line_after_a_with_try_or_endless_loop_that_ends_does_not_count(tmp_path):
    """The same holds after a with or a try/except whose body can end the
    function, and after a while True loop with no break, which never
    leaves."""
    words = _audit(
        tmp_path,
        ew="""
        def with_return(s, ctx):
            with ctx:
                return
            s.cmd("Bob", "murder")

        def try_return(s):
            try:
                return
            except ValueError:
                return
            s.cmd("Bob", "rent")

        def endless(s):
            while True:
                s.cmd("Bob", "look")
            s.cmd("Bob", "gain")

        def steps(s):
            with_return(s, s)
            try_return(s)
            endless(s)
        """,
    )
    assert words == {"look"}


# --- the wave-6 Task 7 minors ---------------------------------------------------


def test_a_name_that_plus_equals_extends_keeps_only_its_closed_words(tmp_path):
    """``x += more`` glues text after the value x had. A word that ended
    inside x's own text (a space follows it) stays; an open word could run
    on into what is added, so it gives nothing. Module names and names in
    a function alike."""
    words = _audit(
        tmp_path,
        pe="""
        HEAD = "look "
        HEAD += "bob"
        OPEN = "murde"
        OPEN += "r"

        def steps(s, name="Bob"):
            line = "score "
            line += name
            s.cmd(name, line)
            word = "rem"
            word += "ove"
            s.cmd(name, word)
            s.cmd(name, HEAD)
            s.cmd(name, OPEN)
        """,
    )
    assert words == {"score", "look"}


def test_a_punctuation_head_is_a_one_character_word(tmp_path):
    """interp.c 400-413: a line that starts with a character that is not a
    letter or a digit has that one character as its word, whatever
    follows it. So a punctuation head glued to a piece the reader cannot
    follow still types that character."""
    words = _audit(
        tmp_path,
        pu="""
        def steps(s, text):
            s.cmd("Bob", "'" + text)
            s.cmd("Bob", f",{text}")
            s.cmd("Bob", "  ;%s" % text)
            s.cmd("Bob", "look" + text)
        """,
    )
    assert words == {"'", ",", ";"}


def test_the_kept_search_results_change_no_answer(monkeypatch):
    """The reader keeps the results of its searches (step_lines.MEMO; see
    _Search), and reuses one only where searching again would give the
    same result. On the shipped scenarios the audit is the same without
    them: the same live step lines, the same words for each, and the same
    typed words."""
    paths = sorted(command_audit.SCENARIOS.glob("*.py"))

    def audit():
        reader = step_lines.StepLines(paths)
        lines = [
            (reader.module_name(line), line.lineno, line.col_offset, reader.words(line)) for line in reader.step_lines()
        ]
        return lines, reader.typed_words()

    kept = audit()
    monkeypatch.setattr(step_lines, "MEMO", False)
    assert audit() == kept
    assert kept[1] and len(kept[0]) > 1000


def test_a_kept_search_result_is_reused_only_where_it_is_the_same():
    """_Search keeps a result only when no cut happened inside it, and
    reuses it only where the nodes it went through are not in the search
    now and its depth still fits. Here node a, searched inside node b,
    is cut short (b is a cycle back), so a's result is not kept: searched
    on its own later, it still reaches b. A clean result is reused."""
    graph = {"a": ["b"], "b": ["a"], "x": ["y"], "y": []}
    search = step_lines._Search()
    computed = []

    def reach(node, depth=0):
        def compute():
            computed.append(node)
            return {node.upper()}.union(*(reach(child, depth + 1) for child in graph[node]))

        return search.run(node, depth, compute)

    assert reach("b") == {"A", "B"}
    assert reach("a") == {"A", "B"}  # a kept result from inside b's search would give {"A"}
    computed.clear()
    assert reach("x") == {"X", "Y"}
    assert reach("x") == {"X", "Y"}
    assert computed == ["x", "y"]  # the second search reuses x's kept result
    computed.clear()
    assert reach("x", step_lines.MAX_DEPTH) == {"X"}  # y would be past MAX_DEPTH: x is searched again
    assert computed == ["x"]
