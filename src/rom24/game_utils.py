from __future__ import annotations

__author__ = "syn"

import os
import re
import collections
import functools
import inspect
import logging
from typing import *
from typing import TYPE_CHECKING, ParamSpec

logger = logging.getLogger(__name__)

from rom24 import settings
from rom24 import merc
from rom24 import instance
from rom24 import stock_rng
from rom24 import rng_trace
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from collections.abc import Callable, Mapping
    from typing import Protocol

    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.world_classes import ExtraDescrData

    class _FlagSets(Protocol):
        """The named-flag sets item_flags_from_bits fills (handler_item
        builds one as a types.SimpleNamespace)."""

        attributes: set[str]
        restrictions: set[str]
        weapon: set[str]
        slots: set[str]

    # argument_parser's result: (type, "number" or "count", which one, the
    # target: a vnum, an instance id, a word or a set of words).
    type _ParsedArgument = tuple[str | None, str | None, int | str | None, int | str | set[str] | None]
    # What object_search and the find_* helpers read: a type, which one (a
    # number) and the target. argument_parser can give a type of None and
    # "which one" as digits in a string; nothing joins the two today.
    type _TargetPackage = tuple[str, str | None, int, int | str | set[str]]


# def find_instance_file(
#     instance_id: int = None, from_char_dir: str = None, from_world: bool = False
# ):
#     if not instance_id:
#         return None
#     if from_char_dir:
#         pathname = os.path.join(
#             settings.PLAYER_DIR,
#             from_char_dir[0].capitalize(),
#             from_char_dir.capitalize(),
#         )
#         for start, directories, file in os.walk(pathname):
#             if str(instance_id) in file:
#                 return os.path.join(start, directories, file)
#         return None
#     if from_world:
#         pass


def read_forward(pstr: str, jump: int = 1) -> str:
    return pstr[jump:]


def read_letter(pstr: str) -> tuple[str, str]:
    pstr = pstr.lstrip()
    return pstr[1:], pstr[:1]


def old_read_word(pstr: str | None, lower: bool = True) -> tuple[str, str]:
    if not pstr:
        return "", ""
    pstr = pstr.lstrip()
    locate = len(pstr)
    unmatch = False
    if locate == 0:
        return "", ""
    if pstr[0] == "'":
        locate = pstr.find("'", 1) + 1
        if locate == 0:
            locate = len(pstr)
            unmatch = True
    elif pstr[0] == '"':
        locate = pstr.find('"', 1) + 1
        if locate == 0:
            locate = len(pstr)
            unmatch = True
    else:
        for i, c in enumerate(pstr):
            if c.isspace():
                locate = i
                break

    word = pstr[:locate]
    strip = len(word)
    if not word:
        return pstr, word
    if word[0] in ['"', "'"]:
        word = word[1:]
        if not unmatch:
            word = word[:-1]
    if lower:
        word = word.lower()

    return pstr.lstrip()[strip:], word.strip()


def read_word(pstr: str | None, to_lower: bool = True) -> tuple[str, str]:
    """Split the first word off `pstr` and return (remainder, word).

    Like stock one_argument: only the returned word is lowercased (when
    `to_lower` is set), and the spaces after the word are skipped. The
    remainder otherwise keeps its case and text.
    """
    if not pstr:
        return "", ""

    def _cased(word: str) -> str:
        return word.lower() if to_lower else word

    start = None
    end = None
    i = -1
    for c in pstr:
        i += 1
        if c == "'" and start is None:
            start = i + 1
            quote = pstr.find("'", i + 1)
            if quote > -1:
                end = quote
            else:
                end = len(pstr)
            return pstr[end + 1 :].lstrip(), _cased(pstr[start:end])
        elif c == '"' and start is None:
            start = i + 1
            quote = pstr.find('"', i + 1)
            if quote > -1:
                end = quote
            else:
                end = len(pstr)
            return pstr[end + 1 :].lstrip(), _cased(pstr[start:end])
        elif c.isspace():
            if start is not None:
                end = i
                break
        else:
            if start is None:
                start = i

    if start is None:
        # Stock one_argument: skip leading spaces, then find nothing left.
        # A whitespace-only `pstr` never reaches a non-space character, so
        # `start` stays None; both the word and the remainder are empty
        # (not `pstr[0:len(pstr)]`, which `pstr[None:end]` would slice to).
        return "", ""

    if not end:
        end = len(pstr)
    return pstr[end:].lstrip(), _cased(pstr[start:end])


def read_int(pstr: str | None) -> tuple[str, int] | tuple[None, None]:
    if not pstr:
        return None, None
    pstr = pstr.lstrip()
    number = ""
    negative = False
    for c in pstr:
        if c == "-":
            negative = True
        elif c.isdigit():
            number += c
        else:
            break

    pstr = pstr.lstrip()
    if not negative:
        pstr = pstr[len(number) :]
        return pstr, int(number)
    else:
        pstr = pstr[len(number) + 1 :]
        number = int(number) * -1
        return pstr, number


def read_string(pstr: str | None) -> tuple[str, str] | tuple[None, None]:
    if not pstr:
        return None, None
    end = pstr.find("~")
    word = pstr[0:end]
    pstr = pstr[end + 1 :]
    return pstr, word.strip()


