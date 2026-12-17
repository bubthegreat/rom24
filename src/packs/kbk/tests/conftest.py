"""The tests of in_game/ need a game with the pack on. test_in_game.py runs
them in a process of their own; by hand:

    PYROM_PACKS=kbk uv run pytest src/packs/kbk/tests/in_game
"""

from rom24 import settings

collect_ignore = [] if "kbk" in settings.PACKS else ["in_game"]
