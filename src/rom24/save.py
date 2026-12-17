"""Making a brand new player character when no player file exists."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from rom24 import const, handler_pc

if TYPE_CHECKING:
    from rom24.living import Descriptor

logger = logging.getLogger(__name__)


def legacy_load_char_obj(d: Descriptor, name: str) -> tuple[bool, handler_pc.Pc]:
    """The new-character branch of stock save.c load_char_obj: make a Pc of the first guild, tie it to the connection.
    Gives back (False, the character). The False says the character is new.
    """
    # New-character branch of stock save.c load_char_obj. nanny.con_get_name
    # only reaches this when handler_pc.Pc.load_stub found no modern pfile,
    # so stock's fread_char path (and the once-mirrored LEGACY_PLAYER_DIR
    # on-disk format it read) never runs here; there is no migration path
    # from it left in this port (see Wave 3 Task 4 report). Stock's new
    # character is a human (load_char_obj) of class 0, the mage (new_char
    # zeroes it); CON_GET_NEW_RACE / CON_GET_NEW_CLASS replace both.
    ch = handler_pc.Pc(name)
    ch.guild = const.first_guild()
    ch.desc = d
    d.character = ch
    ch.send = d.send  # ty: ignore[invalid-assignment] the character's output goes straight to its connection (nanny does the same); the two send methods differ only in their parameter's name
    return False, ch
