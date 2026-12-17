"""Load the world from the area folders (src/areas/<name>/; see area_files).

For each area: check every file, register the templates, build the live Area,
make each room, give the area its resets, and link each shop to its keeper.
Then db.boot_db resets the areas (``area_update``) and links the exits
(``setup_exits``).
"""

from __future__ import annotations

import copy
import logging
import os
from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal, NamedTuple, cast

from rom24 import (
    area_files,
    const,
    instance,
    loading,
    merc,
    object_creator,
    packs,
    registry,
    sections,
    special,
)

if TYPE_CHECKING:
    from collections.abc import Callable, Mapping, Sequence

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.world_classes import Area, ExtraDescrData

logger = logging.getLogger(__name__)


def _area_row(folder: str) -> area_files.AreaRow:
    path = os.path.join(folder, "area.json")
    rows = area_files.load(path, area_files.AreaRow)
    if len(rows) != 1:
        raise area_files.AreaFileError("bad area file %s: expected one object, not %d" % (path, len(rows)))
    return rows[0]


def _area_dirs(areas_dir: str) -> list[str]:
    """Each area folder, in the order of the areas' index (stock area.lst).
    One whose index cannot be read comes first: load_area tells why."""
    dirs: dict[str, int] = {}
    for name in sorted(os.listdir(areas_dir)):
        folder = os.path.join(areas_dir, name)
        if os.path.isdir(folder) and not name.startswith(("_", ".")):
            try:
                dirs[folder] = _area_row(folder).index
            except area_files.AreaFileError:
                dirs[folder] = -1
    return sorted(dirs, key=dirs.__getitem__)


def read_globals() -> Callable[[], None]:
    """Read and check the helps and socials of each folder of areas that has
    some. A later pack's helps are found first, and its socials take the place
    of those of the same name. Returns the function that puts them in the game."""
    # Imported here, as world_classes is in make_area.
    from rom24.handler_game import HELP_DATA, SOCIAL_DATA

    helps: list[area_files.HelpRow] = []
    socials: dict[str, area_files.SocialRow] = {}
    for root in area_roots():
        path = os.path.join(root, "_global", "helps.json")
        if os.path.isfile(path):
            helps = area_files.load(path, area_files.HelpRow) + helps
        path = os.path.join(root, "_global", "socials.json")
        if os.path.isfile(path):
            socials.update({row.name: row for row in area_files.load(path, area_files.SocialRow)})
    # A keyword of "greeting" (str_cmp: any case) is the login greeting.
    if not any(row.keyword.lower() == "greeting" for row in helps):
        raise ValueError("no pack that is on has a help with the keyword 'greeting', which a new connection sees")

    def swap() -> None:
        # Stock db.c load_helps (428-455): each help joins the end of the list
        # in file order (do_help walks it), and two may share a keyword.
        merc.help_list.clear()
        merc.greeting_list.clear()
        for row in helps:
            h = HELP_DATA()
            h.keyword, h.level, h.text = row.keyword, row.level, row.text
            merc.help_list.append(h)
            if h.keyword.lower() == "greeting":
                merc.greeting_list.append(h)

        merc.social_list.clear()
        for social_row in socials.values():
            social = SOCIAL_DATA()
            social.__dict__.update(dict(social_row))
            merc.social_list.append(social)

    return swap


def _extra_descr(rows: list[area_files.ExtraDescrRow]) -> list[ExtraDescrData]:
    from rom24.world_classes import ExtraDescrData

    return [ExtraDescrData(keyword=row.keyword, description=row.description) for row in rows]


def _room(row: area_files.RoomRow, area: str) -> Room:
    from rom24 import handler_room, world_classes

    exits = [
        world_classes.Exit(
            to_room_vnum=door.to, description=door.description, keyword=door.keyword, key=door.key, exit_info=door.flags
        )
        if door is not None
        else None
        for door in (getattr(row.exits, name) for name in merc.dir_name)
    ]
    return handler_room.Room(
        **row.model_dump(exclude={"exits", "extra_descr", "packs", "room_flags", "override"}),
        area=area,
        room_flags=int(row.room_flags),
        exit=exits,
        extra_descr=_extra_descr(row.extra_descr),
        packs=sections.read("room", row.packs),
    )


def _mob(row: area_files.MobRow, area: str) -> Npc:
    from rom24 import handler_npc

    fields = {name: getattr(row, name) for name in type(row).model_fields if name not in ("race", "packs", "override")}
    return handler_npc.Npc(**fields, _race=row.race, area=area, packs=sections.read("mob", row.packs))


