"""Every spell a level-51 mage or cleric knows, at each target type
(parity wave 4, Task 13). The plan is in _spells.py."""

from __future__ import annotations

from typing import TYPE_CHECKING

from tools.difftest.scenarios import _spells

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

LEVEL = 51
SEED = 135100


def steps(s: Session) -> None:
    """Cast every spell known at level 51, at each target type, then run the tick section."""
    sweep = _spells.spell_sweep(s, LEVEL, SEED)
    _spells.imp_section(sweep)
    _spells.tick_section(sweep)
