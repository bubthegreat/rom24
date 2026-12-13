"""The small helpers that KBK's moremagic.c and commune.c spells share (part
spells_more).

Shared code of the pack (README, "Shared code"): get it with
``api.pack_module("kbk/lib/spells_more_helpers.py")`` inside the function
that uses it. It registers nothing and keeps no state.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from rom24 import const, instance

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK merc.h IS_METAL 3301-3309: the materials a ward of magnetism minds.
METALS = ("iron", "metal", "tin", "titanium", "mithril", "copper", "silver", "steel", "bronze")


def is_same_group(ach: Living | None, bch: Living | None) -> bool:
    """KBK act_comm.c is_same_group 2448-2469: a mob's leader's leader is the
    head of its group (stock looks one step up only)."""
    if ach is None or bch is None:
        return False

    def head(ch: Living) -> Living:
        leader = instance.characters.get(ch.leader) if ch.leader is not None else None
        if leader is None:
            return ch
        top = instance.characters.get(leader.leader) if leader.leader is not None else None
        return top if ch.is_npc() and top is not None else leader

    return head(ach) is head(bch)


def room_of(vnum: int) -> Room | None:
    """KBK get_room_index: the room of that vnum, if the world has it."""
    ids = instance.instances_by_room.get(vnum)
    return instance.rooms[ids[0]] if ids else None


def guild_room(room: Room) -> bool:
    """KBK room->guild != 0: a class's guild room. The area converter keeps
    no room's guild, so a room counts when a class lists it among its
    guild_rooms (KBK's class_table rooms)."""
    return any(room.vnum in guild.guild_rooms for guild in const.guild_table.values())


def is_metal(obj: Items) -> bool:
    """KBK merc.h IS_METAL 3301-3309, by the object's material."""
    return str(obj.material or "").lower() in METALS


def carrying(ch: Living) -> list[Items]:
    """KBK ch->carrying: all one has, worn or not."""
    return [instance.items[number] for number in ch.inventory if number in instance.items]
