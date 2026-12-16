"""Boot the world: load the areas, the notes, bans and songs, and reset every area.

Also holds the area reset commands (stock db.c reset_area) and the game clock's start.
"""

from __future__ import annotations

import json
import logging
import os
import time
from typing import TYPE_CHECKING, cast

from rom24 import (
    area_loader_json,
    ban,
    boundary,
    game_utils,
    handler_game,
    handler_item,
    hooks,
    instance,
    loading,
    merc,
    music,
    notes,
    object_creator,
    player_files,
    settings,
    stock_rng,
    update,
)
from rom24.database.read import read_tables as read
from rom24.flags import ActFlag, ExitFlag, ExtraFlag, RoomFlag, WizFlag

if TYPE_CHECKING:
    from collections.abc import Iterable

    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.world_classes import Area, Exit, Reset

logger = logging.getLogger(__name__)


def boot_db() -> None:
    """Stock db.c boot_db: seed the random numbers, set the clock, load the tables and areas,
    reset every area once, then load the notes, bans and songs and log the counts.
    """
    from rom24 import handler_npc, handler_room, world_classes

    # Stock boot_db 249-254: init_mm seeds the generator before the first
    # roll (the weather's number_range in the time setup below).
    init_mm()
    init_time()
    init_instance()
    read.read_tables()
    area_loader_json.load_areas_json()
    # Stock boot_db 379-386: fix_exits, then reset every area once, then
    # the notes, bans and songs.
    fix_exits()
    object_creator.setup_exits()
    area_update()
    notes.load_notes()
    ban.load_bans()
    music.load_songs()
    update.instance_number_save()

    # Log each line separately so each gets its own timestamp for troubleshooting
    logger.info("-----------------------------------------")
    logger.info("    Loaded %d Areas", world_classes.Area.template_count)
    logger.info("    Loaded %d Npc Templates", handler_npc.Npc.template_count)
    logger.info("    Loaded %d Item Templates", handler_item.Items.template_count)
    logger.info("    Loaded %d Room Templates", handler_room.Room.template_count)
    logger.info("    Loaded %d Shops", sum(1 for mob in instance.npc_templates.values() if mob.pShop))
    logger.info(
        "    Loaded %d Total Templates",
        (
            world_classes.Area.template_count
            + handler_npc.Npc.template_count
            + handler_item.Items.template_count
            + handler_room.Room.template_count
        ),
    )
    logger.info("-----------------------------------------")
    logger.info("    Loaded %d Resets", sum(len(area.reset_list) for area in instance.areas.values()))
    logger.info("-----------------------------------------")
    logger.info("    Loaded %d Area Instances", world_classes.Area.instance_count)
    logger.info("    Loaded %d Npc Instances", handler_npc.Npc.instance_count)
    logger.info("    Loaded %d Item Instances", handler_item.Items.instance_count)
    logger.info("    Loaded %d Room Instances", handler_room.Room.instance_count)
    logger.info(
        "    Loaded %d Total Instances",
        (
            world_classes.Area.instance_count
            + handler_room.Room.instance_count
            + handler_item.Items.instance_count
            + handler_npc.Npc.instance_count
        ),
    )
    logger.info("-----------------------------------------")
    logger.info("    Loaded %d Help files", len(merc.help_list))
    logger.info("    Loaded %d Socials", len(merc.social_list))
    logger.info("-----------------------------------------")
    logger.info("%s", loading.report.text())


