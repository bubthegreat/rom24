import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import comm
from rom24 import handler_ch
from rom24 import handler_pc
from rom24 import merc
from rom24 import interp


def do_shutdown(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if ch.invis_level < merc.LEVEL_HERO:
        ch.do_echo("Shutdown by %s." % ch.name)
    comm.done = True
    comm.shutdown_reason = "shutdown by %s" % ch.name
    # Stock: save every descriptor's character, then close every socket. A
    # connection at the password prompt holds a nanny.CharDummy: its pfile
    # is not loaded yet, so there is nothing to save.
    for d in merc.descriptor_list[:]:
        vch = handler_ch.CH(d)
        if isinstance(vch, handler_pc.Pc):
            vch.save(logout=True, force=True)
        comm.close_socket(d)


def do_shutdow(ctx):
    ch = ctx.ch
    argument = ctx.arg
    ch.send("If you want to SHUTDOWN, spell it out.\n")
    return


api.register("shutdown", do_shutdown, pos=merc.POS_DEAD, level=merc.L1, log=merc.LOG_ALWAYS, show=1)
api.register("shutdow", do_shutdow, pos=merc.POS_DEAD, level=merc.L1, log=merc.LOG_NORMAL, show=0)
