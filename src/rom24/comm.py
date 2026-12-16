"""The game's main loop and its connections: accepts players, reads and writes their sockets, runs the prompt, and
ports stock comm.c."""
from __future__ import annotations

import contextlib
import logging
import os
import random
import socket
import time
from types import MethodType
from typing import TYPE_CHECKING, cast

if TYPE_CHECKING:
    from collections.abc import Callable, Generator

    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.living import Living
    from rom24.miniboa.asyncio import TelnetServer
    from rom24.miniboa.telnet import NannyState, TelnetClient
    from rom24.nanny import CharDummy


from rom24 import (
    ban,
    boundary,
    db,
    game_utils,
    handler_ch,
    handler_game,
    hooks,
    instance,
    interp,
    lifecycle,
    merc,
    nanny,
    passwords,
    rng_trace,
    settings,
)
from rom24.flags import AffectFlag, CommFlag, ExitFlag, PlrFlag, WizFlag
from rom24.miniboa import terminal
from rom24.miniboa.asyncio import wait_fds
from rom24.miniboa.telnet import GA, IAC, INPUT_CAP

logger = logging.getLogger(__name__)


done = False
shutdown_reason: str | None = None

# The differential harness (parity wave 4 Task 7; tools/stock_c/README.md
# and the C side, tools/stock_c/patches/0002-harness.patch). harness_init
# and lockstep_open change these only under PYROM_HARNESS=1. Otherwise
# harness_epoch stays None and both lockstep sockets stay None, so
# tick_clock, init_descriptor and game_loop act exactly as before.
EPOCH_ENV = "PYROM_EPOCH"
LOCKSTEP_PORT_ENV = "PYROM_LOCKSTEP_PORT"
harness_epoch: int | None = None  # PYROM_EPOCH: the virtual clock is on
harness_passes = 0  # game-loop passes completed
lockstep_listen: socket.socket | None = None  # the lockstep listener, until the controller comes
lockstep_sock: socket.socket | None = None  # the lockstep controller's connection

# The characters C's isspace() is true for (the "C" locale).
_C_SPACE = " \t\n\v\f\r"

APOLOGY = "Oops — something broke. It's been reported.\n"
LOGIN_REDACTED = "<login input redacted>"
ARGS_REDACTED = "<args redacted>"


def process_input() -> None:
    """Stock comm.c game_loop_unix's input pass (727-774), once per pulse:
    for each descriptor, the timer reset, the daze and wait countdown,
    and at most one line read and run."""
    # Stock's game_loop walks descriptor_list with an explicit d_next
    # pointer so close_socket (which removes its descriptor from the list)
    # mid-pass can't skip the next one. We iterate a snapshot instead, and
    # skip any descriptor this same pass already closed or removed -
    # equivalent coverage without needing a lookahead pointer.
    for d in list(merc.descriptor_list):
        if d not in merc.descriptor_list:
            continue
        if not d.active:
            # Stock comm.c 739-746: a read that fails (end of file, a read
            # error, the input flood kick) saves a playing character, drops
            # its output and closes the socket here, in the input pass, in
            # list order. A miniboa poll since the last pass deactivated
            # the client; the polls left a listed descriptor to this pass
            # (pyom.on_disconnect; parity wave 5 Task 5), and kept the
            # client, its OS socket open, until this close (the keep
            # hook, pyom.keep_inactive; wave 6 Task 2). Close it now, so
            # the room hears "$n has lost $s link." in this pass's
            # output, and a listener walked before it gets the message on
            # a line of its own (fcommand reset, 733; write_to_buffer
            # 1471-1476), as in stock.
            with boundary.guard("close_socket", ch=getattr(d, "character", None), trips=False):
                close_lost_socket(d)
            continue
        # Stock clears fcommand for every descriptor at the start of each
        # input pass; _process_descriptor sets it again for a line read now.
        d.fcommand = False
        ready = d.cmd_ready and d.connected
        # Stock comm.c:736-738: `if (FD_ISSET(d->descriptor, &in_set)) { if
        # (d->character != NULL) d->character->timer = 0; ...` -- reset in
        # the pass new input arrives, at ANY connection state, not only
        # CON_PLAYING, and lagged or not. Only then: a line that waits out
        # a lag, or runs, is not new input. miniboa's poll read the bytes
        # before this pass; bytes_received counts them. A nanny.CharDummy
        # (password/authenticator/break-connect prompt) has no timer field
        # to reset.
        received = getattr(d, "bytes_received", 0)
        arrived = received != getattr(d, "bytes_at_input_pass", 0)
        d.bytes_at_input_pass = received
        if arrived and d.character is not None and hasattr(d.character, "timer"):
            # A CharDummy has no timer (the test above), so this is a Living.
            cast("Living", d.character).timer = 0
        # Stock comm.c game_loop_unix 750-757, for every descriptor with a
        # character (one still in the nanny too), input or not:
        # `if (d->character != NULL && d->character->daze > 0)
        # --d->character->daze;` then `if (d->character != NULL &&
        # d->character->wait > 0) { --d->character->wait; continue; }`,
        # before read_from_buffer. So WAIT_STATE(n) holds the next line,
        # unread, for n pulses, and it runs in pulse n + 1. That holds the
        # pager's input too. A nanny.CharDummy has no daze or wait.
        if d.character is not None and hasattr(d.character, "daze"):
            # A CharDummy has no daze or wait (the test above), so this is a Living.
            if cast("Living", d.character).daze > 0:
                cast("Living", d.character).daze -= 1
            if cast("Living", d.character).wait > 0:
                cast("Living", d.character).wait -= 1
                continue
        if ready:
            # An overflow in this line closes its descriptor once the line
            # is done (_overflow).
            with _hold_overflow_closes():
                _process_descriptor(d)
    # Stock checks a full inbuf at the next pass's read (comm.c 1040-1049),
    # after this pass ran a line or skipped it for lag. miniboa reads in
    # its poll, several times a pulse, so note here, once a pass, which
    # clients this pass left full: only those get the kick when more input
    # comes (TelnetClient.socket_recv).
    for d in merc.descriptor_list:
        unread = getattr(d, "unread", None)
        if unread is not None:
            d.full_at_pass = unread() >= INPUT_CAP


def _queued_output(d: TelnetClient) -> int:
    """Characters waiting in a descriptor's output queue, for a
    truthiness or length check (backlog Robustness 2). A real
    TelnetClient exposes queued_output(), an O(1) counter, so this never
    joins the queue just to check it. A test double with no socket may
    only set ``send_buffer`` by hand (never calling queue_output), so
    this falls back to that attribute's length, the same value these
    checks read before TelnetClient's queue became chunks."""
    # TelnetClient.queued_output (a bound method); a test double may have none.
    queued = cast("Callable[[], int] | None", getattr(d, "queued_output", None))
    if queued is not None:
        return queued()
    return len(getattr(d, "send_buffer", ""))


def process_output_pass(out_set: set[TelnetClient] | None = None) -> None:
    """Stock comm.c game_loop_unix's output pass (785-803): process_output
    for each descriptor that read a line this pass or has output waiting,
    if its socket is in out_set (792-793). Each one runs under its own
    guard, so one broken descriptor costs no one else their output.

    In lockstep, out_set is the poll's snapshot (TelnetServer.out_set):
    the clients whose socket could take output at the top of the pass,
    before its accept, as stock's select makes it (683-698). That is for
    lockstep fidelity only. A descriptor with no OS socket (a test double)
    cannot block, so it counts as in it. With no out_set (real time and
    direct calls), one select now stands in for it (_writable): the real-
    time poll writes output itself, so a snapshot taken before that would
    be stale.

    The due test (fcommand or output waiting) is made for each descriptor
    as the walk reaches it (789-791): an earlier descriptor's
    process_output may have just given it output (the snoop text).

    A failed write saves a playing character and closes the connection
    (795-800, close_lost_socket)."""
    # A descriptor deactivated but still listed lost its socket after the
    # input pass; the next input pass closes it (close_lost_socket).
    walk = [d for d in list(merc.descriptor_list) if d.active]
    if out_set is None:
        writable = {id(d) for d in _writable(walk)}
    else:
        writable = {
            id(d)
            for d in walk
            if not isinstance(getattr(d, "sock", None), socket.socket) or d in out_set
        }
    for d in walk:
        if not d.active or d not in merc.descriptor_list:
            continue  # an earlier descriptor's output closed this one
        if not (getattr(d, "fcommand", False) or _queued_output(d)):
            continue
        if id(d) not in writable:
            continue
        with boundary.guard("output", ch=getattr(d, "character", None), trips=False):
            d.socket_send()  # process_output (init_descriptor installs it)
        if not d.active:
            with boundary.guard("close_socket", ch=getattr(d, "character", None), trips=False):
                close_lost_socket(d)


