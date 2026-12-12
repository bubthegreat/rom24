from __future__ import annotations

import copy
import os
import json
import hashlib
import time
import logging
from typing import TYPE_CHECKING, Any, Self, cast, overload, override

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import handler_game
from rom24 import instance
from rom24 import environment
from rom24 import game_utils
from rom24 import inventory
from rom24 import type_bypass
from rom24 import sections
from rom24 import settings
from rom24.flags import ActFlag, AffectFlag, ExitFlag, RoomFlag

if TYPE_CHECKING:
    from collections.abc import Callable

    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.world_classes import Exit, ExtraDescrData


class Room(
    instance.Instancer,
    environment.Environment,
    inventory.Inventory,
    type_bypass.ObjectType,
):
    template_count = 0
    instance_count = 0
    vnum: int
    extra_descr: list[ExtraDescrData]
    exit: list[Exit | None]  # by door number (merc.DIR_*)
    old_exit: list[None]  # never set but here; still saved
    name: str
    description: str
    owner: str
    packs: dict[str, Any]  # each pack's section (rom24.sections)
    room_flags: int  # RoomFlag bits; a number, as `set room` takes and rstat prints any (-1)
    sector_type: int
    heal_rate: int
    mana_rate: int
    clan: str | None  # None in rooms.json; the dead legacy loader read a name
    # A saved room's contents as (instance id, "module.Class") pairs.
    special_inventory: list[tuple[int, str]]
    _last_saved: float | None  # time.time() of the last save
    _md5: str | None  # the md5 of the last saved JSON

    def __init__(self, template: Room | None = None, **kwargs: object) -> None:
        super().__init__()
        self.is_room = True
        self.vnum = 0
        self.extra_descr = []
        self.area = ""
        self.exit = [None, None, None, None, None, None]
        self.old_exit = [None, None, None, None, None, None]
        self.name = ""
        self.description = ""
        self.owner = ""
        self.room_flags = 0
        self.packs = sections.read("room", {})
        self.available_light = 0
        self.sector_type = 0
        self.heal_rate = 100
        self.mana_rate = 100
        self.clan = None
        self.special_inventory = []
        if kwargs:
            [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]
        if template:
            [setattr(self, k, copy.deepcopy(v)) for k, v in template.__dict__.items()]
            self.instancer()
        if self.environment:
            if self._environment not in instance.global_instances.keys():
                self.environment = None
        if self.special_inventory:
            # A saved room (to_json, port-only: stock saves no rooms) lists
            # its contents as (id, class) pairs in room order, newest first
            # as stock obj_to_room keeps it. Keep that order and load each.
            import importlib

            saved = list(self.special_inventory)
            self.special_inventory = []
            for instance_id, class_path in saved:
                if instance_id not in self.inventory:
                    self.inventory.append(instance_id)
                module_name, _, class_name = class_path.rpartition(".")
                if module_name and class_name:
                    class_ref = getattr(importlib.import_module(module_name), class_name)
                    if hasattr(class_ref, "load"):
                        class_ref.load(instance_id=instance_id)
        if self.instance_id:
            self.instance_setup()
            Room.instance_count += 1
        else:
            Room.template_count += 1
        self._last_saved = None
        self._md5 = None

    def __del__(self) -> None:
        try:
            logger.trace("Freeing %s" % str(self))  # ty: ignore[missing-attribute] logging.Logger has no trace, so this raises and the except returns: the body never runs (wave-7 backlog, "Every __del__ stops at its first line")
            if self.instance_id:
                Room.instance_count -= 1
                if instance.rooms.get(self.instance_id, None):
                    self.instance_destructor()
            else:
                Room.template_count -= 1
        except:
            return

    @override
    def __repr__(self) -> str:
        if not self.instance_id:
            return "<Room Template: %d>" % self.vnum
        else:
            return "<Room Instance ID: %d - Template: %d >" % (
                self.instance_id,
                self.vnum,
            )

    if TYPE_CHECKING:
        # A room holds characters as well as objects; each comes back as it went in.
        @overload
        def put(self, instance_object: Items) -> Items: ...
        @overload
        def put(self, instance_object: Living) -> Living: ...

    @override
    def put(self, instance_object: Items | Living) -> Items | Living:
        if not instance_object.instance_id in self.inventory:
            # Stock char_to_room / obj_to_room (handler.c) prepend to
            # room->people / room->contents: the newest arrival is first.
            self.inventory.insert(0, instance_object.instance_id)  # ty: ignore[invalid-argument-type] an object or character put in a room is registered, with an id; a None id would be listed, as before
            instance_object._room_vnum = self.vnum
        else:
            raise ValueError(
                "Instance already present in room inventory %d"
                % instance_object.instance_id
            )
        if instance_object.is_living:
            # Only a Living sets is_living.
            if not cast("Living", instance_object).is_npc():
                self.in_area.add_pc(cast("Living", instance_object))  # ty: ignore[missing-union-attribute] a room is in an area (area_loader_json makes each room's holder its area); a None raises AttributeError, as before
            if (
                cast("Living", instance_object).slots.light
                # The test above found a light.
                and cast("Items", cast("Living", instance_object).slots.light).value[2] != 0
            ):
                self.available_light += 1
        # Stock handler.c obj_to_room 1773-1781 never changes room->light:
        # only a worn light does (char_to_room above, equip_char).
        try:
            self.carry_number += instance_object.get_number()
            self.carry_weight += instance_object.get_weight()
        except:
            pass
        instance_object.environment = self.instance_id
        # Stock char_to_room links the character into the room first and
        # spreads the plague last. Spreading earlier left the carrier's
        # in_room unset, and the "shivers" act() crashed on it.
        if instance_object.is_living and cast("Living", instance_object).is_affected(AffectFlag.PLAGUE):
            self.spread_plague(cast("Living", instance_object))
        return instance_object

    if TYPE_CHECKING:

        @overload
        def get(self, instance_object: Items) -> Items: ...
        @overload
        def get(self, instance_object: Living) -> Living: ...

    @override
    def get(self, instance_object: Items | Living) -> Items | Living:
        if instance_object.instance_id in self.inventory:
            self.inventory.remove(instance_object.instance_id)
            instance_object._room_vnum = None
        else:
            raise KeyError(
                "Instance is not in room inventory, trying to be removed %d"
                % instance_object.instance_id
            )
        if instance_object.is_living:
            # Only a Living sets is_living.
            if not cast("Living", instance_object).is_npc():
                self.in_area.remove_pc(cast("Living", instance_object))  # ty: ignore[missing-union-attribute] a room is in an area (area_loader_json makes each room's holder its area); a None raises AttributeError, as before
            if (
                cast("Living", instance_object).slots.light
                # The test above found a light.
                and cast("Items", cast("Living", instance_object).slots.light).value[2] != 0
                and self.available_light > 0
            ):
                self.available_light -= 1
        elif instance_object.is_item:
            # Stock handler.c obj_from_room 1724-1766 never changes
            # room->light.
            # obj_from_room (handler.c): clear ch->on for every bystander
            # sitting on the object being removed from the room, not just
            # the object's own .on.
            for person_id in self.people:
                person = instance.characters[person_id]
                if person.on == instance_object.instance_id:
                    person.on = None
        else:
            raise TypeError(
                "Unknown instance type trying to be removed from Room %r"
                % type(instance_object)
            )
        if instance_object.on:
            instance_object.on = None
        instance_object.environment = None
        try:
            self.carry_number -= instance_object.get_number()
            self.carry_weight -= instance_object.get_weight()
        except:
            pass
        return instance_object

    def instance_setup(self) -> None:
        # Only __init__ calls this, and only once the room has an id.
        instance.global_instances[cast(int, self.instance_id)] = self
        instance.rooms[cast(int, self.instance_id)] = self
        if self.vnum not in instance.instances_by_room.keys():
            instance.instances_by_room[self.vnum] = [cast(int, self.instance_id)]
        else:
            instance.instances_by_room[self.vnum] += [cast(int, self.instance_id)]

    def instance_destructor(self) -> None:
        instance.instances_by_room[self.vnum].remove(self.instance_id)  # ty: ignore[invalid-argument-type] a registered room has an id; an unregistered one raises ValueError here, as before
        del instance.rooms[self.instance_id]  # ty: ignore[invalid-argument-type] a registered room has an id; an unregistered one raises ValueError above, as before
        del instance.global_instances[self.instance_id]  # ty: ignore[invalid-argument-type] a registered room has an id; an unregistered one raises ValueError above, as before

    def is_dark(room_instance) -> bool:
        if room_instance.available_light > 0:
            return False
        if room_instance.room_flags & RoomFlag.DARK:
            return True
        if (
            room_instance.sector_type == merc.SECT_INSIDE
            or room_instance.sector_type == merc.SECT_CITY
        ):
            return False
        if (
            handler_game.weather_info.sunlight == merc.SUN_SET
            or handler_game.weather_info.sunlight == merc.SUN_DARK
        ):
            return True
        return False

    # * True if room is private.
    def is_private(room_instance) -> bool:
        if room_instance.owner:
            return True
        count = len(room_instance.people)
        if (
            room_instance.room_flags & RoomFlag.PRIVATE
            and count >= 2
        ):
            return True
        if (
            room_instance.room_flags & RoomFlag.SOLITARY
            and count >= 1
        ):
            return True
        if room_instance.room_flags & RoomFlag.IMP_ONLY:
            return True
        return False

    # Serialization
    def to_json(self, outer_encoder: Callable[[Any], object] | None = None) -> dict[str, object]:
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 10).
            outer_encoder = instance.to_json

        tmp_dict: dict[str, object] = {}
        for k, v in self.__dict__.items():
            if str(type(v)) in ("<class 'function'>", "<class 'method'>"):
                continue
            elif str(k) in ("_last_saved", "_md5"):
                continue
            elif str(k) == "inventory" and v is not None:
                # We need to save the inventory special to keep the type data with it.
                t = "special_inventory"
                tmp_dict[t] = []
                for i in v:
                    if i in instance.players:
                        pass
                    elif i in instance.rooms:
                        pass
                    elif i in instance.areas:
                        pass
                    else:
                        # tmp_dict[t] is the list made above.
                        cast("list[tuple[int, str]]", tmp_dict[t]).append(
                            tuple(
                                (
                                    i,
                                    instance.global_instances[i].__module__
                                    + "."
                                    + instance.global_instances[i].__class__.__name__,
                                )
                            )
                        )
            else:
                tmp_dict[k] = v

        cls_name = "__class__/" + __name__ + "." + self.__class__.__name__
        return {cls_name: outer_encoder(tmp_dict)}

    @classmethod
    def from_json(
        cls, data: dict[str, Any], outer_decoder: Callable[[Any], Any] | None = None
    ) -> Self | dict[str, Any]:
        if outer_decoder is None:
            # The codec instance.from_json passes in. json.JSONDecoder.decode,
            # taken unbound, raised TypeError (wave 7 Task 10).
            outer_decoder = instance.from_json

        cls_name = "__class__/" + __name__ + "." + cls.__name__
        if cls_name in data:
            tmp_data = outer_decoder(data[cls_name])
            return cls(**tmp_data)
        return data

    def save(self, force: bool = False) -> None:
        if self._last_saved is None:
            self._last_saved = time.time() - settings.SAVE_LIMITER - 2
        if not force and time.time() < self._last_saved + settings.SAVE_LIMITER:
            return

        if self.instance_id:
            top_dir = settings.INSTANCE_DIR
            number = self.instance_id
        else:
            top_dir = settings.AREA_DIR
            number = self.vnum
        if self.in_area.instance_id:  # ty: ignore[missing-union-attribute] a room is in an area (area_loader_json makes each room's holder its area); a None raises AttributeError, as before
            area_number = self.in_area.instance_id  # ty: ignore[missing-union-attribute] a room is in an area (area_loader_json makes each room's holder its area); a None raises AttributeError, as before
        else:
            area_number = self.in_area.index  # ty: ignore[missing-union-attribute] a room is in an area (area_loader_json makes each room's holder its area); a None raises AttributeError, as before
        pathname = os.path.join(
            top_dir, "%d-%s" % (area_number, self.in_area.name), "rooms"  # ty: ignore[missing-union-attribute] a room is in an area (area_loader_json makes each room's holder its area); a None raises AttributeError, as before
        )

        os.makedirs(pathname, 0o755, True)
        filename = os.path.join(pathname, "%d-room.json" % number)
        # logger.info('Saving %s', filename)
        js = json.dumps(self, default=instance.to_json, indent=4, sort_keys=True)
        md5 = hashlib.md5(js.encode("utf-8")).hexdigest()
        if self._md5 != md5:
            self._md5 = md5
            with open(filename, "w") as fp:
                fp.write(js)

        if self.inventory:
            for item_id in self.inventory[:]:
                if item_id not in instance.items:
                    # logger.error('Item %d is in Room %d\'s inventory, but does not exist?', item_id, self.instance_id)
                    continue
                item = instance.items[item_id]
                item.save(in_inventory=True, force=force)

    @classmethod
    def load(cls, vnum: int | None = None, instance_id: int | None = None) -> Room | None:
        if instance_id:
            if instance_id in instance.rooms:
                logger.warning("Instance %d of room already loaded!", instance_id)
                return
            pathname = settings.INSTANCE_DIR
            number = instance_id
        elif vnum:
            pathname = settings.AREA_DIR
            number = vnum
        else:
            raise ValueError(
                "To load a Room, you must provide either a VNUM or an Instance_ID!"
            )

        target_file = "%d-room.json" % number
        filename = None
        for a_path, a_directory, i_files in os.walk(pathname):
            if target_file in i_files:
                filename = os.path.join(a_path, target_file)
                break
        if not filename:
            raise ValueError("Cannot find %s" % target_file)

        with open(filename, "r") as fp:
            obj = json.load(fp, object_hook=instance.from_json)
        if isinstance(obj, Room):
            # Inventory is already loaded by Room's __init__ function.
            return obj
        else:
            logger.error("Could not load room data for %d", number)
            return None


