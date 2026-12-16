# -*- coding: utf-8 -*- line endings: unix -*-
# ------------------------------------------------------------------------------
# miniboa/colors.py
# Copyright 2009 Jim Storch
# Licensed under the Apache License, Version 2.0 (the "License"); you may
# not use this file except in compliance with the License. You may obtain a
# copy of the License at http://www.apache.org/licenses/LICENSE-2.0
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
# WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
# License for the specific language governing permissions and limitations
# under the License.
# ------------------------------------------------------------------------------
# Changes made by pR0Ps.CM[at]gmail[dot]com on 18/07/2012
# -Updated for use with Python 3.x
# -Repackaged into a single file to simplify distribution
# -Other misc fixes and changes
#
# Report any bugs in this implementation to me (email above)
# ------------------------------------------------------------------------------
# Additional changes by Quixadhal on 2014.06.16
# -Re-split code into multiple files, for ease of maintenance
# -Rewrote terminal system
# ------------------------------------------------------------------------------
"""
Split off the color codes themselves into a separate module
to make it easier to edit the actual terminal code
"""

import logging
import re
from collections import namedtuple
from typing import Any

logger = logging.getLogger(__name__)

# Stock text (parity wave 4, Task 12). Stock ROM 2.4b6 has no colour codes:
# send_to_char and page_to_char (comm.c) write text byte for byte, so "[H"
# in a help ("[Hit Return to continue]") or in what a player types prints
# as written. The port's own strings still write "[" and "]" as "[[" and
# "]]" (the pyom escapes below), so with colour codes off
# (settings.COLOR_CODES) only those two escapes are read. Left to right in
# one pass, as the full map reads them: "[[[" gives "[[".
STOCK_ESCAPES = {"[[": "[", "]]": "]"}
_STOCK_ESCAPE_RE = re.compile(r"\[\[|\]\]")


def stock_text(text: str) -> str:
    """``text`` as stock prints it: the port's "[[" and "]]" escapes read
    as "[" and "]", every other character as it is."""
    return _STOCK_ESCAPE_RE.sub(lambda match: STOCK_ESCAPES[match.group(0)], text)

TERMINAL_TYPES = (
    "unknown",
    "pyom",
    "rom",
    "smaug",
    "imc2",
    "ansi",
    "greyscale",
    "i3",
    "mxp",
)

ColorToken = namedtuple(
    "ColorToken",
    ("unknown", "pyom", "rom", "smaug", "imc2", "ansi", "greyscale", "i3", "mxp"),
)

COLOR_MAP: dict[str, Any] = {}