def _writable(ds: list[TelnetClient]) -> list[TelnetClient]:
    """The descriptors in ds whose socket can take output now, in order.

    Stock selects every descriptor into out_set at the top of the pass
    and writes only to those still set (comm.c 792-793). One select with
    a zero timeout over the real sockets does the same. A full socket
    keeps its output for a later pass. A descriptor with no OS socket
    (a test double) cannot block, so it counts as writable. A closed
    socket takes nothing."""
    socks = []
    for d in ds:
        sock = getattr(d, "sock", None)
        if isinstance(sock, socket.socket) and sock.fileno() >= 0:
            socks.append(sock)
    ready = set()
    if socks:
        _, out = wait_fds([], socks, 0)
        ready = set(out)
    writable = []
    for d in ds:
        sock = getattr(d, "sock", None)
        if not isinstance(sock, socket.socket) or sock in ready:
            writable.append(d)
    return writable


def game_pulse(out_set: set[TelnetClient] | None = None) -> None:
    """One stock game-loop pass (comm.c game_loop_unix 727-803): the input
    pass, update_handler (update.pulse_once), then the output pass.

    out_set is the pass's poll snapshot (TelnetServer.out_set), which the
    output pass writes to (process_output_pass); only lockstep passes it.
    Real time passes none, so the output pass takes a fresh select.

    It reads no clock, so a caller may run it once per pulse by the wall
    clock (game_loop) or on demand. Every phase runs under its own
    boundary guard, so a failure in one still lets the pass's output go
    out. update.pulse_once guards each subsystem too."""
    from rom24 import update

    with boundary.guard("input_pass"):
        process_input()
    # An overflow in the update pass closes its descriptor when the pass
    # ends (_overflow).
    with boundary.guard("update_pass"), _hold_overflow_closes():
        update.pulse_once()
    with boundary.guard("output_pass"):
        process_output_pass(out_set)


def read_from_buffer(d: TelnetClient, line: str) -> str:
    """Stock comm.c read_from_buffer (1105-1213) for one line miniboa has
    already split off at stock's line ends, with its spaces kept
    (telnet.py _recv_byte). Returns the line to run.

    - A backspace takes back the last character; only printable ASCII is
      kept (isascii && isprint).
    - Past MAX_INPUT_LENGTH - 2 characters, "Line too long." goes straight
      to the socket (write_to_descriptor) and the rest of the line is lost.
    - The 25th repeat of a line (longer than one character, or "!") logs
      "<host> input spamming!" and tells WIZ_SPAM, then counts again.
    - "!" (or any line starting with it) is the last line again; any other
      line becomes the last line.

    Stock makes an empty line " ". The port returns "" for a line of
    nothing but spaces (con_playing turns it back into " ", and nanny
    skips leading spaces as stock nanny does), so the line as typed (or
    " ") stands in for it only in the repeat test and as the last line.

    Port stopgap (Task 18 fix round 1; wave-4 backlog item 33): at the
    name prompt and the three password prompts the line is only cut at
    MAX_INPUT_LENGTH - 2, as stock cuts it in every state; it skips the
    ASCII filter, backspace and "!", and does not become the last line.
    Stock filters it and runs "!" there too, so a password made before
    Task 18 that starts with "!" (it would become the name) or holds a
    letter outside ASCII (it would be dropped) could no longer be typed,
    and neither could a name outside ASCII that an old pfile holds
    (con_get_name lets one log in)."""
    if _at_login_prompt(d):
        if len(line) > merc.MAX_INPUT_LENGTH - 2:
            _write_to_descriptor(d, "Line too long.\n")
            line = line[: merc.MAX_INPUT_LENGTH - 2]
        return line
    incomm = []
    for c in line:
        if len(incomm) >= merc.MAX_INPUT_LENGTH - 2:
            _write_to_descriptor(d, "Line too long.\n")
            break
        if c == "\b" and incomm:
            incomm.pop()
        elif " " <= c <= "~":
            incomm.append(c)
    text = "".join(incomm) or " "

    # init_descriptor sets inlast to "", and a line becomes it (below).
    inlast = cast("str", getattr(d, "inlast", ""))
    if len(text) > 1 or text[0] == "!":
        if text[0] != "!" and text != inlast:
            d.repeat = 0
        else:
            d.repeat = getattr(d, "repeat", 0) + 1
            ch = d.character
            if d.repeat >= 25 and ch is not None and d.is_connected(nanny.con_playing):
                logger.info("%s input spamming!", d.host)
                # A playing descriptor's character is a Living (a CharDummy
                # lasts only until the password).
                handler_game.wiznet(
                    "Spam spam spam $N spam spam spam spam spam!",
                    cast("Living", ch), None, WizFlag.SPAM, 0, cast("Living", ch).trust,
                )
                handler_game.wiznet(
                    inlast if text[0] == "!" else text,
                    cast("Living", ch), None, WizFlag.SPAM, 0, cast("Living", ch).trust,
                )
                d.repeat = 0

    if text[0] == "!":
        text = inlast
    else:
        d.inlast = text
    return "" if text.strip() == "" else text


def _at_login_prompt(d: TelnetClient) -> bool:
    """True while d waits for a name or a password: the name, an old
    password, a new one, or the new one again."""
    is_connected = getattr(d, "is_connected", None)
    if is_connected is None:
        return False
    return any(
        is_connected(state)
        for state in (
            nanny.con_get_name,
            nanny.con_get_old_password,
            nanny.con_get_new_password,
            nanny.con_confirm_new_password,
        )
    )


def _write_to_descriptor(d: TelnetClient, txt: str) -> None:
    """Stock write_to_descriptor: straight out, past the output buffer (no
    leading line, no snoop)."""
    raw = getattr(d, "raw_send", None)
    (raw if raw is not None else d.send)(txt)


OUTPUT_CAP = 32000  # stock comm.c write_to_buffer 1485: outsize stops at 32000

# Above 0 while a line runs in the input pass or the update pass runs
# (_hold_overflow_closes): an overflow then closes its descriptor when that
# line or pass ends, not at the write.
_overflow_hold = 0


def write_to_buffer(d: TelnetClient, txt: str, wrap: int | None = None, terminal: str = "ansi") -> None:
    """Stock comm.c write_to_buffer (1460-1508), installed as d.send.

    The first text into an empty buffer of a descriptor that read no line
    this pass gets a line break first, so it does not run on after the
    prompt (1471-1476). The text is also kept for a snooper
    (process_output). Telnet commands (IAC ...) go out as they are: they
    are never measured and never refused.

    Stock closes the descriptor when the text would make its buffer reach
    32000 characters (1481-1489), and never adds that text. The leading
    line break is already in the buffer then, so close_socket's flush
    sends it. The port measures its whole pending queue (the unsent
    backlog and this pass's text; owner, 2026-10-14) and the text as it
    will be queued: a "\\n" is queued as "\\r\\n", 2 characters, as
    stock's "\\n\\r" counts 2. Nothing more goes to a descriptor once it
    overflows (_overflow).

    wrap and terminal are TelnetClient.send's own parameters; they go on
    to the conversion and the send unchanged."""
    if getattr(d, "overflowed", False):
        return  # stock freed it (close_socket, free_descriptor): nothing more goes to it
    if not isinstance(txt, str) or not txt or txt.startswith(IAC):
        d.raw_send(txt, wrap, terminal)
        return
    character = getattr(d, "character", None)
    if character is not None and not isinstance(character, nanny.CharDummy):
        txt = hooks.text_out(character, txt)  # stock: as it is
    lead = ""
    if not _queued_output(d):
        # Nothing is waiting, so a snooper has seen everything before this.
        d.snoop_text = []
        if not getattr(d, "fcommand", False):
            lead = "\n"
    txt = lead + txt
    # A real TelnetClient converts the text once, here; it is measured and
    # queued as the same string. A test double has no conversion.
    encode = getattr(d, "encode_for_queue", None)
    queued = encode(txt, wrap, terminal) if encode is not None else txt
    overflow = _queued_output(d) + len(queued) >= OUTPUT_CAP
    if overflow and not lead:
        _overflow(d)
        return
    if overflow:
        # Stock puts its "\n\r" into the empty buffer before the length
        # check (1471-1476, then 1481), so close_socket's flush (966-967)
        # still sends it, and a snooper sees it (1290-1296). Only the text
        # is dropped.
        txt = lead
        queued = encode(txt, wrap, terminal) if encode is not None else txt
    d.snoop_text.append(txt)
    if encode is not None:
        d.queue_encoded(queued)  # TelnetClient.send's own last step
    else:
        d.raw_send(txt, wrap, terminal)
    if overflow:
        _overflow(d)


