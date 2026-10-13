"""A level-10 warrior fights ten mobs (parity wave 4, Task 14).

See _fights.py: the arena, the fight block and the roster.
"""

from tools.difftest.scenarios import _fights

LEVEL = 10
SEED = 140000 + LEVEL * 100


def steps(s):
    _fights.level_sweep(s, LEVEL, SEED)
