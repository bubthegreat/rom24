from __future__ import annotations

import os
import json
import copy
import hashlib
import time
import logging
from typing import TYPE_CHECKING, Any, Self, cast, override

logger = logging.getLogger(__name__)

from rom24 import environment
from rom24 import instance
from rom24 import sections
from rom24 import settings
from rom24 import type_bypass
from rom24.flags import ExitFlag

if TYPE_CHECKING:
    from collections.abc import Callable

    from rom24.living import Living

__author__ = "syn"


class Area(instance.Instancer, type_bypass.ObjectType, environment.Environment):
    template_count = 0
    instance_count = 0
    index: int
    name: str
    no_save: bool
    reset_list: list[Reset]
    file_name: str
    credits: str
    age: int
    character: int
    low_range: int
    high_range: int
    min_vnum: int
    max_vnum: int
    empty: bool
    player_chars: list[int]  # the instance ids of the players in it
    packs: dict[str, Any]  # each pack's section (rom24.sections)
    _last_saved: float | None  # time.time() of the last save
    _md5: str | None  # the md5 of the last saved JSON

    def __init__(self, template: Area | None = None, **kwargs: object) -> None:
        super().__init__()
        self.is_area = True
        self.index = 0
        self.name = ""
        self.no_save = False  # TODO: This should be true for instances
        # instance_id is None here: Instancer.__init__ sets it (super above).
        self.reset_list = []
        self.file_name = ""
        self.credits = ""
        self.age = 15
        self.character = 0
        self.low_range = 0
        self.high_range = 0
        self.min_vnum = 0
        self.max_vnum = 0
        # Empty is a check for if the area contains player_characters or not for use in resets, should default True
        # As in, this area is just loaded and has no PC objects, True
        self.empty = False
        self.player_chars = []
        self.packs = sections.read("area", {})
        if kwargs:
            [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]
        if template:
            [
                setattr(self, k, copy.deepcopy(v))
                for k, v in template.__dict__.items()
                if k not in instance.not_to_instance
            ]
            self.instancer()
        if self.instance_id:
            self.instance_setup()
            Area.instance_count += 1
        else:
            Area.template_count += 1
        self._last_saved = None
        self._md5 = None

    def __del__(self) -> None:
        try:
            logger.trace("Freeing %s" % str(self))  # ty: ignore[missing-attribute] logging.Logger has no trace, so this raises and the except returns: the body never runs (wave-7 backlog, "Every __del__ stops at its first line")
            if self.instance_id:
                Area.instance_count -= 1
                if instance.areas.get(self.instance_id, None):
                    self.instance_destructor()
            else:
                Area.template_count -= 1
                del instance.area_templates[self.name]
        except:
            return

    @override
    def __repr__(self) -> str:
        if self.instance_id:
            return "<Instance: %d %d %s(%s): %d-%d>" % (
                self.instance_id,
                self.index,
                self.name,
                self.file_name,
                self.min_vnum,
                self.max_vnum,
            )
        else:
            return "<Template: %d %s(%s): %d-%d>" % (
                self.index,
                self.name,
                self.file_name,
                self.min_vnum,
                self.max_vnum,
            )

    @property
    def player_count(self) -> int:
        return len(self.player_chars)

    def add_pc(self, player_char: Living) -> None:
        if player_char.is_living and not player_char.is_npc():
            if not player_char.instance_id in self.player_chars:
                # Transition an empty area, to an occupied one, for Resets
                if self.empty:
                    self.empty = False
                    self.age = 0
                self.player_chars += [player_char.instance_id]  # ty: ignore[unsupported-operator] a player in a room is registered, with an id; a None id would be listed, as before
            else:
                raise ValueError(
                    "Player Character already in player_chars list! %d"
                    % player_char.instance_id
                )
        else:
            raise KeyError(
                "Entity not a player character, or is an NPC on area addition! %r"
                % type(player_char)
            )

    def remove_pc(self, player_char: Living) -> None:
        if player_char.is_living and not player_char.is_npc():
            if player_char.instance_id in self.player_chars:
                self.player_chars.remove(player_char.instance_id)
            else:
                raise ValueError(
                    "Player Character not in player_chars list! %d"
                    % player_char.instance_id
                )
        else:
            raise KeyError(
                "Entity not a player character, or is an NPC on area removal! %r"
                % type(player_char)
            )

    def instance_setup(self) -> None:
        # Only __init__ calls this, and only once the area has an id.
        instance.global_instances[cast(int, self.instance_id)] = self
        instance.areas[cast(int, self.instance_id)] = self
        if self.name not in instance.instances_by_area.keys():
            instance.instances_by_area[self.name] = [cast(int, self.instance_id)]
        else:
            instance.instances_by_area[self.name] += [cast(int, self.instance_id)]

    def instance_destructor(self) -> None:
        instance.instances_by_area[self.name].remove(self.instance_id)  # ty: ignore[invalid-argument-type] a registered area has an id; an unregistered one raises ValueError here, as before
        del instance.areas[self.instance_id]  # ty: ignore[invalid-argument-type] a registered area has an id; an unregistered one raises ValueError above, as before
        del instance.global_instances[self.instance_id]  # ty: ignore[invalid-argument-type] a registered area has an id; an unregistered one raises ValueError above, as before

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
            number = self.index
        pathname = os.path.join(top_dir, "%d-%s" % (number, self.name))

        os.makedirs(pathname, 0o755, True)
        filename = os.path.join(pathname, "%d-area.json" % number)
        # logger.info('Saving %s', filename)
        js = json.dumps(self, default=instance.to_json, indent=4, sort_keys=True)
        md5 = hashlib.md5(js.encode("utf-8")).hexdigest()
        if self._md5 != md5:
            self._md5 = md5
            with open(filename, "w") as fp:
                fp.write(js)

    @classmethod
    def load(cls, index: int | None = None, instance_id: int | None = None) -> Area | None:
        if instance_id and instance_id in instance.characters:
            logger.warning("Instance %d of npc already loaded!", instance_id)
            return

        if instance_id:
            top_dir = settings.INSTANCE_DIR
            number = instance_id
        elif index:
            top_dir = settings.AREA_DIR
            number = index
        else:
            raise ValueError(
                "Must have an instance_id that's in characters, an instance_id, or an index."
            )

        target_file = "%d-area.json" % number
        filename = None
        for a_path, a_directory, i_files in os.walk(top_dir):
            if target_file in i_files:
                filename = os.path.join(a_path, target_file)
                break
        if not filename:
            raise ValueError("Cannot find %s" % target_file)

        with open(filename, "r") as fp:
            obj = json.load(fp, object_hook=instance.from_json)
        if isinstance(obj, Area):
            return obj
        else:
            logger.error("Could not load area data for %d", number)
            return None


