"""KBK queststore.c: the Quest Store at Midgaard's altar, where quest
credits buy gear, boosts and pills (``redeem``, ``redeeminfo``), with KBK's
tables.c quest_reward_table and set_type_table, and each reward's
quest_reward_* function.

KBK's colour codes are left out, as the converter does. KBK's equip_char
and unequip_char count the pieces of each set that one wears, and its
check_set_item_* give and take the set's bonuses (check_set_item, which
hooks/remainder_handler.py calls on the engine's put_on and taken_off). Quests are not a cabal: a ghost may redeem its
credits.
"""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Any, NamedTuple, cast

from rom24 import api, game_utils, handler_game, instance, merc, object_creator
from rom24.flags import ImmFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_item import Items
    from rom24.living import Living

logger = logging.getLogger(__name__)

ROOM_VNUM_ALTAR = 3054  # KBK merc.h 1764
ARMOR, WEAPON, BOOST, MISC = range(4)  # KBK merc.h 1611-1614 REWARD_*
ALIGN_G, ALIGN_N, ALIGN_GN, ALIGN_E, ALIGN_GE, ALIGN_NE = 1, 2, 3, 4, 5, 6  # KBK merc.h 1870-1877
ETHOS_L, ETHOS_N, ETHOS_LN, ETHOS_C, ETHOS_LC, ETHOS_NC = 1, 2, 3, 4, 5, 6  # KBK merc.h 1880-1887
# KBK tables.c 1129-1137 set_type_table: a set's name.
SET_NAMES = (
    "",
    "Victory (Warrior)",
    "Consciousness (Channeler)",
    "Imperception (Thief)",
    "Devotion (Healer)",
    "Control (Elementalist)",
)


def _tables() -> types.ModuleType:
    """KBK's classes and player races, in KBK's order."""
    return api.pack_module("kbk/lib/creation_helpers.py")


class Reward(NamedTuple):
    """KBK tables.h struct quest_reward. ``classes`` and ``races`` are KBK's
    acc_class and acc_race, a 1 for each that may buy it."""

    keyword: str
    price: int
    kind: int
    set_item: int
    set: int
    vnum: int
    description: str
    classes: str
    races: str
    align: int
    ethos: int
    function: str  # its quest_reward_* function, without the prefix


