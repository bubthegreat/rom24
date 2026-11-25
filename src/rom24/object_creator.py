from __future__ import annotations

__author__ = "syn"

import copy
import sys
import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import game_utils
from rom24 import handler_game
from rom24 import handler_item
from rom24 import handler_room
from rom24 import world_classes
from rom24 import merc
from rom24 import handler_npc
from rom24 import special
from rom24 import state_checks
from rom24 import instance

if TYPE_CHECKING:
    from typing import TypedDict

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.world_classes import Shop

    class IndexFields(TypedDict):
        """index_fields' result: what create_object(index, -1) gives the
        fields fwrite_obj writes only when they differ."""

        name: str
        short_descr: str
        description: str
        item_type: str | int
        weight: int
        level: int
        value: list[int | str]


def create_room(room_template: Room) -> Room:
    if room_template is None:
        logger.critical("Create_room: No roomTemplate given.")
        sys.exit(1)

    room = handler_room.Room(room_template)
    return room


def clone_room(parent: Room, clone: Room) -> None:
    if not parent or not clone:
        return
    """Clone a room, minus contents and exits"""
    clone = handler_room.Room(parent)
    clone.inventory = None  # ty: ignore[invalid-assignment] dead code (no caller): a Room's people is a read-only property, so the line below raises AttributeError, as before (wave-7 backlog, dead code)
    clone.people = None  # ty: ignore[invalid-assignment] dead code (no caller): a Room's people is a read-only property, so the line below raises AttributeError, as before (wave-7 backlog, dead code)
    clone.inventory = []
    clone.people = []  # ty: ignore[invalid-assignment] dead code (no caller): a Room's people is a read-only property, so the line below raises AttributeError, as before (wave-7 backlog, dead code)


def setup_exits() -> None:
    for room in instance.rooms.values():
        if room.exit:
            for door, pexit in enumerate(room.exit):
                if pexit:
                    iexit = world_classes.Exit(pexit)
                    room.exit[door] = iexit


def create_shop(shopTemplate: Shop, keeper: Npc, room: Room) -> None:
    shop = world_classes.Shop()
    shop.buy_type = shopTemplate.template_buy_type  # ty: ignore[missing-attribute] dead code (no caller): Shop has no template_buy_type, so this raises AttributeError, as before (wave-7 backlog, dead code)
    shop.mobTemplate = shopTemplate.template_keeper  # ty: ignore[missing-attribute] dead code (no caller): Shop has no template_keeper or mobTemplate, so this raises AttributeError, as before (wave-7 backlog, dead code)
    shop.keeper_instance = keeper.instance_id  # ty: ignore[missing-attribute] dead code (no caller): Shop has no keeper_instance, so this raises AttributeError, as before (wave-7 backlog, dead code)
    shop.room_instance = room.instance_id  # ty: ignore[missing-attribute] dead code (no caller): Shop has no room_instance, so this raises AttributeError, as before (wave-7 backlog, dead code)
    shop.close_hour = shopTemplate.template_close_hour  # ty: ignore[missing-attribute] dead code (no caller): Shop has no template_close_hour, so this raises AttributeError, as before (wave-7 backlog, dead code)
    shop.open_hour = shopTemplate.template_open_hour  # ty: ignore[missing-attribute] dead code (no caller): Shop has no template_open_hour, so this raises AttributeError, as before (wave-7 backlog, dead code)
    shop.profit_buy = shopTemplate.template_profit_buy  # ty: ignore[missing-attribute] dead code (no caller): Shop has no template_profit_buy, so this raises AttributeError, as before (wave-7 backlog, dead code)
    shop.profit_sell = shopTemplate.template_profit_sell  # ty: ignore[missing-attribute] dead code (no caller): Shop has no template_profit_sell, so this raises AttributeError, as before (wave-7 backlog, dead code)


