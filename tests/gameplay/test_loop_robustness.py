"""Task 23: loop and attribute robustness (found during Tasks 20-21).

Equipment model (Task 20): a worn item lives in ``ch.inventory`` exactly
once; a slot in ``ch.equipped`` holding its id marks it worn.
``item.equipped_to`` reads the slot name back from the character, or None
when the item cannot resolve its wearer. ``Living.get`` unequips first.

Pets are extracted with their owner: any character's ``extract()`` calls
``handler_ch.nuke_pets(self)`` first, which always extracts the pet with
``fPull=True`` (true removal from ``instance.characters``), regardless of
whether the owner itself is truly removed (an NPC) or just moved to the
death room (a PC). A loop that snapshots a room's people (or walks
``instance.characters`` directly) and then resolves each id can meet an id
that an earlier step in the very same loop already extracted.

1. Loops over ``<room>.people`` that resolve ``instance.characters[id]``
   unconditionally must use ``.get(id)`` and skip a missing id (stock frees
   and skips). ``spell_earthquake`` instead walks ``instance.characters``
   directly without a snapshot, so a kill mid-loop raises
   ``RuntimeError: dictionary changed size during iteration``; it needs a
   list() snapshot plus the same skip-if-missing guard.
2. ``living.py Living.raw_equip`` tested ``"main_hand" in item.equipped_to``,
   a substring check that raises ``TypeError`` once ``equipped_to`` is
   ``None`` (e.g. the equipper not yet resolvable through
   ``item.environment``). Task 20's model makes ``equipped_to`` a single
   slot name or ``None``; an equality check is what stock's single-slot
   WEAR_WIELD comparison means, and never raises on ``None``.
3. ``spell_remove_curse`` (character branch) and the dead legacy
   ``save.fwrite_obj`` both read ``.contents``, which does not exist on
   Living or on Items; stock iterates ``victim->carrying``, which under this
   port's Task 20 model is ``victim.inventory``/``victim.items``, and the
   port's objects expose ``.inventory``, not ``.contents``.
"""
from helpers import _room, make_pc, pin_bits, pin_range, run, spawn_item, spawn_mob

from rom24 import const, fight, handler_ch, handler_magic, instance, merc
from rom24.flags import ActFlag, AffectFlag, ExtraFlag, OffFlag, RoomFlag, WeaponFlag

ROOM = 3001
PET_VNUM = 3062  # a fido
VEST = merc.OBJ_VNUM_SCHOOL_VEST
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD


def _empty_room():
    """A room with nobody and nothing in it, so a test's own people land
    at known indices in ``room.people`` (the session-scoped world has
    resets standing in plenty of rooms already), and a test's ``purge``
    destroys no boot-world object (it once purged object 3135)."""
    return next(
        room.vnum
        for room in instance.rooms.values()
        if 3000 <= room.vnum < 3100
        and not room.people
        and not room.items
        and not room.room_flags & RoomFlag.SAFE
    )


def _gone(ch):
    if ch.instance_id in instance.characters:
        ch.extract(True)


def _give_pet(pc, pet=None):
    """A charmed follower set as ``pc.pet``. Stock char_to_room prepends, so
    a room's people list is newest-first: a new pet sorts BEFORE everyone
    already in the room. To have the pet sort after its owner, spawn it in
    the room before the owner arrives and pass it in as ``pet``."""
    if pet is None:
        pet = spawn_mob(PET_VNUM, pc.in_room)
    pet.act |= ActFlag.PET
    pet.affected_by |= AffectFlag.CHARM
    handler_ch.add_follower(pet, pc)
    pet.leader = pc.instance_id
    pc.pet = pet.instance_id
    return pet


# --- 1. room.people loops that can kill/extract mid-loop -------------------


