"""Every spell a level-51 mage or cleric knows, at each target type
(parity wave 4, Task 13). The plan is in _spells.py."""

from tools.difftest.scenarios import _spells

LEVEL = 51
SEED = 135100


def steps(s):
    sweep = _spells.spell_sweep(s, LEVEL, SEED)
    _spells.imp_section(sweep)
    _spells.tick_section(sweep)