def get_room_by_vnum(vnum: int) -> Room:
    room_id = instance.instances_by_room[vnum][0]
    return instance.rooms[room_id]


def get_random_room(ch: Living) -> Room:
    # Stock act_enter.c get_random_room: pick a random vnum in 0..65535 and
    # retry until one exists and passes the filters below. random.choice
    # can't operate on instance.rooms.values() (a dict_values, not a
    # sequence) -- it always raised TypeError, crashing spell_teleport and
    # do_enter's random portals outright. Most draws miss (only a few
    # thousand of the 65536 possible vnums exist), matching stock's own
    # mostly-miss rejection loop.
    room = None
    while True:
        vnum = game_utils.number_range(0, 65535)
        instance_ids = instance.instances_by_room.get(vnum)
        if not instance_ids:
            continue
        room = instance.rooms[instance_ids[0]]
        if (
            ch.can_see_room(room.instance_id)
            and not room.is_private()
            and not room.room_flags & RoomFlag.PRIVATE
            and not room.room_flags & RoomFlag.SOLITARY
            and not room.room_flags & RoomFlag.SAFE
            and (
                ch.is_npc()
                or ch.act & ActFlag.AGGRESSIVE
                or not room.room_flags & RoomFlag.LAW
            )
        ):
            break
    return room


