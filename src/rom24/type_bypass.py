"""The kind flags (is_item, is_room, is_living, is_area) that every world thing carries."""

from __future__ import annotations

__author__ = "syn"

import logging

logger = logging.getLogger(__name__)


class ObjectType:
    """Mixin that tells what kind of thing an instance is. is_item, is_room, is_living and is_area are all False
    here, and the class of each kind sets its own to True."""

    def __init__(self) -> None:
        super().__init__()
        self.is_item = False
        self.is_room = False
        self.is_living = False
        self.is_area = False
        # self.is_npc = False
        # self.is_pc = False
