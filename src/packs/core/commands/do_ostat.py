from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import game_utils
from rom24 import handler_item
from rom24 import instance
from rom24 import merc
from rom24 import const
from rom24 import interp
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living


# Stock's weapon-type switch (act_wiz.c 1332-1365). The port stores the
# weapon class by name; "staff" is stock's WEAPON_SPEAR (const.c
# weapon_table). An int class (an unknown number) is "unknown".
_WEAPON_TYPES = {
    "exotic": "exotic",
    "sword": "sword",
    "dagger": "dagger",
    "spear": "spear/staff",
    "staff": "spear/staff",
    "mace": "mace/club",
    "axe": "axe",
    "flail": "flail",
    "whip": "whip",
    "polearm": "polearm",
}


def _spell_name(value: int | str) -> str | None:
    """Stock prints skill_table[v].name when 0 <= v < MAX_SKILL. The port
    stores the spell's name, "" for none."""
    if isinstance(value, str) and value in const.skill_table:
        return const.skill_table[value].name
    if isinstance(value, int) and 0 <= value < len(const.skill_table):
        return list(const.skill_table.values())[value].name
    return None


def _template(obj: Items) -> Items | None:
    return instance.item_templates.get(obj.vnum)


def _bit_line(paf: AFFECT_DATA, weapon_case: bool = True) -> str:
    if paf.where == merc.TO_AFFECTS:
        return "Adds %s affect.\n" % merc.affect_bit_name(paf.bitvector)
    if weapon_case and paf.where == merc.TO_WEAPON:
        return "Adds %s weapon flags.\n" % merc.weapon_bit_name(paf.bitvector)
    if paf.where == merc.TO_OBJECT:
        return "Adds %s object flag.\n" % merc.extra_bit_name(paf.bitvector)
    if paf.where == merc.TO_IMMUNE:
        return "Adds immunity to %s.\n" % merc.imm_bit_name(paf.bitvector)
    if paf.where == merc.TO_RESIST:
        return "Adds resistance to %s.\n" % merc.imm_bit_name(paf.bitvector)
    if paf.where == merc.TO_VULN:
        return "Adds vulnerability to %s.\n" % merc.imm_bit_name(paf.bitvector)
    return "Unknown bit %d: %d\n" % (paf.where, int(paf.bitvector))


