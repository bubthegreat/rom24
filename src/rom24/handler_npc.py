from __future__ import annotations

import copy
import os
import hashlib
import time
import logging
import json
from typing import TYPE_CHECKING, Any, Self, override

logger = logging.getLogger(__name__)

from rom24 import living
from rom24 import bit
from rom24 import tables
from rom24 import handler_item
from rom24 import settings
from rom24 import instance
from rom24 import interp
from rom24 import game_utils
from rom24 import merc

if TYPE_CHECKING:
    from collections.abc import Callable

    from rom24.world_classes import Shop

    # A special procedure (special.spec_table). Most give a bool;
    # spec_cast_adept falls off its switch for the numbers stock does not
    # name, so it can give None (stock special.c 475-561 returns FALSE).
    type SpecFun = Callable[[Npc], bool | None]


class Npc(living.Living):
    vnum: int
    memory: None
    # The template holds the spec's name (special.spec_table's key); a mob
    # made from it holds the function (object_creator.create_mobile).
    spec_fun: str | SpecFun | None
    new_format: bool
    off_flags: bit.Bit
    damage: list[int]
    start_pos: int
    default_pos: int
    hit_dice: list[int]
    mana_dice: list[int]
    dam_dice: list[int]
    template_wealth: int
    wealth: int  # the template's (area data); create_mobile rolls a mob's
    count: int
    killed: int
    pShop: Shop | None
    prompt: str | None  # create_mobile sets None (stock create_mobile, db.c 1540)
    # A mob made from a template (stock new_char), or a saved mob.
    logon: int
    played: int
    _last_saved: float | None
    _md5: str | None

    template_count = 0
    instance_count = 0
    # Stock recycle.c new_char (line 322) gives every character, mobs too,
    # lines = PAGELEN. page_to_char reads it when a switched mob looks.
    # A class default, so it is not saved with the mob.
    lines = merc.PAGELEN

    def __init__(self, template: Npc | None = None, **kwargs: object) -> None:
        super().__init__()
        # self.is_npc = True
        self.vnum = 0  # Needs to come before the template to setup the instance
        self.memory = None
        self.spec_fun = None
        self.new_format = True
        self.area = ""
        self.off_flags = bit.Bit(flags=tables.off_flags)
        self.damage = [0, 0, 0]
        self.start_pos = 0
        self.default_pos = 0
        self.hit_dice = [0, 0, 0]
        self.mana_dice = [0, 0, 0]
        self.dam_dice = [0, 0, 0]
        self.template_wealth = 0
        self.count = 0
        self.killed = 0
        self.pShop = None
        if kwargs:
            [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]
        if template:
            [setattr(self, k, copy.deepcopy(v)) for k, v in template.__dict__.items()]
            # Stock recycle.c new_char (321) stamps every new character's
            # logon, mobs too (create_mobile calls new_char), and leaves
            # played 0: `score` in a switched mob counts from its creation.
            self.logon = merc.current_time
            self.played = 0
            self.instancer()
        if self.environment:
            if self._environment not in instance.global_instances.keys():
                self.environment = None
        if self.inventory:
            for instance_id in self.inventory[:]:
                handler_item.Items.load(instance_id=instance_id)
        for item_id in self.equipped.values():
            if item_id:
                handler_item.Items.load(instance_id=item_id)
        if self.instance_id:
            self.instance_setup()
            Npc.instance_count += 1
        else:
            Npc.template_count += 1
        self._last_saved = None
        self._md5 = None

    def __del__(self) -> None:
        try:
            logger.trace("Freeing %s" % str(self))  # ty: ignore[missing-attribute] the standard Logger has no trace, so this raises and the except returns: no __del__ body runs (wave-7 backlog, "Every __del__ stops at its first line")
            if self.instance_id:
                Npc.instance_count -= 1
                if instance.characters.get(self.instance_id, None):
                    self.instance_destructor()
            else:
                Npc.template_count -= 1
        except:
            return

    @override
    def __repr__(self) -> str:
        if self.instance_id:
            return "<NPC Instance: %s ID %d template %d>" % (
                self.short_descr,
                self.instance_id,
                self.vnum,
            )
        else:
            return "<NPC Template: %s:%s>" % (self.short_descr, self.vnum)

    def instance_setup(self) -> None:
        instance.global_instances[self.instance_id] = self  # ty: ignore[invalid-assignment] only a registered NPC gets here, with an id (__init__ calls this only with one); a None id would use the None key, as before
        instance.npcs[self.instance_id] = self  # ty: ignore[invalid-assignment] only a registered NPC gets here, with an id (__init__ calls this only with one); a None id would use the None key, as before
        instance.characters[self.instance_id] = self  # ty: ignore[invalid-assignment] only a registered NPC gets here, with an id (__init__ calls this only with one); a None id would use the None key, as before
        if self.vnum not in instance.instances_by_npc.keys():
            instance.instances_by_npc[self.vnum] = [self.instance_id]  # ty: ignore[invalid-assignment] only a registered NPC gets here, with an id (__init__ calls this only with one); a None id would use the None key, as before
        else:
            instance.instances_by_npc[self.vnum] += [self.instance_id]  # ty: ignore[unsupported-operator] only a registered NPC gets here, with an id (__init__ calls this only with one); a None id would use the None key, as before

    @override
    def instance_destructor(self) -> None:
        instance.instances_by_npc[self.vnum].remove(self.instance_id)  # ty: ignore[invalid-argument-type] only a registered NPC gets here, with an id (each caller checks it is registered); a None id would use the None key, as before
        del instance.npcs[self.instance_id]  # ty: ignore[invalid-argument-type] only a registered NPC gets here, with an id (each caller checks it is registered); a None id would use the None key, as before
        del instance.characters[self.instance_id]  # ty: ignore[invalid-argument-type] only a registered NPC gets here, with an id (each caller checks it is registered); a None id would use the None key, as before
        del instance.global_instances[self.instance_id]  # ty: ignore[invalid-argument-type] only a registered NPC gets here, with an id (each caller checks it is registered); a None id would use the None key, as before

    @override
    def interpret(self, argument: str) -> None:
        """Stock interp.c interpret (367-511) is one function for every
        character: an NPC also logs (fLogAll, LOG_ALWAYS), is snooped
        through a switched descriptor, and uses socials (force, order,
        switch). The port's own Npc copy did none of that; use the one
        implementation (its player-only steps test IS_NPC, as stock's do)."""
        from rom24 import handler_pc

        return handler_pc.Pc.interpret(self, argument)

    # Serialization
    @override
    def to_json(self, outer_encoder: Callable[[Any], object] | None = None) -> dict[str, object]:
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 9).
            outer_encoder = instance.to_json

        tmp_dict: dict[str, object] = {}
        for k, v in self.__dict__.items():
            if str(type(v)) in ("<class 'function'>", "<class 'method'>"):
                continue
            elif str(k) in ("desc", "send"):
                continue
            elif str(k) in ("_last_saved", "_md5"):
                continue
            else:
                tmp_dict[k] = v

        cls_name = "__class__/" + __name__ + "." + self.__class__.__name__
        return {cls_name: outer_encoder(tmp_dict)}

    @classmethod
    @override
    def from_json(
        cls, data: dict[str, Any], outer_decoder: Callable[[Any], Any] | None = None
    ) -> Self | dict[str, Any]:
        if outer_decoder is None:
            # The codec instance.from_json passes in. json.JSONDecoder.decode,
            # taken unbound, raised TypeError (wave 7 Task 9).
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
        if self.in_area.instance_id:  # ty: ignore[missing-union-attribute] a mob in no area raises AttributeError here, as before (nothing saves a mob today: instance.save saves players only)
            area_number = self.in_area.instance_id  # ty: ignore[missing-union-attribute] a mob in no area raises AttributeError here, as before (nothing saves a mob today: instance.save saves players only)
        else:
            area_number = self.in_area.index  # ty: ignore[missing-union-attribute] a mob in no area raises AttributeError here, as before (nothing saves a mob today: instance.save saves players only)
        pathname = os.path.join(
            top_dir, "%d-%s" % (area_number, self.in_area.name), "npcs"  # ty: ignore[missing-union-attribute] a mob in no area raises AttributeError here, as before (nothing saves a mob today: instance.save saves players only)
        )

        os.makedirs(pathname, 0o755, True)
        filename = os.path.join(pathname, "%d-npc.json" % number)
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
                    # logger.error('Item %d is in NPC %d\'s inventory, but does not exist?', item_id, self.instance_id)
                    continue
                item = instance.items[item_id]
                item.save(in_inventory=True, force=force)
        for item_id in self.equipped.values():
            if item_id:
                if item_id not in instance.items:
                    # logger.error('Item %d is in NPC %d\'s equipment, but does not exist?', item_id, self.instance_id)
                    continue
                item = instance.items[item_id]
                item.save(is_equipped=True, force=force)

    @classmethod
    def load(cls, vnum: int | None = None, instance_id: int | None = None) -> Npc | None:
        if instance_id:
            if instance_id in instance.characters:
                logger.warning("Instance %d of npc already loaded!", instance_id)
                return
            pathname = settings.INSTANCE_DIR
            number = instance_id
        elif vnum:
            pathname = settings.AREA_DIR
            number = vnum
        else:
            raise ValueError(
                "To load an NPC, you must provide either a VNUM or an Instance_ID!"
            )

        target_file = "%d-npc.json" % number
        filename = None
        for a_path, a_directory, i_files in os.walk(pathname):
            if target_file in i_files:
                filename = os.path.join(a_path, target_file)
                break
        if not filename:
            raise ValueError("Cannot find %s" % target_file)

        with open(filename, "r") as fp:
            obj = json.load(fp, object_hook=instance.from_json)
        if isinstance(obj, Npc):
            # This just ensures that all items the player has are actually loaded.
            if obj.inventory:
                for item_id in obj.inventory[:]:
                    handler_item.Items.load(instance_id=item_id)
            return obj
        else:
            logger.error("Could not load npc data for %d", number)
            return None