def init_instance() -> None:
    """Read the instance id counter from its file and raise it past any id a player file holds.
    Warns when the counter is near its ceiling.
    """
    # First lets add the bad terms we dont want to pass during instancing, while copying attributes
    instance.not_to_instance.append("instance_id")
    instance.not_to_instance.append("act")
    fp = open(
        settings.INSTANCE_NUM_FILE, "a"
    )  # in case the file doesnt exist open in append mode to not wipe
    fp.close()
    fp = open(settings.INSTANCE_NUM_FILE, "r")
    instance.max_instance_id = game_utils.read_int(fp.read())[1] or 0
    fp.close()
    if instance.max_instance_id == 0 or not instance.max_instance_id:
        logger.info("First run, or problem with instance, setting 0")
        instance.max_instance_id = 0
    else:
        logger.info(
            "Global Instance Tracker, instances thus far: %d", instance.max_instance_id
        )
    # The tracker is written only on area pulses (update.instance_number_save),
    # so a player made, or an object carried, since the last one was saved
    # with an id above it. This boot's world would take that id again, and
    # loading the pfile would then put the player or its object in place of
    # a room or a mob. Stock has no ids: after a reboot every world object is
    # new, and fread_obj (save.c) makes each carried object anew. So count
    # on from the highest id any pfile holds.
    in_pfiles = _max_pfile_instance_id(settings.PLAYER_DIR)
    if in_pfiles > instance.max_instance_id:
        logger.info("The pfiles hold instance ids up to %d; counting on from there.", in_pfiles)
        instance.max_instance_id = in_pfiles
    # Warn on the counter the boot ends with, whichever source set it: the
    # tracker can hold an id the pfiles do not (wave-6 Task 3 minor).
    if instance.max_instance_id > PFILE_ID_WARN:
        logger.warning(
            "The instance id counter starts at %d; the ceiling is %d, so %d ids are left.",
            instance.max_instance_id,
            MAX_PFILE_ID,
            max(MAX_PFILE_ID - instance.max_instance_id, 0),
        )


# The highest instance id the boot takes from a pfile (wave-5 backlog
# Data 3): 18 digits, below 2**63 and far below the 255-byte file name
# limit. A larger id is ignored wherever the walk below reads one.
# instancer() never hands out a larger one (instance.MAX_PFILE_ID), so
# the next boot's walk counts every id this one makes (wave-6 backlog
# Robustness 4).
MAX_PFILE_ID = instance.MAX_PFILE_ID
# A counter above this leaves fewer than 10**12 new ids before
# instancer() refuses: init_instance warns, once per boot.
PFILE_ID_WARN = MAX_PFILE_ID - 10**12


def _max_pfile_instance_id(player_dir: str) -> int:
    """The highest instance id a pfile holds: each player's own id (its
    login stub's "instance_id") and each carried object's (its file,
    <id>-item.json, under inventory/ or equipment/). 0 when there is none.
    A file that cannot be read is skipped: it never stops the boot. The
    port writes ids in ASCII digits, so a name in other digits is no id.
    An id above MAX_PFILE_ID, in a file name or a login stub, is ignored
    and logged: only a hand edit or a corrupt disk makes one, and counting
    on from it could make the next item file name too long to open (Errno
    36). So the walk never puts the counter above MAX_PFILE_ID.
    init_instance warns when the counter it ends with is above
    PFILE_ID_WARN.

    A character in the old form stops the boot (OldFileError): the game
    cannot read it, and a login would fail."""
    highest = 0
    old = 0
    for folder, _dirs, files in os.walk(player_dir):
        for name in files:
            if name.endswith("-item.json"):
                number = name[: -len("-item.json")]
                if number.isascii() and number.isdigit():
                    if int(number) > MAX_PFILE_ID:
                        logger.warning(
                            "Ignoring item file %s: its id is above %d.",
                            os.path.join(folder, name),
                            MAX_PFILE_ID,
                        )
                        continue
                    highest = max(highest, int(number))
            elif name == "login.json":
                try:
                    with open(os.path.join(folder, name)) as fp:
                        data = json.load(fp)
                except (OSError, ValueError, RecursionError):
                    continue
                if not isinstance(data, dict):
                    continue
                if player_files.is_old(data):
                    old += 1
                    continue
                found = data.get("id")
                if isinstance(found, int):
                    if found > MAX_PFILE_ID:
                        logger.warning(
                            "Ignoring %s: its instance id is above %d.",
                            os.path.join(folder, name),
                            MAX_PFILE_ID,
                        )
                        continue
                    highest = max(highest, found)
    if old:
        raise player_files.OldFileError(
            "%s holds %d characters in the old form. Convert a copy of it and use that: %s"
            % (player_dir, old, player_files.CONVERT)
        )
    return highest


