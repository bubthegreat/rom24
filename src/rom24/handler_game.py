from __future__ import annotations

__author__ = "syn"

import copy
import enum
import logging
import re
from typing import TYPE_CHECKING, Any, Self, cast, override

logger = logging.getLogger(__name__)

from rom24 import handler_ch
from rom24 import handler_item
from rom24 import living
from rom24 import game_utils
from rom24 import flags
from rom24 import merc
from rom24 import state_checks
from rom24 import instance
from rom24.miniboa import terminal
from rom24.flags import WizFlag

if TYPE_CHECKING:
    from collections.abc import Callable

    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Descriptor, Living


class SOCIAL_DATA:
    name: str
    # A loaded social leaves out a message it does not have: None (stock's
    # NULL string). check_social hands it to act, which skips it.
    char_no_arg: str | None
    others_no_arg: str | None
    char_found: str | None
    others_found: str | None
    vict_found: str | None
    char_not_found: str | None
    char_auto: str | None
    others_auto: str | None

    def __init__(self) -> None:
        self.name = ""
        self.char_no_arg = ""
        self.others_no_arg = ""
        self.char_found = ""
        self.others_found = ""
        self.vict_found = ""
        self.char_not_found = ""
        self.char_auto = ""
        self.others_auto = ""

    def to_json(self, outer_encoder: Callable[[Any], object] | None = None) -> dict[str, object]:
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 12).
            outer_encoder = instance.to_json
        tmp_dict = {
            k: v
            for k, v in self.__dict__.items()
            if str(type(v)) not in ("<class 'function'>", "<class 'method'>")
        }
        cls_name = "__class__/" + __name__ + "." + self.__class__.__name__
        return {cls_name: outer_encoder(tmp_dict)}

    @classmethod
    def from_json(
        cls, data: dict[str, Any], outer_decoder: Callable[[Any], Any] | None = None
    ) -> Self | dict[str, Any]:
        if outer_decoder is None:
            # The codec instance.from_json passes in. json.JSONDecoder.decode,
            # taken unbound, raised TypeError (wave 7 Task 12).
            outer_decoder = instance.from_json
        cls_name = "__class__/" + __name__ + "." + cls.__name__
        if cls_name in data:
            tmp_data = outer_decoder(data[cls_name])
            obj = cls()
            obj.__dict__.update(tmp_data)
            return obj
        return data


# An affect.
class AFFECT_DATA:
    load_count = 0
    valid: bool
    where: int
    # A spell name (the port's affect types are names). An object's apply
    # affects hold -1 (stock's no-skill type), and 0 is the placeholder a
    # new affect starts with.
    type: str | int
    level: int
    duration: int
    location: int
    modifier: int
    bitvector: int

    def __init__(self, **kwargs: object) -> None:
        AFFECT_DATA.load_count += 1
        self.valid = True
        self.where = 0
        self.type = 0
        self.level = 0
        self.duration = 0
        self.location = 0
        self.modifier = 0
        self.bitvector = 0
        if kwargs:
            [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]

    def to_json(self, outer_encoder: Callable[[Any], object] | None = None) -> dict[str, object]:
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 12).
            outer_encoder = instance.to_json

        tmp_dict: dict[str, object] = {}
        for k, v in self.__dict__.items():
            if str(type(v)) in ("<class 'function'>", "<class 'method'>"):
                continue
            else:
                tmp_dict[k] = v

        # A number in a file: its flag family depends on `where`.
        tmp_dict["bitvector"] = int(self.bitvector)

        cls_name = "__class__/" + __name__ + "." + self.__class__.__name__
        return {cls_name: outer_encoder(tmp_dict)}

    @classmethod
    def from_json(
        cls, data: dict[str, Any], outer_decoder: Callable[[Any], Any] | None = None
    ) -> Self | dict[str, Any]:
        if outer_decoder is None:
            # The codec instance.from_json passes in. json.JSONDecoder.decode,
            # taken unbound, raised TypeError (wave 7 Task 12).
            outer_decoder = instance.from_json

        cls_name = "__class__/" + __name__ + "." + cls.__name__
        if cls_name in data:
            tmp_data = outer_decoder(data[cls_name])
            af = cls(**tmp_data)
            # Affect types are spell names. Only an old save could hold a
            # skill object here, so keep its name.
            if hasattr(af.type, "name"):
                af.type = af.type.name  # ty: ignore[invalid-assignment] an old save's skill object (the hasattr test): its name is the spell name, a str
            return af
        return data


