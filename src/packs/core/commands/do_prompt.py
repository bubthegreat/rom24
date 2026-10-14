import logging


logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import game_utils
from rom24.miniboa import terminal


def do_prompt(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        if ch.comm.is_set(merc.COMM_PROMPT):
            ch.send("You will no longer see prompts.\n")
            ch.comm.rem_bit(merc.COMM_PROMPT)
        else:
            ch.send("You will now see prompts.\n")
            ch.comm.set_bit(merc.COMM_PROMPT)
        return
    # Stock: !strcmp(argument, "all") -- case-sensitive; any other case
    # is a literal custom prompt, not the default.
    if argument == "all":
        buf = "<%hhp %mm %vmv> "
    else:
        if len(argument) > 50:
            argument = argument[:50]
        # Stock act_info.c 888: smash_tilde(buf).
        buf = game_utils.smash_tilde(argument)
        # Stock act_info.c:889-890: `if (str_suffix("%c",buf)) strcat(buf,"
        # ");`. str_suffix (db.c ~3223-3234) returns TRUE when astr is NOT
        # a (case-insensitive) suffix of bstr -- so stock appends a space
        # UNLESS buf already ends in "%c". This was backwards.
        if not buf.lower().endswith("%c"):
            buf += " "
    ch.prompt = buf
    # Stock act_info.c 896 shows the prompt as typed.
    ch.send("Prompt set to %s\n" % terminal.as_typed(ch.prompt))
    return


api.register("prompt", do_prompt, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
