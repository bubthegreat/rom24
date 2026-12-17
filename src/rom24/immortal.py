"""What a character has for immortals: trust, invisibility levels and the wiznet flags."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import hooks, merc
from rom24.flags import WizFlag

if TYPE_CHECKING:
    from rom24.living import Descriptor, Living

logger = logging.getLogger(__name__)


class Immortal:
    """The immortal part of a character, mixed into Living: trust, wizinvis and incognito levels and wiznet."""

    _trust: int
    invis_level: int
    incog_level: int
    wiznet: WizFlag

    if TYPE_CHECKING:
        # Immortal is mixed into Living (living.py), which defines these.
        # Declared for the type checker only; nothing here runs.
        level: int
        desc: Descriptor | None

        def is_npc(self) -> int:
            """Declared for the type checker only."""
            ...

    def __init__(self) -> None:
        super().__init__()
        # Immortal
        self._trust = 0
        self.invis_level = 0
        self.incog_level = 0
        self.wiznet = WizFlag(0)

    def is_immortal(self) -> bool:
        """Is the trust at least LEVEL_IMMORTAL?"""
        return self.trust >= merc.LEVEL_IMMORTAL

    @property
    def trust(self) -> int:
        """Stock handler.c get_trust: the trust level. A switched body uses the immortal's own.
        The set trust wins, then a mob's trust (hooks.mob_trust), then the level.
        """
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
            return hooks.mob_trust(cast("Living", target))  # Immortal is a part of Living only
        return target.level

    @trust.setter
    def trust(self, value: int) -> None:
        self._trust = int(value)