# An affect's `where`, the line that tells of its flags, and their family.
_BIT_LINES: dict[int, tuple[str, type[enum.IntFlag]]] = {
    merc.TO_AFFECTS: ("Adds %s affect.\n", flags.AffectFlag),
    merc.TO_OBJECT: ("Adds %s object flag.\n", flags.ExtraFlag),
    merc.TO_WEAPON: ("Adds %s weapon flags.\n", flags.WeaponFlag),
    merc.TO_IMMUNE: ("Adds immunity to %s.\n", flags.ImmFlag),
    merc.TO_RESIST: ("Adds resistance to %s.\n", flags.ImmFlag),
    merc.TO_VULN: ("Adds vulnerability to %s.\n", flags.ImmFlag),
}


def bit_line(paf: AFFECT_DATA, weapon_case: bool = True) -> str:
    """The line ostat and identify print for an affect's flags (act_wiz.c
    do_ostat, magic.c spell_identify). Stock has no case for TO_WEAPON in an
    index's affects (weapon_case False)."""
    if paf.where not in _BIT_LINES or (paf.where == merc.TO_WEAPON and not weapon_case):
        return "Unknown bit %d: %d\n" % (paf.where, paf.bitvector)
    line, family = _BIT_LINES[paf.where]
    return line % flags.text(family(paf.bitvector))


class HELP_DATA:
    level: int
    keyword: str
    text: str

    def __init__(self) -> None:
        self.level = 0
        self.keyword = ""
        self.text = ""

    @override
    def __repr__(self) -> str:
        return "<%s:%d>" % (self.keyword, self.level)

    def to_json(self, outer_encoder: Callable[[Any], object] | None = None) -> dict[str, object]:
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 12).
            outer_encoder = instance.to_json
        tmp_dict = {
            k: v
            for k, v in self.__dict__.items()
            if str(type(v)) not in ("<class 'function'>", "<class 'method'>")
        }
        cls_name = "__class__/" + __name__ + "." + self.__class__.__name__
        return {cls_name: outer_encoder(tmp_dict)}

    @classmethod
    def from_json(
        cls, data: dict[str, Any], outer_decoder: Callable[[Any], Any] | None = None
    ) -> Self | dict[str, Any]:
        if outer_decoder is None:
            # The codec instance.from_json passes in. json.JSONDecoder.decode,
            # taken unbound, raised TypeError (wave 7 Task 12).
            outer_decoder = instance.from_json
        cls_name = "__class__/" + __name__ + "." + cls.__name__
        if cls_name in data:
            tmp_data = outer_decoder(data[cls_name])
            obj = cls()
            obj.__dict__.update(tmp_data)
            return obj
        return data


class time_info_data:
    hour: int
    day: int
    month: int
    year: int

    def __init__(self) -> None:
        self.hour = 0
        self.day = 0
        self.month = 0
        self.year = 0


class weather_data:
    mmhg: int
    change: int
    sky: int
    sunlight: int

    def __init__(self) -> None:
        self.mmhg = 0
        self.change = 0
        self.sky = 0
        self.sunlight = 0


time_info = time_info_data()
weather_info = weather_data()


# Stock act_new's pronoun tables, indexed by URANGE(0, sex, 2).
_PRONOUNS = {
    "e": ("it", "he", "she"),
    "m": ("it", "him", "her"),
    "s": ("its", "his", "her"),
}
# What stock prints for a code it cannot fill.
_ACT_BAD = " <@@@> "
# One "$" and the code letter after it ("" when the "$" ends the format).
_ACT_CODE = re.compile(r"\$(.?)", re.DOTALL)


def _pronoun(code: str, ch: Living) -> str:
    return _PRONOUNS[code][max(0, min(ch.sex, 2))]


