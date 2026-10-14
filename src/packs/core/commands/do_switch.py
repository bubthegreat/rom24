import copy
import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24 import handler_game
from rom24 import state_checks
from rom24.miniboa import terminal


def do_switch(ctx):
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)

    if not arg:
        ch.send("Switch into whom?\n")
        return
    if ch.desc is None:
        return
    if ch.desc.original:
        ch.send("You are already switched.\n")
        return
    victim = ch.get_char_world(arg)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if victim == ch:
        ch.send("Ok.\n")
        return
    if not victim.is_npc():
        ch.send("You can only switch into mobiles.\n")
        return
    if (
        not ch.is_room_owner(victim.in_room)
        and ch.in_room != victim.in_room
        and victim.in_room.is_private()
        and not state_checks.IS_TRUSTED(ch, merc.MAX_LEVEL)
    ):
        ch.send("That character is in a private room.\n")
        return
    if victim.desc:
        ch.send("Character in use.\n")
        return

    handler_game.wiznet(
        # Stock act_wiz.c 2231: the short description as typed.
        "$N switches into %s" % terminal.as_typed(victim.short_descr),
        ch,
        None,
        merc.WIZ_SWITCHES,
        merc.WIZ_SECURE,
        ch.trust,
    )

    d = ch.desc
    d.character = victim
    d.original = ch
    victim.desc = d
    ch.desc = None
    # Link-dead convention (Task 15): a character with no desc drops
    # output through the no-op Living.send. The original has no desc while
    # switched, so unbind it; the switched mob needs the descriptor's send
    # bound, or a switched immortal sees nothing.
    vars(ch).pop("send", None)
    victim.send = d.send
    # change communications to match
    if ch.prompt:
        victim.prompt = ch.prompt
    # Stock copies the bits (act_wiz.c 2241); a shared Bit would let the
    # switched body's channel toggles change the player's own flags.
    victim.comm = copy.copy(ch.comm)
    victim.lines = ch.lines
    victim.send("Ok.\n")
    return


api.register("switch", do_switch, pos=merc.POS_DEAD, level=merc.L6, log=merc.LOG_ALWAYS, show=1)
