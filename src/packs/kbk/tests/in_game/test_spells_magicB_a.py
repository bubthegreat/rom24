"""KBK magic.c spells, second half, part A (spells/spells_magicB_a.py)."""

import pytest
from helpers import pin_range, spawn_mob

from rom24 import const, handler_game, handler_magic, instance, merc, registry
from rom24.flags import ExtraFlag

CITYGUARD = 3060
TEMPLE = 3001
REGENERATION = 27  # KBK APPLY_REGENERATION


def cast_on(name, ch, target, level=None, kind=merc.TARGET_CHAR):
    const.skill_table[name].spell_fun(name, ch.level if level is None else level, ch, target, kind)


def saves(monkeypatch, *answers):
    """Pin handler_magic.saves_spell: each call takes the next answer."""
    left = list(answers)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: left.pop(0))


@pytest.fixture
def guard(players):
    made = []

    def make(ch):
        mob = spawn_mob(CITYGUARD, ch.in_room)
        mob.hit = mob.max_hit = 30000
        made.append(mob)
        return mob

    yield make
    for mob in made:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def test_all_part_a_spells_are_kbks(booted_world):
    for name in (
        "fire and ice",
        "utter heal",
        "atrophy",
        "hold person",
        "power word fear",
        "imbue regeneration",
        "restoration",
        "channel",
        "life transfer",
        "safety",
        "badge",
        "protectorate plate",
        "decoy",
        "alarm",
        "holy fire",
        "prevent healing",
    ):
        assert const.SPELLS.source(name) == "kbk/spells/spells_magicB_a.py", name


def test_fire_and_ice_strikes_twice(players, said, guard, monkeypatch):
    ch = players("Mbfireice", guild="elementalist")
    mob = guard(ch)
    pin_range(monkeypatch, lambda low, high: high)  # number_percent 100: frost first
    seen = []
    kbk_fight = registry.module_of("kbk/lib/fight.py")
    monkeypatch.setattr(kbk_fight, "damage", lambda c, v, dam, dt, kind, show=True: seen.append((dam, dt, kind)))
    cast_on("fire and ice", ch, mob)
    assert "You unleash a blast of fire and ice!" in said(ch)
    # dice(50 * 1.75 = 87, 4) at most is 348: a player's first blast takes half, the second a third.
    assert seen == [(174, "frost breath", merc.DAM_COLD), (116, "fire breath", merc.DAM_FIRE)]


def test_utter_heal(players, said):
    ch = players("Mbutter", guild="healer")
    ch.alignment = 1000
    other = players("Mbutterto")
    other.hit = 100
    cast_on("utter heal", ch, other)
    assert other.hit == 200 and "You feel better!" in said(other) and "Ok." in said(ch)
    other.affect_add(handler_game.AFFECT_DATA(type="atrophy", duration=2))
    cast_on("utter heal", ch, other)
    assert not other.is_affected("atrophy") and "Your body stops wasting away." in said(other)
    assert other.hit == 200
    ch.alignment = -1000
    cast_on("utter heal", ch, other)
    assert "The Gods of darkness do not grant" in said(ch)


def test_atrophy(players, said, monkeypatch):
    ch = players("Mbatrophy", guild="healer")
    other = players("Mbatrophied")
    saves(monkeypatch, False, False)
    cast_on("atrophy", ch, other)
    paf = other.affected[-1]
    assert (paf.type, paf.location, paf.modifier, paf.duration) == ("atrophy", REGENERATION, -10, 2)
    assert "your body begins to waste away" in said(other)
    cast_on("atrophy", ch, other)
    assert "They are already wasting away." in said(ch)
    troll = players("Mbtroll", race="troll")
    cast_on("atrophy", ch, troll)
    assert not troll.is_affected("atrophy") and "Spell failed." in said(ch)


def test_hold_person(players, said, monkeypatch):
    ch = players("Mbholder", guild="channeler")
    other = players("Mbheld")
    pin_range(monkeypatch, lambda low, high: high)  # 100 is past every chance
    cast_on("hold person", ch, other)
    assert not other.is_affected("hold person") and "You failed." in said(ch)
    assert "slight tightening" in said(other) and ch.wait == 2 * merc.PULSE_VIOLENCE
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("hold person", ch, other)
    paf = other.affected[-1]
    assert (paf.type, paf.duration, paf.packs["kbk"].affect_list_msg) == ("hold person", 1, "restricts movement")
    assert "Your body stiffens up, you can't do anything!" in said(other)


