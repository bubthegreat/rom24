"""The entry point: boot the game on its port and run the game loop until it halts."""

from __future__ import annotations

import logging
import os
import signal
import sys
import time
from typing import TYPE_CHECKING

from rom24 import boundary, comm, lifecycle, merc

# A stub trap: game_loop is bound here by name, but pyom() looks
# comm.boot_game up on the module when it runs. So a test that stubs the
# loop must patch pyom.game_loop (patching comm.game_loop misses this name),
# and that stub does not skip the boot: patch comm.boot_game for that.
from rom24.comm import game_loop, init_descriptor
from rom24.miniboa import TelnetServer
from rom24.packs import load_pack_code
from rom24.settings import PORT

if TYPE_CHECKING:
    from types import FrameType

    from rom24.miniboa.telnet import TelnetClient

logger = logging.getLogger(__name__)

startup_time = time.time()


def on_signal(signum: int, frame: FrameType | None) -> None:
    """Stop the game loop cleanly; game_loop posts the shutdown notice on exit."""
    comm.done = True
    comm.shutdown_reason = signal.Signals(signum).name
    if signum == signal.SIGINT:
        # A second Ctrl-C forces exit if the clean shutdown hangs.
        signal.signal(signal.SIGINT, signal.default_int_handler)


def keep_inactive(d: TelnetClient) -> bool:
    """miniboa's keep hook (TelnetServer.keep_inactive): whether a poll
    must keep an inactive client, its OS socket open, in its table.

    Stock holds a socket until close_socket closes it (comm.c 1022,
    `close(dclose->descriptor)`). A failed read closes it in the input
    pass (game_loop_unix 739-746), and close_socket takes the descriptor
    off descriptor_list in the same call. So no new connection can get
    the number of a descriptor that is still listed. miniboa polls
    several times a pulse, so a lost link waits for the input pass (see
    on_disconnect): until then the poll keeps the client and its socket
    (owner decision 2026-10-14, parity wave 6 Task 2). Once close_socket
    has run, the descriptor is no longer listed, and the next poll drops
    the client."""
    return d in merc.descriptor_list


def on_disconnect(d: TelnetClient) -> None:
    """miniboa's disconnect callback, run by a poll for a client that is
    no longer active.

    Stock closes a failed read inside the input pass, in descriptor-list
    order (comm.c game_loop_unix 731-747). The walk resets each
    descriptor's fcommand as it reaches it (733), so "$n has lost $s
    link." (close_socket 992) gets write_to_buffer's leading line break
    (1471-1476) for a listener walked before the lost link. miniboa polls
    several times a pulse; a close here, between two passes, found every
    listener's fcommand still set from the last pass (backlog Robustness
    3). So a descriptor still in merc.descriptor_list is left for the
    next comm.process_input, which closes it (close_lost_socket). With
    the keep hook (keep_inactive) the poll does not even call this for a
    listed descriptor: it keeps the client and its socket until that
    close. The check below stays for a server built without the hook.

    A descriptor already gone from the list (quit, an old session a new
    login took over, a banned site, the input pass's own close) cannot
    reach the input pass, so it is closed now; one the game closed
    already gets only close_socket again, which is safe. A failure is
    reported (Discord) and contained to this one connection; miniboa's
    own try/except in poll() stays as the last resort."""
    if d in merc.descriptor_list:
        return
    with boundary.guard("close_socket", ch=getattr(d, "character", None), trips=False):
        comm.close_lost_socket(d)


def pyom() -> None:
    """Open the telnet server, load the pack code, set the signal handlers, boot the game and run the loop.
    A failure while booting is reported to lifecycle.on_boot_failure and then raised again.
    """
    sys.path.append(os.getcwd())
    logger.info("Logging system initialized.")
    # Every step before the game loop's first pulse runs under this one
    # wrap: the game port's bind, load_pack_code (the command and spell
    # code), the signal handlers, and comm.boot_game (harness_init,
    # lockstep_open, db.boot_db, the first save, the boot notice). No
    # guard can contain a failed boot: the process still exits. Report it
    # to Discord first, once (wave-6 Task 3 fix round 1; wave-7 backlog
    # Robustness 9).
    try:
        server = TelnetServer(port=PORT)
        server.on_connect = init_descriptor
        server.on_disconnect = on_disconnect
        server.keep_inactive = keep_inactive

        load_pack_code()
        signal.signal(signal.SIGTERM, on_signal)
        signal.signal(signal.SIGINT, on_signal)
        logger.info("Entering Game Loop")
        comm.boot_game(server)
    except Exception as exc:
        lifecycle.on_boot_failure(exc)
        raise
    game_loop(server)
    logger.critical("System halted.")


if __name__ == "__main__":
    pyom()
