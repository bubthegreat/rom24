"""Ghostly things, and limits (hooks/limits.py)."""

import pytest
from helpers import _room, corpse_in_room, run, spawn_item, spawn_mob

from rom24 import const, db, fight, handler_magic, handler_pc, hooks, instance, merc, object_creator, update
from rom24.flags import AffectFlag, ExtraFlag, WearFlag

CITYGUARD, SWORD, BAG, ZOMBIE = 3060, 3022, 3032, 2901
SHOP, CAP = 3035, 3067


def coins_in(corpse):
    """The gold of the coins in a corpse."""
    return sum(
        instance.items[number].value[1]
        for number in corpse.inventory
        if instance.items[number].item_type == merc.ITEM_MONEY
    )


def kbk(thing):
    return thing.packs["kbk"]


def put_in(bag, thing):
    thing.environment.get(thing)
    bag.put(thing)


def kill(killer, mob):
    killer.alignment = 0
    fight.damage(killer, mob, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)


@pytest.fixture
def limit(booted_world):
    """limit(vnum, number): for one test."""
    old = {}

    def limit(vnum, number):
        held = kbk(instance.item_templates[vnum])
        old.setdefault(vnum, held.limit)
        held.limit = number

    yield limit
    for vnum, number in old.items():
        kbk(instance.item_templates[vnum]).limit = number


@pytest.fixture
def copies(booted_world):
    import sys

    return next(
        m for m in sys.modules.values() if (getattr(m, "__file__", "") or "").endswith("kbk/hooks/limits.py")
    ).real_copies


# --- what a ghost has ---------------------------------------------------------------


