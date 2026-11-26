from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api
from rom24 import const
from rom24 import game_utils
from rom24 import instance
from rom24 import merc
from rom24.merc import (
    affect_loc_name,
    affect_bit_name,
    extra_bit_name,
    imm_bit_name,
    weapon_bit_name,
    cont_bit_name,
)
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items

# The port keeps an item's stock extra_flags and weapon value[4] bits as
# flag names. Rebuild the stock bit vectors for the stock *_bit_name text.
_EXTRA_BITS = (
    ("glow", merc.ITEM_GLOW),
    ("hum", merc.ITEM_HUM),
    ("dark", merc.ITEM_DARK),
    ("lock", merc.ITEM_LOCK),
    ("evil", merc.ITEM_EVIL),
    ("invis", merc.ITEM_INVIS),
    ("magic", merc.ITEM_MAGIC),
    ("no_drop", merc.ITEM_NODROP),
    ("bless", merc.ITEM_BLESS),
    ("anti_good", merc.ITEM_ANTI_GOOD),
    ("anti_evil", merc.ITEM_ANTI_EVIL),
    ("anti_neutral", merc.ITEM_ANTI_NEUTRAL),
    ("no_remove", merc.ITEM_NOREMOVE),
    ("inventory", merc.ITEM_INVENTORY),
    ("no_purge", merc.ITEM_NOPURGE),
    ("rot_death", merc.ITEM_ROT_DEATH),
    ("vis_death", merc.ITEM_VIS_DEATH),
    ("non_metal", merc.ITEM_NONMETAL),
    ("no_locate", merc.ITEM_NOLOCATE),
    ("melt_drop", merc.ITEM_MELT_DROP),
    ("had_timer", merc.ITEM_HAD_TIMER),
    ("sell_extract", merc.ITEM_SELL_EXTRACT),
    ("burn_proof", merc.ITEM_BURN_PROOF),
    ("no_uncurse", merc.ITEM_NOUNCURSE),
)
_WEAPON_BITS = (
    ("flaming", merc.WEAPON_FLAMING),
    ("frost", merc.WEAPON_FROST),
    ("vampiric", merc.WEAPON_VAMPIRIC),
    ("sharp", merc.WEAPON_SHARP),
    ("vorpal", merc.WEAPON_VORPAL),
    ("two_handed", merc.WEAPON_TWO_HANDS),
    ("shocking", merc.WEAPON_SHOCKING),
    ("poison", merc.WEAPON_POISON),
)
# Stock's weapon-type switch. The port stores the weapon class by name;
# "staff" is stock's WEAPON_SPEAR (const.c weapon_table).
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


def _bits(names: set[str], table: tuple[tuple[str, int], ...]) -> int:
    bits = 0
    for name, bit in table:
        if name in names:
            bits |= bit
    return bits


def _spell_name(value: int | str) -> str | None:
    """Stock prints skill_table[value].name when 0 <= value < MAX_SKILL.
    The port stores the spell's name; an empty slot is ""."""
    if isinstance(value, str):
        return const.skill_table[value].name if value in const.skill_table else None
    if isinstance(value, int) and 0 <= value < len(const.skill_table):
        return list(const.skill_table.values())[value].name
    return None


def _bit_line(paf: AFFECT_DATA, weapon_case: bool) -> str:
    if paf.where == merc.TO_AFFECTS:
        return "Adds %s affect.\n" % affect_bit_name(paf.bitvector)
    if paf.where == merc.TO_OBJECT:
        return "Adds %s object flag.\n" % extra_bit_name(paf.bitvector)
    if weapon_case and paf.where == merc.TO_WEAPON:
        return "Adds %s weapon flags.\n" % weapon_bit_name(paf.bitvector)
    if paf.where == merc.TO_IMMUNE:
        return "Adds immunity to %s.\n" % imm_bit_name(paf.bitvector)
    if paf.where == merc.TO_RESIST:
        return "Adds resistance to %s.\n" % imm_bit_name(paf.bitvector)
    if paf.where == merc.TO_VULN:
        return "Adds vulnerability to %s.\n" % imm_bit_name(paf.bitvector)
    return "Unknown bit %s: %s\n" % (paf.where, paf.bitvector)