def _object(row: area_files.ObjectRow, area: str) -> Items:
    from rom24 import handler_game, handler_item

    fields = {
        name: getattr(row, name)
        for name in type(row).model_fields
        if name not in ("affects", "extra_descr", "packs", "override")
    }
    # Type -1 and duration -1: the object's own, which no spell made and
    # which never ends (stock db2.c load_objects).
    affected = [handler_game.AFFECT_DATA(type=-1, duration=-1, valid=True, **dict(affect)) for affect in row.affects]
    return handler_item.Items(
        **fields,
        area=area,
        affected=affected,
        extra_descr=_extra_descr(row.extra_descr),
        packs=sections.read("object", row.packs),
    )


@dataclass
class AreaRows:
    """An area folder's files, read and checked."""

    folder: str
    owner: str  # what its sources start with: "areas/midgaard"
    area: area_files.AreaRow
    rooms: list[area_files.RoomRow]
    mobs: list[area_files.MobRow]
    objects: list[area_files.ObjectRow]
    resets: list[area_files.ResetRow]
    shops: list[area_files.ShopRow]


loaded: dict[str, str] = {}  # the owner of each area in the game to its name
roots: list[str] = []  # what the owners start with, for each pack with areas in the game

type Kind = Literal["room", "mob", "object"]


class Layer(NamedTuple):
    """One area's row of a vnum, and for a mob the shop that area gives it."""

    owner: str
    row: area_files.Numbered
    shop: area_files.ShopRow | None = None


# Each vnum's rows: the area that has it, then each pack that overrides it, in
# load order. The last one is in the game, and stands in the first one's area.
layers: dict[Kind, dict[int, list[Layer]]] = {"room": {}, "mob": {}, "object": {}}


def _rank(owner: str) -> int:
    """The place of an area's pack among those with areas, in load order."""
    root = owner.rpartition("/")[0]
    return roots.index(root) if root in roots else len(roots)


def overrides() -> list[str]:
    """Each vnum that a pack overrides: whose row counts, and over whose."""
    return [
        "%s %d: %s" % (kind, vnum, " over ".join(layer.owner for layer in reversed(held)))
        for kind, vnums in layers.items()
        for vnum, held in vnums.items()
        if len(held) > 1
    ]


def read_area(folder: str, owner: str) -> AreaRows:
    """Read and check an area's rows. Its code is loaded before: a section it
    adds checks them. AreaFileError tells of every mistake."""

    def rows[R: area_files.Row](name: str, cls: type[R]) -> list[R]:
        return area_files.load(os.path.join(folder, name + ".json"), cls)

    found = AreaRows(
        folder,
        owner,
        _area_row(folder),
        rows("rooms", area_files.RoomRow),
        rows("mobiles", area_files.MobRow),
        rows("objects", area_files.ObjectRow),
        rows("resets", area_files.ResetRow),
        rows("shops", area_files.ShopRow),
    )
    _check_vnums(found)
    return found


def _check_vnums(found: AreaRows) -> None:
    """Stock db.c stops at "vnum %d duplicated" (load_rooms, load_mobiles,
    load_objects). A row that says so may take the place of an earlier pack's."""
    told: list[str] = []
    own = loaded.get(found.owner)  # its old version may be in the game
    if found.area.name in instance.area_templates and found.area.name != own:
        told.append("another area has the name %r" % found.area.name)
    kinds: tuple[tuple[str, Kind, Sequence[area_files.Numbered], Mapping[int, Room | Npc | Items]], ...] = (
        ("rooms", "room", found.rooms, instance.room_templates),
        ("mobiles", "mob", found.mobs, instance.npc_templates),
        ("objects", "object", found.objects, instance.item_templates),
    )
    for file, kind, rows, templates in kinds:
        seen: set[int] = set()
        for row in rows:
            if row.override:
                held = layers[kind].get(row.vnum)
                if not held or row.vnum not in templates or _rank(held[0].owner) >= _rank(found.owner):
                    told.append("%s.json: vnum %d has __override__, and no earlier pack has it" % (file, row.vnum))
            elif row.vnum in templates and templates[row.vnum].area != own:
                told.append("%s.json: vnum %d is in area %r already" % (file, row.vnum, templates[row.vnum].area))
            if row.vnum in seen:
                told.append("%s.json: vnum %d twice" % (file, row.vnum))
            seen.add(row.vnum)
    mobs = {row.vnum for row in found.mobs}
    told += [
        "shops.json: keeper %d is no mob of this area" % shop.keeper for shop in found.shops if shop.keeper not in mobs
    ]
    if told:
        raise area_files.AreaFileError("bad area %s: %s" % (found.folder, "\n".join(told)))


