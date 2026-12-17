"""Immortal commands, part 4: switch and return, and talking through a
switched body (parity wave 4, Task 16).

Players, in mud school's entrance (3700):

- the imp (Harnessimp, level 60), who switches into mud school's leashed
  monster (3702, sentinel, no spec_fun);
- Lowgod, advanced to level 58: it switches too, so the imp's wiznet
  (switches) sees "$N switches into ..." (min level is the switcher's
  trust: act_wiz.c do_switch 2231-2232);
- Talker and Hearer, level-1 mortals; Farer one room down (3001,
  another area).

The paths (act_wiz.c do_switch 2178-2247 and do_return 2249-2290, and
act_comm.c):

- switch with no argument, a name nobody has, the imp itself, a player,
  a mob in use, and the monster ("2.monster": the wimpy monster, loaded
  last, is first in the room and also answers to "monster"); switch
  again while switched;
- the switched body: look, score, who, mwhere and sockets show it (or
  its player); it says, emotes and gossips; its channel toggles change
  the body's comm copy, while the channels test the player's own flags
  (act_comm.c do_gossip 365, d->original ? d->original : d->character);
- tells: from the body to a player, a player's reply to the body, and
  a tell to the body from a player in its room and from one who is not
  (an NPC hears tells only in its own room: do_tell 846-850); a tell to
  the imp's own name while it is switched waits in its buffer (the body
  left has no link: do_tell 853-861), and `replay` after `return` shows
  it;
- immtalk, yell and shout from the body;
- casts from the body (magic.c do_cast: an NPC with a link may cast, at
  an NPC's skill and mana), each seeded, waited out and rngchecked;
- return, and return again.

Each section starts with its own seed and ends with an rngcheck.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Session

SEED = 1900
IMP = "Harnessimp"
LOWGOD = "Lowgod"
TALKER = "Talker"
HEARER = "Hearer"
FARER = "Farer"
MONSTER = 3702  # school.are "the monster": AB (npc, sentinel)
WIMPY = 3703  # school.are "the wimpy monster": ABH


def _section(s: Session, n: int) -> None:
    s.seed(SEED + n)


def steps(s: Session) -> None:
    """Run switch and return, with the switched body looking, talking and using channels."""
    s.make_imp(IMP)
    s.seed(SEED)
    s.rngcheck()
    for who in (LOWGOD, TALKER, HEARER, FARER):
        s.login(who)
    s.cmd(FARER, "down")
    s.wait_out(FARER)  # act_move.c move_char: WAIT_STATE(ch, 1)
    s.cmd(IMP, "advance lowgod 58")
    s.cmd(IMP, "advance talker 5")
    s.cmd(IMP, "load mob %d" % MONSTER)
    s.cmd(IMP, "load mob %d" % WIMPY)
    s.cmd(IMP, "wiznet on")
    s.cmd(IMP, "wiznet switches")
    s.cmd(LOWGOD, "wiznet on")
    s.cmd(LOWGOD, "wiznet switches")
    s.rngcheck()

    # switch's refusals, then into the monster
    _section(s, 1)
    for line in ("return", "switch", "switch nosuchone", "switch harnessimp", "switch talker"):
        s.cmd(IMP, line)
    s.cmd(LOWGOD, "switch wimpy")
    s.cmd(IMP, "switch wimpy")
    s.cmd(IMP, "switch 2.monster")
    s.cmd(IMP, "switch talker")
    s.cmd(IMP, "look")
    s.cmd(IMP, "score")
    s.cmd(IMP, "who")
    s.cmd(IMP, "mwhere")
    s.cmd(IMP, "sockets")
    s.cmd(TALKER, "who")
    s.cmd(LOWGOD, "mwhere")
    s.cmd(LOWGOD, "sockets")
    s.rngcheck()

    # say, emote and the channels from the switched body
    _section(s, 2)
    s.cmd(IMP, "say The monster speaks.")
    s.cmd(IMP, "emote growls.")
    s.cmd(IMP, "gossip A gossiping monster.")
    s.cmd(TALKER, "gossip Hello, monster.")
    s.cmd(IMP, "gossip")
    s.cmd(TALKER, "gossip The body's flag is off now.")
    s.cmd(IMP, "channels")
    s.cmd(IMP, "gossip")
    s.cmd(IMP, "music A monster sings.")
    s.cmd(IMP, "immtalk A switched god.")
    s.cmd(LOWGOD, "immtalk Gods hear a switched god.")
    s.cmd(IMP, "yell The monster yells.")
    s.cmd(IMP, "shout The monster shouts.")
    s.wait_out(IMP)
    s.cmd(TALKER, "shout A shout to the monster.")
    s.wait_out(TALKER)
    s.rngcheck()

    # casts by the switched body: an NPC with a link casts (magic.c do_cast
    # 311: only an NPC with no link is refused), at an NPC's skill
    # (handler.c get_skill: 40 + 2 * level for a spell) and mana
    for n, line in enumerate(
        (
            "cast armor",
            "cast bless talker",
            "cast 'cure light' hearer",
            "cast 'detect invis'",
            "cast armor",
            "cast bless talker",
            "cast 'magic missile' nosuchone",
        )
    ):
        s.seed(SEED + 20 + n)
        s.cmd(IMP, line)
        s.wait_out(IMP)
        s.rngcheck()
    s.cmd(IMP, "affects")
    s.cmd(IMP, "score")
    s.cmd(TALKER, "affects")
    s.rngcheck()

    # tells to and from the body
    _section(s, 3)
    s.cmd(IMP, "tell talker The monster tells you.")
    s.cmd(TALKER, "reply A reply to the monster.")
    s.cmd(HEARER, "tell 2.monster A tell to a linked monster.")
    s.cmd(IMP, "reply The monster replies.")
    s.cmd(FARER, "tell 2.monster From far away.")
    s.cmd(FARER, "tell harnessimp Are you there?")
    s.cmd(HEARER, "tell harnessimp Where did you go?")
    s.cmd(HEARER, "tell wimpy A tell to Lowgod's body.")
    s.cmd(LOWGOD, "reply Lowgod's body replies.")
    s.cmd(IMP, "tell wimpy One body to another.")
    s.cmd(LOWGOD, "reply And back.")
    s.cmd(IMP, "replay")
    s.rngcheck()

    # return
    _section(s, 4)
    s.cmd(LOWGOD, "return")
    s.cmd(IMP, "return")
    s.cmd(IMP, "return")
    s.cmd(IMP, "replay")
    s.cmd(IMP, "look")
    s.cmd(IMP, "channels")
    s.cmd(TALKER, "gossip After the return.")
    s.cmd(HEARER, "tell 2.monster Still there?")
    s.cmd(IMP, "mwhere")
    s.rngcheck()
