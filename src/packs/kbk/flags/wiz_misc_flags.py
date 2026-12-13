"""The flag of a player that KBK's empower command sets (KBK merc.h 2045). A
flag here that another file of the pack adds too must have the same name and
bit (flags.flag)."""

from __future__ import annotations

from rom24 import api

EMPOWERED = api.flag(api.PlrFlag, "empowered", 1 << 14)  # PLR_EMPOWERED (O)
