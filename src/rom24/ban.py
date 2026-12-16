"""Site ban system: stock ban.c.

A ban has a bare site name (any leading/trailing ``*`` wildcard is stripped
off and recorded as a flag instead, at ban time), the trust level of
whoever set it, and a set of flags:

- ``"prefix"``: the ban name had a leading ``*`` -- the host may have
  anything *before* the name.
- ``"suffix"``: the ban name had a trailing ``*`` -- the host may have
  anything *after* the name.
- exactly one of ``"all"`` / ``"newbies"`` / ``"permit"``: the ban's type.
- ``"permanent"``: set only by ``permban`` (stock ``BAN_PERMANENT``).

Owner decision: the port matches bans on IP address only. There is no
reverse DNS here -- ``comm.init_descriptor`` sets ``d.host = d.address``,
the raw dotted IP, and that is what ``check_ban`` matches against. Stock
matches ``d->host``, a hostname from ``gethostbyaddr``.

Ban matching (Global Constraints "Ban matching", ruled 2026-10-13, Task
16: a stock bug the port fixes, kept as port design). Stock's
``check_ban`` (ban.c 117-128) tries three branches for each ban:

- both flags (``*foo*``): ``strstr(pban->name, host)``, true when the
  *host* is part of the ban name;
- ``BAN_PREFIX`` (``*foo``, and ``*foo*`` too): ``!str_suffix(name,
  host)``, true when the host ends with the name;
- ``BAN_SUFFIX`` (``foo*``, and ``*foo*`` too): ``!str_prefix(name,
  host)``, true when the host starts with the name.

So stock's ``*foo*`` matches a host that starts or ends with foo, or that
is part of foo, but not one with foo only in its middle. And an exact ban
-- no ``*`` at all, so neither flag is set -- matches nothing, so e.g.
``ban 1.2.3.4`` bans nothing, which is useless when bans are by IP. The
port matches an exact ban against the host exactly, and a ``*foo*`` ban
against any host that contains the name (not, as stock also does, a host
that is only part of the name). ``*foo`` and ``foo*`` match as in stock.

Persistence: ``settings.SYSTEM_DIR/bans.json``, a JSON list of ban dicts,
written atomically (a temp file, then ``os.replace`` over the real file).
Only permanent bans are written (stock ``save_bans``); the file is removed
when none are left.
"""

from __future__ import annotations

import logging
import os
from typing import TYPE_CHECKING, Any, Self

from rom24 import atomic_file, game_utils, merc, settings
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from collections.abc import Iterable

    from rom24.living import Living

logger = logging.getLogger(__name__)

BAN_ALL = "all"
BAN_NEWBIES = "newbies"
BAN_PERMIT = "permit"

# In-memory ban list (stock ban_list), newest-first (stock prepends).
ban_list: list[Ban] = []


class Ban:
    """One banned site (stock BAN_DATA)."""

    name: str
    level: int
    flags: set[str]

    def __init__(self, name: str, level: int, flags: Iterable[str] | None = None) -> None:
        self.name = name
        self.level = level
        self.flags = set(flags) if flags else set()

    def to_dict(self) -> dict[str, str | int | list[str]]:
        """The ban as a dict, with its flags sorted, for the save file."""
        return {"name": self.name, "level": self.level, "flags": sorted(self.flags)}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        """Make a ban from a dict. A missing field is "", 0 or no flags."""
        return cls(data.get("name", ""), data.get("level", 0), data.get("flags", []))

    def matches(self, site: str | None) -> bool:
        """Does this ban's site pattern match `site`? (check_ban's test,
        with the stock matching bugs fixed: see the module docstring.)"""
        host = (site or "").lower()
        name = self.name.lower()
        prefix = "prefix" in self.flags
        suffix = "suffix" in self.flags
        if prefix and suffix:
            return name in host
        if prefix:
            return host.endswith(name)
        if suffix:
            return host.startswith(name)
        return host == name


def _bans_path() -> str:
    # Read settings.SYSTEM_DIR at call time (not import time) so a test's
    # monkeypatch of it takes effect.
    return os.path.join(settings.SYSTEM_DIR, "bans.json")


def load_bans() -> None:
    """Stock load_bans. Only permanent bans were ever written, so every
    ban this loads is permanent; temporary bans are lost at reboot
    (stock)."""
    # A missing file means no bans. A corrupt one is logged and set aside,
    # so the next save cannot overwrite the bans in it.
    raw = atomic_file.load_json_list(_bans_path(), logger)
    ban_list.clear()
    ban_list.extend(Ban.from_dict(entry) for entry in raw)


def save_bans() -> None:
    """Stock save_bans: only permanent bans are written. The file is
    removed when none are left."""
    permanent = [b for b in ban_list if "permanent" in b.flags]
    path = _bans_path()
    if not permanent:
        try:
            os.remove(path)
        except OSError:
            pass
        return
    atomic_file.write_json(path, [b.to_dict() for b in permanent])


