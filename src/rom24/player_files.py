"""The files of one character, in <players>/<initial>/<Name>/.

login.json is what the login prompt needs, player.json the character, and
inventory/<id>-item.json each object it carries, those in containers too. Each
is one checked row. A field equal to its default is left out. Flags are lists
of names (rom24.flags), and "packs" holds each pack's own data
(rom24.sections).

Every file says "format": 2. One that does not was written before 2026-12-12:
the game does not read it. tools/convert_players.py turns it into this form.
"""

from __future__ import annotations

import json
from typing import Annotated, Any, Literal

from pydantic import Field, ValidationError

from rom24 import atomic_file, merc, sections
from rom24.area_files import ExtraDescrRow, Thing, dump
from rom24.const import Row
from rom24.flags import ActFlag, AffectFlag, CommFlag, ExtraFlag, Names, PlrFlag, WearFlag, WizFlag

FORMAT = 2
CONVERT = "python tools/convert_players.py <old folder> <new folder>"

type Stats = Annotated[list[int], Field(min_length=merc.MAX_STATS, max_length=merc.MAX_STATS)]
type Four = Annotated[list[int], Field(min_length=4, max_length=4)]


class PlayerFileError(ValueError):
    """A player file holds something wrong, or would. The text names the file
    and each field."""


class OldFileError(PlayerFileError):
    """A player file in the form the game wrote before 2026-12-12."""


class File(Row):
    """Every player file starts with its form's number."""

    format: Literal[2]


class AffectFile(Thing):
    """One affect of a character or an object (stock "Affc"), with the
    affect's pack sections."""

    KIND = "affect"
    type: str | int  # a skill's name; 0 is stock's sn 0
    where: int = 0
    level: int = 0
    duration: int = 0
    location: int = 0
    modifier: int = 0
    bitvector: int = 0  # flags of the family `where` names


class LoginFile(File):
    """The part of a player's file that login needs: name, password hash, authenticator secret, immortal,
    denied (PLR_DENY) and permit (PLR_PERMIT) marks, the instance id and the last login and logout times."""

    name: str
    pwd: str
    auth: str | None = None  # the authenticator's secret
    is_immortal: bool = False
    is_banned: bool = False  # PLR_DENY
    is_permit: bool = False  # PLR_PERMIT
    id: int  # the character's instance id
    last_login: float | None = None
    last_logout: float | None = None


class ObjectFile(File, Thing):
    """Stock save.c fwrite_obj. A field that is None is as in the object's
    index (stock writes those only when they differ)."""

    KIND = "object"
    vnum: int
    id: int  # its instance id, and its file's name
    contents: list[int] = []  # the ids of the objects in it, newest first
    name: str | None = None
    short_descr: str | None = None
    description: str | None = None
    extra_flags: Annotated[ExtraFlag, Names(ExtraFlag, saved=True)] | None = None
    wear_flags: Annotated[WearFlag, Names(WearFlag, saved=True)] | None = None
    item_type: str | None = None
    weight: int | None = None
    level: int | None = None
    value: Annotated[list[int | str], Field(min_length=5, max_length=5)] | None = None
    condition: int = 0
    cost: int = 0
    timer: int = 0
    enchanted: bool = False
    affects: list[AffectFile] = []
    extra_descr: list[ExtraDescrRow] = []  # its own; its index's are in the area
    packs: dict[str, Any] | None = None  # ty: ignore[incompatible-attribute-override] None: as in its index


class PetFile(Thing):
    """Stock save.c fwrite_pet. A field that is None was not written: the pet
    keeps what a new mob of its index has."""

    KIND = "mob"
    vnum: int
    name: str
    logoff: int
    short_descr: str | None = None
    long_descr: str | None = None
    description: str | None = None
    race: str | None = None
    clan: str | None = None
    sex: int
    level: int | None = None
    hit: int
    max_hit: int
    mana: int
    max_mana: int
    move: int
    max_move: int
    gold: int | None = None
    silver: int | None = None
    exp: int | None = None
    act: Annotated[ActFlag, Names(ActFlag, saved=True)] | None = None
    affected_by: Annotated[AffectFlag, Names(AffectFlag, saved=True)] | None = None
    comm: Annotated[CommFlag, Names(CommFlag, saved=True)] | None = None
    position: int
    saving_throw: int | None = None
    alignment: int | None = None
    hitroll: int | None = None
    damroll: int | None = None
    armor: Four
    perm_stat: Stats
    mod_stat: Stats
    affects: list[AffectFile] = []


