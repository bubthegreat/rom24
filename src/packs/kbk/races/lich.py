from __future__ import annotations

from typing import TYPE_CHECKING, override

from rom24 import api, handler_game, merc

if TYPE_CHECKING:
    from rom24.living import Living


@api.race("lich")
class Lich(api.PcRace):
    """KBK const.c 267 and 470. A lich is made from a character, not picked by
    a new one."""

    @override
    def shrugs_off(self, ch: Living, skill: str, tick: bool = False) -> bool:
        """KBK magic.c 1263 (blindness: the caster only fails) and 4495, and
        update.c 1049 and 1121."""
        if skill == "poison" and not tick:
            handler_game.act("$n ignores the poison completely.", ch, None, None, merc.TO_ROOM)
            ch.send("You ignore the poison completely.\n")
        elif skill == "poison":
            ch.send("Your undead body ignores the poison.\n")
        elif skill == "plague" and tick:
            ch.send("You ignore the plague completely.\n")
        return skill in ("poison", "plague", "blindness")
