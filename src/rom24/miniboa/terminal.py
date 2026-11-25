# -*- coding: utf-8 -*- line endings: unix -*-
# ------------------------------------------------------------------------------
# miniboa/terminal.py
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
#
# Pinkfish style color codes are now available, as used in various
# LPMUD systems, as well as the I3 intermud network.
#
# Briefly, a color token is surrounded by the special symbol %^, which
# acts as a seperator for multiple tokens in a row.  So, an example like
#
# A %^RED%^red apple%^RESET%^ and a %^BOLD%^BLUE%^blue ball%^RESET%^.
#
# Would result in "red apple" and "blue ball" being colored, and
# "blue ball" would also be in bold.
#
# Some terminals will amke that actual bold, others will make it a
# brighter blue color.
#
# The replacement is dependant on the terminal type passed in, which
# defaults to ANSI, but can be "unknown" to strip colors, or
# "i3" or "imc2" for the intermud networks, or "mxp" for that.
#
# By popular demand, I've also added support for ROM style color codes,
# and also IMC2, and Smaug, since they are parsed in the same way.
# ------------------------------------------------------------------------------

"""
Support for color and formatting for various terminals or
terminal-like systems
"""

from __future__ import annotations

import logging
import re
from typing import *
from typing import TYPE_CHECKING, overload

logger = logging.getLogger(__name__)


from rom24 import settings
from rom24.miniboa.colors import TERMINAL_TYPES, COLOR_MAP, active_codes, stock_text

_TTYPE_MAP = {"tinyfugue": "ansi"}

_PARA_BREAK = re.compile(r"(\n\s*\n)", re.MULTILINE)

if TYPE_CHECKING:
    from typing import TypeVar

    _T = TypeVar("_T")


def word_wrap(text: str, columns: int = 80, indent: int = 4, padding: int = 2) -> list[str]:
    """
    Given a block of text, breaks into a list of lines wrapped to
    length.
    """
    paragraphs = _PARA_BREAK.split(text)
    lines: list[str] = []
    columns -= padding
    for para in paragraphs:
        if para.isspace():
            continue
        line = " " * indent
        linelen = len(line)
        words = para.split()
        for word in words:
            bareword = color_convert(word, "pyom", None)
            if (linelen + 1 + len(bareword)) > columns:
                lines.append(line)
                line = " " * padding
                linelen = len(line)
                line += word
                linelen += len(bareword)
            else:
                line += " " + word
                linelen += len(bareword) + 1
        if not line.isspace():
            lines.append(line)
    return lines


class Xlator(dict[str, tuple[str, ...]]):
    """All-in-one multiple-string-substitution class"""

    # The output terminal's index in TERMINAL_TYPES (xlat sets it).
    otype: int

    def _make_regex(self) -> re.Pattern[str]:
        """Build re object based on the keys of the current dictionary"""
        # x = lambda s: '(?<!' + re.escape(s[0]) + ')' + re.escape(s)
        return re.compile("|".join(map(re.escape, self.keys())))

    def __call__(self, match: re.Match[str]) -> str:
        """Handler invoked for each regex match"""
        return self[match.group(0)][self.otype]

    def xlat(self, text: str, otype: int) -> str:
        """Translate text, returns the modified text."""
        self.otype = otype
        return self._make_regex().sub(self, text)


if TYPE_CHECKING:

    @overload
    def color_convert(
        text: str, input_type: str | None = ..., output_type: str | None = ..., *, codes: bool | None = ...
    ) -> str: ...
    @overload
    def color_convert(
        text: None = ..., input_type: str | None = ..., output_type: str | None = ..., *, codes: bool | None = ...
    ) -> None: ...


def color_convert(
    text: str | None = None,
    input_type: str | None = "pyom",
    output_type: str | None = "ansi",
    *,
    codes: bool | None = None,
) -> str | None:
    """
    Given a chunk of text, replace color tokens of the specified input type
    with the appropriate color codes for the given output terminal type.

    ``codes`` says whether pyom colour codes are read: None (the default)
    follows settings.COLOR_CODES; True or False overrides it (the area
    audit reads help text both ways).
    """
    if not output_type:
        output_type = "ansi"
    if not input_type:
        input_type = "rom"
    if text is None or len(text) < 1:
        return text
    if input_type is None or input_type == "unknown" or input_type not in COLOR_MAP:
        return text
    if input_type == "pyom" and not (settings.COLOR_CODES if codes is None else codes):
        # Stock text: no colour codes, only the port's "[[" and "]]"
        # escapes (colors.stock_text; settings.COLOR_CODES).
        return stock_text(text)
    if output_type is not None and output_type not in TERMINAL_TYPES:
        output_type = None

    if input_type == "i3":
        words = text.split("%^")
        for word in words:
            if word == "":
                continue
            if word not in COLOR_MAP[input_type]:
                continue
            i = words.index(word)
            if output_type is None:
                words[i] = ""
            else:
                o = TERMINAL_TYPES.index(output_type)
                words[i] = COLOR_MAP[input_type][word][o]
        return "".join(words)
    else:
        if output_type is None:
            output_type = "unknown"
        o = TERMINAL_TYPES.index(output_type)
        # pyom: only the codes no text may abuse (colors.active_codes;
        # a line break, a cursor move, a clear or the bell prints as written).
        xl = Xlator(active_codes() if input_type == "pyom" else COLOR_MAP[input_type])
        return xl.xlat(text, o)

        # for k in COLOR_MAP[input_type].keys():
        #     if output_type is None:
        #         text = text.replace(k, '')
        #     else:
        #         o = TERMINAL_TYPES.index(output_type)
        #         v = COLOR_MAP[input_type][k][o]
        #         if k != v and v not in COLOR_MAP[input_type]:
        #             text = text.replace(k, v)
        # return text


def escape(text: str, input_type: str = "pyom") -> str:
    """
    Escape all the color tokens in the given text chunk, so they
    can be safely printed through the color parser
    """
    if text is None or text == "":
        return text
    if input_type == "i3":
        text = text.replace("%^", "%%^^")
    elif input_type == "pyom":
        text = text.replace("[", "[[")
        text = text.replace("]", "]]")
    elif input_type == "rom":
        text = text.replace("{", "{{")
        text = text.replace("}", "}}")
    elif input_type == "smaug":
        text = text.replace("&", "&&")
        text = text.replace("^", "^^")
        text = text.replace("}", "}}")
    elif input_type == "imc2":
        text = text.replace("~", "~~")
        text = text.replace("^", "^^")
        text = text.replace("`", "``")
    return text


if TYPE_CHECKING:

    @overload
    def as_typed(text: str) -> str: ...
    @overload
    def as_typed(text: _T) -> _T: ...


def as_typed(text: object) -> object:
    """Text from a player (or any data) to put in port text, so that it
    prints as written. The port writes its own literal brackets as "[["
    and "]]", and the colour pass reads those escapes even with colour
    codes off (settings.COLOR_CODES). Stock has no escapes, so with colour
    codes off the data's brackets are doubled here and the pass gives them
    back as typed. With colour codes on, the text is left as it is, so a
    player's colour codes work."""
    if settings.COLOR_CODES or not isinstance(text, str):
        return text
    return escape(text, "pyom")


def remap_ttype(ttype: str) -> str:
    """
    Remap known terminal types for mud clients and other common terminals
    into one of the supported color mappings, even though we may lose
    information (that we don't use).

    :param ttype:
    :return:
    """
    if ttype in _TTYPE_MAP:
        return _TTYPE_MAP[ttype]
    return ttype
