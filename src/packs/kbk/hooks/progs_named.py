"""Tell the load report which of KBK's progs nobody has written here."""

from __future__ import annotations

from rom24 import api, instance, prog_triggers

# KBK's word for a trigger, where ours is another.
TRIGGERS = {"sac": "sacrifice"}


def unwritten() -> list[str]:
    """Each prog that a converted row names and no code is registered for."""
    found = []
    for kind, start, templates in (
        ("object", "object ", instance.item_templates),
        ("mob", "", instance.npc_templates),
        ("room", "", instance.room_templates),
    ):
        for vnum, thing in templates.items():
            for trigger, name in thing.packs["kbk"].progs.items():
                if (start + TRIGGERS.get(trigger, trigger), vnum) not in prog_triggers.PROGS.table:
                    found.append("%s %d: KBK's %s is not written yet (%s)" % (kind, vnum, name, trigger))
    return found


@api.hook(api.hooks.boot_finished)
def tell(port: int, areas: int, seconds: float) -> None:
    """After boot, report the progs that rows name and no code answers."""
    api.missing("kbk progs", unwritten())


@api.hook(api.hooks.reload_finished)
def tell_again(target: str) -> None:
    """After a reload, report the progs that rows name and no code answers."""
    api.missing("kbk progs", unwritten())
