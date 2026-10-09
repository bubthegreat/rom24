import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import handler_game
from rom24 import handler_magic
from rom24 import interp
from rom24 import api
from rom24 import const
from rom24 import state_checks
from rom24 import instance
from rom24 import game_utils


def do_brandish(ctx):
    ch = ctx.ch
    argument = ctx.arg
    staff = ch.get_eq("held")
    if not staff:
        ch.send("You hold nothing in your hand.\n")
        return
    if staff.item_type != merc.ITEM_STAFF:
        ch.send("You can brandish only with a staff.\n")
        return
    # Stock act_obj.c do_brandish 1970-1976: a bad sn is < 0, >= MAX_SKILL
    # or a spell_fun of 0 ("reserved"; the port's SPELL_FUN_NULL). A skill's
    # spell_fun is spell_null (None here), which is not bad: it runs and
    # says "That's not a spell!".
    sn = staff.value[3]
    if (
        not sn
        or sn not in const.skill_table
        or const.skill_table[sn].spell_fun is const.SPELL_FUN_NULL
    ):
        logger.error("BUG: Do_brandish: bad sn %s.", sn)
        return
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
    if staff.value[2] > 0:
        handler_game.act("$n brandishes $p.", ch, staff, None, merc.TO_ROOM)
        handler_game.act("You brandish $p.", ch, staff, None, merc.TO_CHAR)
        if (
            ch.level < staff.level
            or game_utils.number_range(1, 100) >= 20 + game_utils.c_div(ch.get_skill("staves") * 4, 5)
        ):
            handler_game.act("You fail to invoke $p.", ch, staff, None, merc.TO_CHAR)
            handler_game.act("...and nothing happens.", ch, None, None, merc.TO_ROOM)
            if ch.is_pc:
                ch.check_improve("staves", False, 2)
        else:
            for vch_id in ch.in_room.people[:]:
                vch = instance.characters.get(vch_id)
                if vch is None:  # extracted by an earlier invoke in this loop
                    continue
                target = const.skill_table[sn].target
                if target == merc.TAR_IGNORE:
                    if vch != ch:
                        continue
                elif target == merc.TAR_CHAR_OFFENSIVE:
                    if vch.is_npc() if ch.is_npc() else not vch.is_npc():
                        continue
                elif target == merc.TAR_CHAR_DEFENSIVE:
                    if not vch.is_npc() if ch.is_npc() else vch.is_npc():
                        continue
                elif target == merc.TAR_CHAR_SELF:
                    if vch != ch:
                        continue
                else:
                    logger.error("BUG: Do_brandish: bad target for sn %s.", sn)
                    return
                handler_magic.obj_cast_spell(
                    staff.value[3], staff.value[0], ch, vch, None
                )
                if ch.is_pc:
                    ch.check_improve("staves", True, 2)
    staff.value[2] -= 1
    if staff.value[2] <= 0:
        handler_game.act(
            "$n's $p blazes bright and is gone.", ch, staff, None, merc.TO_ROOM
        )
        handler_game.act(
            "Your $p blazes bright and is gone.", ch, staff, None, merc.TO_CHAR
        )
        staff.extract()

api.register("brandish", do_brandish, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
