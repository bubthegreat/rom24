from __future__ import annotations

import copy
import logging
from typing import TYPE_CHECKING, Any, cast, overload, override

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import handler_game
from rom24 import instance
from rom24 import environment
from rom24 import game_utils
from rom24 import inventory
from rom24 import type_bypass
from rom24 import sections
from rom24 import hooks
from rom24.flags import ActFlag, AffectFlag, ExitFlag, RoomFlag

if TYPE_CHECKING:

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
    name: str
    description: str
    owner: str
    packs: dict[str, Any]  # each pack's section (rom24.sections)
    room_flags: int  # RoomFlag bits; a number, as `set room` takes and rstat prints any (-1)
    sector_type: int
    heal_rate: int
    mana_rate: int
    clan: str | None  # None in rooms.json; the dead legacy loader read a name

    def __init__(self, template: Room | None = None, **kwargs: object) -> None:
        super().__init__()
        self.is_room = True
        self.vnum = 0
        self.extra_descr = []
        self.area = ""
        self.exit = [None, None, None, None, None, None]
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
        if kwargs:
            [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]
        if template:
            [setattr(self, k, copy.deepcopy(v)) for k, v in template.__dict__.items()]
            self.instancer()
        if self.instance_id:
            self.instance_setup()
            Room.instance_count += 1
        else:
            Room.template_count += 1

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
        """Whether nobody more may come in. A pack may answer
        (hooks.room_private); stock's is stock_is_private."""
        return hooks.room_private(room_instance)

    def stock_is_private(room_instance) -> bool:
        """Stock handler.c room_is_private 2370-2396."""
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