@api.spell(
    "identify",
    skill_level={"mage": 15, "cleric": 16, "thief": 18, "warrior": 53},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(53),
    min_mana=12,
    beats=24,
    noun_damage="",
    msg_off="!Identify!",
    msg_obj="",
)
def spell_identify(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_identify, line for line."""
    ch = ctx.ch
    item = cast("Items", ctx.target)  # Items: a TAR_OBJ_INV spell's target is an object (see SpellCtx.target)
    if type(item) is int:
        item = instance.items[item]
    extra = _bits(item.item_attributes | item.item_restrictions, _EXTRA_BITS)
    ch.send(
        "Object '%s' is type %s, extra flags %s.\n"
        "Weight is %d, value is %d, level is %d.\n"
        % (
            # Stock magic.c 3234-3237: the object's name as typed.
            terminal.as_typed(item.name),
            item.item_type,
            extra_bit_name(extra),
            game_utils.c_div(item.weight, 10),
            item.cost,
            item.level,
        )
    )

    if item.item_type in (merc.ITEM_SCROLL, merc.ITEM_POTION, merc.ITEM_PILL):
        ch.send("Level %d spells of:" % item.value[0])
        for value in item.value[1:5]:
            name = _spell_name(value)
            if name is not None:
                ch.send(" '%s'" % name)
        ch.send(".\n")
    elif item.item_type in (merc.ITEM_WAND, merc.ITEM_STAFF):
        ch.send("Has %d charges of level %d" % (item.value[2], item.value[0]))
        name = _spell_name(item.value[3])
        if name is not None:
            ch.send(" '%s'" % name)
        ch.send(".\n")
    elif item.item_type == merc.ITEM_DRINK_CON:
        liquid = const.liq_table.get(item.value[2])
        if liquid is not None:
            ch.send("It holds %s-colored %s.\n" % (liquid.color, liquid.name))
    elif item.item_type == merc.ITEM_CONTAINER:
        ch.send(
            "Capacity: %d#  Maximum weight: %d#  flags: %s\n"
            % (item.value[0], item.value[3], cont_bit_name(cast("int", item.value[1])))  # a container (item type tested above): value[1] is its flags, a number
        )
        if item.value[4] != 100:
            ch.send("Weight multiplier: %d%%\n" % item.value[4])
    elif item.item_type == merc.ITEM_WEAPON:
        ch.send("Weapon type is %s.\n" % _WEAPON_TYPES.get(item.value[0], "unknown"))
        if item.new_format:
            ch.send(
                "Damage is %dd%d (average %d).\n"
                % (
                    item.value[1],
                    item.value[2],
                    game_utils.c_div((1 + cast("int", item.value[2])) * cast("int", item.value[1]), 2),  # a weapon (item type tested above): value[1] and value[2] are its dice numbers (only value[0], its class, is a name)
                )
            )
        else:
            ch.send(
                "Damage is %d to %d (average %d).\n"
                % (
                    item.value[1],
                    item.value[2],
                    game_utils.c_div(cast("int", item.value[1]) + cast("int", item.value[2]), 2),  # a weapon (item type tested above): value[1] and value[2] are its dice numbers (only value[0], its class, is a name)
                )
            )
        weapon_flags = _bits(item.weapon_attributes, _WEAPON_BITS)
        if weapon_flags:
            ch.send("Weapons flags: %s\n" % weapon_bit_name(weapon_flags))
    elif item.item_type == merc.ITEM_ARMOR:
        ch.send(
            "Armor class is %d pierce, %d bash, %d slash, and %d vs. magic.\n"
            % (item.value[0], item.value[1], item.value[2], item.value[3])
        )

    # Stock: the index affects first (only when not enchanted), then the
    # object's own affects with their duration.
    if not item.enchanted:
        for paf in instance.item_templates[item.vnum].affected:
            if paf.location != merc.APPLY_NONE and paf.modifier != 0:
                ch.send("Affects %s by %d.\n" % (affect_loc_name(paf.location), paf.modifier))
                if paf.bitvector:
                    ch.send(_bit_line(paf, weapon_case=False))

    for paf in item.affected:
        if paf.location != merc.APPLY_NONE and paf.modifier != 0:
            ch.send("Affects %s by %d" % (affect_loc_name(paf.location), paf.modifier))
            if paf.duration > -1:
                ch.send(", %d hours.\n" % paf.duration)
            else:
                ch.send(".\n")
            if paf.bitvector:
                ch.send(_bit_line(paf, weapon_case=True))
