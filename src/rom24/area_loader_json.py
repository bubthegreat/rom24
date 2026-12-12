"""Load the world from the area folders (src/areas/<name>/; see area_files).

For each area: check every file, register the templates, build the live Area,
make each room, give the area its resets, and link each shop to its keeper.
Then db.boot_db resets the areas (``area_update``) and links the exits
(``setup_exits``).
"""

from __future__ import annotations

import logging
import os
from typing import TYPE_CHECKING

from rom24 import area_files, instance, loading, merc, object_creator, packs, registry, sections, settings, special

if TYPE_CHECKING:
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


def _load_globals(roots: list[str]) -> None:
    """The helps and socials of each folder of areas that has some. A later
    pack's helps are found first, and its socials take the place of those of
    the same name."""
    # Imported here, as world_classes is in load_area.
    from rom24.handler_game import HELP_DATA, SOCIAL_DATA

    helps: list[area_files.HelpRow] = []
    socials: dict[str, area_files.SocialRow] = {}
    for root in roots:
        path = os.path.join(root, "_global", "helps.json")
        if os.path.isfile(path):
            helps = area_files.load(path, area_files.HelpRow) + helps
        path = os.path.join(root, "_global", "socials.json")
        if os.path.isfile(path):
            socials.update({row.name: row for row in area_files.load(path, area_files.SocialRow)})
    # Stock db.c load_helps (428-455): each help joins the end of the list
    # in file order (do_help walks it), and two may share a keyword. A
    # keyword of "greeting" (str_cmp: any case) is the login greeting.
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
        **row.model_dump(exclude={"exits", "extra_descr", "packs", "room_flags"}),
        area=area,
        room_flags=int(row.room_flags),
        exit=exits,
        extra_descr=_extra_descr(row.extra_descr),
        packs=sections.read("room", row.packs),
    )


def _mob(row: area_files.MobRow, area: str) -> Npc:
    from rom24 import handler_npc

    fields = {name: getattr(row, name) for name in type(row).model_fields if name not in ("race", "packs")}
    return handler_npc.Npc(**fields, _race=row.race, area=area, packs=sections.read("mob", row.packs))


def _object(row: area_files.ObjectRow, area: str) -> Items:
    from rom24 import handler_game, handler_item

    fields = {
        name: getattr(row, name) for name in type(row).model_fields if name not in ("affects", "extra_descr", "packs")
    }
    # Type -1 and duration -1: the object's own, which no spell made and
    # which never ends (stock db2.c load_objects).
    affected = [
        handler_game.AFFECT_DATA(type=-1, duration=-1, valid=True, **dict(affect)) for affect in row.affects
    ]
    return handler_item.Items(
        **fields,
        area=area,
        affected=affected,
        extra_descr=_extra_descr(row.extra_descr),
        packs=sections.read("object", row.packs),
    )


def unload_code(owner: str) -> None:
    registry.change([], gone=[source for source in registry.sources() if source.startswith(owner + "/")])


def _check_vnums(
    folder: str,
    name: str,
    rooms: list[area_files.RoomRow],
    mobs: list[area_files.MobRow],
    objects: list[area_files.ObjectRow],
) -> None:
    """Stock db.c stops at "vnum %d duplicated" (load_rooms, load_mobiles,
    load_objects)."""
    told: list[str] = []
    if name in instance.area_templates:
        told.append("another area has the name %r" % name)
    for file, rows, templates in (
        ("rooms", rooms, instance.room_templates),
        ("mobiles", mobs, instance.npc_templates),
        ("objects", objects, instance.item_templates),
    ):
        seen: set[int] = set()
        for row in rows:
            if row.vnum in templates:
                told.append("%s.json: vnum %d is in area %r already" % (file, row.vnum, templates[row.vnum].area))
            elif row.vnum in seen:
                told.append("%s.json: vnum %d twice" % (file, row.vnum))
            seen.add(row.vnum)
    if told:
        raise area_files.AreaFileError("bad area %s: %s" % (folder, "\n".join(told)))


