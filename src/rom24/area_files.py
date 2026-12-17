"""The files of an area folder: one checked row for each thing.

src/areas/<name>/ holds area.json (one object) and rooms.json, mobiles.json,
objects.json, resets.json and shops.json (a list of rows each). A row has the
fields below. One with a default may be left out, and `dump` leaves it out.
Flags are lists of names (rom24.flags). An area, a room, a mob and an object
may have a "packs" part: each pack's own data (rom24.sections). A room, a mob
or an object with "__override__": true takes an earlier pack's place.
"""

from __future__ import annotations

import json
import re
from typing import TYPE_CHECKING, Annotated, Any, ClassVar, Literal, Self

from pydantic import Field, ValidationError, model_validator

from rom24 import merc, sections
from rom24.const import Row
from rom24.flags import (
    ActFlag,
    AffectFlag,
    ExitFlag,
    ExtraFlag,
    FormFlag,
    ImmFlag,
    Names,
    OffFlag,
    PartFlag,
    RoomFlag,
    WearFlag,
)

if TYPE_CHECKING:
    from collections.abc import Sequence

type Dice = Annotated[list[int], Field(min_length=3, max_length=3)]  # number, type, bonus


class AreaFileError(ValueError):
    """An area file holds something wrong. The text names the file and each
    row and field."""


class ExtraDescrRow(Row):
    """One extra description of a room or object: a keyword list and its text."""

    keyword: str
    description: str


class AffectRow(Row):
    """A permanent affect of an object (stock load_objects "A" and "F")."""

    location: int  # merc.APPLY_*
    modifier: int
    level: int
    where: int = merc.TO_OBJECT
    bitvector: int = 0  # flags of the family `where` names


class Thing(Row):
    """A row that may hold pack sections. They are checked with it."""

    KIND: ClassVar[sections.Kind]
    packs: dict[str, Any] = {}

    @model_validator(mode="after")
    def _check_packs(self) -> Self:
        if self.packs:
            sections.read(self.KIND, self.packs)
        return self


class Numbered(Thing):
    """A room, a mob or an object. With "__override__": true it takes the place
    of the one an earlier pack has with that vnum, as a table's row does: it
    stands in that area, and that area's resets make it."""

    vnum: int
    override: bool = Field(default=False, alias="__override__")


class AreaRow(Thing):
    """The area.json row: name, credits, file name, load order and the vnum range."""

    KIND = "area"
    name: str
    credits: str
    file_name: str
    index: int  # areas load in this order
    min_vnum: int
    max_vnum: int


class ExitRow(Row):
    """One exit of a room: where it goes, its words, its key and its door flags."""

    to: int | None  # a room's vnum
    description: str = ""
    keyword: str = ""
    key: int = -1  # an object's vnum: -1 is no lock, 0 a key nothing matches
    flags: Annotated[ExitFlag, Names(ExitFlag)] = ExitFlag(0)


class ExitRows(Row):
    """The six exits of a room. An exit that is not there is None."""

    north: ExitRow | None = None
    east: ExitRow | None = None
    south: ExitRow | None = None
    west: ExitRow | None = None
    up: ExitRow | None = None
    down: ExitRow | None = None


class RoomRow(Numbered):
    """A room row (rooms.json): its text, sector, flags, rates, exits and extra descriptions."""

    KIND = "room"
    name: str
    description: str
    sector_type: int
    room_flags: Annotated[RoomFlag, Names(RoomFlag)] = RoomFlag(0)
    heal_rate: int = 100
    mana_rate: int = 100
    owner: str = ""
    clan: str | None = None
    exits: ExitRows = ExitRows()
    extra_descr: list[ExtraDescrRow] = []


class MobRow(Numbered):
    """A mob row (mobiles.json): its text, race, level, dice, flags and shop-less stats."""

    KIND = "mob"
    name: str
    short_descr: str
    long_descr: str
    description: str
    race: str
    sex: int
    level: int
    alignment: int = 0
    group: int = 0
    act: Annotated[ActFlag, Names(ActFlag)]
    affected_by: Annotated[AffectFlag, Names(AffectFlag)] = AffectFlag(0)
    off_flags: Annotated[OffFlag, Names(OffFlag)] = OffFlag(0)
    imm_flags: Annotated[ImmFlag, Names(ImmFlag)] = ImmFlag(0)
    res_flags: Annotated[ImmFlag, Names(ImmFlag)] = ImmFlag(0)
    vuln_flags: Annotated[ImmFlag, Names(ImmFlag)] = ImmFlag(0)
    form: Annotated[FormFlag, Names(FormFlag)] = FormFlag(0)
    parts: Annotated[PartFlag, Names(PartFlag)] = PartFlag(0)
    hitroll: int = 0
    hit_dice: Dice
    mana_dice: Dice
    dam_dice: Dice
    dam_type: int
    armor: Annotated[list[int], Field(min_length=4, max_length=4)]
    start_pos: int
    default_pos: int
    wealth: int = 0
    size: int
    material: str = "0"
    spec_fun: str | None = None


