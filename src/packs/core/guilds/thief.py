"""The thief guild: its class rules for the core pack."""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from rom24 import api, game_utils

if TYPE_CHECKING:
    from rom24.living import Living


@api.guild("thief")
class Thief(api.Guild):
    """Stock thief class. Its one rule here is a chance to flee without being seen."""

    @override
    def flees_unseen(self, ch: Living) -> bool:
        """Stock fight.c do_flee 2848-2850."""
        return game_utils.number_percent() < 3 * game_utils.c_div(ch.level, 2)