def find_door(ch: Living, arg: str) -> int:
    if arg == "n" or arg == "north":
        door = 0
    elif arg == "e" or arg == "east":
        door = 1
    elif arg == "s" or arg == "south":
        door = 2
    elif arg == "w" or arg == "west":
        door = 3
    elif arg == "u" or arg == "up":
        door = 4
    elif arg == "d" or arg == "down":
        door = 5
    else:
        # Stock act_move.c find_door (300-305): doors 0 through 5, and
        # is_name(arg, pexit->keyword), a prefix of a keyword word.
        for door in range(0, 6):
            pexit = ch.in_room.exit[door]  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError, as before: stock find_door (act_move.c 302) dereferences the NULL in_room
            if (
                pexit
                and pexit.exit_info & ExitFlag.ISDOOR
                and pexit.keyword
                and game_utils.is_name(arg, pexit.keyword)
            ):
                return door
        handler_game.act("I see no $T here.", ch, None, arg, merc.TO_CHAR)
        return -1
    pexit = ch.in_room.exit[door]  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError, as before: stock find_door (act_move.c 312) dereferences the NULL in_room
    if not pexit:
        handler_game.act("I see no door $T here.", ch, None, arg, merc.TO_CHAR)
        return -1
    if not pexit.exit_info & ExitFlag.ISDOOR:
        ch.send("You can't do that.\n")
        return -1
    return door