# KBK tables.c 1025-1127.
QUEST_REWARDS = (
    Reward(
        "warrior set boots",
        2500,
        ARMOR,
        1,
        1,
        2966,
        "Boots fashioned for the strongest of warriors. Grant the March skill.",
        "1000000000000",
        "111111111111111111111111",
        7,
        7,
        "warrior_boots",
    ),
    Reward(
        "warrior set gauntlets",
        2500,
        ARMOR,
        1,
        1,
        2967,
        "Gloves fashioned for the strongest of warriors.",
        "1000000000000",
        "111111111111111111111111",
        7,
        7,
        "warrior_gauntlets",
    ),
    Reward(
        "warrior set plate",
        2500,
        ARMOR,
        1,
        1,
        2968,
        "Platemail fashioned for the strongest of warriors.",
        "1000000000000",
        "111111111111111111111111",
        7,
        7,
        "warrior_plate",
    ),
    Reward(
        "channeler set helm",
        2500,
        ARMOR,
        1,
        2,
        209,
        "A crest designed to allow clearer and more focused thought. Grants the Mana\nConduit skill.",
        "0000000100000",
        "111111111111111111111111",
        7,
        7,
        "channeler_helm",
    ),
    Reward(
        "channeler set necklace",
        2500,
        ARMOR,
        1,
        2,
        212,
        "A necklace of magical beads. Grants the Mana Disruption spell.",
        "0000000100000",
        "111111111111111111111111",
        7,
        7,
        "channeler_neck",
    ),
    Reward(
        "channeler set robe",
        2500,
        ARMOR,
        1,
        2,
        210,
        "A robe sewn of ethereal fibers. Grants the Mental Clarity skill.",
        "0000000100000",
        "111111111111111111111111",
        7,
        7,
        "channeler_robe",
    ),
    Reward(
        "channeler set ankh",
        2500,
        ARMOR,
        1,
        2,
        211,
        "A magical artifact from an ethereal realm. Can be invoked for a Displacement\neffect.",
        "0000000100000",
        "111111111111111111111111",
        7,
        7,
        "channeler_ankh",
    ),
    Reward(
        "thief set belt",
        2500,
        ARMOR,
        1,
        3,
        217,
        "An ethereal belt of pouches. Grants the Plant Explosives skill.",
        "0100000000000",
        "111111111111111111111111",
        7,
        7,
        "thief_belt",
    ),
    Reward(
        "thief set boots",
        2500,
        ARMOR,
        1,
        3,
        214,
        "A pair of lightweight blackened boots. Grant the Advanced Tripwire skill.",
        "0100000000000",
        "111111111111111111111111",
        7,
        7,
        "thief_boots",
    ),
    Reward(
        "thief set robe",
        2500,
        ARMOR,
        1,
        3,
        215,
        "A concealing robe forged from the essence of shadows. Grants the Shadowstep skill.",
        "0100000000000",
        "111111111111111111111111",
        7,
        7,
        "thief_robe",
    ),
    Reward(
        "healer set ring",
        2500,
        ARMOR,
        1,
        4,
        246,
        "A holy ring crafted from translucent gold. Grants the Resurrect spell.",
        "0000000000001",
        "111111111111111111111111",
        7,
        7,
        "healer_ring",
    ),
    Reward(
        "healer set sleeves",
        2500,
        ARMOR,
        1,
        4,
        247,
        "Silver-laced armguards from the heavens. Grants the Divine Transferrance spell.",
        "0000000000001",
        "111111111111111111111111",
        7,
        7,
        "healer_sleeves",
    ),
    Reward(
        "healer set bracelet",
        2500,
        ARMOR,
        1,
        4,
        248,
        "A blessed bracelet of pure aquamarine. Grants the Greater Regeneration skill.",
        "0000000000001",
        "111111111111111111111111",
        7,
        7,
        "healer_bracelet",
    ),
    Reward(
        "healer set statue",
        2500,
        ARMOR,
        1,
        4,
        249,
        "A statuette imbued with the essence of a goddess.",
        "0000000000001",
        "111111111111111111111111",
        7,
        7,
        "healer_statue",
    ),
    Reward(
        "elementalist set helm",
        2500,
        ARMOR,
        1,
        5,
        251,
        "A halo of frozen flame. Grants the Shatter Armor spell.",
        "0000000000100",
        "111111111111111111111111",
        7,
        7,
        "elementalist_helm",
    ),
    Reward(
        "elementalist set neck",
        2500,
        ARMOR,
        1,
        5,
        252,
        "A cloak of pure flowing water. Grants the Elemental Affinity skill.",
        "0000000000100",
        "111111111111111111111111",
        7,
        7,
        "elementalist_neck",
    ),
    Reward(
        "elementalist set belt",
        2500,
        ARMOR,
        1,
        5,
        250,
        "A cord of sparking electricity. Grants the Hurricane spell.",
        "0000000000100",
        "111111111111111111111111",
        7,
        7,
        "elementalist_belt",
    ),
    Reward(
        "elementalist set ankh",
        2500,
        ARMOR,
        1,
        5,
        253,
        "A pure, flickering flame.",
        "0000000000100",
        "111111111111111111111111",
        7,
        7,
        "elementalist_flame",
    ),
    Reward(
        "warrior set weapon",
        2500,
        WEAPON,
        1,
        1,
        2999,
        'A weapon fashioned for the strongest of warriors. This weapon\'s type can \nbe converted by saying the phrase, "Victory to the <weapon type>!"',
        "1000000000000",
        "111111111111111111111111",
        7,
        7,
        "warrior_weapon",
    ),
    Reward(
        "thief set weapon",
        2500,
        WEAPON,
        1,
        3,
        216,
        "A lightweight dagger forged from shadow.",
        "0100000000000",
        "111111111111111111111111",
        7,
        7,
        "thief_dagger",
    ),
    Reward(
        "hp boost",
        1000,
        BOOST,
        0,
        0,
        0,
        "Maximum HP raised by 10.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "hp_boost",
    ),
    Reward(
        "mana boost",
        1000,
        BOOST,
        0,
        0,
        0,
        "Maximum Mana raised by 30.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "mana_boost",
    ),
    Reward(
        "move boost",
        1000,
        BOOST,
        0,
        0,
        0,
        "Maximum Moves raised by 30.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "move_boost",
    ),
    Reward(
        "attack modifier",
        10000,
        BOOST,
        0,
        0,
        0,
        "One extra attack per round.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "attack_modifier",
    ),
    Reward(
        "damage reduction",
        4000,
        BOOST,
        0,
        0,
        0,
        "Damage received reduced by 1%.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "damage_reduction",
    ),
    Reward(
        "damage enhancement",
        2000,
        BOOST,
        0,
        0,
        0,
        "Damage dealt increased by 1%.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "damage_enhancer",
    ),
    Reward(
        "remove fire vuln",
        5000,
        BOOST,
        0,
        0,
        0,
        "Strips fire vulnerability.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "remove_vuln_fire",
    ),
    Reward(
        "remove cold vuln",
        5000,
        BOOST,
        0,
        0,
        0,
        "Strips cold vulnerability.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "remove_vuln_cold",
    ),
    Reward(
        "remove lightning vuln",
        5000,
        BOOST,
        0,
        0,
        0,
        "Strips lightning vulnerability.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "remove_vuln_lightning",
    ),
    Reward(
        "remove holy vuln",
        5000,
        BOOST,
        0,
        0,
        0,
        "Strips holy vulnerability.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "remove_vuln_holy",
    ),
    Reward(
        "remove negative vuln",
        5000,
        BOOST,
        0,
        0,
        0,
        "Strips negative vulnerability.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "remove_vuln_negative",
    ),
    Reward(
        "remove mental vuln",
        5000,
        BOOST,
        0,
        0,
        0,
        "Strips mental vulnerability.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "remove_vuln_mental",
    ),
    Reward(
        "remove bash vuln",
        5000,
        BOOST,
        0,
        0,
        0,
        "Strips bashing vulnerability.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "remove_vuln_bash",
    ),
    Reward(
        "remove iron vuln",
        5000,
        BOOST,
        0,
        0,
        0,
        "Strips iron vulnerability.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "remove_vuln_iron",
    ),
    Reward(
        "remove drowning vuln",
        5000,
        BOOST,
        0,
        0,
        0,
        "Strips drowning vulnerability.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "remove_vuln_drowning",
    ),
    Reward(
        "remove light vuln",
        5000,
        BOOST,
        0,
        0,
        0,
        "Strips light vulnerability.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "remove_vuln_light",
    ),
    Reward(
        "add slash resistance",
        7500,
        BOOST,
        0,
        0,
        0,
        "Grants resistance to slashing attacks.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "add_resist_slash",
    ),
    Reward(
        "add pierce resistance",
        7500,
        BOOST,
        0,
        0,
        0,
        "Grants resistance to piercing attacks.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "add_resist_pierce",
    ),
    Reward(
        "add bash resistance",
        7500,
        BOOST,
        0,
        0,
        0,
        "Grants resistance to bashing attacks.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "add_resist_bash",
    ),
    Reward(
        "pill of recall",
        250,
        MISC,
        0,
        0,
        0,
        "Buys one (1) pill of recall.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "pill_recall",
    ),
    Reward(
        "pill of serum",
        250,
        MISC,
        0,
        0,
        0,
        "Buys one (1) poison antidote.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "pill_antidote",
    ),
    Reward(
        "pill of purifying",
        250,
        MISC,
        0,
        0,
        0,
        "Buys one (1) plague-counteracting pill.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "pill_purifier",
    ),
    Reward(
        "pill of holy water",
        250,
        MISC,
        0,
        0,
        0,
        "Buys one (1) pill filled with holy water, used for removing curses.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "pill_holy_water",
    ),
    Reward(
        "pill of teleportation",
        250,
        MISC,
        0,
        0,
        0,
        "Buys one (1) teleportation pill.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "pill_teleport",
    ),
    Reward(
        "pill of flight",
        250,
        MISC,
        0,
        0,
        0,
        "Buys one (1) pill of flying.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "pill_flying",
    ),
    Reward(
        "pill of pass-door",
        250,
        MISC,
        0,
        0,
        0,
        "Buys one (1) pill of pass door.",
        "1111111111111",
        "111111111111111111111111",
        7,
        7,
        "pill_pass_door",
    ),
)


