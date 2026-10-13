import os
import signal
import sys
import logging

logger = logging.getLogger(__name__)

from rom24.miniboa import TelnetServer
from rom24.settings import PORT
from rom24.comm import game_loop, init_descriptor
from rom24 import boundary
from rom24 import comm
from rom24 import merc
from rom24.hotfix import init_monitoring
import time

startup_time = time.time()


def on_signal(signum, frame):
    """Stop the game loop cleanly; game_loop posts the shutdown notice on exit."""
    comm.done = True
    comm.shutdown_reason = signal.Signals(signum).name
    if signum == signal.SIGINT:
        # A second Ctrl-C forces exit if the clean shutdown hangs.
        signal.signal(signal.SIGINT, signal.default_int_handler)


def on_disconnect(d):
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
    next comm.process_input, which closes it (close_lost_socket). The
    poll then drops the client and closes its OS socket. That is safe:
    the close drops the output anyway (outtop = 0), and it reads only the
    descriptor's own fields (the character and the snoop links).

    A descriptor already gone from the list (quit, an old session a new
    login took over, a banned site) cannot reach the input pass, so it is
    closed now. A
    failure is reported (Discord) and contained to this one connection;
    miniboa's own try/except in poll() stays as the last resort."""
    if d in merc.descriptor_list:
        return
    with boundary.guard("close_socket", ch=getattr(d, "character", None), trips=False):
        comm.close_lost_socket(d)


def pyom():
    sys.path.append(os.getcwd())
    logger.info("Logging system initialized.")
    server = TelnetServer(port=PORT)
    server.on_connect = init_descriptor
    server.on_disconnect = on_disconnect

    # TODO: Fix file monitoring
    init_monitoring()
    signal.signal(signal.SIGTERM, on_signal)
    signal.signal(signal.SIGINT, on_signal)
    logger.info("Entering Game Loop")
    game_loop(server)
    logger.critical("System halted.")


if __name__ == "__main__":
    pyom()
