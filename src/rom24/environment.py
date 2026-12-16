"""Where a thing is and what it holds: the holder chain, the room, area and carrier it is in, and weight and count of
what it carries."""
from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import game_utils, handler_game, handler_magic, instance, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.instance import GameObject
    from rom24.living import Living
    from rom24.world_classes import Area

logger = logging.getLogger(__name__)


class Environment:
    """The mixin that gives a game object a holder. It stores the holder's instance id and walks up the chain to find
    the room, area, character or container the object is in."""
    _environment: int | None  # the holder's instance id
    was_in_room: Room | None
    _room_vnum: int | None
    on: int | None  # the furniture's instance id
    zone_template: str
    # 0 until set; a reset's room's area name, or None (mset, string).
    zone: int | str | None
    area: str | None  # a room's or a mob's area name
    available_light: int

    def __init__(self) -> None:
        """ """
        super().__init__()
        self._environment = None
        self.was_in_room = None
        # When we load into a game without persistent room instances, this will get us to logged room
        self._room_vnum = None
        self.on = None
        self.zone_template = ""
        self.zone = 0
        self.area = None
        self.available_light = 0

    @property
    def environment(self) -> GameObject | None:
        """The object that holds this one (a room, character or container), or None."""
        return instance.global_instances.get(self._environment, None)

    @environment.setter
    def environment(self, input_value: int | None) -> None:
        if not input_value:
            self._environment = None
        elif type(input_value) is int:
            self._environment = input_value
        else:
            raise TypeError(
                "Environment trying to be set with non integer value %r"
                % type(input_value)
            )

    @property
    def in_area(self) -> Area | None:
        """The area this object is in, found by walking up its holders. None when there is none."""
        current_step = self.environment
        while current_step:
            if current_step.is_area:
                # Only an Area sets is_area.
                return cast("Area", current_step)
            current_step = current_step.environment
        return None

    @property
    def in_living(self) -> Living | None:
        """The character that carries this object, found by walking up its holders. None when no character does."""
        current_step = self.environment
        while current_step:
            if current_step.is_living:
                # Only a Living sets is_living.
                return cast("Living", current_step)
            current_step = current_step.environment
        return None

    @property
    def in_room(self) -> Room | None:
        """The room this object is in, found by walking up its holders. None when it is in no room."""
        current_step = self.environment
        while current_step:
            if current_step.is_room:
                # Only a Room sets is_room.
                return cast("Room", current_step)
            current_step = current_step.environment
        return None

    @property
    def in_item(self) -> Items | None:
        """The container this object is in, found by walking up its holders. None when no container holds it."""
        current_step = self.environment
        while current_step:
            if current_step.is_item:
                # Only an Items sets is_item.
                return cast("Items", current_step)
            current_step = current_step.environment
        return None

    # Room.put calls it (stock char_to_room).
    def spread_plague(self: Room, plague_carrier: Living) -> None:
        """Stock handler.c char_to_room, plague part: when plague_carrier walks in, each other character in this room
        may catch a weaker plague (1 in 64 chance each, after a save). The carrier loses the flag if it has no
        plague affect, and a level 1 plague spreads no more."""
        af = [af for af in plague_carrier.affected if af.type == "plague"]
        if not af:
            plague_carrier.affected_by &= ~AffectFlag.PLAGUE
            return
        af = af[0]
        if af.level == 1:
            return
        plague = handler_game.AFFECT_DATA()
        plague.where = merc.TO_AFFECTS
        plague.type = "plague"
        plague.level = af.level - 1
        plague.duration = game_utils.number_range(1, 2 * plague.level)
        plague.location = merc.APPLY_STR
        plague.modifier = -5
        plague.bitvector = AffectFlag.PLAGUE
        for vch_id in self.people[:]:
            vch = instance.characters[vch_id]
            if (
                not handler_magic.saves_spell(plague.level - 2, vch, merc.DAM_DISEASE)
                and not vch.is_immortal()
                and not vch.is_affected(AffectFlag.PLAGUE)
                # Stock: number_bits(6) == 0 (1/64), not randint(0, 5) == 0 (1/6).
                and game_utils.number_bits(6) == 0
            ):
                vch.send("You feel hot and feverish.\n\r")
                handler_game.act(
                    "$n shivers and looks very ill.", vch, None, None, merc.TO_ROOM
                )
                vch.affect_join(plague)

    def is_room_owner(self: Living, room: Room) -> bool:
        """Stock handler.c is_room_owner: True when this character's name is in the room's owner list. A room with no
        owner has none."""
        if not room.owner:
            return False
        return True if game_utils.is_name(self.name, room.owner) else False

    # * Move an instance from a location
    def get(self, instance_object: Items) -> Items | None:
        """Take an object out of this holder. This base version does nothing; a room or container overrides it."""
        pass

    # * Give an obj to a char.
    def put(self, instance_object: Items) -> Items | None:
        """Put an object into this holder. This base version does nothing; a room or container overrides it."""
        pass

    def has_key(self: Living, key: int) -> bool:
        """Stock act_move.c has_key: True when this character carries an object with the given vnum (the key an exit,
        container or portal asks for)."""
        # Stock act_move.c has_key(ch, int key): key is an object VNUM (an
        # exit's key, a container's value[2], a portal's value[4]), matched
        # against each carried object's pIndexData->vnum.
        instance_id = [
            item_id
            for item_id in self.items
            if instance.items[item_id].vnum == key
        ]
        if instance_id:
            return True
        return False

    # * Return # of objects which an object counts as.
    # * Thanks to Tony Chamberlain for the correct recursive code here.
    # An object's count; Room.put also counts a character this way.
    def get_number(self: Items | Living, _seen: frozenset[int | None] | None = None) -> int:
        """Stock handler.c get_obj_number 2308-2323: an object counts as the
        hook object_count says (stock: a container, money, a gem or jewelry
        0, anything else 1), plus each content's own get_obj_number while
        contents_counted (the port counted every content as 1). A character
        (Room.put) counts 1 and its contents. `_seen` stops a loop of
        objects that hold each other."""
        from rom24 import hooks

        _seen = (_seen or cast("frozenset[int | None]", frozenset())) | {self.instance_id}
        if getattr(self, "is_item", False):
            item = cast("Items", self)  # only an object sets is_item
            number = hooks.object_count(item)
            if not hooks.contents_counted(item):
                return number
        else:
            number = 1
        for content_id in self.items:
            if content_id in _seen:
                logger.error("BUG: Objects contain each other: %d.", content_id)
                continue
            number += instance.items[content_id].get_number(_seen)
        return number

    #
    # * Return weight of an object, including weight of contents.
    # An object's weight; Room.put also weighs a character this way.
    def get_weight(item: Items | Living, _seen: frozenset[int | None] | None = None) -> int:
        """Stock handler.c get_obj_weight 2328-2338: the object's weight
        plus each content's get_obj_weight * WEIGHT_MULT(this object) /
        100 (the hook contents_weight_percent). The port applied the outer
        multiplier at every level."""
        from rom24 import hooks

        _seen = (_seen or cast("frozenset[int | None]", frozenset())) | {item.instance_id}
        weight = item.weight
        for content_id in item.items:
            if content_id in _seen:
                logger.error("BUG: Objects contain each other: %d.", content_id)
                continue
            content = instance.items[content_id]
            weight += game_utils.c_div(
                # A character reaches here only from Room.put and Room.get, and
                # WEIGHT_MULT raises on it (wave-7 backlog, "A room's carry
                # counts call WEIGHT_MULT on a character").
                content.get_weight(_seen) * hooks.contents_weight_percent(item),  # ty: ignore[invalid-argument-type] a character here raises AttributeError, as before (backlog)
                100,
            )
        return weight

    def true_weight(item: Items) -> int:
        """Stock handler.c get_true_weight: the object's own weight plus the full weight of everything inside it, with
        no reduction for the container."""
        weight = item.weight
        for content_id in item.inventory[:]:
            content = instance.items[content_id]
            weight += content.get_weight()
        return weight