def check_ban(site: str | None, ban_type: str) -> bool:
    """Stock check_ban, with its two matching bugs fixed (see the module
    docstring): an exact ban (no wildcard) matches the host exactly, and a
    `*name*` ban (both wildcards) matches when the host contains the
    name, not the reverse."""
    return any(ban_type in ban.flags and ban.matches(site) for ban in ban_list)


def _ban_type_from_arg(arg: str) -> str | None:
    """Stock ban_site: an empty arg2, or one that is a (str_prefix)
    abbreviation of "all", selects BAN_ALL. Otherwise an abbreviation of
    "newbies" or "permit" selects that type. Anything else is rejected."""
    if not arg or BAN_ALL.startswith(arg):
        return BAN_ALL
    if BAN_NEWBIES.startswith(arg):
        return BAN_NEWBIES
    if BAN_PERMIT.startswith(arg):
        return BAN_PERMIT
    return None


def list_bans() -> str:
    """Stock ban_site's listing (`ban` with no argument), built in a
    BUFFER (ban.c 155), one add a line (157, 170)."""
    out = game_utils.Buffer()
    out.add("Banned sites  level  type     status\n")
    for ban in ban_list:
        site = "%s%s%s" % (
            "*" if "prefix" in ban.flags else "",
            ban.name,
            "*" if "suffix" in ban.flags else "",
        )
        kind = (
            "newbies"
            if BAN_NEWBIES in ban.flags
            else "permit"
            if BAN_PERMIT in ban.flags
            else "all"
            if BAN_ALL in ban.flags
            else ""
        )
        status = "perm" if "permanent" in ban.flags else "temp"
        # Stock ban.c 164 pads the site as typed; it is padded first and
        # then escaped, so its width stays stock's.
        out.add("%s    %-3d  %-7s  %s\n" % (terminal.as_typed("%-12s" % site), ban.level, kind, status))
    return out.string


def ban_site(ch: Living, argument: str, perm: bool) -> None:
    """Stock ban_site (do_ban / do_permban share this, with `perm` set only
    for do_permban)."""
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)

    if not arg1:
        if not ban_list:
            ch.send("No sites banned at this time.\n")
            return
        # comm imports this module at load time, so import it here.
        from rom24 import comm

        comm.page_to_char(list_bans(), ch)
        return

    ban_type = _ban_type_from_arg(arg2)
    if ban_type is None:
        ch.send("Acceptable ban types are all, newbies, and permit.\n")
        return

    name = arg1
    prefix = False
    suffix = False
    if name.startswith("*"):
        prefix = True
        name = name[1:]
    if name and name.endswith("*"):
        suffix = True
        name = name[:-1]

    if not name:
        ch.send("You have to ban SOMETHING.\n")
        return

    flags = {ban_type}
    if prefix:
        flags.add("prefix")
    if suffix:
        flags.add("suffix")
    if perm:
        flags.add("permanent")
    new_ban = Ban(name, ch.trust, flags)

    # Port guard (no stock counterpart): the port bans on the raw peer
    # address, and behind a proxy every connection may share one. Never
    # let an immortal ban their own connection and lock themselves out.
    own_host = getattr(ch.desc, "host", None) if ch.desc else None
    if own_host and new_ban.matches(own_host):
        ch.send("That would ban your own connection.\n")
        return

    for existing in list(ban_list):
        if existing.name.lower() == name.lower():
            if existing.level > ch.trust:
                ch.send("That ban was set by a higher power.\n")
                return
            ban_list.remove(existing)

    ban_list.insert(0, new_ban)
    save_bans()
    # Stock ban.c 250: the site as typed.
    ch.send("%s has been banned.\n" % terminal.as_typed(name))
    _warn_shared_addresses(ch, new_ban)


def _warn_shared_addresses(ch: Living, new_ban: Ban) -> None:
    """Port guard: warn when the new ban matches an address that two or
    more live connections share, as every player behind a proxy does."""
    counts: dict[str, int] = {}
    for d in merc.descriptor_list:
        host = getattr(d, "host", None)
        if host:
            counts[host] = counts.get(host, 0) + 1
    for host, count in counts.items():
        if count >= 2 and new_ban.matches(host):
            ch.send("Warning: %d connections share that address (proxy?).\n" % count)


def allow(ch: Living, argument: str) -> None:
    """Stock do_allow."""
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Remove which site from the ban list?\n")
        return

    for existing in list(ban_list):
        if existing.name.lower() == arg.lower():
            if existing.level > ch.trust:
                ch.send("You are not powerful enough to lift that ban.\n")
                return
            ban_list.remove(existing)
            # Stock ban.c 297: the site as typed.
            ch.send("Ban on %s lifted.\n" % terminal.as_typed(arg))
            save_bans()
            return

    ch.send("Site is not banned.\n")