def _act_code(
    code: str,
    ch: Living,
    arg1: Items | str | None,
    arg2: Living | Items | str | None,
    to: Living,
) -> str:
    """The text for one $ code, as `to` sees it (stock act_new's switch)."""
    if arg2 is None and "A" <= code <= "Z":
        logger.error("BUG: Act: missing arg2 for code $%s.", code)
        return _ACT_BAD
    if code in ("t", "T"):
        text = arg1 if code == "t" else arg2
        if isinstance(text, str):
            # Stock act_new copies $t / $T as written. The port's colour
            # pass reads "[[" and "]]" in sent text, so the text goes in
            # escaped (terminal.as_typed) and prints as written.
            return terminal.as_typed(text)
    # $n, $N, $p and $P: stock copies the name or short description as it
    # is (comm.c act_new 2512-2531). `string` can set a mob's or an
    # object's, so they go in as typed too.
    elif code == "n":
        return terminal.as_typed(state_checks.PERS(ch, to))
    elif code in ("e", "m", "s"):
        return _pronoun(code, ch)
    elif code in ("N", "E", "M", "S"):
        if isinstance(arg2, living.Living):
            if code == "N":
                return terminal.as_typed(state_checks.PERS(arg2, to))
            return _pronoun(code.lower(), arg2)
    elif code in ("p", "P"):
        item = arg1 if code == "p" else arg2
        if isinstance(item, handler_item.Items):
            return terminal.as_typed(state_checks.OPERS(to, item))
    elif code == "d":
        # Stock: "door" for a NULL or empty arg2, else one_argument(arg2)
        # (comm.c act_new 2533-2541), copied as it is: a container's name
        # (do_put, do_get) is what `string` set, so it goes in as typed.
        if not arg2:
            return "door"
        if isinstance(arg2, str):
            return terminal.as_typed(game_utils.read_word(arg2)[1])
    logger.error("BUG: Act: bad code $%s, or a bad argument for it.", code)
    return _ACT_BAD


def _act_buf(
    format: str,
    ch: Living,
    arg1: Items | str | None,
    arg2: Living | Items | str | None,
    to: Living,
) -> str:
    """One recipient's text: a single pass over format, like stock act_new.
    Substituted text is copied as-is and never scanned again, so player
    text passed as $t / $T cannot inject codes."""
    return _ACT_CODE.sub(lambda m: _act_code(m.group(1), ch, arg1, arg2, to), format)


# arg1 and arg2 are what stock act_new reads: arg1 is $t's text or $p's
# object; arg2 is $N's character, $P's object, or $T's or $d's text. None
# is stock's NULL: where stock passes 0, the port passes None (for example
# fight.c 843, act_obj.c 1782). A social's missing message is a None format.
def act(
    format: str | None,
    ch: Living | None,
    arg1: Items | str | None = None,
    arg2: Living | Items | str | None = None,
    send_to: int = merc.TO_ROOM,
    min_pos: int = merc.POS_RESTING,
) -> None:
    # Discard null and zero-length messages.
    if not format:
        return
    # Discard null rooms and chars.
    if not ch or not ch.in_room:
        return

    vch = arg2
    room = ch.in_room
    if send_to == merc.TO_VICT:
        if not vch:
            logger.error("BUG: Act: null vch with TO_VICT.")
            return
        # Stock act_new reads arg2 as the victim for TO_VICT (`vch =
        # (CHAR_DATA *) arg2`); every TO_VICT caller passes a character.
        if not cast("Living", vch).in_room:
            return
        # Stock: to = vch->in_room->people. The victim may be in another
        # room (tells, channels, transfer). The test above returned for
        # none.
        room = cast("Room", cast("Living", vch).in_room)

    for to in [instance.characters[instance_id] for instance_id in room.people]:
        if not to.desc or to.position < min_pos:
            continue
        if send_to == merc.TO_CHAR and to is not ch:
            continue
        if send_to == merc.TO_VICT and (to is not vch or to is ch):
            continue
        if send_to == merc.TO_ROOM and to is ch:
            continue
        if send_to == merc.TO_NOTVICT and (to is ch or to is vch):
            continue

        # Stock builds buf for each recipient from the untouched format.
        buf = _act_buf(format, ch, arg1, arg2, to)
        # Stock: buf[0] = UPPER(buf[0]), per recipient ("someone" -> "Someone").
        buf = buf[:1].upper() + buf[1:]
        to.send(buf + "\n")


