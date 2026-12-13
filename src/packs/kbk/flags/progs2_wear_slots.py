"""KBK's three places to wear things that stock has not (KBK merc.h 1950-1952
WEAR_DUAL_WIELD, WEAR_BRAND, WEAR_STRAPPED): the second weapon, a tattoo or a
brand, and what is strapped on the back. The converter keeps the wear flags
of the last two (tools/convert_areas.py). Only `dual` (act_obj.c dual_obj)
puts a weapon in the second hand: no wear flag opens it."""

from __future__ import annotations

from rom24 import api

# KBK merc.h 1552-1553 (flags.py names them too; the same name and bit again changes nothing).
BRAND = api.flag(api.WearFlag, "brand", 1 << 17)
STRAP = api.flag(api.WearFlag, "strap", 1 << 18)

# KBK act_obj.c 1900-1916 wear_obj (a brand says only "You wear it."), act_info.c
# 56-57 where_name, handler.c 2083-2084 apply_ac (a brand's armor counts none).
# act_info.c 56 where_name; handler.c apply_ac counts no armor there.
api.wear_slot("dual_wield", 0, "<dual wielded>      ", "You dual wield $p.", "$n dual wields $p.")
api.wear_slot("brand", BRAND, "<branded>           ", "You wear it.")
api.wear_slot("strapped", STRAP, "<strapped on back>  ", "You wear $p.", "$n wears $p.", armor=1)
