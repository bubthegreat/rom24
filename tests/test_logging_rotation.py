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
    named = {logging.getHandlerByName(n) for n in ("info", "error")}
    held = [h for h in logging.getLogger(rom24.LIBRARY_NAME).handlers if isinstance(h, logging.FileHandler)]
    live = [h for h in held if h in named]  # other file handlers on the logger are not this test's business
    assert len(live) == 2 and set(live) == named
    for h in live:
        assert isinstance(h, logging.handlers.RotatingFileHandler)
        assert h.maxBytes == LIMIT
        assert h.backupCount == 5