def _held(ch: Living) -> Any:  # noqa: ANN401 sections.py Char (state.char)
    """KBK's char_data of ``ch`` (sections.py Char): its quest_credits."""
    return api.pack_module("kbk/lib/state.py").char(ch)


def _credits(ch: Living) -> int:
    return cast("int", _held(ch).quest_credits)


def _add_credits(ch: Living, amount: int) -> None:
    held = _held(ch)
    held.quest_credits += amount


def _to_char(ch: Living, text: str) -> None:
    handler_game.act(text, ch, None, None, merc.TO_CHAR)


def _to_room(ch: Living, text: str) -> None:
    handler_game.act(text, ch, None, None, merc.TO_ROOM)


def _refund(ch: Living, keyword: str) -> bool:
    """The loop of KBK's rewards over quest_reward_table: the price of
    ``keyword`` comes back. KBK's vulnerability and resistance rewards look
    for keywords the table does not have ("remove_vuln_fire"): for them
    nothing comes back, and the reward goes on."""
    for reward in QUEST_REWARDS:
        if reward.keyword.lower() == keyword.lower():
            _to_char(ch, "You are refunded your quest credits.")
            _add_credits(ch, reward.price)
            return True
    return False


def check_already_has(ch: Living, vnum: int, keyword: str) -> bool:
    """KBK queststore.c check_already_has 614-643: one of these that is
    one's own already, and the price back. KBK's channeler necklace asks
    for "channeler set neck", which the table does not have: then nothing
    comes back, and another is made."""
    state = api.pack_module("kbk/lib/state.py")
    own = api.pack_module("kbk/lib/state.py").original_name(ch)
    for dup in state.carrying(ch):
        if dup.vnum == vnum and dup.owner and dup.owner.lower() == own.lower():
            _to_char(ch, "You can only carry one of those.")
            if _refund(ch, keyword):
                return True
    return False


