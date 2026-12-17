"""The proving grounds (areas/proving), where the classes are measured, and
the tool that measures them (tools/balance.py)."""

from helpers import _room, run

from rom24 import api, hooks, instance, merc
from rom24.flags import ActFlag, RoomFlag

LEVELS = (1, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50)
HUB, DUELS, INFIRMARY = 29000, 29060, 29061


def test_each_ring_has_one_plain_mob_of_its_level(booted_world):
    for level in LEVELS:
        ring = _room(HUB + level)
        (mob,) = [one for number in ring.people if (one := instance.characters[number]).is_npc()]
        assert (mob.vnum, mob.level) == (HUB + level, level)
        assert mob.act & ActFlag.SENTINEL and mob.act & ActFlag.NOALIGN and not mob.act & ActFlag.AGGRESSIVE
        assert not mob.spec_fun and not mob.affected_by


def test_the_mobs_are_as_strong_as_the_worlds_of_their_level(booted_world):
    """Each has the median hit points and damage of KBK's mobs within two
    levels (at 1 and 5: of that level), as the area's builder took them."""
    for level in LEVELS[2:]:
        near = [
            mob
            for mob in instance.npc_templates.values()
            if abs(mob.level - level) <= 2 and mob.area != "proving" and not HUB <= mob.vnum < HUB + 100
        ]
        mine = instance.npc_templates[HUB + level]

        def middle(field, mobs):
            worth = sorted(n * (size + 1) / 2 + more for n, size, more in (getattr(mob, field) for mob in mobs))
            return worth[len(worth) // 2]

        for field in ("hit_dice", "dam_dice"):
            assert 0.85 <= middle(field, [mine]) / middle(field, near) <= 1.15, (level, field)


def test_only_an_immortal_comes_in(players):
    """No exit leads there, and a room of the gods is closed to a mortal, so
    neither a walk nor a random teleport ends there."""
    vnums = [vnum for vnum in instance.room_templates if HUB <= vnum < HUB + 100]
    assert len(vnums) == len(LEVELS) + 3
    for room in instance.rooms.values():
        if room.vnum not in vnums:
            assert not any(way and way.to_room_vnum in vnums for way in room.exit), room.vnum
    mortal, imm = players("Provmortal", level=51), players("Provimm", level=60)
    for vnum in vnums:
        assert _room(vnum).room_flags & RoomFlag.GODS_ONLY
        assert not mortal.can_see_room(_room(vnum)) and imm.can_see_room(_room(vnum))


def test_one_trains_and_heals_and_duels_there(players):
    ch = players("Provtrain", level=10)
    ch.in_room.get(ch)
    _room(HUB).put(ch)
    ch.train = 1
    assert "Your durability increases!" in run(ch, "train hp")
    assert _room(INFIRMARY).heal_rate > 100 and _room(INFIRMARY).mana_rate > 100
    one, two = players("Provone", level=20), players("Provtwo", level=20)
    for fighter in (one, two):
        fighter.packs["kbk"].newbie = False
        fighter.in_room.get(fighter)
        _room(DUELS).put(fighter)
    assert api.pack_module("kbk/lib/sys_handler.py").can_pk(one, two)
    assert not hooks.is_safe(one, two) and merc.POS_STANDING == one.position
