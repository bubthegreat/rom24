"""KBK's tables and rules of a new character (comm.c nanny 1595-2680): the
order of its races and classes, the hometowns (tables.c 136), the cabals a
new character may join (tables.c 42-120, comm.c 3756 can_join_cabal) and
its weapon (const.c 75 weapon_table). A plain module: hooks/creation.py
gets it with ``api.pack_module("kbk/lib/creation_helpers.py")`` at call
time. It registers nothing and keeps no state."""

from __future__ import annotations

import glob
import json
import logging
import os
import time
from typing import TYPE_CHECKING, Any, NamedTuple, cast

from rom24 import api, instance, merc, settings

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.living import Living

logger = logging.getLogger(__name__)

# KBK const.c race_table 183 and pc_race_table 437: the player races by their
# number (acc_race below). Row 0 is "null".
RACES = (
    "null", "human", "dwarf", "elf", "svirfnebli", "dark-elf", "centaur", "troll", "cloud", "gnome", "draconian",
    "ethereal", "changeling", "arial", "fire", "duergar", "storm", "lich", "angel", "wood-elf", "illithid", "vuuhu",
    "ruugrah", "malefisti",
)
# KBK const.c class_table 489, by number (acc_class below, CLASS_*).
CLASSES = (
    "warrior", "thief", "zealot", "paladin", "anti-paladin", "ranger", "druid", "channeler", "assassin", "necromancer",
    "elementalist", "bard", "healer",
)

# KBK merc.h 1870-1887: ALIGN_* and ETHOS_* are bits (G 1, N 2, E 4; L 1, N 2, C 4).
ALIGN_NONE, ALIGN_G, ALIGN_N, ALIGN_GN, ALIGN_E, ALIGN_GE, ALIGN_NE, ALIGN_ANY = range(8)
ETHOS_NONE, ETHOS_L, ETHOS_N, ETHOS_LN, ETHOS_C, ETHOS_LC, ETHOS_NC, ETHOS_ANY = range(8)
# KBK comm.c 3799 get_align_restr_name and 3835 get_ethos_restr_name.
ALIGN_NAMES = {ALIGN_ANY: "Any", ALIGN_GN: "G/N", ALIGN_NE: "N/E", ALIGN_GE: "G/E", ALIGN_G: "G", ALIGN_N: "N", ALIGN_E: "E"}
ETHOS_NAMES = {ETHOS_ANY: "Any", ETHOS_LN: "L/N", ETHOS_NC: "N/C", ETHOS_LC: "L/C", ETHOS_L: "L", ETHOS_N: "N", ETHOS_C: "C"}


class Hometown(NamedTuple):
    """KBK tables.h hometown_type."""

    name: str
    recall: int
    pit: int
    align: int
    ethos: int


# KBK tables.c 136-146 hometown_table.
HOMETOWNS = (
    Hometown("", 0, 0, ALIGN_NONE, ETHOS_NONE),
    Hometown("Midgaard", 3054, 3010, ALIGN_ANY, ETHOS_ANY),
    Hometown("New Thalos", 9609, 9603, ALIGN_ANY, ETHOS_ANY),
    Hometown("Arkham", 768, 700, ALIGN_E, ETHOS_ANY),
    Hometown("Naiadia", 20463, 20425, ALIGN_ANY, ETHOS_ANY),
    Hometown("Asgard", 1213, 1200, ALIGN_NONE, ETHOS_NONE),
)


class Cabal(NamedTuple):
    """What creation reads of KBK tables.h cabal_type and cabal_restr_type."""

    name: str
    long_name: str
    max_members: int
    induct: bool
    acc_class: tuple[int, ...]  # by CLASSES
    acc_race: tuple[int, ...]  # by RACES
    align: int
    ethos: int
    login: str  # cabal_messages' login