def clone_shop(parent: Shop, clone: Shop, room: Room, keeper: Npc) -> None:
    clone.buy_type = parent.buy_type
    clone.mobTemplate = parent.keeper  # ty: ignore[missing-attribute] dead code (no caller): Shop has no mobTemplate, so this raises AttributeError, as before (wave-7 backlog, dead code)
    clone.keeper_instance = keeper.instance_id  # ty: ignore[missing-attribute] dead code (no caller): Shop has no keeper_instance, so this raises AttributeError, as before (wave-7 backlog, dead code)
    clone.room_instance = room.instance_id  # ty: ignore[missing-attribute] dead code (no caller): Shop has no room_instance, so this raises AttributeError, as before (wave-7 backlog, dead code)
    clone.close_hour = parent.close_hour
    clone.open_hour = parent.open_hour
    clone.profit_buy = parent.profit_buy
    clone.profit_sell = parent.profit_sell


def create_mobile(npc_template: Npc) -> Npc:
    if npc_template is None:
        logger.critical("Create_mobile: None pMobIndex.")
        sys.exit(1)

    npc = handler_npc.Npc(npc_template)
    npc.id = game_utils.get_mob_id()
    if npc_template.spec_fun:
        # A template holds the spec's name (Npc.spec_fun's note).
        npc.spec_fun = special.spec_table[cast(str, npc_template.spec_fun)]
    npc.prompt = None

    if npc_template.wealth == 0:
        npc.silver = 0
        npc.gold = 0
    else:
        wealth = game_utils.number_range(game_utils.c_div(npc_template.wealth, 2), game_utils.c_div(3 * npc_template.wealth, 2))
        npc.gold = game_utils.number_range(game_utils.c_div(wealth, 200), game_utils.c_div(wealth, 100))
        npc.silver = wealth - (npc.gold * 100)

    if npc_template.new_format:
        # load in new style */
        # read from prototype */
        # npc.group = npc_template.group
        # npc.act.bits = npc_template.act.bits
        # Stock db.c 1562 assigns comm. The template's comm is Living's
        # default (COMM_PROMPT | COMM_COMBINE), which a stock index has not.
        npc.comm.bits = merc.COMM_NOCHANNELS | merc.COMM_NOSHOUT | merc.COMM_NOTELL
        # npc.affected_by.bits = npc_template.affected_by.bits
        # npc.alignment = npc_template.alignment
        # npc.level = npc_template.level
        # npc.hitroll = npc_template.hitroll
        # Stock db.c 1567: the damage dice's bonus is the mob's damroll.
        npc.damroll = npc_template.dam_dice[merc.DICE_BONUS]
        npc.max_hit = (
            game_utils.dice(
                npc_template.hit_dice[merc.DICE_NUMBER],
                npc_template.hit_dice[merc.DICE_TYPE],
            )
            + npc_template.hit_dice[merc.DICE_BONUS]
        )
        npc.hit = npc.max_hit
        npc.max_mana = (
            game_utils.dice(
                npc_template.mana_dice[merc.DICE_NUMBER],
                npc_template.mana_dice[merc.DICE_TYPE],
            )
            + npc_template.mana_dice[merc.DICE_BONUS]
        )
        npc.mana = npc.max_mana
        npc.damage[merc.DICE_NUMBER] = npc_template.dam_dice[merc.DICE_NUMBER]
        npc.damage[merc.DICE_TYPE] = npc_template.dam_dice[merc.DICE_TYPE]
        # npc.dam_type = npc_template.dam_type
        if npc.dam_type == 0:
            num = game_utils.number_range(1, 3)
            if num == 1:
                npc.dam_type = 3  # slash */
            elif num == 2:
                npc.dam_type = 7  # pound */
            elif num == 3:
                npc.dam_type = 11  # pierce */
        for i in range(4):
            npc.armor[i] = npc_template.armor[i]
        # npc.off_flags.bits = npc_template.off_flags.bits
        # npc.imm_flags.bits = npc_template.imm_flags.bits
        # npc.res_flags.bits = npc_template.res_flags.bits
        # npc.vuln_flags.bits = npc_template.vuln_flags.bits
        # npc.start_pos = npc_template.start_pos
        # npc.default_pos = npc_template.default_pos
        # npc.sex = npc_template.sex
        # Stock db.c 1594-1596: "either" (3) becomes male or female.
        if npc.sex == 3:  # random sex */
            npc.sex = game_utils.number_range(1, 2)
        # npc.race = npc_template.race
        # npc.form.bits = npc_template.form.bits
        # npc.parts.bits = npc_template.parts.bits
        # npc.size = int(npc_template.size)
        # npc.material = npc_template.material

        # computed on the spot */
        for i in range(merc.MAX_STATS):
            npc.perm_stat[i] = min(25, 11 + game_utils.c_div(npc.level, 4))

        if npc.act.is_set(merc.ACT_WARRIOR):
            npc.perm_stat[merc.STAT_STR] += 3
            npc.perm_stat[merc.STAT_INT] -= 1
            npc.perm_stat[merc.STAT_CON] += 2

        if npc.act.is_set(merc.ACT_THIEF):
            npc.perm_stat[merc.STAT_DEX] += 3
            npc.perm_stat[merc.STAT_INT] += 1
            npc.perm_stat[merc.STAT_WIS] -= 1

        if npc.act.is_set(merc.ACT_CLERIC):
            npc.perm_stat[merc.STAT_WIS] += 3
            npc.perm_stat[merc.STAT_DEX] -= 1
            npc.perm_stat[merc.STAT_STR] += 1

        if npc.act.is_set(merc.ACT_MAGE):
            npc.perm_stat[merc.STAT_INT] += 3
            npc.perm_stat[merc.STAT_STR] -= 1
            npc.perm_stat[merc.STAT_DEX] += 1

        if npc.is_npc() and npc.off_flags.is_set(merc.OFF_FAST):
            npc.perm_stat[merc.STAT_DEX] += 2

        npc.perm_stat[merc.STAT_STR] += npc.size - merc.SIZE_MEDIUM
        # npc.size - SIZE_MEDIUM is negative for SIZE_TINY/SMALL; c_div
        # truncates toward zero like stock's `/` instead of floor `//`.
        npc.perm_stat[merc.STAT_CON] += game_utils.c_div(
            npc.size - merc.SIZE_MEDIUM, 2
        )
        af = handler_game.AFFECT_DATA()
        # let's get some spell action */
        if npc.is_affected(merc.AFF_SANCTUARY):
            af.where = merc.TO_AFFECTS
            af.type = "sanctuary"  # ty: ignore[invalid-assignment] AFFECT_DATA.type reads as int (its 0 placeholder) until Row 12 declares it; it holds a skill name
            af.level = npc.level
            af.duration = -1
            af.location = merc.APPLY_NONE
            af.modifier = 0
            af.bitvector = merc.AFF_SANCTUARY
            npc.affect_add(af)

        if npc.is_affected(merc.AFF_HASTE):
            af.where = merc.TO_AFFECTS
            af.type = "haste"  # ty: ignore[invalid-assignment] AFFECT_DATA.type reads as int (its 0 placeholder) until Row 12 declares it; it holds a skill name
            af.level = npc.level
            af.duration = -1
            af.location = merc.APPLY_DEX
            af.modifier = 1 + (npc.level >= 18) + (npc.level >= 25) + (npc.level >= 32)
            af.bitvector = merc.AFF_HASTE
            npc.affect_add(af)

        if npc.is_affected(merc.AFF_PROTECT_EVIL):
            af.where = merc.TO_AFFECTS
            af.type = "protection evil"  # ty: ignore[invalid-assignment] AFFECT_DATA.type reads as int (its 0 placeholder) until Row 12 declares it; it holds a skill name
            af.level = npc.level
            af.duration = -1
            af.location = merc.APPLY_SAVES
            af.modifier = -1
            af.bitvector = merc.AFF_PROTECT_EVIL
            npc.affect_add(af)

        if npc.is_affected(merc.AFF_PROTECT_GOOD):
            af.where = merc.TO_AFFECTS
            af.type = "protection good"  # ty: ignore[invalid-assignment] AFFECT_DATA.type reads as int (its 0 placeholder) until Row 12 declares it; it holds a skill name
            af.level = npc.level
            af.duration = -1
            af.location = merc.APPLY_SAVES
            af.modifier = -1
            af.bitvector = merc.AFF_PROTECT_GOOD
            npc.affect_add(af)
    else:  # read in old format and convert */
        # npc.act.bits = npc_template.act.bits
        # npc.affected_by.bits = npc_template.affected_by.bits
        # npc.alignment = npc_template.alignment
        # npc.level = npc_template.level
        # npc.hitroll = npc_template.hitroll
        npc.damroll = 0
        npc.max_hit = npc.level * 8 + game_utils.number_range(
            game_utils.c_div(npc.level * npc.level, 4), npc.level * npc.level
        )
        # Stock assigns a float multiply back into an int field
        # (mob->max_hit *= .9), which truncates toward zero on assignment;
        # `*= 0.9` alone leaves npc.max_hit a Python float.
        npc.max_hit = int(npc.max_hit * 0.9)
        npc.hit = npc.max_hit
        npc.max_mana = 100 + game_utils.dice(npc.level, 10)
        npc.mana = npc.max_mana
        num = game_utils.number_range(1, 3)
        if num == 1:
            npc.dam_type = 3  # slash */
        elif num == 2:
            npc.dam_type = 7  # pound */
        elif num == 3:
            npc.dam_type = 11  # pierce */
        for i in range(3):
            npc.armor[i] = game_utils.interpolate(npc.level, 100, -100)
        npc.armor[3] = game_utils.interpolate(npc.level, 100, 0)
        # npc.race = npc_template.race
        # npc.off_flags.bits = npc_template.off_flags.bits
        # npc.imm_flags.bits = npc_template.imm_flags.bits
        # npc.res_flags.bits = npc_template.res_flags.bits
        # npc.vuln_flags.bits = npc_template.vuln_flags.bits
        # npc.start_pos = npc_template.start_pos
        # npc.default_pos = npc_template.default_pos
        # npc.sex = npc_template.sex
        # npc.form.bits = npc_template.form.bits
        # npc.parts.bits = npc_template.parts.bits
        npc.size = merc.SIZE_MEDIUM
        npc.material = ""

        for i in range(merc.MAX_STATS):
            npc.perm_stat[i] = 11 + game_utils.c_div(npc.level, 4)
    npc.position = npc.start_pos

    # link the mob to the world list */
    return npc


