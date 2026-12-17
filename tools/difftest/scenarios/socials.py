"""Every social, three ways, with a watcher (parity wave 4, Task 12).

Three new mortals stand in mud school's entrance (3700) with the imp: an
actor, a victim and a watcher. For each social in stock's social.are
order (_stock_text.socials), the actor types it three ways (interp.c
check_social 528-633):

- no argument: char_no_arg to the actor, others_no_arg to the room;
- ``self``: get_char_room returns the actor itself (handler.c
  get_char_room 2021: "self"), so char_auto and others_auto;
- the victim's name: char_found, vict_found, and others_found to the
  watcher and the imp (TO_NOTVICT).

So every message line of every social is shown to someone. The watcher
and the imp see each others_* line.

Then the paths around them:

- a name nobody in the room has: "They aren't here.";
- a short prefix: the first social in table order that starts with it
  (interp.c 535-544), after the commands, which interpret checks first;
- the actor asleep: "In your dreams, or what?", except for snore
  (interp.c 571-579); the victim asleep: no vict_found (act needs an
  awake reader);
- the actor under noemote: "You are anti-social!" (interp.c 549-553);
- an NPC victim: mud school's leashed monster (3702, sentinel, no
  spec_fun), loaded by the imp. A mortal's social at an awake NPC with
  no link draws number_bits(4) and the NPC answers with the same social,
  a slap, or nothing (interp.c 603-629). The scenario seeds before each
  of these socials and runs twenty of them, so each outcome shows.

The sections reseed (Diff Protocol step 1), and an rngcheck ends each one.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from tools.difftest.scenarios import _stock_text

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

SEED = 1210
IMP = "Harnessimp"
ACTOR = "Socactor"
VICTIM = "Socvictim"
WATCHER = "Socwatcher"
MONSTER = 3702  # school.are "the monster", AB (npc, sentinel), no spec_fun
PER_SECTION = 20
NPC_SOCIALS = 20


def steps(s: Session) -> None:
    """Run every social three ways (no argument, self, and the victim) in sections, then the prefix forms, a
    sleeping victim and a social aimed at nobody.
    """
    s.make_imp(IMP)
    s.seed(SEED)
    s.rngcheck()
    for who in (ACTOR, VICTIM, WATCHER):
        s.login(who)
    s.rngcheck()

    socials = _stock_text.socials()
    victim = VICTIM.lower()
    for start in range(0, len(socials), PER_SECTION):
        s.seed(SEED + 1 + start // PER_SECTION)
        for social in socials[start : start + PER_SECTION]:
            # _stock_text.socials() sets "name" to the line's first word: always a str
            name = cast("str", social["name"])
            s.cmd(ACTOR, name)
            s.cmd(ACTOR, "%s self" % name)
            s.cmd(ACTOR, "%s %s" % (name, victim))
        s.rngcheck()

    s.seed(SEED + 100)
    s.cmd(ACTOR, "smile nobodyhere")
    for prefix in ("sm", "gi", "cac", "sn", "hu", "gr"):
        s.cmd(ACTOR, prefix)
    s.cmd(VICTIM, "sleep")
    s.cmd(ACTOR, "poke %s" % victim)
    s.cmd(WATCHER, "smile %s" % victim)
    s.cmd(VICTIM, "wake")
    s.cmd(ACTOR, "sleep")
    s.cmd(ACTOR, "smile")
    s.cmd(ACTOR, "snore")
    s.cmd(ACTOR, "snore %s" % victim)
    s.cmd(ACTOR, "wake")
    s.cmd(ACTOR, "rest")
    s.cmd(ACTOR, "grin")
    s.cmd(ACTOR, "stand")
    s.cmd(IMP, "noemote %s" % ACTOR.lower())
    s.cmd(ACTOR, "smile")
    s.cmd(ACTOR, "smile %s" % victim)
    s.cmd(IMP, "noemote %s" % ACTOR.lower())
    s.cmd(ACTOR, "smile")
    s.rngcheck()

    s.seed(SEED + 200)
    s.cmd(IMP, "load mob %d" % MONSTER)
    s.rngcheck()
    for index, social in enumerate(socials[:NPC_SOCIALS]):
        s.seed(SEED + 300 + index)
        s.cmd(ACTOR, "%s monster" % social["name"])
        s.rngcheck()
    s.cmd(IMP, "purge monster")
    s.rngcheck()
