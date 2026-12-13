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


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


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
    raw_equip: its armor, the set's count, its affects, its wear prog).
    Left out: KBK's lines "You are now affected by ..." for the flags of its
    affects."""
    if ch.get_eq(slot) is not None:
        logger.error("BUG: Equip_char: already equipped (%s).", slot)
        return
    state = _state()
    flags = obj.extra_flags
    restricted = api.pack_module("kbk/commands/cmds_world_obj2.py").is_restricted(ch, obj)
    if (
        (flags & ExtraFlag.ANTI_EVIL and state.is_evil(ch))
        or (flags & ExtraFlag.ANTI_GOOD and state.is_good(ch))
        or (flags & ExtraFlag.ANTI_NEUTRAL and not state.is_good(ch) and not state.is_evil(ch))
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
    ch.send({"finger": "You already wear two rings.\n", "neck": "You already wear two neck items.\n"}.get(
        full, "You already wear two wrist items.\n"
    ))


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
    not worn. The pack's refusals of "wear" (ghosts, limits) come first, as
    in the engine's wear_obj."""
    if hooks.refused(ch, "wear", obj):
        return
    flags = obj.wear_flags
    if flags & WearFlag.FINGER:
        _pair(ch, obj, replace, "left_finger", "right_finger", ("on your left finger", "on your right finger"), "finger")
        return
    if flags & WearFlag.NECK:
        _pair(ch, obj, replace, "neck", "collar", ("around your neck", "around your neck"), "neck")
        return
    for flag, slot, to_room, to_char in _ONE:
        if flags & flag:
            _one(ch, obj, replace, slot, to_room, to_char)
            return
    if flags & WearFlag.WRIST:
        _pair(ch, obj, replace, "left_wrist", "right_wrist", ("around your left wrist", "around your right wrist"), "wrist")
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