def read_flags(pstr: str | None) -> tuple[str, int] | tuple[None, None]:
    if not pstr:
        return None, None
    pstr, w = read_word(pstr, False)
    if w == "0" or w == 0:
        return pstr, 0
    if w.isdigit():
        return pstr, int(w)
    flags = 0

    for c in w:
        flag = 0
        if "A" <= c <= "Z":
            flag = merc.A
            while c != "A":
                flag *= 2
                c = chr(ord(c) - 1)

        elif "a" <= c <= "z":
            flag = merc.aa
            while c != "a":
                flag *= 2
                c = chr(ord(c) - 1)

        flags += flag
    return pstr, flags


def read_equipment_flags(item: Items, pstr: str | None) -> tuple[str, set[str]] | tuple[None, None]:
    ret_set = {""}
    if not pstr:
        return None, None
    pstr, w = read_word(pstr, False)
    if w == "0" or w == 0:
        return pstr, ret_set
    if w.isdigit():
        return pstr, ret_set

    for l in w:
        if l.isupper():
            ret_set.add(merc.rom_wear_flag_map[l])
        else:
            l.upper()
            ret_set.add(merc.rom_wear_flag_map[l])

    x = [item.equips_to[str(location)] for location in ret_set if location]

    return pstr, ret_set


def item_bitvector_flag_str(bits: int, in_type: str = "extra flags") -> str | None:
    if not bits or not in_type:
        return None
    if bits == 0:
        return None
    if "wear flags" in in_type:
        if bits & merc.ITEM_TAKE:
            return "take"
        elif bits & merc.ITEM_WEAR_FINGER:
            return "left_finger, right_finger"
        elif bits & merc.ITEM_WEAR_NECK:
            return "neck, collar"
        elif bits & merc.ITEM_WEAR_BODY:
            return "body"
        elif bits & merc.ITEM_WEAR_HEAD:
            return "head"
        elif bits & merc.ITEM_WEAR_LEGS:
            return "legs"
        elif bits & merc.ITEM_WEAR_FEET:
            return "feet"
        elif bits & merc.ITEM_WEAR_HANDS:
            return "hands"
        elif bits & merc.ITEM_WEAR_ARMS:
            return "arms"
        elif bits & merc.ITEM_WEAR_SHIELD:
            return "off_hand"
        elif bits & merc.ITEM_WEAR_ABOUT:
            return "about_body"
        elif bits & merc.ITEM_WEAR_WAIST:
            return "waist"
        elif bits & merc.ITEM_WEAR_WRIST:
            return "left_wrist, right_wrist"
        elif bits & merc.ITEM_WIELD:
            return "main_hand"
        elif bits & merc.ITEM_HOLD:
            return "held"
        elif bits & merc.ITEM_NO_SAC:
            return "no_sac"
        elif bits & merc.ITEM_WEAR_FLOAT:
            return "float"
        else:
            return None
    if "extra flags" in in_type:
        if bits & merc.ITEM_GLOW:
            return "glow"
        elif bits & merc.ITEM_HUM:
            return "hum"
        elif bits & merc.ITEM_DARK:
            return "dark"
        elif bits & merc.ITEM_LOCK:
            return "lock"
        elif bits & merc.ITEM_EVIL:
            return "evil"
        elif bits & merc.ITEM_INVIS:
            return "invis"
        elif bits & merc.ITEM_MAGIC:
            return "magic"
        elif bits & merc.ITEM_NODROP:
            return "no_drop"
        elif bits & merc.ITEM_BLESS:
            return "bless"
        elif bits & merc.ITEM_ANTI_GOOD:
            return "anti_good"
        elif bits & merc.ITEM_ANTI_EVIL:
            return "anti_evil"
        elif bits & merc.ITEM_ANTI_NEUTRAL:
            return "anti_neutral"
        elif bits & merc.ITEM_NOREMOVE:
            return "no_remove"
        elif bits & merc.ITEM_INVENTORY:
            return "inventory"
        elif bits & merc.ITEM_NOPURGE:
            return "no_purge"
        elif bits & merc.ITEM_ROT_DEATH:
            return "rot_death"
        elif bits & merc.ITEM_VIS_DEATH:
            return "vis_death"
        elif bits & merc.ITEM_NONMETAL:
            return "non_metal"
        elif bits & merc.ITEM_NOLOCATE:
            return "no_locate"
        elif bits & merc.ITEM_MELT_DROP:
            return "melt_drop"
        elif bits & merc.ITEM_HAD_TIMER:
            return "had_timer"
        elif bits & merc.ITEM_SELL_EXTRACT:
            return "sell_extract"
        elif bits & merc.ITEM_BURN_PROOF:
            return "burn_proof"
        elif bits & merc.ITEM_NOUNCURSE:
            return "no_uncurse"
        else:
            return None
    if "weapon flags" in in_type:
        if bits & merc.WEAPON_FLAMING:
            return "flaming"
        elif bits & merc.WEAPON_FROST:
            return "frost"
        elif bits & merc.WEAPON_VAMPIRIC:
            return "vampiric"
        elif bits & merc.WEAPON_SHARP:
            return "sharp"
        elif bits & merc.WEAPON_VORPAL:
            return "vorpal"
        elif bits & merc.WEAPON_TWO_HANDS:
            return "two_handed"
        elif bits & merc.WEAPON_SHOCKING:
            return "shocking"
        elif bits & merc.WEAPON_POISON:
            return "poison"
        else:
            return None


