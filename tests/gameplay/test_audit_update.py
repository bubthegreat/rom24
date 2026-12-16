"""Wave 3, Task 15: function-by-function audit of stock update.c, effects.c
and special.c.

Each test pins one divergence the audit found, against the stock C in
.superpowers/ref/rom24b6/src/update.c, effects.c and special.c. The audit
table is docs/superpowers/audits/2026-10-09-update_effects_special-audit.md.

These files have no commands. tests/gameplay/test_audit_update_fuzz.py ticks
update_handler instead of running commands.

The RNG is pinned by monkeypatching game_utils.number_range,
number_percent and number_bits (helpers.pin_bits): the stock functions of
the same names.
Tests that tick limit char_list to their own characters with
helpers.tick_only (instance.characters is in insertion order, oldest
first; stock's char_list is that order reversed, newest first). Every test that ticks
asserts discord stays empty.
"""
import logging
import os
import time

import pytest
from helpers import _room, make_pc, pin_bits, run, spawn_item, spawn_mob, tick_only

from rom24 import (
    fight,
    game_utils,
    handler_game,
    handler_pc,
    instance,
    merc,
    nanny,
    object_creator,
    special,
    update,
)
from rom24.flags import ActFlag, AffectFlag, WearFlag

VOID = 1  # The Void (Limbo area): no exits, no objects, city sector
LIMBO = merc.ROOM_VNUM_LIMBO  # 2, Limbo: one exit up, no objects
TEMPLE_SQUARE = 3005  # outdoors
CITYGUARD = 3068
BREAD = 3011
BAG = 3032
TROLL = 2101  # "a troll gang member", index group GROUP_VNUM_TROLLS
OGRE = 2102  # "an ogre gang member", index group GROUP_VNUM_OGRES


def _gone(*things):
    for thing in things:
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            if thing.instance_id in instance.items:
                thing.extract()
        elif thing.instance_id in instance.characters:
            thing.fighting = None
            thing.extract(True)


def _af(**fields):
    paf = handler_game.AFFECT_DATA()
    paf.where = merc.TO_AFFECTS
    paf.level = 10
    paf.duration = 5
    paf.location = merc.APPLY_NONE
    paf.modifier = 0
    paf.bitvector = 0
    for k, v in fields.items():
        setattr(paf, k, v)
    return paf


def _only(monkeypatch, *chars):
    """char_list holds just these characters (listed oldest first)."""
    tick_only(monkeypatch, *chars)


def _awake_area(monkeypatch, room):
    monkeypatch.setattr(room.in_area, "empty", False)


def _text(pc, start=0):
    return "".join(pc.captured[start:])


# --- mobile_update (update.c 374-460) -----------------------------------------


def test_mobile_update_walks_char_list_newest_first(booted_world, monkeypatch, discord):
    """update.c 382: `for (ch = char_list; ...; ch = ch_next)`. char_list is
    newest first. The port walked instance.characters oldest first."""
    room = _room(VOID)
    older = spawn_mob(CITYGUARD, room)
    newer = spawn_mob(CITYGUARD, room)
    ran = []
    monkeypatch.setitem(special.spec_table, "spec_test", lambda npc: ran.append(npc) or True)
    for mob in (older, newer):
        mob.spec_fun = "spec_test"
    _awake_area(monkeypatch, room)
    _only(monkeypatch, older, newer)
    try:
        update.npc_update()

        assert ran == [newer, older]
        assert discord.drain() == []
    finally:
        _gone(older, newer)


def test_mobile_update_rolls_for_scavenging_only_when_the_floor_has_objects(
    booted_world, monkeypatch, discord
):
    """update.c 412-414: `IS_SET(ch->act, ACT_SCAVENGER) &&
    ch->in_room->contents != NULL && number_bits(6) == 0`. On an empty floor
    stock never draws number_bits(6). The port tested `items is not None`,
    which is always true, so it drew one anyway and moved the RNG on."""
    room = _room(VOID)
    assert room.items == ()
    mob = spawn_mob(CITYGUARD, room)
    mob.spec_fun = None
    mob.act |= ActFlag.SCAVENGER
    mob.act &= ~ActFlag.SENTINEL
    draws = []
    pin_bits(monkeypatch, lambda n: draws.append(n) or 1)
    _awake_area(monkeypatch, room)
    _only(monkeypatch, mob)
    try:
        update.npc_update()

        assert draws == [3]  # only the wander roll, number_bits(3) (update.c 442)
        assert discord.drain() == []
    finally:
        _gone(mob)


