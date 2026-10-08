"""Atomic file writes, shared by the pfiles, the note boards and the bans.

The text goes to a temp file in the same folder, which is then
``os.replace``d over the real file. A crash or a full disk mid-write leaves
the old file whole: the real file is never truncated or half written.
"""
import json
import os


def write_text(path, text):
    """Write `text` to `path` atomically."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    tmp_path = path + ".tmp"
    try:
        with open(tmp_path, "w") as fp:
            fp.write(text)
    except BaseException:
        # Leave no half-written temp file behind.
        try:
            os.remove(tmp_path)
        except OSError:
            pass
        raise
    os.replace(tmp_path, path)


def write_json(path, payload):
    """Write `payload` to `path` as indented JSON, atomically."""
    write_text(path, json.dumps(payload, indent=2))
