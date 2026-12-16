from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, instance, merc, object_creator
from rom24.flags import WeaponFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.living import Living

logger = logging.getLogger(__name__)


# Stock equip_char(): equip directly, with none of wear_obj's weight /
# two-hand / level refusal checks -- its only refusal is the anti-alignment
# zap (see Living.zapped_by). do_outfit never reads `argument`; stock's loop
# below picks the weapon by learned skill percent, not by name.
def _outfit_equip(ch: Living, item: Items, slot: str) -> None:
    ch.put(item)
    if not ch.zapped_by(item):
        ch.raw_equip(item, slot)


def do_outfit(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_outfit: a player of level 5 or less gets a free banner, vest, weapon and shield
    for each empty slot (no shield beside a two-handed weapon).
    """
    ch = ctx.ch
    if ch.level > 5 or ch.is_npc():
        ch.send("Find it yourself!\n")
        return

    item = ch.slots.light
    if not item:
        item = object_creator.create_item(
            instance.item_templates[merc.OBJ_VNUM_SCHOOL_BANNER], 0
        )
        item.cost = 0
        _outfit_equip(ch, item, "light")
        item = None

    item = ch.slots.body
    if not item:
        item = object_creator.create_item(
            instance.item_templates[merc.OBJ_VNUM_SCHOOL_VEST], 0
        )
        item.cost = 0
        _outfit_equip(ch, item, "body")
        item = None

    # do the weapon thing
    item = ch.slots.main_hand
    if not item:
        vnum = merc.OBJ_VNUM_SCHOOL_SWORD  # just in case!
        # Stock: pick the weapon_table entry whose skill the character
        # knows best (strict >, so an earlier table entry wins ties).
        best = 0
        for weapon in const.weapon_table.values():
            learned = cast("Pc", ch).learned.get(weapon.gsn, 0)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
            if learned > best:
                best = learned
                vnum = weapon.vnum
        item = object_creator.create_item(instance.item_templates[vnum], 0)
        _outfit_equip(ch, item, "main_hand")
        item = None

    item = ch.slots.main_hand
    shield = ch.slots.off_hand
    if (not item or not item.weapon_flags & WeaponFlag.TWO_HANDED) and not shield:
        item = object_creator.create_item(
            instance.item_templates[merc.OBJ_VNUM_SCHOOL_SHIELD], 0
        )
        item.cost = 0
        _outfit_equip(ch, item, "off_hand")
        item = None

    ch.send("You have been equipped by Mota.\n")


api.register("outfit", do_outfit, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