def item_flags_from_bits(bits: int, out_data: _FlagSets, in_type: str = "wear flags") -> None:
    if not out_data or not bits or not in_type:
        return None
    if bits == 0:
        return None
    if "wear flags" in in_type:
        if bits & merc.ITEM_TAKE:
            out_data.attributes.update({"take"})
        if bits & merc.ITEM_WEAR_FINGER:
            out_data.slots.update({"left_finger", "right_finger"})
        if bits & merc.ITEM_WEAR_NECK:
            out_data.slots.update({"neck", "collar"})
        if bits & merc.ITEM_WEAR_BODY:
            out_data.slots.update({"body"})
        if bits & merc.ITEM_WEAR_HEAD:
            out_data.slots.update({"head"})
        if bits & merc.ITEM_WEAR_LEGS:
            out_data.slots.update({"legs"})
        if bits & merc.ITEM_WEAR_FEET:
            out_data.slots.update({"feet"})
        if bits & merc.ITEM_WEAR_HANDS:
            out_data.slots.update({"hands"})
        if bits & merc.ITEM_WEAR_ARMS:
            out_data.slots.update({"arms"})
        if bits & merc.ITEM_WEAR_SHIELD:
            out_data.slots.update({"off_hand"})
        if bits & merc.ITEM_WEAR_ABOUT:
            out_data.slots.update({"about_body"})
        if bits & merc.ITEM_WEAR_WAIST:
            out_data.slots.update({"waist"})
        if bits & merc.ITEM_WEAR_WRIST:
            out_data.slots.update({"left_wrist", "right_wrist"})
        if bits & merc.ITEM_WIELD:
            out_data.slots.update({"main_hand"})
        if bits & merc.ITEM_HOLD:
            out_data.slots.update({"held"})
        if bits & merc.ITEM_NO_SAC:
            out_data.restrictions.update({"no_sac"})
        if bits & merc.ITEM_WEAR_FLOAT:
            out_data.slots.update({"float"})
    if "extra flags" in in_type:
        if bits & merc.ITEM_GLOW:
            out_data.attributes.update({"glow"})
        if bits & merc.ITEM_HUM:
            out_data.attributes.update({"hum"})
        if bits & merc.ITEM_DARK:
            out_data.attributes.update({"dark"})
        if bits & merc.ITEM_LOCK:
            out_data.attributes.update({"lock"})
        if bits & merc.ITEM_EVIL:
            out_data.attributes.update({"evil"})
        if bits & merc.ITEM_INVIS:
            out_data.attributes.update({"invis"})
        if bits & merc.ITEM_MAGIC:
            out_data.attributes.update({"magic"})
        if bits & merc.ITEM_NODROP:
            out_data.restrictions.update({"no_drop"})
        if bits & merc.ITEM_BLESS:
            out_data.attributes.update({"bless"})
        if bits & merc.ITEM_ANTI_GOOD:
            out_data.restrictions.update({"anti_good"})
        if bits & merc.ITEM_ANTI_EVIL:
            out_data.restrictions.update({"anti_evil"})
        if bits & merc.ITEM_ANTI_NEUTRAL:
            out_data.restrictions.update({"anti_neutral"})
        if bits & merc.ITEM_NOREMOVE:
            out_data.restrictions.update({"no_remove"})
        if bits & merc.ITEM_INVENTORY:
            out_data.attributes.update({"inventory"})
        if bits & merc.ITEM_NOPURGE:
            out_data.restrictions.update({"no_purge"})
        if bits & merc.ITEM_ROT_DEATH:
            out_data.attributes.update({"rot_death"})
        if bits & merc.ITEM_VIS_DEATH:
            out_data.attributes.update({"vis_death"})
        if bits & merc.ITEM_NONMETAL:
            out_data.attributes.update({"non_metal"})
        if bits & merc.ITEM_NOLOCATE:
            out_data.restrictions.update({"no_locate"})
        if bits & merc.ITEM_MELT_DROP:
            out_data.attributes.update({"melt_drop"})
        if bits & merc.ITEM_HAD_TIMER:
            out_data.attributes.update({"had_timer"})
        if bits & merc.ITEM_SELL_EXTRACT:
            out_data.attributes.update({"sell_extract"})
        if bits & merc.ITEM_BURN_PROOF:
            out_data.attributes.update({"burn_proof"})
        if bits & merc.ITEM_NOUNCURSE:
            out_data.restrictions.update({"no_uncurse"})
    if "weapon flags" in in_type:
        if bits & merc.WEAPON_FLAMING:
            out_data.weapon.update({"flaming"})
        if bits & merc.WEAPON_FROST:
            out_data.weapon.update({"frost"})
        if bits & merc.WEAPON_VAMPIRIC:
            out_data.weapon.update({"vampiric"})
        if bits & merc.WEAPON_SHARP:
            out_data.weapon.update({"sharp"})
        if bits & merc.WEAPON_VORPAL:
            out_data.weapon.update({"vorpal"})
        if bits & merc.WEAPON_TWO_HANDS:
            out_data.weapon.update({"two_handed"})
        if bits & merc.WEAPON_SHOCKING:
            out_data.weapon.update({"shocking"})
        if bits & merc.WEAPON_POISON:
            out_data.weapon.update({"poison"})


