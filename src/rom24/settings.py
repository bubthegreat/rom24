"""Game settings: the port, locks, folders and files, and the packs that are on. Most read a PYROM_* environment
variable."""

from __future__ import annotations

import logging
import os
from pathlib import Path

logger = logging.getLogger(__name__)

# Game settings
# The game port. PYROM_PORT lets the differential harness (wave 4 Task 8)
# start the port on a free port.
PORT = int(os.environ.get("PYROM_PORT", "1337"))
WIZLOCK: bool = False
NEWLOCK: bool = False
LOGALL: bool = False
MAX_ITERATIONS = 300

# Files
AREA_LIST = "area.lst"
BUG_FILE = "bug.txt"
TYPO_FILE = "typo.txt"
SHUTDOWN_FILE = "shutdown.txt"  # merc.h SHUTDOWN_FILE: "For 'shutdown'"
SOCIAL_LIST = "social.lst"
HELP_FILE = "help_files"

# extn
DATA_EXTN = ".json"
PKL_EXTN = ".pickle"

# Folders
INSTALLED_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
SOURCE_DIR = os.path.join(INSTALLED_DIR, "src")
logger.info("SOURCE_DIR: %s", SOURCE_DIR)
LEGACY_AREA_DIR = os.path.join(SOURCE_DIR, "area")
logger.info("LEGACY_AREA_DIR: %s", LEGACY_AREA_DIR)
SOCIAL_DIR = os.path.join(LEGACY_AREA_DIR, "socials")
logger.info("SOCIAL_DIR: %s", SOCIAL_DIR)
HELP_DIR = os.path.join(LEGACY_AREA_DIR, "help_files")
logger.info("HELP_DIR: %s", HELP_DIR)

# New structure
# Support environment variables for persistent storage in containers
USER_DIR = os.path.expanduser("~")
BASE_DIR = os.path.join(USER_DIR, "rom24")
DATA_DIR = os.path.join(SOURCE_DIR, "data")
PACKS_DIR = os.environ.get("PYROM_PACKS_DIR", os.path.join(SOURCE_DIR, "packs"))
logger.info("PACKS_DIR: %s", PACKS_DIR)
# More folders of packs, apart from PACKS_DIR: a game kept in a folder of its
# own (tools/new_pack.py --into). Separated by os.pathsep; none by default.
EXTRA_PACKS_DIRS = [d for d in os.environ.get("PYROM_EXTRA_PACKS_DIRS", "").split(os.pathsep) if d]
# The packs that are on, by name; what they depend on comes with them. With
# "core" alone the game is stock ROM 2.4b6.
PACKS = [name.strip() for name in (os.environ.get("PYROM_PACKS") or "core").split(",") if name.strip()]
logger.info("PACKS: %s", ", ".join(PACKS))
AREAS_DIR = os.environ.get("PYROM_AREAS_DIR", os.path.join(SOURCE_DIR, "areas"))
logger.info("AREAS_DIR: %s", AREAS_DIR)

# Use environment variables for persistent directories if available
WORLD_DIR = os.environ.get("PYROM_WORLD_DIR", os.path.join(DATA_DIR, "world"))
PLAYER_DIR = os.environ.get("PYROM_PLAYER_DIR", os.path.join(DATA_DIR, "players"))
SYSTEM_DIR = os.environ.get("PYROM_SYSTEM_DIR", os.path.join(DATA_DIR, "system"))

# DOC_DIR and AREA_DIR are overridable for the same reason WORLD_DIR,
# PLAYER_DIR and SYSTEM_DIR are: a caller that must not create anything
# under SOURCE_DIR (a read-only checkout, or an image, or
# tools/pfile_scan.py's isolated worker -- parity wave 5, Task 8, fix
# round 2) points each at a directory it is allowed to write, instead.
# Neither is tracked by every checkout (`git ls-files src/data/docs` is
# empty; `src/area` is tracked, but only by the two files it happens to
# hold today), so a fresh clone or a stripped-down image can be missing
# either one, and the makedirs/touch below would try to create it for
# real, under SOURCE_DIR, unless this is set.
DOC_DIR = os.environ.get("PYROM_DOC_DIR", os.path.join(DATA_DIR, "docs"))
AREA_DIR = os.environ.get("PYROM_AREA_DIR", LEGACY_AREA_DIR)
AREA_LIST_FILE = os.path.join(AREA_DIR, AREA_LIST)
INSTANCE_DIR = os.path.join(WORLD_DIR, "instances")
INSTANCE_NUM_FILE = os.path.join(INSTANCE_DIR, "instance_tracker.txt")
for mydir in (
    BASE_DIR,
    DATA_DIR,
    WORLD_DIR,
    PLAYER_DIR,
    SYSTEM_DIR,
    DOC_DIR,
    AREA_DIR,
    INSTANCE_DIR,
):
    if not os.path.exists(mydir):
        # exist_ok: another server booting at the same time may make the
        # dir between the check and this call (the differential harness
        # boots several at once).
        os.makedirs(mydir, exist_ok=True)

