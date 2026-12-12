"""What the last boot loaded, and what it could not."""

from __future__ import annotations

import logging
from dataclasses import dataclass, field

from rom24 import hooks, registry

logger = logging.getLogger(__name__)


@dataclass
class Report:
    failed: dict[str, tuple[str, str]] = field(default_factory=dict)  # each source to its path and what is wrong
    missing: list[str] = field(default_factory=list)  # what something names and nothing has
    overrides: list[str] = field(default_factory=list)  # the rows of tables; code's are in the registry
    areas: dict[str, int] = field(default_factory=dict)  # each pack's areas that loaded

    def text(self) -> str:
        """A line for each pack and each area with code, then what is special."""
        counts: dict[str, dict[str, int]] = {}
        for source, kinds in registry.sources().items():
            parts = source.split("/")
            owner = "/".join(parts[: parts.index("areas") + 2] if "areas" in parts else parts[:1])
            for kind, count in kinds.items():
                held = counts.setdefault(owner, {})
                held[kind] = held.get(kind, 0) + count
        lines = ["Loaded:"]
        lines += ["  %s: %s" % (owner, ", ".join("%s %d" % one for one in held.items())) for owner, held in counts.items()]
        lines += ["  %s: area %d" % one for one in self.areas.items()]
        for title, found in (
            ("Overrides:", registry.overrides() + self.overrides),
            ("Missing:", self.missing),
            ("Failed:", ["%s: %s" % (source, error) for source, (_path, error) in self.failed.items()]),
        ):
            if found:
                lines += [title, *("  " + line for line in found)]
        return "\n".join(lines)


report = Report()


def start() -> None:
    """A boot begins."""
    global report
    report = Report()


def failed(source: str, path: str, error: Exception) -> None:
    """A code file or an area did not load. The caller reports the error itself
    through its boundary guard."""
    line = ("%s: %s" % (type(error).__name__, error)).splitlines()[0]
    report.failed[source] = (path, line)
    hooks.load_failed(source, line)


def missing(what: str) -> None:
    logger.error("%s", what)
    report.missing.append(what)