def _leads_to(pexit: Exit | None) -> int | None:
    vnum = pexit.to_room_vnum if pexit else None
    if vnum is None or vnum <= 0 or vnum not in instance.room_templates:
        return None
    return vnum


_closed_rooms: set[int] = set()  # the rooms that have ROOM_NO_MOB from here alone


def flag_closed_rooms(new: Iterable[int] = ()) -> None:
    """A room with no exit to a real room gets ROOM_NO_MOB (fix_exits), and
    loses it when a reload gives it one. ``new``: rooms whose flags are those
    of the area files again."""
    _closed_rooms.difference_update(new)
    for vnum, template in instance.room_templates.items():
        rooms = [template, *(instance.rooms[number] for number in instance.instances_by_room.get(vnum, ()))]
        closed = not any(_leads_to(pexit) for pexit in template.exit)
        if closed and not template.room_flags & RoomFlag.NO_MOB:
            _closed_rooms.add(vnum)
            for room in rooms:
                room.room_flags |= RoomFlag.NO_MOB
        elif not closed and vnum in _closed_rooms:
            _closed_rooms.discard(vnum)
            for room in rooms:
                room.room_flags &= ~RoomFlag.NO_MOB


def fix_exits() -> None:
    """Stock db.c fix_exits (1100-1165). The exit's to_room is set later,
    by object_creator.setup_exits (an exit to a vnum that is not a room
    leads nowhere). Here: a room with no exit to a real room gets
    ROOM_NO_MOB, and an exit whose far room does not lead back is a bug()
    line, except from Valhalla (1200-1299)."""

    flag_closed_rooms()
    for vnum, template in instance.room_templates.items():
        for door, pexit in enumerate(template.exit):
            to_vnum = _leads_to(pexit)
            if to_vnum is None:
                continue
            pexit_rev = instance.room_templates[to_vnum].exit[merc.rev_dir[door]]
            if pexit_rev is None or _leads_to(pexit_rev) == vnum:
                continue
            if 1200 <= int(vnum) <= 1299:
                continue
            logger.warning(
                "Fix_exits: %d:%d -> %d:%d -> %d.",
                vnum,
                door,
                to_vnum,
                merc.rev_dir[door],
                _leads_to(pexit_rev) or 0,
            )


# * Repopulate areas periodically.
def area_update() -> None:
    """Stock db.c area_update: age each area and reset it when due.
    An area that raises an error does not stop the others.
    """
    for area in instance.areas.values():
        # One area that is wrong must not keep the others from their resets.
        with boundary.guard("area_update %s" % area.name):
            _update_area(area)


def _update_area(area: Area) -> None:
    area.age += 1
    if area.age < 3:
        return
    #
    # * Check age and reset.
    # * Note: Mud School resets every 3 minutes (not 15).
    # */
    if hooks.area_due(area):  # stock: emptied, or 15, or 31
        reset_area(area)
        handler_game.wiznet(
            "%s has just been reset." % area.name, None, None, WizFlag.RESETS, 0, 0
        )

        area.age = game_utils.number_range(0, 3)
        if hooks.quick_reset(area):  # stock: the mud school's
            area.age = 15 - 2
        elif area.player_count == 0:
            area.empty = True


# Stock pMobIndex->count / pObjIndex->count: how many of a template exist.
# create_mobile/create_object add one and extract_char/extract_obj take one
# away. The port already tracks every live instance by vnum (instance_setup /
# instance_destructor), so the reset limits count those lists.
def npc_count(vnum: int) -> int:
    """How many live mobs there are of this vnum, in the whole world."""
    return len(instance.instances_by_npc.get(vnum, ()))


def item_count(vnum: int) -> int:
    """How many live objects there are of this vnum, in the whole world."""
    return len(instance.instances_by_item.get(vnum, ()))