class ObjectRow(Numbered):
    """An object row (objects.json): its text, type, flags, five values and affects."""

    KIND = "object"
    name: str
    short_descr: str
    description: str
    material: str = ""
    item_type: str
    extra_flags: Annotated[ExtraFlag, Names(ExtraFlag)] = ExtraFlag(0)
    wear_flags: Annotated[WearFlag, Names(WearFlag)] = WearFlag(0)
    value: Annotated[list[int | str], Field(min_length=5, max_length=5)]
    level: int
    weight: int
    cost: int
    condition: int = 100
    affects: list[AffectRow] = []
    extra_descr: list[ExtraDescrRow] = []


class ResetRow(Row):
    """A reset row (resets.json): a command letter M, O, P, G, E, D or R and its arguments."""

    command: Literal["M", "O", "P", "G", "E", "D", "R"]
    arg1: int
    arg2: int
    arg3: int
    arg4: int = 0
    slot: str = ""  # "E": a pack's place to wear it (api.wear_slot), where arg3 has no number for it

    @model_validator(mode="after")
    def _check_door(self) -> Self:
        """Stock load_resets stops at "'D': exit %d not door" and "'R': bad
        exit %d"."""
        if self.command in "DR" and not 0 <= self.arg2 <= (5 if self.command == "D" else 6):
            raise ValueError("arg2 of a %r reset is %d, which is no door" % (self.command, self.arg2))
        return self


class ShopRow(Row):
    """A shop row (shops.json): the keeper's vnum, what it buys, its prices and open hours."""

    keeper: int  # the mob's vnum
    buy_type: list[int] = []
    profit_buy: int
    profit_sell: int
    open_hour: int
    close_hour: int


class HelpRow(Row):
    """A help row: the keywords, the level needed to read it and its text."""

    keyword: str
    level: int
    text: str


class SocialRow(Row):
    """None is a message the social does not have."""

    name: str
    char_no_arg: str | None = None
    others_no_arg: str | None = None
    char_found: str | None = None
    others_found: str | None = None
    vict_found: str | None = None
    char_not_found: str | None = None
    char_auto: str | None = None
    others_auto: str | None = None


def dump(row: Row) -> dict[str, Any]:
    """A row as its file holds it."""
    return row.model_dump(mode="json", exclude_defaults=True, by_alias=True)


# A list of numbers and short names, as json.dumps breaks it over lines.
_SHORT_LIST = re.compile(r'\[\n *((?:(?:-?\d+|"[\w ]*"),\n *)*(?:-?\d+|"[\w ]*"))\n *\]')


def save(path: str, rows: Sequence[Row] | Row) -> None:
    """Write a file that `load` reads: a list of rows, or one object."""
    data = dump(rows) if isinstance(rows, Row) else [dump(row) for row in rows]
    text = json.dumps(data, indent=1, ensure_ascii=False)
    with open(path, "w", encoding="utf-8") as fp:
        fp.write(_SHORT_LIST.sub(lambda found: "[%s]" % re.sub(r",\n *", ", ", found[1]), text) + "\n")


def load[R: Row](path: str, cls: type[R]) -> list[R]:
    """Read and check every row of a file. A file that holds one object, not
    a list, gives one row. AreaFileError tells of every mistake at once."""
    try:
        with open(path, encoding="utf-8") as fp:
            data = json.load(fp)
    except (ValueError, OSError) as exc:
        raise AreaFileError("bad area file %s: %s" % (path, exc)) from exc
    rows: list[R] = []
    mistakes: list[str] = []
    for number, one in enumerate(data if isinstance(data, list) else [data]):
        label = "row %s" % (one.get("vnum", number) if isinstance(one, dict) else number)
        try:
            rows.append(cls.model_validate(one))
        except ValidationError as exc:
            mistakes += [label + sections.mistake(error) for error in exc.errors()]
    if mistakes:
        raise AreaFileError("bad area file %s: %s" % (path, "\n".join(mistakes)))
    return rows