def test_mobile_update_scavenger_takes_the_first_most_valuable_object(
    booted_world, monkeypatch, discord
):
    """update.c 412-436: on number_bits(6) == 0 a scavenger walks the floor
    (newest first) and keeps the first takeable, lootable object whose cost
    beats the best so far (`obj->cost > max`, max starting at 1). Then
    obj_from_room, obj_to_char and "$n gets $p."."""
    room = _room(VOID)
    watcher = make_pc(name="Auditupdscav", room_vnum=VOID)
    mob = spawn_mob(CITYGUARD, room)
    mob.spec_fun = None
    mob.act |= ActFlag.SCAVENGER | ActFlag.SENTINEL
    older = spawn_item(BREAD, room)
    newer = spawn_item(BREAD, room)
    heavy = spawn_item(BREAD, room)
    free = spawn_item(BREAD, room)
    older.cost = newer.cost = 80
    heavy.cost = 500
    heavy.wear_flags &= ~WearFlag.TAKE  # not takeable: skipped
    free.cost = 1  # not above max (1): skipped
    newer.short_descr = "the newer loaf"
    draws = []
    pin_bits(monkeypatch, lambda n: draws.append(n) or (0 if n == 6 else 1))
    _awake_area(monkeypatch, room)
    _only(monkeypatch, mob)
    try:
        update.npc_update()

        assert draws == [6]  # only the scavenge roll, number_bits(6) (update.c 412); the mob is SENTINEL, so no wander roll
        assert newer.instance_id in mob.inventory
        assert older.instance_id in room.items
        assert "The cityguard gets the newer loaf." in _text(watcher)
        assert discord.drain() == []
    finally:
        _gone(mob, watcher, older, newer, heavy, free)


@pytest.mark.parametrize(
    "start, door, end",
    [
        (TEMPLE_SQUARE, merc.DIR_SOUTH, 3014),  # an open exit to a plain room
        (LIMBO, merc.DIR_UP, LIMBO),  # up leads to the Temple of Mota: NO_MOB
    ],
)
def test_mobile_update_wanders_through_an_open_exit(
    booted_world, monkeypatch, discord, start, door, end
):
    """update.c 440-457: a mob that is not SENTINEL, on number_bits(3) == 0,
    takes door = number_bits(5) when it is 0-5 and its exit is open, not
    into a NO_MOB room, and allowed by STAY_AREA, OUTDOORS and INDOORS:
    move_char."""
    room = _room(start)
    mob = spawn_mob(CITYGUARD, room)
    mob.spec_fun = None
    mob.act &= ~(ActFlag.SENTINEL | ActFlag.SCAVENGER | ActFlag.STAY_AREA | ActFlag.OUTDOORS | ActFlag.INDOORS)
    draws = []
    pin_bits(monkeypatch, lambda n: draws.append(n) or {3: 0, 5: door}[n])
    _awake_area(monkeypatch, room)
    _only(monkeypatch, mob)
    try:
        update.npc_update()

        assert draws == [3, 5]  # the wander roll, then the door roll (update.c 442-443)
        assert mob.in_room.vnum == end
        assert discord.drain() == []
    finally:
        _gone(mob)


# --- char_update (update.c 607-840) -------------------------------------------


def test_char_update_walks_char_list_newest_first(booted_world, monkeypatch, discord):
    """update.c 621: the main loop walks char_list, newest first."""
    older = make_pc(name="Auditupdold", room_vnum=VOID)
    newer = make_pc(name="Auditupdnew", room_vnum=VOID)
    older.hit = newer.hit = 1
    seen = []
    monkeypatch.setattr(update, "hit_gain", lambda ch: seen.append(ch) or 0)
    monkeypatch.setattr(update, "save_number", 5)
    _only(monkeypatch, older, newer)
    try:
        update.char_update()

        assert seen == [newer, older]
        assert discord.drain() == []
    finally:
        _gone(older, newer)