def m_reset(pReset: Reset, last: bool, level: int, npc: Npc | None) -> tuple[bool, int, Npc | None]:
    """Reset command M: make a mob in a room unless the world or the room already holds its limit.
    Gives back the new `last`, `level` and `npc` that the next G or E uses.
    """
    if pReset.arg1 not in instance.npc_templates.keys():
        logger.error("Reset_area: 'M': bad vnum %d.", pReset.arg1)
        return last, level, npc
    else:
        npcTemplate = instance.npc_templates[pReset.arg1]

    if pReset.arg3 not in instance.room_templates.keys():
        logger.error("Reset_area: 'R': bad vnum %d.", pReset.arg3)
        return last, level, npc
    else:
        roomInstance_id = instance.instances_by_room[pReset.arg3][0]
        roomInstance = cast("Room", instance.global_instances[roomInstance_id])  # instances_by_room holds room ids

    if npc_count(npcTemplate.vnum) >= pReset.arg2:
        last = False
        return last, level, npc
    # Stock db.c 1259-1270 walks the room's people with `mob` itself: it
    # ends on the mob that filled the count, or NULL when the walk runs
    # out, and a later 'G' or 'E' gives to that mob.
    count = 0
    npc = None
    for occupant_id in roomInstance.people[:]:
        occupant = cast("Living", instance.global_instances[occupant_id])  # a room's people are character ids
        if occupant.is_npc() and cast("Npc", occupant).vnum == npcTemplate.vnum:  # is_npc() first: ACT_IS_NPC set means an Npc (Living.is_npc)
            count += 1
            if count >= pReset.arg4:
                last = False
                npc = cast("Npc", occupant)  # is_npc() above: ACT_IS_NPC set means an Npc (Living.is_npc)
                break

    if count >= pReset.arg4:
        return last, level, npc

    npc = object_creator.create_mobile(npcTemplate)

    #
    # * Check for pet shop.
    # */

    if roomInstance.vnum - 1 in instance.room_templates.keys():
        prevRoomInstance_id = instance.instances_by_room[roomInstance.vnum - 1][0]
        prevRoomInstance = cast("Room", instance.global_instances[prevRoomInstance_id])  # instances_by_room holds room ids
        if prevRoomInstance.room_flags & RoomFlag.PET_SHOP:
            npc.act |= ActFlag.PET

    # set area */
    npc.zone = roomInstance.area

    roomInstance.put(npc)
    level = max(0, min(npc.level - 2, merc.LEVEL_HERO - 1))
    last = True
    return last, level, npc


def o_reset(pArea: Area, pReset: Reset, last: bool, level: int, npc: Npc | None) -> tuple[bool, int, Npc | None]:
    """Reset command O: put an object in a room unless a player is in the area or one already lies there.
    Gives back the new `last`, `level` and `npc`.
    """
    item = None
    if pReset.arg1 not in instance.item_templates.keys():
        logger.error("Reset_area: 'O': bad vnum %d.", pReset.arg1)
        return last, level, npc
    else:
        itemTemplate = instance.item_templates[pReset.arg1]

    if pReset.arg3 not in instance.room_templates.keys():
        logger.error("Reset_area: 'R': bad vnum %d.", pReset.arg3)
        return last, level, npc
    else:
        roomInstance_id = instance.instances_by_room[pReset.arg3][0]
        roomInstance = cast("Room", instance.global_instances[roomInstance_id])  # instances_by_room holds room ids

    if (
        pArea.player_count > 0
        or handler_item.count_obj_list(itemTemplate, roomInstance.items) > 0
    ):
        last = False
        return last, level, npc
    if not hooks.may_reset(itemTemplate):
        return False, level, npc

    # Stock db.c 1315-1316: UMIN(number_fuzzy(level), LEVEL_HERO - 1) is a
    # macro, so number_fuzzy runs again when its first value is lower.
    item = object_creator.create_item(
        itemTemplate, game_utils.c_umin(lambda: game_utils.number_fuzzy(level), merc.LEVEL_HERO - 1)
    )
    item.cost = 0
    roomInstance.put(item)
    item = None
    last = True
    return last, level, npc