def test_power_word_fear_weakens(players, said, monkeypatch):
    ch = players("Mbfearer", guild="channeler")
    other = players("Mbfeared")
    saves(monkeypatch, False, True)
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("power word fear", ch, other)
    assert "You point at Mbfeared and utter the word 'Fear!'" in said(ch)
    assert "You feel an overwhelming terror" in said(other)
    assert [(paf.location, paf.modifier, paf.duration) for paf in reversed(other.affected)] == [
        (merc.APPLY_CON, -6, 10),
        (merc.APPLY_STR, -6, 10),
        (merc.APPLY_DEX, -5, 10),
        (merc.APPLY_HIT, -5, 10),
        (merc.APPLY_DAMROLL, -5, 10),
    ]
    assert other.wait == 0
    cast_on("power word fear", ch, other)
    assert "They are already affected by a word of power." in said(ch)


def test_power_word_fear_stops_a_heart(players, said, guard, monkeypatch):
    ch = players("Mbfearkill", guild="channeler")
    mob = guard(ch)
    saves(monkeypatch, False, False, False)
    cast_on("power word fear", ch, mob)
    assert mob.instance_id not in instance.characters
    assert "heart ruptures from shock" in said(ch)


def test_imbue_regeneration(players, said):
    ch = players("Mbregen", guild="healer")
    other = players("Mbregened")
    other.affect_add(handler_game.AFFECT_DATA(type="atrophy", duration=2))
    cast_on("imbue regeneration", ch, other)
    assert other.affected == [] and "Your body stops wasting away." in said(other)
    cast_on("imbue regeneration", ch, other)
    paf = other.affected[-1]
    assert (paf.location, paf.modifier, paf.duration, paf.packs["kbk"].aftype) == (REGENERATION, 10, 10, 4)
    assert "You feel your body warm with an inner health." in said(other)
    assert "You boost their recuperation ability." in said(ch)


def test_restoration(players, said):
    ch = players("Mbrestore", guild="healer")
    other = players("Mbrestored")
    other.affect_add(handler_game.AFFECT_DATA(type="forget", duration=2))
    cast_on("restoration", ch, other)
    assert other.affected == [] and "You feel your mind becoming clearer." in said(other)
    cast_on("restoration", ch, other)
    assert "Spell had no effect." in said(ch)


def test_channel(players, said):
    ch = players("Mbchannel", guild="channeler")
    ch.perm_mana = 500
    cast_on("channel", ch, None, kind=merc.TARGET_NONE)
    paf = ch.affected[-1]
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_HIT, 200, 24)
    assert ch.hit == 1200 and "You feel your health improve" in said(ch)
    cast_on("channel", ch, None, kind=merc.TARGET_NONE)
    assert "You are already as healthy as you can get." in said(ch)


def test_life_transfer(players, said, monkeypatch):
    ch = players("Mbgiver", guild="healer")
    other = players("Mbtaker")
    other.hit = 100
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("life transfer", ch, other)
    assert (ch.hit, other.hit) == (990, 135)
    assert "You transfer part of your life to Mbtaker." in said(ch)
    cast_on("life transfer", ch, ch)
    assert "You can't grant life to yourself." in said(ch)


def test_safety_takes_the_group_home(players, said):
    ch = players("Mbsafety", room_vnum=TEMPLE)
    friend = players("Mbsafefriend", room_vnum=TEMPLE)
    friend.leader = ch.instance_id
    stranger = players("Mbstranger", room_vnum=TEMPLE)
    cast_on("safety", ch, None, kind=merc.TARGET_NONE)
    assert ch.in_room.vnum == friend.in_room.vnum == 3054 and stranger.in_room.vnum == TEMPLE
    assert ch.move == 500 and "Mbsafety suddenly vanishes!" in said(stranger)


