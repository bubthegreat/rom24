"""The Npc class: a mob, made from a template, with its stats, special procedure and pack data."""

from __future__ import annotations

import copy
import logging
from typing import TYPE_CHECKING, Any, override

from rom24 import instance, living, merc, sections
from rom24.flags import OffFlag

if TYPE_CHECKING:
    from collections.abc import Callable

    from rom24.world_classes import Shop

    # A special procedure (special.spec_table). Most give a bool;
    # spec_cast_adept falls off its switch for the numbers stock does not
    # name, so it can give None (stock special.c 475-561 returns FALSE).
    type SpecFun = Callable[[Npc], bool | None]

logger = logging.getLogger(__name__)


class Npc(living.Living):
    """A mob. It is built from an area template (stock new_char and create_mobile); the template itself is an Npc with
    no instance id."""

    vnum: int
    packs: dict[str, Any]  # each pack's section (rom24.sections)
    spec_fun: str | None  # its special procedure's name (special.spec_table)
    new_format: bool
    off_flags: OffFlag
    damage: list[int]
    start_pos: int
    default_pos: int
    hit_dice: list[int]
    mana_dice: list[int]
    dam_dice: list[int]
    wealth: int  # the template's (area data); create_mobile rolls a mob's
    count: int
    killed: int
    pShop: Shop | None
    prompt: str | None  # create_mobile sets None (stock create_mobile, db.c 1540)
    # A mob made from a template (stock new_char), or a saved mob.
    logon: int
    played: int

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
        self.packs = sections.read("mob", {})
        self.spec_fun = None
        self.new_format = True
        self.area = ""
        self.off_flags = OffFlag(0)
        self.damage = [0, 0, 0]
        self.start_pos = 0
        self.default_pos = 0
        self.hit_dice = [0, 0, 0]
        self.mana_dice = [0, 0, 0]
        self.dam_dice = [0, 0, 0]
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
        if self.instance_id:
            self.instance_setup()
            Npc.instance_count += 1
        else:
            Npc.template_count += 1

    def __del__(self) -> None:
        try:
            logger.trace("Freeing %s" % str(self))  # ty: ignore[missing-attribute] the standard Logger has no trace, so this raises and the except returns: no __del__ body runs (wave-7 backlog, "Every __del__ stops at its first line")
            if self.instance_id:
                Npc.instance_count -= 1
                if instance.characters.get(self.instance_id, None):
                    self.instance_destructor()
            else:
                Npc.template_count -= 1
        except Exception:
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
        """Register this mob in the world's instance tables (all instances, NPCs, characters, and the list by vnum)."""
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
