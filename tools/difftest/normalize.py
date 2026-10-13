"""Turn raw server output into text the two servers can be compared on.

The steps, in order:

1. Strip telnet IAC sequences. The port negotiates (DO TTYPE, DO NAWS,
   WILL/WONT ECHO); stock C sends IAC only for the password echo. A
   client that answers nothing changes neither server's output.
2. Decode as latin-1, so every byte stays one character.
3. Strip ANSI escapes. Stock ROM 2.4b6 has no color; the port can.
4. Turn "\\n\\r" (stock) and "\\r\\n" (the port) into "\\n". A lone "\\r"
   stays: it can be a real difference.
5. For the first output of a connection, strip the greeting up to
   "By what name". The port keeps its own greeting art (Global
   Constraints, port extras kept: "The connection greeting art.").

Trailing spaces are handled by ``compare``: a line loses its trailing
spaces only where stock and the port both send some. Where only one
server does, the space stays, because it can be a real difference.
"""

import difflib
import re
from dataclasses import dataclass, field

IAC = 255
SB = 250
SE = 240
WILL, WONT, DO, DONT = 251, 252, 253, 254

ANSI_RE = re.compile(r"\x1b(?:\[[0-?]*[ -/]*[@-~]|[@-Z\\-_]|[0-9])")
NEWLINE_RE = re.compile(r"\n\r|\r\n")
GREETING_END = "By what name"


class IacFilter:
    """A telnet IAC stripper that keeps its state between reads, so a
    sequence split across two reads is still removed whole."""

    def __init__(self):
        self.state = "data"

    def feed(self, data):
        out = bytearray()
        for byte in data:
            state = self.state
            if state == "data":
                if byte == IAC:
                    self.state = "iac"
                else:
                    out.append(byte)
            elif state == "iac":
                if byte == IAC:  # IAC IAC is an escaped data byte 255
                    out.append(IAC)
                    self.state = "data"
                elif byte in (WILL, WONT, DO, DONT):
                    self.state = "option"
                elif byte == SB:
                    self.state = "sb"
                else:  # a two-byte command: GA, NOP, ...
                    self.state = "data"
            elif state == "option":
                self.state = "data"
            elif state == "sb":
                if byte == IAC:
                    self.state = "sb_iac"
            elif state == "sb_iac":
                self.state = "data" if byte == SE else "sb"
        return bytes(out)


def strip_iac(data):
    return IacFilter().feed(data)


def strip_ansi(text):
    return ANSI_RE.sub("", text)


def fix_newlines(text):
    """Scan left to right: at each spot try "\\n\\r" first, then "\\r\\n".
    So stock's "\\n\\r\\n\\r" and the port's "\\r\\n\\r\\n" both give "\\n\\n"."""
    return NEWLINE_RE.sub("\n", text)


def strip_greeting(text):
    at = text.find(GREETING_END)
    return text[at:] if at >= 0 else text


def normalize(data, greeting=False):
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
    port: list = field(default_factory=list)
    stock: list = field(default_factory=list)


@dataclass
class Comparison:
    port_lines: list
    stock_lines: list
    hunks: list


def _pair_trailing(port_lines, stock_lines):
    """Strip trailing spaces from each aligned line pair where both lines
    have some. Lines are aligned by their text without trailing spaces."""
    port_lines, stock_lines = list(port_lines), list(stock_lines)
    keys_p = [line.rstrip(" ") for line in port_lines]
    keys_s = [line.rstrip(" ") for line in stock_lines]
    matcher = difflib.SequenceMatcher(None, keys_p, keys_s, autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag not in ("equal", "replace"):
            continue
        for i, j in zip(range(i1, i2), range(j1, j2)):
            if port_lines[i].endswith(" ") and stock_lines[j].endswith(" "):
                port_lines[i] = keys_p[i]
                stock_lines[j] = keys_s[j]
    return port_lines, stock_lines


def compare(port_text, stock_text):
    """Line diff of two normalized outputs, after the trailing-space rule."""
    port_lines, stock_lines = _pair_trailing(port_text.split("\n"), stock_text.split("\n"))
    matcher = difflib.SequenceMatcher(None, port_lines, stock_lines, autojunk=False)
    hunks = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        kind = {"replace": "changed", "delete": "port only", "insert": "stock only"}[tag]
        hunks.append(Hunk(kind, port_lines[i1:i2], stock_lines[j1:j2]))
    return Comparison(port_lines, stock_lines, hunks)