# duplicate a mobile exactly -- except inventory */
def clone_mobile(parent: Npc, clone: Npc) -> None:
    if not parent or not clone or not state_checks.IS_NPC(parent):
        return

    # start fixing values */
    clone.name = parent.name
    clone.version = parent.version
    clone.short_descr = parent.short_descr
    clone.long_descr = parent.long_descr
    clone.description = parent.description
    clone.group = parent.group
    clone.sex = parent.sex
    clone.guild = parent.guild
    clone.race = parent.race
    clone.level = parent.level
    clone.trust = 0
    clone.timer = parent.timer
    clone.wait = parent.wait
    clone.hit = parent.hit
    clone.max_hit = parent.max_hit
    clone.mana = parent.mana
    clone.max_mana = parent.max_mana
    clone.move = parent.move
    clone.max_move = parent.max_move
    clone.gold = parent.gold
    clone.silver = parent.silver
    clone.exp = parent.exp
    # Stock copies each flag word by value; a Bit is an object, so copy it
    # (an assignment made the clone share the parent's flags).
    clone.act = copy.copy(parent.act)
    clone.comm = copy.copy(parent.comm)
    clone.imm_flags = copy.copy(parent.imm_flags)
    clone.res_flags = copy.copy(parent.res_flags)
    clone.vuln_flags = copy.copy(parent.vuln_flags)
    clone.invis_level = parent.invis_level
    clone.affected_by = copy.copy(parent.affected_by)
    clone.position = parent.position
    clone.practice = getattr(parent, "practice", 0)  # ty: ignore[invalid-assignment] a PC-only field: stock clone_mobile copies practice (db.c 1783); the port's Npc has none until this sets it on the clone
    clone.train = getattr(parent, "train", 0)  # ty: ignore[invalid-assignment] a PC-only field: stock clone_mobile copies train (db.c 1784); the port's Npc has none until this sets it on the clone
    clone.saving_throw = parent.saving_throw
    clone.alignment = parent.alignment
    clone.hitroll = parent.hitroll
    clone.damroll = parent.damroll
    clone.wimpy = parent.wimpy
    clone.form = copy.copy(parent.form)
    clone.parts = copy.copy(parent.parts)
    clone.size = parent.size
    clone.material = parent.material
    clone.off_flags = copy.copy(parent.off_flags)
    clone.dam_type = parent.dam_type
    clone.start_pos = parent.start_pos
    clone.default_pos = parent.default_pos
    clone.spec_fun = parent.spec_fun

    for i in range(4):
        clone.armor[i] = parent.armor[i]

    for i in range(merc.MAX_STATS):
        clone.perm_stat[i] = parent.perm_stat[i]
        clone.mod_stat[i] = parent.mod_stat[i]

    for i in range(3):
        clone.damage[i] = parent.damage[i]

    # now add the affects */
    for paf in parent.affected:
        clone.affect_add(paf)


