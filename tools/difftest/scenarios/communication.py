"""Every channel and communication command, with listeners (parity wave
4, Task 12).

Players:

- the imp (Harnessimp), and Talker (a warrior) and Hearer (a mage), all in
  mud school's entrance (3700);
- Nearby (a cleric) one room north (3757): the same area (school.are), so
  a yell reaches it and a say does not;
- Farer (a thief) one room down, in Midgaard's temple (3001): another
  area, so only tells, shouts and the channels reach it.

The sections (act_comm.c is stock's source for every one):

- say, ``'``, emote, ``,`` and pmote, with a sleeping listener (act needs
  an awake reader), and player text that holds bracket and brace codes
  (the port's colour pass must leave them as typed; a gossip and a kept
  tell hold them too);
- tell and reply: across the world, to nobody, to a sleeper (the imp's
  tell still goes through: do_tell 863-867), and replies;
- deaf, quiet, afk and replay: refused tells, tells kept for an AFK
  player, a link-dead player's kept tells (do_tell 853-861), and replay;
- yell (one area) and shout (everyone; level 3, so Talker is advanced to
  level 5 first; shout sets a wait of 12 passes, which the scenario waits
  out, Global Constraints "Sweep scenarios wait out lag"), with shouts
  off, and noshout;
- the channels: gossip (and "."), auction, music, question, answer,
  quote and grats, each with a message, toggled off, a message the
  toggled player must not hear, and toggled on; nochannels; the clan
  channel, before and after ``guild`` puts two players in a clan;
  immtalk (and ":"); the ``channels`` list at each state;
- gtell (and ";") in a group, out of one, and under notell;
- pose, several times for each class, which draws number_range(0, level)
  (do_pose 1346-1361, the roll at 1355).

An AFK player's prompt is "<AFK> " (comm.c bust_a_prompt 1340-1344), not the
sentinel prompt, so its own lines go with ``s.send`` while it is AFK.

Each section reseeds (Diff Protocol step 1) and ends with an rngcheck.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Answer, Session

SEED = 1220
IMP = "Harnessimp"
TALKER = "Talker"
HEARER = "Hearer"
NEARBY = "Nearby"
FARER = "Farer"

CLASSES: dict[str, dict[str, Answer]] = {
    HEARER: {r"Select a class": "mage", r"Your choice\?": "dagger"},
    NEARBY: {r"Select a class": "cleric", r"Your choice\?": "mace"},
    FARER: {r"Select a class": "thief", r"Your choice\?": "dagger"},
}
CHANNELS = ("gossip", "auction", "music", "question", "answer", "quote", "grats")


def _section(s: Session, number: int) -> None:
    s.seed(SEED + number)


def steps(s: Session) -> None:
    """Log in the talker, hearer, nearby and far players, then run each channel and communication section
    with an rngcheck after each."""
    s.make_imp(IMP)
    s.seed(SEED)
    s.rngcheck()
    s.login(TALKER)
    for who in (HEARER, NEARBY, FARER):
        s.login(who, answers=CLASSES[who])
    s.cmd(NEARBY, "north")
    s.cmd(FARER, "down")
    s.cmd(TALKER, "channels")
    s.cmd(IMP, "channels")
    s.rngcheck()

    # say, emote, pmote
    _section(s, 1)
    s.cmd(TALKER, "say Hello there, everyone.")
    s.cmd(TALKER, "say")
    s.cmd(TALKER, "'Quick hello.")
    s.cmd(TALKER, "say [Hello] {Rred{x ]] [[x [*")
    s.cmd(TALKER, "emote waves happily.")
    s.cmd(TALKER, ",grins.")
    s.cmd(TALKER, "emote")
    s.cmd(TALKER, "pmote smiles at Hearer.")
    s.cmd(TALKER, "pmote takes Hearer's hat.")
    s.cmd(TALKER, "pmote waves to Hearers, then Hearer's friend, then hearer.")
    s.cmd(TALKER, "pmote")
    s.cmd(IMP, "say I am here too.")
    s.cmd(HEARER, "sleep")
    s.cmd(TALKER, "say Anyone awake?")
    s.cmd(TALKER, "emote taps a foot.")
    s.cmd(HEARER, "wake")
    s.rngcheck()

    # tell and reply
    _section(s, 2)
    s.cmd(TALKER, "tell hearer Hi Hearer.")
    s.cmd(HEARER, "reply Hi back.")
    s.cmd(TALKER, "tell farer You are far away.")
    s.cmd(FARER, "reply Yes I am.")
    s.cmd(TALKER, "tell hearer")
    s.cmd(TALKER, "tell")
    s.cmd(TALKER, "tell nobodyhere hi")
    s.cmd(NEARBY, "reply hi")
    s.cmd(HEARER, "sleep")
    s.cmd(TALKER, "tell hearer Wake up.")
    s.cmd(IMP, "tell hearer The imp tells a sleeper.")
    s.cmd(HEARER, "reply Zzz.")
    s.cmd(HEARER, "wake")
    s.cmd(HEARER, "tell talker Over to you.")
    s.cmd(TALKER, "reply Got it.")
    s.rngcheck()

    # deaf, quiet, afk, replay
    _section(s, 3)
    s.cmd(HEARER, "deaf")
    s.cmd(TALKER, "tell hearer Are you deaf?")
    s.cmd(HEARER, "tell talker I am deaf.")
    s.cmd(IMP, "tell hearer The imp tells the deaf.")
    s.cmd(HEARER, "channels")
    s.cmd(HEARER, "deaf")
    s.cmd(HEARER, "quiet")
    s.cmd(TALKER, "tell hearer Quiet?")
    s.cmd(HEARER, "tell talker From quiet.")
    s.cmd(TALKER, "gossip A gossip the quiet one misses.")
    s.cmd(TALKER, "say Quiet still hears says.")
    s.cmd(HEARER, "gossip From quiet.")
    s.cmd(HEARER, "channels")
    s.cmd(HEARER, "quiet")
    s.cmd(HEARER, "replay")
    s.send(HEARER, "afk")
    s.cmd(TALKER, "tell hearer Tell one while away [[x]] [H.")
    s.cmd(FARER, "tell hearer Tell two while away.")
    s.cmd(TALKER, "reply A reply while away.")
    s.cmd(IMP, "tell hearer The imp tells the away.")
    s.send(HEARER, "channels")
    s.send(HEARER, "afk")
    s.cmd(HEARER, "replay")
    s.cmd(HEARER, "replay")
    s.drop(FARER)
    s.cmd(TALKER, "tell farer Are you there?")
    s.login(FARER)
    s.cmd(FARER, "replay")
    s.rngcheck()

    # yell and shout
    _section(s, 4)
    s.cmd(TALKER, "yell Can anyone hear me?")
    s.cmd(TALKER, "yell")
    s.cmd(TALKER, "shout Too low to shout.")
    s.cmd(IMP, "advance talker 5")
    s.cmd(TALKER, "shout Hello, world!")
    s.wait_out(TALKER)
    s.cmd(FARER, "shout Too low.")
    s.cmd(IMP, "shout")
    s.cmd(TALKER, "shout Again!")
    s.wait_out(TALKER)
    s.cmd(IMP, "shout")
    s.cmd(HEARER, "quiet")
    s.cmd(TALKER, "shout Quietly missed.")
    s.wait_out(TALKER)
    s.cmd(TALKER, "yell Quietly missed too.")
    s.cmd(HEARER, "quiet")
    s.cmd(TALKER, "shout")
    s.cmd(TALKER, "channels")
    s.cmd(TALKER, "shout I shout, so I hear shouts again.")
    s.wait_out(TALKER)
    s.cmd(IMP, "noshout talker")
    s.cmd(TALKER, "shout Muted.")
    s.cmd(TALKER, "yell Muted.")
    s.cmd(TALKER, "channels")
    s.cmd(IMP, "noshout talker")
    s.rngcheck()

    # the channels
    _section(s, 5)
    for channel in CHANNELS:
        s.cmd(TALKER, "%s A %s message." % (channel, channel))
        s.cmd(HEARER, channel)
        s.cmd(TALKER, "%s Hearer misses this %s." % (channel, channel))
        s.cmd(HEARER, "channels")
        s.cmd(HEARER, channel)
        s.cmd(FARER, "%s Farer on %s." % (channel, channel))
    s.cmd(TALKER, ".A dot gossip.")
    s.cmd(TALKER, "gossip {R[Gold]{x for sale [Hit me] ]] [[x [/")
    s.cmd(IMP, "gossip The imp gossips.")
    s.cmd(IMP, "nochannels talker")
    for channel in CHANNELS:
        s.cmd(TALKER, "%s Revoked." % channel)
    s.cmd(TALKER, "channels")
    s.cmd(IMP, "nochannels talker")
    s.cmd(TALKER, "gossip Restored.")
    s.rngcheck()

    _section(s, 6)
    s.cmd(TALKER, "clan Hello, clan?")
    s.cmd(TALKER, "clan")
    s.cmd(IMP, "guild talker rom")
    s.cmd(IMP, "guild hearer rom")
    s.cmd(TALKER, "clan Hello, clan.")
    s.cmd(HEARER, "clan")
    s.cmd(TALKER, "clan Hearer misses this.")
    s.cmd(HEARER, "clan")
    s.cmd(HEARER, "clan Back on.")
    s.cmd(FARER, "clan Not in one.")
    s.cmd(IMP, "immtalk Hello, gods.")
    s.cmd(IMP, ":A colon immtalk.")
    s.cmd(IMP, "immtalk")
    s.cmd(IMP, "channels")
    s.cmd(IMP, "immtalk")
    s.cmd(TALKER, "immtalk Mortals cannot.")
    s.cmd(TALKER, ":Nor this way.")
    s.rngcheck()

    # gtell
    _section(s, 7)
    s.cmd(TALKER, "gtell Nobody to tell.")
    s.cmd(HEARER, "follow talker")
    s.cmd(TALKER, "group hearer")
    s.cmd(TALKER, "gtell Hello, group.")
    s.cmd(HEARER, ";A semicolon gtell.")
    s.cmd(TALKER, "gtell")
    s.cmd(HEARER, "sleep")
    s.cmd(TALKER, "gtell A sleeper hears a gtell.")
    s.cmd(HEARER, "wake")
    s.cmd(IMP, "notell talker")
    s.cmd(TALKER, "gtell Muted.")
    s.cmd(TALKER, "tell hearer Muted.")
    s.cmd(TALKER, "reply Muted.")
    s.cmd(TALKER, "channels")
    s.cmd(IMP, "notell talker")
    s.cmd(NEARBY, "gtell Alone.")
    s.cmd(HEARER, "follow self")
    s.rngcheck()

    # pose
    _section(s, 8)
    for who, times in ((TALKER, 8), (HEARER, 4), (NEARBY, 4), (FARER, 4), (IMP, 12)):
        for _ in range(times):
            s.cmd(who, "pose")
    s.rngcheck()
