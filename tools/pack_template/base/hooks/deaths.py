"""An example of an event listener: it hears of every death, and writes it to
the log. An event gives nothing back; the game goes on as before."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from rom24 import api

if TYPE_CHECKING:
    from rom24.living import Living

logger = logging.getLogger(__name__)


@api.hook(api.hooks.character_died)
def character_died(victim: Living, killer: Living) -> None:
    """Runs after any character dies. Here it only writes who died and who killed them to the log."""
    logger.info("__PACK__: %s was killed by %s", victim.name, killer.name)
