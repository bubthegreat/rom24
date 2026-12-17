"""Talk: what one says, who hears it, and the channels (stock act_comm.c).

Each way to talk has a name, its ``channel``: "say", "tell", "reply", "yell",
"shout", "emote", "pmote", "gtell", "clan", "immtalk", and each channel of the
registry below. A command asks `words` for what comes out, sends each listener
its line with `hear`, and then tells hooks.spoke. So a pack changes talk for all
of them by its answers to speech, hears and talk_line.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, cast

from rom24 import handler_game, hooks, instance, interp, merc, registry, state_checks
from rom24.flags import CommFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from collections.abc import Callable, Iterator

    from rom24.handler_pc import Pc
    from rom24.living import Living


def words(ch: Living, text: str, channel: str) -> str | None:
    """What comes out when ``ch`` says ``text`` (hooks.speech, which is not
    asked of no words). None: nothing does, and ``ch`` has been told why."""
    return (hooks.speech(ch, text, channel) or None) if text else text


def hear(ch: Living, listener: Living, text: str, line: str, channel: str, min_pos: int = merc.POS_RESTING) -> None:
    """``listener`` hears ``ch`` say ``text``, by ``line`` ("$n says '$t'"),
    when it is another, plays, is in a position to, and hooks.hears says so."""
    if listener is ch or not listener.desc or listener.position < min_pos or not hooks.hears(ch, listener, channel):
        return
    _line(ch, listener, text, line, channel, merc.TO_VICT, min_pos)


def _line(ch: Living, other: Living, text: str, line: str, channel: str, to: int, min_pos: int) -> None:
    handler_game.act(hooks.talk_line(ch, other, line, channel), ch, text, other, to, min_pos)


def in_room(ch: Living, text: str, others: str, own: str, channel: str) -> None:
    """Those in ``ch``'s room who are awake hear ``text`` by the line
    ``others`` ("$n says '$t'"); then ``ch`` reads ``own`` ("You say '$T'")."""
    room = ch.in_room
    if room is None:
        return
    for listener in [instance.characters[number] for number in room.people]:
        hear(ch, listener, text, others, channel)
    handler_game.act(own, ch, None, text, merc.TO_CHAR)


def tell(ch: Living, victim: Living, text: str, channel: str, min_pos: int = merc.POS_RESTING) -> None:
    """The end of stock do_tell (892-895) and do_reply (964-967): ``victim``
    is told ``text``, and may reply."""
    said = words(ch, text, channel)
    if said is None:
        return
    _line(ch, victim, said, "You tell $N '$t'", channel, merc.TO_CHAR, min_pos)
    _line(ch, victim, said, "$n tells you '$t'", channel, merc.TO_VICT, merc.POS_DEAD)
    victim.reply = ch
    hooks.spoke(ch, said, channel)


def keep_tell(ch: Living, victim: Living, text: str) -> bool:
    """A tell to a player who is away waits for its `replay` (stock do_tell
    855-859, 886-889). False: no words came out (`words`, which is asked with
    the channel "kept tell"), and nothing waits."""
    said = words(ch, text, "kept tell")
    if said is None:
        return False
    buf = "%s tells you '%s'\n" % (terminal.as_typed(state_checks.PERS(ch, victim)), terminal.as_typed(said))
    # Stock: buf[0] = UPPER(buf[0]) ("Someone").
    cast("Pc", victim).buffer.add(buf[:1].upper() + buf[1:])  # Pc: the callers test is_npc()
    return True


def listeners(ch: Living) -> Iterator[tuple[Living, Living]]:
    """Everyone else who plays, in the order of stock's descriptor_list: the
    character, and who plays it (the same, but for a switched immortal)."""
    from rom24 import nanny  # it imports the handlers, so not at load time

    for d in merc.descriptor_list:
        if d.is_connected(nanny.con_playing) and d.character != ch:
            # Living: a playing descriptor holds its character; a nanny
            # CharDummy lasts only until the password.
            yield cast("Living", d.character), cast("Living", d.original or d.character)


def same_area(ch: Living, listener: Living) -> bool:
    """A channel's scope: both are in one area."""
    here, there = ch.in_room, listener.in_room
    return here is not None and there is not None and here.area == there.area


# --- the channels ----------------------------------------------------------------------


@dataclass(frozen=True)
class Channel:
    """A channel (api.channel). Who has it off, or is quiet, does not hear it."""

    name: str  # its command, and the hooks' ``channel``
    off: int  # the comm flag (flags.CommFlag) of one who has it off
    title: str  # "<title> channel is now ON."
    to_self: str  # what the speaker reads: "You gossip '$t'"
    to_others: str  # what the others read (act's format): "$n gossips '$t'"
    heard_at: int  # the least position (merc.POS_*) in which one hears it
    scope: Callable[[Living, Living], bool] | None  # of the speaker and a listener: may it hear? None: everyone
    listed: str  # its name in the list of `channels`; "": it is not there


# Each channel by its command's name, in the order that `channels` lists them.
CHANNELS: registry.Kind[str, Channel] = registry.Kind("channel", {})


def play(ch: Living, text: str, channel: Channel) -> None:
    """The command of a channel: with no text, turn it on or off; else talk on
    it. Stock act_comm.c do_auction 269-321, do_gossip, do_grats, do_quote,
    do_question, do_answer and do_music 600-655. (do_auction has no return
    after its toggle and then sends an empty auction; the port leaves that
    out, an owner's decision.)"""
    off = CommFlag(channel.off)
    if not text:
        ch.send("%s channel is now %s.\n" % (channel.title, "ON" if ch.comm & off else "OFF"))
        ch.comm ^= off
        return
    if ch.comm & CommFlag.QUIET:
        ch.send("You must turn off quiet mode first.\n")
        return
    if ch.comm & CommFlag.NOCHANNELS:
        ch.send("The gods have revoked your channel priviliges.\n")
        return
    said = words(ch, text, channel.name)
    if said is None:
        return
    ch.comm &= ~off
    ch.send(channel.to_self.replace("$t", terminal.as_typed(said)) + "\n")
    for listener, player in listeners(ch):
        if player.comm & (off | CommFlag.QUIET) or (channel.scope and not channel.scope(ch, listener)):
            continue
        hear(ch, listener, said, channel.to_others, channel.name, channel.heard_at)
    hooks.spoke(ch, said, channel.name)


def listed(ch: Living) -> list[Channel]:
    """The channels `channels` shows ``ch``: those whose command it can type."""
    found = []
    for channel in CHANNELS.table.values():
        command = interp.cmd_table.get(channel.name)
        if channel.listed and command and channel.name not in interp.hidden and command.level <= ch.trust:
            found.append(channel)
    return found