def wiznet(
    string: str,
    ch: Living | None,
    obj: Items | None,  # act's arg1 ($p); None is stock's NULL (stock passes 0, for example act_wiz.c 2272)
    flag: int,
    flag_skip: int,
    min_level: int,
) -> None:
    from rom24.nanny import con_playing

    # Stock act_wiz.c wiznet 158-171 walks descriptor_list. A line that
    # fills a listener's output closes that listener at once when no hold
    # is on (comm._overflow; for example close_socket's "Net death has
    # claimed $N."), and the close takes it off the list. Stock's walk
    # then follows the freed descriptor's next pointer (recycle.c
    # free_descriptor). Walk a snapshot instead, and skip a listener that
    # is no longer listed or has no character, so the listeners that
    # remain still get the line, in list order.
    # A playing descriptor's character is a Living: nanny's CharDummy lasts
    # only until the password.
    for d in list(merc.descriptor_list):
        if d not in merc.descriptor_list:
            continue
        if (
            d.is_connected(con_playing)
            and d.character is not None
            and cast("Living", d.character).is_immortal()
            and cast("Living", d.character).wiznet & WizFlag.ON
            and (not flag or cast("Living", d.character).wiznet & flag)
            and (not flag_skip or not cast("Living", d.character).wiznet & flag_skip)
            and cast("Living", d.character).trust >= min_level
            and d.character != ch
        ):
            if cast("Living", d.character).wiznet & WizFlag.PREFIX:
                d.character.send("--> ")
            act(string, cast("Living", d.character), obj, ch, merc.TO_CHAR, merc.POS_DEAD)


# does aliasing and other fun stuff */
def substitute_alias(d: Descriptor, argument: str) -> None:
    # nanny's con_playing is the only caller. A playing descriptor's CH is
    # its player: d.original while switched, else d.character (only a Pc
    # logs in; a mob gets a descriptor only through switch, which sets
    # original). Stock reads ch->prefix before IS_NPC too (alias.c 49).
    ch = cast("Pc", handler_ch.CH(d))
    low = argument.lower()
    # check for prefix: stock is str_prefix("prefix",argument), i.e. argument
    # does NOT start with "prefix".
    if ch.prefix and not low.startswith("prefix"):
        if len(ch.prefix) + len(argument) > merc.MAX_INPUT_LENGTH:
            ch.send("Line to long, prefix not processed.\r\n")
        else:
            argument = "%s %s" % (ch.prefix, argument)
            low = argument.lower()

    # Stock: !str_prefix("alias",argument) || !str_prefix("una",argument)
    # || !str_prefix("prefix",argument) -- argument starts with one of these.
    if (
        ch.is_npc()
        or not ch.alias
        or low.startswith("alias")
        or low.startswith("una")
        or low.startswith("prefix")
    ):
        # Stock: interpret(d->character,argument) -- always the ACTIVE
        # body, not `ch` (which is the original while switched). `ch` is
        # only for alias lookup/ownership and the messages above.
        cast("Living", d.character).interpret(argument)
        return
    # Stock alias.c 72-75: str_prefix(alias, argument) on the line as typed,
    # then one_argument's first word must equal the alias. So a line that
    # starts with a quote or a space ("'x' there") is no alias.
    remains, sub = game_utils.read_word(argument)
    if sub not in ch.alias or not low.startswith(sub):
        cast("Living", d.character).interpret(argument)
        return
    buf = "%s %s" % (ch.alias[sub], remains)
    # Stock: if (strlen(buf) > MAX_INPUT_LENGTH - 1) { warn; truncate }
    if len(buf) > merc.MAX_INPUT_LENGTH - 1:
        ch.send("Alias substitution too long. Truncated.\r\n")
        buf = buf[: merc.MAX_INPUT_LENGTH - 1]
    cast("Living", d.character).interpret(buf)
