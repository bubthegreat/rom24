"""Every spell a level-10 mage or cleric knows, at each target type
(parity wave 4, Task 13). The plan is in _spells.py."""

from tools.difftest.scenarios import _spells

LEVEL = 10
SEED = 131000


def steps(s):
    _spells.spell_sweep(s, LEVEL, SEED)
