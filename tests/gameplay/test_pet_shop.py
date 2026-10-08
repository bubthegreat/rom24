"""Task 15: Pet shops — buy and list. Saving a pet across logins is covered
in test_pet_persistence.py (Wave 2 Task 11).

The Midgaard pet shop is room 3031 (ROOM_PET_SHOP); the sample pets for sale
stand in the kennel room 3032 (vnum + 1), each flagged ACT_PET. Before the
fix, both commands crashed: ``merc.read_word``, ``handler_game.act_PET`` and
``pet.pIndexData`` do not exist, ``ch.in_environment`` is a no-op (``in_room``
has no setter), ``pRoomIndexNext.people`` yields character ids (not objects),
and ``pet.put(ch.in_room)``/``merc.add_follower`` put things in backwards or
call a function that does not exist on ``merc``.

Also covers the controller-ruling fix for stock do_list's item counter: a
shop with two items sharing (vnum, short_descr) used to crash on
``items[k][1] += 1`` because the dict stored a tuple (immutable).
"""
import pytest

from helpers import make_pc, spawn_item, run
from rom24 import merc, instance, shop_utils

PET_SHOP_ROOM = 3031
KENNEL_ROOM = 3032


def test_list_shows_pets_for_sale(booted_world, discord):
    """'list' in the pet shop shows the kennel's pets, not a crash."""
    pc = make_pc(name="Petlooker", room_vnum=PET_SHOP_ROOM)
    out = run(pc, "list")
    assert discord.drain() == [], "list crashed instead of showing pets"
    assert "pets for sale" in out.lower(), "list did not announce pets: %r" % out[:200]
    assert "kitten" in out.lower(), "list did not show the kitten: %r" % out[:200]


def test_buy_pet_charges_gold_and_creates_charmed_follower(booted_world, discord):
    """'buy <pet> <name>' charges gold, charms a follower, and sets ch.pet."""
    pc = make_pc(name="Petbuyer", room_vnum=PET_SHOP_ROOM, level=5)
    pc.gold = 10
    pc.silver = 0
    wealth0 = pc.gold * 100 + pc.silver

    out = run(pc, "buy kitten Fluffy")

    assert discord.drain() == [], "buy crashed instead of selling the pet"
    assert "enjoy your pet" in out.lower(), "buy did not complete: %r" % out

    wealth1 = pc.gold * 100 + pc.silver
    assert wealth1 < wealth0, "buy did not deduct any coin"
    # the kitten is level 1: cost = 10 * level * level = 10, and this PC has
    # no haggle skill, so the price cannot be haggled down.
    assert wealth0 - wealth1 == 10, "buy charged the wrong amount: %d" % (wealth0 - wealth1)

    assert pc.pet is not None, "ch.pet was not set"
    assert isinstance(pc.pet, int), "ch.pet must hold an instance id, not an object"
    pet = instance.characters[pc.pet]
    assert pet.act.is_set(merc.ACT_PET), "cloned pet is missing ACT_PET"
    assert pet.affected_by.is_set(merc.AFF_CHARM), "cloned pet is missing AFF_CHARM"
    assert pet.master == pc.instance_id, "pet's master was not set to the buyer"
    assert pet.leader == pc.instance_id, "pet's leader was not set to the buyer"
    assert pet.in_room.vnum == PET_SHOP_ROOM, "pet did not follow into the shop room"
    assert "fluffy" in pet.name.lower(), "pet was not given its custom name"


def test_cannot_buy_a_second_pet(booted_world, discord):
    """Owning a pet already blocks a second purchase, as in stock."""
    pc = make_pc(name="Petgreedy", room_vnum=PET_SHOP_ROOM, level=5)
    pc.gold = 10
    pc.silver = 0
    run(pc, "buy kitten")
    first_pet = pc.pet
    assert first_pet is not None

    out = run(pc, "buy puppy")

    assert discord.drain() == [], "second buy crashed instead of being refused"
    assert "already own a pet" in out.lower(), "second pet was not refused: %r" % out
    assert pc.pet == first_pet, "the original pet was replaced"


def test_buy_pet_sets_comm_bits_not_a_plain_int(booted_world, discord):
    """``pet.comm = int_or_flags`` used to overwrite the Bit() wrapper with a
    plain int, so later ``pet.comm.is_set(...)`` calls (do_tell, etc.) would
    crash. Stock SET_BIT(pet->comm, ...)."""
    pc = make_pc(name="Petcommer", room_vnum=PET_SHOP_ROOM, level=5)
    pc.gold = 10
    pc.silver = 0

    run(pc, "buy kitten")

    assert discord.drain() == []
    pet = instance.characters[pc.pet]
    assert pet.comm.is_set(merc.COMM_NOTELL), "pet.comm lost COMM_NOTELL"
    assert pet.comm.is_set(merc.COMM_NOSHOUT), "pet.comm lost COMM_NOSHOUT"
    assert pet.comm.is_set(merc.COMM_NOCHANNELS), "pet.comm lost COMM_NOCHANNELS"


def test_buy_pet_restores_buyer_room_even_if_lookup_raises(booted_world):
    """The buyer's environment is swapped to the kennel to look up the pet
    and must be restored even if the lookup raises, so the buyer is never
    left pointing at the kennel."""
    pc = make_pc(name="Petunlucky", room_vnum=PET_SHOP_ROOM, level=5)
    pc.gold = 10
    pc.silver = 0
    before_room = pc.in_room.instance_id

    def boom(arg):
        raise RuntimeError("boom")

    pc.get_char_room = boom

    with pytest.raises(RuntimeError):
        run(pc, "buy kitten")

    assert pc.in_room.instance_id == before_room, "buyer was left pointing at the kennel"


def test_list_with_duplicate_items_does_not_crash(booted_world, discord):
    """A shop stocking two items with the same (vnum, short_descr) must not
    crash on the quantity counter (items[k][1] += 1 on a tuple)."""
    pc = make_pc(name="Counter", room_vnum=3010)
    keeper = shop_utils.find_keeper(pc)
    assert keeper is not None, "no shopkeeper found in the grocer's room"
    spawn_item(3030, keeper)  # a torch
    spawn_item(3030, keeper)  # a second, identical torch

    out = run(pc, "list")

    assert discord.drain() == [], "list crashed on duplicate stock: %r" % out
    assert "torch" in out.lower(), "list did not show the torch: %r" % out[:200]