def _overflow(d: TelnetClient) -> None:
    """Stock comm.c write_to_buffer 1485-1488: bug("Buffer overflow.
    Closing.") (1487) and close_socket(d) (1488).

    - A descriptor that close_socket is closing already (its flush writes
      the pager line, comm.c 966-967 and 1224-1225) only loses the text.
      Stock's close_socket would call itself again there.
    - While a line runs in the input pass, or the update pass runs, the
      close waits until that line or pass ends (_hold_overflow_closes).
      Stock closes at once, and then its nanny goes on with the character
      close_socket freed (CON_READ_MOTD places it in the world;
      check_reconnect's "Reconnecting." frees the character that is in
      the world), and a loop over descriptor_list follows the freed
      descriptor's next pointer into the free list (recycle.c
      free_descriptor). The port's step finishes, and the character goes
      link-dead after it, as for any dropped link.
    - Either way, nothing more is written to the descriptor."""
    if getattr(d, "closing", False):
        return
    d.overflowed = True
    logger.error("Buffer overflow. Closing.")  # stock bug(), comm.c 1487
    if not _overflow_hold:
        _overflow_close(d)


def _overflow_close(d: TelnetClient) -> None:
    """close_socket for a descriptor whose output overflowed. A failure is
    reported (Discord) and stays with this one descriptor. Then the queue
    is dropped: stock's free_descriptor frees outbuf (recycle.c 137), and
    a caller still in process_output must not write to the closed
    socket."""
    with boundary.guard("close_socket", ch=getattr(d, "character", None), trips=False):
        close_socket(d)
    _drop_output(d)


@contextlib.contextmanager
def _hold_overflow_closes() -> Generator[None, None, None]:
    """Hold overflow closes until the block ends, then close each
    descriptor that overflowed in it, in descriptor-list order. The hold
    stays on while they close: a close that fills another listener (its
    "$n has lost $s link.") holds that one for the next round, so inside
    a hold no close runs inside another. Three paths outside a hold still
    close nested, as stock does: the input pass's lost-link close
    (process_input), the output pass, and pyom.on_disconnect. Each round
    closes at least one listed descriptor, so the rounds end."""
    global _overflow_hold
    _overflow_hold += 1
    try:
        yield
    finally:
        if _overflow_hold == 1:
            try:
                while True:
                    due = [d for d in merc.descriptor_list if getattr(d, "overflowed", False)]
                    if not due:
                        break
                    for d in due:
                        _overflow_close(d)
            finally:
                _overflow_hold = 0
        else:
            _overflow_hold -= 1


def _drop_output(d: TelnetClient) -> None:
    """Stock outtop = 0: drop the output waiting. The send_buffer setter
    clears a TelnetClient's queue without reading it. Reading that
    property joins every chunk (backlog Tests 6), so this never asks
    hasattr(d, "send_buffer") of one. A test double with no queue keeps a
    plain send_buffer, if any."""
    if callable(getattr(d, "queued_output", None)) or "send_buffer" in getattr(d, "__dict__", {}):
        d.send_buffer = ""


def stop_idling(ch: Living | CharDummy | None) -> None:
    """Stock comm.c stop_idling (2315-2330): a playing character that idled
    into limbo (update.c char_update) goes back to was_in_room."""
    desc = getattr(ch, "desc", None)
    was_in_room = getattr(ch, "was_in_room", None)
    if (
        ch is None
        or desc is None
        or not desc.is_connected(nanny.con_playing)
        or was_in_room is None
    ):
        return
    # Only a Living has was_in_room: a nanny.CharDummy has none, so
    # getattr gave None for one, and the test above returned.
    living = cast("Living", ch)
    if living.in_room is None or living.in_room.vnum != merc.ROOM_VNUM_LIMBO:
        return
    living.timer = 0
    living.in_room.get(living)
    was_in_room.put(living)
    living.was_in_room = None
    handler_game.act("$n has returned from the void.", living, None, None, merc.TO_ROOM)


def _process_descriptor(d: TelnetClient) -> None:
    """Run one queued input line. A failure reaches only this descriptor."""
    head = d.command_list[0] if d.command_list else None
    queued = len(d.command_list)
    playing = d.is_connected(nanny.con_playing)
    ch = room = None
    if playing:
        try:
            # A playing descriptor (the test above) holds its character, a
            # Living (a CharDummy lasts only until the password).
            ch = cast("Living", handler_ch.CH(d))
            room = ch.in_room.vnum if ch and ch.in_room else None
            cmd = _posted_cmd(ch, head)
        except Exception:  # noqa: BLE001 - report context must never stop the command
            logger.warning("Could not gather report context for a command.", exc_info=True)
            ch = room = None
            cmd = _redacted(head)  # no character, so no alias: cannot rule out a secret
    else:
        cmd = LOGIN_REDACTED  # never post login input (passwords)
    # Stock sets d->fcommand for every line read, so this pass's output
    # pass runs process_output (and the prompt) even when the line printed
    # nothing (a blank line, or `q` at the pager). send_pending does the
    # same for a caller that flushes the way miniboa's poll does.
    d.fcommand = True
    d.send_pending = True
    paging = _paging(d)
    with boundary.guard("command", ch=ch, cmd=cmd, room=room, trips=False) as g:
        # Stock game_loop: read_from_buffer makes the line (inside the
        # guard: if it raises, the raw line is dropped below, not retried).
        if d.command_list:
            d.command_list[0] = head = read_from_buffer(d, d.command_list[0])
        # Stock comm.c game_loop (763): stop_idling(d->character) for every
        # line read, before the pager, the interpreter or the nanny.
        stop_idling(d.character)
        # Stock game_loop: while paged text is waiting, the line goes to the
        # pager (show_string), not to the interpreter or nanny.
        if paging:
            show_string(d, d.get_command())
        else:
            if not playing and d.command_list:
                # Stock nanny (comm.c 1554-1555) skips leading spaces:
                # `while (isspace(*argument)) argument++;`. (interpret
                # skips them for a playing character.)
                d.command_list[0] = d.command_list[0].lstrip(_C_SPACE)
            d.connected()
        # Running the line resets no idle timer: stock resets it only when
        # input arrives (process_input, comm.c 736-738), on d->character,
        # the controlled mob while switched.
    if g.failed:
        if paging:
            # Drop the page that broke the pager, or every later line would
            # go to show_string again, raise again and report again.
            d.showstr_point = None
        # Some states (e.g. con_read_motd) raise before they consume the line.
        # Drop it, or it would fail again on every loop iteration. The length
        # check matters: CPython shares one object per one-character string,
        # so an identical next line ("n", "n") would also pass the `is` check.
        if (
            d.command_list
            and len(d.command_list) == queued
            and d.command_list[0] is head
        ):
            d.command_list.pop(0)
            d.cmd_ready = bool(d.command_list)
        d.send(APOLOGY)


