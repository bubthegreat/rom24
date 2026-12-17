"""Core's commands that KBK has as stock does (each checked against KBK's C),
under KBK's own rows of interp.c cmd_table where those differ from stock's:
the level, the position, a short name or whether the command list shows it.
Core's function answers, found again at each call (a reload of core is seen).
And stock's commands that KBK has not: they go."""

from __future__ import annotations

import functools
from typing import cast

from rom24 import api, merc


@functools.cache  # one function for `l` and `lo`
def _core(path: str, name: str) -> api.CommandFunc:
    def through(ctx: api.CommandCtx) -> None:
        getattr(api.pack_module(path), name)(ctx)

    through.__name__ = name
    return cast("api.CommandFunc", through)


# KBK interp.c: name, core's function, position, level, log, the command it comes before.
for _name, _func, _pos, _level, _log, _before in (
    ("clone", "do_clone", merc.POS_DEAD, 58, merc.LOG_ALWAYS, None),
    ("disconnect", "do_disconnect", merc.POS_DEAD, 58, merc.LOG_ALWAYS, None),
    ("gecho", "do_echo", merc.POS_DEAD, merc.L8, merc.LOG_ALWAYS, None),
    ("newlock", "do_newlock", merc.POS_DEAD, 60, merc.LOG_ALWAYS, None),
    ("switch", "do_switch", merc.POS_DEAD, 56, merc.LOG_ALWAYS, None),
    ("vnum", "do_vnum", merc.POS_DEAD, merc.L5, merc.LOG_NORMAL, None),
    ("wizlock", "do_wizlock", merc.POS_DEAD, 60, merc.LOG_ALWAYS, None),
    ("reply", "do_reply", merc.POS_RESTING, 0, merc.LOG_NORMAL, None),
    ("l", "do_look", merc.POS_RESTING, 0, merc.LOG_NORMAL, None),
    ("lo", "do_look", merc.POS_RESTING, 0, merc.LOG_NORMAL, None),
    ("i", "do_inventory", merc.POS_DEAD, 0, merc.LOG_NORMAL, "inventory"),
    ("in", "do_inventory", merc.POS_DEAD, 0, merc.LOG_NORMAL, "inventory"),
):
    api.register(
        _name,
        _core("core/commands/%s.py" % _func, _func),
        pos=_pos,
        level=_level,
        log=_log,
        before=_before,
        override=None,
    )

# KBK interp.c has none of these. Channels ("." is gossip's short name; KBK has
# yell, and cb for a cabal), then the jukebox's play, noloot, and sacrifice's
# other name tap (KBK has junk).
for _name in ("gossip", ".", "music", "quote", "grats", "shout", "clan", "play", "noloot", "tap"):
    api.drop_command(_name)