def _give(ch: Living, vnum: int, mine: str, theirs: str) -> None:
    """A reward's object, made at level 55, is one's own (obj->owner)."""
    obj = object_creator.create_item(instance.item_templates[vnum], 55)
    _to_char(ch, mine)
    _to_room(ch, theirs)
    obj.owner = api.pack_module("kbk/lib/state.py").original_name(ch)
    ch.put(obj)


# KBK queststore.c 645-901: a set's item (vnum, the keyword check_already_has
# looks for, what one sees, what the room sees).
_SET_ITEMS: dict[str, tuple[int, str, str, str]] = {
    "warrior_boots": (2966, "warrior set boots", "A pair of steel boots", "A pair of steel boots"),
    "warrior_gauntlets": (
        2967,
        "warrior set gauntlets",
        "A pair of mithril-bound gauntlets",
        "A pair of mithril-bound gauntlets",
    ),
    "warrior_plate": (2968, "warrior set plate", "A steel battle chest", "A steel battle chest"),
    "warrior_weapon": (2999, "warrior set weapon", "A weapon", "A weapon"),
    "channeler_helm": (209, "channeler set helm", "A bejewelled crest", "A bejewelled crest"),
    "channeler_ankh": (211, "channeler set ankh", "An ankh", "An ankh crest"),
    "channeler_robe": (210, "channeler set robe", "An ethereal robe", "An ethereal robe"),
    "channeler_neck": (212, "channeler set neck", "A necklace", "A necklace"),
    "thief_boots": (214, "thief set boots", "A pair of boots", "A pair of boots"),
    "thief_robe": (215, "thief set robe", "A shroud", "A shroud"),
    "thief_dagger": (216, "thief set weapon", "A skewer", "A skewer"),
    "thief_belt": (217, "thief set belt", "A sash", "A sash"),
    "healer_ring": (246, "healer set ring", "A ring", "A ring"),
    "healer_sleeves": (247, "healer set sleeves", "A pair of sleeves", "A pair of sleeves"),
    "healer_bracelet": (248, "healer set bracelet", "A bracelet", "A bracelet"),
    "healer_statue": (249, "healer set statue", "A statuette", "A statuette"),
    "elementalist_helm": (251, "elementalist set helm", "A halo of frozen flame", "A halo of frozen flame"),
    "elementalist_neck": (252, "elementalist set neck", "A cloak of water", "A cloak of water"),
    "elementalist_belt": (250, "elementalist set belt", "A belt of electricity", "A belt of electricity"),
    "elementalist_flame": (253, "elementalist set ankh", "A pulsating flame", "A pulsating flame"),
}

# KBK queststore.c 1232-1300: the pills (KBK's line for oneself lacks "flashes").
_PILLS = {
    "pill_recall": 202,
    "pill_antidote": 203,
    "pill_purifier": 204,
    "pill_holy_water": 205,
    "pill_teleport": 206,
    "pill_flying": 207,
    "pill_pass_door": 208,
}

# KBK queststore.c 946-1230: (the flag it looks at, the flag it changes, what
# one hears when it has nothing to do, the keyword of its refund, what one
# hears then). KBK's lightning looks at cold, and its mental speaks of lightning.
_VULNS = {
    "remove_vuln_fire": (ImmFlag.FIRE, ImmFlag.FIRE, "fire.", "fire."),
    "remove_vuln_cold": (ImmFlag.COLD, ImmFlag.COLD, "cold.", "cold."),
    "remove_vuln_lightning": (ImmFlag.COLD, ImmFlag.LIGHTNING, "lightning.", "lightning."),
    "remove_vuln_holy": (ImmFlag.HOLY, ImmFlag.HOLY, "holy attacks.", "holy attacks."),
    "remove_vuln_negative": (ImmFlag.NEGATIVE, ImmFlag.NEGATIVE, "negative attacks.", "negative attacks."),
    "remove_vuln_mental": (ImmFlag.MENTAL, ImmFlag.MENTAL, "lightning.", "mental attacks."),
    "remove_vuln_bash": (ImmFlag.BASH, ImmFlag.BASH, "bashing.", "bashing attacks."),
    "remove_vuln_drowning": (ImmFlag.DROWNING, ImmFlag.DROWNING, "drowning.", "drowning."),
    "remove_vuln_iron": (ImmFlag.IRON, ImmFlag.IRON, "iron.", "iron-based attacks."),
    "remove_vuln_light": (ImmFlag.LIGHT, ImmFlag.LIGHT, "light.", "light."),
}
_RESISTS = {
    "add_resist_slash": (ImmFlag.SLASH, "slashing attacks."),
    "add_resist_pierce": (ImmFlag.PIERCE, "piercing attacks."),
    "add_resist_bash": (ImmFlag.BASH, "bashing attacks."),
}


