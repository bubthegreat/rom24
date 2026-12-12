"""Mob special procedures and tick behaviors that only run once a mob acts.

These paths were dead while npc_update skipped every mob, so latent bugs
(missing imports, undefined names) never fired. Each test drives one path in
an otherwise empty room (Limbo) and asserts the in-game effect.
"""
import pytest

from helpers import _room, make_pc, pin_bits, pin_range, spawn_item, spawn_mob
from rom24 import handler_game, handler_magic, instance, merc, special, update
from rom24.flags import ActFlag, AffectFlag

TRASH_VNUM = 614  # a takeable ITEM_TRASH object
MOB_VNUM = 3068


@pytest.fixture
def limbo(booted_world):
    return _room(merc.ROOM_VNUM_LIMBO)


def test_freshly_created_mob_act_bits_match_its_template(limbo):
    """Task 10 carry-in 2: stock db.c create_mobile's new-format branch sets
    `mob->act = pMobIndex->act;` directly from the template (the port's
    object_creator.py has this as a commented-out `# npc.act.bits =
    npc_template.act.bits`). handler_npc.Npc.__init__'s own template-copy
    loop (`[setattr(self, k, deepcopy(v)) for k, v in
    template.__dict__.items()]`) already does this generically for every
    template field before create_mobile runs, so a fresh mob's act bits
    already equal its template's -- this guards that staying true."""
    template = instance.npc_templates[MOB_VNUM]
    mob = spawn_mob(MOB_VNUM, limbo)
    assert mob.act == template.act


def test_janitor_picks_up_trash(limbo):
    janitor = spawn_mob(MOB_VNUM, limbo)
    trash = spawn_item(TRASH_VNUM, limbo)

    assert special.spec_janitor(janitor) is True

    assert trash.instance_id in janitor.inventory
    assert trash.instance_id not in limbo.inventory


def test_mage_casts_at_its_opponent(limbo, monkeypatch):
    # The opponent roll (number_bits(2) == 0) picks the victim, and
    # number_bits(4) == 0 is blindness, which any level may cast.
    pin_range(monkeypatch, lambda a, b: a)
    pin_bits(monkeypatch, lambda width: 0)
    victim = make_pc(name="Target", room_vnum=merc.ROOM_VNUM_LIMBO, level=50)
    victim.max_hit = victim.hit = 100000
    mage = spawn_mob(MOB_VNUM, limbo, level=30)
    mage.position = merc.POS_FIGHTING
    mage.fighting, victim.fighting = victim, mage
    try:
        cast = special.spec_cast_mage(mage)
    finally:
        mage.fighting = victim.fighting = None
        mage.position = merc.POS_STANDING

    assert cast is True


def test_scavenger_picks_up_a_valuable_item(limbo, monkeypatch, discord):
    scavenger = spawn_mob(MOB_VNUM, limbo)
    scavenger.spec_fun = None
    scavenger.act |= ActFlag.SCAVENGER
    scavenger.act |= ActFlag.SENTINEL  # stay put after scavenging
    loot = spawn_item(TRASH_VNUM, limbo)
    loot.cost = 50
    monkeypatch.setattr(limbo.in_area, "empty", False)
    monkeypatch.setattr(instance, "characters", {scavenger.instance_id: scavenger})
    pin_bits(monkeypatch, lambda bits: 0)  # number_bits(6) == 0

    update.npc_update()

    assert discord.drain() == []
    assert loot.instance_id in scavenger.inventory


def test_plague_damages_its_host(limbo, monkeypatch, discord):
    host = make_pc(name="Plagued", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    host.max_hit = host.hit = 1000
    plague = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="plague",
        level=20,
        duration=10,
        location=merc.APPLY_STR,
        modifier=-5,
        bitvector=AffectFlag.PLAGUE,
    )
    host.affect_add(plague)
    monkeypatch.setattr(instance, "characters", {host.instance_id: host})
    monkeypatch.setattr(update, "save_number", 0)  # no autosave to disk
    # Fail every save so the spread check reaches vch.is_immortal().
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *args: False)

    update.char_update()

    assert discord.drain() == []
    assert "You writhe in agony from the plague." in "".join(host.captured)
    assert host.hit < host.max_hit


def test_fido_devours_an_npc_corpse(limbo):
    fido = spawn_mob(MOB_VNUM, limbo)
    corpse = spawn_item(merc.OBJ_VNUM_CORPSE_NPC, limbo)

    assert special.spec_fido(fido) is True

    assert corpse.instance_id not in limbo.items


def test_troll_member_without_an_ogre_does_nothing(limbo):
    troll = spawn_mob(2101, limbo)  # a troll gang member

    assert special.spec_troll_member(troll) is False


def test_adept_casts_on_a_low_level_player(limbo, monkeypatch):
    # number_bits(1) == 0 picks the player, and number_bits(4) == 0 is armor.
    pin_range(monkeypatch, lambda a, b: a)
    pin_bits(monkeypatch, lambda width: 0)
    adept = spawn_mob(MOB_VNUM, limbo, level=30)
    newbie = make_pc(name="Newbie", room_vnum=merc.ROOM_VNUM_LIMBO, level=5)

    cast = special.spec_cast_adept(adept)

    assert cast is True
    assert newbie.captured  # the adept's utterance and spell reached the player


def test_patrolman_whistle_is_heard_elsewhere_in_the_area(booted_world):
    from rom24 import fight

    school = _room(merc.ROOM_VNUM_SCHOOL)
    quiet = [
        r for r in instance.rooms.values()
        if r.area == school.area and r is not school and not r.people
    ]
    fight_room, listener_room = quiet[0], quiet[1]
    patrolman = spawn_mob(merc.MOB_VNUM_PATROLMAN, fight_room)
    whistle = spawn_item(merc.OBJ_VNUM_WHISTLE, patrolman)
    patrolman.equip(whistle, True)
    brawler_a = spawn_mob(MOB_VNUM, fight_room)
    brawler_b = spawn_mob(MOB_VNUM, fight_room)
    brawler_a.fighting, brawler_b.fighting = brawler_b, brawler_a
    listener = make_pc(name="Listener", room_vnum=listener_room.vnum)
    try:
        assert special.spec_patrolman(patrolman) is True
    finally:
        for mob in (patrolman, brawler_a, brawler_b):
            fight.stop_fighting(mob, True)

    assert "You hear a shrill whistling sound." in "".join(listener.captured)


def test_mayor_finishes_his_morning_walk(limbo, monkeypatch):
    mayor = spawn_mob(MOB_VNUM, limbo)
    monkeypatch.setattr(special, "pos", 0)
    monkeypatch.setattr(special, "move", False)
    monkeypatch.setattr(special, "path", "", raising=False)
    monkeypatch.setattr(handler_game.time_info, "hour", 6)

    special.spec_mayor(mayor)  # starts the walk at 06:00
    walk = special.path
    monkeypatch.setattr(handler_game.time_info, "hour", 7)
    for _ in range(len(walk) + 5):
        special.spec_mayor(mayor)

    assert special.move is False
    assert special.pos == len(walk)
