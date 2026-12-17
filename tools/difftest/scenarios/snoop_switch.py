"""Snooping a switched immortal (parity wave 6, Task 7; wave-6 backlog,
Tests and harness 23).

Stock comm.c process_output 1290-1296, the "Snoop-o-rama": a snooped
descriptor's pending output also goes to its snooper, after the name of
d->character and "> ":

    if (d->character != NULL)
        write_to_buffer(d->snoop_by, d->character->name, 0);    1292-1293
    write_to_buffer(d->snoop_by, "> ", 2);                         1294
    write_to_buffer(d->snoop_by, d->outbuf, d->outtop);            1295

While an immortal is switched, d->character is the mob (act_wiz.c
do_switch 2234-2237), so the line gives the mob's name ("monster wimpy",
the wimpy monster's keywords), not the immortal's. The name is read when
the output goes out, at the end of the pass. So switch's own "Ok."
already names the mob, and return's text already names the immortal
again (do_return writes it at 2262-2264, and 2273-2276 put the
immortal back in the descriptor).

To snoop, the snooper needs more trust than the victim (do_snoop
2149-2154), and get_trust reads a switched body's trust from the
immortal in it (handler.c 705-708). So the snooped immortal is Lowgod,
advanced to 58, below the imp's 60.

Players, in mud school's entrance (3700): the imp (Harnessimp, level
60), Lowgod (58) and Talker (a level-1 mortal). The imp loads mud
school's leashed monster (3702) and then the wimpy monster (3703). The
wimpy one, loaded last, is first in the room, so "wimpy" finds it and
"2.monster" finds the monster.

The sections:

1. Before the switch: the imp snoops Lowgod, and Lowgod says a line. The
   imp sees "Lowgod> " and the snooped text, after the "% " line of the
   typed command (interp.c 449-451).
2. The switch: Lowgod switches into the wimpy monster ("monster wimpy>
   Ok."), looks, says a line, and hears Talker say one.
3. A snoop through the body: the imp cancels its snoop ("snoop self"),
   Lowgod says a line nobody snoops, the imp finds that Lowgod's own
   character has no descriptor while switched ("No descriptor to
   snoop.", do_snoop 2117-2121), and the imp snoops the body ("snoop
   wimpy"): the trust check reads Lowgod's 58.
4. The return: Lowgod returns ("Lowgod> You return to your original
   body. ..."), and the snoop stays on the descriptor ("Lowgod> " again).
5. The trust gate through a switched body: the imp cancels its snoop and
   switches into the monster. Lowgod's "snoop 2.monster" fails (the
   body's trust is the imp's 60, not below Lowgod's 58), and the wimpy
   monster, linkless again, has no descriptor. Then the imp returns.

Each section starts with its own seed and ends with an rngcheck.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

SEED = 370000
IMP = "Harnessimp"
LOWGOD = "Lowgod"
TALKER = "Talker"
LOWGOD_LEVEL = 58  # below the imp's 60 (scenario.IMP_LEVEL): do_snoop 2149
MONSTER = 3702  # school.are "the monster": keyword "monster"
WIMPY = 3703  # school.are "the wimpy monster": keywords "monster wimpy"


def _section(s: Session, n: int) -> None:
    s.seed(SEED + n)


def steps(s: Session) -> None:
    """Snoop an immortal before a switch, during one and after a return, and check which name heads each snooped line."""
    s.make_imp(IMP)
    s.seed(SEED)
    s.rngcheck()
    for who in (LOWGOD, TALKER):
        s.login(who)
    s.cmd(IMP, "advance lowgod %d" % LOWGOD_LEVEL)
    s.cmd(IMP, "load mob %d" % MONSTER)
    s.cmd(IMP, "load mob %d" % WIMPY)
    s.rngcheck()

    # 1. Lowgod, snooped before the switch: the line names Lowgod
    _section(s, 1)
    s.cmd(IMP, "snoop lowgod")
    s.cmd(LOWGOD, "say Before the switch.")
    s.rngcheck()

    # 2. the switch: the snooped descriptor's character is the mob now
    _section(s, 2)
    s.cmd(LOWGOD, "switch wimpy")
    s.cmd(LOWGOD, "look")
    s.cmd(LOWGOD, "say A monster speaks.")
    s.cmd(TALKER, "say Hello, monster.")
    s.rngcheck()

    # 3. a snoop through the body
    _section(s, 3)
    s.cmd(IMP, "snoop self")
    s.cmd(LOWGOD, "say Nobody snoops this.")
    s.cmd(IMP, "snoop lowgod", label="%s: snoop lowgod (switched)" % IMP)
    s.cmd(IMP, "snoop wimpy")
    s.cmd(LOWGOD, "say Snooped through the body.")
    s.rngcheck()

    # 4. the return: the snoop stays on the descriptor
    _section(s, 4)
    s.cmd(LOWGOD, "return")
    s.cmd(LOWGOD, "say Back in my own body.")
    s.rngcheck()

    # 5. the trust gate reads the immortal in a switched body
    _section(s, 5)
    s.cmd(IMP, "snoop self", label="%s: snoop self (again)" % IMP)
    s.cmd(IMP, "switch 2.monster")
    s.cmd(LOWGOD, "snoop 2.monster")
    s.cmd(LOWGOD, "snoop wimpy")
    s.cmd(IMP, "return")
    s.rngcheck()
