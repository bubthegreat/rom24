# Thanks to this post http://stackoverflow.com/questions/5597836/how-can-i-embedcreate-an-interactive-python-shell-in-my-python-program
# I'm setting up a small environment for testing.

"""A developer shell: boots the game and opens a Python prompt in it."""

from __future__ import annotations

import code
import logging

from rom24 import db

logger = logging.getLogger(__name__)

db.boot_db()


def send(txt: str) -> None:
    """Print text. Stands in for a character's send in the shell."""
    print(txt)


vars = globals().copy()
vars.update(locals())
shell = code.InteractiveConsole(vars)
shell.interact()
