"""A level-10 warrior fights ten mobs (parity wave 4, Task 14).

See _fights.py: the arena, the fight block and the roster.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _fights

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

LEVEL = 10
SEED = 140000 + LEVEL * 100


def steps(s: Session) -> None:
    """Level sweep of fights for a level-10 warrior."""
    _fights.level_sweep(s, LEVEL, SEED)