def _command_log_level(ch: Living, line: str) -> int | None:
    """The log level of the command `line` runs, resolved as interpret does:
    the character's alias for the first word, then prefix lookup in cmd_table."""
    _, word = game_utils.read_word(line)
    aliases = getattr(ch, "alias", None)
    if aliases and word in aliases:
        _, word = game_utils.read_word(aliases[word])
    cmd = interp.find_command(word, ch.trust)
    # A command's log level (cmd_type.log); None when no command matched.
    return cast("int | None", getattr(cmd, "log", None))


def _posted_cmd(ch: Living, line: str | None) -> str | None:
    """The input line as it may be posted to Discord. A LOG_NEVER command
    (password, authenticator) keeps only its first word."""
    if not line or not line.strip():
        return line
    try:
        if _command_log_level(ch, line) != merc.LOG_NEVER:
            return line
    except Exception:  # noqa: BLE001 - redaction must never break command processing
        logger.warning("Could not resolve a command for redaction; redacting it.", exc_info=True)
    return _redacted(line)


def _redacted(line: str | None) -> str:
    """First word of `line`, then ARGS_REDACTED."""
    words = (line or "").split(None, 1)
    return "%s %s" % (words[0], ARGS_REDACTED) if words else ARGS_REDACTED


def check_breaker() -> None:
    """Halt the loop if errors are arriving fast enough to mean a hot loop."""
    global done, shutdown_reason
    if boundary.breaker.tripped and not done:
        shutdown_reason = "halt: more than %d errors in %d s" % (
            boundary.HALT_ERRORS,
            boundary.HALT_WINDOW,
        )
        logger.critical("Circuit breaker tripped (%s); halting.", shutdown_reason)
        done = True


def set_connected(self: TelnetClient, state: NannyState) -> None:
    """Put the descriptor in a nanny state: its next input line goes to that state's function."""
    self.connected = MethodType(state, self)


def is_connected(self: TelnetClient, state: NannyState) -> bool:
    """True when the descriptor is in the given nanny state."""
    return self.connected == MethodType(state, self)


def process_output(self: TelnetClient) -> None:
    """Stock comm.c process_output: send the paging prompt or, for a playing descriptor, the battle prompt, the blank
    line and the player's prompt, then write out the queued text. No prompt is sent once the mud is shutting down."""
    # Stock uses TWO different characters here: ch = d->character for the
    # battle prompt and bust_a_prompt (the body actually fighting, with the
    # live desc); ch = d->original ? d->original : d->character only for
    # the surrounding comm settings (COMPACT, PROMPT, TELNET_GA). The
    # original has no desc while switched.
    body = self.character
    ch = handler_ch.CH(self)
    # Stock runs this for a descriptor with output waiting or a line read
    # this pass (d->fcommand). Test stand-ins may lack the flag.
    prompt_due = _queued_output(self) or getattr(self, "fcommand", False)
    # A broken prompt reaches only this player; their queued output still goes out.
    with boundary.guard("output", ch=ch, trips=False):
        # Stock process_output: while paged text is waiting, this line
        # replaces the battle prompt, the blank line and the prompt.
        # "[[" and "]]" are the color-code escapes for "[" and "]"; a bare
        # "[H" would turn into the cursor-home code.
        # Stock process_output (comm.c:1224, 1226): both branches are
        # guarded by `!merc_down` -- no paging prompt and no battle
        # prompt once the mud is rebooting.
        if not done and _paging(self) and prompt_due:
            self.send("[[Hit Return to continue]]\n")
        elif not done and body and self.is_connected(nanny.con_playing) and prompt_due:
            # /* battle prompt */
            # A playing descriptor's character is a Living (a CharDummy
            # lasts only until the password); so is CH below.
            if cast("Living", body).fighting:
                victim = cast("Living", body).fighting
                if victim and cast("Living", body).can_see(victim):
                    if victim.max_hit > 0:
                        # victim.hit can be negative (mortally wounded);
                        # c_div truncates toward zero like stock's `/`
                        # instead of floating-point/floor division.
                        percent = game_utils.c_div(victim.hit * 100, victim.max_hit)
                    else:
                        percent = -1
                    if percent >= 100:
                        wound = "is in excellent condition."
                    elif percent >= 90:
                        wound = "has a few scratches."
                    elif percent >= 75:
                        wound = "has some small wounds and bruises."
                    elif percent >= 50:
                        wound = "has quite a few wounds."
                    elif percent >= 30:
                        wound = "has some big nasty wounds and scratches."
                    elif percent >= 15:
                        wound = "looks pretty hurt."
                    elif percent >= 0:
                        wound = "is in awful condition."
                    else:
                        wound = "is bleeding to death."
                    # Stock comm.c: a plain ternary, not a second can_see
                    # check. The outer `body.can_see(victim)` gate already
                    # decided visibility; can_see's sneak/hide branches roll
                    # randomly, so calling it again here (via state_checks.PERS)
                    # could disagree with the gate and show "someone" even
                    # though the gate just confirmed victim is visible.
                    subject = victim.short_descr if victim.is_npc() else victim.name
                    # Stock 1262-1263 copies the name as it is; `string` can set
                    # a mob's short description, so it goes in as typed.
                    wound = "%s %s \n" % (terminal.as_typed(subject), wound)
                    # Stock buf[0] = UPPER(buf[0]): the first letter only
                    # (str.capitalize lowercased the rest).
                    wound = wound[:1].upper() + wound[1:]
                    body.send(wound)
            if not cast("Living", ch).comm & CommFlag.COMPACT:
                self.send("\n")
            if cast("Living", ch).comm & CommFlag.PROMPT:
                bust_a_prompt(cast("Living", body))
            # Stock comm.c 1277-1278: `if (IS_SET(ch->comm, COMM_TELNET_GA))
            # write_to_buffer(d, go_ahead_str, 0);` -- IAC GA after the
            # prompt, only for that flag (wave-4 backlog item 26, ruled
            # 2026-10-12). As a telnet command it goes out raw
            # (write_to_buffer), past the snoop.
            if cast("Living", ch).comm & CommFlag.TELNET_GA:
                self.send(IAC + GA)
        _snoop_output(self)
    _flush(self)


def _snoop_output(d: TelnetClient) -> None:
    """Stock comm.c 1290-1296: "Snoop-o-rama". The snooper gets the
    character's name, "> ", and all the output about to go out."""
    snooped = "".join(getattr(d, "snoop_text", []))
    d.snoop_text = []
    # One snooper for all three writes. A write that fills the snooper's
    # queue closes it (_overflow), and close_socket clears d.snoop_by
    # (comm.c 974-982); stock's next write_to_buffer(d->snoop_by) reads a
    # NULL there. The port's next writes go to the closed snooper and do
    # nothing.
    snooper = getattr(d, "snoop_by", None)
    if snooped and _queued_output(d) and snooper is not None:
        if d.character is not None:
            # Stock 1293-1294 copy the name as it is. A switched
            # immortal's character is the mob, whose name `string` can
            # set: as typed.
            snooper.send(terminal.as_typed(d.character.name))
        snooper.send("> ")
        snooper.send(snooped)


def _flush(d: TelnetClient) -> None:
    """Stock write_to_descriptor (comm.c 1514-1536): write until every
    byte is out. miniboa's socket_send makes one send() call, so repeat it
    while it makes progress. With nothing left, clear send_pending:
    miniboa clears it only when it is called with an empty buffer, and
    its next poll would then run process_output again, with fcommand
    still set from this pass, and send a second prompt."""
    while _queued_output(d):
        left = _queued_output(d)
        d.miniboa_send()
        if _queued_output(d) >= left:
            break
    if not _queued_output(d):
        d.send_pending = False


