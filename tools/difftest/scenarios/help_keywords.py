"""Every help keyword stock loads, on both servers (parity wave 4, Task 12).

Stock loads helps from help.are, group.are and rom.are (the ``#HELPS``
sections, in area.lst order; see _stock_text.helps). The imp (trust 60,
so every help is shown) types ``help <word>`` once for each distinct
keyword word, in load order. A multi-word keyword in quotes ('ACID
BLAST') is typed as its words. A level-1 mortal then types the first
keyword of each help, which checks the level filter (act_info.c do_help
1770-1773: a help above the reader's trust is skipped) and the keyword
line, which only shows for a help with a level of 0 or more (1781-1785).

Both readers turn paging off first (``scroll 0``, act_info.c do_scroll),
so each help comes whole in one step and the text is compared line for
line. The pager itself is not part of this sweep (paged text keeps even
pages by ruling).

The end of the sweep types the four helps that only the port has (DEBUG,
DOAT, OWHERE and SSET), a word with no help, ``help`` with no argument
(the "summary" help) and the help shortcuts that stock has in cmd_table
(motd, imotd, rules, story, wizlist, credits).

Help draws no random number, so one seed covers the sweep; an rngcheck
after each area file's helps would show any draw.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _stock_text

if TYPE_CHECKING:
    from collections.abc import Iterable, Iterator

    from tools.difftest.scenario import Session

SEED = 1201
IMP = "Harnessimp"
MORTAL = "Helpmort"
PORT_ONLY = ("debug", "doat", "owhere", "sset")
SHORTCUTS = ("motd", "imotd", "rules", "story", "wizlist", "credits")


def _distinct(words: Iterable[str]) -> Iterator[str]:
    seen = set()
    for word in words:
        key = word.lower()
        if key not in seen:
            seen.add(key)
            yield word


def steps(s: Session) -> None:
    """The imp types help for each distinct stock help keyword and a level-1 mortal types the first keyword of each,
    with paging off. Then the odd cases: port-only helps, an unknown word and no argument."""
    s.make_imp(IMP)
    s.seed(SEED)
    s.rngcheck()
    s.login(MORTAL)
    for who in (IMP, MORTAL):
        s.cmd(who, "scroll 0")

    helps = _stock_text.helps()
    files = []
    for name, _level, _keywords in helps:
        if name not in files:
            files.append(name)

    typed = set()
    for name in files:
        words = [w for f, _l, k in helps if f == name for w in _stock_text.keyword_words(k)]
        for word in _distinct(words):
            if word.lower() in typed:
                continue
            typed.add(word.lower())
            s.cmd(IMP, "help %s" % word)
        s.rngcheck()

    mortal_typed = set()
    for _name, _level, keywords in helps:
        words = _stock_text.keyword_words(keywords)
        if not words or words[0].lower() in mortal_typed:
            continue
        mortal_typed.add(words[0].lower())
        s.cmd(MORTAL, "help %s" % words[0])
    s.rngcheck()

    for word in PORT_ONLY:
        s.cmd(IMP, "help %s" % word)
    s.cmd(IMP, "help xyzzyplugh")
    s.cmd(MORTAL, "help xyzzyplugh")
    for who in (IMP, MORTAL):
        s.cmd(who, "help")
        for shortcut in SHORTCUTS:
            s.cmd(who, shortcut)
    s.rngcheck()
