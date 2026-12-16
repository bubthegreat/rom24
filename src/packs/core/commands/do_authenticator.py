from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, auth, game_utils, merc, passwords

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

__author__ = "quixadhal"

logger = logging.getLogger(__name__)


def do_authenticator(ctx: api.CommandCtx) -> None:
    """Turn two-factor login on or off for a player.
    `authenticator on <password>` makes a secret and tells the player to add it to an authenticator app.
    `off <password> <token>` needs the password and a current token. Mobs do nothing. Not in stock ROM."""
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        return
    ch = cast("Pc", ch)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)

    argument, arg1 = game_utils.read_word(argument, False)
    argument, arg2 = game_utils.read_word(argument, False)

    if not arg1 or not arg2:
        ch.send("Authenticator %s.\n" % ("active" if ch.auth else "disabled"))
        ch.send("Usage:  authenticator <on|off> <password> [token]\n")
        return

    arg1 = arg1.lower()
    if arg1 == "on" or arg1 == "activate" or arg1 == "enable" or arg1 == "add":
        if ch.auth:
            ch.send("Authentication is already active.\n")
            return
        else:
            if not passwords.verify(arg2, ch.pwd):
                ch.send("Wrong password.  Operation cancelled.\n")
                return
            else:
                secret = auth.random_base32_token()
                ch.auth = auth.TwoFactorAuth(secret)
                ch.save()
                ch.send("Authentication is now active!\n")
                ch.send("You must now use Google Authenticator to log in.\n")
                ch.send(
                    "Please add a new time-based account to your authenticator, using %s as the code.\n"
                    % ch.auth.secret
                )
                ch.send(
                    "If you don't have a smartphone app, you can get a Windows version at https://winauth.com/\n"
                )
                return

    if arg1 == "off" or arg1 == "deactivate" or arg1 == "disable" or arg1 == "remove":
        if not ch.auth:
            ch.send("Authentication is not active.\n")
            return
        else:
            if not passwords.verify(arg2, ch.pwd):
                ch.send("Wrong password.  Operation cancelled.\n")
                return
            else:
                argument, arg3 = game_utils.read_word(argument, False)
                if not arg3:
                    ch.send(
                        "You must provide the current auth token to remove your authenticator.\n"
                    )
                    return
                elif not ch.auth.verify(arg3):
                    ch.send("Incorrect token.  Operation cancelled.\n")
                    return
                else:
                    ch.auth = None
                    ch.save()
                    ch.send("Authentication is now disabled.\n")
                    return

api.register("authenticator", do_authenticator, pos=merc.POS_DEAD, level=0, log=merc.LOG_NEVER, show=1)