def init_descriptor(d: TelnetClient) -> None:
    """Stock comm.c init_descriptor: set up a new connection (non-blocking socket, empty fields), refuse banned sites,
    and start it at the name prompt."""
    # Stock comm.c init_descriptor 879: fcntl(desc, F_SETFL, FNDELAY).
    # A write to a client that stopped reading fails at once (miniboa's
    # socket_send then deactivates the client, as stock closes it)
    # instead of blocking the whole game.
    setblocking = getattr(getattr(d, "sock", None), "setblocking", None)
    if setblocking is not None:
        setblocking(False)
    # Harness lockstep (0002-harness.patch, comm.c init_descriptor): each
    # player socket gets TCP_NODELAY, so all output from a pass is on the
    # wire before that pass's ack (README "Lockstep protocol" 7). Like C,
    # a failed setsockopt is ignored.
    if lockstep_sock is not None and isinstance(getattr(d, "sock", None), socket.socket):
        try:
            d.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        except OSError:
            pass
    d.set_connected = MethodType(set_connected, d)
    d.is_connected = MethodType(is_connected, d)
    d.set_connected(nanny.con_get_name)
    d.host = d.address

    # These must exist before ANY early return below. TelnetServer.poll()
    # (miniboa) already added this client to server.clients before calling
    # us (on_connect), so even a client we refuse here and never add to
    # merc.descriptor_list is polled again next pass: an inactive client
    # goes to on_disconnect -> comm.close_socket, which reads
    # d.character/d.original/d.snoop_by unconditionally. TelnetClient never
    # sets them itself. Leaving them unset past a BAN_ALL refusal's
    # `return` raised AttributeError in close_socket on the very next poll,
    # and boundary.guard reported every single banned connection attempt
    # to Discord.
    d.character = None
    d.original = None
    d.snoop_by = None
    d.showstr_point = None
    d.fcommand = False
    d.inlast = ""
    d.repeat = 0
    d.snoop_text = []

    # Stock comm.c new_descriptor: a BAN_ALL site is refused before the
    # greeting is ever sent, and never joins descriptor_list.
    if ban.check_ban(d.host, ban.BAN_ALL):
        d.send("Your site has been banned from this mud.\n")
        # Flush right now: miniboa's poll() drops a deactivated client's
        # pending output instead of sending it (see close_socket), and
        # this descriptor never reaches the main loop that would normally
        # flush it. d.socket_send is still the raw TelnetClient method
        # here -- the process_output patch below hasn't run yet.
        d.socket_send()
        d.deactivate()
        # Stock new_descriptor: close(desc) at once, in the accept pass.
        _close_os_socket(d)
        return

    # Stock output goes through write_to_buffer (leading line, snoop); the
    # ban refusal above is a raw write_to_descriptor.
    d.raw_send = d.send
    d.send = MethodType(write_to_buffer, d)
    greeting = random.choice(merc.greeting_list)
    # Stock comm.c 950-953: a greeting that starts with "." is written from
    # its second character.
    text = greeting.text
    d.send(text[1:] if text.startswith(".") else text)
    d.active = True
    d.close = d.deactivate
    # Gain control over process output without messing with miniboa.
    d.miniboa_send = d.socket_send
    d.socket_send = MethodType(process_output, d)
    # Stock new_descriptor: dnew->next = descriptor_list; descriptor_list =
    # dnew. Every walk of the list (input, output, reboot's saves, who, ...)
    # goes newest first.
    merc.descriptor_list.insert(0, d)
    d.request_terminal_type()
    d.request_naws()


# Check if already playing.
def check_playing(d: TelnetClient, name: str) -> bool:
    """Stock comm.c check_playing: if another descriptor already plays this name, ask the new one whether to break that
    connection and return True. Return False when the name is free."""
    for dold in merc.descriptor_list:
        if (
            dold != d
            and dold.character
            # Stock skips a connection that has not proved the name yet.
            # The port's authenticator step is part of that proof.
            and not dold.is_connected(nanny.con_get_name)
            and not dold.is_connected(nanny.con_get_old_password)
            and not dold.is_connected(nanny.con_get_timecode)
            # Stock str_cmp: case does not matter (comm.c 2290-2300).
            and name.lower() == (dold.original.true_name if dold.original else dold.character.true_name).lower()
        ):
            d.send("That character is already playing.\n")
            d.send("Do you wish to connect anyway (Y/N)?")
            d.set_connected(nanny.con_break_connect)
            return True
    return False


# Look for link-dead player to reconnect.
def check_reconnect(d: TelnetClient, name: str, fConn: bool) -> bool:
    """Stock comm.c check_reconnect: find a link-dead character with this name. With fConn False it only copies the
    password and authenticator check; with fConn True it also reattaches the descriptor, announces the return and
    puts it in play. Returns True when it found one."""
    # Stock comm.c check_reconnect walks char_list, which is built
    # newest-first: a new character links at the head, in CON_READ_MOTD
    # (comm.c:2074-2075: `ch->next = char_list; char_list = ch;`) or in
    # create_mobile (db.c:1737-1738). instance.players is insertion-
    # ordered (oldest-first), so walk it reversed to match.
    for ch in reversed(list(instance.players.values())):
        if (
            not ch.is_npc()
            and (not fConn or not ch.desc)
            # d.character is what con_get_name made: a CharDummy, or the
            # new Pc of a name with no pfile.
            and cast("Pc | CharDummy", d.character).name.lower() == ch.true_name.lower()  # stock str_cmp (comm.c 2251-2255)
        ):
            if not fConn:
                cast("Pc | CharDummy", d.character).pwd = ch.pwd
                # The port's authenticator belongs to the password check.
                cast("Pc | CharDummy", d.character).auth = ch.auth
            else:
                if passwords.needs_upgrade(ch.pwd):
                    # The new hash con_get_old_password made.
                    ch.pwd = cast("str", cast("Pc | CharDummy", d.character).pwd)
                _free_unplaced_character(d.character)  # stock free_char
                d.character = ch
                ch.desc = d
                # Every nanny login path rebinds ch.send to the live
                # descriptor's send (nanny.py con_get_name/con_get_old_
                # password/con_get_timecode, save.py's loader). Without
                # this, a reconnect left ch.send pointing at the dead old
                # descriptor's send: "Reconnecting." and everything after
                # it went to a buffer nobody will ever flush.
                ch.send = d.send  # ty: ignore[invalid-assignment] the character's output goes straight to its connection (nanny does the same); the two send methods differ only in their parameter's name
                ch.timer = 0
                ch.send("Reconnecting. Type replay to see missed tells.\n")
                handler_game.act("$n has reconnected.", ch, None, None, merc.TO_ROOM)
                hooks.tell_reconnect(ch, d)
                d.set_connected(nanny.con_playing)
            return True
    return False


def stock_tell_reconnect(ch: Pc, d: TelnetClient) -> None:
    """Stock comm.c check_reconnect's log and wiznet (hooks.tell_reconnect)."""
    logger.info("%s@%s reconnected.", ch.name, d.host)
    handler_game.wiznet("$N groks the fullness of $S link.", ch, None, WizFlag.LINKS, 0, 0)


def stock_tell_link_lost(ch: Living, d: TelnetClient) -> None:
    """Stock comm.c close_socket's words at a lost link (hooks.tell_link_lost)."""
    handler_game.act("$n has lost $s link.", ch, None, None, merc.TO_ROOM)
    handler_game.wiznet("Net death has claimed $N.", ch, None, WizFlag.LINKS, 0, 0)


def _free_unplaced_character(ch: Living | CharDummy | None) -> None:
    """Stock free_char (recycle.c) for a descriptor's character that never
    reached CON_PLAYING. A nanny.CharDummy (or None) holds nothing to free.

    Such a character is off the char_list (nanny takes it off right after
    loading it; con_read_motd puts it on), but it still holds its instance
    id in global_instances, and so do the items it carries. If this player
    quit and is relogging in without a reboot (Task 15 fix round 1),
    `ch._environment` still points at the room they were in before:
    `ch.in_room` resolves to a real, live Room, but this character's id was
    never added to that room's `inventory` (that only happens inside
    con_read_motd, which has not run yet). Living.extract()'s
    unconditional `self.in_room.get(self)` would raise KeyError there.
    Stock's free_char never touches a room at all (an unplaced character
    was never in one, in stock either) - it only frees the carried
    objects/affects and the struct itself. Mirror that: extract every
    carried item, remove the character from its room ONLY if it is really
    a member there, then unregister it.

    Only a character that global_instances still files under its own id
    is freed. Stock free_char returns at once for a character it already
    freed (IS_VALID, recycle.c 349-350; INVALIDATE, 379). An earlier
    login's Pc whose first free raised keeps the same instance id as the
    next login's Pc, which the game now files under that id. Its second
    free must not extract the new Pc's objects, take it out of its room,
    or unregister it (wave-7 backlog Robustness 7).
    """
    if ch is None or instance.global_instances.get(getattr(ch, "instance_id", None)) is not ch:
        return
    # global_instances files a character under its own id, and a CharDummy
    # has none (the test above returned), so ch is that Living.
    for item_id in cast("Living", ch).inventory[:]:
        # A character carries only objects, and an id is never reused.
        item = cast("Items | None", instance.global_instances.get(item_id))
        if item is None:
            continue
        # Stock free_char extracts every carried object (recycle.c
        # 355-359). One whose extract raises is reported (Discord, naming
        # the object and this character) and left; the rest are still
        # freed, and so is the character (wave-7 backlog Robustness 8).
        with boundary.guard("free_char", ch=ch, entity=item, trips=False):
            item.extract()

    room = ch.in_room
    if room is not None and ch.instance_id in room.inventory:
        room.get(cast("Living", ch))

    ch.instance_destructor()