def _missing(area: str, found: AreaRows) -> list[str]:
    """What the rows name and nothing loaded has. The game goes on: the mob has
    no special or is a human, and the spell does nothing."""
    wants: dict[str, list[int]] = {}
    for mob in found.mobs:
        if mob.spec_fun and mob.spec_fun not in special.spec_table:
            wants.setdefault("no loaded code has special procedure %r (mobs %%s)" % mob.spec_fun, []).append(mob.vnum)
        if mob.race not in const.race_table:
            wants.setdefault("no table has race %r (mobs %%s)" % mob.race, []).append(mob.vnum)
    for row in found.objects:
        for value in (row.value[place] for place in _SPELL_VALUES.get(row.item_type, ())):
            if (
                isinstance(value, str)
                and value
                and (value not in const.skill_table or const.skill_table[value].spell_fun is const.SPELL_FUN_NULL)
            ):
                wants.setdefault("no loaded code has spell %r (objects %%s)" % value, []).append(row.vnum)
    return ["area %s: %s" % (area, text % ", ".join(str(vnum) for vnum in vnums)) for text, vnums in wants.items()]


def dropped(found: AreaRows) -> dict[Kind, list[int]]:
    """What the area's old version overrides and this one does not."""
    kept: dict[Kind, set[int]] = {
        "room": {row.vnum for row in found.rooms},
        "mob": {row.vnum for row in found.mobs},
        "object": {row.vnum for row in found.objects},
    }
    return {
        kind: [
            vnum
            for vnum, held in layers[kind].items()
            if vnum not in kept[kind] and found.owner in [one.owner for one in held[1:]]
        ]
        for kind in layers
    }


def _lay(kind: Kind, found: AreaRows, rows: Sequence[area_files.Numbered]) -> list[int]:
    """Put the area's rows among the layers, and take out those it overrides no
    more. Returns the vnums whose template must be made again."""
    gone = dropped(found)[kind]
    for vnum in gone:
        layers[kind][vnum] = [layer for layer in layers[kind][vnum] if layer.owner != found.owner]
    shops = {shop.keeper: shop for shop in found.shops} if kind == "mob" else {}
    for row in rows:
        new = Layer(found.owner, row, shops.get(row.vnum))
        held = layers[kind].get(row.vnum, [])
        above = [layer for layer in held[1:] if layer.owner != found.owner]
        if row.override:
            layers[kind][row.vnum] = [held[0], *sorted([*above, new], key=lambda layer: _rank(layer.owner))]
        else:
            layers[kind][row.vnum] = [new, *above]
    return [*gone, *(row.vnum for row in rows)]


def _put_room(vnum: int, live: Area) -> None:
    """The room as its last layer says it, live in its first one's area."""
    held = layers["room"][vnum]
    room = _room(cast("area_files.RoomRow", held[-1].row), loaded[held[0].owner])
    old = instance.room_templates.get(vnum)
    instance.room_templates[vnum] = room
    if old is None:
        object_creator.create_room(room).environment = live.instance_id
        return
    for number in instance.instances_by_room[vnum]:
        _renew(instance.rooms[number], old, room, set(area_files.RoomRow.model_fields) - {"packs", "exits", "override"})


def _put_mob(vnum: int) -> None:
    """The mob as its last layer says it, with the last shop a layer gives it."""
    from rom24 import world_classes

    held = layers["mob"][vnum]
    mob = _mob(cast("area_files.MobRow", held[-1].row), loaded[held[0].owner])
    if vnum in instance.npc_templates:
        mob.killed = instance.npc_templates[vnum].killed
    shops = [layer.shop for layer in held if layer.shop]
    if shops:
        mob.pShop = world_classes.Shop(
            **shops[-1].model_dump(exclude={"buy_type"}), buy_type=dict(enumerate(shops[-1].buy_type))
        )
    instance.npc_templates[vnum] = mob


