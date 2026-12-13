"""More flags of a player that KBK's `who` and `whois` read (KBK merc.h
2043, 2055). Each takes KBK's bit, which stock leaves free. A flag here that
another file of the pack adds too must have the same name and bit
(flags.flag)."""

from __future__ import annotations

from rom24 import api

HEROIMM = api.flag(api.PlrFlag, "heroimm", 1 << 12)  # PLR_HEROIMM (M): a hero who counts as an immortal in who
MORON = api.flag(api.PlrFlag, "moron", 1 << 21)  # PLR_MORON (V)
