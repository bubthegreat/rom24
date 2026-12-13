"""KBK's saving throws and dispels (magic.c) for every spell, skill and
special: the engine asks these decisions in handler_magic.saves_spell,
saves_dispel and check_dispel. The code is lib/sys_handler.py."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api

if TYPE_CHECKING:
    from rom24.living import Living


@api.hook(api.hooks.saving_throw)
def saving_throw(level: int, victim: Living, dam_type: int) -> bool:
    """KBK magic.c saves_spell 253-301."""
    return cast("bool", api.pack_module("kbk/lib/sys_handler.py").saves_spell(level, victim, dam_type))


@api.hook(api.hooks.dispel_save)
def dispel_save(dis_level: int, spell_level: int, duration: int) -> bool:
    """KBK magic.c saves_dispel 304-314."""
    return cast("bool", api.pack_module("kbk/lib/sys_handler.py").saves_dispel(dis_level, spell_level, duration))


@api.hook(api.hooks.dispel)
def dispel(dis_level: int, victim: Living, sn: str) -> bool:
    """KBK magic.c check_dispel 10479-10503."""
    return cast("bool", api.pack_module("kbk/lib/sys_handler.py").check_dispel(dis_level, victim, sn))