COLOR_MAP["pyom"] = {
    "[d": ColorToken(
        "",
        "[d",
        "{d",
        "&x",
        "~x",
        "\033[30m",
        "\033[38;5;232m",
        "%^BLACK%^",
        '<COLOR FORE="#000000">',
    ),
    "[r": ColorToken(
        "",
        "[r",
        "{r",
        "&r",
        "~r",
        "\033[31m",
        "\033[38;5;237m",
        "%^RED%^",
        '<COLOR FORE="#bb0000">',
    ),
    "[g": ColorToken(
        "",
        "[g",
        "{g",
        "&g",
        "~g",
        "\033[32m",
        "\033[38;5;237m",
        "%^GREEN%^",
        '<COLOR FORE="#00bb00">',
    ),
    "[y": ColorToken(
        "",
        "[y",
        "{y",
        "&O",
        "~y",
        "\033[33m",
        "\033[38;5;244m",
        "%^ORANGE%^",
        '<COLOR FORE="#bbbb00">',
    ),
    "[b": ColorToken(
        "",
        "[b",
        "{b",
        "&b",
        "~b",
        "\033[34m",
        "\033[38;5;237m",
        "%^BLUE%^",
        '<COLOR FORE="#0000bb">',
    ),
    "[m": ColorToken(
        "",
        "[m",
        "{m",
        "&p",
        "~p",
        "\033[35m",
        "\033[38;5;244m",
        "%^MAGENTA%^",
        '<COLOR FORE="#bb00bb">',
    ),
    "[c": ColorToken(
        "",
        "[c",
        "{c",
        "&c",
        "~c",
        "\033[36m",
        "\033[38;5;244m",
        "%^CYAN%^",
        '<COLOR FORE="#00bbbb">',
    ),
    "[w": ColorToken(
        "",
        "[w",
        "{w",
        "&w",
        "~w",
        "\033[37m",
        "\033[38;5;250m",
        "%^WHITE%^",
        '<COLOR FORE="#bbbbbb">',
    ),
    "[D": ColorToken(
        "",
        "[D",
        "{D",
        "&z",
        "~z",
        "\033[1;30m",
        "\033[38;5;240m",
        "%^BOLD%^BLACK%^",
        '<COLOR FORE="#555555">',
    ),
    "[R": ColorToken(
        "",
        "[R",
        "{R",
        "&R",
        "~R",
        "\033[1;31m",
        "\033[38;5;245m",
        "%^BOLD%^RED%^",
        '<COLOR FORE="#ff5555">',
    ),
    "[G": ColorToken(
        "",
        "[G",
        "{G",
        "&G",
        "~G",
        "\033[1;32m",
        "\033[38;5;245m",
        "%^BOLD%^GREEN%^",
        '<COLOR FORE="#55ff55">',
    ),
    "[Y": ColorToken(
        "",
        "[Y",
        "{Y",
        "&Y",
        "~Y",
        "\033[1;33m",
        "\033[38;5;251m",
        "%^BOLD%^ORANGE%^",
        '<COLOR FORE="#ffff55">',
    ),
    "[B": ColorToken(
        "",
        "[B",
        "{B",
        "&B",
        "~B",
        "\033[1;34m",
        "\033[38;5;245m",
        "%^BOLD%^BLUE%^",
        '<COLOR FORE="#5555ff">',
    ),
    "[M": ColorToken(
        "",
        "[M",
        "{M",
        "&P",
        "~P",
        "\033[1;35m",
        "\033[38;5;251m",
        "%^BOLD%^MAGENTA%^",
        '<COLOR FORE="#ff55ff">',
    ),
    "[C": ColorToken(
        "",
        "[C",
        "{C",
        "&C",
        "~C",
        "\033[1;36m",
        "\033[38;5;251m",
        "%^BOLD%^CYAN%^",
        '<COLOR FORE="#55ffff">',
    ),
    "[W": ColorToken(
        "",
        "[W",
        "{W",
        "&W",
        "~W",
        "\033[1;37m",
        "\033[38;5;255m",
        "%^BOLD%^WHITE%^",
        '<COLOR FORE="#ffffff">',
    ),
    "[*": ColorToken("", "[*", "{*", "", "", "\007", "\007", "", ""),
    "[/": ColorToken("", "[/", "{/", "", "", "\012", "\012", "", ""),
    "[[": ColorToken("[", "[[", "[", "[", "[", "[", "[", "[", "["),
    "]]": ColorToken("]", "]]", "]", "]", "]", "]", "]", "]", "]"),
    "[x": ColorToken(
        "", "[x", "{x", "&d", "~!", "\033[0m", "\033[0m", "%^RESET%^", "<RESET>"
    ),
    "[L": ColorToken(
        "", "[L", "{L", "&L", "~L", "\033[1m", "\033[1m", "%^BOLD%^", "<BOLD>"
    ),
    "[i": ColorToken(
        "", "[i", "{i", "&i", "~i", "\033[3m", "\033[3m", "%^ITALIC%^", "<ITALIC>"
    ),
    "[u": ColorToken(
        "", "[u", "{u", "&u", "~u", "\033[4m", "\033[4m", "%^UNDERLINE%^", "<UNDERLINE>"
    ),
    "[f": ColorToken(
        "",
        "[f",
        "{f",
        "&f",
        "~$",
        "\033[5m",
        "\033[5m",
        "%^FLASH%^",
        "<FONT COLOR=BLINK>",
    ),
    "[V": ColorToken(
        "",
        "[v",
        "{v",
        "&v",
        "~v",
        "\033[7m",
        "\033[7m",
        "%^REVERSE%^",
        "<FONT COLOR=INVERSE>",
    ),
    "[s": ColorToken(
        "",
        "[s",
        "{s",
        "&s",
        "~s",
        "\033[9m",
        "\033[9m",
        "%^STRIKETHRU%^",
        "<STRIKEOUT>",
    ),
    "[H": ColorToken(
        "", "[H", "{H", "", "", "\033[H", "\033[H", "%^HOME%^", ""
    ),  # Home
    "[_": ColorToken(
        "", "[_", "{_", "", "", "\033[K", "\033[K", "%^CLEARLINE%^", ""
    ),  # Clear to end of line
    "[@": ColorToken(
        "", "[@", "{@", "", "", "\033[J", "\033[J", "", ""
    ),  # Clear to end of screen
    "[^": ColorToken(
        "", "[^", "{^", "", "", "\033[A", "\033[A", "%^CURS_UP%^", ""
    ),  # Cursor up
    "[v": ColorToken(
        "", "[v", "{v", "", "", "\033[B", "\033[B", "%^CURS_DOWN%^", ""
    ),  # Cursor down
    "[>": ColorToken(
        "", "[>", "{>", "", "", "\033[C", "\033[C", "%^CURS_RIGHT%^", ""
    ),  # Cursor right
    "[<": ColorToken(
        "", "[<", "{<", "", "", "\033[D", "\033[D", "%^CURS_LEFT%^", ""
    ),  # Cursor left
    # Background colors
    "]d": ColorToken(
        "",
        "]d",
        "}d",
        "^x",
        "^x",
        "\033[40m",
        "\033[48;5;232m",
        "%^B_BLACK%^",
        '<COLOR BACK="#000000">',
    ),
    "]r": ColorToken(
        "",
        "]r",
        "}r",
        "^r",
        "^r",
        "\033[41m",
        "\033[48;5;237m",
        "%^B_RED%^",
        '<COLOR BACK="#bb0000">',
    ),
    "]g": ColorToken(
        "",
        "]g",
        "}g",
        "^g",
        "^g",
        "\033[42m",
        "\033[48;5;237m",
        "%^B_GREEN%^",
        '<COLOR BACK="#00bb00">',
    ),
    "]y": ColorToken(
        "",
        "]y",
        "}y",
        "^O",
        "^y",
        "\033[43m",
        "\033[48;5;244m",
        "%^B_ORANGE%^",
        '<COLOR BACK="#bbbb00">',
    ),
    "]b": ColorToken(
        "",
        "]b",
        "}b",
        "^b",
        "^b",
        "\033[44m",
        "\033[48;5;237m",
        "%^B_BLUE%^",
        '<COLOR BACK="#0000bb">',
    ),
    "]m": ColorToken(
        "",
        "]m",
        "}m",
        "^p",
        "^p",
        "\033[45m",
        "\033[48;5;244m",
        "%^B_MAGENTA%^",
        '<COLOR BACK="#bb00bb">',
    ),
    "]c": ColorToken(
        "",
        "]c",
        "}c",
        "^c",
        "^c",
        "\033[46m",
        "\033[48;5;244m",
        "%^B_CYAN%^",
        '<COLOR BACK="#00bbbb">',
    ),
    "]w": ColorToken(
        "",
        "]w",
        "}w",
        "^w",
        "^w",
        "\033[47m",
        "\033[48;5;250m",
        "%^B_WHITE%^",
        '<COLOR BACK="#bbbbbb">',
    ),
    # Background colors cannot BE bold in ANSI
    "]D": ColorToken(
        "",
        "]D",
        "}D",
        "^z",
        "^z",
        "\033[40m",
        "\033[48;5;240m",
        "%^B_BLACK%^",
        '<COLOR BACK="#555555">',
    ),
    "]R": ColorToken(
        "",
        "]R",
        "}R",
        "^R",
        "^R",
        "\033[41m",
        "\033[48;5;245m",
        "%^B_RED%^",
        '<COLOR BACK="#ff5555">',
    ),
    "]G": ColorToken(
        "",
        "]G",
        "}G",
        "^G",
        "^G",
        "\033[42m",
        "\033[48;5;245m",
        "%^B_GREEN%^",
        '<COLOR BACK="#55ff55">',
    ),
    "]Y": ColorToken(
        "",
        "]Y",
        "}Y",
        "^Y",
        "^Y",
        "\033[43m",
        "\033[48;5;251m",
        "%^B_ORANGE%^",
        '<COLOR BACK="#ffff55">',
    ),
    "]B": ColorToken(
        "",
        "]B",
        "}B",
        "^B",
        "^B",
        "\033[44m",
        "\033[48;5;245m",
        "%^B_BLUE%^",
        '<COLOR BACK="#5555ff">',
    ),
    "]M": ColorToken(
        "",
        "]M",
        "}M",
        "^P",
        "^P",
        "\033[45m",
        "\033[48;5;251m",
        "%^B_MAGENTA%^",
        '<COLOR BACK="#ff55ff">',
    ),
    "]C": ColorToken(
        "",
        "]C",
        "}C",
        "^C",
        "^C",
        "\033[46m",
        "\033[48;5;251m",
        "%^B_CYAN%^",
        '<COLOR BACK="#55ffff">',
    ),
    "]W": ColorToken(
        "",
        "]W",
        "}W",
        "^W",
        "^W",
        "\033[47m",
        "\033[48;5;255m",
        "%^B_WHITE%^",
        '<COLOR BACK="#ffffff">',
    ),
}

# Codes no text may send, even with colour codes on (Global Constraints,
# "Colour codes", ruled 2026-10-13: text a player types must never produce
# a line break or a cursor move). "[/" is a line break, so a player could
# start a fake line ("Harnessimp tells you ...") on every listener's screen;
# "[H", "[^", "[v", "[>" and "[<" move the cursor; "[_" and "[@" clear the
# line or the screen; "[*" rings the bell. No port string or area text uses
# any of them. Left out of the active map, they print as written.
PLAYER_UNSAFE_CODES = ("[/", "[H", "[^", "[v", "[>", "[<", "[_", "[@", "[*")
_ACTIVE_PYOM = {key: token for key, token in COLOR_MAP["pyom"].items() if key not in PLAYER_UNSAFE_CODES}


def active_codes() -> dict[str, Any]:
    """The pyom codes the colour pass reads when colour codes are on: the
    colours, the text styles and the "[[" / "]]" escapes."""
    return _ACTIVE_PYOM
