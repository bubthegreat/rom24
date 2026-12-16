"""An example of a hook answer: what `look`, `who` and `whois` show before a
name. Each pack that answers adds its own text; stock adds nothing. Here a
sprite (races/sprite.py) is marked, and nobody else is: with no sprite in the
game, nothing changes.

The whole list of hooks is rom24/hooks.py."""

from __future__ import annotations

from typing import TYPE_CHECKING

from rom24 import api

if TYPE_CHECKING:
    from rom24.living import Living


@api.hook(api.hooks.marks)
def marks(ch: Living) -> str:
    """Answer the marks hook: the text shown before a name. A sprite gets "(Sprite) " and anyone else nothing."""
    return "(Sprite) " if ch.race.name == "sprite" else ""
