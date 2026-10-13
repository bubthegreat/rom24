import rom24


def test_both_log_files_rotate():
    handlers = rom24.LOGGING_CONFIG["handlers"]
    for name in ("info", "error"):
        assert handlers[name]["maxBytes"] == 10 * 1024 * 1024
        assert handlers[name]["backupCount"] == 5