def test_char_update_sends_a_mob_out_of_its_zone_home(booted_world, monkeypatch, discord):
    """update.c 634-643: an NPC whose zone is not its room's area, with no
    descriptor, not fighting and not charmed, on number_percent() < 5:
    "$n wanders on home." and extract_char. Its tick ends there."""
    watcher = make_pc(name="Auditupdhome", room_vnum=VOID)
    mob = spawn_mob(CITYGUARD, _room(VOID))
    mob.zone = _room(3001).area  # Midgaard, not Limbo
    assert mob.zone != mob.in_room.area
    gains = []
    monkeypatch.setattr(update, "hit_gain", lambda ch: gains.append(ch) or 0)
    mob.hit = 1
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: a)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)
    monkeypatch.setattr(update, "save_number", 5)
    _only(monkeypatch, mob)
    try:
        update.char_update()

        assert mob.instance_id not in instance.characters
        assert "The cityguard wanders on home." in _text(watcher)
        assert gains == []
        assert discord.drain() == []
    finally:
        _gone(mob, watcher)


@pytest.mark.parametrize(
    "position, hit, regains",
    [
        (merc.POS_MORTAL, -7, False),
        (merc.POS_INCAP, -4, False),
        (merc.POS_STUNNED, -1, True),
    ],
)
def test_char_update_regains_only_at_stunned_or_better(
    booted_world, monkeypatch, discord, position, hit, regains
):
    """update.c 631-657: the hit, mana and move gains sit inside
    `if (ch->position >= POS_STUNNED)`. The port ran them for every
    position, so an incapacitated or mortally wounded character healed."""
    pc = make_pc(name="Auditupdhurt", room_vnum=VOID)
    pc.position = position
    pc.hit = hit
    pc.mana = pc.move = 0
    gains = []
    for name in ("hit_gain", "mana_gain", "move_gain"):
        monkeypatch.setattr(update, name, lambda ch, name=name: gains.append(name) or 0)
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: b)  # INCAP: no bleed roll
    monkeypatch.setattr(update, "save_number", 5)
    _only(monkeypatch, pc)
    try:
        update.char_update()

        assert gains == (["hit_gain", "mana_gain", "move_gain"] if regains else [])
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize(
    "durations, messages",
    [
        ((0, 0), 1),  # one spell's two affects: only the last one tells
        ((0, 5), 1),  # the next one of the type still runs: stock tells
        ((5, 0), 1),  # the last in the list: paf_next is NULL
        ((0, -1), 0),  # the next one of the type is permanent: no word
    ],
)
def test_char_update_wear_off_message_follows_paf_next(
    booted_world, monkeypatch, discord, durations, messages
):
    """update.c 720-730: the msg_off goes out when `paf_next == NULL ||
    paf_next->type != paf->type || paf_next->duration > 0`. It reads only
    the NEXT affect in the list. The port instead looked for any other
    affect of the type with duration > 0, so a two-affect spell such as
    bless said "You feel less righteous." twice, and a lasting second cast
    hid the message."""
    pc = make_pc(name="Auditupdbless", room_vnum=VOID)
    first, second = durations
    # affect_to_char puts each new affect at the head: add the second first.
    pc.affect_add(_af(type="bless", duration=second, location=merc.APPLY_SAVES, modifier=-1))
    pc.affect_add(_af(type="bless", duration=first, location=merc.APPLY_HITROLL, modifier=1))
    monkeypatch.setattr(update, "save_number", 5)
    _only(monkeypatch, pc)
    try:
        update.char_update()

        assert _text(pc).count("You feel less righteous.") == messages
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize(
    "fileno, save_number, saved",
    [(7, 6, True), (37, 6, True), (7, 27, False), (8, 6, False)],
)
def test_char_update_autosaves_on_the_descriptors_turn(
    booted_world, monkeypatch, discord, fileno, save_number, saved
):
    """update.c 824-836: `if (ch->desc != NULL && ch->desc->descriptor % 30
    == save_number) save_char_obj(ch);` after save_number moves on. Each
    connection saves on its own tick of thirty. The port saved every player
    on the tick where save_number was 28."""
    pc = make_pc(name="Auditupdsave", room_vnum=VOID)
    pc.desc.fileno = fileno
    calls = []
    monkeypatch.setattr(pc, "save", lambda **kw: calls.append(kw))
    monkeypatch.setattr(update, "save_number", save_number)
    _only(monkeypatch, pc)
    try:
        update.char_update()

        assert calls == ([{"force": True}] if saved else [])
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_char_update_keeps_one_characters_autosave_trouble_inside_its_guard(
    booted_world, monkeypatch, discord
):
    """The closing walk (update.c 824-836) reads each character's descriptor.
    A failure there for one character is caught by that character's
    boundary.guard, so the walk goes on: the next character still saves
    and ch_quit still quits. The descriptor read sat outside the guard, so
    one bad descriptor stopped char_update."""
    older = make_pc(name="Auditupdgood", room_vnum=VOID)
    newer = make_pc(name="Auditupdbad", room_vnum=VOID)
    newer.desc.fileno = None  # `None % 30` raises TypeError
    older.desc.fileno = 6
    calls = []
    monkeypatch.setattr(older, "save", lambda **kw: calls.append(kw))
    monkeypatch.setattr(update, "save_number", 5)
    _only(monkeypatch, older, newer)
    try:
        update.char_update()

        assert calls == [{"force": True}]
        [post] = discord.drain()
        assert "subsystem=autosave" in post
    finally:
        _gone(older, newer)


