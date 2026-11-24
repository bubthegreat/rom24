from __future__ import annotations

__author__ = "quixadhal"

import psutil
import time
from datetime import datetime
from collections.abc import Iterable
import itertools
import logging
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Iterator

logger = logging.getLogger(__name__)


def sysTimeStamp(timeval: float) -> str:
    """
    Formats a raw time value into a formatted string in a standard format.

    :param timeval:
    :return:
    """
    return datetime.fromtimestamp(timeval).strftime("%Y-%m-%d %H:%M:%S")


class ResourceSnapshot:
    """
    Creates a snapshot of system information as an object.
    """

    _time: float
    _boot_time: float
    _sysmem_available: int
    _sysmem_total: int
    _sysmem_percent: float
    _proc_create_time: float
    _proc_rss: int
    _proc_io_read: int
    _proc_io_write: int

    def __init__(self) -> None:
        sysmem = psutil.virtual_memory()
        proc = psutil.Process()
        proc_io = proc.io_counters()  # ty: ignore[possibly-missing-attribute] psutil has it on Linux, the server's platform; not on macOS
        proc_mem = proc.memory_info()
        self._time = time.time()
        self._boot_time = psutil.boot_time()
        self._sysmem_available = sysmem.available
        self._sysmem_total = sysmem.total
        self._sysmem_percent = sysmem.percent
        self._proc_create_time = proc.create_time()
        self._proc_rss = proc_mem.rss
        self._proc_io_read = proc_io.read_count
        self._proc_io_write = proc_io.write_count

    def system_boot_time(self, raw: bool = False) -> float | str:
        """
        Returns the host machine's boot time.
        If raw is True, it returns the raw time value, otherwise
        it formats it using to sysTimeStamp().

        :param raw:
        :type raw:
        :return:
        :rtype:
        """
        if raw:
            return self._boot_time
        else:
            return sysTimeStamp(self._boot_time)

    def system_memory_available(self, raw: bool = False) -> int:
        """
        Returns the current amount of system RAM available.
        If raw is True, the number is in bytes, otherwise
        it is in megabytes.

        :param raw:
        :return:
        """
        if raw:
            return self._sysmem_available
        else:
            return self._sysmem_available // (1024 * 1024)

    def system_memory_total(self, raw: bool = False) -> int:
        """
        Returns the total amount of RAM in the system.
        If raw is True, the number is in bytes, otherwise
        it is in megabytes.

        :param raw:
        :return:
        """
        if raw:
            return self._sysmem_total
        else:
            return self._sysmem_total // (1024 * 1024)

    def system_memory_percent_used(self) -> float:
        """
        Returns the percentage of system memory in use.

        :return:
        """
        return self._sysmem_percent

    def process_start_time(self, raw: bool = False) -> float | str:
        """
        Returns the time this process started running.
        If raw is True, it returns the raw time value, otherwise
        it formats it using to sysTimeStamp().

        :param raw:
        :return:
        """
        if raw:
            return self._proc_create_time
        else:
            return sysTimeStamp(self._proc_create_time)

    def current_time(self, raw: bool = False) -> float | str:
        """
        Returns the time the snapshot was taken.
        If raw is True, it returns the raw time value, otherwise
        it formats it using to sysTimeStamp().

        :param raw:
        :return:
        """
        if raw:
            return self._time
        else:
            return sysTimeStamp(self._time)

    def process_memory(self, raw: bool = False) -> int:
        """
        Returns the RSS size of the process.
        If raw is True, the number is in bytes, otherwise
        it is in megabytes.

        :param raw:
        :return:
        """
        if raw:
            return self._proc_rss
        else:
            return self._proc_rss // (1024 * 1024)

    def process_io(self, write: bool = False) -> int:
        """
        Returns the number of I/O operations the process has performed.
        If write is True, it returns the number of output operations,
        otherwise it returns the number of input operations.

        :param write:
        :return:
        """
        if write:
            return self._proc_io_write
        else:
            return self._proc_io_read

    def log_data(self) -> str:
        """
        Returns a string that has been formatted for output through
        the logging system, as we've defined it in all our code.
        If you change the output formatting of the logs, you should
        also change this code to match.

        :return:
        """
        results = (
            "Snapshot time: %s" % (self.current_time()),
            "System booted at: %s" % (self.system_boot_time()),
            "System has %dM of %dM available (%.3f%% used)"
            % (
                self.system_memory_available(),
                self.system_memory_total(),
                self.system_memory_percent_used(),
            ),
            "Driver started at: %s" % (self.process_start_time()),
            "Driver is currently using %dM of RAM" % (self.process_memory()),
            "Driver has performed %d read and %d write I/O operations."
            % (self.process_io(), self.process_io(True)),
        )
        spaces = "\n" + " " * 51
        output = spaces.join(results)
        return output


def flatten(
    iterable: Iterable[object], ltypes: type[Iterable[object]] | tuple[type[Iterable[object]], ...] = Iterable
) -> Iterator[object]:
    """
    This is a generator function which will flatten any iterable container's contents.
    The most common use of it is to collapse nested lists into a single list.

    Note that since this is a generator, you have to encapsulate it in a list() context
    to get results from it, otherwise it can be used as an iterator itself.

    :param iterable:
    :type iterable:
    :param ltypes:
    :type ltypes:
    :return:
    :rtype:
    """
    remainder = iter(iterable)
    while True:
        # A StopIteration raised in a generator is a RuntimeError (PEP 479),
        # so the end of the input ends the generator here.
        try:
            first = next(remainder)
        except StopIteration:
            return
        if isinstance(first, ltypes) and not isinstance(first, str):
            remainder = itertools.chain(first, remainder)
        else:
            yield first
