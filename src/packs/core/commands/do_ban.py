"""Site ban commands: stock ban.c's do_ban / do_permban."""
from rom24 import api
from rom24 import ban
from rom24 import merc


def do_ban(ctx):
    ban.ban_site(ctx.ch, ctx.arg, False)


def do_permban(ctx):
    ban.ban_site(ctx.ch, ctx.arg, True)


api.register("ban", do_ban, pos=merc.POS_DEAD, level=merc.L2, log=merc.LOG_ALWAYS, show=1)
api.register("permban", do_permban, pos=merc.POS_DEAD, level=merc.L1, log=merc.LOG_ALWAYS, show=1)
