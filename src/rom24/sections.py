"""Pack sections: the data a pack keeps on a thing, saved in its own part.

A player, a room or a mob has a fixed set of core fields. A pack that needs
more declares them as a section:

    @api.section("player", "kbk")
    class KbkPlayer(api.Section):
        cabal: str = ""

Every player then has ``ch.packs["kbk"]``, a KbkPlayer, and its file holds
``"packs": {"kbk": {"cabal": "knight"}}``. While the pack is off its data is
kept as it was read, and written back unchanged.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Literal

from pydantic import BaseModel, ConfigDict, ValidationError

if TYPE_CHECKING:
    from collections.abc import Callable

    from pydantic_core import ErrorDetails

type Kind = Literal["area", "room", "mob", "object", "player"]


class SectionError(ValueError):
    """A section's class, or the data saved for it, is wrong."""


class Section(BaseModel):
    """The base of every pack section. Its fields are checked when they are
    read and when they are set. Each needs a default: things made before the
    pack came have nothing saved."""

    model_config = ConfigDict(extra="forbid", strict=True, validate_assignment=True)


# Each kind and pack to its class.
_sections: dict[tuple[Kind, str], type[Section]] = {}


def section[S: Section](kind: Kind, pack: str) -> Callable[[type[S]], type[S]]:
    """Register a pack's section of one kind of thing (a class decorator)."""

    def register(cls: type[S]) -> type[S]:
        for name, field in cls.model_fields.items():
            if field.is_required():
                raise SectionError("%s: field %r has no default" % (cls.__name__, name))
        known = _sections.setdefault((kind, pack), cls)
        if known is not cls:
            raise SectionError(
                "pack %r already has a %s section: %s, so not %s" % (pack, kind, known.__name__, cls.__name__)
            )
        return cls

    return register


def mistake(error: ErrorDetails) -> str:
    """One pydantic error as ", field 'aff': AffectFlag has no flag 'nope'"."""
    field = ".".join(str(part) for part in error["loc"])
    reason = error["msg"].removeprefix("Value error, ")
    return (", field %r: %s" % (field, reason)) if field else ": %s" % reason


def read(kind: Kind, saved: dict[str, Any]) -> dict[str, Any]:
    """The sections of one thing, from the "packs" part of its file: a pack's
    as its class, with defaults when nothing is saved, and the data of a pack
    that is off as it is."""
    held = dict(saved)
    for (a_kind, pack), cls in _sections.items():
        if a_kind != kind:
            continue
        try:
            held[pack] = cls.model_validate(saved.get(pack, {}))
        except ValidationError as exc:
            told = "\n".join("section %r%s" % (pack, mistake(error)) for error in exc.errors())
            raise SectionError(told) from exc
    return held


def write(held: dict[str, Any]) -> dict[str, Any]:
    """The "packs" part of a file. A section that holds only defaults is left
    out."""
    saved = {
        pack: data.model_dump(mode="json", exclude_defaults=True) if isinstance(data, Section) else data
        for pack, data in held.items()
    }
    return {pack: data for pack, data in saved.items() if data != {} or not isinstance(held[pack], Section)}
