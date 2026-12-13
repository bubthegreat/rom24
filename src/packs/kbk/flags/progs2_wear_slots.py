"""KBK's two places to wear things that stock has not (KBK merc.h 1951-1952
WEAR_BRAND, WEAR_STRAPPED): a tattoo or a brand, and what is strapped on the
back. The converter keeps their wear flags (tools/convert_areas.py)."""

from __future__ import annotations

from rom24 import api

# KBK merc.h 1552-1553 (flags.py names them too; the same name and bit again changes nothing).
BRAND = api.flag(api.WearFlag, "brand", 1 << 17)
STRAP = api.flag(api.WearFlag, "strap", 1 << 18)

# KBK act_obj.c 1900-1916 wear_obj (a brand says only "You wear it."), act_info.c
# 56-57 where_name, handler.c 2083-2084 apply_ac (a brand's armor counts none).
api.wear_slot("brand", BRAND, "<branded>           ", "You wear it.")
api.wear_slot("strapped", STRAP, "<strapped on back>  ", "You wear $p.", "$n wears $p.", armor=1)
