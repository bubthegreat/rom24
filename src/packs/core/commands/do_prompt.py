from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, merc
from rom24.flags import CommFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_prompt(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_prompt: with no argument, toggle prompts. 'all' sets the default prompt.
    Any other text becomes the prompt, cut to 50 characters, with a space added unless it ends in %c."""
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        if ch.comm & CommFlag.PROMPT:
            ch.send("You will no longer see prompts.\n")
            ch.comm &= ~CommFlag.PROMPT
        else:
            ch.send("You will now see prompts.\n")
            ch.comm |= CommFlag.PROMPT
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
    cast(
        "Pc | Npc", ch
    ).prompt = buf  # Pc | Npc: every Living is a Pc or an Npc (the only two subclasses), and both declare prompt
    # Stock act_info.c 896 shows the prompt as typed.
    ch.send("Prompt set to %s\n" % terminal.as_typed(cast("Pc | Npc", ch).prompt))  # Pc | Npc: as above
    return


api.register("prompt", do_prompt, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
