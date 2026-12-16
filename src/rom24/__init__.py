"""Configs for the library."""

from __future__ import annotations

import logging
import logging.config
import os
from typing import override

LIBRARY_NAME = os.path.basename(os.path.dirname(__file__))

# Formats for logging
LOGGING_DATE_FORMAT = "%m/%d/%Y %I:%M:%S %p"
NORMAL_LOGGING_FORMAT = "%(asctime)s %(levelname)-8s [%(name)s] %(message)s"
VERBOSE_LOGGING_FORMAT = (
    "%(asctime)s %(levelname)-8s [%(name)s.%(funcName)s:%(lineno)d] %(message)s"
)

# Configurable logging settings
LOGGING_LEVEL = os.environ.get(f"{LIBRARY_NAME.upper()}_LOGGING_LEVEL", logging.DEBUG)
LOG_ALL_THE_THINGS = os.environ.get(f"{LIBRARY_NAME.upper()}_LOG_ALL_THE_THINGS")
LOGGING_FORMATTER = os.environ.get(
    f"{LIBRARY_NAME.upper()}_LOGGING_VERBOSITY", "verbose"
)


ERROR_FILENAME = "error.log"
INFO_FILENAME = "info.log"
_BASE_FOLDER = f".{LIBRARY_NAME}"
_BASE_PATH = os.path.expanduser("~")

LIBRARY_PATH = os.path.join(_BASE_PATH, _BASE_FOLDER)
ERROR_LOG_PATH = os.path.join(LIBRARY_PATH, ERROR_FILENAME)
INFO_LOG_PATH = os.path.join(LIBRARY_PATH, INFO_FILENAME)


if not os.path.exists(LIBRARY_PATH):
    # exist_ok: another server booting at the same time may make the dir
    # between the check and this call (the differential harness boots
    # several at once).
    os.makedirs(LIBRARY_PATH, exist_ok=True)


class ErrorFilter(logging.Filter):
    """Filter class for error only logs."""

    # pylint: disable=too-few-public-methods
    @override
    def filter(self, record: logging.LogRecord) -> bool:
        """Filter down to only error level logs."""
        return record.levelno == logging.ERROR


# General logging config here.
LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "filters": {"errorfilter": {"()": ErrorFilter}},
    "formatters": {
        "verbose": {"datefmt": LOGGING_DATE_FORMAT, "format": VERBOSE_LOGGING_FORMAT},
        "normal": {"datefmt": LOGGING_DATE_FORMAT, "format": NORMAL_LOGGING_FORMAT},
    },
    "handlers": {
        "console": {
            "level": LOGGING_LEVEL,
            "class": "logging.StreamHandler",
            "formatter": LOGGING_FORMATTER,
        },
        "info": {
            "level": LOGGING_LEVEL,
            "class": "logging.handlers.RotatingFileHandler",
            "filename": INFO_LOG_PATH,
            "maxBytes": 10 * 1024 * 1024,
            "backupCount": 5,
            "formatter": LOGGING_FORMATTER,
        },
        "null": {
            "level": LOGGING_LEVEL,
            "class": "logging.NullHandler",
            "formatter": LOGGING_FORMATTER,
        },
        "error": {
            "level": logging.ERROR,
            "class": "logging.handlers.RotatingFileHandler",
            "filename": ERROR_LOG_PATH,
            "maxBytes": 10 * 1024 * 1024,
            "backupCount": 5,
            "filters": ["errorfilter"],
            "formatter": LOGGING_FORMATTER,
        },
    },
    "loggers": {
        LIBRARY_NAME: {"handlers": ["console", "info", "error"], "level": LOGGING_LEVEL},
        # A pack's code files run as rom24_pack.<pack>.<folder>.<file>
        # (registry._module_name): their loggers log as the library's do.
        f"{LIBRARY_NAME}_pack": {"handlers": ["console", "info", "error"], "level": LOGGING_LEVEL},
    },
}

if LOG_ALL_THE_THINGS:
    # This will log everything from all libraries (altering the root logger).  Use when
    # troubleshooting third party libraries rather than your own.
    LOGGING_CONFIG["loggers"] = {
        "": {"handlers": ["console", "info", "error"], "level": 0}
    }


# Configure the logging, and then log a message after import of the library.
logging.config.dictConfig(LOGGING_CONFIG)
LOGGER = logging.getLogger(LIBRARY_NAME)
if LOG_ALL_THE_THINGS:
    LOGGER.warning(
        "Warning!  You've enabled logging at the root logger level.  This may result in a lot of logging!"
    )
LOGGER.info("Loaded %s library with %s log level.", LIBRARY_NAME, LOGGING_LEVEL)
LOGGER.info("Using %s log formatter.", LOGGING_FORMATTER)

# The engine's modules import each other in a ring, and only some ways in find
# each base class made. This is one, taken before any other module can be
# imported, so that no file needs its imports in a special order.
from rom24 import handler_game as _ring  # noqa: E402, F401 after the logging above
