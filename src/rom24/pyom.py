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
    """miniboa's disconnect callback: close the descriptor. One whose
    socket failed (still listed) saves a playing character first, as
    stock game_loop_unix does (comm.close_lost_socket). A failure is
    reported (Discord) and contained to this one connection; miniboa's own
    try/except in poll() stays as the last resort."""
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
