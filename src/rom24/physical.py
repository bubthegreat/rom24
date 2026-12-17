"""The fields every thing in the world shares: its names, form, parts, size, material and weight."""

from __future__ import annotations

import logging

from rom24.flags import FormFlag, PartFlag

logger = logging.getLogger(__name__)


class Physical:
    """The look and make of a thing: name, short, long and full text, form and part flags, size, material, weight."""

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