# KBK tables.c 42-120 cabal_table, cabal_restr_table and cabal_messages. Row
# 0 ("") is no cabal: its max_members is 0 (its row has fewer fields).
CABALS = (
    Cabal("", "", 0, False, (0,) * 13, (0,) * 24, ALIGN_NONE, ETHOS_NONE, ""),
    Cabal("ancient", "Masters of Intrigue", 50, True,
          (1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1),
          (0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0),
          ALIGN_E, ETHOS_ANY, "%s has joined the Hunt."),
    Cabal("knight", "Knights of Thera", 50, True,
          (1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1),
          (0, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0),
          ALIGN_G, ETHOS_ANY, "The Code of Honor gleams as %s enters the Castle."),
    Cabal("arcana", "Masters of the Five Magics", 50, True,
          (0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0),
          (0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0),
          ALIGN_ANY, ETHOS_ANY, "The Orb of Magic hums briefly as %s enters the lands."),
    Cabal("rager", "Battleragers, Haters of Magic", 50, True,
          (1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0),
          (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0),
          ALIGN_ANY, ETHOS_ANY, "Greetings great warrior of the village!"),
    Cabal("outlaw", "Outlaw, Barons of Chaos", 50, True,
          (1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1),
          (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0),
          ALIGN_ANY, ETHOS_C, "The encampment of Outlaws grows as %s enters the realm."),
    Cabal("empire", "Empire, Subjugator of Nations", 50, True,
          (1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1),
          (0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0),
          ALIGN_E, ETHOS_L, "Imperial power grows as %s enters our realm."),
    Cabal("bounty", "Bounty Hunters", 50, True,
          (1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1),
          (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0),
          ALIGN_ANY, ETHOS_ANY, "%s has joined the watch."),
    Cabal("sylvan", "Sylvan Warders of the Glades", 50, True,
          (1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1),
          (0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0),
          ALIGN_GN, ETHOS_NC, "Welcome, %s, protector of the wilderness."),
    Cabal("enforcer", "Enforcers of Justice", 50, True,
          (1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1),
          (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0),
          ALIGN_ANY, ETHOS_L, "The law grows stronger with the arrival of %s."),
)
CABAL_KNIGHT, CABAL_EMPIRE, CABAL_BOUNTY = 2, 6, 7  # KBK merc.h 748-753
EMPIRE_CITIZEN = 3  # KBK merc.h 762

# KBK const.c 75-87 weapon_table: (name, school vnum, skill). Both the hand to
# hand row and the sword's teach the sword.
WEAPONS = (
    ("sword", 3702, "sword"), ("mace", 3700, "mace"), ("dagger", 3701, "dagger"), ("axe", 3719, "axe"),
    ("spear", 3718, "spear"), ("flail", 3720, "flail"), ("whip", 3721, "whip"), ("polearm", 3722, "polearm"),
    ("staff", 3718, "staff"), ("hand to hand", 3702, "sword"),
)
TEMPLE_NEWBIE = 3058  # KBK merc.h 1775: where a new character starts


def prefix(word: str, whole: str) -> bool:
    """KBK ``!str_prefix(word, whole)``: ``word`` starts ``whole``, case aside."""
    return whole.lower().startswith(word.lower())


def lookup(table: tuple[str, ...], name: str) -> int:
    """KBK race_lookup, class_lookup, hometown_lookup and cabal_lookup: the
    first row whose name the word starts, first letters alike; -1 for none."""
    for number, row in enumerate(table):
        if name[:1].lower() == row[:1].lower() and prefix(name, row):
            return number
    return -1


def _player(ch: Living) -> Any:  # noqa: ANN401 KBK's section of a player (sections.py Player)
    return cast("Pc", ch).packs["kbk"]


def _align_bit(ch: Living) -> int:
    """KBK comm.c 3764-3769: the alignment's bit."""
    return ALIGN_E if ch.alignment < 0 else ALIGN_N if ch.alignment == 0 else ALIGN_G


def _ethos_bit(ch: Living) -> int:
    ethos = cast("int", _player(ch).ethos)
    return ETHOS_C if ethos < 0 else ETHOS_N if ethos == 0 else ETHOS_L


