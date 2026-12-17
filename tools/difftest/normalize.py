"""Turn raw server output into text the two servers can be compared on.

The steps, in order:

1. Strip telnet IAC sequences. The port negotiates (DO TTYPE, DO NAWS,
   WILL/WONT ECHO); stock C sends IAC only for the password echo. A
   client that answers nothing changes neither server's output.
2. Decode as latin-1, so every byte stays one character.
3. Strip ANSI escapes. Stock ROM 2.4b6 has no color; the port can.
4. Turn "\\n\\r" (stock) and "\\r\\n" (the port) into "\\n". A bare "\\n"
   (stock sends a few, e.g. act_wiz.c 1448-1499 "Adds %s affect.\\n") is
   kept visible as "⏎LF" before its newline, so it never compares equal to
   a full line end. A lone "\\r" stays: it can be a real difference.
5. For the first output of a connection, strip the greeting up to
   "By what name". The port keeps its own greeting art (Global
   Constraints, port extras kept: "The connection greeting art.").

Trailing spaces are handled by ``compare``: on two aligned lines, only
the trailing spaces both lines have are stripped (the smaller count). An
extra space on one side stays, because it can be a real difference.
"""

from __future__ import annotations

import difflib
import re
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Iterable

IAC = 255
SB = 250
SE = 240
WILL, WONT, DO, DONT = 251, 252, 253, 254

ANSI_RE = re.compile(r"\x1b(?:\[[0-?]*[ -/]*[@-~]|[@-Z\\-_]|[0-9])")
NEWLINE_RE = re.compile(r"\n\r|\r\n|\n")
BARE_LF = "⏎LF"
GREETING_END = "By what name"


COMMANDS = {241: "NOP", 242: "DM", 243: "BRK", 244: "IP", 245: "AO", 246: "AYT", 247: "EC", 248: "EL", 249: "GA"}
VERBS = {WILL: "WILL", WONT: "WONT", DO: "DO", DONT: "DONT"}
OPTIONS = {0: "BINARY", 1: "ECHO", 3: "SGA", 24: "TTYPE", 31: "NAWS", 34: "LINEMODE"}


class IacFilter:
    """A telnet IAC stripper that keeps its state between reads, so a
    sequence split across two reads is still removed whole.

    ``sequences`` lists each stripped sequence as (offset, name): the
    offset is the number of data bytes passed through before it, which is
    the place in the client's text where it arrived."""

    state: str
    sequences: list[tuple[int, str]]
    passed: int
    _verb: str | None

    def __init__(self) -> None:
        self.state = "data"
        self.sequences = []
        self.passed = 0
        self._verb = None

    def _record(self, name: str) -> None:
        self.sequences.append((self.passed, name))

    def feed(self, data: bytes) -> bytes:
        """Take bytes from the server and give back the data bytes without telnet sequences. The state carries over to
        the next call, so a split sequence is still removed.
        """
        out = bytearray()
        for byte in data:
            state = self.state
            if state == "data":
                if byte == IAC:
                    self.state = "iac"
                else:
                    out.append(byte)
                    self.passed += 1
            elif state == "iac":
                if byte == IAC:  # IAC IAC is an escaped data byte 255
                    out.append(IAC)
                    self.passed += 1
                    self.state = "data"
                elif byte in VERBS:
                    self._verb = VERBS[byte]
                    self.state = "option"
                elif byte == SB:
                    self.state = "sb_option"
                else:  # a two-byte command: GA, NOP, ...
                    self._record(COMMANDS.get(byte, "IAC %d" % byte))
                    self.state = "data"
            elif state == "option":
                self._record("%s %s" % (self._verb, OPTIONS.get(byte, byte)))
                self.state = "data"
            elif state == "sb_option":
                self._record("SB %s" % OPTIONS.get(byte, byte))
                self.state = "sb_iac" if byte == IAC else "sb"
            elif state == "sb":
                if byte == IAC:
                    self.state = "sb_iac"
            elif state == "sb_iac":
                self.state = "data" if byte == SE else "sb"
        return bytes(out)


def strip_iac(data: bytes) -> bytes:
    """The bytes without telnet IAC sequences."""
    return IacFilter().feed(data)


def strip_ansi(text: str) -> str:
    """The text without ANSI escape sequences."""
    return ANSI_RE.sub("", text)


def _newline(match: re.Match[str]) -> str:
    return BARE_LF + "\n" if match.group(0) == "\n" else "\n"


def fix_newlines(text: str) -> str:
    """Scan left to right: at each spot try "\\n\\r" first, then "\\r\\n",
    then a bare "\\n". So stock's "\\n\\r\\n\\r" and the port's
    "\\r\\n\\r\\n" both give "\\n\\n", and a bare LF is marked."""
    return NEWLINE_RE.sub(_newline, text)


def strip_greeting(text: str) -> str:
    """The text from the end of the connection greeting. If there is no greeting end, the text unchanged."""
    at = text.find(GREETING_END)
    return text[at:] if at >= 0 else text


def normalize(data: bytes | str, greeting: bool = False) -> str:
    """Raw bytes (or text whose IAC sequences are already gone) to
    comparable text. ``greeting`` strips the connection greeting."""
    if isinstance(data, bytes):
        data = strip_iac(data).decode("latin-1")
    text = fix_newlines(strip_ansi(data))
    return strip_greeting(text) if greeting else text


@dataclass
class Hunk:
    """One run of lines that differ. ``kind`` is "changed", "port only"
    or "stock only" (or "rng" for an RNG count, made by the report)."""

    kind: str
    port: list[str] = field(default_factory=list)
    stock: list[str] = field(default_factory=list)


@dataclass
class Comparison:
    """The two sides' lines, and the hunks where they differ."""

    port_lines: list[str]
    stock_lines: list[str]
    hunks: list[Hunk]


def _trailing(line: str) -> int:
    return len(line) - len(line.rstrip(" "))


def _pair_trailing(port_lines: Iterable[str], stock_lines: Iterable[str]) -> tuple[list[str], list[str]]:
    """On each aligned line pair, strip the trailing spaces both lines
    have: the smaller of the two counts, from each. Lines are aligned by
    their text without trailing spaces. "a  " and "a " give "a " and "a"."""
    port_lines, stock_lines = list(port_lines), list(stock_lines)
    keys_p = [line.rstrip(" ") for line in port_lines]
    keys_s = [line.rstrip(" ") for line in stock_lines]
    matcher = difflib.SequenceMatcher(None, keys_p, keys_s, autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag not in ("equal", "replace"):
            continue
        for i, j in zip(range(i1, i2), range(j1, j2)):
            shared = min(_trailing(port_lines[i]), _trailing(stock_lines[j]))
            if shared:
                port_lines[i] = port_lines[i][:-shared]
                stock_lines[j] = stock_lines[j][:-shared]
    return port_lines, stock_lines


def compare(port_text: str, stock_text: str) -> Comparison:
    """Line diff of two normalized outputs, after the trailing-space rule."""
    port_lines, stock_lines = _pair_trailing(port_text.split("\n"), stock_text.split("\n"))
    matcher = difflib.SequenceMatcher(None, port_lines, stock_lines, autojunk=False)
    hunks: list[Hunk] = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        kind = {"replace": "changed", "delete": "port only", "insert": "stock only"}[tag]
        hunks.append(Hunk(kind, port_lines[i1:i2], stock_lines[j1:j2]))
    return Comparison(port_lines, stock_lines, hunks)
