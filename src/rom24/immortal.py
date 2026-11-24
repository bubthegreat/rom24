from __future__ import annotations

import logging
from typing import TYPE_CHECKING

logger = logging.getLogger(__name__)

from rom24 import bit
from rom24 import const
from rom24 import merc

if TYPE_CHECKING:
    from typing import Protocol

    from rom24.living import Living

    class _Descriptor(Protocol):
        """The part of a connection (miniboa TelnetClient) that trust reads.
        comm.py sets ``original`` on each one (stock descriptor_data.original:
        the immortal's own character while switched into a mob)."""

        original: Living | None


class Immortal:
    _trust: int
    invis_level: int
    incog_level: int
    wiznet: bit.Bit

    if TYPE_CHECKING:
        # Immortal is mixed into Living (living.py), which defines these.
        # Declared for the type checker only; nothing here runs.
        level: int
        desc: _Descriptor | None

        def is_npc(self) -> bool: ...

    def __init__(self) -> None:
        super().__init__()
        # Immortal
        self._trust = 0
        self.invis_level = 0
        self.incog_level = 0
        self.wiznet = bit.Bit(flags=const.wiznet_table)

    def is_immortal(self) -> bool:
        return self.trust >= merc.LEVEL_IMMORTAL

    @property
    def trust(self) -> int:
        # Stock get_trust: redirect to desc->original FIRST, before the
        # IS_NPC check. The old order checked is_npc() first and returned
        # early for any NPC, so a switched mob's trust never looked past
        # its own (usually low) level at the possessing immortal's trust --
        # do_return (level L6) could never be dispatched on that body.
        target = self
        if self.desc and self.desc.original:
            target = self.desc.original
        if target._trust:
            return target._trust
        if target.is_npc():
            if target.level >= merc.LEVEL_HERO:
                return merc.LEVEL_HERO - 1
            return target.level
        return target.level

    @trust.setter
    def trust(self, value: int) -> None:
        self._trust = int(value)
