"""Tell the load report which of KBK's skills and spells have no code here.

A spell of KBK's skill_table.json whose code is not written has the function
"NULL" (tools/convert_tables.py): it is not cast. A skill with no spell and no
command is read by name where it works (get_skill, check_improve, an affect);
tests/in_game/test_tables.py checks that the pack's code names each one, or
that KBK's own C never reads it either. The boot does not guess at those."""

from __future__ import annotations

import json
import os
from typing import cast

from rom24 import api, const

_PACK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _kbk_skills() -> dict[str, dict[str, object]]:
    """kbk_skills.json: each of KBK's skills, its C function, kind and whether stock has it."""
    with open(os.path.join(_PACK, "kbk_skills.json"), encoding="utf-8") as fp:
        return cast("dict[str, dict[str, object]]", json.load(fp))  # the converter writes it so


def unwritten() -> list[str]:
    """Each spell of KBK's table that has a C function there and no code registered here."""
    found = []
    for name, kbk in _kbk_skills().items():
        skill = const.skill_table.get(name)
        if skill is None or name == "reserved":
            continue
        if skill.spell_fun is const.SPELL_FUN_NULL and kbk["function"] != "NULL":
            found.append("spell %r: KBK's %s is not written yet" % (name, kbk["function"]))
    return found


@api.hook(api.hooks.boot_finished)
def tell(port: int, areas: int, seconds: float) -> None:
    """After boot, report KBK's spells that are not written yet."""
    api.missing("kbk skills", unwritten())


@api.hook(api.hooks.reload_finished)
def tell_again(target: str) -> None:
    """After a reload, report KBK's spells that are not written yet."""
    api.missing("kbk skills", unwritten())
