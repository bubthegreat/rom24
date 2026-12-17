"""Site ban commands: stock ban.c's do_ban / do_permban."""

from __future__ import annotations

from rom24 import api, ban, merc


def do_ban(ctx: api.CommandCtx) -> None:
    """Stock ban.c do_ban: ban a site until the next reboot, or list the bans if no site is given."""
    ban.ban_site(ctx.ch, ctx.arg, False)


def do_permban(ctx: api.CommandCtx) -> None:
    """Stock ban.c do_permban: ban a site for good, or list the bans if no site is given."""
    ban.ban_site(ctx.ch, ctx.arg, True)


api.register("ban", do_ban, pos=merc.POS_DEAD, level=merc.L2, log=merc.LOG_ALWAYS, show=1)
api.register("permban", do_permban, pos=merc.POS_DEAD, level=merc.L1, log=merc.LOG_ALWAYS, show=1)
