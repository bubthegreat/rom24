import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import handler_game
from rom24 import state_checks
from rom24.miniboa import terminal


def do_reply(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if ch.comm.is_set(merc.COMM_NOTELL):
        ch.send("Your message didn't get through.\n")
        return
    # Stock act_comm.c do_reply (912-916): victim = ch->reply, the last
    # character to tell ch something. The port replied to ch itself.
    victim = ch.reply
    if not victim:
        ch.send("They aren't here.\n")
        return
    if not victim.desc and not victim.is_npc():
        handler_game.act(
            "$N seems to have misplaced $S link...try again later.",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        buf = "%s tells you '%s'\n" % (terminal.as_typed(state_checks.PERS(ch, victim)), terminal.as_typed(argument))
        # Stock: buf[0] = UPPER(buf[0]) ("Someone").
        victim.buffer.append(buf[:1].upper() + buf[1:])
        return
    if not ch.is_immortal() and not state_checks.IS_AWAKE(victim):
        handler_game.act("$E can't hear you.", ch, 0, victim, merc.TO_CHAR)
        return

    if (
        (victim.comm.is_set(merc.COMM_QUIET) or victim.comm.is_set(merc.COMM_DEAF))
        and not ch.is_immortal()
        and not state_checks.IS_IMMORTAL(victim)
    ):
        handler_game.act(
            "$E is not receiving tells.", ch, None, victim, merc.TO_CHAR, merc.POS_DEAD
        )
        return
    if not state_checks.IS_IMMORTAL(victim) and not ch.is_awake():
        ch.send("In your dreams, or what?\n")
        return
    if victim.comm.is_set(merc.COMM_AFK):
        if victim.is_npc():
            handler_game.act(
                "$E is AFK, and not receiving tells.",
                ch,
                None,
                victim,
                merc.TO_CHAR,
                merc.POS_DEAD,
            )
            return
        handler_game.act(
            "$E is AFK, but your tell will go through when $E returns.",
            ch,
            None,
            victim,
            merc.TO_CHAR,
            merc.POS_DEAD,
        )
        buf = "%s tells you '%s'\n" % (terminal.as_typed(state_checks.PERS(ch, victim)), terminal.as_typed(argument))
        # Stock: buf[0] = UPPER(buf[0]) ("Someone").
        victim.buffer.append(buf[:1].upper() + buf[1:])
        return
    handler_game.act(
        "You tell $N '$t'", ch, argument, victim, merc.TO_CHAR, merc.POS_DEAD
    )
    handler_game.act(
        "$n tells you '$t'", ch, argument, victim, merc.TO_VICT, merc.POS_DEAD
    )
    victim.reply = ch
    return


api.register("reply", do_reply, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
