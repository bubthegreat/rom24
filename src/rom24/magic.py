"""The null spell, for a skill that is no spell."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from rom24.living import Living


def spell_null(sn: str, level: int, ch: Living, victim: object, target: int) -> None:
    """Stock magic.c spell_null: tell the caster "That's not a spell!"."""
    # Stock magic.c spell_null (3718-3722).
    ch.send("That's not a spell!\n")
    return
