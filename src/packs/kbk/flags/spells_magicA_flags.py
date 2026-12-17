"""KBK's weapon flags of a holy weapon (merc.h 1648-1650), which bless weapon
gives (magic.c 7350-7525). KBK's table of names (tables.c weapon_type2) lists
none of them, so no one sets them by hand."""

from __future__ import annotations

from rom24 import api

AVENGER = api.flag(api.WeaponFlag, "avenger", 1 << 8, settable=False)
SHADOWBANE = api.flag(api.WeaponFlag, "shadowbane", 1 << 9, settable=False)
LIGHTBRINGER = api.flag(api.WeaponFlag, "lightbringer", 1 << 10, settable=False)