def find_location(ch: Living, arg: str) -> Room | None:
    # Stock act_wiz.c find_location 761-776. is_number allows a leading
    # sign, and atoi reads it: "+3001" is room 3001, "-1" is no room.
    if is_number(arg):
        vnum = atoi(arg)
        if vnum not in instance.room_templates.keys():
            return None
        else:
            room_instance = instance.instances_by_room[vnum][0]  # ty: ignore[invalid-argument-type] instance.py types instances_by_room with str keys, but its keys are room vnums (ints); Row 9 types instance.py
            return instance.rooms[room_instance]  # ty: ignore[unsound-return] instance.rooms is Dict[str, Any] until Row 9; it holds Room objects
    victim = ch.get_char_world(arg)
    if victim:
        return victim.in_room  # ty: ignore[unsound-return] Living is untyped until Row 9: in_room reads as Unknown
    item = ch.get_item_world(arg)
    if item:
        # Stock obj->in_room: set only for an object lying in a room. A
        # carried or contained object has none. The port's in_room walks up
        # to the holder's room, so read the direct holder instead.
        holder = item.environment
        if holder is not None and holder.is_room:
            return holder  # ty: ignore[unsound-return] Items is untyped until Row 10: environment reads as Unknown
        return None
    return None


def append_file(ch: Living, fp: str, pstr: str) -> None:
    """Stock db.c append_file: nothing for an NPC or an empty string, else
    "[%5d] %s: %s\n" with the room vnum (0 for no room)."""
    if ch.is_npc() or not pstr:
        return
    vnum = ch.in_room.vnum if ch.in_room else 0
    pstr = "[%5d] %s: %s" % (vnum, ch.name, pstr)
    try:
        f = open(fp, "a")
    except OSError as exc:
        # Stock 3265-3269: perror(file) and tell the character.
        logger.error("%s: %s", fp, exc.strerror)
        ch.send("Could not open the file!\n")
        return
    with f:
        f.write(pstr + "\n")


def read_to_eol(pstr: str) -> tuple[str, str]:
    locate = pstr.find("\n")
    if locate == -1:
        locate = len(pstr)
    return pstr[locate + 1 :], pstr[:locate]


def old_is_name(arg: str, name: str) -> bool:
    name, tmp = read_word(name)
    if not arg:
        return False
    while tmp:
        if tmp.lower().startswith(arg):
            return True
        name, tmp = read_word(name)
    return False


def is_name(string: str | None, namelist: str | None) -> bool:
    """Stock handler.c is_name: True when every word of `string` is a
    prefix of some word in `namelist` (case-insensitive; quoted words count
    as one, as one_argument reads them). Stock also returns True as soon as
    the whole of `string` is a prefix of one name ("long sw" matches
    'long sword'). An empty string or name list never matches.
    """
    if not namelist or not string:
        return False
    whole = string.lower()  # stock str_prefix compares case-insensitively
    rest = string
    # we need ALL parts of string to match part of namelist
    while True:
        rest, part = read_word(rest)
        if not part:
            return True
        # check to see if this is part of namelist
        names = namelist
        while True:
            names, name = read_word(names)
            if not name:  # this name was not found
                return False
            if name.startswith(whole):
                return True  # full pattern match
            if name.startswith(part):
                break


def is_exact_name(string: str | None, namelist: str | None) -> bool:
    """Whole-word, case-insensitive match of `string` against the
    space-separated `namelist`. Mirrors stock handler.c is_exact_name, used by
    note.c's is_note_to to match a note's recipient list ("all", "immortal",
    a clan name, or a player name) one token at a time.
    """
    if not string or not namelist:
        return False
    target = string.lower()
    remainder = namelist
    while remainder:
        remainder, word = read_word(remainder)
        if not word:
            return False
        if word == target:
            return True
    return False


def c_div(a: int, b: int) -> int:
    """Integer division that truncates toward zero, like C's `/` operator.

    Python's `//` floors toward negative infinity. C's integer division
    truncates toward zero instead. The two agree whenever a and b share a
    sign (or a is 0), and disagree whenever exactly one of a, b is negative
    and the division is not exact. Stock ROM formulas ported with `//`
    silently diverge from stock C output whenever an operand can go
    negative (e.g. a character's alignment); use this helper there instead.
    """
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b >= 0) else -q


def _macro_arg(arg: int | Callable[[], int]) -> int:
    return arg() if callable(arg) else arg  # ty: ignore[invalid-explicit-return] ty reads callable(arg) as maybe a callable int subclass, whose call gives object; arg is an int or a zero-argument roll


def c_umin(a: int | Callable[[], int], b: int | Callable[[], int]) -> int:
    """Stock UMIN as the macro runs it (merc.h 1801):
    ``((a) < (b) ? (a) : (b))``. The chosen argument is evaluated a second
    time. Pass an argument with a side effect (a roll) as a zero-argument
    callable: it runs once for the test and AGAIN when it is chosen, so
    stock's second draw is the value used (db.c 1315, 1433)."""
    return _macro_arg(a) if _macro_arg(a) < _macro_arg(b) else _macro_arg(b)