# * Create an instance of an object.
def index_fields(item_template: Items) -> IndexFields:
    """What stock db.c create_object(pObjIndex, -1) (1824-1966) gives the
    fields save.c fwrite_obj writes only when they differ (433-467: Name,
    ShD, Desc, Ityp, Wt, Lev and Val; ExtF and WeaF are the index's flags).
    fread_obj starts from create_object(index, -1) (save.c 1375), so these
    are what a field the pfile did not write reads as. Level -1 draws no
    random number: no fuzzed level, cost or value."""
    value: list[int | str] = list(item_template.value)
    if item_template.item_type == merc.ITEM_LIGHT:
        # db.c 1877-1880.
        if value[2] == 999:
            value[2] = -1
    elif item_template.item_type == merc.ITEM_JUKEBOX:
        # db.c 1906-1909.
        value = [-1] * 5
    elif item_template.item_type == merc.ITEM_MONEY and not item_template.new_format:
        # db.c 1951-1954: the cost, which is the index's at level -1.
        value[0] = item_template.cost
    return {
        "name": item_template.name,
        "short_descr": item_template.short_descr,
        "description": item_template.description,
        "item_type": item_template.item_type,
        "weight": item_template.weight,
        # db.c 1842-1845: an old-format index gives UMAX(0, level).
        "level": item_template.level if item_template.new_format else 0,
        "value": value,
    }