class PlayerFile(File, Thing):
    """Stock save.c fwrite_char."""

    KIND = "player"
    name: str
    id: int  # its instance id
    pc_id: int  # stock "Id"
    pwd: str
    auth: str | None = None
    short_descr: str = ""
    long_descr: str = ""
    description: str = ""
    prompt: str
    lines: int = merc.PAGELEN
    race: str
    clan: str | None = None
    sex: int
    guild: str
    level: int
    trust: int = 0
    played: int = 0
    room: int | None = None  # a vnum
    hit: int
    max_hit: int
    mana: int
    max_mana: int
    move: int
    max_move: int
    gold: int = 0
    silver: int = 0
    exp: int = 0
    act: Annotated[PlrFlag, Names(PlrFlag, saved=True)]
    affected_by: Annotated[AffectFlag, Names(AffectFlag, saved=True)] = AffectFlag(0)
    comm: Annotated[CommFlag, Names(CommFlag, saved=True)]
    wiznet: Annotated[WizFlag, Names(WizFlag, saved=True)] = WizFlag(0)
    invis_level: int = 0
    incog_level: int = 0
    position: int
    practice: int = 0
    train: int = 0
    saving_throw: int = 0
    alignment: int = 0
    hitroll: int = 0
    damroll: int = 0
    armor: Four
    wimpy: int = 0
    dampen: bool = False
    perm_stat: Stats
    mod_stat: Stats
    bamfin: str = ""
    bamfout: str = ""
    title: str = ""
    points: int = 0
    true_sex: int = 0
    last_level: int = 0
    perm_hit: int = 0
    perm_mana: int = 0
    perm_move: int = 0
    condition: Four
    alias: list[Annotated[list[str], Field(min_length=2, max_length=2)]] = []  # [name, what it stands for]
    learned: dict[str, int] = {}
    groups: list[str] = []
    last_note: int = 0
    last_idea: int = 0
    last_penalty: int = 0
    last_news: int = 0
    last_changes: int = 0
    last_login: float | None = None
    last_logout: float | None = None
    logoff: int  # when it was saved
    affects: list[AffectFile] = []  # newest first
    inventory: list[int] = []  # the ids of the objects it carries, newest first
    waiting: list[int] = []  # the ids of those that no pack or area which is on has; they come back with it
    worn: dict[str, int] = {}  # a slot's name to the id of the object in it
    pet: PetFile | None = None


def form(file: Row) -> str:
    """A file's text."""
    return json.dumps(dump(file), indent=1, ensure_ascii=False) + "\n"


def make[F: Row](cls: type[F], path: str, **fields: object) -> F:
    """A file's row from the engine's values, checked as `read` will check it.
    PlayerFileError names the file it was for and each wrong field."""
    try:
        return cls.model_validate(fields)
    except ValidationError as exc:
        raise _error(path, "cannot be written", exc) from exc


def write(path: str, file: File) -> None:
    """Write a file whole, or leave the old one."""
    atomic_file.write_text(path, form(file))


def is_old(data: object) -> bool:
    """Is this file from before the forms were numbered?"""
    return isinstance(data, dict) and "format" not in data


def read[F: File](path: str, cls: type[F]) -> F:
    """Read the file at ``path`` as a ``cls``. Raises PlayerFileError if it is no JSON or does not fit
    the form, and OldFileError if it is in the old form (the message says how to convert it)."""
    with open(path, encoding="utf-8") as fp:
        try:
            data = json.load(fp)
        except ValueError as exc:
            raise PlayerFileError("%s is no JSON file: %s" % (path, exc)) from exc
    if is_old(data):
        raise OldFileError("%s is in the old form. Convert it: %s" % (path, CONVERT))
    try:
        return cls.model_validate(data)
    except ValidationError as exc:
        raise _error(path, "is wrong", exc) from exc


def _error(path: str, what: str, exc: ValidationError) -> PlayerFileError:
    told = "\n".join(sections.mistake(error).removeprefix(", ").removeprefix(": ") for error in exc.errors())
    return PlayerFileError("%s %s: %s" % (path, what, told))