def c_umax(a: int | Callable[[], int], b: int | Callable[[], int]) -> int:
    """Stock UMAX as the macro runs it (merc.h 1802):
    ``((a) > (b) ? (a) : (b))``. As c_umin: a callable argument runs again
    when chosen (magic.c 1973, 2004, 2965)."""
    return _macro_arg(a) if _macro_arg(a) > _macro_arg(b) else _macro_arg(b)


# Stock recycle.c buf_size (502-505): the sizes a BUFFER grows through.
BUF_SIZES = (16, 32, 64, 128, 256, 1024, 2048, 4096, 8192, 16384)
BASE_BUF = 1024  # recycle.h 36


def _buf_get_size(val: int) -> int:
    """Stock recycle.c get_size (509-520): the first size >= val, or -1."""
    return next((size for size in BUF_SIZES if size >= val), -1)


def _stock_strlen(text: str) -> int:
    """strlen of text as stock holds it: the colour pass gives back stock's
    characters (the port's "[[" is stock's "["; with settings.COLOR_CODES
    on, a code counts as what it sends), and each line end is stock's
    "\\n\\r", 2 characters."""
    text = terminal.color_convert(text.replace("\n\r", "\n").replace("\r\n", "\n"), "pyom", "ansi")  # ty: ignore[unsound-assignment] miniboa is untyped until Row 13; color_convert gives back a str for a str
    return len(text) + text.count("\n")  # ty: ignore[unsound-return] text is a str (see above)


class Buffer:
    """Stock's BUFFER (recycle.c new_buf 522-543, add_buf 589-627,
    clear_buf 630-634). Stock builds its long lists in one, so a list
    stops at 16384 characters (MAX_BUF, recycle.h 34) where stock's does
    (owner, 2026-11-23; parity wave 6 Task 1b)."""

    size: int
    overflow: bool
    length: int
    _parts: list[str]
    _tail: str

    def __init__(self) -> None:
        self.size = _buf_get_size(BASE_BUF)
        self.overflow = False  # BUFFER_OVERFLOW
        self.length = 0  # stock's strlen of the text
        self._parts = []
        # The end of the text from just after its last character that is
        # not "[", "]", "\r" or "\n". Only these start an escape, a colour
        # code or a line end, so only this end can join the next add's text.
        self._tail = ""

    def add(self, text: str) -> bool:
        """Stock add_buf: keep text only while the whole stays under the
        size (+ 1 for the NUL), growing one size at a time. Past 16384 the
        buffer overflows: bug() names the size it had before this add, and
        this text and every later one are dropped.

        Stock measures the whole text it holds (strlen(buffer->string),
        recycle.c 601). The port's "[[" escape or a line end split across
        two adds is one stock character or one "\\n\\r", so the count is
        taken again over the open end of the text and this add."""
        if self.overflow:
            return False
        tail = self._tail + text
        length = self.length - _stock_strlen(self._tail) + _stock_strlen(tail) + 1
        oldsize = self.size
        while length >= self.size:
            self.size = _buf_get_size(self.size + 1)
            if self.size == -1:
                self.size = oldsize
                self.overflow = True
                logger.error("buffer overflow past size %d", self.size)  # stock bug(), recycle.c 611
                return False
        self.length = length - 1
        self._parts.append(text)
        cut = len(tail)
        while cut and tail[cut - 1] in "[]\r\n":
            cut -= 1
        self._tail = tail[cut:]
        return True

    def clear(self) -> None:
        """Stock clear_buf: empty, and BUFFER_SAFE again; the size stays."""
        self._parts = []
        self._tail = ""
        self.length = 0
        self.overflow = False

    @property
    def string(self) -> str:
        """Stock buf_string."""
        return "".join(self._parts)


# The seven RNG functions (db.c 2938-3098) are wrapped by ``_traced``.
# Each one runs its body and, only while the harness's RNG trace is on
# (rom24.rng_trace, PYROM_RNG_TRACE), writes the outer draw's trace line.
# With the trace off, a draw costs one attribute check and one extra call
# (the wrapper's call to the body). The bodies call the public names
# (number_mm, number_range, number_bits), as stock's do, so a draw made
# inside another RNG function counts into the outer line's n, and a test
# that pins a public name pins the functions that draw through it too.

_P = ParamSpec("_P")


def _trace_fields(
    names: tuple[str, ...], args: tuple[object, ...], kwargs: Mapping[str, object]
) -> tuple[int | str, int | str]:
    """The trace line's a and b: the body's arguments in the body's own
    parameter order, given by position or by name, and "-" for each one the
    body lacks. rng_trace.leave reads them only for a draw that returned,
    and each body raises TypeError on an argument that is not an int, so a
    written field is always an int. Never raises: it runs in the wrapper's
    finally, also when the call itself was bad."""
    values = [*args[: len(names)], *(kwargs.get(name, "-") for name in names[len(args) :])]
    fields: list[int | str] = [value if isinstance(value, int) else "-" for value in values]
    fields += ["-", "-"]
    return fields[0], fields[1]


