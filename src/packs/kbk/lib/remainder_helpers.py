"""KBK act_obj.c's wielding (part remainder): wield_obj and what it calls,
remove_obj, remove_offhand_obj and hands_full. A plain module: the pack's
commands/remainder_commands.py reaches it with api.pack_module."""

from __future__ import annotations

from typing import TYPE_CHECKING

from rom24 import api, game_utils, handler_game, hooks, merc
from rom24.flags import ExtraFlag, WeaponFlag, WearFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_item import Items
    from rom24.living import Living

# KBK merc.h WEAR_*: the slots wield_obj frees, by the engine's names. KBK's
# WEAR_DUAL_WIELD has no slot here (state.second_weapon).
WEAR_WIELD, WEAR_LIGHT, WEAR_SHIELD, WEAR_HOLD = "main_hand", "light", "off_hand", "held"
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


def _remove_second(ch: Living, replace: bool) -> bool:
    """remove_obj(ch, WEAR_DUAL_WIELD, fReplace): the second weapon, which
    the pack keeps carried, is let go of."""
    obj = _state().second_weapon(ch)
    if obj is None:
        return True
    if not replace:
        return False
    if obj.extra_flags & ExtraFlag.NO_REMOVE:
        handler_game.act("You can't remove $p.", ch, obj, None, merc.TO_CHAR)
        if not ch.is_immortal():
            return False
    _state().char(ch).dual_wield = 0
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
    if _state().second_weapon(ch) is not None:
        return _remove_second(ch, replace)
    if ch.get_eq(WEAR_HOLD) is not None:
        return remove_obj(ch, WEAR_HOLD, replace)
    return True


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
    ch._equip_char(obj, WEAR_WIELD)  # KBK equip_char: the engine's (its zap)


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
    secondary = _state().second_weapon(ch)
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