def can_live_in(ch: Living, hometown: int) -> bool:
    """KBK tracerah.c 595 can_live_in."""
    if hometown >= len(HOMETOWNS) or hometown <= 0:  # KBK ">": past the table it reads beyond it
        return False
    town = HOMETOWNS[hometown]
    good, evil = ch.alignment >= 1, ch.alignment <= -1
    neutral = not good and not evil
    if (
        town.align == ALIGN_NONE
        or (town.align == ALIGN_GN and evil)
        or (town.align == ALIGN_NE and good)
        or (town.align == ALIGN_G and not good)
        or (town.align == ALIGN_N and not neutral)
        or (town.align == ALIGN_E and not evil)
        or (town.align == ALIGN_GE and neutral)
    ):
        return False
    ethos = cast("int", _player(ch).ethos)
    lawful, chaotic = ethos >= 1, ethos <= -1
    middle = not lawful and not chaotic
    return not (
        town.ethos == ETHOS_NONE
        or (town.ethos == ETHOS_LN and chaotic)
        or (town.ethos == ETHOS_NC and lawful)
        or (town.ethos == ETHOS_L and not lawful)
        or (town.ethos == ETHOS_N and not middle)
        or (town.ethos == ETHOS_C and not chaotic)
        or (town.ethos == ETHOS_LC and middle)
    )


def hometowns_of(ch: Living) -> str:
    """KBK comm.c 2357-2368: the hometowns one may live in, "A, B, C"."""
    return ", ".join(town.name for number, town in enumerate(HOMETOWNS) if can_live_in(ch, number))


def members(cabal: str) -> int:
    """KBK db.c 986 cabal_members: the players of a cabal, in the files of
    the players (KBK counts them at boot) and in the game."""
    names = {ch.name for ch in instance.players.values() if _player(ch).cabal == cabal}
    for path in glob.glob(os.path.join(settings.PLAYER_DIR, "?", "*", "player.json")):
        try:
            with open(path, encoding="utf-8") as fp:
                held = json.load(fp)
        except (OSError, ValueError, RecursionError) as exc:
            logger.error("Could not read %s for a cabal's members: %s", path, exc)
            continue
        if ((held.get("packs") or {}).get("kbk") or {}).get("cabal") == cabal:
            names.add(held.get("name"))
    return len(names)


def can_join_cabal(ch: Pc, cabal: int) -> bool:
    """KBK comm.c 3756 can_join_cabal."""
    if cabal == 0:
        return True
    row = CABALS[cabal]
    if not row.align & _align_bit(ch) or not row.ethos & _ethos_bit(ch):
        return False
    guild = CLASSES.index(ch.guild.name) if ch.guild and ch.guild.name in CLASSES else -1
    race = RACES.index(ch.race.name) if ch.race.name in RACES else -1
    if guild < 0 or race < 0 or not row.acc_class[guild] or not row.acc_race[race]:
        return False
    return row.induct and members(row.name) < row.max_members


def add_history(ch: Pc, text: str) -> None:
    """KBK act_wiz.c 6376 add_history, by no immortal ("AUTO")."""
    hours = (ch.played + merc.current_time - ch.logon) // 3600
    held = _player(ch)
    held.history += "Added by AUTO (%s at %d hours)\n%s\n" % (
        time.ctime(merc.current_time), hours, text,
    )


def set_extitle(ch: Pc, title: str) -> None:
    """KBK act_info.c 3603 set_extitle."""
    _player(ch).extitle = title if title[:1] in (".", ",", "!", "?") else " " + title


def flag_color() -> api.PlrFlag:
    """KBK PLR_COLOR (flags/cmds_info_flags.py)."""
    return cast("api.PlrFlag", api.pack_module("kbk/lib/state.py").flag(api.PlrFlag, "color"))


# --- the log of logins and the sites (KBK sqlite.c, extra.c) -------------------------------------

