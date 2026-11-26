# -*- coding: utf-8 -*- line endings: unix -*-
# ------------------------------------------------------------------------------
#   miniboa/telnet.py
#   Copyright 2009 Jim Storch
#   Licensed under the Apache License, Version 2.0 (the "License"); you may
#   not use this file except in compliance with the License. You may obtain a
#   copy of the License at http://www.apache.org/licenses/LICENSE-2.0
#   Unless required by applicable law or agreed to in writing, software
#   distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
#   WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
#   License for the specific language governing permissions and limitations
#   under the License.
# ------------------------------------------------------------------------------
# Changes made by pR0Ps.CM[at]gmail[dot]com on 18/07/2012
# -Updated for use with Python 3.x
# -Repackaged into a single file to simplify distribution
# -Other misc fixes and changes
#
# Report any bugs in this implementation to me (email above)
# ------------------------------------------------------------------------------
# Additional changes by Quixadhal on 2014.06.16
# -Re-split code into multiple files, for ease of maintenance
# -Rewrote terminal system
# ------------------------------------------------------------------------------

"""
Manage one Telnet client connected via a TCP/IP socket.
"""

from __future__ import annotations

import sys
import socket
import time
import logging
from collections import deque
from typing import TYPE_CHECKING, NoReturn, cast

logger = logging.getLogger(__name__)

from rom24.miniboa.terminal import color_convert
from rom24.miniboa.terminal import word_wrap

if TYPE_CHECKING:
    from collections.abc import Callable

    from rom24.living import Descriptor, Living
    from rom24.nanny import CharDummy

    from typing import Protocol

    # A nanny state (nanny.con_get_name ... nanny.con_playing): it runs
    # the descriptor's next input line. comm.set_connected binds one.
    type NannyState = Callable[[TelnetClient], None]

    class SendFn(Protocol):
        """TelnetClient.send's parameters (raw_send keeps that method)."""

        def __call__(self, text: str, wrap: int | None = None, terminal: str = "ansi") -> None: ...


# ---[ Telnet Notes ]-----------------------------------------------------------
# (See RFC 854 for more information)
#
# Negotiating a Local Option
# --------------------------
#
# Side A begins with:
#
#    "IAC WILL/WONT XX" Meaning "I would like to [use|not use] option XX."
#
# Side B replies with either:
#
#    "IAC DO XX" Meaning "OK, you may use option XX."
#    "IAC DONT XX" Meaning "No, you cannot use option XX."
#
#
# Negotiating a Remote Option
# ----------------------------
#
# Side A begins with:
#
#    "IAC DO/DONT XX" Meaning "I would like YOU to [use|not use] option XX."
#
# Side B replies with either:
#
#    "IAC WILL XX" Meaning "I will begin using option XX"
#    "IAC WONT XX" Meaning "I will not begin using option XX"
#
#
# The syntax is designed so that if both parties receive simultaneous requests
# for the same option, each will see the other's request as a positive
# acknowledgement of it's own.
#
# If a party receives a request to enter a mode that it is already in, the
# request should not be acknowledged.


# --[ Global Constants ]--------------------------------------------------------
UNKNOWN = -1
## Cap sockets to 500 on Windows because winsock can only process 512 at time
## Cap connections to 1000 on Linux. This counts clients, not descriptor
## numbers: asyncio.wait_fds polls past select's 1024 limit.
MAX_CONNECTIONS = 500 if sys.platform == "win32" else 1000

# Stock comm.c read_from_descriptor (1031-1098): input waits in a 1024-byte
# inbuf (4 * MAX_INPUT_LENGTH), and a read takes at most sizeof(inbuf) - 10
# bytes in all. So a client holds at most 1014 bytes of input not yet run.
INPUT_CAP = 1014
# What stock writes (write_to_descriptor) when a full inbuf gets more input.
LID_TEXT = "\n\r*** PUT A LID ON IT!!! ***\n\r"
# The most bytes one subnegotiation (IAC SB ... IAC SE) keeps.
SB_MAX = 64
# While more output than this waits for a client, the server does not read
# it. Telnet requests get replies and do not count toward INPUT_CAP, so a
# client that never reads could otherwise grow its output without end. This
# only slows its input; nothing is closed (backlog item 31).
OUTPUT_HOLD = 64 * 1024
# The most characters one send encodes. Stock writes 4096-byte blocks
# (comm.c write_to_descriptor 1530). The port's send also copies the rest
# of the queue each time, so a bigger slice means fewer copies; 64 KB still
# keeps each encode small. Encoding the whole queue on every send went
# quadratic: 16 MB to a fast reader froze the loop for 11-24 s.
SEND_SLICE = 64 * 1024

