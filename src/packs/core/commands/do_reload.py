from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import nanny
from rom24 import hotfix
from rom24 import interp
from rom24 import api

if TYPE_CHECKING:
    from rom24.living import Living


def do_reload(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    hotfix.reload_files(ch)
    for d in merc.descriptor_list:
        if d.is_connected(nanny.con_playing):
            if cast("Living", d.character).trust <= ch.trust:  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
                d.send(f"imp> {ch.name} reloaded files.")


api.register("reload", do_reload, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_NORMAL, show=1)
