"""The flags of a player that KBK's information and communication commands
read (KBK merc.h 2028-2094). Each takes KBK's bit. A flag here that another
file of the pack adds too must have the same name and bit (flags.flag)."""

from __future__ import annotations

from rom24 import api

# act (merc.h PLR_*)
COLOR = api.flag(api.PlrFlag, "color", 1 << 8)  # PLR_COLOR (I)
EVALUATION = api.flag(api.PlrFlag, "evaluation", 1 << 9)  # PLR_EVALUATION (J)
NO_TRANSFER = api.flag(api.PlrFlag, "no_transfer", 1 << 19)  # PLR_NO_TRANSFER (T)

# comm (merc.h COMM_*)
IMMORTAL = api.flag(api.CommFlag, "immortal", 1 << 18)  # COMM_IMMORTAL (S)
BUILDER = api.flag(api.CommFlag, "builder", 1 << 23)  # COMM_BUILDER (X)
ALL_CABALS = api.flag(api.CommFlag, "all_cabals", 1 << 26)  # COMM_ALL_CABALS (aa)
NOGLOBAL = api.flag(api.CommFlag, "noglobal", 1 << 27)  # COMM_NOGLOBAL (bb)
