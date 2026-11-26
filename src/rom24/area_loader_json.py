"""Load the world from per-area JSON folders (the successor to the `.are` loader).

Deserializes each ``areas/<name>/`` folder through the ``instance.from_json``
codec and reproduces the exact hand-off the legacy ``data_loader.load_area``
made to ``db.boot_db``: register templates, build the live Area instance,
instance each room, append resets to the area instance, and relink shop
back-references. Downstream boot steps (``area_update`` -> ``reset_area``,
``setup_exits``) then run unchanged.
"""

from __future__ import annotations

import importlib.util
import json
import logging
import os
from typing import TYPE_CHECKING, Any, cast

from rom24 import instance, settings, merc, object_creator, prog_triggers

if TYPE_CHECKING:
    from rom24.handler_game import HELP_DATA, SOCIAL_DATA
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.world_classes import Area, Reset, Shop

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


def _load(path: str) -> Any:  # noqa: ANN401 the JSON codec: from_json rebuilds the saved objects the file holds (an Area, or a list of rooms, mobs, objects, resets, shops, helps or socials)
    with open(path, "r") as fp:
        return json.load(fp, object_hook=instance.from_json)


def _area_dirs(areas_dir: str) -> list[str]:
    dirs: list[str] = []
    for name in sorted(os.listdir(areas_dir)):
        d = os.path.join(areas_dir, name)
        if name == "_global" or not os.path.isdir(d):
            continue
        if os.path.isfile(os.path.join(d, "area.json")):
            dirs.append(d)
    # Load in ascending area index, matching the legacy area.lst ordering.
    return sorted(dirs, key=lambda d: getattr(_load(os.path.join(d, "area.json")), "index", 0))


def _load_globals(areas_dir: str) -> None:
    gdir = os.path.join(areas_dir, "_global")

    # helps.json and socials.json hold a list of HELP_DATA and of
    # SOCIAL_DATA (from_json rebuilds each one's class); the casts say so.
    # Stock db.c load_helps (428-455): each help joins the end of the list
    # in file order (do_help walks it), and two may share a keyword. A
    # keyword of "greeting" (str_cmp: any case) is the login greeting.
    helps = cast("list[HELP_DATA]", _load(os.path.join(gdir, "helps.json")))
    instance.helps.clear()
    merc.help_list.clear()
    merc.greeting_list.clear()
    for h in helps:
        instance.helps.setdefault(h.keyword, h)
        merc.help_list.append(h)
        if h.keyword.lower() == "greeting":
            merc.greeting_list.append(h)

    socials = cast("list[SOCIAL_DATA]", _load(os.path.join(gdir, "socials.json")))
    merc.social_list.clear()
    merc.social_list.extend(socials)
    instance.socials.clear()
    for social in socials:
        instance.socials[social.name] = social


def load_areas_json(areas_dir: str | None = None) -> None:
    # world_classes is imported here: at the top, when this module was the
    # first engine module imported, it started the cycle world_classes ->
    # environment -> handler_game -> ... -> handler_room, which subclasses
    # environment.Environment before it exists (tests/tools/test_import_all.py).
    # object_creator, above, imports the engine in a working order.
    from rom24 import world_classes

    areas_dir = areas_dir or settings.AREAS_DIR
    prog_triggers.clear()  # start clean so a re-load does not stack handlers

    # Each file holds the saved objects its name says (from_json rebuilds
    # each one's class): area.json an Area; rooms.json, mobiles.json,
    # objects.json, resets.json and shops.json a list of Room, Npc, Items,
    # Reset and Shop. The casts below say so; each is that file's type.
    for d in _area_dirs(areas_dir):
        area_tmpl = cast("Area", _load(os.path.join(d, "area.json")))
        instance.area_templates[area_tmpl.name] = area_tmpl
        area_inst = world_classes.Area(area_tmpl)  # live instance -> instance.areas

        for room in cast("list[Room]", _load(os.path.join(d, "rooms.json"))):
            instance.room_templates[room.vnum] = room
            room_inst = object_creator.create_room(room)
            room_inst.environment = area_inst.instance_id

        for mob in cast("list[Npc]", _load(os.path.join(d, "mobiles.json"))):
            instance.npc_templates[mob.vnum] = mob
        for obj in cast("list[Items]", _load(os.path.join(d, "objects.json"))):
            instance.item_templates[obj.vnum] = obj

        area_inst.reset_list = cast("list[Reset]", _load(os.path.join(d, "resets.json")))

        for shop in cast("list[Shop]", _load(os.path.join(d, "shops.json"))):
            instance.shop_templates[cast("int", shop.keeper)] = shop  # int: a saved shop's keeper is its keeper's vnum (all 62 in the area files have one)
            keeper = instance.npc_templates.get(shop.keeper)
            if keeper is not None:
                keeper.pShop = shop

        _load_progs(d)

    # Stock db.c load_resets 792-808: each 'O', 'P', 'G' and 'E' reset adds
    # one to its object's reset_num (ostat's "Resets:").
    for area_inst in instance.areas.values():
        for reset in area_inst.reset_list:
            template = instance.item_templates.get(reset.arg1)
            if reset.command in ("O", "P", "G", "E") and template is not None:
                template.reset_num += 1

    _load_globals(areas_dir)