def create_item(item_template: Items, level: int, prev_instance_id: int | None = None) -> Items:
    if not item_template:
        logger.critical("Create_object: No objTemplate.")
        sys.exit(1)

    item = handler_item.Items(item_template)
    # Stock db.c create_object copies only the index's APPLY_SPELL_AFFECT
    # affects (1956-1958, below); an object that is not enchanted reads the
    # rest from its index live (handler.c equip_char, unequip_char,
    # reset_char, affect_check). Copying them all here made those readers
    # count each index affect twice.
    item.affected = []
    if not prev_instance_id:
        pass  # item.instancer()
    else:
        item.instance_id = prev_instance_id
    # item.instance_setup()
    # item.enchanted = False

    if item_template.new_format is False:
        item.level = max(0, level)
    # Stock create_object never sets obj->condition (new_obj zeroes it).
    item.condition = 0

    # Stock db.c 1862-1866: the index's cost (already copied) when level is
    # -1 or the index is new format; a fuzzed one only for an old index.
    if level != -1 and not item_template.new_format:
        item.cost = (
            game_utils.number_fuzzy(10)
            * game_utils.number_fuzzy(level)
            * game_utils.number_fuzzy(level)
        )

        # Mess with object properties.
    if item.item_type == merc.ITEM_LIGHT:
        if item.value[2] == 999:
            item.value[2] = -1
    elif (
        item.item_type == merc.ITEM_FURNITURE
        or item.item_type == merc.ITEM_TRASH
        or item.item_type == merc.ITEM_CONTAINER
        or item.item_type == merc.ITEM_DRINK_CON
        or item.item_type == merc.ITEM_KEY
        or item.item_type == merc.ITEM_FOOD
        or item.item_type == merc.ITEM_BOAT
        or item.item_type == merc.ITEM_CORPSE_NPC
        or item.item_type == merc.ITEM_CORPSE_PC
        or item.item_type == merc.ITEM_FOUNTAIN
        or item.item_type == merc.ITEM_MAP
        or item.item_type == merc.ITEM_CLOTHING
        or item.item_type == merc.ITEM_PORTAL
    ):
        if not item_template.new_format:
            item.cost = game_utils.c_div(item.cost, 5)
    elif (
        item.item_type == merc.ITEM_TREASURE
        or item.item_type == merc.ITEM_WARP_STONE
        or item.item_type == merc.ITEM_ROOM_KEY
        or item.item_type == merc.ITEM_GEM
        or item.item_type == merc.ITEM_JEWELRY
    ):
        pass
    elif item.item_type == merc.ITEM_JUKEBOX:
        item.value = [-1 for i in range(5)]
    # value[0] of a scroll, wand, staff, potion or pill is its level, and
    # value[1] of a wand or staff its charges: numbers (only value[1..4] of
    # a scroll, potion or pill and value[3] of a wand or staff are spells).
    elif item.item_type == merc.ITEM_SCROLL:
        if level != -1 and not item_template.new_format:
            item.value[0] = game_utils.number_fuzzy(cast(int, item.value[0]))
    elif item.item_type == merc.ITEM_WAND or item.item_type == merc.ITEM_STAFF:
        if level != -1 and not item_template.new_format:
            item.value[0] = game_utils.number_fuzzy(cast(int, item.value[0]))
            item.value[1] = game_utils.number_fuzzy(cast(int, item.value[1]))
            item.value[2] = item.value[1]
        if not item_template.new_format:
            item.cost *= 2
    elif item.item_type == merc.ITEM_WEAPON:
        if level != -1 and not item_template.new_format:
            item.value[1] = game_utils.number_fuzzy(
                game_utils.number_fuzzy(game_utils.c_div(1 * level, 4) + 2)
            )
            item.value[2] = game_utils.number_fuzzy(
                game_utils.number_fuzzy(game_utils.c_div(3 * level, 4) + 6)
            )
    elif item.item_type == merc.ITEM_ARMOR:
        if level != -1 and not item_template.new_format:
            item.value[0] = game_utils.number_fuzzy(game_utils.c_div(level, 5) + 3)
            item.value[1] = game_utils.number_fuzzy(game_utils.c_div(level, 5) + 3)
            item.value[2] = game_utils.number_fuzzy(game_utils.c_div(level, 5) + 3)
    elif item.item_type == merc.ITEM_POTION or item.item_type == merc.ITEM_PILL:
        if level != -1 and not item_template.new_format:
            item.value[0] = game_utils.number_fuzzy(
                game_utils.number_fuzzy(cast(int, item.value[0]))
            )
    elif item.item_type == merc.ITEM_MONEY:
        if not item_template.new_format:
            item.value[0] = item.cost
    else:
        logger.error(
            "Bad item_type objTemplate vnum: %s(%s)"
            % (item_template.vnum, item.item_type)
        )

    # Stock db.c create_object 1957-1959: affect_to_obj for each index
    # affect at APPLY_SPELL_AFFECT. equip_char gives those spells only
    # through this copy (handler.c 1604-1612 skips them in the index loop).
    for paf in item_template.affected:
        if paf.location == merc.APPLY_SPELL_AFFECT:
            item.affect_add(paf)
    return item


