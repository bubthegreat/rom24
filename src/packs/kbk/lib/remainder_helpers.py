"""KBK act_obj.c's wearing and wielding: wear_obj, wield_obj, dual_obj and
what they call, remove_obj, remove_offhand_obj and hands_full. A plain
module: the pack's commands reach it with api.pack_module."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from rom24 import api, game_utils, handler_game, hooks, merc
from rom24.flags import ExtraFlag, WeaponFlag, WearFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_item import Items
    from rom24.living import Living

# KBK merc.h WEAR_*: the places of the hands, by the engine's names, and the
# pack's for the second weapon (flags/progs2_wear_slots.py).
WEAR_WIELD, WEAR_LIGHT, WEAR_SHIELD, WEAR_HOLD = "main_hand", "light", "off_hand", "held"
WEAR_DUAL_WIELD = "dual_wield"
logger = logging.getLogger(__name__)

# KBK handler.c get_weapon_sn: the classes with a skill of their own.
WEAPON_SKILLS = ("sword", "dagger", "spear", "mace", "axe", "flail", "whip", "polearm", "staff")

# KBK handler.c 3358-3421 restrict_bit_name, in its order: the section's
# names (convert_areas.py _RESTRICT) and what KBK prints. KBK prints no
# sylvan, and "assassin_only" without its space.
RESTRICT_WORDS = (
    ("human", " human_only"),
    ("dwarf", " dwarf_only"),
    ("elf", " elf_only"),
    ("drow", " drow_only"),
    ("giant", " giant_only"),
    ("centaur", " centaur_only"),
    ("troll", " troll_only"),
    ("draconian", " draconian_only"),
    ("gnome", " gnome_only"),
    ("warrior", " warrior_only"),
    ("thief", " thief_only"),
    ("zealot", " zealot_only"),
    ("paladin", " paladin_only"),
    ("anti_paladin", " AP_only"),
    ("bard", " bard_only"),
    ("ranger", " ranger_only"),
    ("channeler", " channeler_only"),
    ("assassin", "assassin_only"),
    ("necromancer", " necromancer_only"),
    ("elementalist", " elementalist_only"),
    ("healer", " healer_only"),
    ("rager", " rager_only"),
    ("ancient", " ancient_only"),
    ("mage", " mage_only"),
    ("arcana", " arcana_only"),
    ("knight", " knight_only"),
    ("outlaw", " outlaw_only"),
    ("bounty", " bounty_only"),
    ("newbie", " newbie_only"),
)


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def restrict_bit_name(names: list[str]) -> str:
    """KBK handler.c restrict_bit_name 3358-3421, of an object's ``restrict``
    list (sections.py keeps the flags by name)."""
    text = "".join(words for name, words in RESTRICT_WORDS if name in names)
    return text[1:] if text else "none"


def two_handed(ch: Living, weapon: Items) -> bool:
    """KBK act_obj.c 4527 (and remove_offhand_obj, hands_full): a two-handed
    weapon for one smaller than large, a staff, a polearm or a spear."""
    return bool(
        (ch.size < merc.SIZE_LARGE and weapon.weapon_flags & WeaponFlag.TWO_HANDED)
        or weapon.value[0] in ("staff", "polearm", "spear")
    )


def hands_full(ch: Living) -> bool:
    """KBK act_obj.c hands_full 3169-3203: two hands hold something."""
    return bool(_state().count_hands(ch) >= 2)


def remove_obj(ch: Living, slot: str, replace: bool) -> bool:
    """KBK act_obj.c remove_obj 1595-1628: an immortal is told it cannot
    remove a noremove thing, and takes it off all the same."""
    obj = ch.get_eq(slot)
    if obj is None:
        return True
    if not replace:
        return False
    if obj.extra_flags & ExtraFlag.NO_REMOVE:
        handler_game.act("You can't remove $p.", ch, obj, None, merc.TO_CHAR)
        if not ch.is_immortal():
            return False
    ch.raw_unequip(obj)
    handler_game.act("$n stops using $p.", ch, obj, None, merc.TO_ROOM)
    handler_game.act("You stop using $p.", ch, obj, None, merc.TO_CHAR)
    return True


def remove_offhand_obj(ch: Living, replace: bool) -> bool:
    """KBK act_obj.c remove_offhand_obj 4436-4494: free the second hand of a
    two-handed weapon, a light, a shield, a second weapon or a held thing,
    the first there is."""
    weapon = ch.get_eq(WEAR_WIELD)
    if weapon is not None and two_handed(ch, weapon):
        return remove_obj(ch, WEAR_WIELD, replace)
    if ch.get_eq(WEAR_LIGHT) is not None:
        return remove_obj(ch, WEAR_LIGHT, replace)
    if ch.get_eq(WEAR_SHIELD) is not None:
        return remove_obj(ch, WEAR_SHIELD, replace)
    if ch.get_eq(WEAR_DUAL_WIELD) is not None:
        return remove_obj(ch, WEAR_DUAL_WIELD, replace)
    if ch.get_eq(WEAR_HOLD) is not None:
        return remove_obj(ch, WEAR_HOLD, replace)
    return True


def equip_char(ch: Living, obj: Items, slot: str) -> None:
    """KBK handler.c equip_char 2154-2283: a full place is a bug; an object
    against one's alignment (KBK's IS_GOOD, IS_EVIL: past 0) or restricted
    from one (is_restricted) zaps, and one blessed by another's unholy bless
    sears: either falls to the floor. Else it is worn (the engine's
    raw_equip: its armor, the set's count, its affects and their lines
    (equip_lines), its wear prog)."""
    if ch.get_eq(slot) is not None:
        logger.error("BUG: Equip_char: already equipped (%s).", slot)
        return
    state = _state()
    flags = obj.extra_flags
    restricted = api.pack_module("kbk/commands/cmds_world_obj2.py").is_restricted(ch, obj)
    if (
        (flags & ExtraFlag.ANTI_EVIL and ch.is_evil())
        or (flags & ExtraFlag.ANTI_GOOD and ch.is_good())
        or (flags & ExtraFlag.ANTI_NEUTRAL and not ch.is_good() and not ch.is_evil())
        or restricted
    ):
        handler_game.act("You are zapped by $p and drop it.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$n is zapped by $p and drops it.", ch, obj, None, merc.TO_ROOM)
        _drop(ch, obj)
        return
    bless = next((paf for paf in obj.affected if paf.type == "unholy bless"), None)
    if bless is not None and state.affect(bless).owner_name.lower() != state.original_name(ch).lower():
        handler_game.act(
            "Your hand is seared by the unholy energy surrounding $p, and you drop it!", ch, obj, None, merc.TO_CHAR
        )
        handler_game.act(
            "$n's hand is seared by the unholy energy surrounding $p, and $e drops it!", ch, obj, None, merc.TO_ROOM
        )
        _drop(ch, obj)
        return
    ch.raw_equip(obj, slot)


# KBK handler.c affect_bit_name 3228-3290 and imm_bit_name 3562-3610: the
# names, in KBK's order. KBK's bits are the engine's (flags/flags.py).
_AFFECT_NAMES = (
    (1 << 0, "blind"),
    (1 << 1, "invisible"),
    (1 << 2, "detect_evil"),
    (1 << 6, "detect_good"),
    (1 << 3, "detect_invis"),
    (1 << 4, "detect_magic"),
    (1 << 5, "detect_hidden"),
    (1 << 7, "sanctuary"),
    (1 << 8, "faerie_fire"),
    (1 << 9, "infrared"),
    (1 << 10, "curse"),
    (1 << 12, "poison"),
    (1 << 13, "prot_evil"),
    (1 << 14, "prot_good"),
    (1 << 17, "sleep"),
    (1 << 15, "sneak"),
    (1 << 16, "hide"),
    (1 << 18, "charm"),
    (1 << 19, "flying"),
    (1 << 20, "pass_door"),
    (1 << 26, "berserk"),
    (1 << 22, "calm"),
    (1 << 21, "haste"),
    (1 << 29, "slow"),
    (1 << 23, "plague"),
    (1 << 25, "dark_vision"),
    (1 << 30, "camouflage"),
)
_IMM_NAMES = (
    (1 << 0, "summon"),
    (1 << 1, "charm"),
    (1 << 2, "magic"),
    (1 << 3, "weapon"),
    (1 << 4, "blunt"),
    (1 << 5, "piercing"),
    (1 << 6, "slashing"),
    (1 << 7, "fire"),
    (1 << 8, "cold"),
    (1 << 9, "lightning"),
    (1 << 10, "acid"),
    (1 << 11, "poison"),
    (1 << 12, "negative"),
    (1 << 13, "holy"),
    (1 << 14, "energy"),
    (1 << 15, "mental"),
    (1 << 16, "disease"),
    (1 << 17, "drowning"),
    (1 << 18, "light"),
    (1 << 25, "iron"),
    (1 << 23, "wood"),
    (1 << 24, "silver"),
)
# KBK handler.c equip_char 2226-2239 and unequip_char 2338-2351: by where.
_ON = {
    merc.TO_AFFECTS: "You are now affected by %s.\n",
    merc.TO_IMMUNE: "Your body builds an immunity to %s.\n",
    merc.TO_RESIST: "Your body feels resistant to %s.\n",
    merc.TO_VULN: "Your body feels vulnerable to %s.\n",
}
_OFF = {
    merc.TO_AFFECTS: "You are no longer affected by %s.\n",
    merc.TO_IMMUNE: "Your immunity to %s seems to fade away.\n",
    merc.TO_RESIST: "You feel less resistant to %s.\n",
    merc.TO_VULN: "Your body is no longer so vulnerable to %s.\n",
}


def _names(table: tuple[tuple[int, str], ...], vector: int) -> str:
    return " ".join(name for bit, name in table if vector & bit) or "none"


def affect_bit_name(vector: int) -> str:
    """KBK handler.c affect_bit_name 3228-3290."""
    return _names(_AFFECT_NAMES, vector)


def imm_bit_name(vector: int) -> str:
    """KBK handler.c imm_bit_name 3562-3610."""
    return _names(_IMM_NAMES, vector)


class _Lines:
    """KBK's ``buf`` of equip_char and unequip_char: an affect of another
    ``where`` (an object's or a weapon's) writes nothing to it, and the line
    before is told again. The first time, C's buf holds nothing set (made
    safe: nothing is told)."""

    def __init__(self, ch: Living, words: dict[int, str]) -> None:
        self.ch, self.words, self.buf = ch, words, ""

    def tell(self, paf: handler_game.AFFECT_DATA) -> None:
        if paf.where in self.words:
            name = affect_bit_name if paf.where == merc.TO_AFFECTS else imm_bit_name
            self.buf = self.words[paf.where] % name(paf.bitvector)
        if self.buf:
            self.ch.send(self.buf)


def equip_lines(ch: Living, obj: Items) -> None:
    """KBK handler.c equip_char 2219-2272: the flag of each affect the
    object gives tells the wearer: every one of its index (while it is not
    enchanted), and of its own those that change a location by something."""
    from rom24.living import index_affects

    lines = _Lines(ch, _ON)
    for paf in index_affects(obj):
        if paf.bitvector:
            lines.tell(paf)
    for paf in obj.affected:
        if paf.location != merc.APPLY_NONE and paf.modifier != 0 and paf.bitvector:
            lines.tell(paf)


def unequip_lines(ch: Living, obj: Items) -> None:
    """KBK handler.c unequip_char 2320-2391, before the affects go: each
    flag of the index tells its end. Of the object's own, only one of a
    spell (APPLY_SPELL_AFFECT) tells, from inside KBK's loop over the
    wearer's affects: once for each it passes, up to the one it takes off
    (KBK's bug, kept)."""
    from rom24.living import index_affects

    lines = _Lines(ch, _OFF)
    worn = list(ch.affected)  # what the loops of KBK see, as they take affects off

    def matches(lpaf: handler_game.AFFECT_DATA, paf: handler_game.AFFECT_DATA) -> bool:
        return lpaf.type == paf.type and lpaf.level == paf.level and lpaf.location == merc.APPLY_SPELL_AFFECT

    for paf in index_affects(obj):
        if paf.location == merc.APPLY_SPELL_AFFECT:
            found = next((lpaf for lpaf in worn if matches(lpaf, paf)), None)
            if found is not None:
                worn.remove(found)
        if paf.bitvector:
            lines.tell(paf)
    for paf in obj.affected:
        if paf.location != merc.APPLY_SPELL_AFFECT:
            continue
        for lpaf in worn[:]:
            found = matches(lpaf, paf)
            if found:
                worn.remove(lpaf)
            if paf.modifier != 0 and paf.bitvector:
                lines.tell(paf)
            if found:
                break


def _drop(ch: Living, obj: Items) -> None:
    """obj_from_char, obj_to_room(obj, ch->in_room)."""
    ch.get(obj)
    if ch.in_room is not None:
        ch.in_room.put(obj)


def _too_heavy(ch: Living, obj: Items) -> bool:
    """KBK act_obj.c 4535 and on: get_obj_weight against the strength's limit
    (hooks/weight.py), for a mob too."""
    if obj.get_weight() > hooks.wield_weight(ch):
        ch.send("It is too heavy for you to wield.\n")
        return True
    return False


def _wield(ch: Living, obj: Items) -> None:
    handler_game.act("$n wields $p.", ch, obj, None, merc.TO_ROOM)
    handler_game.act("You wield $p.", ch, obj, None, merc.TO_CHAR)
    equip_char(ch, obj, WEAR_WIELD)


def wield_obj(ch: Living, obj: Items, replace: bool) -> None:
    """KBK act_obj.c wield_obj 4496-4658: wield in the first hand. A
    two-handed weapon frees the other hand; a one-handed one goes with the
    second weapon when either weighs under 20, or the second weighs under
    3/4 of it, and one is strong enough for both; then the skill line, by
    the weapon's class."""
    if not obj.wear_flags & WearFlag.WIELD:
        ch.send("You can't wield that.\n")
        return
    primary = ch.get_eq(WEAR_WIELD)
    secondary = ch.get_eq(WEAR_DUAL_WIELD)
    if primary is None and hands_full(ch):
        ch.send("Your hands are full... How did this happen?\n")
        return
    if primary is not None and not remove_obj(ch, WEAR_WIELD, replace):
        return
    if two_handed(ch, obj):
        if not remove_offhand_obj(ch, replace):
            return
        if _too_heavy(ch, obj):
            return
        _wield(ch, obj)
    elif secondary is None:
        if _too_heavy(ch, obj):
            return
        _wield(ch, obj)
    elif secondary.weight < game_utils.c_div(obj.weight * 75, 100) or secondary.weight < 20 or obj.weight < 20:
        if _too_heavy(ch, obj):
            return
        if obj.get_weight() + secondary.weight > hooks.wield_weight(ch) and not remove_offhand_obj(ch, replace):
            ch.send("You aren't strong enough to wield both weapons together.\n")
            return
        _wield(ch, obj)
    else:
        if not remove_offhand_obj(ch, replace):
            ch.send("You can't wield those together.\n")
            return
        _wield(ch, obj)
    _skill_line(ch, obj)


def _skill_line(ch: Living, obj: Items) -> None:
    """KBK act_obj.c 4626-4657 (and dual_obj's): how well one knows the
    weapon, by its class."""
    kind = obj.value[0]
    skill = ch.get_weapon_skill(kind if kind in WEAPON_SKILLS else -1)
    if skill >= 100:
        text = "$p feels like a part of you!"
    elif skill > 85:
        text = "You feel quite confident with $p."
    elif skill > 70:
        text = "You are skilled with $p."
    elif skill > 50:
        text = "Your skill with $p is adequate."
    elif skill > 25:
        text = "$p feels a little clumsy in your hands."
    elif skill > 1:
        text = "You fumble and almost drop $p."
    else:
        text = "You don't even know which end is up on $p."
    handler_game.act(text, ch, obj, None, merc.TO_CHAR)


def _dual(ch: Living, obj: Items) -> None:
    handler_game.act("$n dual wields $p.", ch, obj, None, merc.TO_ROOM)
    handler_game.act("You dual wield $p.", ch, obj, None, merc.TO_CHAR)
    equip_char(ch, obj, WEAR_DUAL_WIELD)
    _skill_line(ch, obj)


def dual_obj(ch: Living, obj: Items, replace: bool) -> None:
    """KBK act_obj.c dual_obj 4660-4870: wield in the second hand. With both
    hands full, the second hand is freed first (remove_offhand_obj); with a
    first weapon, the two go together when either weighs under 20 or the
    first outweighs 3/4 of the second, and one is strong enough for both.
    KBK weighs the first weapon by its own weight, the second with what it
    holds (get_obj_weight)."""
    if not obj.wear_flags & WearFlag.WIELD:
        ch.send("You can't dual wield that.\n")
        return
    primary = ch.get_eq(WEAR_WIELD)
    if primary is None and hands_full(ch):
        ch.send("Your hands are full... How did this happen?\n")
        return
    if two_handed(ch, obj):
        ch.send("You can't dual wield a two-handed weapon.\n")
        return
    if hands_full(ch) and primary is not None:
        if not remove_offhand_obj(ch, replace):
            return
        if not (primary.weight > game_utils.c_div(obj.weight * 75, 100) or primary.weight < 20 or obj.weight < 20):
            ch.send("It is too heavy to wield with your primary weapon.\n")
            return
        if _too_heavy(ch, obj):
            return
        if obj.get_weight() + primary.weight > hooks.wield_weight(ch):
            ch.send("You aren't strong enough to wield both weapons together.\n")
            return
        _dual(ch, obj)
        return
    if not remove_offhand_obj(ch, replace):
        return
    if _too_heavy(ch, obj):
        return
    _dual(ch, obj)


def _pair(ch: Living, obj: Items, replace: bool, first: str, second: str, where: tuple[str, str], full: str) -> None:
    """KBK wear_obj's fingers, neck and wrists: the first free of two places.
    ``where`` is the words of each (left/right, or the same twice)."""
    if (
        ch.get_eq(first) is not None
        and ch.get_eq(second) is not None
        and not remove_obj(ch, first, replace)
        and not remove_obj(ch, second, replace)
    ):
        return
    for slot, word in ((first, where[0]), (second, where[1])):
        if ch.get_eq(slot) is None:
            handler_game.act("$n wears $p %s." % word.replace("your", "$s"), ch, obj, None, merc.TO_ROOM)
            handler_game.act("You wear $p %s." % word, ch, obj, None, merc.TO_CHAR)
            equip_char(ch, obj, slot)
            return
    logger.error("BUG: Wear_obj: no free %s.", full)
    ch.send(
        {"finger": "You already wear two rings.\n", "neck": "You already wear two neck items.\n"}.get(
            full, "You already wear two wrist items.\n"
        )
    )


def _one(ch: Living, obj: Items, replace: bool, slot: str, to_room: str, to_char: str) -> None:
    if not remove_obj(ch, slot, replace):
        return
    if to_room:
        handler_game.act(to_room, ch, obj, None, merc.TO_ROOM)
    handler_game.act(to_char, ch, obj, None, merc.TO_CHAR)
    equip_char(ch, obj, slot)


def _off_hand(ch: Living, obj: Items, replace: bool, slot: str, to_room: str, to_char: str) -> None:
    """KBK wear_obj 1795-1890: what is held, a shield or a light takes the
    second hand. With both hands full and nothing in that place, only
    ``wear`` of the one thing frees a hand; then, as always, the second hand
    is freed (remove_offhand_obj)."""
    if ch.get_eq(slot) is None and hands_full(ch) and not replace:
        return
    if not remove_offhand_obj(ch, replace):
        return
    handler_game.act(to_room, ch, obj, None, merc.TO_ROOM)
    handler_game.act(to_char, ch, obj, None, merc.TO_CHAR)
    equip_char(ch, obj, slot)


# KBK wear_obj: the places of one, in its order, with its words.
_ONE = (
    (WearFlag.BODY, "body", "$n wears $p on $s torso.", "You wear $p on your torso."),
    (WearFlag.HEAD, "head", "$n wears $p on $s head.", "You wear $p on your head."),
    (WearFlag.LEGS, "legs", "$n wears $p on $s legs.", "You wear $p on your legs."),
    (WearFlag.FEET, "feet", "$n wears $p on $s feet.", "You wear $p on your feet."),
    (WearFlag.HANDS, "hands", "$n wears $p on $s hands.", "You wear $p on your hands."),
    (WearFlag.ARMS, "arms", "$n wears $p on $s arms.", "You wear $p on your arms."),
    (WearFlag.ABOUT, "about_body", "$n wears $p about $s body.", "You wear $p about your body."),
    (WearFlag.WAIST, "waist", "$n wears $p about $s waist.", "You wear $p about your waist."),
)


def wear_obj(ch: Living, obj: Items, replace: bool) -> None:
    """KBK act_obj.c wear_obj 1630-1921: the first place the object fits, in
    KBK's order. No level gate. The hands (held, shield, light) share KBK's
    second hand with the second weapon (hands_full). A weapon is wielded,
    not worn. KBK's answer to the engine's may_wear (a ghost's and a
    limited thing's rules) comes first, as in the engine's wear_obj."""
    if not hooks.may_wear(ch, obj):
        return
    flags = obj.wear_flags
    if flags & WearFlag.FINGER:
        _pair(
            ch, obj, replace, "left_finger", "right_finger", ("on your left finger", "on your right finger"), "finger"
        )
        return
    if flags & WearFlag.NECK:
        _pair(ch, obj, replace, "neck", "collar", ("around your neck", "around your neck"), "neck")
        return
    for flag, slot, to_room, to_char in _ONE:
        if flags & flag:
            _one(ch, obj, replace, slot, to_room, to_char)
            return
    if flags & WearFlag.WRIST:
        _pair(
            ch,
            obj,
            replace,
            "left_wrist",
            "right_wrist",
            ("around your left wrist", "around your right wrist"),
            "wrist",
        )
        return
    if flags & WearFlag.HOLD:
        _off_hand(ch, obj, replace, WEAR_HOLD, "$n holds $p in $s hands.", "You hold $p in your hands.")
        return
    if flags & WearFlag.SHIELD:
        _off_hand(ch, obj, replace, WEAR_SHIELD, "$n wears $p as a shield.", "You wear $p as a shield.")
        return
    if obj.item_type == merc.ITEM_LIGHT:
        _off_hand(ch, obj, replace, WEAR_LIGHT, "$n lights $p and holds it.", "You light $p and hold it.")
        return
    if flags & WearFlag.WIELD:
        ch.send("Weapons are wielded, not worn.\n")
        return
    state = _state()
    if flags & state.flag(WearFlag, "brand"):
        _one(ch, obj, replace, "brand", "", "You wear it.")
        return
    if flags & state.flag(WearFlag, "strap"):
        _one(ch, obj, replace, "strapped", "$n wears $p.", "You wear $p.")
        return
    if replace:
        ch.send("You can't wear or hold that.\n")
