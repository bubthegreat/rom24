"""Load the world from the area folders (src/areas/<name>/; see area_files).

For each area: check every file, register the templates, build the live Area,
make each room, give the area its resets, and link each shop to its keeper.
Then db.boot_db resets the areas (``area_update``) and links the exits
(``setup_exits``).
"""

from __future__ import annotations

import importlib.util
import logging
import os
from typing import TYPE_CHECKING

from rom24 import area_files, instance, merc, object_creator, prog_triggers, sections, settings

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.world_classes import Area, ExtraDescrData

logger = logging.getLogger(__name__)


def _load_progs(area_dir: str) -> None:
    """Import an area's progs.py (if present); its decorators self-register."""
    progs_path = os.path.join(area_dir, "progs.py")
    if not os.path.isfile(progs_path):
        return
    mod_name = "rom24_areaprogs_" + os.path.basename(area_dir.rstrip("/"))
    spec = importlib.util.spec_from_file_location(mod_name, progs_path)
    # A .py path always gets a source loader. module_from_spec(None)
    # raised this same error here, and a None loader raised it in the try.
    if spec is None:
        raise AttributeError("no import spec for %s" % progs_path)
    module = importlib.util.module_from_spec(spec)
    try:
        if spec.loader is None:
            raise AttributeError("no loader for %s" % progs_path)
        spec.loader.exec_module(module)
        logger.info("Loaded progs for area %s", os.path.basename(area_dir))
    except Exception:
        logger.exception("Failed to load progs for area %s", area_dir)


def _area_dirs(areas_dir: str) -> list[str]:
    """Each area folder, in the order of the areas' index (stock area.lst)."""
    dirs: dict[str, int] = {}
    for name in sorted(os.listdir(areas_dir)):
        path = os.path.join(areas_dir, name, "area.json")
        if name != "_global" and os.path.isfile(path):
            (row,) = area_files.load(path, area_files.AreaRow)
            dirs[os.path.join(areas_dir, name)] = row.index
    return sorted(dirs, key=dirs.__getitem__)


def _load_globals(areas_dir: str) -> None:
    # Imported here, as world_classes is in load_area.
    from rom24.handler_game import HELP_DATA, SOCIAL_DATA

    gdir = os.path.join(areas_dir, "_global")
    # Stock db.c load_helps (428-455): each help joins the end of the list
    # in file order (do_help walks it), and two may share a keyword. A
    # keyword of "greeting" (str_cmp: any case) is the login greeting.
    helps = area_files.load(os.path.join(gdir, "helps.json"), area_files.HelpRow)
    instance.helps.clear()
    merc.help_list.clear()
    merc.greeting_list.clear()
    for row in helps:
        h = HELP_DATA()
        h.keyword, h.level, h.text = row.keyword, row.level, row.text
        instance.helps.setdefault(h.keyword, h)
        merc.help_list.append(h)
        if h.keyword.lower() == "greeting":
            merc.greeting_list.append(h)

    socials = area_files.load(os.path.join(gdir, "socials.json"), area_files.SocialRow)
    merc.social_list.clear()
    instance.socials.clear()
    for row in socials:
        social = SOCIAL_DATA()
        social.__dict__.update(dict(row))
        merc.social_list.append(social)
        instance.socials[social.name] = social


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


def load_area(folder: str) -> Area:
    """Load one area folder. Every file is checked first, so a mistake leaves
    nothing of the area behind."""
    # world_classes is imported here: at the top, when this module was the
    # first engine module imported, it started the cycle world_classes ->
    # environment -> handler_game -> ... -> handler_room, which subclasses
    # environment.Environment before it exists (tests/tools/test_import_all.py).
    # object_creator, above, imports the engine in a working order.
    from rom24 import world_classes

    def rows[R: area_files.Row](name: str, cls: type[R]) -> list[R]:
        return area_files.load(os.path.join(folder, name + ".json"), cls)

    (area,) = rows("area", area_files.AreaRow)
    rooms = rows("rooms", area_files.RoomRow)
    mobs = rows("mobiles", area_files.MobRow)
    objects = rows("objects", area_files.ObjectRow)
    resets = rows("resets", area_files.ResetRow)
    shops = rows("shops", area_files.ShopRow)

    template = world_classes.Area(**area.model_dump(exclude={"packs"}), packs=sections.read("area", area.packs))
    instance.area_templates[template.name] = template
    live = world_classes.Area(template)  # live instance -> instance.areas

    for room_row in rooms:
        room = _room(room_row, template.name)
        instance.room_templates[room.vnum] = room
        object_creator.create_room(room).environment = live.instance_id
    for mob_row in mobs:
        instance.npc_templates[mob_row.vnum] = _mob(mob_row, template.name)
    for object_row in objects:
        instance.item_templates[object_row.vnum] = _object(object_row, template.name)
    live.reset_list = [world_classes.Reset(area=template.name, **dict(reset)) for reset in resets]
    for shop_row in shops:
        shop = world_classes.Shop(**shop_row.model_dump(exclude={"buy_type"}), buy_type=dict(enumerate(shop_row.buy_type)))
        instance.shop_templates[shop_row.keeper] = shop
        keeper = instance.npc_templates.get(shop_row.keeper)
        if keeper is not None:
            keeper.pShop = shop

    _load_progs(folder)
    return live


def load_areas_json(areas_dir: str | None = None) -> None:
    areas_dir = areas_dir or settings.AREAS_DIR
    prog_triggers.clear()  # start clean so a re-load does not stack handlers
    for folder in _area_dirs(areas_dir):
        load_area(folder)

    # Stock db.c load_resets 792-808: each 'O', 'P', 'G' and 'E' reset adds
    # one to its object's reset_num (ostat's "Resets:").
    for area_inst in instance.areas.values():
        for reset in area_inst.reset_list:
            template = instance.item_templates.get(reset.arg1)
            if reset.command in ("O", "P", "G", "E") and template is not None:
                template.reset_num += 1

    _load_globals(areas_dir)
