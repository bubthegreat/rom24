"""KBK's boards at the boot (db.c 1092, sqlite.c pruneDatabase 742-752):
every note older than 30 days goes, of every board."""

from __future__ import annotations

from rom24 import api


@api.hook(api.hooks.boot_finished)
def prune_notes(port: int, areas: int, seconds: float) -> None:
    """KBK db.c boot_db 1092 (lib/notes_helpers.py prune)."""
    api.pack_module("kbk/lib/notes_helpers.py").prune()