def test_badge(players, said):
    ch = players("Mbbadge", level=40)
    cast_on("badge", ch, None, kind=merc.TARGET_NONE)
    badge = instance.items[ch.inventory[0]]
    assert badge.vnum == 2913 and badge.timer == 45 and badge.level == 40
    assert [(paf.location, paf.modifier) for paf in reversed(badge.affected)][-5:] == [
        (merc.APPLY_HITROLL, 4),
        (merc.APPLY_DAMROLL, 4),
        (merc.APPLY_HIT, 75),
        (merc.APPLY_STR, 1),
        (merc.APPLY_WIS, 1),
    ]
    assert "You create a black and bloody sherrif's badge!" in said(ch)


def test_protectorate_plate(players, said):
    ch = players("Mbplate", level=45)
    cast_on("protectorate plate", ch, None, kind=merc.TARGET_NONE)
    plate = instance.items[ch.inventory[0]]
    assert plate.vnum == 2912 and plate.timer == 48
    assert plate.extra_flags & ExtraFlag.HUM and plate.extra_flags & ExtraFlag.GLOW
    assert (merc.APPLY_HIT, 90) in [(paf.location, paf.modifier) for paf in plate.affected]
    assert "You create a suit of protectorate platemail!" in said(ch)


def test_decoy(players, said, monkeypatch):
    ch = players("Mbdecoy")
    pin_range(monkeypatch, lambda low, high: high)
    before = set(ch.in_room.people)
    cast_on("decoy", ch, ch)
    decoys = [instance.characters[n] for n in ch.in_room.people if n not in before]
    try:
        assert [(d.short_descr, d.hit, d.master) for d in decoys] == [("Mbdecoy", 1, ch.instance_id)] * 2
        assert "images of you appear all around" in said(ch) and ch.is_affected("decoy")
        cast_on("decoy", ch, ch)
        assert "The Godfather has not yet prepared more decoys for you." in said(ch)
    finally:
        for decoy in decoys:
            decoy.extract(True)


def test_alarm(players, said):
    ch = players("Mbalarm", room_vnum=TEMPLE)
    cast_on("alarm", ch, None, kind=merc.TARGET_NONE)
    assert "You create a new alarm" in said(ch) and ch.packs["kbk"].alarm == TEMPLE
    cast_on("alarm", ch, None, kind=merc.TARGET_NONE)
    assert "You already have an alarm placed here." in said(ch)
    ch.in_room.get(ch)
    instance.global_instances[instance.instances_by_room[3054][0]].put(ch)
    cast_on("alarm", ch, None, kind=merc.TARGET_NONE)
    assert "You relocate your alarm from" in said(ch) and ch.packs["kbk"].alarm == 3054


def test_holy_fire(players, said, guard, monkeypatch):
    ch = players("Mbholy", guild="healer")
    mob = guard(ch)
    mob.alignment = -1000
    ch.alignment = 1000
    pin_range(monkeypatch, lambda low, high: high)
    seen = []
    kbk_fight = registry.module_of("kbk/lib/fight.py")
    monkeypatch.setattr(kbk_fight, "damage", lambda c, v, dam, dt, kind, show=True: seen.append((v, dam, kind)))
    cast_on("holy fire", ch, mob)
    assert "You call down fire from the heavens!" in said(ch) and seen == [(mob, 350, merc.DAM_HOLY)]
    ch.alignment = -1000
    saves(monkeypatch, True)
    cast_on("holy fire", ch, mob)
    assert "Your heavenly fire turns on you for your sins!" in said(ch)
    assert seen[-1] == (ch, 350 * 7 // 10 // 2, merc.DAM_HOLY)


def test_prevent_healing(players, said, monkeypatch):
    ch = players("Mbprevent", guild="channeler")
    other = players("Mbprevented")
    saves(monkeypatch, False)
    cast_on("prevent healing", ch, other)
    paf = other.affected[-1]
    assert (paf.type, paf.duration, paf.packs["kbk"].affect_list_msg) == ("prevent healing", 8, "prevents healing")
    assert "You feel your body losing it's ability to heal." in said(other)
    cast_on("prevent healing", ch, other)
    assert "Their body is already deficient in healing ability." in said(ch)
