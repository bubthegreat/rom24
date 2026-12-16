from __future__ import annotations

from typing import TYPE_CHECKING, cast

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import game_utils
from rom24 import state_checks
from rom24 import merc
from rom24 import interp
from rom24 import passwords

if TYPE_CHECKING:
    from rom24.handler_pc import Pc


def do_password(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        return

    # Can't use read_word here because it smashes case.
    # So we just steal all its code.  Bleagh.
    # -- It actually doesn't now because it loads areas too. Davion.
    argument, arg1 = game_utils.read_word(argument, False)
    argument, arg2 = game_utils.read_word(argument, False)

    if not arg1 or not arg2:
        ch.send("Syntax: password <old> <new>.\n")
        return

    # Stock act_info.c 2722-2734: check the old password, then the length
    # of the new one as typed (a hash is never short).
    if not passwords.verify(arg1, cast("Pc", ch).pwd):  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        state_checks.WAIT_STATE(ch, 40, "password")
        ch.send("Wrong password.  Wait 10 seconds.\n")
        return
    if len(arg2) < 5:
        ch.send("New password must be at least five characters long.\n")
        return

    cast("Pc", ch).pwd = passwords.hash_password(arg2)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    cast("Pc", ch).save()  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    ch.send("Ok.\n")
    return


api.register("password", do_password, pos=merc.POS_DEAD, level=0, log=merc.LOG_NEVER, show=1)
