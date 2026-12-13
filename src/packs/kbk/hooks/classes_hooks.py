"""What KBK's class code needs at the engine's events: a room's affects run
at each area pulse (update.c room_update), a charged weapon gets its own
attack back (handler.c affect_remove_obj 1658-1660), and a corpse knows the
class of the dead (fight.c make_corpse 3757)."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from rom24 import api, instance, merc

if TYPE_CHECKING:
    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.living import Living

# KBK interp.c 362: "throwdown" comes after "throw" (290), so "throw" finds throw. The pack has
# no command order of its own; commands it lacks come in load order, and this folder loads
# after commands/ (pack.json code_dirs), where commands/skills_fight_c.py registers throw.
api.register(
    "throwdown",
    api.pack_module("kbk/commands/classes_tracerah.py").do_throwdown,
    pos=merc.POS_FIGHTING,
    show=1,
)


@api.hook(api.hooks.pulse)
def rooms(kind: Literal["area", "mobile", "violence", "tick"]) -> None:
    """KBK update.c 2140-2141: room_update after area_update."""
    if kind == "area":
        api.pack_module("kbk/lib/classes_helpers.py").room_update()


@api.hook(api.hooks.object_affect_ended)
def weapon_attack_back(obj: Items, paf: AFFECT_DATA) -> None:
    """KBK handler.c affect_remove_obj 1658-1660: TO_WPN_V3 ends, and the
    weapon's attack is its index's again."""
    if paf.where != api.pack_module("kbk/lib/classes_helpers.py").TO_WPN_V3:
        return
    template = instance.item_templates.get(obj.vnum)
    if template is not None:
        obj.value[3] = template.value[3]


@api.hook(api.hooks.corpse_made)
def owner_class(dead: Living, corpse: Items) -> None:
    """KBK fight.c make_corpse 3757: corpse->owner_class = ch->class. A mob's
    class is 0, KBK's warrior."""
    guild = dead.guild if dead.is_pc else None
    corpse.packs["kbk"].owner_class = guild.name if guild is not None else "warrior"
