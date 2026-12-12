from __future__ import annotations

import logging

logger = logging.getLogger(__name__)
from rom24.flags import FormFlag, PartFlag


class Physical:
    def __init__(self) -> None:
        super().__init__()
        self.name = ""
        self.short_descr = ""
        self.long_descr = ""
        self.description = ""
        self.form = FormFlag(0)
        self.parts = PartFlag(0)
        self.size = 0
        self.material = ""
        self.weight = 0