def _traced(op: str) -> Callable[[Callable[_P, int]], Callable[_P, int]]:
    """Wrap an RNG body. ``op`` is the trace op name. The body's arguments
    (none, one or two) are the line's a and b ("-" for each one the body
    lacks). The wrapper takes the body's own parameters, so a keyword call
    (``dice(number=2, size=4)``) works as it does on the body; the off path
    stays one check and one call."""

    def decorate(body: Callable[_P, int]) -> Callable[_P, int]:
        names = tuple(inspect.signature(body).parameters)

        def wrapper(*args: _P.args, **kwargs: _P.kwargs) -> int:
            if rng_trace.out is None:
                return body(*args, **kwargs)
            outer = rng_trace.enter()
            result = None
            try:
                result = body(*args, **kwargs)
            finally:
                a, b = _trace_fields(names, args, kwargs)
                rng_trace.leave(outer, op, a, b, result)
            return result

        return functools.update_wrapper(wrapper, body)

    return decorate


@_traced("mm")
def number_mm() -> int:
    """Stock db.c number_mm (3053-3077): `return random() >> 6;`, glibc's
    random() (OLD_RAND is not defined). Every stock roll draws through
    here. stock_rng.calls counts the calls, like the harness patch's
    rng_calls (the rngstat command reports it)."""
    stock_rng.calls += 1
    return stock_rng.random() >> 6


def _not_ints(name: str, *values: object) -> TypeError:
    """The error for a helper given an argument that is not an int.

    Stock's helpers take C ints. Python's random.randint raised TypeError
    on a float bound, so a float that reached a roll was reported
    (boundary) instead of rolling quietly. The helpers keep that: they
    raise before any draw. A bool is an int here, as C's bool is."""
    return TypeError("%s arguments must be int: %r" % (name, values))


@_traced("range")
def number_range(a: int, b: int) -> int:
    """Stock db.c number_range (2954-2971): uniform over [a, b] inclusive.

    - ``a == 0 and b == 0`` returns 0, and ``b <= a`` returns ``a``, with
      no draw at all. A reversed range never raises.
    - Otherwise it masks number_mm() with the smallest power of two that
      covers the range, and draws again until the value fits.
    - A bound that is not an int raises TypeError, before any draw.
    """
    if not (isinstance(a, int) and isinstance(b, int)):
        raise _not_ints("number_range", a, b)
    if a == 0 and b == 0:
        return 0
    to = b - a + 1
    if to <= 1:
        return a
    power = 2
    while power < to:
        power <<= 1
    while True:
        number = number_mm() & (power - 1)
        if number < to:
            return a + number


@_traced("percent")
def number_percent() -> int:
    """Stock db.c number_percent (2979-2986): 1..100. It draws exactly as
    number_range(1, 100) does."""
    while True:
        percent = number_mm() & 127
        if percent <= 99:
            return 1 + percent


@_traced("door")
def number_door() -> int:
    """Stock db.c number_door (2994-3001): a door, 0..5. It draws exactly
    as number_range(0, 5) does."""
    while True:
        door = number_mm() & 7
        if door <= 5:
            return door


@_traced("bits")
def number_bits(width: int) -> int:
    """Stock db.c number_bits (3004-3007): the low `width` bits of one
    number_mm(). number_bits(0) still draws, and is always 0."""
    if not isinstance(width, int):
        raise _not_ints("number_bits", width)
    return number_mm() & ((1 << width) - 1)


@_traced("dice")
def dice(number: int, size: int) -> int:
    """Stock db.c dice (3083-3098): size 0 is always 0, size 1 is always
    `number`, with no draw either way. Otherwise `number` rolls of
    number_range(1, size); zero dice draw nothing."""
    if not (isinstance(number, int) and isinstance(size, int)):
        raise _not_ints("dice", number, size)
    if size == 0:
        return 0
    if size == 1:
        return number
    total = 0
    for _ in range(number):
        total += number_range(1, size)
    return total


@_traced("fuzzy")
def number_fuzzy(number: int) -> int:
    """Stock db.c number_fuzzy (2938-2947): number_bits(2) is 0 -> one
    less, 3 -> one more, else unchanged; never below 1."""
    if not isinstance(number, int):
        raise _not_ints("number_fuzzy", number)
    bits = number_bits(2)
    if bits == 0:
        number -= 1
    elif bits == 3:
        number += 1
    return max(1, number)


def number_argument(argument: str | None) -> tuple[int, str]:
    """Stock interp.c number_argument (663-683): "14.foo" gives 14 and
    "foo". The text before the first dot is read with atoi, so "all.x" is
    0, "-1.x" is -1 and ".x" is 0; no dot gives 1 and the whole argument."""
    if not argument:
        return 1, ""
    dot = argument.find(".")
    if dot == -1:
        return 1, argument
    return atoi(argument[:dot]), argument[dot + 1 :]


# * Pick off a "N*item" multiplier (used by buy), per stock mult_argument.
def mult_argument(argument: str | None) -> tuple[int, str]:
    """Stock interp.c mult_argument (687-709): "5*torch" gives 5 and
    "torch", with atoi on the text before the first "*" ("+5" is 5, "x"
    is 0); no "*" gives 1 and the whole argument."""
    if not argument:
        return 1, ""
    star = argument.find("*")
    if star == -1:
        return 1, argument
    return atoi(argument[:star]), argument[star + 1 :]