def close_lost_socket(d: TelnetClient) -> None:
    """Stock game_loop_unix's close for a connection whose socket failed:
    a read (comm.c 739-745: end of file, a read error, or the input
    overflow kick) or a write (795-800). A playing character is saved
    first (save_char_obj), and output still waiting is dropped
    (outtop = 0). Then close_socket.

    miniboa's poll keeps an inactive client whose descriptor is still
    listed, its OS socket open (pyom.keep_inactive), so a lost link
    closes here, in the input or the output pass, while its socket is
    still open. The output is dropped first (outtop = 0, comm.c 744), so
    close_socket's flush writes nothing to it. The poll hands every other
    inactive client to on_disconnect (pyom), also one that game code
    already closed. close_socket takes a descriptor off descriptor_list,
    so one already closed gets only close_socket again, which is safe."""
    try:
        if d in merc.descriptor_list:
            ch = d.character
            # A failed read (miniboa marks input_lost) means the socket was
            # readable: stock resets the idle timer first (comm.c 736-738),
            # then the read fails (739-746), so the link-dead body starts
            # its idle count from 0. A failed write (795-800) resets
            # nothing. A failed read gets here from the input pass, in
            # real time and in lockstep alike (pyom.on_disconnect).
            if getattr(d, "input_lost", False) and ch is not None and hasattr(ch, "timer"):
                cast("Living", ch).timer = 0  # a CharDummy has no timer (the test above)
            # Stock tests the state first (comm.c 742: d->connected ==
            # CON_PLAYING), then save_char_obj returns at once for an NPC
            # (save.c 111-112), so a switched immortal's drop saves
            # nothing. At the password prompts d.character is a
            # nanny.CharDummy, which has no is_npc: testing it first
            # raised AttributeError there (wave 7 Task 13).
            if ch is not None and d.is_connected(nanny.con_playing) and not cast("Living", ch).is_npc():
                # Playing, so a Living; not an NPC, so a Pc (see Living.is_npc).
                cast("Pc", ch).save(force=True)
            _drop_output(d)
    finally:
        close_socket(d)


def save_and_close_all() -> None:
    """Stock do_reboot and do_shutdown (act_wiz.c 2017-2024, 2051-2058): save
    every descriptor's character, then close every socket. A connection at the
    password prompt holds a nanny.CharDummy: its pfile is not loaded yet, so
    there is nothing to save. A save that fails stops no other."""
    from rom24 import handler_pc

    for d in merc.descriptor_list[:]:
        vch = handler_ch.CH(d)
        if isinstance(vch, handler_pc.Pc):
            with boundary.guard("save", ch=vch):
                vch.save(logout=True, force=True)
        close_socket(d)


def close_socket(d: TelnetClient) -> None:
    """Stock close_socket. Safe to call twice on the same descriptor.

    Stock frees the descriptor at the end (free_descriptor), so it is never
    closed twice. The port can't free it: miniboa's poll() calls
    on_disconnect (this function) for every inactive client, including one
    game code already closed (con_break_connect, do_disconnect, quit). So
    this clears what free_descriptor would have wiped - the character,
    original and snoop links - and a second call finds nothing left to do.

    The OS socket closes here, as stock's close() does (comm.c 1022), so
    the client sees the connection end in the same pass. Only marking the
    client inactive left the socket open until miniboa's next poll, one
    pass later (parity wave 4, Task 11).
    """
    try:
        # A write that overflows from here on only loses its text
        # (_overflow): this close is already under way.
        d.closing = True
        # Stock comm.c 966-967: `if (dclose->outtop > 0) process_output(
        # dclose, FALSE)`, so anything queued right before a disconnect
        # (deny, wizlock, quit, ...) still reaches the client: the pager
        # line (no prompt: fPrompt is FALSE), the snoop text (1290-1296),
        # then the write. Test descriptor stand-ins may have neither
        # attribute; skip the flush then.
        if _queued_output(d) and hasattr(d, "miniboa_send") and _sock_open(d):
            if not done and _paging(d):
                d.send("[[Hit Return to continue]]\n")
            _snoop_output(d)
            _flush(d)  # write_to_descriptor: until all is out, or the write fails

        if d.snoop_by is not None:
            d.snoop_by.send("Your victim has left the game.\n")
            d.snoop_by = None
        for other in merc.descriptor_list:
            if other.snoop_by is d:
                other.snoop_by = None

        ch = d.character
        if ch is not None:
            logger.info("Closing link to %s.", ch.name)
            if d.is_connected(nanny.con_playing):
                # The character stays in the world, link-dead. Clearing
                # ch.desc is what lets check_reconnect's `not ch.desc` match
                # them again later - without it, a real socket drop left
                # them unreconnectable and re-login created a second Pc (and
                # a second pet) while the first stayed in the world as a
                # ghost.
                #
                # Stock clears ch->desc after act/wiznet (hooks.tell_link_lost
                # below). The port unbinds first, so a raise in act or
                # wiznet cannot leave ch bound
                # to this dead descriptor (unlisted by the finally below):
                # check_reconnect would never match ch again, and relogin
                # would load a duplicate Pc. Nobody can see the difference:
                # act TO_ROOM never sends to ch, and wiznet skips ch.
                ch.desc = None
                # Stock send_to_char writes nothing while ch->desc is NULL.
                # Drop the binding to this descriptor's send, so Living.send
                # (a no-op) applies again; check_reconnect rebinds it.
                vars(ch).pop("send", None)
                # Stock: "cut down on wiznet spam when rebooting" -- skip
                # the link-death broadcast while merc_down (comm.done here)
                # is set, same as its `!merc_down` guard.
                if not done:
                    # Playing, so a Living (a CharDummy lasts only until the password).
                    hooks.tell_link_lost(cast("Living", ch), d)
            else:
                # Not playing yet (still in nanny): this login never
                # finished, so free the half-made character (stock
                # free_char). It is off the char list, but it still holds
                # its instance id, and so do the items it carries.
                # do_quit/do_purge already extract() before calling
                # close_socket, which clears d.character first (see
                # Living.extract), so ch is None by the time we get here for
                # those; this only fires for a genuine mid-login drop. Use
                # `original` over `character` if switched, as stock's
                # free_char(dclose->original ? ... : ...) does.
                _free_unplaced_character(d.original if d.original else ch)
            d.character = None
            d.original = None
    finally:
        # Even if a step above raised: a descriptor left listed would be a
        # ghost that check_playing still matches ("already playing").
        if d in merc.descriptor_list:
            merc.descriptor_list.remove(d)
        d.active = False
        # Stock frees the descriptor, paged text included.
        d.showstr_point = None
        # Stock comm.c 1022: close(dclose->descriptor), now, in this pass.
        # miniboa's next poll only drops the client from its table.
        _close_os_socket(d)


def _sock_open(d: TelnetClient) -> bool:
    """Whether d's OS socket is still open. A test stand-in without a real
    socket counts as open."""
    sock = getattr(d, "sock", None)
    return not isinstance(sock, socket.socket) or sock.fileno() >= 0


def _close_os_socket(d: TelnetClient) -> None:
    """Close d's OS socket (a real one only; a test stand-in is left as
    it is). The peer reads the end of the connection at once. Closing a
    socket never blocks, also when the peer reads nothing."""
    sock = getattr(d, "sock", None)
    if isinstance(sock, socket.socket):
        try:
            sock.close()
        except OSError:
            pass


