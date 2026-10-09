import hashlib
import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import game_utils
from rom24 import state_checks
from rom24 import merc
from rom24 import interp
from rom24 import settings


def do_password(ctx):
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
    if settings.ENCRYPT_PASSWORD:
        # Had to add .encode() for unicode text input.
        arg1 = hashlib.sha512(arg1.encode()).hexdigest()

    if arg1 != ch.pwd:
        state_checks.WAIT_STATE(ch, 40)
        ch.send("Wrong password.  Wait 10 seconds.\n")
        return
    if len(arg2) < 5:
        ch.send("New password must be at least five characters long.\n")
        return
    if settings.ENCRYPT_PASSWORD:
        arg2 = hashlib.sha512(arg2.encode()).hexdigest()

        # No tilde allowed because of player file format.
        # Also now not true. Davion

    ch.pwd = arg2
    ch.save()
    ch.send("Ok.\n")
    return


api.register("password", do_password, pos=merc.POS_DEAD, level=0, log=merc.LOG_NEVER, show=1)