def _boost(ch: Living, function: str) -> None:
    """KBK queststore.c 903-944: the boosts. Each of KBK's own numbers
    changes with its player's own value (sections.py base_*)."""
    held = _held(ch)
    if function == "hp_boost":
        _to_char(ch, "As your prayers are answered, you feel infused with newfound vigor.")
        _to_room(ch, "$n appears infused with a newfound vigor.")
        ch.max_hit += 10
    elif function == "mana_boost":
        _to_char(ch, "As your prayers are answered, your mind feels stronger and sharper.")
        ch.max_mana += 30
    elif function == "move_boost":
        _to_char(ch, "As your prayers are answered, your legs swell slightly, the muscles growing larger.")
        ch.max_move += 30
    elif function == "attack_modifier":
        _to_char(ch, "As your prayers are answered, your arms feel infused with great agility.")
        held.num_attacks += 1
        held.base_num_attacks += 1
    elif function == "damage_reduction":
        _to_char(ch, "As your prayers are answered, you feel your skin and bones become toughened.")
        held.dam_mod -= 1
        held.base_dam_mod -= 1
    elif function == "damage_enhancer":
        _to_char(ch, "As your prayers are answered, your body and mind swell with increased strength.")
        held.enhanced_dam_mod += 1
        held.base_enhanced_dam_mod += 1


def give_reward(ch: Living, function: str) -> None:
    """KBK's ``(*quest_reward_table[looper].function)(ch)``."""
    if function in _SET_ITEMS:
        vnum, keyword, mine, theirs = _SET_ITEMS[function]
        if check_already_has(ch, vnum, keyword):
            return
        _give(
            ch,
            vnum,
            "%s flashes into your hands in a bolt of energy!" % mine,
            "%s flashes into $n's hands in a bolt of energy!" % theirs,
        )
    elif function in _PILLS:
        _give(
            ch,
            _PILLS[function],
            "A pill into your hands in a bolt of energy!",
            "A pill flashes into $n's hands in a bolt of energy!",
        )
    elif function in _VULNS:
        looked, changed, already, answered = _VULNS[function]
        if not ch.vuln_flags & looked:
            _to_char(ch, "You are already not vulnerable to %s" % already)
            if _refund(ch, function):
                return
        _to_char(ch, "As your prayers are answered, your body feels less vulnerable to %s" % answered)
        ch.vuln_flags &= ~changed
    elif function in _RESISTS:
        flag, what = _RESISTS[function]
        if ch.res_flags & flag:
            _to_char(ch, "You are already resistant to %s" % what)
            if _refund(ch, function):
                return
        _to_char(ch, "As your prayers are answered, your body feels resistant to %s" % what)
        ch.res_flags |= flag
    else:
        _boost(ch, function)


# --- the store ---------------------------------------------------------------------------

_HEAD = (
    "                      ======================================\n",
    "                      =          KBK Quest Store           =\n",
)
_FULL = "                      =           Full Item List           =\n"
_TITLES = {
    ARMOR: "*ARMOR*\n",
    WEAPON: "*WEAPONS*\n",
    BOOST: "*BOOSTS*\n",
    MISC: "*MISCELLANEOUS*\t            \n",
}
_RULE = "--------------------------------------------------------------------------------\n"
_MORE = "\n\nSee 'redeeminfo <keyword>' for more information on an item.\n"


def _digits(price: int) -> int:
    """KBK queststore.c 162-167: its count of a price's digits. Only one
    step can hold the price, so it is 1 (0 for 0), and no pad is ever put."""
    found = 0
    step = 1
    while step <= 1000000:
        if step <= price < step * 10:
            found += 1
        step *= 10
    return found


def _pad(digits: int) -> str:
    if digits == 7:
        return "    "
    for most, pad in ((5, "     "), (4, "      "), (3, "        "), (2, "         "), (1, "          ")):
        if digits > most:
            return pad
    return ""


def _list(ch: Living, kind: int, other: dict[str, int] | None = None) -> None:
    """KBK's rows of one kind, two to a line. KBK's ``boostslist`` counts its
    pairs in another kind's counter (``misc++``): every row there ends the
    same way, and no line ends. ``other`` is that counter."""
    count = 0
    for reward in QUEST_REWARDS:
        if reward.kind != kind:
            continue
        name = '"%s"' % reward.keyword
        pad = _pad(_digits(reward.price))
        if count == 1:
            ch.send("%-24s %s%5d credits\n" % (name, pad, reward.price))
            count = 0
        else:
            ch.send("%-24s %s%5d credits    " % (name, pad, reward.price))
            if other is not None:
                other["misc"] += 1
            else:
                count += 1