def _paging(d: TelnetClient) -> bool:
    """True while d has paged text waiting (stock: d->showstr_point).
    Test descriptor stand-ins may not have the field; they never page."""
    return getattr(d, "showstr_point", None) is not None


def page_to_char(txt: str | None, ch: Living) -> None:
    """Stock page_to_char: send long text to ch one page at a time.

    The text waits on ch's descriptor (replacing any page still waiting
    there; empty text just ends the paging), and show_string sends the first
    page now. Each later input line goes to show_string too (see
    _process_descriptor): an empty line shows the next page, and anything
    else drops the rest. A character with no descriptor gets nothing, like
    send_to_char. With ch.lines == 0 (`scroll 0`) all of it goes at once.
    """
    # A character's desc is the TelnetClient it plays on (Descriptor is
    # the part of that client a character reads).
    d = cast("TelnetClient | None", ch.desc)
    if txt is None or not d:
        return
    if ch.lines == 0:
        ch.send(txt)
        return
    d.showstr_point = txt
    show_string(d, "")


def show_string(d: TelnetClient, input: str | None) -> None:
    r"""Stock show_string: the pager.

    Non-empty input drops the waiting text. Otherwise send the next
    d.character.lines lines and keep the rest; the paging ends once only
    whitespace is left. Stock keeps a head pointer only to free the buffer,
    so the port keeps just the unsent text in d.showstr_point.

    Stock text ends its lines with "\n\r" and counts each pair as one
    line. Port text ends them with "\n" alone, so each "\n" is one line.

    Port difference (wave 2 ruling, Task 18 fix round 1): every page is
    d.character.lines lines. Stock's toggle splits a full page between the
    "\n" and the "\r", so its next page starts with the "\r", counts it as
    a line and is one line short (N, N-1, N, ...). That comes from "\n\r",
    so the port keeps even pages (wave-4 backlog item 27).
    """
    _, arg = game_utils.read_word(input)
    if arg:
        d.showstr_point = None
        return

    # Only page_to_char pages, to a character's own descriptor, so the
    # character is a Living (a CharDummy never pages). show_string runs
    # only while text waits: page_to_char just set it, and
    # _process_descriptor calls it only while _paging.
    show_lines = cast("Living", d.character).lines if d.character else 0
    text = cast("str", d.showstr_point)
    end = len(text)
    if show_lines > 0:
        end = 0
        for _ in range(show_lines):
            newline = text.find("\n", end)
            if newline == -1:
                end = len(text)
                break
            end = newline + 1
    d.send(text[:end])
    rest = text[end:]
    d.showstr_point = rest if rest.strip() else None


# * Bust a prompt (player settable prompt)
# * coded by Morgenes for Aldara Mud
_PROMPT_DOORS = ("N", "E", "S", "W", "U", "D")


def _prompt_exits(ch: Living) -> str:
    """Stock "%e" (1359-1376): the open exits ch can see, as N E S W U D,
    or "none". (Stock strcat()s "none" onto buf, past what it prints, so
    stock shows nothing; the port keeps "none" -- wave-4 backlog, an owner
    decision.)"""
    room = ch.in_room
    if room is None:
        return "none"
    doors = ""
    for door, pexit in enumerate(room.exit[:6]):
        if pexit is None:
            continue
        target = pexit.to_room
        exists = target is not None and (
            getattr(target, "is_room", False) or target in instance.rooms
        )
        if (
            exists
            and (
                ch.can_see_room(target)
                or (
                    ch.is_affected(AffectFlag.INFRARED)
                    and not ch.is_affected(AffectFlag.BLIND)
                )
            )
            and not pexit.exit_info & ExitFlag.CLOSED
        ):
            doors += _PROMPT_DOORS[door]
    return doors or "none"


def prompt_code(ch: Living, code: str) -> str:
    """The text for one "%" code (stock bust_a_prompt's switch)."""
    if code == "e":
        return _prompt_exits(ch)
    if code == "c":
        return "\n"
    if code and code in "hHmMvVx":
        value = {
            "h": ch.hit,
            "H": ch.max_hit,
            "m": ch.mana,
            "M": ch.max_mana,
            "v": ch.move,
            "V": ch.max_move,
            "x": ch.exp,
        }[code]
        return "%d" % value
    if code == "X":
        if ch.is_npc():
            return "0"
        # Not an NPC, so a Pc (see Living.is_npc).
        return "%d" % (hooks.exp_for_level(cast("Pc", ch), ch.level + 1) - ch.exp)
    if code == "g":
        return "%d" % ch.gold
    if code == "s":
        return "%d" % ch.silver
    if code == "a":
        if ch.level > 9:
            return "%d" % ch.alignment
        return "good" if ch.is_good() else "evil" if ch.is_evil() else "neutral"
    if code == "r":
        if ch.in_room is None:
            return " "
        if (not ch.is_npc() and ch.act & PlrFlag.HOLYLIGHT) or (
            not ch.is_affected(AffectFlag.BLIND) and not ch.in_room.is_dark()
        ):
            return ch.in_room.name
        return "darkness"
    if code == "R":
        if ch.is_immortal() and ch.in_room is not None:
            return "%d" % ch.in_room.vnum
        return " "
    if code == "z":
        if ch.is_immortal() and ch.in_room is not None:
            # A room's area is a str: Room.__init__ starts it at "", and
            # the loader sets its area's name.
            return instance.area_templates[cast("str", ch.in_room.area)].name
        return " "
    if code == "%":
        return "%"
    return " "


def bust_a_prompt(ch: Living) -> None:
    """Stock comm.c bust_a_prompt (1317-1453): one pass over the prompt,
    each "%" code replaced as it is met ("%%" is "%", an unknown code is
    " "). A "%" at the very end is an unknown code; stock then reads past
    the string's end, and the port stops.

    Every stock CHAR_DATA has a prompt and a prefix (a mob's are empty);
    the port's Npc has neither unless do_switch copied the prompt.

    The prompt's own text and the prefix are what the player typed; stock
    copies them as they are (1350, 1335, 1450-1451), so they go out as
    typed (terminal.as_typed). The "%" codes give port text."""
    pstr = getattr(ch, "prompt", None)
    prefix = terminal.as_typed(getattr(ch, "prefix", None) or "")
    if not pstr:
        ch.send("<%dhp %dm %dmv> %s" % (ch.hit, ch.mana, ch.move, prefix))
        return
    if ch.comm & CommFlag.AFK:
        ch.send("<AFK> ")
        return
    out = []
    i = 0
    while i < len(pstr):
        if pstr[i] != "%":
            out.append(terminal.as_typed(pstr[i]))
            i += 1
            continue
        code = pstr[i + 1] if i + 1 < len(pstr) else ""
        out.append(hooks.prompt_code(ch, code))
        i += 2
    ch.send("".join(out))
    if prefix:
        ch.send(prefix)


def tick_clock() -> int:
    """Refresh merc.current_time from the wall clock.

    Stock stamps `current_time` from gettimeofday() on every game-loop pass
    (comm.c game_loop_unix: `gettimeofday(&last_time, NULL); current_time =
    (time_t) last_time.tv_sec;`). It is its own function: the loop calls
    it once per iteration, comm.boot_game once before db.boot_db, and
    tests call it (or set merc.current_time directly) without running the
    loop.

    Under the harness's virtual clock (PYROM_EPOCH) it is instead
    `epoch + passes / PULSE_PER_SECOND`, where passes counts completed
    passes, as the harness patch sets it (README "Virtual clock").
    """
    if harness_epoch is not None:
        merc.current_time = harness_epoch + harness_passes // merc.PULSE_PER_SECOND
    else:
        merc.current_time = int(time.time())
    return merc.current_time