for rom24_file in (INSTANCE_NUM_FILE, AREA_LIST_FILE):
    if not os.path.exists(rom24_file):
        rom24_file_path = Path(rom24_file)
        rom24_file_path.touch(exist_ok=True)

# Features


def _env_on(name: str) -> bool:
    """An on/off environment switch, read as PYROM_PROXY_PROTOCOL is: "1",
    "true" or "yes" is on; anything else, or unset, is off."""
    return os.environ.get(name, "") in ("1", "true", "yes")


# Port extras, off by default so stock text is the default (parity wave 4
# Task 2, owner ruling 2026-10-12). The owner can turn any of these back on
# for the live server with its PYROM_* environment switch (wave 4 final
# review Minor 3; DEPLOYMENT.md, "Wave 4 upgrade").
# Backlog item 1: a damage line ends " (N)" (fight.c dam_message 1967-2079).
SHOW_DAMAGE_NUMBERS = _env_on("PYROM_SHOW_DAMAGE_NUMBERS")
# Backlog item 24: an unknown command names itself instead of stock's "Huh?"
# (interp.c 460).
DETAILED_INVALID_COMMANDS = _env_on("PYROM_DETAILED_INVALID_COMMANDS")
# Backlog item 6: a bare "look <container>" lists its contents like
# "look in <container>" (act_info.c 1111-1198 does not).
LOOK_CONTAINER_SHOWS_CONTENTS = _env_on("PYROM_LOOK_CONTAINER_SHOWS_CONTENTS")
# Backlog item 10: "remove all" takes off every worn item in one command
# (act_obj.c do_remove, 1713-1734, has no "all" keyword).
REMOVE_ALL = _env_on("PYROM_REMOVE_ALL")
# Wave 4 Task 12, ruled 2026-10-13 (Global Constraints, "Colour codes"):
# colour codes are off by default. Stock ROM 2.4b6 has none: send_to_char
# writes text byte for byte, so a stock help's "[Hit Return to continue]"
# and a player's "say [Hello]" print as written. Off, the colour pass only
# reads the port's own escapes "[[" and "]]" as "[" and "]"
# (terminal.color_convert). On, it turns the port's "[x" codes (miniboa
# colors.py: "[R" bold red, "[x" reset ...) into ANSI colours, but text a
# player types must never produce a line break or a cursor move, so the
# line break, cursor, clear and bell codes stay out of the active map
# (colors.PLAYER_UNSAFE_CODES) and print as written.
COLOR_CODES = _env_on("PYROM_COLOR_CODES")
# Wave-3 backlog item 2: read a PROXY protocol header (v1 or v2) at accept,
# before the greeting, so d.host is the real client behind a TCP proxy.
# Off by default. With this on, a connection that sends no header is
# closed, and only the proxy may reach the game port. DEPLOYMENT.md has the
# safe order for turning it on (PROXY v1 at the route first).
PROXY_PROTOCOL = _env_on("PYROM_PROXY_PROTOCOL")

# The differential harness (parity wave 4 Task 7; tools/stock_c/README.md).
# PYROM_HARNESS=1 turns on the harness-only features, as ROM_HARNESS does
# for the stock C build: the rngseed and rngstat commands, PYROM_RNG_SEED at
# boot, the PYROM_EPOCH virtual clock, PYROM_LOCKSTEP_PORT lockstep mode and
# the PYROM_RNG_TRACE draw trace (rom24.rng_trace).
# Unset, the command table and the game loop are exactly as before.
HARNESS_ENV = "PYROM_HARNESS"


def harness_on() -> bool:
    """Whether PYROM_HARNESS=1 is set (read when asked, not at import)."""
    return os.environ.get(HARNESS_ENV) == "1"


SAVE_LIMITER = 300  # Only save files every N seconds, unless forced.