# duplicate an object exactly -- except contents */
def clone_item(parent: Items, clone: Items) -> None:
    """Stock db.c clone_object (1969-2011): fill `clone` in place with the
    parent's values. It used to build a new Items(parent) and return it,
    and every caller threw that away: the clone kept its template's
    values, and the copy stayed registered as an orphan item."""
    if not parent or not clone:
        return

    # start fixing the object */
    clone.name = parent.name
    clone.short_descr = parent.short_descr
    clone.description = parent.description
    clone.item_type = parent.item_type
    # extra_flags and wear_flags. The port keeps them, and the weapon flags
    # stock keeps in value[4], as names in item.flags.
    clone.flags = copy.deepcopy(parent.flags)
    clone.weight = parent.weight
    clone.cost = parent.cost
    clone.level = parent.level
    clone.condition = parent.condition
    clone.material = parent.material
    clone.timer = parent.timer
    clone.value = list(parent.value)

    # affects */
    clone.enchanted = parent.enchanted
    # Stock db.c clone_object 1998-1999: affect_to_obj(clone, paf) for each
    # of the parent's affects, added to whatever the clone already holds.
    # Every caller makes the clone with create_object first, so it holds
    # its index's APPLY_SPELL_AFFECT copies (1956-1958) and nothing else;
    # stock keeps those, so an object whose index has such an affect is
    # cloned with two copies. (Task 13 cleared the list first, because the
    # port then copied every index affect into a new object; it no longer
    # does.)
    for paf in parent.affected:
        clone.affect_add(paf)

    # extended desc */
    # Stock db.c 2003-2010 puts a copy of each of the parent's own extra
    # descriptions at the head of the clone's list (so they end up
    # reversed); both read the index's list live. The port keeps a copy of
    # the index's list as the tail of each object's own.
    # A parent whose list cannot be split from its index's copy
    # (handler_item.index_copy_unknown) is copied in its own order: its
    # own entries cannot be told from a stale copy, and reversing them
    # could put an own entry with the index's keyword last, where the
    # clone's first save would take it for the copy (fix round 3).
    template = instance.item_templates.get(parent.vnum)
    index_eds = template.extra_descr if template is not None else []
    own, tail = handler_item.split_index_tail(parent.extra_descr, index_eds)
    if handler_item.index_copy_unknown(own, tail, index_eds):
        order = own
    else:
        order = list(reversed(own)) + tail
    clone.extra_descr = [
        world_classes.ExtraDescrData(keyword=ed.keyword, description=ed.description)
        for ed in order
    ]