# --[ Telnet Commands ]---------------------------------------------------------
SE = chr(240)  # End of subnegotiation parameters
NOP = chr(241)  # No operation
DATMK = chr(242)  # Data stream portion of a sync.
BREAK = chr(243)  # NVT Pc BRK
IP = chr(244)  # Interrupt Process
AO = chr(245)  # Abort Output
AYT = chr(246)  # Are you there
EC = chr(247)  # Erase Pc
EL = chr(248)  # Erase Line
GA = chr(249)  # The Go Ahead Signal
SB = chr(250)  # Sub-option to follow
WILL = chr(251)  # Will; request or confirm option begin
WONT = chr(252)  # Wont; deny option request
DO = chr(253)  # Do = Request or confirm remote option
DONT = chr(254)  # Don't = Demand or confirm option halt
IAC = chr(255)  # Interpret as Command
SEND = chr(1)  # Sub-process negotiation SEND command
IS = chr(0)  # Sub-process negotiation IS command

# --[ Telnet Options ]----------------------------------------------------------
BINARY = chr(0)  # Transmit Binary
ECHO = chr(1)  # Echo characters back to sender
RECON = chr(2)  # Reconnection
SGA = chr(3)  # Suppress Go-Ahead
TTYPE = chr(24)  # Terminal Type
NAWS = chr(31)  # Negotiate About Window Size
LINEMO = chr(34)  # Line Mode


# --[ Connection Lost ]---------------------------------------------------------
class ConnectionLost(Exception):
    """
    Custom exception to signal a lost connection to the Telnet Server.
    """


# --[ Telnet Option ]-----------------------------------------------------------
class TelnetOption(object):
    """
    Simple class used to track the status of an extended Telnet option.
    """

    # UNKNOWN (-1) until negotiated, then True or False.
    local_option: int
    remote_option: int
    reply_pending: bool

    def __init__(self) -> None:
        self.local_option = UNKNOWN  # Local state of an option
        self.remote_option = UNKNOWN  # Remote state of an option
        self.reply_pending = False  # Are we expecting a reply?