def _list_all(ch: Living) -> None:
    """KBK queststore.c 145-324: ``redeem list``."""
    ch.send(_HEAD[0])
    ch.send(_HEAD[1])
    ch.send(_FULL)
    ch.send(_HEAD[0])
    ch.send("                                     *ARMOR*\n" + _RULE)
    _list(ch, ARMOR)
    ch.send("\n\n       \t              \t            *WEAPONS*\n" + _RULE)
    _list(ch, WEAPON)
    ch.send("\n\n       \t              \t            *BOOSTS*\n" + _RULE)
    _list(ch, BOOST)
    ch.send("\n\n       \t              \t         *MISCELLANEOUS*\t            \n" + _RULE)
    _list(ch, MISC)
    ch.send(_MORE)


def _list_one(ch: Living, kind: int, title: str) -> None:
    """KBK queststore.c 326-537: ``redeem armorlist`` and the others."""
    ch.send(_HEAD[0])
    ch.send(_HEAD[1])
    ch.send(_HEAD[0])
    ch.send(title + _RULE)
    _list(ch, kind, {"misc": 0} if kind == BOOST else None)
    ch.send(_MORE)


def _heart(ch: Living) -> tuple[int, int]:
    """One's alignment and ethos as KBK's bits."""
    align = ALIGN_E if ch.alignment < 0 else ALIGN_N if ch.alignment == 0 else ALIGN_G
    ethos = cast("int", _held(ch).ethos) if not ch.is_npc() else 0
    return align, (ETHOS_C if ethos < 0 else ETHOS_N if ethos == 0 else ETHOS_L)


def _race_number(ch: Living) -> int:
    name, races = ch.race.name, _tables().RACES
    return cast("int", races.index(name)) if name in races else 0


def _class_number(ch: Living) -> int:
    guild = ch.guild.name if ch.guild is not None else "warrior"
    classes = _tables().CLASSES
    return cast("int", classes.index(guild)) if guild in classes else 0


