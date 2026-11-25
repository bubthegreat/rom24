from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import comm
from rom24 import game_utils
from rom24 import merc
from rom24 import nanny


SEPARATOR = "\n============================================================\n\n"


def do_help(ctx: api.CommandCtx) -> None:
    """Stock do_help: show every help whose keyword list is_name-matches the
    whole argument, a separator line between them, a page at a time."""
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        argument = "summary"

    # this parts handles help a b so that it returns help 'a b'
    words = []
    while argument:
        argument, word = game_utils.read_word(argument)
        words.append(word)
    argall = " ".join(words)

    # Stock builds it in a BUFFER (act_info.c 1753), one add a piece.
    output = game_utils.Buffer()
    found = False
    for pHelp in merc.help_list:
        level = -pHelp.level - 1 if pHelp.level < 0 else pHelp.level
        if level > ch.trust:
            continue
        if not game_utils.is_name(argall, pHelp.keyword):
            continue
        # add seperator if found
        if found:
            output.add(SEPARATOR)
        if pHelp.level >= 0 and argall != "imotd":
            output.add(pHelp.keyword)
            output.add("\n")
        # Strip leading '.' to allow initial blanks. Help text ends in its
        # own newline (db.c fread_string keeps it); stock adds none.
        output.add(pHelp.text[1:] if pHelp.text.startswith(".") else pHelp.text)
        found = True
        # small hack :)
        if (
            ch.desc
            and not ch.desc.is_connected(nanny.con_playing)
            and not ch.desc.is_connected(nanny.con_gen_groups)
        ):
            break

    if not found:
        ch.send("No help on that word.\n")
    else:
        comm.page_to_char(output.string, ch)


api.register("help", do_help, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
api.register("motd", do_help, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1, default_arg="motd")
api.register("imotd", do_help, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1, default_arg="imotd")
api.register("rules", do_help, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1, default_arg="rules")
api.register("story", do_help, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1, default_arg="story")
api.register("wizlist", do_help, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1, default_arg="wizlist")
# Stock do_credits is do_help(ch, "diku"): the DIKU help, not the CREDITS one.
api.register("credits", do_help, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1, default_arg="diku")
