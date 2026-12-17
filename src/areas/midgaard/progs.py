"""Midgaard's bundled area progs.

Owner ruling 2026-10-12 (parity wave 4, backlog item 4): the demo progs the
port used to ship on the stock wizard (mob vnum 3000) are removed. Stock ROM
2.4b6 gives that mob no speech, greet, give, death or random hooks, so the
port should not invent any either.

The prog system itself (rom24/prog_triggers.py) stays as an extension point:
a real area pack can still register progs here with the on_speech,
on_greet, on_give, on_death and on_random decorators. A mob with no
registered random-tick handler draws no random number —
``prog_triggers.fire_random`` returns before any draw when its vnum has no
handler.
"""