@api.command("redeem", pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
def do_redeem(ctx: api.CommandCtx) -> None:
    """KBK queststore.c do_redeem 134-612 (interp.c 427)."""
    ch, argument = ctx.ch, ctx.arg
    if not argument:
        ch.send("Redeem what?\n")
        return
    if ch.in_room is None or ch.in_room.vnum != ROOM_VNUM_ALTAR:
        ch.send("You must be at the altar in Midgaard to access the Quest Store.\n")
        return
    word = argument.lower()
    if word == "list":
        _list_all(ch)
        return
    lists = {
        "armorlist": (ARMOR, "       \t              \t             *ARMOR*\n"),
        "boostslist": (BOOST, "       \t              \t            *BOOSTS*\n"),
        "weaponslist": (WEAPON, "       \t              \t            *WEAPONS*\n"),
        "misclist": (MISC, "       \t              \t         *MISCELLANEOUS*\t            \n"),
        "miscellaneous": (MISC, "       \t              \t         *MISCELLANEOUS*\t            \n"),
    }
    if word in lists:
        _list_one(ch, *lists[word])
        return
    immortal = ch.is_immortal()
    found = False
    for reward in QUEST_REWARDS:
        if reward.keyword != word:
            continue
        if _credits(ch) < reward.price:
            ch.send("You do not have enough quest credits to purchase that.\n")
            return
        if reward.races[_race_number(ch)] != "1" and not immortal:
            ch.send("Your race cannot buy this.\n")
            return
        if reward.classes[_class_number(ch)] != "1" and not immortal:
            ch.send("Your class cannot buy this.\n")
            return
        align, ethos = _heart(ch)
        if not reward.align & align and not immortal:
            ch.send(
                {
                    ALIGN_E: "Those of evil hearts cannot buy this.",
                    ALIGN_G: "Those of good hearts cannot buy this.",
                }.get(align, "Those of grey hearts cannot buy this.")
            )
            return
        if not reward.ethos & ethos and not immortal:
            ch.send(
                {
                    ETHOS_C: "Those of chaotic hearts cannot buy this.",
                    ETHOS_N: "Those of neutral hearts cannot buy this.",
                }.get(ethos, "Those of lawful hearts cannot buy this.")
            )
            return
        _add_credits(ch, -reward.price)
        _to_char(ch, "You cast your quest credits into the wind and pray for divine assistance!")
        _to_room(ch, "$n casts quest credits into the wind and prays for divine assistance!")
        logger.info("%s has redeemed: %s.", ch.name, argument)
        give_reward(ch, reward.function)
        found = True
    if not found:
        ch.send("That is not a valid redeemable reward.\n")


def _named(table: dict[int, str], value: int, default: str) -> str:
    return table.get(value, default)


def info(reward: Reward) -> str:
    """KBK queststore.c 51-125: what ``redeeminfo`` shows of one reward.
    KBK's ethos line asks of the alignment for chaotic and lawful chaotic."""
    rule = "============================================================================\n"
    text = rule + "KEYWORD: %-20sPRICE: %d quest credits\n" % (reward.keyword, reward.price) + rule
    text += "CLASSES: \n"
    count = 0
    for number, guild in enumerate(_tables().CLASSES):
        if guild == "bard":
            continue
        text += "%12s [%c]    " % (game_utils.capitalize(guild), "X" if reward.classes[number] == "1" else " ")
        count += 1
        if count % 4 == 0:
            text += "\n"
    text += "\nRACES: \n"
    count = 0
    for number, race in enumerate(_tables().RACES[1:], 1):
        if race in ("ruugrah", "vuuhu", "malefisti", "changeling", "angel"):
            continue
        text += "%12s [%c]    " % (game_utils.capitalize(race), "X" if reward.races[number] == "1" else " ")
        count += 1
        if count % 4 == 0:
            text += "\n"
    text += "\nALIGNS: " + _named(
        {
            ALIGN_G: "good",
            ALIGN_N: "neutral",
            ALIGN_E: "evil",
            ALIGN_NE: "neutral evil",
            ALIGN_GN: "good neutral",
            ALIGN_GE: "good evil",
        },
        reward.align,
        "any",
    )
    if reward.ethos == ETHOS_L:
        ethos = "lawful"
    elif reward.ethos == ETHOS_N:
        ethos = "neutral"
    elif reward.align == ETHOS_C:
        ethos = "chaotic"
    elif reward.ethos == ETHOS_LN:
        ethos = "lawful neutral"
    elif reward.ethos == ETHOS_NC:
        ethos = "neutral chaotic"
    elif reward.align == ETHOS_LC:
        ethos = "lawful chaotic"
    else:
        ethos = "any"
    text += "\nETHOS: " + ethos
    if reward.set:
        text += "\n\n** This item is an integral piece of the %s set. **" % SET_NAMES[reward.set]
    return text + "\n\nREWARD DESCRIPTION:\n  %s\n" % reward.description


@api.command("redeeminfo", pos=merc.POS_STANDING, level=0, log=merc.LOG_NORMAL, show=1)
def do_redeeminfo(ctx: api.CommandCtx) -> None:
    """KBK queststore.c do_redeeminfo 38-132 (interp.c 428)."""
    ch, argument = ctx.ch, ctx.arg
    if not argument:
        ch.send("Redeeminfo what?\n")
        return
    if ch.in_room is None or ch.in_room.vnum != ROOM_VNUM_ALTAR:
        ch.send("You must be at the altar in Midgaard to access the Quest Store.\n")
        return
    found = False
    for reward in QUEST_REWARDS:
        if reward.keyword == argument.lower():
            ch.send(info(reward))
            found = True
    if not found:
        ch.send("That is not a valid redeemable reward.\n")


# --- the sets' bonuses ----------------------------------------------------------------------

# KBK queststore.c check_set_item_* 1302-1540: for each set, what the n-th
# piece put on gives, and what is taken when one of n+1 comes off. A step is
# ("hit" | "mana", amount), ("attacks", 1), ("learn", skill) or ("say", text).
_SET_ON: dict[int, dict[int, tuple[tuple[str, object], ...]]] = {
    1: {
        2: (("hit", 200), ("say", "You feel healthier.")),
        3: (("learn", "critical strike"), ("say", "You feel a rush of insight into Critical Strike!")),
        4: (("attacks", 1), ("say", "Your arms increase in speed.")),
    },
    2: {
        2: (("learn", "mana shield"), ("say", "You feel a rush of insight into Mana Shield!")),
        3: (("say", "You feel more mentally stable and healthier."), ("mana", 200), ("hit", 100)),
        4: (("say", "You feel a rush of insight into Doublecast!"), ("learn", "doublecast")),
    },
    3: {
        2: (("hit", 150), ("say", "You feel a rush of vigor through your veins.")),
        3: (("say", "You feel a rush of insight into Improved Blackjack!"), ("learn", "improved blackjack")),
        4: (("say", "You feel a rush of insight into Disguise!"), ("learn", "disguise")),
    },
    4: {
        2: (
            ("say", "Your god grants you divine favor. An iron resolve grips you as your mind grows stronger."),
            ("mana", 450),
            ("say", "You feel a rush of insight into Coalesce Resistance!"),
            ("learn", "coalesce resistance"),
        ),
        3: (
            ("say", "You feel a rush of insight into Group Recall!"),
            ("learn", "group recall"),
            ("say", "You feel a rush of insight into Group Sanctuary!"),
            ("learn", "group sanctuary"),
            ("say", "You feel a rush of insight into Group Gate!"),
            ("learn", "group gate"),
            ("say", "You feel a rush of insight into Bulwark of Blades!"),
            ("learn", "bulwark of blades"),
        ),
        4: (("say", "You feel a rush of insight into Blade Mastery!"), ("learn", "blade mastery")),
    },
    5: {
        2: (("hit", 150), ("mana", 300), ("say", "You feel empowered by the elements.")),
        3: (
            ("say", "You feel a rush of insight into Bastion of Elements!"),
            ("learn", "bastion of elements"),
            ("say", "You feel a rush of insight into Vorpal Bolt!"),
            ("learn", "vorpal bolt"),
        ),
        4: (("say", "You feel a rush of insight into Maelstrom!"), ("learn", "maelstrom")),
    },
}
_SET_OFF: dict[int, dict[int, tuple[tuple[str, object], ...]]] = {
    1: {
        3: (("attacks", -1), ("say", "Your arms slow down.")),
        2: (("unlearn", "critical strike"), ("say", "You lose your ability to Critical Strike!")),
        1: (("hit", -200), ("say", "You feel more vulnerable.")),
    },
    2: {
        3: (("unlearn", "doublecast"), ("say", "You lose your Doublecast ability!")),
        2: (("say", "Your mental and physical fortitude leaves you."), ("mana", -200), ("hit", -100)),
        1: (("unlearn", "mana shield"), ("say", "You lose your Mana Shield ability!")),
    },
    3: {
        3: (("unlearn", "disguise"), ("say", "You lose your Disguise ability!")),
        2: (("unlearn", "improved blackjack"), ("say", "You lose your Improved Blackjack ability!")),
        1: (("hit", -150), ("say", "The vigor coursing through your veins fades away.")),
    },
    4: {
        3: (("unlearn", "blade mastery"), ("say", "You lose your Blade Mastery ability!")),
        2: (
            ("unlearn", "bulwark of blades"),
            ("say", "You lose your Bulwark of Blades ability!"),
            ("unlearn", "group recall"),
            ("say", "You lose your Group Recall ability!"),
            ("unlearn", "group gate"),
            ("say", "You lose your Group Gate ability!"),
            ("unlearn", "group sanctuary"),
            ("say", "You lose your Group Sanctuary ability!"),
        ),
        1: (
            ("say", "Your god's holy favor fades away."),
            ("mana", -450),
            ("say", "You lose your Coalesce Resistance ability!"),
            ("unlearn", "coalesce resistance"),
        ),
    },
    5: {
        3: (("unlearn", "maelstrom"), ("say", "You lose your Maelstrom ability!")),
        2: (
            ("unlearn", "bastion of elements"),
            ("say", "You lose your Bastion of Elements ability!"),
            ("unlearn", "vorpal bolt"),
            ("say", "You lose your Vorpal Bolt ability!"),
        ),
        1: (("hit", -150), ("mana", -300), ("say", "The vigor coursing through your veins fades away.")),
    },
}


def _set_of(obj: Items) -> int:
    """KBK quest_reward_table: the set a piece belongs to (0: none)."""
    return next((reward.set for reward in QUEST_REWARDS if reward.vnum and reward.vnum == obj.vnum), 0)


def _set_steps(ch: Living, steps: tuple[tuple[str, object], ...]) -> None:
    learn = api.pack_module("kbk/lib/state.py").learn
    for kind, what in steps:
        if kind == "say":
            _to_char(ch, cast("str", what))
        elif kind == "hit":
            ch.max_hit += cast("int", what)
        elif kind == "mana":
            ch.max_mana += cast("int", what)
        elif kind == "attacks":
            _held(ch).num_attacks += cast("int", what)
        else:  # KBK sets learned to 100, or to -2 to take it
            learn(ch, cast("str", what), 100 if kind == "learn" else -2)


def check_set_item(ch: Living, obj: Items, increase: bool) -> None:
    """KBK handler.c equip_char 2210-2218 and unequip_char 2310-2318: a
    piece of a set is put on or taken off; the count of that set's pieces
    worn changes, and check_set_item_* (queststore.c 1302-1540) gives or
    takes by the new count. A mob counts too, and learns nothing (KBK writes
    its pcdata, which it has not)."""
    number = _set_of(obj)
    if not number:
        return
    worn = list(_held(ch).set_items_worn)
    worn[number] += 1 if increase else -1
    _held(ch).set_items_worn = worn
    _set_steps(ch, (_SET_ON if increase else _SET_OFF)[number].get(worn[number], ()))
