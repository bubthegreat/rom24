"""Pack sections: the data a pack keeps on a thing, saved in its own part.

A player, a room or a mob has a fixed set of core fields. A pack that needs
more declares them as a section:

    @api.section("player", "mypack")
    class MypackPlayer(api.Section):
        guild_rank: str = ""

Every player then has ``ch.packs["mypack"]``, a MypackPlayer, and its file holds
``"packs": {"mypack": {"guild_rank": "knight"}}``. While the pack is off its data is
kept as it was read, and written back unchanged.

An affect (handler_game.AFFECT_DATA) has sections too, of the kind "affect":
``paf.packs["mypack"]``. They are saved with the affects of a player, a pet and an
object, and a copy of an affect gets a copy of them.

A pack that renames or drops a field must still read the old files: give the
class a pydantic ``model_validator(mode="before")`` that fixes the old data.
"""

from __future__ import annotations

import json
from typing import TYPE_CHECKING, Any, Literal

from pydantic import BaseModel, ConfigDict, ValidationError

from rom24 import registry

if TYPE_CHECKING:
    from collections.abc import Callable

    from pydantic_core import ErrorDetails

type Kind = Literal["area", "room", "mob", "object", "player", "affect"]


class SectionError(ValueError):
    """A section's class, or the data saved for it, is wrong."""


class Section(BaseModel):
    """The base of every pack section. Its fields are checked when they are
    read and when they are set. Each needs a default: things made before the
    pack came have nothing saved."""

    model_config = ConfigDict(extra="forbid", strict=True, validate_assignment=True, validate_default=True)


SECTIONS: registry.Kind[tuple[Kind, str], type[Section]] = registry.Kind("section", {})


def section[S: Section](kind: Kind, pack: str, override: bool = False) -> Callable[[type[S]], type[S]]:
    """Register a pack's section of one kind of thing (a class decorator)."""

    def register(cls: type[S]) -> type[S]:
        for name, field in cls.model_fields.items():
            if field.is_required():
                raise SectionError("%s: field %r has no default" % (cls.__name__, name))
        try:
            cls()
        except ValidationError as exc:
            raise SectionError("%s: a wrong default%s" % (cls.__name__, mistake(exc.errors()[0]))) from exc
        SECTIONS.add((kind, pack), cls, override)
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
    for (a_kind, pack), cls in SECTIONS.table.items():
        if a_kind == kind:
            held[pack] = _checked(pack, cls, saved.get(pack, {}))
    return held


def _checked[S: Section](pack: str, cls: type[S], data: object) -> S:
    """A section from its JSON form. As JSON, not as Python values: a list
    then stands for a set or a tuple, and a text for a date."""
    try:
        return cls.model_validate_json(json.dumps(data))
    except ValidationError as exc:
        told = "\n".join("section %r%s" % (pack, mistake(error)) for error in exc.errors())
        raise SectionError(told) from exc


def write(held: dict[str, Any]) -> dict[str, Any]:
    """The "packs" part of a file. A section that holds only defaults is left
    out. One that `read` would refuse raises SectionError, so the old file
    stays."""
    saved: dict[str, Any] = {}
    for pack, data in held.items():
        if not isinstance(data, Section):
            saved[pack] = data
        elif form := data.model_dump(mode="json", exclude_defaults=True, warnings=False):
            _checked(pack, type(data), form)
            saved[pack] = form
    return saved
