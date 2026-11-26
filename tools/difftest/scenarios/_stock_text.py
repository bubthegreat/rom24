"""Stock help entries and socials, read from the stock area files (parity
wave 4, Task 12).

Not a scenario itself (no ``steps``). The ``help_keywords`` and
``socials_*`` scenarios call it.

The text comes from the area files that the stock server boots
(``.superpowers/stock_c/area``, git-ignored), read the way stock reads
them, so the sweep types exactly what stock loads:

- helps: db.c load_helps (428-458) reads ``<level> <keywords>~`` and
  ``<text>~`` pairs until a keyword that starts with "$", for each
  ``#HELPS`` section, in ``area.lst`` order;
- socials: db2.c load_socials (50-171) reads a name word, then up to eight
  lines (fread_string_eol); "$" is an empty message and "#" ends the
  social early.
"""

from __future__ import annotations

import pathlib
import re
from typing import TYPE_CHECKING, cast

from tools.stock_c import run as stock_run

if TYPE_CHECKING:
    from collections.abc import Iterator

AREA_DIR = stock_run.BUILD / "area"

SOCIAL_FIELDS = (
    "char_no_arg",
    "others_no_arg",
    "char_found",
    "others_found",
    "vict_found",
    "char_not_found",
    "char_auto",
    "others_auto",
)


def _area_files() -> Iterator[pathlib.Path]:
    for name in (AREA_DIR / "area.lst").read_text().split():
        if name.startswith("$"):
            break
        path = AREA_DIR / name
        if path.suffix == ".are" and path.is_file():
            yield path


def _fread_number(text: str, at: int) -> tuple[int, int]:
    while text[at].isspace():
        at += 1
    # A well-formed area file has a number here; a None would raise AttributeError, as before.
    found = cast("re.Match[str]", re.compile(r"[+-]?\d+").match(text, at))
    return int(found.group(0)), found.end()


def _fread_string(text: str, at: int) -> tuple[str, int]:
    """db.c fread_string: skip leading white space, read to the "~"."""
    while text[at].isspace():
        at += 1
    end = text.index("~", at)
    return text[at:end], end + 1


def one_argument(text: str) -> tuple[str, str]:
    """interp.c one_argument: (word, rest). A word in single or double
    quotes runs to the matching quote. The word keeps its case here."""
    text = text.lstrip()
    if not text:
        return "", ""
    quote = text[0] if text[0] in "'\"" else None
    at = 1 if quote else 0
    end = text.find(quote, at) if quote else -1
    if quote:
        end = len(text) if end < 0 else end
        return text[at:end], text[end + 1 :].lstrip()
    found = re.compile(r"\s").search(text)
    end = found.start() if found else len(text)
    return text[:end], text[end:].lstrip()


def keyword_words(keywords: str) -> list[str]:
    """The words of a help's keyword list, as one_argument splits them."""
    words = []
    rest = keywords
    while True:
        word, rest = one_argument(rest)
        if not word:
            return words
        words.append(word)


def helps() -> list[tuple[str, int, str]]:
    """[(area file name, level, keyword list)] in stock load order."""
    found = []
    for path in _area_files():
        text = path.read_text(errors="replace")
        start = text.find("#HELPS")
        while start >= 0:
            at = start + len("#HELPS")
            while True:
                level, at = _fread_number(text, at)
                keywords, at = _fread_string(text, at)
                if keywords.startswith("$"):
                    break
                _body, at = _fread_string(text, at)
                found.append((path.name, level, keywords))
            start = text.find("#HELPS", at)
    return found


def socials() -> list[dict[str, str | None]]:
    """[{name, field: text or None}] in stock social.are order."""
    lines = (AREA_DIR / "social.are").read_text(errors="replace").split("\n")
    at = lines.index("#SOCIALS") + 1
    found = []
    while True:
        while not lines[at].strip():
            at += 1
        name = lines[at].split()[0]
        if name == "#0":
            return found
        # Every value starts as None; the loop below sets each to a str or None.
        social = cast("dict[str, str | None]", dict.fromkeys(SOCIAL_FIELDS))
        social["name"] = name
        at += 1
        for field in SOCIAL_FIELDS:
            while not lines[at].strip():
                at += 1
            line = lines[at].strip("\r").lstrip()
            at += 1
            if line == "#":
                break
            social[field] = None if line == "$" else line
        found.append(social)
