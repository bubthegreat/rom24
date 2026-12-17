"""What the last boot loaded, and what it could not."""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from rom24 import boundary, hooks, registry

if TYPE_CHECKING:
    from collections.abc import Iterable

logger = logging.getLogger(__name__)


@dataclass
class Report:
    """What boot loaded and what went wrong: failed sources, missing names, overrides and table row counts."""

    failed: dict[str, tuple[str, str]] = field(default_factory=dict)  # each source to its path and what is wrong
    missing: dict[str, list[str]] = field(default_factory=dict)  # who looked, and what is named but not there
    overrides: list[str] = field(default_factory=list)  # in the tables; code's are in the registry
    rows: dict[str, int] = field(default_factory=dict)  # each pack's table rows

    def line(self, owner: str) -> str:
        """What one pack or area has: "core: command 254, spell 97"."""
        return "%s: %s" % (
            owner,
            ", ".join("%s %d" % one for one in self._counts().get(owner, {}).items()) or "nothing",
        )

    def _counts(self) -> dict[str, dict[str, int]]:
        from rom24 import area_loader_json

        areas: dict[str, int] = {}
        for owner in area_loader_json.loaded:
            pack = "core" if owner.startswith("areas/") else owner.split("/")[0]
            areas[pack] = areas.get(pack, 0) + 1
        counts: dict[str, dict[str, int]] = {name: {} for name in (*self.rows, *areas)}
        for source, kinds in registry.sources().items():
            parts = source.split("/")
            owner = "/".join(parts[: parts.index("areas") + 2] if "areas" in parts else parts[:1])
            for kind, count in kinds.items():
                held = counts.setdefault(owner, {})
                held[kind] = held.get(kind, 0) + count
        for what, found in (("table row", self.rows), ("area", areas)):
            for name, count in found.items():
                counts[name][what] = count
        return counts

    def text(self) -> str:
        """A line for each pack and each area with code, then what is special."""
        from rom24 import area_loader_json

        lines = ["Loaded:", *("  " + self.line(owner) for owner in self._counts())]
        for title, told in (
            ("Overrides:", registry.overrides() + self.overrides + area_loader_json.overrides()),
            ("Missing:", [line for lines in self.missing.values() for line in lines]),
            ("Failed:", ["%s: %s" % (source, error) for source, (_path, error) in self.failed.items()]),
        ):
            if told:
                lines += [title, *("  " + line for line in told)]
        return "\n".join(lines)


report = Report()


def start() -> None:
    """A boot begins."""
    global report
    report = Report()


def failed(what: str, source: str, path: str, error: Exception) -> None:
    """A code file or an area did not load. It is left out and reported, and
    the rest goes on."""
    line = ("%s: %s" % (type(error).__name__, error)).splitlines()[0]
    report.failed[source] = (path, line)
    hooks.load_failed(source, line)
    with boundary.guard("%s %s" % (what, source), trips=False):
        raise error


def missing(who: str, found: Iterable[str]) -> None:
    """What ``who`` (the tables, an area) names and nothing has."""
    report.missing[who] = list(found)
    for line in report.missing[who]:
        logger.error("%s", line)