def make_area(found: AreaRows) -> Area:
    """Put an area in the game, or its new version in the place of the old one
    (rom24.reload does the rest of that). Returns the live area."""
    # world_classes is imported here: at the top, when this module was the
    # first engine module imported, it started the cycle world_classes ->
    # environment -> handler_game -> ... -> handler_room, which subclasses
    # environment.Environment before it exists (tests/tools/test_import_all.py).
    # object_creator, above, imports the engine in a working order.
    from rom24 import world_classes

    template = world_classes.Area(
        **found.area.model_dump(exclude={"packs"}), packs=sections.read("area", found.area.packs)
    )
    name = template.name
    old_area = instance.area_templates.get(name)
    instance.area_templates[name] = template
    loaded[found.owner] = name
    if old_area is None:
        live = world_classes.Area(template)  # live instance -> instance.areas
    else:
        live = instance.areas[instance.instances_by_area[name][0]]
        _renew(live, old_area, template, set(area_files.AreaRow.model_fields) - {"packs"})

    for vnum in _lay("room", found, found.rooms):
        _put_room(vnum, live)
    for vnum in _lay("mob", found, found.mobs):
        _put_mob(vnum)
    loading.missing(found.owner, _missing(name, found))
    for vnum in _lay("object", found, found.objects):
        held = layers["object"][vnum]
        instance.item_templates[vnum] = _object(cast("area_files.ObjectRow", held[-1].row), loaded[held[0].owner])
    live.reset_list = [world_classes.Reset(area=name, **dict(reset)) for reset in found.resets]
    return live


def _renew(live: Area | Room, old: Area | Room, new: Area | Room, fields: set[str]) -> None:
    """Give a live area or room what its new template says. Its pack data is
    the game's, unless the area files changed it."""
    for field in fields:
        setattr(live, field, copy.deepcopy(getattr(new, field)))
    if sections.write(old.packs) != sections.write(new.packs):
        live.packs = copy.deepcopy(new.packs)


def load_area(folder: str, owner: str | None = None) -> Area:
    """Load one area folder: its code, then its rows. Every file is checked
    before the first thing is made, so an area that is wrong leaves nothing."""
    owner = owner or "areas/" + os.path.basename(folder)
    packs.load_code(packs.folder_files(folder, owner))
    try:
        found = read_area(folder, owner)
    except area_files.AreaFileError:
        registry.change([], gone=registry.files_of(owner))
        raise
    live = make_area(found)
    for row in found.rooms:
        if row.override:  # its room was made from the earlier row; db.boot_db joins the exits
            for number in instance.instances_by_room[row.vnum]:
                instance.rooms[number].exit = copy.deepcopy(instance.room_templates[row.vnum].exit)
    return live


def area_roots() -> dict[str, str]:
    """The folder of area folders of each pack that is on, and what its areas'
    sources start with. A pack may replace all that came before."""
    roots: dict[str, str] = {}
    for pack in packs.active():
        if "areas" in pack.replaces:
            roots.clear()
        if os.path.isdir(pack.areas):
            roots[pack.areas] = "areas" if pack.name == "core" else pack.name + "/areas"
    return roots


# Which of an object's values name spells, by its type.
_SPELL_VALUES = {
    **dict.fromkeys((merc.ITEM_SCROLL, merc.ITEM_POTION, merc.ITEM_PILL), (1, 2, 3, 4)),
    **dict.fromkeys((merc.ITEM_WAND, merc.ITEM_STAFF), (3,)),
}
# Where the engine itself puts characters.
NEEDED = (merc.ROOM_VNUM_LIMBO, merc.ROOM_VNUM_TEMPLE, merc.ROOM_VNUM_SCHOOL)


def area_folders() -> dict[str, str]:
    """Each area folder of the packs that are on, in load order, and its owner."""
    return {
        folder: "%s/%s" % (owner, os.path.basename(folder))
        for root, owner in area_roots().items()
        for folder in _area_dirs(root)
    }


def load_areas_json() -> None:
    """Load every area of the packs that are on. One that is wrong is left out
    and reported; the world has a hole there."""
    for owner in loaded:
        registry.change([], gone=registry.files_of(owner))  # an area that is gone must leave nothing
    loaded.clear()
    for held in layers.values():
        held.clear()
    roots[:] = area_roots().values()
    for folder, owner in area_folders().items():
        try:
            load_area(folder, owner)
        except area_files.AreaFileError as exc:
            loading.failed("load_area", owner, folder, exc)
    for vnum in NEEDED:
        if vnum not in instance.room_templates:
            raise ValueError("no area that loaded has room %d, where the game puts characters" % vnum)

    count_resets()
    read_globals()()


def count_resets() -> None:
    """Stock db.c load_resets 792-808: each 'O', 'P', 'G' and 'E' reset adds
    one to its object's reset_num (ostat's "Resets:")."""
    for template in instance.item_templates.values():
        template.reset_num = 0
    for area in instance.areas.values():
        for reset in area.reset_list:
            if reset.command in ("O", "P", "G", "E") and reset.arg1 in instance.item_templates:
                instance.item_templates[reset.arg1].reset_num += 1
