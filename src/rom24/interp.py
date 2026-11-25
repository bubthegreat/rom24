from __future__ import annotations

from collections import OrderedDict
import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

# living is imported inside cmd_type.__init__: a top-level import made
# interp (and api, which imports it) the first step of the living ->
# handler_game -> ... -> handler_npc cycle when interp was imported first.

if TYPE_CHECKING:
    from typing import Protocol

    from rom24.living import Living

    class DoFun(Protocol):
        """A command's function as interpret calls it: (ch, argument).
        cmd_type binds it onto Living by its __name__ (ch.do_x)."""

        __name__: str

        def __call__(self, ch: Living, argument: str, /) -> None: ...


class cmd_type:
    name: str
    do_fun: DoFun
    position: int  # the lowest position that may run it (POS_*)
    level: int
    log: int  # LOG_NORMAL, LOG_ALWAYS or LOG_NEVER
    show: int  # 1 lists it in `commands` / `wizhelp`, 0 hides it
    default_arg: str | None  # the argument it always runs with, if any

    def __init__(
        self,
        name: str,
        do_fun: DoFun,
        position: int,
        level: int,
        log: int,
        show: int,
        default_arg: str | None = None,
    ) -> None:
        self.name = name
        self.do_fun = do_fun
        self.position = position
        self.level = level
        self.log = log
        self.show = show
        self.default_arg = default_arg
        from rom24 import living

        setattr(living.Living, self.do_fun.__name__, self.do_fun)


# These commands don't need to be here but are, for order. These will always match first with prefixes.
cmd_table: OrderedDict[str, cmd_type | None] = OrderedDict()

cmd_table["north"] = None
cmd_table["east"] = None
cmd_table["south"] = None
cmd_table["west"] = None
cmd_table["up"] = None
cmd_table["down"] = None
cmd_table["at"] = None
cmd_table["buy"] = None
cmd_table["cast"] = None
cmd_table["follow"] = None
cmd_table["goto"] = None
cmd_table["group"] = None
cmd_table["hit"] = None
cmd_table["inventory"] = None
cmd_table["kill"] = None
cmd_table["look"] = None
cmd_table["who"] = None
cmd_table["autolist"] = None


def register_command(entry: cmd_type) -> None:
    cmd_table[entry.name] = entry
    logger.debug("    %s registered in command table.", entry.name)


# Stock interp.c cmd_table order (ROM 2.4b6), command names only, with
# commented-out (disabled) duplicate rows in the stock source left out.
# `find_command` ranks prefix matches by this order so an abbreviation
# resolves to the same command stock's `interpret` would pick, regardless
# of the order commands happen to load into this port's `cmd_table` (pack
# load order, effectively alphabetical by file name).
COMMAND_ORDER = (
    "north", "east", "south", "west", "up", "down", "at", "cast", "auction",
    "buy", "channels", "exits", "get", "goto", "group", "guild", "hit",
    "inventory", "kill", "look", "clan", "music", "order", "practice",
    "rest", "sit", "sockets", "stand", "tell", "unlock", "wield", "wizhelp",
    "affects", "areas", "bug", "changes", "commands", "compare", "consider",
    "count", "credits", "equipment", "examine", "help", "idea", "info",
    "motd", "news", "read", "report", "rules", "score", "skills", "socials",
    "show", "spells", "story", "time", "typo", "weather", "who", "whois",
    "wizlist", "worth", "alia", "alias", "autolist", "autoassist",
    "autoexit", "autogold", "autoloot", "autosac", "autosplit", "brief",
    "combine", "compact", "description", "delet", "delete", "nofollow",
    "noloot", "nosummon", "outfit", "password", "prompt", "scroll", "title",
    "unalias", "wimpy", "afk", "answer", "deaf", "emote", "pmote", ".",
    "gossip", ",", "grats", "gtell", ";", "note", "pose", "question",
    "quote", "quiet", "reply", "replay", "say", "'", "shout", "unread",
    "yell", "brandish", "close", "drink", "drop", "eat", "envenom", "fill",
    "give", "heal", "hold", "list", "lock", "open", "pick", "pour", "put",
    "quaff", "recite", "remove", "sell", "take", "sacrifice", "junk", "tap",
    "value", "wear", "zap", "backstab", "bash", "bs", "berserk", "dirt",
    "disarm", "flee", "kick", "murde", "murder", "rescue", "trip", "enter",
    "follow", "gain", "go", "groups", "hide", "play", "qui", "quit",
    "recall", "/", "rent", "save", "sleep", "sneak", "split", "steal",
    "train", "visible", "wake", "where", "advance", "dump", "trust",
    "violate", "allow", "ban", "deny", "disconnect", "flag", "freeze",
    "permban", "protect", "reboo", "reboot", "set", "shutdow", "shutdown",
    "wizlock", "force", "load", "newlock", "nochannels", "noemote",
    "noshout", "notell", "pecho", "pardon", "purge", "restore", "sla",
    "slay", "teleport", "transfer", "poofin", "poofout", "gecho",
    "holylight", "incognito", "invis", "log", "memory", "mwhere", "owhere",
    "peace", "penalty", "echo", "return", "snoop", "stat", "string",
    "switch", "wizinvis", "vnum", "zecho", "clone", "wiznet", "immtalk",
    "imotd", ":", "smote", "prefi", "prefix",
)
_COMMAND_RANK = {name: i for i, name in enumerate(COMMAND_ORDER)}


def find_command(command: str, trust: int) -> cmd_type | None:
    """Stock-order, trust-gated prefix lookup against `cmd_table`.

    Mirrors the search loop in stock `interp.c: interpret()`: walk the
    command table in stock order, and return the first entry whose name has
    `command` as a prefix AND whose level is at most `trust`. A command
    above the caller's trust is skipped in favor of a later match, instead
    of aborting the search the way a plain prefix lookup would.

    Commands this port has that stock does not are not in `COMMAND_ORDER`;
    they rank after every stock command, in `cmd_table`'s own order (pack
    load order), which is a superset of stock behavior and does not change
    how any stock abbreviation resolves.
    """
    if not command:
        return None
    unranked = len(COMMAND_ORDER)
    candidates = [name for name in cmd_table if name.startswith(command)]
    candidates.sort(key=lambda name: _COMMAND_RANK.get(name, unranked))
    for name in candidates:
        cmd = cmd_table[name]
        if cmd is not None and cmd.level <= trust:
            return cmd
    return None


def ordered_commands() -> list[tuple[str, cmd_type]]:
    """cmd_table's commands in stock interp.c cmd_table order, which
    do_commands and do_wizhelp walk (interp.c 753, 778). Port-only commands
    follow every stock one, in cmd_table's own order, as in find_command."""
    unranked = len(COMMAND_ORDER)
    names = [name for name, cmd in cmd_table.items() if cmd is not None]
    names.sort(key=lambda name: _COMMAND_RANK.get(name, unranked))
    return [(name, cast("cmd_type", cmd_table[name])) for name in names]  # each name above has an entry (not None)
