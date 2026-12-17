"""The command table (stock interp.c): the commands a character may type, and how they are registered and found."""

from __future__ import annotations

import logging
from collections import OrderedDict
from typing import TYPE_CHECKING

from rom24 import registry

# living is imported inside _bind: a top-level import made
# interp (and api, which imports it) the first step of the living ->
# handler_game -> ... -> handler_npc cycle when interp was imported first.

if TYPE_CHECKING:
    from typing import Protocol

    from rom24.living import Living

    class DoFun(Protocol):
        """A command's function as interpret calls it: (ch, argument).
        register_command binds it onto Living by its __name__ (ch.do_x)."""

        __name__: str

        def __call__(self, ch: Living, argument: str, /) -> None:
            """Run the command for ``ch``, with the rest of the typed line as ``argument``."""
            ...


logger = logging.getLogger(__name__)


class cmd_type:
    """One row of cmd_table: the command's name and function, the lowest position and level that may run it,
    how it is logged, whether `commands` lists it, an argument it always gets, and which command it stands
    before."""

    name: str
    do_fun: DoFun
    position: int  # the lowest position that may run it (POS_*)
    level: int
    log: int  # LOG_NORMAL, LOG_ALWAYS or LOG_NEVER
    show: int  # 1 lists it in `commands` / `wizhelp`, 0 hides it
    default_arg: str | None  # the argument it always runs with, if any
    before: str | None  # the command it stands right before, whatever the order says

    def __init__(
        self,
        name: str,
        do_fun: DoFun,
        position: int,
        level: int,
        log: int,
        show: int,
        default_arg: str | None = None,
        before: str | None = None,
    ) -> None:
        self.name = name
        self.do_fun = do_fun
        self.position = position
        self.level = level
        self.log = log
        self.show = show
        self.default_arg = default_arg
        self.before = before


cmd_table: OrderedDict[str, cmd_type] = OrderedDict()


def _bind(name: str, do_fun: DoFun | None) -> None:
    """Make a command's function a method too: ch.do_look("auto")."""
    from rom24 import living

    if do_fun is None:
        delattr(living.Living, name)
    else:
        setattr(living.Living, name, do_fun)


COMMANDS = registry.Kind("command", cmd_table)
FUNCTIONS: registry.Kind[str, DoFun] = registry.Kind("command function", {}, _bind)


def register_command(entry: cmd_type, override: bool | None = False) -> None:
    """Add ``entry`` to the commands, and its function to the functions bound on Living by name. Raises
    CollisionError if that name is a Living method already. A command of the same name needs ``override``."""
    from rom24 import living

    if entry.do_fun.__name__ not in FUNCTIONS.table and hasattr(living.Living, entry.do_fun.__name__):
        raise registry.CollisionError("%s is a method of every character already" % entry.do_fun.__name__)
    COMMANDS.add(entry.name, entry, override)
    # An override may bring a function of the old one's name, or its own.
    FUNCTIONS.add(entry.do_fun.__name__, entry.do_fun, False if override is False else None)


# The commands in the order that a prefix finds them: stock walks cmd_table
# (interp.c), so "n" is north. It comes from the last pack on that ships a
# command_order.json (packs.read_order), whatever order the files load in.
command_order: dict[str, int] = {}  # each name's place
hidden: set[str] = set()  # those that a pack replaced: engine code has them, nobody can type them


def _typed() -> list[str]:
    """The names a character can type, first match first. One that the order
    lacks comes after it, in load order."""

    def place(name: str) -> tuple[int, bool]:
        before = cmd_table[name].before
        return command_order.get(before or name, len(command_order)), not before

    return sorted((name for name in cmd_table if name not in hidden), key=place)


def find_command(command: str, trust: int) -> cmd_type | None:
    """Stock-order, trust-gated prefix lookup against `cmd_table`.

    Mirrors the search loop in stock `interp.c: interpret()`: walk the
    command table in stock order, and return the first entry whose name has
    `command` as a prefix AND whose level is at most `trust`. A command
    above the caller's trust is skipped in favor of a later match, instead
    of aborting the search the way a plain prefix lookup would.

    Commands this port has that stock does not rank after every stock one, so
    no stock abbreviation changes.
    """
    if not command:
        return None
    for name in _typed():
        if name.startswith(command) and cmd_table[name].level <= trust:
            return cmd_table[name]
    return None


def ordered_commands() -> list[tuple[str, cmd_type]]:
    """The commands in order, which do_commands and do_wizhelp walk (interp.c
    753, 778)."""
    return [(name, cmd_table[name]) for name in _typed()]