# * Create a 'money' obj.
def create_money(gold: int, silver: int) -> Items:
    if gold < 0 or silver < 0 or (gold == 0 and silver == 0):
        logger.warning("BUG: Create_money: zero or negative money. %d ", min(gold, silver))
        gold = max(1, gold)
        silver = max(1, silver)

    if gold == 0 and silver == 1:
        item = create_item(instance.item_templates[merc.OBJ_VNUM_SILVER_ONE], 0)
    elif gold == 1 and silver == 0:
        item = create_item(instance.item_templates[merc.OBJ_VNUM_GOLD_ONE], 0)
    elif silver == 0:
        item = create_item(instance.item_templates[merc.OBJ_VNUM_GOLD_SOME], 0)
        item.short_descr = item.short_descr % gold
        item.value[1] = gold
        item.cost = gold
        item.weight = game_utils.c_div(gold, 5)
    elif gold == 0:
        item = create_item(instance.item_templates[merc.OBJ_VNUM_SILVER_SOME], 0)
        item.short_descr = item.short_descr % silver
        item.value[0] = silver
        item.cost = silver
        item.weight = game_utils.c_div(silver, 20)
    else:
        item = create_item(instance.item_templates[merc.OBJ_VNUM_COINS], 0)
        # Stock handler.c create_money 2290: sprintf(buf, short_descr,
        # silver, gold) on "%d silver coins and %d gold coins".
        item.short_descr = item.short_descr % (silver, gold)
        item.value[0] = silver
        item.value[1] = gold
        item.cost = 100 * gold + silver
        item.weight = game_utils.c_div(gold, 5) + game_utils.c_div(silver, 20)
    return item
