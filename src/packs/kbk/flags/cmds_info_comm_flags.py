"""The flags of a player that KBK's talk commands read (KBK merc.h 2043).
It takes KBK's bit. A flag here that another file of the pack adds too must
have the same name and bit (flags.flag)."""

from __future__ import annotations

from rom24 import api

# act (merc.h PLR_*)
HEROIMM = api.flag(api.PlrFlag, "heroimm", 1 << 12)  # PLR_HEROIMM (M): a hero who hears the immortals