# * Simple linear interpolation.
def interpolate(level: int, value_00: int, value_32: int) -> int:
    # value_32 - value_00 is negative at nearly every call site (e.g. thac0
    # improves toward 0 and below as level rises, AC improves toward
    # negative), so level * (value_32 - value_00) is usually negative.
    # Stock's `/` truncates toward zero; c_div matches that instead of
    # Python's floor `//`.
    return value_00 + c_div(level * (value_32 - value_00), 32)


def mass_replace(pstr: str, pdict: dict[str, str]) -> str:
    for k, v in pdict.items():
        if v:
            pstr = pstr.replace(k, v)
    return pstr


def set_title(ch: Pc, title: str) -> None:
    if ch.is_npc():
        return
    # Stock set_title() does the leading-space logic below. The port moved
    # that logic into Pc.title's setter, so this just delegates to it; doing
    # the space-prefixing here too would double it (one leading space from
    # each layer).
    ch.title = title


last_pc_id: int = 0


def get_pc_id() -> int:
    """Stock recycle.c get_pc_id: the current time, or one more than the
    last id when the clock has not passed it, so no two player characters
    share an id (do_quit's duplicate check matches on it)."""
    global last_pc_id
    val = last_pc_id + 1 if merc.current_time <= last_pc_id else merc.current_time
    last_pc_id = val
    return val


last_mob_id: int = 0


def get_mob_id() -> int:
    """Stock recycle.c get_mob_id: ++last_mob_id, a plain counter."""
    global last_mob_id
    last_mob_id += 1
    return last_mob_id


# * Get an extra description from a list.
def get_extra_descr(name: str, edlist: list[ExtraDescrData] | None) -> str | None:
    # Stock db.c get_extra_descr (2052-2060) matches with is_name: each word
    # of `name` must prefix a keyword. A substring test matched "laq" to
    # "plaque", and an empty name matched every keyword.
    if not edlist:
        return None
    for ed in edlist:
        if is_name(name, ed.keyword):
            return ed.description
    return None


def is_number(arg: str | None) -> bool:
    """Stock interp.c is_number (640-656): an optional leading + or -, then
    one or more digits only."""
    if not arg:
        return False
    if arg[0] in "+-":
        arg = arg[1:]
    return all(c in "0123456789" for c in arg)


def atoi(arg: str | None) -> int:
    """C atoi: skip leading white space, read an optional sign and then the
    digits up to the first non-digit. No digits reads as 0. Only C's
    isspace and isdigit count (ASCII): "\u0663" (Arabic-Indic three) is 0."""
    match = re.match(r"[ \t\n\r\f\v]*([+-]?[0-9]+)", arg or "")
    return int(match.group(1)) if match else 0


def smash_tilde(text: str) -> str:
    """Stock db.c smash_tilde (3116-3125): every '~' becomes '-'."""
    return text.replace("~", "-")


