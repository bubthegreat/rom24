"""Eating poisoned food: the room's "chokes and gags" line (wave 7, Task 15).

Stock do_eat (act_obj.c 1316) passes 0 for act's two NULL args:
`act( "$n chokes and gags.", ch, 0, 0, TO_ROOM );`. The port passed 0 too.
act treats 0 and None alike for this format (it reads only `$n`), so the
port now passes None, the type act's Phase 2 surface takes. The text the
room sees, and the eater's own line, must not change.
"""

from helpers import make_pc, run, spawn_item

from rom24 import handler_game, merc


def _eat_poisoned_bread(name, watcher_name):
    eater = make_pc(name=name)
    watcher = make_pc(name=watcher_name)
    bread = spawn_item(3011, eater)
    bread.value[3] = 1
    eater.condition[merc.COND_FULL] = 0
    start = len(watcher.captured)
    out = run(eater, "eat bread")
    return out, "".join(watcher.captured[start:])


def test_the_room_sees_the_eater_choke(booted_world):
    out, seen = _eat_poisoned_bread("Eater15a", "Watcher15a")

    assert "You choke and gag.\n" in out
    assert "Eater15a chokes and gags." in seen


def test_the_choke_line_passes_none_for_both_args(booted_world, monkeypatch):
    calls = []
    real = handler_game.act

    def spy(format, ch, arg1=None, arg2=None, send_to=merc.TO_ROOM, min_pos=merc.POS_RESTING):
        calls.append((format, arg1, arg2))
        return real(format, ch, arg1, arg2, send_to, min_pos)

    monkeypatch.setattr(handler_game, "act", spy)
    _eat_poisoned_bread("Eater15b", "Watcher15b")

    choke = [c for c in calls if c[0] == "$n chokes and gags."]
    assert choke == [("$n chokes and gags.", None, None)]