TRAFFIC = "traffic.sqlite3"  # in the system folder: KBK's sqlite table traffic (data/init_sqlite.sql 49-57)
LTYPE_IN, LTYPE_OUT, LTYPE_NEW, LTYPE_AUTO = 0, 1, 2, 3  # KBK sqlite.h 45-48


def traffic_db() -> Any:  # noqa: ANN401 an open sqlite3 connection, closed by its with
    import contextlib
    import sqlite3

    db = sqlite3.connect(os.path.join(settings.SYSTEM_DIR, TRAFFIC))
    db.execute(
        "CREATE TABLE IF NOT EXISTS traffic (name TEXT NOT NULL DEFAULT '', ip TEXT NOT NULL DEFAULT '', "
        "hostname TEXT NOT NULL DEFAULT '', time TEXT NOT NULL DEFAULT (datetime('now')), "
        "type INTEGER NOT NULL DEFAULT 0, vnum INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (name, type, time))"
    )
    return contextlib.closing(db)


def login_log(ch: Living, d: Any, kind: int) -> None:  # noqa: ANN401 the connection (TelnetClient)
    """KBK sqlite.c login_log 520-541: a row of the log of logins: one's
    own name, the connection's addresses, the time, the kind and the room
    (0: none). One with no connection is not logged. Two rows of one name
    and kind in one second are one (the table's key; KBK's insert fails)."""
    if d is None:
        return
    room = ch.in_room.vnum if ch.in_room is not None else 0
    with traffic_db() as db:
        db.execute(
            "INSERT OR IGNORE INTO traffic VALUES (?, ?, ?, datetime('now'), ?, ?)",
            (ch.true_name, d.address, d.host, kind, room),
        )
        db.commit()


def traffic_rows(arg: str, kind: int) -> list[tuple[str, str, str, str, int, int]]:
    """KBK sqlite.c do_ltrack 997-1006: up to 100 rows, the oldest first,
    whose name, address, time or room is like ``arg``, or whose host holds
    it (SQL's LIKE: % is any text); of one kind, or of all (-1)."""
    query = (
        "SELECT name, ip, hostname, time, type, vnum FROM traffic WHERE (name LIKE ? OR ip LIKE ? OR hostname LIKE ? "
        "or time LIKE ? or vnum like ?)"
    )
    values: list[object] = [arg, arg, "%" + arg + "%", arg, arg]
    if kind > -1:
        query += " AND type=?"
        values.append(kind)
    with traffic_db() as db:
        return cast("list[tuple[str, str, str, str, int, int]]", db.execute(query + " ORDER BY time ASC LIMIT 100", values).fetchall())


def update_sitetrack(ch: Living, site: str) -> None:
    """KBK extra.c update_sitetrack 726-790: one's last five sites, the
    newest last. KBK reads the old ones with one_argument, which makes them
    small letters."""
    if ch.is_npc():
        return
    held = cast("Pc", ch).packs["kbk"]  # Pc: is_npc() above
    if not held.sitetrack:
        held.sitetrack = site
        return
    sites = [word.lower() for word in held.sitetrack.split()[:5]]
    if len(sites) < 5:
        sites.append(site)
    else:
        sites = [*sites[1:], site]
    held.sitetrack = " ".join(sites + [""] * (5 - len(sites)))


def timestamp() -> str:
    """KBK act_wiz.c timestamp 8118-8123: strftime's "%l:%M%P" of the
    game's time, as " 3:05pm"."""
    now = time.localtime(merc.current_time)
    return "%2d:%02d%s" % (now.tm_hour % 12 or 12, now.tm_min, "am" if now.tm_hour < 12 else "pm")


def multi_char(d: Any) -> str:  # noqa: ANN401 the connection (TelnetClient)
    """KBK extra.c auto_check_multi 491-503, as comm.c 1755 and 2088 show
    it: another connection of the same site that has a character."""
    for other in merc.descriptor_list:
        if other is not d and other.character is not None and other.host.lower() == d.host.lower():
            return " (MULTI-CHAR?)"
    return ""