def p_reset(pArea: Area, pReset: Reset, last: bool, level: int, npc: Npc | None) -> tuple[bool, int, Npc | None]:
    """Reset command P: put objects into a container, up to the reset's count and limit.
    Gives back the new `last`, `level` and `npc`.
    """
    item = None
    if pReset.arg1 not in instance.item_templates.keys():
        logger.error("Reset_area: 'P': bad vnum %d.", pReset.arg1)
        return last, level, npc
    else:
        itemTemplate = instance.item_templates[pReset.arg1]

    if pReset.arg3 not in instance.item_templates.keys():
        logger.error("Reset_area: 'P': bad vnum %d.", pReset.arg3)
        return last, level, npc
    else:
        item_toTemplate = instance.item_templates[pReset.arg3]
    if pReset.arg2 > 50:  # old format */
        limit = 6
    elif pReset.arg2 == -1:  # no limit */
        limit = 999
    else:
        limit = pReset.arg2
    # Stock get_obj_type: the first match in object_list, where
    # create_object prepends, so the newest copy.
    item_to = None
    item_to_list = instance.instances_by_item.get(item_toTemplate.vnum, None)
    if item_to_list:
        item_to = cast("handler_item.Items", instance.global_instances[item_to_list[-1]])  # instances_by_item holds object ids

    # Stock obj_to->in_room (db.c 1344) is set only for an object lying in
    # a room (obj_to_room, handler.c 1773-1781); a carried or contained
    # container has none. The port's in_room walks up to the holder's
    # room, so read the direct holder.
    if (
        pArea.player_count > 0
        or not item_to
        or (not (item_to.environment is not None and item_to.environment.is_room) and not last)
        or (item_count(itemTemplate.vnum) >= limit and game_utils.number_range(0, 4) != 0)
        or handler_item.count_obj_list(itemTemplate, item_to.inventory) > pReset.arg4
    ):
        last = False
        return last, level, npc
    count = handler_item.count_obj_list(itemTemplate, item_to.inventory)
    while count < pReset.arg4 and hooks.may_reset(itemTemplate):
        item = object_creator.create_item(
            itemTemplate, game_utils.number_fuzzy(item_to.level)
        )
        item_to.put(item)
        item = None
        count += 1
        if item_count(itemTemplate.vnum) >= limit:
            break

    # fix object lock state! */
    item_to.value[1] = item_toTemplate.value[1]
    last = True
    return last, level, npc


def g_e_reset(pReset: Reset, last: bool, level: int, npc: Npc | None) -> tuple[bool, int, Npc | None]:
    """Reset command G or E: give the last mob an object, and for E have it wear it.
    A shop keeper's object is made an inventory item. Gives back the new `last`, `level` and `npc`.
    """
    item = None
    if pReset.arg1 not in instance.item_templates.keys():
        logger.error("Reset_area: 'E' or 'G': bad vnum %d.", pReset.arg1)
        return last, level, npc
    else:
        itemTemplate = instance.item_templates[pReset.arg1]
    if not last:
        return last, level, npc

    if not npc:
        logger.error("Reset_area: 'E' or 'G': None mob for vnum %d.", pReset.arg1)
        last = False
        return last, level, npc

    if instance.npc_templates[npc.vnum].pShop:
        # Stock picks a shop item level (olevel) only for old-format
        # (#OBJOLD) templates, and create_object ignores the level of a
        # new_format one. Every port template is new_format, so the level
        # is always 0.
        item = object_creator.create_item(itemTemplate, 0)
        # Stock db.c 1419: SET_BIT(obj->extra_flags, ITEM_INVENTORY).
        item.extra_flags |= ExtraFlag.INVENTORY
    else:
        if pReset.arg2 > 50:  # old format */
            limit = 6
        elif pReset.arg2 == -1:  # no limit */
            limit = 999
        else:
            limit = pReset.arg2

        if item_count(itemTemplate.vnum) < limit or game_utils.number_range(0, 4) == 0:
            # Stock db.c 1433-1434: the UMIN macro runs number_fuzzy again
            # when its first value is lower (see o_reset).
            item = object_creator.create_item(
                itemTemplate, game_utils.c_umin(lambda: game_utils.number_fuzzy(level), merc.LEVEL_HERO - 1)
            )
            # Stock db.c 1432-1444: an object too high for its mob, or a
            # wielded weapon too low for it, is reported on stderr.
            if item.level > npc.level + 3 or (
                item.item_type == merc.ITEM_WEAPON
                and pReset.command == "E"
                and item.level < npc.level - 5
                and item.level < 45
            ):
                logger.warning(
                    "Err: obj %s (%d) -- %d, mob %s (%d) -- %d",
                    item.short_descr,
                    item.vnum,
                    item.level,
                    npc.short_descr,
                    npc.vnum,
                    npc.level,
                )
        else:
            return last, level, npc
    npc.put(item)
    if pReset.command == "E":
        # Stock equip_char(mob, obj, pReset->arg3): the reset's wear
        # location, with no wear-flag check, never over a worn item, and
        # none of wear_obj's checks (a mob may wield a two-hander and wear
        # a shield). Its only refusal is the anti-alignment zap
        # (hooks.equip_char: a pack may have its own rule).
        slot = pReset.slot or merc.wear_num_to_str.get(pReset.arg3)  # a pack's place by name
        if slot not in npc.equipped or npc.equipped[slot]:
            # Stock logs a bug() here. It stays a warning in the port.
            logger.warning("Equip_char: already equipped (%d).", pReset.arg3)
        else:
            hooks.equip_char(npc, item, slot)
    item = None
    last = True
    return last, level, npc