class ExtraDescrData:
    keyword: str
    description: str

    def __init__(self, **kwargs: object) -> None:
        self.keyword = ""  # Keyword in look/examine
        self.description = ""
        if kwargs:
            import copy

            [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]

    def to_json(self, outer_encoder: Callable[[Any], object] | None = None) -> dict[str, object]:
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 10).
            outer_encoder = instance.to_json

        tmp_dict: dict[str, object] = {}
        for k, v in self.__dict__.items():
            if str(type(v)) in ("<class 'function'>", "<class 'method'>"):
                continue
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


class Exit:
    name: str
    to_room_vnum: int | None
    to_room: int | None  # the room's instance id
    exit_info: ExitFlag
    key: int | None  # an object vnum: -1 is no lock, 0 a key nothing matches
    key_vnum: None  # never set but here; still saved
    keyword: str
    description: str
    is_broken: bool

    def __init__(self, template: Exit | None = None, **kwargs: object) -> None:
        self.name = ""
        self.to_room_vnum = None
        self.to_room = None
        self.exit_info = ExitFlag(0)
        self.key = None
        self.key_vnum = None
        self.keyword = ""
        self.description = ""
        self.is_broken = False
        if template:
            import copy

            [setattr(self, k, copy.deepcopy(v)) for k, v in template.__dict__.items()]
            if (
                self.to_room_vnum != -1
                and not None
                and self.to_room_vnum in instance.instances_by_room
            ):
                self.to_room = instance.instances_by_room[self.to_room_vnum][0]
            elif self.to_room_vnum not in instance.instances_by_room:
                self.is_broken = True
                # Stock db.c fix_exits 1124-1126: a vnum of 0 or less leads
                # nowhere, quietly. (A missing room above 0 is a fatal
                # get_room_index bug at stock's boot.)
                if self.to_room_vnum is not None and self.to_room_vnum > 0:
                    logger.error("Exit(): bad to_room_vnum %d.", self.to_room_vnum)
            else:
                self.to_room = None
            # The key stays as the area file has it (stock db.c load_rooms:
            # pexit->key = fread_number). act_move.c tells -1 ("It can't be
            # locked.") from 0 (has_key(ch, 0) fails: "You lack the key.").
        if kwargs:
            import copy

            [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]

    def to_json(self, outer_encoder: Callable[[Any], object] | None = None) -> dict[str, object]:
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 10).
            outer_encoder = instance.to_json

        tmp_dict: dict[str, object] = {}
        for k, v in self.__dict__.items():
            if str(type(v)) in ("<class 'function'>", "<class 'method'>"):
                continue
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


