import logging
import logging.handlers

import rom24

LIMIT = 10 * 1024 * 1024


def test_both_log_files_rotate():
    handlers = rom24.LOGGING_CONFIG["handlers"]
    for name in ("info", "error"):
        assert handlers[name]["maxBytes"] == LIMIT
        assert handlers[name]["backupCount"] == 5


def test_the_live_file_handlers_rotate():
    """The config dict can say one thing and the logger run another. Read the
    handlers the library logger really holds."""
    live = [
        h
        for h in logging.getLogger(rom24.LIBRARY_NAME).handlers
        if isinstance(h, logging.FileHandler)
    ]
    assert len(live) == 2
    for h in live:
        assert isinstance(h, logging.handlers.RotatingFileHandler)
        assert h.maxBytes == LIMIT
        assert h.backupCount == 5
    named = {logging.getHandlerByName(n) for n in ("info", "error")}
    assert named == set(live)
