"""Safe file writes and reads, shared by the pfiles, the note boards and
the bans.

A write goes to a temp file in the same folder, which is then
``os.replace``d over the real file. A crash or a full disk mid-write leaves
the old file whole: the real file is never truncated or half written.

A board or ban file that cannot be read back is renamed aside
(``<name>.corrupt-<epoch>``) before the game goes on without it, so the next
save cannot overwrite what is in it.
"""

from __future__ import annotations

import json
import os
import stat
import time
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    import logging


def write_text(path: str, text: str) -> None:
    """Write `text` to `path` atomically.

    The temp file picks up the real file's permission mode (when one
    already exists) before the replace, so a save never silently loosens
    or tightens permissions a sysadmin set by hand. If the write or the
    final `os.replace` fails for any reason (including a full disk), the
    temp file is removed and the real file is left exactly as it was.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    tmp_path = path + ".tmp"
    try:
        with open(tmp_path, "w", encoding="utf-8") as fp:
            fp.write(text)
        try:
            old_mode = stat.S_IMODE(os.stat(path).st_mode)
        except OSError:
            pass
        else:
            os.chmod(tmp_path, old_mode)
        os.replace(tmp_path, path)
    except BaseException:
        # Leave no half-written or orphaned temp file behind.
        try:
            os.remove(tmp_path)
        except OSError:
            pass
        raise


def write_json(path: str, payload: object) -> None:
    """Write `payload` to `path` as indented JSON, atomically."""
    write_text(path, json.dumps(payload, indent=2))


def set_aside(path: str, log: logging.Logger, reason: str) -> None:
    """Rename a corrupt file to <path>.corrupt-<epoch> and log an error."""
    aside = "%s.corrupt-%d" % (path, int(time.time()))
    try:
        os.replace(path, aside)
    except OSError:
        log.exception("Corrupt file %s (%s) could not be moved aside", path, reason)
        return
    log.error("Corrupt file %s (%s): moved aside to %s", path, reason, aside)


def load_json_list(path: str, log: logging.Logger) -> list[dict[str, Any]]:
    """The list of JSON objects stored at `path`; [] when there is no file.
    A 0-byte file (e.g. left by a crash right after os.makedirs/open, before
    any content was ever written) is empty, not corrupt: it loads as []
    with no rename and no ERROR log. A file that has content but is not a
    JSON list of objects is still set aside and gives []."""
    try:
        with open(path, "r") as fp:
            text = fp.read()
    except FileNotFoundError:
        return []
    except OSError:
        log.exception("Could not read %s", path)
        return []
    if text == "":
        return []
    try:
        raw = json.loads(text)
    except ValueError as exc:
        set_aside(path, log, "bad JSON: %s" % exc)
        return []
    if not isinstance(raw, list) or not all(isinstance(entry, dict) for entry in raw):
        set_aside(path, log, "not a JSON list of objects")
        return []
    return raw