def d_reset(pReset: Reset, last: bool, level: int, npc: Npc | None) -> tuple[bool, int, Npc | None]:
    """Reset command D: set a door's state (open, closed, or closed and locked).
    Gives back the new `last`, `level` and `npc`.
    """
    if pReset.arg1 not in instance.room_templates.keys():
        logger.error("Reset_area: 'D': bad vnum %d.", pReset.arg1)
        return last, level, npc
    else:
        roomInstance_id = instance.instances_by_room[pReset.arg1][0]
        roomInstance = cast("Room", instance.global_instances[roomInstance_id])  # instances_by_room holds room ids
        pexit = roomInstance.exit[pReset.arg2]
    if not pexit:
        return last, level, npc

    if pReset.arg3 == 0:
        pexit.exit_info &= ~ExitFlag.CLOSED
        pexit.exit_info &= ~ExitFlag.LOCKED
    elif pReset.arg3 == 1:
        pexit.exit_info |= ExitFlag.CLOSED
        pexit.exit_info &= ~ExitFlag.LOCKED
    elif pReset.arg3 == 2:
        pexit.exit_info |= ExitFlag.CLOSED
        pexit.exit_info |= ExitFlag.LOCKED
    last = True
    return last, level, npc


def r_reset(pReset: Reset, last: bool, level: int, npc: Npc | None) -> tuple[bool, int, Npc | None]:
    """Reset command R: shuffle the first exits of a room at random.
    Gives back the new `last`, `level` and `npc`.
    """
    if pReset.arg1 not in instance.room_templates.keys():
        logger.error("Reset_area: 'R': bad vnum %d.", pReset.arg1)
        return last, level, npc
    else:
        roomInstance_id = instance.instances_by_room[pReset.arg1][0]
        roomInstance = cast("Room", instance.global_instances[roomInstance_id])  # instances_by_room holds room ids
    for d0 in range(pReset.arg2 - 1):
        d1 = game_utils.number_range(d0, pReset.arg2 - 1)
        pexit = roomInstance.exit[d0]
        roomInstance.exit[d0] = roomInstance.exit[d1]
        roomInstance.exit[d1] = pexit
    return last, level, npc


def reset_area(pArea: Area) -> None:
    """Stock db.c reset_area: run every reset row of the area in order, with each row's `last`, `level` and `npc`."""
    npc = None
    last = True
    level = 0
    for pReset in pArea.reset_list[:]:
        if pReset.command.startswith("M"):
            last, level, npc = m_reset(pReset, last, level, npc)
        elif pReset.command.startswith("O"):
            last, level, npc = o_reset(pArea, pReset, last, level, npc)
        elif pReset.command.startswith("P"):
            last, level, npc = p_reset(pArea, pReset, last, level, npc)
        elif pReset.command.startswith("G") or pReset.command.startswith("E"):
            last, level, npc = g_e_reset(pReset, last, level, npc)
        elif pReset.command.startswith("D"):
            last, level, npc = d_reset(pReset, last, level, npc)
        elif pReset.command.startswith("R"):
            last, level, npc = r_reset(pReset, last, level, npc)
        else:
            logger.error("Reset_area: bad command %c.", pReset.command)


