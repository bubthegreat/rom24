"""The boot-alignment scenario (parity wave 4, Task 9).

No reseed: the first rngcheck counts every draw since ROM_SEED, so it
covers boot_db (area loading, the first reset_area of every area,
create_mobile and create_object) plus the imp's creation and login. A
count that differs means boot draws differently.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session


def steps(s: Session) -> None:
    """Make the imp and compare the random-number draw count since boot, with no reseed."""
    s.make_imp("Harnessimp")
    s.rngcheck()
