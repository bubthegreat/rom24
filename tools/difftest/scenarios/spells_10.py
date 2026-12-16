"""Every spell a level-10 mage or cleric knows, at each target type
(parity wave 4, Task 13). The plan is in _spells.py."""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _spells

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

LEVEL = 10
SEED = 131000


def steps(s: Session) -> None:
    """Run the spell sweep for level 10."""
    _spells.spell_sweep(s, LEVEL, SEED)