def _pfile(pc):
    return os.path.join(handler_pc.pfile_dir(pc.name), "player.json")


def test_gain_exp_saves_the_new_level_even_right_after_a_save(booted_world, discord):
    """update.c 136: gain_exp calls save_char_obj for each level, and stock
    never skips a save. Pc.save skips one within SAVE_LIMITER of the last
    unless forced, so a level gained soon after an autosave was not
    written."""
    pc = make_pc(name="Auditupdlevel", room_vnum=VOID, level=1)
    try:
        pc._last_saved = time.time()  # it just saved
        pc.exp = pc.exp_per_level(pc.points) * 2 - 1
        assert not os.path.exists(_pfile(pc))

        update.gain_exp(pc, 1)

        assert pc.level == 2
        assert os.path.exists(_pfile(pc))
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_idling_into_the_void_saves_even_right_after_a_save(booted_world, monkeypatch, discord):
    """update.c 694-695: `if (ch->level > 1) save_char_obj(ch);` before the
    move to limbo. Stock never skips it."""
    pc = make_pc(name="Auditupdidle", room_vnum=VOID, level=5)
    pc._last_saved = time.time()
    pc.timer = 11
    monkeypatch.setattr(update, "save_number", 5)
    _only(monkeypatch, pc)
    try:
        update.char_update()

        assert pc.in_room.vnum == LIMBO
        assert os.path.exists(_pfile(pc))
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_mob_killed_by_its_own_poison_tick_leaves_cleanly(booted_world, monkeypatch, discord):
    """update.c 793-807 calls damage(ch, ch, ...) for poison. When that kills
    a mob, raw_kill extracts it. Stock fight.c 908-909 then tests
    `!IS_NPC(ch)` before it reads ch->in_room for autoloot, so a mob that
    killed itself stops there. The port read ch.in_room first: None for the
    extracted mob, so AttributeError (found by the Task 15 tick fuzz)."""
    room = _room(VOID)
    mob = spawn_mob(CITYGUARD, room, level=10)
    mob.affect_add(
        _af(type="poison", level=20, bitvector=AffectFlag.POISON, location=merc.APPLY_STR, modifier=-1)
    )
    mob.position, mob.hit = merc.POS_MORTAL, -9
    monkeypatch.setattr(update, "save_number", 5)
    _only(monkeypatch, mob)
    items_before = set(room.items)
    try:
        update.char_update()

        assert mob.instance_id not in instance.characters
        # death_cry may also drop a body part (fight.c death_cry's
        # number_bits(4) roll), so look at the corpses only.
        corpses = [
            instance.items[i]
            for i in set(room.items) - items_before
            if instance.items[i].item_type in (merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC)
        ]
        assert [c.item_type for c in corpses] == [merc.ITEM_CORPSE_NPC]
        assert discord.drain() == []
    finally:
        _gone(mob)
        _gone(*(instance.items[i] for i in set(room.items) - items_before if i in instance.items))


# --- obj_update (update.c 849-985) --------------------------------------------


def test_obj_update_walks_object_list_newest_first(booted_world, discord):
    """update.c 855: `for (obj = object_list; ...)`, newest first. Two loaves
    that decay on the same tick crumble newest first."""
    room = _room(VOID)
    watcher = make_pc(name="Auditupdwatch", room_vnum=VOID)
    older = spawn_item(BREAD, room)
    newer = spawn_item(BREAD, room)
    older.short_descr = "the older loaf"
    newer.short_descr = "the newer loaf"
    older.timer = newer.timer = 1
    try:
        update.item_update()

        out = _text(watcher)
        assert out.index("The newer loaf decomposes.") < out.index("The older loaf decomposes.")
        assert discord.drain() == []
    finally:
        _gone(watcher, older, newer)


