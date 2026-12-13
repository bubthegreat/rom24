from __future__ import annotations

from rom24 import api, comm, loading, merc, reload
from rom24.miniboa import terminal

# What one 'reload' sends at once with paging off: well under the link's cap
# (comm.OUTPUT_CAP), with room for the prompt and what else is queued.
_WHOLE = comm.OUTPUT_CAP // 2


def do_reload(ctx: api.CommandCtx) -> None:
    """A port tool: a new version of a pack or an area in the running game.
    Alone, it shows what is loaded and what failed."""
    name = ctx.word()
    if not name:
        # Paged: a big pack's report runs past the 32000 characters a
        # link takes at once (comm.OUTPUT_CAP).
        text = terminal.as_typed(loading.report.text()) + "\n"
        if ctx.ch.lines == 0 and len(text) > _WHOLE:
            # Paging off sends text whole, as stock does, and the cap would
            # close the link. This is the port's own tool: send what fits.
            cut = text.rfind("\n", 0, _WHOLE) + 1
            text = text[:cut] + "(The report goes on. Type 'scroll 40', then 'reload', to page through all of it.)\n"
        comm.page_to_char(text, ctx.ch)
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
