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

Owner decision (a documented fix over stock): stock's ``check_ban`` has two
matching bugs. First, an exact ban -- no ``*`` at all, so neither
``BAN_PREFIX`` nor ``BAN_SUFFIX`` is set -- never matches anything: none of
``check_ban``'s three ``IS_SET`` branches fire for it, so e.g. ``ban
1.2.3.4`` bans nothing. Second, a ``*foo*`` ban (both flags set) tests
``strstr(pban->name, host)`` -- whether the *host* is a substring of the
short ban name, which is almost never true for a real address -- instead
of whether the ban name is a substring of the host. This port fixes both:
an exact ban matches the host exactly, and a ``*foo*`` ban matches when the
host contains the name.

Persistence: ``settings.SYSTEM_DIR/bans.json``, a JSON list of ban dicts,
written atomically (a temp file, then ``os.replace`` over the real file).
Only permanent bans are written (stock ``save_bans``); the file is removed
when none are left.
"""
import json
import logging
import os

logger = logging.getLogger(__name__)

from rom24 import game_utils
from rom24 import settings

BAN_ALL = "all"
BAN_NEWBIES = "newbies"
BAN_PERMIT = "permit"

# In-memory ban list (stock ban_list), newest-first (stock prepends).
ban_list = []


class Ban:
    """One banned site (stock BAN_DATA)."""

    def __init__(self, name, level, flags=None):
        self.name = name
        self.level = level
        self.flags = set(flags) if flags else set()

    def to_dict(self):
        return {"name": self.name, "level": self.level, "flags": sorted(self.flags)}

    @classmethod
    def from_dict(cls, data):
        return cls(data.get("name", ""), data.get("level", 0), data.get("flags", []))


def _bans_path():
    # Read settings.SYSTEM_DIR at call time (not import time) so a test's
    # monkeypatch of it takes effect.
    return os.path.join(settings.SYSTEM_DIR, "bans.json")


def _atomic_write(path, payload):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    tmp_path = path + ".tmp"
    with open(tmp_path, "w") as fp:
        json.dump(payload, fp, indent=2)
    os.replace(tmp_path, path)


def load_bans():
    """Stock load_bans. Only permanent bans were ever written, so every
    ban this loads is permanent; temporary bans are lost at reboot
    (stock)."""
    path = _bans_path()
    try:
        with open(path, "r") as fp:
            raw = json.load(fp)
    except (OSError, ValueError):
        ban_list.clear()
        return
    ban_list.clear()
    ban_list.extend(Ban.from_dict(entry) for entry in raw)


def save_bans():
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
    _atomic_write(path, [b.to_dict() for b in permanent])


def check_ban(site, ban_type):
    """Stock check_ban, with its two matching bugs fixed (see the module
    docstring): an exact ban (no wildcard) matches the host exactly, and a
    `*name*` ban (both wildcards) matches when the host contains the
    name, not the reverse."""
    host = (site or "").lower()
    for ban in ban_list:
        if ban_type not in ban.flags:
            continue

        name = ban.name.lower()
        prefix = "prefix" in ban.flags
        suffix = "suffix" in ban.flags

        if prefix and suffix:
            if name in host:
                return True
        elif prefix:
            if host.endswith(name):
                return True
        elif suffix:
            if host.startswith(name):
                return True
        else:
            if host == name:
                return True

    return False


def _ban_type_from_arg(arg):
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


def list_bans():
    """Stock ban_site's listing (`ban` with no argument)."""
    out = "Banned sites  level  type     status\n"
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
        out += "%-12s    %-3d  %-7s  %s\n" % (site, ban.level, kind, status)
    return out


def ban_site(ch, argument, perm):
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

    for existing in list(ban_list):
        if existing.name.lower() == name.lower():
            if existing.level > ch.trust:
                ch.send("That ban was set by a higher power.\n")
                return
            ban_list.remove(existing)

    flags = {ban_type}
    if prefix:
        flags.add("prefix")
    if suffix:
        flags.add("suffix")
    if perm:
        flags.add("permanent")

    ban_list.insert(0, Ban(name, ch.trust, flags))
    save_bans()
    ch.send("%s has been banned.\n" % name)


def allow(ch, argument):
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
            ch.send("Ban on %s lifted.\n" % arg)
            save_bans()
            return

    ch.send("Site is not banned.\n")