class Reset:
    load_count = 0
    name: str
    area: str
    instance_id: int | None
    room: int | None  # a room vnum, then its instance id; None in resets.json
    command: str
    arg1: int
    arg2: int
    arg3: int
    arg4: int

    def __init__(self, template: Reset | None = None, **kwargs: object) -> None:
        Reset.load_count += 1
        self.name = ""
        self.area = ""
        self.instance_id = None
        self.room = None
        self.command = ""
        self.arg1 = 0
        self.arg2 = 0
        self.arg3 = 0
        self.arg4 = 0
        if template:
            [setattr(self, k, copy.deepcopy(v)) for k, v in template.__dict__.items()]
            self.room = instance.instances_by_room[self.room][0]  # ty: ignore[invalid-argument-type] dead: nothing builds a Reset from a template (from_json passes no template); a None room raises KeyError, as before
        if kwargs:
            [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]

    @override
    def __repr__(self) -> str:  # ty: ignore[invalid-implicit-return] nothing gives a reset an instance id (resets.json holds None), so this returns a str; one with an id would return None, and repr() raise TypeError, as before
        if not self.instance_id:
            return "Reset Area: %s Room: %d Type: %s" % (
                instance.room_templates[self.room].area,  # ty: ignore[invalid-argument-type] resets.json holds no room (None), so this raises KeyError, as before (wave-7 backlog, "The Reset and Shop reprs raise")
                self.room,
                self.command,
            )

    def to_json(self, outer_encoder: Callable[[Any], object] | None = None) -> dict[str, object]:
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 10).
            outer_encoder = instance.to_json

        tmp_dict: dict[str, object] = {}
        for k, v in self.__dict__.items():
            if str(type(v)) in ("<class 'function'>", "<class 'method'>"):
                continue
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


class Shop:
    keeper: int | None  # the keeper's vnum
    keeperTemplate: None  # never set but here; still saved
    room: int | None
    buy_type: dict[int, int]  # the legacy item-type codes it buys (merc.py)
    profit_buy: int
    profit_sell: int
    open_hour: int
    close_hour: int

    def __init__(self, template: Shop | None = None, **kwargs: object) -> None:
        self.keeper = None
        self.keeperTemplate = None
        self.room = None
        self.buy_type = {}
        self.profit_buy = 0
        self.profit_sell = 0
        self.open_hour = 0
        self.close_hour = 0
        if template:
            [setattr(self, k, copy.deepcopy(v)) for k, v in template.__dict__.items()]
        if kwargs:
            [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]

    @override
    def __repr__(self) -> str:
        return "Shop Mob: %s Room: %d" % (
            instance.characters[self.keeper].name,  # ty: ignore[invalid-argument-type] keeper is the keeper's vnum, not an instance id; this raises KeyError for most shops, and for a None one, as before (wave-7 backlog, "The Reset and Shop reprs raise")
            self.room,
        )

    def to_json(self, outer_encoder: Callable[[Any], object] | None = None) -> dict[str, object]:
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 10).
            outer_encoder = instance.to_json

        tmp_dict: dict[str, object] = {}
        for k, v in self.__dict__.items():
            if str(type(v)) in ("<class 'function'>", "<class 'method'>"):
                continue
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


class Gen:
    valid: bool
    skill_chosen: dict[str, bool]  # by skill name
    group_chosen: dict[str, bool]  # by group name
    points_chosen: int

    def __init__(self, **kwargs: object) -> None:
        self.valid = False
        self.skill_chosen = {}
        self.group_chosen = {}
        self.points_chosen = 0
        if kwargs:
            [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]

    def to_json(self, outer_encoder: Callable[[Any], object] | None = None) -> dict[str, object]:
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 10).
            outer_encoder = instance.to_json

        tmp_dict: dict[str, object] = {}
        for k, v in self.__dict__.items():
            if str(type(v)) in ("<class 'function'>", "<class 'method'>"):
                continue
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
