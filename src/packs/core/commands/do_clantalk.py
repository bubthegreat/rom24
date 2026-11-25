import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import nanny
from rom24 import state_checks
from rom24 import handler_game
from rom24.miniboa import terminal


# clan channels
def do_clantalk(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if not ch.is_clan() or ch.clan.independent:
        ch.send("You aren't in a clan.\n")
        return
    if not argument:
        if state_checks.IS_SET(ch.comm, merc.COMM_NOCLAN):
            ch.send("Clan channel is now ON\n")
            ch.comm = state_checks.REMOVE_BIT(ch.comm, merc.COMM_NOCLAN)
        else:
            ch.send("Clan channel is now OFF\n")
            ch.comm = state_checks.SET_BIT(ch.comm, merc.COMM_NOCLAN)
        return
    if state_checks.IS_SET(ch.comm, merc.COMM_NOCHANNELS):
        ch.send("The gods have revoked your channel priviliges.\n")
        return
    ch.comm = state_checks.REMOVE_BIT(ch.comm, merc.COMM_NOCLAN)

    ch.send("You clan '%s'\n" % terminal.as_typed(argument))
    for d in merc.descriptor_list:
        if (
            d.is_connected(nanny.con_playing)
            and d.character != ch
            and ch.is_same_clan(d.character)
            and not state_checks.IS_SET(d.character.comm, merc.COMM_NOCLAN)  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, never a CharDummy (it lasts only until the password); a None raises AttributeError, as before
            and not state_checks.IS_SET(d.character.comm, merc.COMM_QUIET)  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, never a CharDummy (it lasts only until the password); a None raises AttributeError, as before
        ):
            # merc has no `act` function -- it lives in handler_game and
            # always has (this crashed with AttributeError whenever another
            # clan member was online to receive the message).
            handler_game.act(
                "$n clans '$t'", ch, argument, d.character, merc.TO_VICT, merc.POS_DEAD
            )

api.register("clan", do_clantalk, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
