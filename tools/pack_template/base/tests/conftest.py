"""The tests of in_game/ need a game with this pack on. test_in_game.py runs
them in a process of their own; by hand, from the engine's folder:

    PYROM_PACKS=core,__PACK__ uv run pytest <this pack>/tests --no-cov

The engine's conftest.py (one boot of the world for every test, and its test
helpers) is found by pytest only for a pack inside the engine's folder. A pack
kept in a folder of its own (PYROM_EXTRA_PACKS_DIRS) takes its fixtures here.
"""

from __future__ import annotations

import importlib.util
import os
import sys

from rom24 import settings

collect_ignore = [] if "__PACK__" in settings.PACKS else ["in_game"]

_ENGINE = os.path.join(settings.INSTALLED_DIR, "conftest.py")
if not os.path.abspath(__file__).startswith(settings.INSTALLED_DIR + os.sep) and os.path.isfile(_ENGINE):
    sys.path.insert(0, settings.INSTALLED_DIR)  # the engine's helpers import its tools
    _spec = importlib.util.spec_from_file_location("rom24_engine_conftest", _ENGINE)
    if _spec is not None and _spec.loader is not None:
        _engine = importlib.util.module_from_spec(_spec)
        _spec.loader.exec_module(_engine)
        globals().update({name: value for name, value in vars(_engine).items() if not name.startswith("__")})