def do_ostat(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_ostat (1204-1520)."""
    ch = ctx.ch
    argument = ctx.arg
    _, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Stat what?\n")
        return
    # Stock: get_obj_world(ch, argument), the whole argument.
    obj = ch.get_item_world(argument)
    if not obj:
        ch.send("Nothing like that in hell, earth, or heaven.\n")
        return

    # Stock act_wiz.c 1225-1258 and 1410-1430 copy the names and
    # descriptions as they are; `string` can set them, so they go in as
    # typed.
    ch.send("Name(s): %s\n" % terminal.as_typed(obj.name))
    ch.send(
        "Vnum: %d  Format: %s  Type: %s  Resets: %d\n"
        % (
            obj.vnum,
            "new" if obj.new_format else "old",
            obj.item_type,
            # Stock 1230: obj->pIndexData->reset_num, not the object's copy.
            instance.item_templates[obj.vnum].reset_num,
        )
    )
    ch.send(
        "Short description: %s\nLong description: %s\n"
        % (terminal.as_typed(obj.short_descr), terminal.as_typed(obj.description))
    )
    ch.send(
        "Wear bits: %s\nExtra bits: %s\n"
        % (
            merc.wear_bit_name(handler_item.stock_wear_flags(obj)),
            merc.extra_bit_name(handler_item.stock_extra_flags(obj)),
        )
    )
    ch.send(
        "Number: %d/%d  Weight: %d/%d/%d (10th pounds)\n"
        % (1, obj.get_number(), obj.weight, obj.get_weight(), obj.true_weight())
    )
    ch.send(
        "Level: %d  Cost: %d  Condition: %d  Timer: %d\n"
        % (obj.level, obj.cost, obj.condition, obj.timer)
    )

    # Stock obj->in_room, obj->in_obj and obj->carried_by are the object's
    # own holder: NULL unless it holds the object directly.
    holder = obj.environment
    in_room = cast("Room", holder) if holder is not None and holder.is_room else None  # Room: only a Room sets is_room (the test on the line)
    in_obj = cast("Items", holder) if holder is not None and holder.is_item else None  # Items: only an Items sets is_item (the test on the line)
    carried_by = cast("Living", holder) if holder is not None and holder.is_living else None  # Living: only a Living sets is_living (the test on the line)
    wear_loc = merc.WEAR_NONE
    if carried_by is not None:
        slot = obj.equipped_to
        for number, name in merc.wear_num_to_str.items():
            if slot is not None and name == slot:
                wear_loc = number
    ch.send(
        "In room: %d  In object: %s  Carried by: %s  Wear_loc: %d\n"
        % (
            0 if in_room is None else in_room.vnum,
            "(none)" if in_obj is None else terminal.as_typed(in_obj.short_descr),
            "(none)"
            if carried_by is None
            else terminal.as_typed(carried_by.name)
            if ch.can_see(carried_by)
            else "someone",
            wear_loc,
        )
    )
    ch.send(
        "Values: %d %d %d %d %d\n"
        % tuple(handler_item.stock_value(obj, i) for i in range(5))
    )

    # now give out vital statistics as per identify
    if obj.item_type in (merc.ITEM_SCROLL, merc.ITEM_POTION, merc.ITEM_PILL):
        ch.send("Level %d spells of:" % obj.value[0])
        for value in obj.value[1:5]:
            name = _spell_name(value)
            if name is not None:
                ch.send(" '%s'" % name)
        ch.send(".\n")
    elif obj.item_type in (merc.ITEM_WAND, merc.ITEM_STAFF):
        ch.send(
            "Has %d(%d) charges of level %d"
            % (obj.value[1], obj.value[2], obj.value[0])
        )
        name = _spell_name(obj.value[3])
        if name is not None:
            ch.send(" '%s'" % name)
        ch.send(".\n")
    elif obj.item_type == merc.ITEM_DRINK_CON:
        liquid = const.liq_table.get(obj.value[2])
        if liquid is not None:
            ch.send("It holds %s-colored %s.\n" % (liquid.color, liquid.name))
    elif obj.item_type == merc.ITEM_WEAPON:
        ch.send("Weapon type is ")
        ch.send(_WEAPON_TYPES.get(obj.value[0], "unknown") + "\n")
        if obj.new_format:
            ch.send(
                "Damage is %dd%d (average %d)\n"
                % (obj.value[1], obj.value[2], game_utils.c_div((1 + cast("int", obj.value[2])) * cast("int", obj.value[1]), 2))  # a new-format weapon (item type tested above): value[1] is its dice number, value[2] its dice size, numbers
            )
        else:
            ch.send(
                "Damage is %d to %d (average %d)\n"
                % (obj.value[1], obj.value[2], game_utils.c_div(cast("int", obj.value[1]) + cast("int", obj.value[2]), 2))  # an old-format weapon (item type tested above): value[1] and value[2] are its damage range, numbers
            )
        ch.send(
            "Damage noun is %s.\n"
            % (
                const.attack_table[cast("int", obj.value[3])].noun  # a weapon (item type tested above): value[3] is its attack type, a number
                if 0 < cast("int", obj.value[3]) < len(const.attack_table)  # a weapon (item type tested above): value[3] is its attack type, a number
                else "undefined"
            )
        )
        # Stock reads the weapon flags from value[4]; the port keeps them,
        # current, in item.flags.
        weapon_flags = handler_item.stock_weapon_flags(obj)
        if weapon_flags:
            ch.send("Weapons flags: %s\n" % merc.weapon_bit_name(weapon_flags))
    elif obj.item_type == merc.ITEM_ARMOR:
        ch.send(
            "Armor class is %d pierce, %d bash, %d slash, and %d vs. magic\n"
            % (obj.value[0], obj.value[1], obj.value[2], obj.value[3])
        )
    elif obj.item_type == merc.ITEM_CONTAINER:
        ch.send(
            "Capacity: %d#  Maximum weight: %d#  flags: %s\n"
            % (obj.value[0], obj.value[3], merc.cont_bit_name(cast("int", obj.value[1])))  # a container (item type tested above): value[1] is its flags, a number
        )
        if obj.value[4] != 100:
            ch.send("Weight multiplier: %d%%\n" % obj.value[4])

    # Stock walks obj->extra_descr, then pIndexData->extra_descr, each with
    # a space between keywords, and none between the two lists. The port
    # copies the index's list into the object's own when it is made, and
    # string ed puts new ones in front, so the index's copies are the tail.
    own_eds, index_eds = handler_item.split_index_tail(
        obj.extra_descr, getattr(_template(obj), "extra_descr", [])
    )
    if own_eds or index_eds:
        ch.send(
            "Extra description keywords: '%s%s'\n"
            % (
                terminal.as_typed(" ".join(ed.keyword for ed in own_eds)),
                terminal.as_typed(" ".join(ed.keyword for ed in index_eds)),
            )
        )

    # Stock walks obj->affected (with the duration), then, when the object
    # is not enchanted, pIndexData->affected ("level %d." and no weapon
    # case). An object holds no copy of its index's affects (stock db.c
    # create_object; handler.c reads the index live).
    own_affects = list(obj.affected)
    index_affects = []
    if not obj.enchanted:
        index_affects = list(getattr(_template(obj), "affected", []))
    for paf in own_affects:
        ch.send(
            "Affects %s by %d, level %d"
            % (merc.affect_loc_name(paf.location), paf.modifier, paf.level)
        )
        if paf.duration > -1:
            ch.send(", %d hours.\n" % paf.duration)
        else:
            ch.send(".\n")
        if paf.bitvector:
            ch.send(_bit_line(paf))
    for paf in index_affects:
        ch.send(
            "Affects %s by %d, level %d.\n"
            % (merc.affect_loc_name(paf.location), paf.modifier, paf.level)
        )
        if paf.bitvector:
            ch.send(_bit_line(paf, weapon_case=False))


api.register("ostat", do_ostat, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