def test_check_assist_survives_an_assister_killing_a_pet_owner_mid_loop(
    booted_world, discord, monkeypatch
):
    """Stock fight.c check_assist: an NPC with ASSIST_ALL can kill the
    character its ally is fighting. If that victim's pet sorts later in the
    room's people snapshot than the assister, the next iteration's
    ``instance.characters[rch_id]`` must not crash. Driven through
    ``fight.violence_update()`` so the real ``boundary.guard`` is exercised."""
    room = _empty_room()
    # Newest-first people list: arrive in the reverse of the wanted order.
    pet = spawn_mob(PET_VNUM, _room(room))
    victim = make_pc(name="Assistvictim", room_vnum=room, level=10)
    _give_pet(victim, pet)
    helper = spawn_mob(PET_VNUM, _room(room), level=10)
    helper.off_flags |= OffFlag.ASSIST_ALL
    attacker = spawn_mob(PET_VNUM, _room(room), level=10)

    assert list(attacker.in_room.people) == [
        attacker.instance_id,
        helper.instance_id,
        victim.instance_id,
        pet.instance_id,
    ]

    attacker.fighting = victim
    victim.fighting = attacker

    pin_range(monkeypatch, lambda a, b: b)
    pin_bits(monkeypatch, lambda width: (1 << width) - 1)  # assist: number_bits(1) != 0 (fight.c 156)
    monkeypatch.setattr(
        fight,
        "multi_hit",
        lambda ch, v, dt: fight.raw_kill(v) if ch is helper else None,
    )
    # Creation (insertion) order, as the live dict has it: stock char_list
    # is this reversed, and check_assist's target loop walks char_list from
    # the room's first person (fight.c check_assist: vch = vch->next).
    monkeypatch.setattr(
        instance,
        "characters",
        {c.instance_id: c for c in (pet, victim, helper, attacker)},
    )
    try:
        fight.violence_update()

        assert pet.instance_id not in instance.characters
        assert discord.drain() == []
    finally:
        monkeypatch.undo()
        for ch in (pet, victim, helper, attacker):
            if ch.instance_id in instance.global_instances:
                _gone(ch)
            else:
                instance.characters.pop(ch.instance_id, None)


def test_purge_room_survives_an_owner_being_purged_before_its_pet(booted_world):
    """do_purge's room branch (no argument) extracts every NPC in the room.
    If one of them owns a pet (nuke_pets on extract) that sorts later in the
    room, the loop must not crash resolving the pet's already-extracted id."""
    room = _room(_empty_room())
    # Newest-first people list: arrive in the reverse of the wanted order.
    pet = spawn_mob(PET_VNUM, room)
    owner = spawn_mob(PET_VNUM, room)
    owner.pet = pet.instance_id
    purger = make_pc(name="Purgeroom", room_vnum=room.vnum, level=merc.MAX_LEVEL)

    assert list(purger.in_room.people) == [
        purger.instance_id,
        owner.instance_id,
        pet.instance_id,
    ]
    try:
        run(purger, "purge")

        assert owner.instance_id not in instance.characters
        assert pet.instance_id not in instance.characters
    finally:
        _gone(purger)


def test_brandish_survives_a_target_dying_mid_loop(booted_world, monkeypatch):
    """do_brandish's area loop invokes the staff's spell on every matching
    character in the room. If invoking it on one victim kills them (and
    their pet, sorted later in the room), the loop must not crash resolving
    the pet's id."""
    room = _empty_room()
    # Newest-first people list: arrive in the reverse of the wanted order.
    pet = spawn_mob(PET_VNUM, _room(room))
    victim = make_pc(name="Brandishvictim", room_vnum=room, level=10)
    _give_pet(victim, pet)
    caster = make_pc(name="Brandisher", room_vnum=room, level=50)
    staff = spawn_item(SWORD, caster)
    staff.item_type = merc.ITEM_STAFF
    staff.weapon_flags &= ~WeaponFlag.TWO_HANDED
    staff.value = [50, 0, 3, "armor", 0]
    caster.raw_equip(staff, "held")

    assert list(caster.in_room.people) == [
        caster.instance_id,
        victim.instance_id,
        pet.instance_id,
    ]

    pin_range(monkeypatch, lambda a, b: a)  # staves check succeeds
    monkeypatch.setattr(caster, "get_skill", lambda name: 100)
    monkeypatch.setattr(
        handler_magic,
        "obj_cast_spell",
        lambda sn, lvl, ch, vch, obj: fight.raw_kill(vch) if vch is victim else None,
    )
    try:
        caster.do_brandish("")

        assert pet.instance_id not in instance.characters
    finally:
        _gone(caster)
        if victim.instance_id in instance.characters:
            _gone(victim)


