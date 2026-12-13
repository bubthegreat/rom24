"""The flags of KBK's cabals (KBK merc.h). COMM_NOCABAL is stock's COMM_NOCLAN
bit (H): KBK's cabals took the place of ROM's clans, and their channel's
switch took the clan channel's."""

from __future__ import annotations

from rom24 import api

NOCABAL = api.flag(api.CommFlag, "nocabal", api.CommFlag.NOCLAN, override=True)  # COMM_NOCABAL (H)
