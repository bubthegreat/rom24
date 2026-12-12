from __future__ import annotations

from rom24 import api, loading, merc, reload
from rom24.miniboa import terminal


def do_reload(ctx: api.CommandCtx) -> None:
    """A port tool: a new version of a pack or an area in the running game.
    Alone, it shows what is loaded and what failed."""
    name = ctx.word()
    if not name:
        ctx.send(terminal.as_typed(loading.report.text()))
        return
    try:
        line = reload.reload(name)
    except reload.ReloadError as exc:
        ctx.send(terminal.as_typed("Not reloaded; the old version stays.\n%s" % exc))
        return
    ctx.send(terminal.as_typed("Reloaded %s." % line))


api.register("reload", do_reload, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS, show=1)
# The owner kept this older word for it.
api.register("tableload", do_reload, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS, show=1, default_arg="core")