@pytest.mark.parametrize("bag_is_newer", [False, True])
def test_obj_update_skips_an_object_its_container_took_with_it(
    booted_world, discord, bag_is_newer
):
    """update.c 855-860 and 981: extract_obj takes a container's contents
    with it, and they leave object_list, so the walk never reaches them.
    A bag and the loaf in it both decay on one tick. The port reached the
    extracted loaf (from its snapshot) and extracted it a second time,
    which raised and stopped the whole object walk."""
    room = _room(VOID)
    watcher = make_pc(name="Auditupdbag", room_vnum=VOID)
    if bag_is_newer:
        loaf = spawn_item(BREAD, room)
        bag = spawn_item(BAG, room)
        room.get(loaf)
        bag.put(loaf)
    else:
        bag = spawn_item(BAG, room)
        loaf = spawn_item(BREAD, bag)
    bag.timer = loaf.timer = 1
    try:
        update.item_update()

        assert bag.instance_id not in instance.items
        assert loaf.instance_id not in instance.items
        out = _text(watcher)
        assert out.count("A bag crumbles into dust.") == 1
        assert "decomposes" not in out  # a loaf in a bag decays unseen
        assert discord.drain() == []
    finally:
        _gone(watcher, bag, loaf)


def test_obj_update_wear_off_on_a_carried_object_tells_only_the_carrier(booted_world, discord):
    """update.c 880-892: msg_obj goes to obj->carried_by (TO_CHAR), or to the
    room when obj->in_room is set. A carried object has no in_room in stock.
    The port's item.in_room walks up to the carrier's room, so the carrier
    got the line twice and the room saw it too."""
    room = _room(VOID)
    carrier = make_pc(name="Auditupdcarry", room_vnum=VOID)
    bystander = make_pc(name="Auditupdby", room_vnum=VOID)
    loaf = spawn_item(BREAD, carrier)
    loaf.short_descr = "the loaf"
    loaf.affected.insert(0, _af(where=merc.TO_OBJECT, type="bless", duration=0))
    try:
        update.item_update()

        assert _text(carrier).count("The loaf's holy aura fades.") == 1
        assert "holy aura" not in _text(bystander)
        assert discord.drain() == []
    finally:
        _gone(carrier, bystander, loaf)
    assert room.items == ()


@pytest.mark.parametrize(
    "durations, messages",
    [((0, 0), 1), ((0, 5), 1), ((5, 0), 1), ((0, -1), 0)],
)
def test_obj_update_wear_off_message_follows_paf_next(booted_world, discord, durations, messages):
    """update.c 876-893: the same paf_next rule as char_update, for msg_obj."""
    room = _room(VOID)
    watcher = make_pc(name="Auditupdobjaf", room_vnum=VOID)
    loaf = spawn_item(BREAD, room)
    loaf.short_descr = "the loaf"
    first, second = durations
    loaf.affected.insert(0, _af(where=merc.TO_OBJECT, type="bless", duration=second))
    loaf.affected.insert(0, _af(where=merc.TO_OBJECT, type="bless", duration=first))
    try:
        update.item_update()

        assert _text(watcher).count("The loaf's holy aura fades.") == messages
        assert discord.drain() == []
    finally:
        _gone(watcher, loaf)


def _float_bag(wearer):
    bag = spawn_item(BAG, wearer)
    bag.wear_flags |= WearFlag.FLOAT
    wearer.equip(bag, to_loc="float")
    assert bag.equipped_to == "float"
    return bag


