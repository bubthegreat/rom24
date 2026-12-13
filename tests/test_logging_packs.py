"""A pack's code logs where the engine's code logs.

A pack file runs as the module rom24_pack.<pack>.<folder>.<file>
(registry._module_name), and its ``logging.getLogger(__name__)`` is named so.
That name is not under the library's logger ("rom24"), so without its own
entry its lines went to Python's last resort: an ERROR became a bare message
on stderr, with no level, time or place, and an INFO was dropped.
"""

import logging

from rom24 import registry


def _handlers(logger: logging.Logger) -> list[logging.Handler]:
    found: list[logging.Handler] = []
    current: logging.Logger | None = logger
    while current is not None:
        found += current.handlers
        current = current.parent if current.propagate else None
    return found


def test_a_pack_files_logger_reaches_the_log_files() -> None:
    logger = logging.getLogger(registry._module_name("mypack/hooks/thing.py"))
    held = _handlers(logger)
    for name in ("info", "error"):
        assert logging.getHandlerByName(name) in held
    assert logger.getEffectiveLevel() <= logging.INFO

