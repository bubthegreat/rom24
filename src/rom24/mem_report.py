"""Shared world-memory report used by the do_memory and do_dump commands.

Lives in the engine (not in a command module) so multiple commands can share it
without importing each other — command modules load by file path inside a pack
and are not importable as ``rom24.commands.<name>``.

Stock db.c counts what its loaders allocate (top_affect, top_ed, ...). The
port counts the same things in the loaded templates. Stock's string space
and permanent memory blocks (the "Strings" and "Perms" lines, and the byte
sizes and free lists of do_dump) belong to its C allocator, which the port
has not.
"""

from __future__ import annotations

from rom24 import instance, merc


def memory_lines() -> list[str]:
    """Stock db.c do_memory 2764-2777: the boot counters, one a line."""
    items = instance.item_templates.values()
    npcs = instance.npc_templates.values()
    rooms = instance.room_templates.values()
    return [
        "Affects %5d" % sum(len(o.affected) for o in items),
        "Areas   %5d" % len(instance.areas),
        "ExDes   %5d" % (sum(len(o.extra_descr) for o in items) + sum(len(r.extra_descr) for r in rooms)),
        "Exits   %5d" % sum(1 for r in rooms for pexit in r.exit if pexit),
        "Helps   %5d" % len(merc.help_list),
        "Socials %5d" % len(merc.social_list),
        "Mobs    %5d(%d new format)" % (len(instance.npc_templates), sum(1 for m in npcs if m.new_format)),
        # Stock mobile_count: create_mobile adds one, free_char takes one
        # away, so the live mobs.
        "(in use)%5d" % len(instance.npcs),
        "Objs    %5d(%d new format)" % (len(instance.item_templates), sum(1 for o in items if o.new_format)),
        "Resets  %5d" % sum(len(a.reset_list) for a in instance.areas.values()),
        "Rooms   %5d" % len(instance.room_templates),
        "Shops   %5d" % sum(1 for mob in instance.npc_templates.values() if mob.pShop),
    ]


def dump_lines() -> list[str]:
    """Stock db.c do_dump 2812-2895 (mem.dmp): each count, without the C
    byte sizes and free lists."""
    pcs = sum(1 for ch in instance.characters.values() if not ch.is_npc())
    affects = sum(len(ch.affected) for ch in instance.characters.values())
    affects += sum(len(o.affected) for o in instance.item_templates.values())
    affects += sum(len(o.affected) for o in instance.items.values())
    return [
        "MobProt\t%4d" % len(instance.npc_templates),
        "Mobs\t%4d" % len(instance.characters),
        "Pcdata\t%4d" % pcs,
        "Descs\t%4d" % len(merc.descriptor_list),
        "ObjProt\t%4d" % len(instance.item_templates),
        "Objs\t%4d" % len(instance.items),
        "Affects\t%4d" % affects,
        "Rooms\t%4d" % len(instance.room_templates),
        "Exits\t%4d" % sum(1 for r in instance.room_templates.values() for pexit in r.exit if pexit),
    ]


def mob_analysis() -> list[str]:
    """Stock db.c do_dump 2898-2909 (mob.dmp)."""
    lines = ["", "Mobile Analysis", "---------------"]
    for vnum in sorted(instance.npc_templates):
        template = instance.npc_templates[vnum]
        lines.append(
            "#%-4d %3d active %3d killed     %s"
            % (vnum, len(instance.instances_by_npc.get(vnum, ())), template.killed, template.short_descr)
        )
    return lines


def obj_analysis() -> list[str]:
    """Stock db.c do_dump 2914-2925 (obj.dmp)."""
    lines = ["", "Object Analysis", "---------------"]
    for vnum in sorted(instance.item_templates):
        template = instance.item_templates[vnum]
        lines.append(
            "#%-4d %3d active %3d reset      %s"
            % (vnum, len(instance.instances_by_item.get(vnum, ())), template.reset_num, template.short_descr)
        )
    return lines