def test_all_a_ghost_takes_is_ghostly_for_good(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    bag, inner = spawn_item(BAG, ghost.in_room), spawn_item(SWORD, ghost.in_room)
    put_in(bag, inner)
    run(ghost, "get bag")
    assert kbk(bag).ghostly and kbk(inner).ghostly and bag.short_descr == "(Ghostly) a bag"
    run(ghost, "get sword bag")
    run(ghost, "wield sword")
    assert inner.equipped_to and inner.short_descr.count("(Ghostly)") == 1
    run(ghost, "remove sword")
    run(ghost, "drop all")
    said(living)
    run(living, "look")
    assert "(Ghostly) A polished steel longsword has been left here." in said(living)
    for command in ("get sword", "get bag", "sacrifice sword", "get all"):
        run(living, command)
        assert "Your hand passes through it." in said(living), command
    assert inner.in_room is living.in_room and living.inventory == []
    run(ghost, "get all")
    assert {inner.instance_id, bag.instance_id} == set(ghost.inventory)


def test_the_living_may_not_wear_what_is_ghostly(players, said):
    """KBK's answer to the engine's may_wear (hooks/sys_world.py): no level
    gate, but a ghost's rules (wear_refusal here) still refuse."""
    living = players("Ghostb", level=5)
    vnum = next(
        vnum
        for vnum, item in sorted(instance.item_templates.items())
        if item.wear_flags & WearFlag.BODY and item.item_type == merc.ITEM_ARMOR
    )
    armor = spawn_item(vnum, living)
    armor.level, kbk(armor).ghostly = 40, True
    said(living)
    run(living, "wear %s" % armor.name.split()[0])
    assert said(living) == "Your hand passes through it.\n" and not armor.equipped_to
    kbk(armor).ghostly = False
    run(living, "wear %s" % armor.name.split()[0])
    assert armor.equipped_to


def test_a_ghostly_thing_is_saved_as_one(players):
    ghost = players("Ghosta", ghost=True)
    sword = spawn_item(SWORD, ghost)
    ghost.save(force=True)
    number = sword.instance_id
    ghost.extract(True)
    back = handler_pc.Pc.load("Ghosta")
    _room(merc.ROOM_VNUM_TEMPLE).put(back)
    assert kbk(instance.items[number]).ghostly and instance.items[number].short_descr.startswith("(Ghostly) ")
    back.extract(True)


def test_a_ghostly_thing_that_still_reaches_the_living_crumbles(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    bag, sword = spawn_item(BAG, living.in_room), spawn_item(SWORD, ghost)
    put_in(bag, sword)
    run(living, "get bag")
    assert bag.in_living is living
    run(living, "get sword bag")
    assert "Your hand passes through it." in said(living) and sword.in_item is bag
    update.item_update()
    assert sword.instance_id not in instance.items and bag.in_living is living


def test_shops(players, said):
    ghost = players("Ghosta", ghost=True, room_vnum=SHOP)
    ghost.gold = 100000  # KBK's shops ask gold for what stock asks in silver
    run(ghost, "buy cap")
    (sword,) = (instance.items[number] for number in ghost.inventory)
    assert kbk(sword).ghostly
    run(ghost, "sell cap")  # KBK's shops buy nothing (act_obj.c do_sell)
    assert "from the likes of you" in said(ghost) and sword.in_living is ghost


# --- what the living have ----------------------------------------------------------


def test_a_ghost_leaves_alone_what_the_living_had(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    bag, inner = spawn_item(BAG, living), spawn_item(SWORD, living)
    run(living, "put sword bag")
    run(living, "drop bag")
    for command in ("get bag", "get sword bag", "get all", "sacrifice bag"):
        run(ghost, command)
        assert "That belongs to the living." in said(ghost), command
    assert bag.in_room is living.in_room and ghost.inventory == []
    run(living, "get bag")
    run(living, "give bag ghosta")
    assert bag.in_living is living  # nor may it be given
    inner.extract()


def test_the_kill_of_the_living(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    guard = spawn_mob(CITYGUARD, ghost.in_room)
    sword, relic = spawn_item(SWORD, guard), spawn_item(BAG, guard)
    hooks.carried(ghost, relic)  # a ghostly thing that it has
    guard.gold = 10
    kill(living, guard)
    assert relic.instance_id not in instance.items and "(Ghostly) a bag crumbles to dust." in said(living).replace(
        "A bag", "a bag"
    )
    for command in ("get sword corpse", "get all corpse", "sacrifice corpse"):
        run(ghost, command)
        assert ghost.inventory == [] and ghost.gold == 0, command
    corpse = corpse_in_room(ghost.in_room)
    ghost.learned["animate dead"], ghost.guild = 100, const.guild_table["necromancer"]
    handler_magic.target_name = "corpse"
    const.skill_table["animate dead"].spell_fun("animate dead", 50, ghost, None, merc.TARGET_NONE)
    assert corpse.instance_id in instance.items and sword.in_item is corpse
    coins = coins_in(corpse)  # KBK's for the guard's level; its own 10 are gone (sys_fight.py make_corpse)
    run(living, "get all corpse")
    assert sword.in_living is living and living.gold == coins > 0
    corpse.extract()


def test_the_kill_of_a_ghost(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    guard = spawn_mob(CITYGUARD, ghost.in_room)
    sword = spawn_item(SWORD, guard)
    guard.gold, guard.silver = 10, 3
    kill(ghost, guard)
    corpse = corpse_in_room(ghost.in_room)
    coins = coins_in(corpse)  # its own 10 and 3, and KBK's for its level (sys_fight.py make_corpse): all ghostly
    for command in ("get sword corpse", "get coins corpse", "get all corpse", "sacrifice corpse"):
        run(living, command)
    assert living.inventory == [] and (living.gold, living.silver) == (0, 0) and len(corpse.inventory) == 3
    run(ghost, "get all corpse")
    assert sword.in_living is ghost and (ghost.gold, ghost.silver) == (coins, 3) and coins > 10
    run(ghost, "sacrifice corpse")
    assert corpse.instance_id not in instance.items


def test_a_mob_that_dies_of_a_poison(players):
    """It is the ghost's when its last fight was with ghosts alone."""
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    for foes, ghostly in (((), False), ((ghost,), True), ((ghost, living), False)):
        guard = spawn_mob(CITYGUARD, ghost.in_room)
        sword = spawn_item(SWORD, guard)
        for foe in foes:
            fight.set_fighting(foe, guard)
            fight.set_fighting(guard, foe)
            hooks.pulse("violence")
            fight.stop_fighting(foe, True)  # it left
        fight.damage(guard, guard, 30000, "poison", merc.DAM_POISON, False)
        assert kbk(sword).ghostly is ghostly
        corpse_in_room(ghost.in_room).extract()


def test_a_charmed_mob_kills_for_its_master_wherever_it_is(players):
    ghost = players("Ghosta", ghost=True)
    guard, zombie = (spawn_mob(vnum, ghost.in_room) for vnum in (CITYGUARD, ZOMBIE))
    sword, room = spawn_item(SWORD, guard), ghost.in_room
    zombie.master, zombie.affected_by = ghost.instance_id, zombie.affected_by | AffectFlag.CHARM
    room.get(ghost)
    _room(merc.ROOM_VNUM_TEMPLE).put(ghost)
    fight.damage(zombie, guard, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert kbk(sword).ghostly
    corpse_in_room(room).extract()
    zombie.master = None
    zombie.extract(True)


def test_what_is_torn_from_a_mob_and_what_a_spell_makes(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    for ch, ghostly in ((ghost, True), (living, False)):
        guard = spawn_mob(CITYGUARD, ch.in_room)
        sword = spawn_item(SWORD, guard)
        guard.raw_equip(sword, "main_hand")
        guard.wait = 10
        fight.disarm(ch, guard)
        assert sword.in_room is ch.in_room and kbk(sword).ghostly is ghostly and kbk(sword).held is not ghostly
        handler_magic.target_name = ""
        const.skill_table["create spring"].spell_fun("create spring", 50, ch, None, merc.TARGET_NONE)
        spring = next(one for n in ch.in_room.items if (one := instance.items[n]).vnum == merc.OBJ_VNUM_SPRING)
        other = living if ghostly else ghost
        run(other, "drink spring")
        assert ("Your hand passes through it." if ghostly else "That belongs to the living.") in said(other)
        for one in (sword, spring):
            one.extract()
        guard.extract(True)


def test_what_the_living_had_stays_theirs(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    guard = spawn_mob(CITYGUARD, ghost.in_room)
    sword = spawn_item(SWORD, living)
    run(living, "give sword cityguard")
    assert sword.in_living is guard
    kill(ghost, guard)
    assert not kbk(sword).ghostly
    run(ghost, "get all corpse")
    assert ghost.inventory == []
    run(living, "get sword corpse")
    assert sword.in_living is living
    corpse_in_room(ghost.in_room).extract()
    # In a ghost's bag on the floor.
    bag = spawn_item(BAG, ghost)
    run(ghost, "drop bag")
    run(living, "put sword bag")
    for command in ("get sword bag", "get bag"):
        run(ghost, command)
        assert "That belongs to the living." in said(ghost), command
    assert not kbk(sword).ghostly
    run(living, "get sword bag")
    run(ghost, "get bag")
    assert bag.in_living is ghost and sword.in_living is living


def test_what_one_had_before_this_rule(players):
    ch = players("Ghostb")
    sword = spawn_item(SWORD, ch)
    kbk(sword).held = False
    hooks.logged_in(ch)
    assert kbk(sword).held


def test_a_mob_that_picks_up_a_real_one_too_many(players, limit, copies):
    living = players("Ghostb")
    sword = spawn_item(SWORD, living)
    spawn_item(SWORD, living)
    limit(SWORD, copies(SWORD) - 1)
    guard = spawn_mob(CITYGUARD, living.in_room)
    run(living, "give sword cityguard")
    assert not any(kbk(instance.items[n]).ghostly for n in guard.inventory) and guard.inventory and sword
    guard.extract(True)


def test_one_who_waits_at_the_message_of_the_day_counts_once(players, limit, copies, monkeypatch):
    from types import SimpleNamespace

    limit(SWORD, 5)
    start, ch = copies(SWORD), players("Ghostb")
    spawn_item(SWORD, ch)
    hooks.logged_out(ch)
    ch.save(force=True)
    assert copies(SWORD) == start + 1
    ch.remove_from_char_list()
    monkeypatch.setattr(merc, "descriptor_list", [SimpleNamespace(character=ch)])
    assert copies(SWORD) == start + 1
    monkeypatch.undo()
    ch.add_to_char_list()


def test_a_charmed_mob_is_no_way_round(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    sword = spawn_item(SWORD, living)
    run(living, "drop sword")
    zombie = spawn_mob(ZOMBIE, ghost.in_room)
    zombie.master, zombie.affected_by = ghost.instance_id, zombie.affected_by | AffectFlag.CHARM
    run(ghost, "order zombie get sword")
    assert sword.in_room is ghost.in_room
    kbk(sword).ghostly = True
    zombie.master = living.instance_id
    run(living, "order zombie get sword")
    assert sword.in_room is living.in_room
    zombie.master = None
    zombie.extract(True)
    sword.extract()


# --- limits --------------------------------------------------------------------------


def test_what_counts(players, limit, copies):
    limit(SWORD, 3)
    start = copies(SWORD)
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    sword, bag, other = spawn_item(SWORD, living), spawn_item(BAG, living), spawn_item(SWORD, living)
    put_in(bag, other)
    assert copies(SWORD) == start + 2
    floor = spawn_item(SWORD, ghost.in_room)
    assert copies(SWORD) == start + 3
    run(ghost, "get sword")
    assert kbk(floor).ghostly and copies(SWORD) == start + 2
    shelf = spawn_item(SWORD, ghost.in_room)
    shelf.extra_flags |= ExtraFlag.INVENTORY
    assert copies(SWORD) == start + 2
    shelf.extract()
    # One who is away keeps what is its own, also over a restart.
    from rom24 import handler_game

    hooks.logged_out(living)
    living.save(force=True)
    living.extract(True)
    assert copies(SWORD) == start + 2
    copies.__globals__["_away"].cache_clear()
    assert copies(SWORD) == start + 2
    back = handler_pc.Pc.load("Ghostb")
    _room(merc.ROOM_VNUM_TEMPLE).put(back)
    assert copies(SWORD) == start + 2
    back.extract(True)
    handler_pc.retire_pfile("Ghostb")
    assert copies(SWORD) == start and handler_game
    assert sword.instance_id not in instance.items


def _reset(command, vnum, arg3=0, arg4=0):
    from rom24 import world_classes

    return world_classes.Reset(area="Midgaard", command=command, arg1=vnum, arg2=-1, arg3=arg3, arg4=arg4)


def test_a_mob_comes_with_a_ghostly_copy_when_all_are_out(players, limit, copies, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    limit(SWORD, copies(SWORD) + 1)
    guards = [spawn_mob(CITYGUARD, ghost.in_room) for _ in range(3)]
    for guard in guards:
        db.g_e_reset(_reset("E", SWORD, 16), True, 5, guard)
    swords = [guard.get_eq("main_hand") for guard in guards]
    assert [kbk(sword).ghostly for sword in swords] == [False, True, True]
    kill(living, guards[1])  # it crumbles
    assert swords[1].instance_id not in instance.items
    kill(ghost, guards[2])
    run(ghost, "get sword corpse")
    assert swords[2].in_living is ghost
    guards[0].extract(True)
    for number in list(ghost.in_room.items):
        if instance.items[number].item_type == merc.ITEM_CORPSE_NPC:
            instance.items[number].extract()


def test_a_room_and_a_chest_wait_for_a_free_place(limit, copies):
    area = next(a for a in instance.areas.values() if a.name == "Midgaard")
    room = _room(3052)
    one = spawn_item(SWORD, _room(3001))
    limit(SWORD, copies(SWORD))
    before = list(room.items)
    db.o_reset(area, _reset("O", SWORD, 3052), True, 5, None)
    assert list(room.items) == before
    bag = object_creator.create_item(instance.item_templates[BAG], 0)
    room.put(bag)
    db.p_reset(area, _reset("P", SWORD, BAG, 2), True, 5, None)
    assert not bag.inventory
    limit(SWORD, copies(SWORD) + 1)
    db.p_reset(area, _reset("P", SWORD, BAG, 2), True, 5, None)
    assert len(bag.inventory) == 1
    bag.extract()
    one.extract()


def test_a_shop_sells_no_more_than_there_may_be(players, limit, copies, said):
    living = players("Ghostb", room_vnum=SHOP)
    living.gold = 1000
    limit(CAP, copies(CAP) + 1)
    run(living, "buy 2*cap")
    assert "one at a time" in said(living) and living.inventory == []
    run(living, "buy cap")
    assert len(living.inventory) == 1
    run(living, "buy cap")
    assert "That is sold out." in said(living) and len(living.inventory) == 1