@pytest.mark.parametrize("where", ["room", "carried", "in a container", "nowhere", "floating", "floating, no room"])
def test_obj_update_spills_what_a_decaying_corpse_or_float_holds(booted_world, discord, where):
    """update.c 951-978: a PC corpse, or an object worn floating, spills its
    contents when it decays: into the object it is in; when carried, a
    floating one to the carrier's room (extracted when the carrier has no
    room) and anything else to the carrier; with no room at all,
    extracted; otherwise to its room."""
    room = _room(VOID)
    pc = make_pc(name="Auditupdspill", room_vnum=VOID)
    made = [pc]
    if where == "floating":
        outer = _float_bag(pc)
    elif where == "floating, no room":
        mob = spawn_mob(CITYGUARD, room)
        made.append(mob)
        outer = _float_bag(mob)
        room.get(mob)  # a carrier in no room
    else:
        outer = object_creator.create_item(instance.item_templates[merc.OBJ_VNUM_CORPSE_PC], 0)
        outer.short_descr = "the corpse of Nobody"
        holder = {"room": room, "carried": pc, "in a container": None, "nowhere": None}[where]
        if where == "in a container":
            holder = spawn_item(BAG, room)
            made.append(holder)
        if holder is not None:
            holder.put(outer)
    sword = spawn_item(merc.OBJ_VNUM_SCHOOL_SWORD, outer)
    made += [outer, sword]
    outer.timer = 1
    try:
        update.item_update()

        assert outer.instance_id not in instance.items
        if where in ("nowhere", "floating, no room"):
            assert sword.instance_id not in instance.items
        else:
            expected = {
                "room": room,
                "carried": pc,
                "in a container": made[1] if where == "in a container" else None,
                "floating": room,
            }[where]
            assert sword.instance_id in expected.inventory
        if where == "floating":
            text = "flickers and vanishes, spilling its contents on the floor."
            assert text in _text(pc)
        assert discord.drain() == []
    finally:
        _gone(*made)


# --- aggr_update (update.c 1003-1071) -----------------------------------------


def test_aggr_update_walks_char_list_newest_first(booted_world, monkeypatch, discord):
    """update.c 1013: the outer loop walks char_list, newest first. Two
    players in two rooms, each with an aggressive mob: the newer player's
    mob attacks first."""
    older = make_pc(name="Auditupdaggold", room_vnum=VOID)
    newer = make_pc(name="Auditupdaggnew", room_vnum=LIMBO)
    mob_old = spawn_mob(CITYGUARD, _room(VOID), level=10)
    mob_new = spawn_mob(CITYGUARD, _room(LIMBO), level=10)
    for mob in (mob_old, mob_new):
        mob.act |= ActFlag.AGGRESSIVE
        mob.act &= ~ActFlag.WIMPY
    attacks = []
    monkeypatch.setattr(fight, "multi_hit", lambda ch, victim, dt: attacks.append((ch, victim)))
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: b)
    pin_bits(monkeypatch, lambda width: 1)  # number_bits(1) != 0 (update.c 1037)
    _awake_area(monkeypatch, _room(VOID))
    _only(monkeypatch, older, mob_old, newer, mob_new)
    try:
        update.aggr_update()

        assert attacks == [(mob_new, newer), (mob_old, older)]
        assert discord.drain() == []
    finally:
        _gone(older, newer, mob_old, mob_new)


# --- weather_update (update.c 467-600) ----------------------------------------


@pytest.fixture
def _clock(monkeypatch):
    for info in (handler_game.time_info, handler_game.weather_info):
        for field, value in vars(info).items():
            monkeypatch.setattr(info, field, value)


def test_weather_reaches_a_switched_immortal_through_the_descriptor(
    booted_world, monkeypatch, discord, _clock
):
    """update.c 590-596: the message goes to each playing descriptor's
    d->character. A switched immortal's descriptor holds the mob, so the
    mob (outdoors and awake) hears it. The port walked instance.players
    with a descriptor, which skips the switched immortal (desc moved to
    the mob) and never sees the mob."""
    imm = make_pc(name="Auditupdimm", room_vnum=VOID, level=60)
    mob = spawn_mob(CITYGUARD, _room(TEMPLE_SQUARE))
    mob.name = "auditupdbody"
    d = imm.desc
    d.is_connected = lambda state: state is nanny.con_playing
    monkeypatch.setattr(merc, "descriptor_list", [d])
    try:
        run(imm, "switch auditupdbody")
        assert d.character is mob
        monkeypatch.setattr(handler_game.time_info, "hour", 4)

        update.weather_update()

        assert "The day has begun." in _text(imm)
        assert discord.drain() == []
    finally:
        if mob.desc is not None:
            mob.interpret("return")
        _gone(mob, imm)


def test_weather_bad_sky_is_logged_as_a_bug(booted_world, monkeypatch, caplog, _clock):
    """update.c 532-536: an unknown sky calls bug(), which goes to the log,
    and the sky becomes SKY_CLOUDLESS. The port printed to stdout."""
    monkeypatch.setattr(handler_game.weather_info, "sky", 99)
    monkeypatch.setattr(merc, "descriptor_list", [])
    with caplog.at_level(logging.ERROR, logger="rom24.update"):
        update.weather_update()

    assert handler_game.weather_info.sky == merc.SKY_CLOUDLESS
    assert "Weather_update: bad sky 99." in caplog.text