def test_mob_hit_area_attack_survives_a_victim_dying_mid_loop(booted_world, monkeypatch):
    """fight.mob_hit's OFF_AREA_ATTACK loop hits every other character
    fighting the attacker. If one hit kills a victim whose pet sorts later
    in the room, the loop must not crash resolving the pet's id."""
    room = _empty_room()
    # Newest-first people list: arrive in the reverse of the wanted order.
    pet = spawn_mob(PET_VNUM, _room(room))
    side_target = make_pc(name="Areaside", room_vnum=room, level=10)
    _give_pet(side_target, pet)
    main_target = make_pc(name="Areamain", room_vnum=room, level=10)
    brute = spawn_mob(PET_VNUM, _room(room), level=30)
    brute.off_flags |= OffFlag.AREA_ATTACK
    main_target.fighting = brute
    side_target.fighting = brute
    brute.fighting = main_target

    assert list(brute.in_room.people) == [
        brute.instance_id,
        main_target.instance_id,
        side_target.instance_id,
        pet.instance_id,
    ]

    monkeypatch.setattr(
        fight,
        "one_hit",
        lambda ch, v, dt: fight.raw_kill(v) if v is side_target else None,
    )
    # Creation (insertion) order, as the live dict has it: stock char_list
    # is this reversed, and the area attack walks char_list from the room's
    # first person (fight.c mob_hit: vch_next = vch->next).
    monkeypatch.setattr(
        instance,
        "characters",
        {c.instance_id: c for c in (pet, side_target, main_target, brute)},
    )
    try:
        fight.mob_hit(brute, main_target, merc.TYPE_UNDEFINED)

        assert pet.instance_id not in instance.characters
    finally:
        for ch in (pet, side_target, main_target, brute):
            if ch.instance_id in instance.global_instances:
                _gone(ch)
            else:
                instance.characters.pop(ch.instance_id, None)


def test_earthquake_survives_a_pet_owner_dying_mid_loop(booted_world, monkeypatch):
    """spell_earthquake walks instance.characters.values() directly (no
    snapshot). Killing a victim mid-loop extracts their pet and mutates the
    dict being iterated, which must not raise RuntimeError."""
    caster = spawn_mob(PET_VNUM, _room(ROOM), level=53)
    victim = make_pc(name="Quakevictim", room_vnum=ROOM, level=10)
    pet = _give_pet(victim)

    monkeypatch.setattr(fight, "is_safe_spell", lambda a, b, c: False)
    monkeypatch.setattr(
        fight,
        "damage",
        lambda a, v, dam, sn, dtype, show: fight.raw_kill(v) if v is victim else True,
    )
    monkeypatch.setattr(
        instance, "characters", {c.instance_id: c for c in (caster, victim, pet)}
    )
    try:
        const.skill_table["earthquake"].spell_fun(
            "earthquake", 53, caster, None, merc.TARGET_NONE
        )

        assert pet.instance_id not in instance.characters
    finally:
        for ch in (pet, victim, caster):
            if ch.instance_id in instance.global_instances:
                _gone(ch)
            else:
                instance.characters.pop(ch.instance_id, None)


# --- 2. living.py raw_equip: a two-hander holds only its one wear slot -----


def test_raw_equip_two_handed_check_survives_an_unresolved_equipper(booted_world):
    """Task 4 changed the two-hand model: a two-handed weapon occupies only
    the wield slot (``main_hand``), never the shield slot too, matching
    stock handler.c equip_char. raw_equip no longer branches on
    ``item.equipped_to`` at all, so this also pins that it tolerates
    ``item.equipped_to`` resolving to None (the equipper not yet in
    instance.global_instances) without raising."""
    pc = make_pc(name="Eqrobust", room_vnum=ROOM, level=20)
    sword = spawn_item(SWORD, pc)
    sword.weapon_flags |= WeaponFlag.TWO_HANDED
    del instance.global_instances[pc.instance_id]
    try:
        pc.raw_equip(sword, "main_hand")  # must not raise TypeError
    finally:
        instance.global_instances[pc.instance_id] = pc
        _gone(pc)


# --- 3. .contents does not exist on Living or Items -------------------------


def test_remove_curse_on_a_character_uncurses_a_carried_item(booted_world, monkeypatch):
    """spell_remove_curse's character branch read `victim.contents`, which
    does not exist on Living. Stock iterates victim->carrying, which under
    the Task 20 model is victim.items (the resolvable ids in inventory)."""
    caster = make_pc(name="Curecaster", room_vnum=ROOM, level=30)
    target = make_pc(name="Cursedholder", room_vnum=ROOM, level=10)
    item = spawn_item(VEST, target)
    item.extra_flags |= ExtraFlag.NO_DROP

    monkeypatch.setattr(handler_magic, "saves_dispel", lambda *a, **k: False)
    try:
        const.skill_table["remove curse"].spell_fun(
            "remove curse", 30, caster, target, merc.TARGET_CHAR
        )

        assert not item.extra_flags & ExtraFlag.NO_DROP
    finally:
        _gone(caster)
        _gone(target)


# save.py's legacy fwrite_obj (~83) has the same dead `.contents` reference
# (fixed below), but the function is long dead (no live caller; both its
# call sites in do_quit.py/do_save.py are commented out) and already raises
# on unrelated, pre-existing attribute mismatches with the current Items
# model (extra_flags, wear_flags, wear_loc, condition do not exist either).
# Making it actually runnable is out of this task's scope; see the report's
# "Other bugs found".
