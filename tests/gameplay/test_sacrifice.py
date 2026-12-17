"""`sacrifice` with autosplit on - Task 11.

do_sacrifice's AUTOSPLIT branch used to iterate ``ch.in_room.people`` (a
tuple of character *instance ids*, per `inventory.py`) and call
``.is_same_group`` directly on each id. Ids are ints, so that raised
AttributeError, which the command boundary swallows. The silver had already
been credited (``ch.silver += silver``) before the crash, and the crash cut
the function off before ``ch.in_room.get(item)`` / ``item.extract()`` ran -
so the item was never removed. Repeating `sacrifice <item>` paid out silver
every time, for free, forever.

Every test uses a unique item/character name: the default rooms are shared
across the whole gameplay test session, and `is_name` keyword matching could
otherwise pick up a leftover item from another test.
"""

from helpers import make_pc, run, spawn_item

from rom24 import instance
from rom24.flags import PlrFlag


def test_sacrifice_autosplit_pays_once_and_removes_item(booted_world, discord):
    payer = make_pc(name="Tasksacpayer", level=10, room_vnum=3001)
    room = payer.in_room
    partner = make_pc(name="Tasksacpartner", level=10, room_vnum=room.vnum)

    run(partner, "follow tasksacpayer")
    run(payer, "group tasksacpartner")

    payer.act |= PlrFlag.AUTOSPLIT

    item = spawn_item(3032, room)  # a bag
    item.name = "tasksacoffering bag"
    item.level = 5
    item.cost = 100  # keep silver = max(1, level*3) = 15, unclamped by cost

    payer_silver_before = payer.silver
    partner_silver_before = partner.silver

    out = run(payer, "sacrifice tasksacoffering")

    assert discord.drain() == [], "sacrifice crashed and was swallowed by the boundary"
    assert "silver coins for your sacrifice" in out, out
    # 15 silver split between 2 members: payer keeps the odd coin, partner gets 7.
    assert payer.silver == payer_silver_before + 8, (payer.silver, payer_silver_before)
    assert partner.silver == partner_silver_before + 7, (partner.silver, partner_silver_before)
    assert item.instance_id not in room.items, "sacrificed item is still in the room"
    assert item.instance_id not in instance.items, "sacrificed item is still tracked as a live instance"

    # A second sacrifice must find nothing - the item is gone, not duplicated silver.
    out2 = run(payer, "sacrifice tasksacoffering")
    assert "You can't find it." in out2, out2
    assert discord.drain() == []
