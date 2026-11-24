import logging

logger = logging.getLogger(__name__)

from rom24 import comm
from rom24 import merc
from rom24 import interp
from rom24 import api


def do_replay(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        ch.send("You can't replay.\n")
        return
    # Stock act_comm.c 258-265: pcdata->buffer is a BUFFER; clear_buf
    # empties it and keeps its size.
    if not ch.buffer.string:
        ch.send("You have no tells to replay.\n")
        return
    comm.page_to_char(ch.buffer.string, ch)
    ch.buffer.clear()


api.register("replay", do_replay, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
