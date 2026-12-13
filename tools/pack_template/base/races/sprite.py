"""An example race. Its numbers are its row in race_table.json; how it plays
apart from those is a method of its class here (see rom24.const.PcRace)."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from rom24 import api

if TYPE_CHECKING:
    from rom24.living import Living


@api.race("sprite")
class Sprite(api.PcRace):
    """A small winged folk. A spell of sleep does not take hold of one."""

    @override
    def shrugs_off(self, ch: Living, skill: str, tick: bool = False) -> bool:
        if skill == "sleep" and not tick:
            ch.send("You are a sprite: magic sleep cannot hold you.\n")
            return True
        return False