def load_area(folder: str, owner: str | None = None) -> Area:
    """Load one area folder: its code (a section it adds checks its rows), then
    its rows. Every file is checked before the first thing is made, so an area
    that is wrong leaves nothing behind."""
    # world_classes is imported here: at the top, when this module was the
    # first engine module imported, it started the cycle world_classes ->
    # environment -> handler_game -> ... -> handler_room, which subclasses
    # environment.Environment before it exists (tests/tools/test_import_all.py).
    # object_creator, above, imports the engine in a working order.
    from rom24 import world_classes

    def rows[R: area_files.Row](name: str, cls: type[R]) -> list[R]:
        return area_files.load(os.path.join(folder, name + ".json"), cls)

    owner = owner or "areas/" + os.path.basename(folder)
    packs.load_code(packs.folder_files(folder, owner))
    try:
        area = _area_row(folder)
        rooms = rows("rooms", area_files.RoomRow)
        mobs = rows("mobiles", area_files.MobRow)
        objects = rows("objects", area_files.ObjectRow)
        resets = rows("resets", area_files.ResetRow)
        shops = rows("shops", area_files.ShopRow)
        _check_vnums(folder, area.name, rooms, mobs, objects)
    except area_files.AreaFileError:
        unload_code(owner)
        raise

    template = world_classes.Area(**area.model_dump(exclude={"packs"}), packs=sections.read("area", area.packs))
    instance.area_templates[template.name] = template
    live = world_classes.Area(template)  # live instance -> instance.areas

    for room_row in rooms:
        room = _room(room_row, template.name)
        instance.room_templates[room.vnum] = room
        object_creator.create_room(room).environment = live.instance_id
    for mob_row in mobs:
        instance.npc_templates[mob_row.vnum] = _mob(mob_row, template.name)
    wanted = dict.fromkeys(row.spec_fun for row in mobs if row.spec_fun and row.spec_fun not in special.spec_table)
    loading.missing(owner, [  # their mobs act without one
        "area %s: no loaded code has special procedure %r (mobs %s)"
        % (template.name, name, ", ".join(str(row.vnum) for row in mobs if row.spec_fun == name))
        for name in wanted
    ])
    for object_row in objects:
        instance.item_templates[object_row.vnum] = _object(object_row, template.name)
    live.reset_list = [world_classes.Reset(area=template.name, **dict(reset)) for reset in resets]
    for shop_row in shops:
        shop = world_classes.Shop(**shop_row.model_dump(exclude={"buy_type"}), buy_type=dict(enumerate(shop_row.buy_type)))
        instance.shop_templates[shop_row.keeper] = shop
        keeper = instance.npc_templates.get(shop_row.keeper)
        if keeper is not None:
            keeper.pShop = shop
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


# Where the engine itself puts characters.
_NEEDED = (merc.ROOM_VNUM_LIMBO, merc.ROOM_VNUM_TEMPLE, merc.ROOM_VNUM_SCHOOL)


def load_areas_json() -> None:
    """Load every area of the packs that are on. One that is wrong is left out
    and reported; the world has a hole there."""
    roots = area_roots()
    for root, owner in roots.items():
        unload_code(owner)  # an area that is gone must leave nothing
        loaded = 0
        for folder in _area_dirs(root):
            source = "%s/%s" % (owner, os.path.basename(folder))
            try:
                load_area(folder, source)
                loaded += 1
            except area_files.AreaFileError as exc:
                loading.failed("load_area", source, folder, exc)
        loading.report.areas[owner.removesuffix("/areas") if owner != "areas" else "core"] = loaded
    for vnum in _NEEDED:
        if vnum not in instance.room_templates:
            raise ValueError("no area that loaded has room %d, where the game puts characters" % vnum)

    # Stock db.c load_resets 792-808: each 'O', 'P', 'G' and 'E' reset adds
    # one to its object's reset_num (ostat's "Resets:").
    for area_inst in instance.areas.values():
        for reset in area_inst.reset_list:
            template = instance.item_templates.get(reset.arg1)
            if reset.command in ("O", "P", "G", "E") and template is not None:
                template.reset_num += 1

    _load_globals(list(roots))
    if not merc.greeting_list:
        raise ValueError("no pack that is on has a help with the keyword 'greeting', which a new connection sees")
