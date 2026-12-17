"""The wiznet flags stock lacks (KBK merc.h 2119-2123). The options, with the
trust each needs, are wiznet_table.json (KBK const.c 90-117)."""

from __future__ import annotations

from rom24 import api

for _bit, _name in enumerate(("cabal", "looting", "debug", "mysql", "percent"), start=20):
    api.flag(api.WizFlag, _name, 1 << _bit)