#
# * Create an instance of a mobile.


#
# * Clear a new character.
# */
def clear_char(ch: Pc | Npc) -> None:
    """Stock db.c clear_char (2018-2047). Stock calls it nowhere (new_char
    in recycle.c sets up a character); kept as stock has it."""
    ch.name = ""
    ch.short_descr = ""
    ch.long_descr = ""
    ch.description = ""
    ch.prompt = ""
    ch.logon = merc.current_time
    ch.lines = merc.PAGELEN
    for i in range(4):
        ch.armor[i] = 100
    ch.position = merc.POS_STANDING
    ch.hit = 20
    ch.max_hit = 20
    ch.mana = 100
    ch.max_mana = 100
    ch.move = 100
    ch.max_move = 100
    ch.on = None
    for i in range(merc.MAX_STATS):
        ch.perm_stat[i] = 13
        ch.mod_stat[i] = 0
    return


def init_mm() -> None:
    """Stock db.c init_mm (3027-3051): `srandom(time(NULL)^getpid())`.

    The harness patch (tools/stock_c/patches/0002-harness.patch) seeds
    `atoi(ROM_SEED)` instead, and zeroes the call counter, when ROM_HARNESS
    is set. The port does the same with PYROM_RNG_SEED under
    PYROM_HARNESS=1. Without the harness switch the seed variable does
    nothing, as in stock."""
    seed = os.environ.get("PYROM_RNG_SEED")
    if settings.harness_on() and seed is not None:
        stock_rng.srandom(game_utils.atoi(seed))
        stock_rng.calls = 0
    else:
        stock_rng.srandom(int(time.time()) ^ os.getpid())


def init_time() -> None:
    """Set the game clock and the weather's sun from the boot time."""
    # Stock boot_db 262-263 reads current_time, the clock main() stamped
    # before boot (the virtual epoch under the harness clock), not a
    # fresh wall-clock read.
    lhour = game_utils.c_div(
        merc.current_time - 650336715, merc.PULSE_TICK // merc.PULSE_PER_SECOND
    )
    handler_game.time_info.hour = lhour % 24
    lday = lhour // 24
    handler_game.time_info.day = int(lday % 35)
    lmonth = lday // 35
    handler_game.time_info.month = lmonth % 17
    handler_game.time_info.year = lmonth // 17

    if handler_game.time_info.hour < 5:
        handler_game.weather_info.sunlight = merc.SUN_DARK
    elif handler_game.time_info.hour < 6:
        handler_game.weather_info.sunlight = merc.SUN_RISE
    elif handler_game.time_info.hour < 19:
        handler_game.weather_info.sunlight = merc.SUN_LIGHT
    elif handler_game.time_info.hour < 20:
        handler_game.weather_info.sunlight = merc.SUN_SET
    else:
        handler_game.weather_info.sunlight = merc.SUN_DARK
    handler_game.weather_info.change = 0
    handler_game.weather_info.mmhg = 960
    if 7 <= handler_game.time_info.month <= 12:
        handler_game.weather_info.mmhg += game_utils.number_range(1, 50)
    else:
        handler_game.weather_info.mmhg += game_utils.number_range(1, 80)

    if handler_game.weather_info.mmhg <= 980:
        handler_game.weather_info.sky = merc.SKY_LIGHTNING
    elif handler_game.weather_info.mmhg <= 1000:
        handler_game.weather_info.sky = merc.SKY_RAINING
    elif handler_game.weather_info.mmhg <= 1020:
        handler_game.weather_info.sky = merc.SKY_CLOUDY
    else:
        handler_game.weather_info.sky = merc.SKY_CLOUDLESS
