"""KBK's invoke: what an object does when its wearer calls on it (its invoke
prog, api.on_invoke)."""

from __future__ import annotations

from rom24 import api, game_utils, merc


@api.command("invoke", pos=merc.POS_DEAD)
def do_invoke(ctx: api.CommandCtx) -> None:
    """KBK iprog.c 469-495 do_invoke."""
    ch = ctx.ch
    argument, arg = game_utils.read_word(ctx.arg)
    if not arg:
        ch.send("Invoke what?\n")
        return
    obj = ch.get_item_wear(arg)
    if obj is None:
        ch.send("You're not wearing that.\n")
        return
    if ("object invoke", obj.vnum) not in ctx.engine.prog_triggers.PROGS.table:
        ch.send("You can't invoke that.\n")
        return
    ctx.engine.prog_triggers.fire_object("invoke", obj, ch, argument)
