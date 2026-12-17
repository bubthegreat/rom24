"""Every flag member has the bit stock's merc.h gives it, and no flag is
missing. Needs the stock source, which is not in the repository
(.superpowers/ref/rom24b6); skipped without it."""

import pathlib
import re

import pytest

from rom24 import flags

MERC_H = pathlib.Path(__file__).parents[1] / ".superpowers/ref/rom24b6/src/merc.h"

pytestmark = pytest.mark.skipif(not MERC_H.exists(), reason="no stock source")

PREFIXES = {
    "ACT_": flags.ActFlag,
    "PLR_": flags.PlrFlag,
    "AFF_": flags.AffectFlag,
    "OFF_": flags.OffFlag,
    "ASSIST_": flags.OffFlag,
    "IMM_": flags.ImmFlag,
    "RES_": flags.ImmFlag,
    "VULN_": flags.ImmFlag,
    "FORM_": flags.FormFlag,
    "PART_": flags.PartFlag,
    "COMM_": flags.CommFlag,
    "EX_": flags.ExitFlag,
    "WIZ_": flags.WizFlag,
    "ROOM_": flags.RoomFlag,
    "GATE_": flags.GateFlag,
    "CONT_": flags.ContainerFlag,
    "STAND_": flags.FurnitureFlag,
    "SIT_": flags.FurnitureFlag,
    "REST_": flags.FurnitureFlag,
    "SLEEP_": flags.FurnitureFlag,
    "PUT_": flags.FurnitureFlag,
    "WEAPON_": flags.WeaponFlag,
}
# merc.h's name where the member takes the tables.c name, or the port's own.
RENAMED = {
    "ACT_IS_NPC": "NPC",
    "ACT_IS_HEALER": "HEALER",
    "ACT_IS_CHANGER": "CHANGER",
    "PLR_IS_NPC": "NPC",
    "PLR_CANLOOT": "CAN_LOOT",
    "OFF_KICK_DIRT": "DIRT_KICK",
    "WIZ_NEWBIE": "NEWBIES",
    "WEAPON_TWO_HANDS": "TWO_HANDED",
    "ITEM_NODROP": "NO_DROP",
    "ITEM_NOREMOVE": "NO_REMOVE",
    "ITEM_NOPURGE": "NO_PURGE",
    "ITEM_NONMETAL": "NON_METAL",
    "ITEM_NOLOCATE": "NO_LOCATE",
    "ITEM_NOUNCURSE": "NO_UNCURSE",
}
WEAR = ("ITEM_WEAR_", "ITEM_TAKE", "ITEM_WIELD", "ITEM_HOLD", "ITEM_NO_SAC")
UNUSED = {"AFF_UNUSED_FLAG"}


def _stock():
    """(family, member name, bit) for each flag merc.h defines."""
    defines = re.findall(r"^#define\s+(\w+)\s+(\(?)(\w+)\)?", MERC_H.read_text(errors="replace"), re.M)
    letters = {name: int(value) for name, _, value in defines if len(name) <= 2 and value.isdigit()}
    for name, paren, value in defines:
        if name in UNUSED or not (paren or name.startswith("CONT_")):
            continue  # a flag is written (A); an item type, weapon class or vnum is a bare number
        bit = letters.get(value) or int(value) if value in letters or value.isdigit() else None
        if bit is None:
            continue
        if name.startswith("ITEM_"):
            family = flags.WearFlag if name.startswith(WEAR) else flags.ExtraFlag
            short = name.removeprefix("ITEM_").removeprefix("WEAR_")
        else:
            prefix = next((p for p in PREFIXES if name.startswith(p)), None)
            if prefix is None:
                continue
            family = PREFIXES[prefix]
            whole = prefix == "ASSIST_" or family is flags.FurnitureFlag
            short = name if whole else name.removeprefix(prefix)
        yield family, RENAMED.get(name, short), bit


def test_every_stock_flag_has_its_member_and_bit():
    wrong = [
        (family.__name__, name, bit)
        for family, name, bit in _stock()
        if name not in family.__members__ or family[name] != bit
    ]
    assert wrong == []


def test_every_member_is_a_stock_flag():
    stock = {(family, int(bit)) for family, _, bit in _stock()}
    ours = {(family, int(member)) for family in {family for family, _ in stock} for member in family}
    assert len({family for family, _ in stock}) == 17
    assert ours - stock == {(flags.PlrFlag, 1 << 27)}  # omni, the port's own
