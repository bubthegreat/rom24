"""The flags that KBK's special procedures read (KBK merc.h)."""

from __future__ import annotations

from rom24 import api

# merc.h 2061 PLR_CRIMINAL (bb, bit 27): one the law hunts. Stock's omni has
# bit 27, so it takes one past stock's.
CRIMINAL = api.flag(api.PlrFlag, "criminal", 1 << 28)