# --[ Telnet Client ]-----------------------------------------------------------
class TelnetClient(object):
    """
    Represents a client connection via Telnet.

    First argument is the socket discovered by the Telnet Server.
    Second argument is the tuple (ip address, port number).
    """

    protocol: str
    active: bool
    sock: socket.socket
    fileno: int
    address: str
    port: int
    terminal_type: str
    use_ansi: bool
    columns: int
    rows: int
    send_pending: bool
    _out: deque[str]
    _out_len: int
    recv_buffer: str
    bytes_sent: int
    bytes_received: int
    input_lost: bool
    cmd_ready: bool
    command_list: list[str]
    line_ended: bool
    full_at_pass: bool
    telnet_warned: set[str]
    telnet_replies: list[str] | None
    connect_time: float
    last_input_time: float
    telnet_got_iac: bool
    telnet_got_cmd: str | None
    telnet_got_sb: bool
    telnet_opt_dict: dict[str, TelnetOption]
    telnet_echo: bool
    telnet_echo_password: bool
    telnet_sb_buffer: str
    telnet_sb_cut: bool
    # comm.write_to_buffer's overflow close (comm._overflow) and
    # comm.close_socket set these.
    overflowed: bool
    closing: bool

    # The game's descriptor fields (stock descriptor_data).
    # comm.init_descriptor sets each one on a new connection.
    # None before a name is given; nanny's CharDummy until the password
    # loads the pfile; then the character (a mob while switched).
    character: Living | CharDummy | None
    # The immortal's own character while switched into a mob.
    original: Living | None
    snoop_by: Descriptor | None
    # The paged text still waiting (stock showstr_point).
    showstr_point: str | None
    fcommand: bool
    inlast: str
    repeat: int
    # This pass's output, kept for a snooper (comm.write_to_buffer).
    snoop_text: list[str]
    host: str
    # bytes_received at the last input pass (comm.process_input).
    bytes_at_input_pass: int
    # The nanny state now bound (comm.set_connected).
    connected: Callable[[], None]
    # comm.set_connected and comm.is_connected, bound to this client.
    set_connected: Callable[[NannyState], None]
    is_connected: Callable[[NannyState], bool]
    # TelnetClient.send, kept before comm binds send to write_to_buffer.
    raw_send: SendFn
    # TelnetClient.socket_send, kept before comm binds socket_send to
    # process_output.
    miniboa_send: Callable[[], None]
    close: Callable[[], None]

    def __init__(self, sock: socket.socket, addr_tup: tuple[str, int]) -> None:
        self.protocol = "telnet"
        self.active = True  # Turns False when the connection is lost
        self.sock = sock  # The connection's socket
        self.fileno = sock.fileno()  # The socket's file descriptor
        self.address = addr_tup[0]  # The client's remote TCP/IP address
        self.port = addr_tup[1]  # The client's remote port
        self.terminal_type = "ANSI"  # set via request_terminal_type()
        self.use_ansi = True
        self.columns = 80
        self.rows = 24
        self.send_pending = False
        # The output queue (backlog Robustness 2): a deque of chunks
        # instead of one str, so an append (queue_output) costs only the
        # appended text. `self.send_buffer = ""` below goes through the
        # property setter and clears it.
        self._out = deque()
        self._out_len = 0
        self.send_buffer = ""
        self.recv_buffer = ""
        self.bytes_sent = 0
        self.bytes_received = 0
        # Set when a read raised ConnectionLost (end of file, a read error,
        # the input flood kick): the socket was readable, so stock resets
        # the character's idle timer before the read fails (comm.c 736-746).
        # A failed write leaves it unset.
        self.input_lost = False
        self.cmd_ready = False
        self.command_list = []
        self.line_ended = False  # was the last input character a line end?
        # Was the input cap full when the last input pass ended? Stock
        # checks a full inbuf at the next pass's read (comm.c 1040-1049).
        self.full_at_pass = False
        self.telnet_warned = set()  # the telnet warnings logged for this client
        self.telnet_replies = None  # replies gathered while a read is taken in
        self.connect_time = time.time()
        self.last_input_time = time.time()

        ## State variables for interpreting incoming telnet commands
        self.telnet_got_iac = False  # Are we inside an IAC sequence?
        self.telnet_got_cmd = None  # Did we get a telnet command?
        self.telnet_got_sb = False  # Are we inside a subnegotiation?
        self.telnet_opt_dict = {}  # Mapping for up to 256 TelnetOptions
        self.telnet_echo = False  # Echo input back to the client?
        self.telnet_echo_password = False  # Echo back '*' for passwords?
        self.telnet_sb_buffer = ""  # Buffer for sub-negotiations
        self.telnet_sb_cut = False  # Did this subnegotiation pass SB_MAX?
        # Wave-6 Typing 10: comm sets these two flags; they start unset.
        self.overflowed = False  # comm._overflow: output past stock's cap
        self.closing = False  # comm.close_socket has begun

    def queue_output(self, text: str) -> None:
        """Append text to the output queue. Backlog Robustness 2: this
        costs only the appended text, not the whole queue (a plain
        ``send_buffer += text`` copied everything pending, each time)."""
        if text:
            self._out.append(text)
            self._out_len += len(text)

    def queued_output(self) -> int:
        """The number of characters waiting in the output queue."""
        return self._out_len

    @property
    def send_buffer(self) -> str:
        """Read-write for the ~100 existing tests. A read joins every
        chunk into one and keeps that one chunk, so repeated reads do not
        re-join each time."""
        if len(self._out) > 1:
            joined = "".join(self._out)
            self._out.clear()
            self._out.append(joined)
        return self._out[0] if self._out else ""

    @send_buffer.setter
    def send_buffer(self, text: str) -> None:
        self._out.clear()
        self._out_len = 0
        self.queue_output(text)

    def _take_front(self, limit: int) -> str:
        """Up to `limit` characters from the front of the queue, without
        removing them (socket_send removes only what the socket took)."""
        parts, size = cast("list[str]", []), 0  # an empty list holds no non-str
        for chunk in self._out:
            if size >= limit:
                break
            parts.append(chunk[: limit - size])
            size += len(parts[-1])
        return "".join(parts)

    def _drop_front(self, count: int) -> None:
        """Remove `count` characters from the front of the queue."""
        self._out_len -= count
        while count:
            head = self._out[0]
            if len(head) <= count:
                self._out.popleft()
                count -= len(head)
            else:
                self._out[0] = head[count:]
                count = 0

    def get_command(self) -> str | None:
        """
        Get a line of text that was received from the client. The class's
        cmd_ready attribute will be true if lines are available.
        """
        cmd = None
        count = len(self.command_list)
        if count > 0:
            cmd = self.command_list.pop(0)

        ## If that was the last line, turn off lines_pending
        if count == 1:
            self.cmd_ready = False
        return cmd

    def encode_for_queue(self, text: str, wrap: int | None = None, terminal: str = "ansi") -> str:
        """The exact text send(text) queues (the line-end, wrap and colour
        conversions), without queuing it. comm.write_to_buffer measures it
        against stock's 32000-byte cap before it is queued (parity wave 6
        Task 1)."""
        text = text.replace("\n\r", "\n")  # DikuMUD got their line endings backwards
        # This is correct for TELNET, but we need to ensure that "\r\n"
        # doesn't become "\r\n\n" later.
        text = text.replace("\r\n", "\n")
        if wrap:
            text = "\n".join(word_wrap(text, wrap))  # Note self.columns is negotiated
        if terminal:
            text = color_convert(text, "pyom", terminal)  # Note self.terminal_type is negotiated
        return text.replace("\n", "\r\n")

    def send(self, text: str, wrap: int | None = None, terminal: str = "ansi") -> None:
        """
        Send raw text to the distant end.
        """
        if text and isinstance(text, str):
            self.queue_encoded(self.encode_for_queue(text, wrap, terminal))

    def queue_encoded(self, text: str) -> None:
        """Queue text that encode_for_queue has already converted, and mark
        output as due. send does both steps; comm.write_to_buffer measures
        the converted text against stock's 32000 cap first, then queues it
        here."""
        self.queue_output(text)
        self.send_pending = True

    # def send_cc(self, text):
    #    """
    #    Send text with caret codes converted to ansi.
    #    """
    #    self.send(colorize(text, self.use_ansi))

    # def send_wrapped(self, text):
    #    """
    #    Send text padded and wrapped to the user's screen width.
    #    """
    #    lines = word_wrap(text, self.columns)
    #    for line in lines:
    #        self.send_cc(line + '\n')

    def deactivate(self) -> None:
        """
        Set the client to disconnect on the next server poll.
        """
        self.active = False

    def addrport(self) -> str:
        """
        Return the client's IP address and port number as a string.
        """
        return "{}:{}".format(self.address, self.port)

    def idle(self) -> float:
        """
        Returns the number of seconds that have elasped since the client
        last sent us some input.
        """
        return time.time() - self.last_input_time

    def duration(self) -> float:
        """
        Returns the number of seconds the client has been connected.
        """
        return time.time() - self.connect_time

    def request_do_sga(self) -> None:
        """
        Request client to Suppress Go-Ahead.  See RFC 858.
        """
        self._iac_do(SGA)
        self._note_reply_pending(SGA, True)

    def request_will_echo(self) -> None:
        """
        Tell the client that we would like to echo their text.  See RFC 857.
        """
        self._iac_will(ECHO)
        self._note_reply_pending(ECHO, True)
        self.telnet_echo = True

    def request_wont_echo(self) -> None:
        """
        Tell the client that we would like to stop echoing their text.
        See RFC 857.
        """
        self._iac_wont(ECHO)
        self._note_reply_pending(ECHO, True)
        self.telnet_echo = False

    def password_mode_on(self) -> None:
        """
        Tell client we will echo (but don't) so typed passwords don't show.
        """
        self._iac_will(ECHO)
        self._note_reply_pending(ECHO, True)

    def password_mode_off(self) -> None:
        """
        Tell client we are done echoing (we lied) and show typing again.
        """
        self._iac_wont(ECHO)
        self._note_reply_pending(ECHO, True)

    def request_naws(self) -> None:
        """
        Request to Negotiate About Window Size.  See RFC 1073.
        """
        self._iac_do(NAWS)
        self._note_reply_pending(NAWS, True)

    def request_terminal_type(self) -> None:
        """
        Begins the Telnet negotiations to request the terminal type from
        the client.  See RFC 779.
        """
        self._iac_do(TTYPE)
        self._note_reply_pending(TTYPE, True)

    def socket_send(self) -> None:
        """
        Called by TelnetServer when send data is ready.
        """
        if self.queued_output():
            try:
                # convert to ansi before sending; "?" for characters cp1252
                # lacks. cp1252 is one byte a character, so `sent` counts
                # characters of the queue too. _take_front reads only the
                # slice to encode, so a queue bigger than SEND_SLICE is
                # not copied whole here either.
                chunk = bytes(self._take_front(SEND_SLICE), "cp1252", "replace")
                sent = self.sock.send(chunk)
            except socket.error as err:
                logger.error("SEND error '{}' from {}".format(err, self.addrport()))
                self.active = False
                return
            self.bytes_sent += sent
            self._drop_front(sent)
        else:
            self.send_pending = False

    def unread(self) -> int:
        """The input held but not yet run: the partial line, and each
        queued line with one byte for its line end. Stock counts the raw
        bytes in its inbuf (strlen(d->inbuf)), so a CRLF counts 2 there and
        1 here, and telnet commands count there and not here."""
        return len(self.recv_buffer) + sum(len(line) + 1 for line in self.command_list)

    def wants_input(self) -> bool:
        """Whether the server should read this client's socket now.

        Stock reads only what fits in the inbuf (read_from_descriptor
        1073-1074), so the rest of a long paste waits in the socket while
        the game runs one line a pulse (backpressure). A cap still full
        when the last input pass ended is read again: more input there
        gets the stock kick (socket_recv). Nothing is read while more than
        OUTPUT_HOLD of output waits for the client."""
        if self.queued_output() > OUTPUT_HOLD:
            return False
        return self.unread() < INPUT_CAP or self.full_at_pass

    def socket_recv(self) -> None:
        """
        Called by TelnetServer when recv data is ready.

        Stock read_from_descriptor (comm.c 1031-1098) checks the inbuf at
        each pass's read, after the last pass ran a line. If it is still
        full and more input comes, stock logs "<host> input overflow!",
        writes "*** PUT A LID ON IT!!! ***" straight to the socket and
        closes the connection (1040-1049), lagged or not. The port reads in
        miniboa's poll, several times a pulse, so it tests the cap as the
        last input pass left it (full_at_pass, set by comm.process_input):
        a paste that only refills the cap between pulses is never kicked.
        Otherwise it reads only what fits (1073-1074).

        Stock bug the port does not copy: once the inbuf is full, stock's
        read loop asks read() for 0 bytes, gets 0, and closes the socket
        as end of file, with no PUT A LID text (1073-1084). So stock drops
        a fast paste whenever byte 1014 is not a line end.
        """
        if self.full_at_pass and self.unread() >= INPUT_CAP:
            self._put_a_lid_on_it()
        room = INPUT_CAP - self.unread()
        if room <= 0:
            return  # the input waits in the socket
        try:
            # Encode recieved bytes in ansi; U+FFFD for bytes cp1252 lacks (e.g. 0x81)
            raw = self.sock.recv(room)
        except (BlockingIOError, InterruptedError):
            return  # stock 1086-1087: EWOULDBLOCK is no error; nothing yet
        except socket.error as err:
            logger.error(
                "RECIEVE socket error '{}' from {}".format(err, self.addrport())
            )
            raise ConnectionLost()

        ## Did they close the connection?
        if len(raw) == 0:
            # Suppress logging for health check probes (connections that close within 1 second)
            connection_duration = time.time() - self.connect_time
            if connection_duration > 1.0:
                logger.debug("No data recieved, client closed connection")
            raise ConnectionLost()

        self.receive(raw)

    def receive(self, raw: bytes) -> None:
        """Take bytes the client sent: the telnet commands come out, and
        the rest makes lines (_recv_byte).

        The replies to the telnet requests in one read are queued
        together, at the end (_reply). Queued one at a time, each 3-byte
        reply copied all the output already waiting, so a flood of
        requests cost time that grew with its square."""
        data = str(raw, "cp1252", "replace")

        ## Update some trackers
        self.last_input_time = time.time()
        self.bytes_received += len(data)

        ## Test for telnet commands
        self.telnet_replies = []
        try:
            for byte in data:
                self._iac_sniffer(byte)
        finally:
            replies, self.telnet_replies = self.telnet_replies, None
            if replies:
                self.send("".join(replies))

    def _reply(self, text: str) -> None:
        """Queue a telnet command for the client: with the others from
        the same read (receive), or at once."""
        if self.telnet_replies is None:
            self.send(text)
        else:
            self.telnet_replies.append(text)

    def _put_a_lid_on_it(self) -> NoReturn:
        """Stock read_from_descriptor 1040-1049 (input overflow)."""
        logger.info("%s input overflow!", getattr(self, "host", self.address))
        try:
            # Stock write_to_descriptor: straight to the socket, past the
            # output buffer, which the close drops (outtop = 0).
            self.sock.send(LID_TEXT.replace("\n\r", "\r\n").encode("cp1252"))
        except socket.error:
            pass
        raise ConnectionLost()

    def _recv_byte(self, byte: str) -> None:
        """One character of input, past the telnet commands.

        Stock read_from_buffer (comm.c 1105-1213): a line ends at "\\n"
        or "\\r", and every "\\n" and "\\r" right after it is skipped
        while the line still waits to run (1205-1206). So CR, LF, CRLF and
        LFCR each end one line, and "\\r\\n\\r\\n" sent together is one
        line end. A line end that comes after the line ran is a new, blank
        line (Return at a prompt). Telnet sends a bare CR as CR NUL (RFC
        854), so a NUL right after a line end is skipped too. Spaces are
        kept. comm.read_from_buffer keeps only printable ASCII.
        """
        if self.telnet_echo:
            self._echo_byte(byte)
        if byte == "\r" or byte == "\n":
            if self.line_ended and self.command_list:
                return
            self.command_list.append(self.recv_buffer)
            self.recv_buffer = ""
            self.cmd_ready = True
            self.line_ended = True
        elif byte == "\0" and self.line_ended:
            return
        else:
            self.line_ended = False
            self.recv_buffer += byte

    def _echo_byte(self, byte: str) -> None:
        """
        Echo a character back to the client and convert LF into CR\\LF.
        """
        if byte == "\n":
            self.queue_output("\r")
        if self.telnet_echo_password:
            self.queue_output("*")
        else:
            self.queue_output(byte)

    def _iac_sniffer(self, byte: str) -> None:
        """
        Watches incomming data for Telnet IAC sequences.
        Passes the data, if any, with the IAC commands stripped to
        _recv_byte().
        """
        ## Are we not currently in an IAC sequence coming from the client?
        if self.telnet_got_iac is False:

            if byte == IAC:
                ## Well, we are now
                self.telnet_got_iac = True
                return

            ## Are we currenty in a sub-negotion?
            elif self.telnet_got_sb is True:
                self._sb_byte(byte)
                return

            else:
                ## Just a normal NVT character
                self._recv_byte(byte)
                return

        ## Byte handling when already in an IAC sequence sent from the client
        else:

            ## Did we get sent a second IAC?
            if byte == IAC and self.telnet_got_sb is True:
                ## Must be an escaped 255 (IAC + IAC)
                self._sb_byte(byte)
                self.telnet_got_iac = False
                return

            ## Do we already have an IAC + CMD?
            elif self.telnet_got_cmd:
                ## Yes, so handle the option
                self._three_byte_cmd(byte)
                return

            ## We have IAC but no CMD
            else:

                ## Is this the middle byte of a three-byte command?
                if byte == DO:
                    self.telnet_got_cmd = DO
                    return

                elif byte == DONT:
                    self.telnet_got_cmd = DONT
                    return

                elif byte == WILL:
                    self.telnet_got_cmd = WILL
                    return

                elif byte == WONT:
                    self.telnet_got_cmd = WONT
                    return

                else:
                    ## Nope, must be a two-byte command
                    self._two_byte_cmd(byte)

    def _sb_byte(self, byte: str) -> None:
        """One byte of a subnegotiation, an escaped 255 (IAC IAC) too. It
        keeps at most SB_MAX bytes, so no client can grow it without end:
        the input cap does not count it. Past the cap the subnegotiation
        stays open and drops each byte until IAC SE, which then drops the
        whole cut-off subnegotiation (_two_byte_cmd). Ending it at the cap
        made the rest of a long one typed input (final review Minor 1)."""
        if len(self.telnet_sb_buffer) < SB_MAX:
            self.telnet_sb_buffer += byte
        else:
            self.telnet_sb_cut = True

    def _warn_once(self, key: str, message: str) -> None:
        """Log a warning about this client's telnet input once per
        connection. Otherwise a client could make a log line for every two
        bytes it sends."""
        if key in self.telnet_warned:
            return
        self.telnet_warned.add(key)
        logger.warning("%s from %s (logged once per connection)", message, self.addrport())

    def _two_byte_cmd(self, cmd: str) -> None:
        """
        Handle incoming Telnet commands that are two bytes long.
        """
        # logger.debug("Got two byte cmd '{}'".format(ord(cmd)))

        if cmd == SB:
            ## Begin capturing a sub-negotiation string
            self.telnet_got_sb = True
            self.telnet_sb_buffer = ""
            self.telnet_sb_cut = False

        elif cmd == SE:
            ## Stop capturing a sub-negotiation string
            self.telnet_got_sb = False
            if self.telnet_sb_cut:
                ## Cut at SB_MAX: its text is not whole, so drop it
                self.telnet_sb_cut = False
                self.telnet_sb_buffer = ""
            else:
                self._sb_decoder()

        elif cmd == NOP:
            pass

        elif cmd == DATMK:
            pass

        elif cmd == IP:
            pass

        elif cmd == AO:
            pass

        elif cmd == AYT:
            pass

        elif cmd == EC:
            pass

        elif cmd == EL:
            pass

        elif cmd == GA:
            pass

        else:
            self._warn_once("2 byte", "Send an invalid 2 byte command")

        self.telnet_got_iac = False
        self.telnet_got_cmd = None

    def _three_byte_cmd(self, option: str) -> None:
        """
        Handle incoming Telnet commmands that are three bytes long.
        """
        cmd = self.telnet_got_cmd
        # logger.debug("Got three byte cmd {}:{}".format(ord(cmd), ord(option)))

        ## Incoming DO's and DONT's refer to the status of this end
        if cmd == DO:
            if option == BINARY or option == SGA or option == ECHO:

                if self._check_reply_pending(option):
                    self._note_reply_pending(option, False)
                    self._note_local_option(option, True)

                elif option == ECHO:
                    ## The server echoes only when it asks to (the password
                    ## prompt's WILL ECHO echoes nothing); stock never echoes
                    ## on a client's request. Refuse it once, like any other
                    ## option, or each byte read is echoed back.
                    if self._check_local_option(ECHO) is UNKNOWN:
                        self._note_local_option(ECHO, False)
                        self._iac_wont(ECHO)

                elif (
                    self._check_local_option(option) is False
                    or self._check_local_option(option) is UNKNOWN
                ):
                    self._note_local_option(option, True)
                    self._iac_will(option)

            else:
                ## All other options = Default to refusing once
                if self._check_local_option(option) is UNKNOWN:
                    self._note_local_option(option, False)
                    self._iac_wont(option)

        elif cmd == DONT:
            if option == BINARY or option == SGA or option == ECHO:

                if self._check_reply_pending(option):
                    self._note_reply_pending(option, False)
                    self._note_local_option(option, False)

                elif (
                    self._check_local_option(option) is True
                    or self._check_local_option(option) is UNKNOWN
                ):
                    self._note_local_option(option, False)
                    self._iac_wont(option)
                    ## Just nod unless setting echo
                    if option == ECHO:
                        self.telnet_echo = False
            else:
                ## All other options = Default to ignoring
                pass

        ## Incoming WILL's and WONT's refer to the status of the client
        elif cmd == WILL:
            if option == ECHO:

                ## Nutjob client offering to echo the server...
                if self._check_remote_option(ECHO) is UNKNOWN:
                    self._note_remote_option(ECHO, False)
                    # No no, bad client!
                    self._iac_dont(ECHO)

            elif option == NAWS or option == SGA:
                if self._check_reply_pending(option):
                    self._note_reply_pending(option, False)
                    self._note_remote_option(option, True)

                elif (
                    self._check_remote_option(option) is False
                    or self._check_remote_option(option) is UNKNOWN
                ):
                    self._note_remote_option(option, True)
                    self._iac_do(option)
                    ## Client should respond with SB (for NAWS)

            elif option == TTYPE:
                if self._check_reply_pending(TTYPE):
                    self._note_reply_pending(TTYPE, False)
                    self._note_remote_option(TTYPE, True)
                    ## Tell them to send their terminal type
                    self._reply("{}{}{}{}{}{}".format(IAC, SB, TTYPE, SEND, IAC, SE))

                elif (
                    self._check_remote_option(TTYPE) is False
                    or self._check_remote_option(TTYPE) is UNKNOWN
                ):
                    self._note_remote_option(TTYPE, True)
                    self._iac_do(TTYPE)

        elif cmd == WONT:
            if option == ECHO:

                ## Client states it wont echo us -- good, they're not supposes
                ## to.
                if self._check_remote_option(ECHO) is UNKNOWN:
                    self._note_remote_option(ECHO, False)
                    self._iac_dont(ECHO)

            elif option == SGA or option == TTYPE:

                if self._check_reply_pending(option):
                    self._note_reply_pending(option, False)
                    self._note_remote_option(option, False)

                elif (
                    self._check_remote_option(option) is True
                    or self._check_remote_option(option) is UNKNOWN
                ):
                    self._note_remote_option(option, False)
                    self._iac_dont(option)

                    ## Should TTYPE be below this?

            else:
                ## All other options = Default to ignoring
                pass
        else:
            self._warn_once("3 byte", "Send an invalid 3 byte command")

        self.telnet_got_iac = False
        self.telnet_got_cmd = None

    def _sb_decoder(self) -> None:
        """
        Figures out what to do with a received sub-negotiation block.
        """
        bloc = self.telnet_sb_buffer
        if len(bloc) > 2:

            if bloc[0] == TTYPE and bloc[1] == IS:
                self.terminal_type = bloc[2:].lower()
                logger.info("Terminal type = '{}'".format(self.terminal_type))

            if bloc[0] == NAWS:
                if len(bloc) != 5:
                    self._warn_once("naws", "Bad length on NAWS SB: " + str(len(bloc)))
                else:
                    self.columns = (256 * ord(bloc[1])) + ord(bloc[2])
                    self.rows = (256 * ord(bloc[3])) + ord(bloc[4])

                logger.info("Screen is {} x {}".format(self.columns, self.rows))

        self.telnet_sb_buffer = ""

    # ---[ State Juggling for Telnet Options ]----------------------------------

    ## Sometimes verbiage is tricky.  I use 'note' rather than 'set' here
    ## because (to me) set infers something happened.

    def _check_local_option(self, option: str) -> int:
        """Test the status of local negotiated Telnet options."""
        if not option in self.telnet_opt_dict:
            self.telnet_opt_dict[option] = TelnetOption()
        return self.telnet_opt_dict[option].local_option

    def _note_local_option(self, option: str, state: bool) -> None:
        """Record the status of local negotiated Telnet options."""
        if not option in self.telnet_opt_dict:
            self.telnet_opt_dict[option] = TelnetOption()
        self.telnet_opt_dict[option].local_option = state

    def _check_remote_option(self, option: str) -> int:
        """Test the status of remote negotiated Telnet options."""
        if not option in self.telnet_opt_dict:
            self.telnet_opt_dict[option] = TelnetOption()
        return self.telnet_opt_dict[option].remote_option

    def _note_remote_option(self, option: str, state: bool) -> None:
        """Record the status of local negotiated Telnet options."""
        if not option in self.telnet_opt_dict:
            self.telnet_opt_dict[option] = TelnetOption()
        self.telnet_opt_dict[option].remote_option = state

    def _check_reply_pending(self, option: str) -> bool:
        """Test the status of requested Telnet options."""
        if not option in self.telnet_opt_dict:
            self.telnet_opt_dict[option] = TelnetOption()
        return self.telnet_opt_dict[option].reply_pending

    def _note_reply_pending(self, option: str, state: bool) -> None:
        """Record the status of requested Telnet options."""
        if not option in self.telnet_opt_dict:
            self.telnet_opt_dict[option] = TelnetOption()
        self.telnet_opt_dict[option].reply_pending = state

    # ---[ Telnet Command Shortcuts ]-------------------------------------------

    def _iac_do(self, option: str) -> None:
        """Send a Telnet IAC "DO" sequence."""
        self._reply("{}{}{}".format(IAC, DO, option))

    def _iac_dont(self, option: str) -> None:
        """Send a Telnet IAC "DONT" sequence."""
        self._reply("{}{}{}".format(IAC, DONT, option))

    def _iac_will(self, option: str) -> None:
        """Send a Telnet IAC "WILL" sequence."""
        self._reply("{}{}{}".format(IAC, WILL, option))

    def _iac_wont(self, option: str) -> None:
        """Send a Telnet IAC "WONT" sequence."""
        self._reply("{}{}{}".format(IAC, WONT, option))

    def send_ga(self) -> None:
        self.send("{}{}".format(IAC, GA))
