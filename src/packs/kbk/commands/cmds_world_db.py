"""KBK's db.c and update.c commands for immortals: memory, vlist and
tickforce. KBK's areas (db.c 3833) and dump (db.c 3914) differ from stock's
only in C: send_to_char_bw, which shows no colour (the engine shows none),
and wider integer types. They print the same, so core's answer them."""

from __future__ import annotations

from rom24 import api, comm, game_utils, handler_game, hooks, instance, mem_report, merc, update
from rom24.flags import WizFlag


def do_memory(ctx: api.CommandCtx) -> None:
    """KBK db.c 3866-3911, at KBK's level 60: the engine's counts, then
    whether KBK's database opens (the log of logins, sqlite; KBK still calls
    it MySQL) and the obsidian prince's timer (specials_fighters.py)."""
    for line in mem_report.memory_lines():
        ctx.ch.send(line + "\n")
    try:
        with api.pack_module("kbk/lib/creation_helpers.py").traffic_db():
            opened = True
    except Exception:  # noqa: BLE001 KBK's test: no connection, whatever the cause
        opened = False
    ctx.ch.send("MySQL Connection Active: %s\n" % ("YES" if opened else "NO"))
    timer = api.pack_module("kbk/specials/specials_fighters.py").TIMER["obsidian prince"]
    ctx.ch.send("Obsidian Prince Timer  : %d\n" % timer)


api.register("memory", do_memory, pos=merc.POS_DEAD, level=60, override=True)


def do_vlist(ctx: api.CommandCtx) -> None:
    """KBK db.c 4583-4626: each area by its lowest vnum, with its number
    (its place in the load order, KBK's pArea->vnum), name, vnums and file.
    As in KBK, an area whose lowest vnum is 0 is never listed."""
    ch = ctx.ch
    ch.send("[%3s] [%-27s] (%-5s-%5s) [%-10s]\n" % ("Num", "Area Name", "lvnum", "uvnum", "Filename"))
    areas = list(instance.areas.values())
    output = game_utils.Buffer()
    x, y = 65536, 0
    for _i in range(len(areas)):  # area_first->vnum to area_last->vnum
        for area in areas:
            if y < area.min_vnum < x:
                x = area.min_vnum
        y, x = x, 65536
        for number, area in enumerate(areas):
            if y == area.min_vnum:
                output.add(
                    "[%3d] %-29.29s (%-5d-%5d) %-12.12s\n" % (number, area.name, area.min_vnum, area.max_vnum, area.file_name)
                )
    comm.page_to_char(output.string, ch)


api.register("vlist", do_vlist, pos=merc.POS_DEAD, level=merc.L7)


def do_forcetick(ctx: api.CommandCtx) -> None:
    """KBK update.c 2184-2193: a tick now. KBK's age_update is the pack's
    tick listener (hooks/aging.py), so the tick's listeners run where KBK
    ages; then KBK's room_update (lib/room_affects_helpers.py)."""
    handler_game.wiznet("TICK!", None, None, WizFlag.TICKS, 0, 0)
    update.weather_update()
    update.char_update()
    update.item_update()  # KBK's obj_update
    hooks.pulse("tick")
    api.pack_module("kbk/lib/room_affects_helpers.py").room_update()


api.register("tickforce", do_forcetick, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS)
