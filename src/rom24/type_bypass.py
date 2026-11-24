from __future__ import annotations

__author__ = "syn"

import logging

logger = logging.getLogger(__name__)


class ObjectType:
    def __init__(self) -> None:
        super().__init__()
        self.is_item = False
        self.is_room = False
        self.is_living = False
        self.is_area = False
        # self.is_npc = False
        # self.is_pc = False
