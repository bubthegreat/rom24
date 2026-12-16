"""Core's commands that KBK has as stock does (each checked against KBK's C),
under KBK's own rows of interp.c cmd_table where those differ from stock's:
the level, the position or whether the command list shows it. Core's
function answers, found again at each call (a reload of core is seen)."""

from __future__ import annotations

from typing import cast

from rom24 import api, merc


def _core(path: str, name: str) -> api.CommandFunc:
    def through(ctx: api.CommandCtx) -> None:
        getattr(api.pack_module(path), name)(ctx)

    through.__name__ = name
    return cast("api.CommandFunc", through)


# KBK interp.c: name, core's file and function, position, level, log, show.
for _name, _path, _func, _pos, _level, _log, _show in (
    ("clone", "core/commands/do_clone.py", "do_clone", merc.POS_DEAD, 58, merc.LOG_ALWAYS, 1),
    ("disconnect", "core/commands/do_disconnect.py", "do_disconnect", merc.POS_DEAD, 58, merc.LOG_ALWAYS, 1),
    ("gecho", "core/commands/do_echo.py", "do_echo", merc.POS_DEAD, merc.L8, merc.LOG_ALWAYS, 1),
    ("newlock", "core/commands/do_newlock.py", "do_newlock", merc.POS_DEAD, 60, merc.LOG_ALWAYS, 1),
    ("switch", "core/commands/do_switch.py", "do_switch", merc.POS_DEAD, 56, merc.LOG_ALWAYS, 1),
    ("vnum", "core/commands/do_vnum.py", "do_vnum", merc.POS_DEAD, merc.L5, merc.LOG_NORMAL, 1),
    ("wizlock", "core/commands/do_wizlock.py", "do_wizlock", merc.POS_DEAD, 60, merc.LOG_ALWAYS, 1),
):
    api.register(_name, _core(_path, _func), pos=_pos, level=_level, log=_log, show=_show, override=True)
