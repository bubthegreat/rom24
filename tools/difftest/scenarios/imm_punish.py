"""Immortal commands, part 2: the commands that act on other characters
(parity wave 4, Task 16).

Players, all in mud school's entrance (3700) unless moved:

- the imp (Harnessimp, level 60);
- Lowgod, a mortal the imp advances to level 55 (trust 55), so each
  trust check runs both ways;
- Victim and Bystander, level-1 mortals;
- Denied, a mortal that `deny` removes at the end.

The imp loads mud school's leashed monster (3702, sentinel, no spec_fun)
as the NPC target.

The sections (act_wiz.c unless named; each with no argument, a player,
the NPC, the imp itself, a higher trust, and a name nobody has):

- advance (2623-2712: up and down; advance_level draws hit, mana and
  move gains) and trust (2714-2754);
- restore (2756-2841): the room, all, a player, the NPC;
- freeze (2843-2896; a frozen player's line: interp.c 391-395), log
  (2898-2955), noemote, noshout, notell (2957-3103) and nochannels
  (295-341);
- pardon (600-653), after `flag char <victim> plr killer thief`
  (flags.c do_flag) sets the flags;
- snoop (2096-2176; the snooper's "<name>> " lines: comm.c
  process_output), "No snoop loops." after a lowered trust, and protect
  (2064-2094);
- force (4090-4228): all, players, gods, a player, the NPC, delete;
  snoop and force refused for a lower god at a private room;
- transfer and teleport (780-861), to the imp, to a room, all;
- peace (3105-3119) on a fight and on an aggressive mob (it loses
  ACT_AGGRESSIVE), and a transfer out of a fight;
- sla, slay (fight.c 3052-3098) on the NPC, a mortal and a god;
- deny (498-540) and disconnect (542-598); then snoop, disconnect,
  sockets, force, pecho, transfer, freeze and restore on the player
  that disconnect left link-dead.

Each section starts with its own seed and ends with an rngcheck.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

SEED = 1700
IMP = "Harnessimp"
LOWGOD = "Lowgod"
VICTIM = "Victim"
BYSTANDER = "Bystander"
DENIED = "Denied"
MONSTER = 3702  # school.are "the monster": AB (npc, sentinel)
AGGRESSIVE = 3704  # school.are "the aggressive monster": ACT_AGGRESSIVE
SCHOOL = 3700
TEMPLE = 3001
PRIVATE = 3161  # midgaard.are "Melancholy's Room", flags BCJS (J = ROOM_PRIVATE)


def _section(s: Session, n: int) -> None:
    s.seed(SEED + n)


def steps(s: Session) -> None:
    """Run the commands that act on other characters: advance, trust, restore, freeze, log, the no-channel commands,
    pardon, snoop and deny. Each runs with no argument, a player, the NPC, the imp, a higher trust and no such name."""
    s.make_imp(IMP)
    s.seed(SEED)
    s.rngcheck()
    for who in (LOWGOD, VICTIM, BYSTANDER, DENIED):
        s.login(who)
    s.cmd(IMP, "load mob %d" % MONSTER)
    s.rngcheck()

    # advance, trust
    _section(s, 1)
    for line in (
        "advance",
        "advance victim",
        "advance victim abc",
        "advance nosuchone 5",
        "advance monster 5",
        "advance victim 0",
        "advance victim 61",
        "advance victim 5",
        "advance victim 3",
        "advance victim 3",
        "advance lowgod 55",
        "trust",
        "trust victim",
        "trust victim abc",
        "trust nosuchone 5",
        "trust victim -1",
        "trust victim 61",
        "trust victim 10",
    ):
        s.cmd(IMP, line)
    s.cmd(VICTIM, "score")  # "You are trusted at level 10." (act_info.c do_score)
    s.cmd(IMP, "trust victim 0")
    s.cmd(LOWGOD, "advance victim 10")
    s.cmd(LOWGOD, "advance victim 56")
    s.cmd(LOWGOD, "trust victim 56")
    s.cmd(VICTIM, "score")
    s.cmd(LOWGOD, "score")
    s.rngcheck()

    # restore
    _section(s, 2)
    s.cmd(IMP, "restore")
    s.cmd(IMP, "restore room")
    s.cmd(IMP, "restore all")
    s.cmd(IMP, "restore victim")
    s.cmd(IMP, "restore monster")
    s.cmd(IMP, "restore nosuchone")
    s.cmd(LOWGOD, "restore all")
    s.rngcheck()

    # freeze, log, noemote, noshout, notell, nochannels
    _section(s, 3)
    for line in ("freeze", "freeze nosuchone", "freeze monster", "freeze harnessimp", "freeze victim"):
        s.cmd(IMP, line)
    s.cmd(VICTIM, "look")
    s.cmd(VICTIM, "say I am frozen.")
    s.cmd(IMP, "freeze victim")
    s.cmd(VICTIM, "say I am thawed.")
    s.cmd(LOWGOD, "freeze harnessimp")
    # The imp watches wiznet secure while Victim is logged: interp.c
    # 438-445 sends "Log <name>: <line>" to it for each logged line.
    s.cmd(IMP, "wiznet on")
    s.cmd(IMP, "wiznet secure")
    for line in ("log", "log nosuchone", "log monster", "log victim"):
        s.cmd(IMP, line)
    s.cmd(VICTIM, "say A logged line.")
    s.cmd(IMP, "log victim")
    s.cmd(VICTIM, "say An unlogged line.")
    s.cmd(IMP, "log all")
    s.cmd(BYSTANDER, "say Everyone is logged.")
    s.cmd(IMP, "log all")
    s.cmd(BYSTANDER, "say Nobody is logged.")
    s.cmd(IMP, "wiznet off")
    for command in ("noemote", "noshout", "notell", "nochannels"):
        s.cmd(IMP, command)
        s.cmd(IMP, "%s nosuchone" % command)
        s.cmd(IMP, "%s monster" % command)
        s.cmd(IMP, "%s harnessimp" % command)
        s.cmd(LOWGOD, "%s harnessimp" % command)
        s.cmd(IMP, "%s victim" % command)
    s.cmd(VICTIM, "emote tries to emote.")
    s.cmd(VICTIM, "tell bystander Muted?")
    s.cmd(VICTIM, "gossip Muted?")
    s.cmd(VICTIM, "channels")
    for command in ("noemote", "noshout", "notell", "nochannels"):
        s.cmd(IMP, "%s victim" % command)
    s.cmd(VICTIM, "emote emotes again.")
    s.rngcheck()

    # flag plr, pardon
    _section(s, 4)
    s.cmd(IMP, "flag char victim plr killer thief")
    s.cmd(VICTIM, "who")
    for line in (
        "pardon",
        "pardon victim",
        "pardon nosuchone killer",
        "pardon monster killer",
        "pardon victim bogus",
        "pardon victim killer",
        "pardon victim killer",
        "pardon victim thief",
        "pardon victim thief",
    ):
        s.cmd(IMP, line)
    s.cmd(VICTIM, "who")
    s.rngcheck()

    # snoop, protect
    _section(s, 5)
    for line in ("snoop", "snoop nosuchone", "snoop monster", "snoop harnessimp", "snoop victim"):
        s.cmd(IMP, line)
    s.cmd(VICTIM, "look")
    s.cmd(VICTIM, "say I am being watched.")
    s.cmd(BYSTANDER, "say Hello, Victim.")
    s.cmd(LOWGOD, "snoop victim")
    s.cmd(LOWGOD, "snoop harnessimp")
    s.cmd(LOWGOD, "snoop bystander")
    s.cmd(BYSTANDER, "say Watched too.")
    s.cmd(IMP, "snoop lowgod")
    s.cmd(LOWGOD, "snoop lowgod")
    s.cmd(IMP, "snoop harnessimp")
    s.cmd(VICTIM, "say Nobody watches now.")
    s.cmd(IMP, "protect")
    s.cmd(IMP, "protect nosuchone")
    s.cmd(IMP, "protect victim")
    s.cmd(IMP, "snoop victim")
    s.cmd(IMP, "protect victim")
    s.cmd(IMP, "snoop victim")
    s.cmd(IMP, "snoop harnessimp")
    # "No snoop loops." (do_snoop 2156-2166) needs the victim to snoop
    # the snooper already, and the trust check before it then fails;
    # a trust lowered after the first snoop gets past it.
    s.cmd(IMP, "advance bystander 55")
    s.cmd(IMP, "trust lowgod 57")
    s.cmd(LOWGOD, "snoop bystander")
    s.cmd(IMP, "trust lowgod 50")
    s.cmd(BYSTANDER, "snoop lowgod")
    s.cmd(IMP, "trust lowgod 0")
    s.cmd(LOWGOD, "snoop lowgod")
    s.cmd(IMP, "advance bystander 1")
    s.rngcheck()

    # force
    _section(s, 6)
    for line in (
        "force",
        "force victim",
        "force victim delete",
        "force nosuchone look",
        "force harnessimp look",
        "force victim say Forced to say this.",
        "force monster say A forced monster.",
        "force all say Everyone says this.",
        "force players say Players say this.",
        "force gods say Gods say this.",
        "force lowgod say A forced god.",
    ):
        s.cmd(IMP, line)
    s.cmd(LOWGOD, "force harnessimp look")
    s.cmd(LOWGOD, "force victim look")
    s.cmd(LOWGOD, "force monster say Forced by a lower god.")
    s.cmd(LOWGOD, "force all look")
    s.cmd(LOWGOD, "force players look")
    # A god below IMPLEMENTOR cannot reach into a private room (Midgaard
    # 3161 with two players in it): do_snoop 2141-2146, do_force
    # 4197-4202. The imp can.
    s.cmd(IMP, "transfer victim %d" % PRIVATE)
    s.cmd(IMP, "transfer bystander %d" % PRIVATE)
    s.cmd(LOWGOD, "snoop victim")
    s.cmd(LOWGOD, "force victim look")
    s.cmd(LOWGOD, "force monster look")
    s.cmd(IMP, "force victim say The imp reaches in.")
    s.cmd(IMP, "transfer victim")
    s.cmd(IMP, "transfer bystander")
    s.rngcheck()

    # transfer, teleport
    _section(s, 7)
    for line in (
        "transfer",
        "transfer nosuchone",
        "transfer victim %d" % TEMPLE,
        "transfer victim",
        "transfer victim 99999",
        "transfer victim nosuchplace",
        "transfer monster %d" % TEMPLE,
        "at %d transfer monster" % TEMPLE,
        "transfer monster",
        "teleport bystander %d" % TEMPLE,
        "transfer all %d" % TEMPLE,
        "transfer all",
        "transfer harnessimp %d" % SCHOOL,
    ):
        s.cmd(IMP, line)
    s.rngcheck()

    # peace, and a transfer out of a fight
    _section(s, 8)
    s.cmd(IMP, "peace")
    s.cmd(VICTIM, "kill monster")
    s.cmd(IMP, "peace")
    s.wait_out(VICTIM)
    s.cmd(VICTIM, "look")
    s.cmd(IMP, "restore room")
    s.cmd(IMP, "load mob %d" % AGGRESSIVE)
    s.cmd(IMP, "peace")
    s.cmd(IMP, "stat mob aggressive")
    s.cmd(VICTIM, "kill monster")
    s.cmd(IMP, "transfer victim %d" % TEMPLE)
    s.wait_out(VICTIM)
    s.cmd(VICTIM, "look")
    s.cmd(IMP, "transfer victim")
    s.cmd(IMP, "purge aggressive")
    s.cmd(IMP, "restore room")
    s.rngcheck()

    # sla, slay
    _section(s, 9)
    for line in ("sla monster", "slay", "slay nosuchone", "slay harnessimp", "slay monster"):
        s.cmd(IMP, line)
    s.cmd(IMP, "load mob %d" % MONSTER)
    s.cmd(LOWGOD, "slay harnessimp")
    s.cmd(IMP, "slay bystander")
    s.cmd(BYSTANDER, "look")
    s.cmd(IMP, "slay lowgod")
    s.cmd(LOWGOD, "look")
    s.cmd(IMP, "restore all")
    s.rngcheck()

    # deny, disconnect
    _section(s, 10)
    for line in (
        "deny",
        "deny nosuchone",
        "deny monster",
        "deny harnessimp",
        "deny denied",
    ):
        s.cmd(IMP, line)
    s.step(2)
    s.cmd(LOWGOD, "deny harnessimp")
    for line in (
        "disconnect",
        "disconnect nosuchone",
        "disconnect 9999",
        "disconnect monster",
        "disconnect bystander",
    ):
        s.cmd(IMP, line)
    s.step(2)
    s.cmd(IMP, "look")
    # Bystander is link-dead now.
    for line in (
        "snoop bystander",
        "disconnect bystander",
        "sockets bystander",
        "force bystander say Said with no link.",
        "pecho bystander Anyone there?",
        "transfer bystander %d" % TEMPLE,
        "transfer bystander",
        "freeze bystander",
        "freeze bystander",
        "restore bystander",
    ):
        s.cmd(IMP, line)
    s.login(BYSTANDER)
    s.cmd(BYSTANDER, "look")
    s.rngcheck()