def harness_init() -> None:
    """The harness patch's harness_init (comm.c, run from main before
    boot_db, only when ROM_HARNESS is set). Under PYROM_HARNESS=1, a
    non-empty PYROM_EPOCH turns on the virtual clock (C atol). The
    rngseed and rngstat commands register themselves at load
    (do_rngseed.py, do_rngstat.py); PYROM_RNG_SEED is read at boot
    (db.init_mm).

    A non-empty PYROM_RNG_TRACE opens the RNG draw trace there
    (rom24.rng_trace; tools/stock_c 0003-rngtrace.patch opens ROM_RNGTRACE
    in init_mm). It runs before boot_db, so the trace holds every draw from
    the seed on."""
    global harness_epoch, harness_passes
    harness_epoch = None
    harness_passes = 0
    if not settings.harness_on():
        return
    epoch = os.environ.get(EPOCH_ENV, "")
    if epoch:
        harness_epoch = game_utils.atoi(epoch)
    trace_path = os.environ.get(rng_trace.ENV)
    if trace_path:
        rng_trace.open_trace(trace_path)
    logger.info("Harness: PYROM_HARNESS is set.")


def lockstep_open() -> None:
    """The harness patch's init_lockstep_socket: under PYROM_HARNESS=1 with
    PYROM_LOCKSTEP_PORT set, listen on 127.0.0.1:<port>. comm.boot_game
    opens it before boot_db, as C does, so a controller can connect at once."""
    global lockstep_listen
    port = os.environ.get(LOCKSTEP_PORT_ENV)
    if not settings.harness_on() or port is None:
        return
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind(("127.0.0.1", game_utils.atoi(port)))
    sock.listen(1)
    lockstep_listen = sock


def _lockstep_ready(sock: socket.socket) -> bool:
    """Wait until sock can be read. False if the game is shutting down
    first (a signal sets done), so SIGTERM still stops a waiting server."""
    while not done:
        ready, _ = wait_fds([sock], [], 0.25)
        if ready:
            return True
    return False


def lockstep_accept() -> None:
    """The harness patch's lockstep_accept: after boot, before the first
    pass, accept exactly one controller (README "Lockstep protocol" 2),
    then close the listener."""
    global lockstep_listen, lockstep_sock
    logger.info("Lockstep: waiting for the controller.")
    listener, lockstep_listen = lockstep_listen, None
    # game_loop calls this only while the listener is open. Using a None
    # listener raised this same error.
    if listener is None:
        raise AttributeError("lockstep_accept: no listener")
    try:
        if not _lockstep_ready(listener):
            return
        conn, _ = listener.accept()
    finally:
        listener.close()
    conn.setblocking(True)
    conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    lockstep_sock = conn
    logger.info("Lockstep: controller connected.")


def lockstep_wait() -> bytes | None:
    """The harness patch's lockstep_wait: block until the next control
    byte (README "Lockstep protocol" 3). None when the controller is gone
    (or the game is shutting down); the socket is closed then."""
    global lockstep_sock
    # lockstep_step runs only while the controller socket is open. Using a
    # None socket raised this same error.
    if lockstep_sock is None:
        raise AttributeError("lockstep_wait: no controller socket")
    byte = b""
    try:
        if _lockstep_ready(lockstep_sock):
            byte = lockstep_sock.recv(1)
    except OSError:
        byte = b""
    if byte:
        return byte
    if not done:
        logger.info("Lockstep: controller closed; shutting down.")
    lockstep_sock.close()
    lockstep_sock = None
    return None


def lockstep_ack(byte: bytes) -> None:
    """The harness patch's lockstep_ack: after the output pass, write back
    the byte that ran it (README "Lockstep protocol" 4). A controller that
    is gone is found by the next lockstep_wait."""
    # Only lockstep_wait clears the socket, and it just returned a byte.
    if lockstep_sock is None:
        raise AttributeError("lockstep_ack: no controller socket")
    try:
        lockstep_sock.sendall(byte)
    except OSError:
        pass


def boot_game(server: TelnetServer) -> None:
    """Everything stock main() does between opening the game port and the
    game loop (comm.c 416-420: init_socket, boot_db, game_loop_unix):
    boot the world, then (harness only) take the lockstep controller.
    pyom.pyom() runs it under its one boot-failure wrap
    (lifecycle.on_boot_failure; wave-7 backlog Robustness 9), with the
    game port's bind and the rest of the setup. So a failure here is
    reported once, by that wrap."""
    from rom24.pyom import startup_time

    # Stock main() stamps current_time before boot_db (comm.c: gettimeofday,
    # current_time = now_time.tv_sec, then boot_db). Boot reads the clock:
    # load_notes prunes expired notes against it, and the boot time and
    # weather come from it. The harness patch's main() runs harness_init
    # first (the virtual clock), and opens the lockstep listener right
    # after the game port, before boot_db.
    harness_init()
    tick_clock()
    # Stock main(): strcpy(str_boot_time, ctime(&current_time)), after the
    # harness patch's harness_init, so `time` shows the virtual epoch
    # under the harness clock (act_info.c 1706-1709).
    merc.boot_time = merc.current_time
    lockstep_open()
    db.boot_db()

    boot_time = time.time()

    logger.info("Pyom database booted in %.3f seconds", (boot_time - startup_time))
    logger.info("Saving instances")
    instance.save()
    logger.info("Beginning server polling.")
    logger.info("Pyom is ready to rock on port %d", server.port)

    lifecycle.on_boot(
        lifecycle.marker_path(),
        port=server.port,
        area_count=len(instance.area_templates),
        boot_seconds=boot_time - startup_time,
    )

    # Harness lockstep: accept the one controller before the first pass.
    if lockstep_listen is not None:
        lockstep_accept()


def game_loop(server: TelnetServer) -> None:
    """Stock comm.c game_loop_unix: poll the sockets and run one game pulse each time a pulse is due, until the game is
    told to stop. Then run the shutdown steps."""
    from rom24 import update

    global done, shutdown_reason

    while not done:
        if lockstep_sock is not None:
            if not lockstep_step(server):
                break
            continue
        with boundary.guard("game_loop"):
            tick_clock()
            now = update.get_precise_time()
            if update.previous_pulse == -1:
                update.previous_pulse = now - 1
            due = update.previous_pulse + merc.MILLISECONDS_PER_PULSE
            # Stock comm.c 807-845: sleep until last_time + 1/PULSE_PER_SECOND.
            # The port sleeps in miniboa's select (poll reads server.timeout),
            # so the sockets stay responsive: poll accepts connections, queues
            # input lines and sends output a pass left waiting. Input
            # arriving wakes it early; the loop then sleeps again.
            server.timeout = max(0, due - now) / 1000.0
            server.poll()
            now = update.get_precise_time()
            if now >= due:
                # Stock comm.c 847: gettimeofday(&last_time) after the sleep.
                # The next pass is due one pulse after this one starts; a
                # late pass is not made up (missed pulses are dropped).
                update.previous_pulse = now
                # No snapshot: this poll wrote output itself, so its
                # out_set could be stale. The output pass takes a fresh
                # select (only lockstep uses the snapshot).
                game_pulse()
                _count_pass()
        check_breaker()

    lifecycle.on_shutdown(lifecycle.marker_path(), shutdown_reason or "game loop exited")


def _count_pass() -> None:
    """A pass is complete: the virtual clock counts it (the harness
    patch's harness_passes++ at the end of each pass)."""
    global harness_passes
    harness_passes += 1


def lockstep_step(server: TelnetServer) -> bool:
    """One lockstep pass for one control byte (README "Lockstep protocol"
    3-6): wait for the byte, stamp the clock, poll every socket with no
    sleep (accept one connection, read input), run game_pulse (input,
    update, output: process_output writes each socket's output to the
    end, and TCP_NODELAY sends it at once), then ack with the same byte.
    No pass runs without a byte. The poll sends nothing in lockstep
    (poll_sends off): stock writes only in the output pass. So the poll's
    snapshot (out_set) stays true, and the output pass writes only to the
    sockets in it, as stock's out_set (comm.c 683-698, 788-793). False when
    the controller has closed: the game then shuts down, and the server
    exits with status 0."""
    global done, shutdown_reason
    byte = lockstep_wait()
    if byte is None:
        if not done:
            done = True
            shutdown_reason = "lockstep controller closed"
        return False
    with boundary.guard("game_loop"):
        tick_clock()
        server.timeout = 0
        server.poll_sends = False
        server.poll()
        game_pulse(getattr(server, "out_set", None))
    _count_pass()
    lockstep_ack(byte)
    check_breaker()
    return True