def test_gain_exp_logs_the_new_level(booted_world, caplog, discord):
    """update.c 131-132: log_string("%s gained level %d"). The port printed
    to stdout instead of the log."""
    pc = make_pc(name="Auditupdlog", room_vnum=VOID, level=1)
    try:
        pc.exp = pc.exp_per_level(pc.points) * 2
        with caplog.at_level(logging.INFO, logger="rom24.update"):
            update.gain_exp(pc, 0)

        assert "Auditupdlog gained level 2" in caplog.text
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- special.c ----------------------------------------------------------------


def test_spec_cast_undead_with_no_victim_picked_does_nothing(booted_world, monkeypatch, discord):
    """special.c 682-690: when no fighter passes number_bits(2) == 0, the
    loop ends with victim NULL and the function returns FALSE. The port
    never set victim before the loop, so this raised UnboundLocalError on
    3 of 4 rounds for every fighting spec_cast_undead mob (39 in the
    areas)."""
    room = _room(VOID)
    pc = make_pc(name="Auditupdundead", room_vnum=VOID, level=10)
    mob = spawn_mob(CITYGUARD, room, level=20)
    mob.fighting, pc.fighting = pc, mob
    mob.position = pc.position = merc.POS_FIGHTING
    pin_bits(monkeypatch, lambda width: (1 << width) - 1)  # number_bits(2) is never 0
    try:
        assert special.spec_cast_undead(mob) is False
        assert discord.drain() == []
    finally:
        mob.fighting = pc.fighting = None
        _gone(mob, pc)


def test_spec_thief_rolls_twice_when_the_first_roll_is_smaller(booted_world, monkeypatch, discord):
    """special.c 1028 and 1032: `UMIN(number_range(1,20), ch->level/2)`.
    UMIN is a macro (merc.h 1801), `((a) < (b) ? (a) : (b))`, so the roll
    runs again when the first one is the smaller. A level 20 thief (level/2
    is 10) rolling 3 then 15 takes 15% of the gold, not 3%."""
    room = _room(VOID)
    victim = make_pc(name="Auditupdmark", room_vnum=VOID, level=10)
    victim.gold, victim.silver = 1000, 2000
    thief = spawn_mob(CITYGUARD, room, level=20)
    thief.gold = thief.silver = 0
    draws = []
    pin_bits(monkeypatch, lambda width: draws.append(width) or 0)  # number_bits(5) == 0: try this victim (special.c 1014)
    rolls = {
        (0, 20): [5],  # not caught
        (1, 20): [3, 15, 4, 12],  # gold: 3 < 10, so roll again: 15; silver: 4, 12
    }
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: rolls[(a, b)].pop(0))
    try:
        assert special.spec_thief(thief) is True

        assert draws == [5]  # the one number_bits(5) roll that picks this victim (special.c 1014)
        assert (victim.gold, thief.gold) == (1000 - 150, 150)
        assert (victim.silver, thief.silver) == (2000 - 240, 240)
        assert all(not left for left in rolls.values())
        assert discord.drain() == []
    finally:
        _gone(thief, victim)


@pytest.mark.parametrize(
    "spec, attacker_vnum, target_vnum",
    [
        ("spec_troll_member", TROLL, OGRE),  # special.c 145
        ("spec_ogre_member", OGRE, TROLL),  # special.c 204
    ],
)
def test_spec_gang_member_reads_the_index_group(
    booted_world, monkeypatch, discord, spec, attacker_vnum, target_vnum
):
    """special.c 145 and 204: `vch->pIndexData->group == GROUP_VNUM_OGRES`
    (TROLLS for an ogre). The index group, not the mob's own: `mset <mob>
    group` changes only the mob's. The port read the mob's own group."""
    room = _room(VOID)
    attacker = spawn_mob(attacker_vnum, room, level=10)
    target = spawn_mob(target_vnum, room, level=5)
    target.group = 0  # as after "mset <target> group 0"
    attacks = []
    monkeypatch.setattr(fight, "multi_hit", lambda ch, victim, dt: attacks.append((ch, victim)))
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: a)
    try:
        assert special.spec_table[spec](attacker) is True
        assert attacks == [(attacker, target)]
        assert discord.drain() == []
    finally:
        _gone(attacker, target)
