from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, merc, state_checks
from rom24.flags import ExtraFlag, WeaponFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


# for poisoning weapons and food/drink
def do_envenom(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_envenom: poison a food, a drink container or an edged weapon.
    Works by skill percent. Blessed or fireproof items, and weapons with other special flags, resist.
    Costs lag either way."""
    ch = ctx.ch
    argument = ctx.arg
    # find out what
    if not argument:
        ch.send("Envenom what item?\n")
        return
    item = ch.get_item_list(argument, ch.inventory)
    if not item:
        ch.send("You don't have that item.\n")
        return
    skill = ch.get_skill("envenom")
    if skill < 1:
        ch.send("Are you crazy? You'd poison yourself!\n")
        return
    if item.item_type == merc.ITEM_FOOD or item.item_type == merc.ITEM_DRINK_CON:
        if item.extra_flags & ExtraFlag.BLESS or item.extra_flags & ExtraFlag.BURN_PROOF:
            handler_game.act("You fail to poison $p.", ch, item, None, merc.TO_CHAR)
            return
        if game_utils.number_percent() < skill:  # success!
            handler_game.act(
                "$n treats $p with deadly poison.", ch, item, None, merc.TO_ROOM
            )
            handler_game.act(
                "You treat $p with deadly poison.", ch, item, None, merc.TO_CHAR
            )
            if not item.value[3]:
                item.value[3] = 1
                if ch.is_pc:
                    cast("Pc", ch).check_improve("envenom", True, 4)  # Pc: is_pc above (see Living.is_npc)
            state_checks.WAIT_STATE(ch, const.skill_table["envenom"].beats, "envenom")
            return
        # Stock act_obj.c do_envenom 874-878: only the improve depends on
        # value[3]; the lag and the return always follow a failure.
        handler_game.act("You fail to poison $p.", ch, item, None, merc.TO_CHAR)
        if not item.value[3]:
            if ch.is_pc:
                cast("Pc", ch).check_improve("envenom", False, 4)  # Pc: is_pc above (see Living.is_npc)
        state_checks.WAIT_STATE(ch, const.skill_table["envenom"].beats, "envenom")
        return
    if item.item_type == merc.ITEM_WEAPON:
        if (
            item.weapon_flags & WeaponFlag.FLAMING
            or item.weapon_flags & WeaponFlag.FROST
            or item.weapon_flags & WeaponFlag.VAMPIRIC
            or item.weapon_flags & WeaponFlag.SHARP
            or item.weapon_flags & WeaponFlag.VORPAL
            or item.weapon_flags & WeaponFlag.SHOCKING
            or item.extra_flags & ExtraFlag.BLESS
            or item.extra_flags & ExtraFlag.BURN_PROOF
        ):
            handler_game.act(
                "You can't seem to envenom $p.", ch, item, None, merc.TO_CHAR
            )
            return
        if (
            cast("int", item.value[3]) < 0  # a weapon (item type tested above): value[3] is its attack type, a number
            or const.attack_table[cast("int", item.value[3])].damage == merc.DAM_BASH  # a weapon (item type tested above): value[3] is its attack type, a number
        ):
            ch.send("You can only envenom edged weapons.\n")
            return
        # Stock act_obj.c do_envenom 902: IS_WEAPON_STAT(obj,
        # WEAPON_POISON). The port keeps live weapon flags on item.flags
        # (a TO_WEAPON affect sets them there, and in value[4] too since
        # Task 14); item.flags is the copy every reader uses.
        if item.weapon_flags & WeaponFlag.POISON:
            handler_game.act("$p is already envenomed.", ch, item, None, merc.TO_CHAR)
            return
        percent = game_utils.number_percent()
        if percent < skill:
            af = handler_game.AFFECT_DATA()
            af.where = merc.TO_WEAPON
            af.type = "poison"
            af.level = game_utils.c_div(ch.level * percent, 100)
            af.duration = game_utils.c_div(game_utils.c_div(ch.level, 2) * percent, 100)
            af.location = 0
            af.modifier = 0
            af.bitvector = WeaponFlag.POISON
            item.affect_add(af)

            handler_game.act(
                "$n coats $p with deadly venom.", ch, item, None, merc.TO_ROOM
            )
            handler_game.act("You coat $p with venom.", ch, item, None, merc.TO_CHAR)
            if ch.is_pc:
                cast("Pc", ch).check_improve("envenom", True, 3)  # Pc: is_pc above (see Living.is_npc)
            state_checks.WAIT_STATE(ch, const.skill_table["envenom"].beats, "envenom")
            return
        else:
            handler_game.act("You fail to envenom $p.", ch, item, None, merc.TO_CHAR)
            if ch.is_pc:
                cast("Pc", ch).check_improve("envenom", False, 3)  # Pc: is_pc above (see Living.is_npc)
            state_checks.WAIT_STATE(ch, const.skill_table["envenom"].beats, "envenom")
            return
    handler_game.act("You can't poison $p.", ch, item, None, merc.TO_CHAR)
    return


api.register("envenom", do_envenom, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