# Stock merc.h LOWER and UPPER (1804-1805) change only 'A'-'Z' and 'a'-'z'.
_ASCII_LOWER = str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz")
_ASCII_UPPER = str.maketrans("abcdefghijklmnopqrstuvwxyz", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")


def capitalize(text: str) -> str:
    """Stock db.c capitalize (3241-3251): every character through LOWER,
    then the first through UPPER. Both change ASCII letters only, so a
    letter outside ASCII keeps its case. (str.capitalize changes those
    too, and makes "ß" into "Ss".)"""
    lowered = text.translate(_ASCII_LOWER)
    return lowered[:1].translate(_ASCII_UPPER) + lowered[1:]


# argument_parser, object_search and the find_* helpers are dead legacy
# code: nothing calls them. ty finds real faults in them (object_search's
# default target_package is None; instance.py types its int-keyed dicts
# with str keys; find_item looks up instance.items[None]). Their
# suppressions say "dead code". The wave-7 backlog ("Found in wave 7") has
# the fix: delete them.
def argument_parser(arg_string: str | None) -> _ParsedArgument | None:
    if not arg_string:
        return None

    atype = None
    num_or_count = None
    arg_num = 1

    if arg_string == "":
        return None, None, None, None

    arg_string = arg_string.lstrip()
    if "#" in arg_string:
        if arg_string[0] == "#":
            atype = "instance_id"
            target = arg_string.replace("#", "")
            return atype, num_or_count, arg_num, int(target)
        else:
            return None  # Funky id request

    elif "." in arg_string or "*" in arg_string:
        if "*" in arg_string:
            sep = arg_string.find("*")
            num_or_count = "count"
        else:
            sep = arg_string.find(".")
            num_or_count = "number"
        arg_num = arg_string[:sep]
        target = arg_string[sep + 1 :]
        if '"' in target or "'" in target:
            if num_or_count == "number":
                atype = "number_compound"
            else:
                atype = "count_compound"
            compound_set: set[str] = set({})
            if '"' in target:
                target = target.replace('"', "")
            else:
                target = target.replace("'", "")
            compound, word = read_word(target, True)
            compound_set |= {word}
            while len(compound) > 0:
                compound, word = read_word(compound)
                compound_set |= {word}
            return atype, num_or_count, arg_num, compound_set
        elif " " in target and re.match("^[a-zA-Z ]*$", target):
            if num_or_count == "number":
                atype = "number_compound"
            else:
                atype = "count_compound"
            compound_set: set[str] = set({})
            compound, word = read_word(target, True)
            compound_set |= {word}
            while len(compound) > 0:
                compound, word = read_word(compound)
                compound_set |= {word}
            return atype, num_or_count, arg_num, compound_set
        if not arg_num.isdigit():
            arg_num = 1
        if target.isdigit():
            if num_or_count == "number":
                atype = "number_vnum"
            else:
                atype = "count_vnum"
            return atype, num_or_count, arg_num, int(target)
        elif target.isalpha():
            if num_or_count == "number":
                atype = "number_word"
            else:
                atype = "count_word"
            return atype, num_or_count, arg_num, target
        else:
            return None, None, None, None

    elif arg_string.isdigit():
        atype = "vnum"
        return atype, None, arg_num, int(arg_string)

    elif arg_string.isalpha():
        atype = "word"
        return atype, None, arg_num, arg_string

    elif re.match("^[a-zA-Z ]*$", arg_string):
        compound_set: set[str] = set({})
        compound, word = read_word(arg_string, True)
        compound_set |= {word}
        while len(compound) > 0:
            compound, word = read_word(compound)
            compound_set |= {word}
        atype = "compound"
        return atype, num_or_count, arg_num, compound_set

    elif not arg_string.isalnum():
        return None, None, None, None

    else:
        return None, None, None, None


def object_search(
    ch: Living, template: bool = False, obj_type: str | None = None, target_package: _TargetPackage | None = None
) -> Living | Items | Room | None:
    if not obj_type:
        try:
            return find_character(ch, template, target_package)
        except:
            try:
                return find_item(ch, template, target_package)
            except:
                try:
                    return find_room(ch, template, target_package)
                except:
                    return None

    if "character" in obj_type:
        return find_character(ch, template, target_package)
    elif "room" in obj_type:
        return find_room(ch, template, target_package)
    elif "item" in obj_type:
        return find_item(ch, template, target_package)


def find_character(ch: Living, template: bool, target_package: _TargetPackage | None) -> Living | None:
    atype, num_or_count, arg_num, target = target_package  # ty: ignore[not-iterable] dead code: object_search's default target_package is None, and unpacking it raises TypeError
    if ch.in_room:
        room_inventory_list = [
            npc_id
            for npc_id in ch.in_room.people[:]
            if instance.characters[npc_id].vnum == target
        ]
        if room_inventory_list:
            try:
                return instance.characters[room_inventory_list[arg_num - 1]]  # ty: ignore[unsound-return] dead code: instance.characters is Dict[str, Any] until Row 9
            except:
                room_inventory_list = None
        else:
            npc_id = instance.instances_by_npc[target][arg_num - 1]  # ty: ignore[invalid-argument-type] dead code: instance.py types instances_by_npc with str keys, but its keys are vnums
            if npc_id:
                return instance.characters[npc_id]  # ty: ignore[unsound-return] dead code: instance.characters is Dict[str, Any] until Row 9


def find_room(ch: Living, template: bool, target_package: _TargetPackage | None) -> Room | None:
    atype, num_or_count, arg_num, target = target_package  # ty: ignore[not-iterable] dead code: object_search's default target_package is None, and unpacking it raises TypeError
    if isinstance(target, int):
        try:
            room_id = instance.instances_by_room[target][arg_num - 1]  # ty: ignore[invalid-argument-type] dead code: instance.py types instances_by_room with str keys, but its keys are vnums
            return instance.rooms[room_id]  # ty: ignore[unsound-return] dead code: instance.rooms is Dict[str, Any] until Row 9
        except:
            pass
        try:
            return instance.rooms[target]  # ty: ignore[invalid-argument-type, unsound-return] dead code: instance.rooms is Dict[str, Any] until Row 9, but its keys are ids (ints)
        except:
            return None


def find_item(ch: Living, template: bool, target_package: _TargetPackage | None) -> Items | None:
    # TODO change instance dicts to ordered dicts to support searches with predictable results.
    atype, num_or_count, arg_num, target = target_package  # ty: ignore[not-iterable] dead code: object_search's default target_package is None, and unpacking it raises TypeError

    combined_inventory = ch.inventory + ch.in_room.items

    if "vnum" in atype:
        if combined_inventory:
            final_item = [
                instance.items[item_id]
                for item_id in combined_inventory
                if instance.items[item_id].vnum == target
            ][arg_num - 1]
            if final_item:
                return final_item  # ty: ignore[unsound-return] dead code: instance.items holds Any until Row 9
        elif ch.is_immortal():
            item_id = instance.instances_by_item[target][arg_num - 1]  # ty: ignore[invalid-argument-type] dead code: instance.py types instances_by_item with str keys, but its keys are vnums
            return instance.items.get(item_id, None)  # ty: ignore[unsound-return] dead code: instance.items holds Any until Row 9
        else:
            return None
    elif "instance" in atype:
        return instance.items.get(target, None)  # ty: ignore[unsound-return] dead code: instance.items holds Any until Row 9
    elif "number" in atype:
        pass
    else:
        if "vnum" in atype:
            if ch.is_immortal():
                try:
                    # temp
                    return instance.items[None]  # ty: ignore[invalid-argument-type, unsound-return] dead code: the 'temp' key None is never in instance.items; the KeyError gives None below
                except:
                    return None


def to_integer(s: str) -> int:
    try:
        return int(s)
    except ValueError:
        return int(float(s))
