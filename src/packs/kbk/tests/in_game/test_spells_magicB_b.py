"""KBK magic.c spells, second half, slice B (spells/spells_magicB_b.py)."""

import pytest
from helpers import pin_range, spawn_item, spawn_mob

from rom24 import api, const, fight, handler_game, handler_magic, instance, merc
from rom24.flags import AffectFlag, ExtraFlag

CITYGUARD = 3060


def cast_on(name, ch, target, level=None, kind=merc.TARGET_CHAR):
    const.skill_table[name].spell_fun(name, ch.level if level is None else level, ch, target, kind)


def gone(*mobs):
    for mob in mobs:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


@pytest.fixture
def no_save(monkeypatch):
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)


@pytest.fixture
def guard(players):
    """A city guard with hit points to spare, in the room of the players."""
    made = []

    def make(ch):
        mob = spawn_mob(CITYGUARD, ch.in_room)
        mob.hit = mob.max_hit = 30000
        made.append(mob)
        return mob

    yield make
    gone(*made)


@pytest.fixture
def dealt(monkeypatch):
    """What each spell hands KBK's damage: (victim, dam, dt, dam_type), and
    the blow still lands."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    real, seen = kbk_fight.damage, []

    def damage(ch, victim, dam, dt, dam_type, show=True):
        seen.append((victim, dam, dt, dam_type))
        return real(ch, victim, dam, dt, dam_type, show)

    monkeypatch.setattr(kbk_fight, "damage", damage)
    return seen


def kbk(paf):
    return paf.packs["kbk"]


def test_all_of_slice_b_is_kbks(booted_world):
    for name in (
        "spiritblade",
        "iceball",
        "familiar",
        "slave of purgatory",
        "shroud",
        "frostbolt",
        "icelance",
        "earthfade",
        "forget",
        "earthbind",
        "divine touch",
        "transfer object",
        "disintegrate",
        "grounding",
        "shock sphere",
    ):
        assert const.SPELLS.source(name).startswith("kbk/spells/spells_magicB_b"), name


def test_spiritblade_cleaves(players, said, guard, no_save, dealt, monkeypatch):
    ch = players("Mbspirit", guild="channeler")
    ch.learned["spiritblade"] = 100
    mob = guard(ch)
    pin_range(monkeypatch, lambda low, high: low)  # dice of 1s; the cleave's roll: 1 < (50 + 100) / 10
    cast_on("spiritblade", ch, mob)
    out = said(ch)
    assert "Your spiritblade brutally cleaves" in out
    assert dealt == [(mob, 50 + 50 + 25, "spiritblade", merc.DAM_ENERGY)] and mob.hit < 30000
    fight.stop_fighting(ch, True)


def test_iceball_spares_ones_group(players, said, guard, no_save, dealt, monkeypatch):
    ch = players("Mbiceball", guild="elementalist")
    friend = players("Mbicefriend")
    friend.leader = ch.instance_id
    mob = guard(ch)
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("iceball", ch, None, kind=merc.TARGET_NONE)
    assert "You conjure a shattering iceball into the room!" in said(ch)
    assert (mob, 125 + 50, "iceball", merc.DAM_COLD) in dealt  # and any mob of the room
    assert ch not in [hit[0] for hit in dealt] and friend not in [hit[0] for hit in dealt] and friend.hit == 1000
    assert "You are engulfed by shards" not in said(friend)
    fight.stop_fighting(ch, True)


def test_familiar_good_and_refused(players, said, monkeypatch):
    ch = players("Mbfamgood", guild="elementalist")
    ch.alignment = 1000
    cast_on("familiar", ch, None, kind=merc.TARGET_NONE)
    assert "You call forth for a familiar from the astral planes!" in said(ch)
    unicorn = next(m for m in instance.characters.values() if m.is_npc() and m.master == ch.instance_id)
    assert unicorn.vnum == 2912 and unicorn.is_affected(AffectFlag.CHARM) and unicorn.max_hit == ch.max_hit
    assert kbk(ch.affected[0]).affect_list_msg == "prevents summoning of another familiar"
    cast_on("familiar", ch, None, kind=merc.TARGET_NONE)
    assert "You aren't up to calling another familiar yet." in said(ch)
    ch.affect_strip("familiar")
    cast_on("familiar", ch, None, kind=merc.TARGET_NONE)
    assert "You already have a familiar under your command." in said(ch)
    gone(unicorn)

    evil = players("Mbfamevil", guild="elementalist")
    evil.alignment = -1000
    evil.learned["familiar"] = 0
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("familiar", evil, None, kind=merc.TARGET_NONE)
    out = said(evil)
    assert "I do not follow such weak willed mortals!" in out and "You yell 'Help! I'm being attacked by" in out
    dragon = next(m for m in instance.characters.values() if m.is_npc() and m.fighting is evil)
    assert dragon.vnum == 2913 and not dragon.master
    gone(dragon)
    fight.stop_fighting(evil, True)


def test_slave_of_purgatory_needs_cloak_form(players, said, monkeypatch):
    ch = players("Mbslave", guild="anti-paladin")
    cast_on("slave of purgatory", ch, None, kind=merc.TARGET_NONE)
    assert "You may only invoke that power while concealed." in said(ch)
    ch.affect_add(handler_game.AFFECT_DATA(type="cloak", duration=5))
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("slave of purgatory", ch, None, kind=merc.TARGET_NONE)
    assert "A Slave of Purgatory rises from the shadows!" in said(ch)
    slave = next(m for m in instance.characters.values() if m.is_npc() and m.master == ch.instance_id)
    assert slave.vnum == 2924 and slave.damage[:2] == [5, 25] and slave.level == 50
    assert ch.is_affected("slave of purgatory") and kbk(ch.affected[0]).aftype == 2
    ch.affect_strip("slave of purgatory")
    cast_on("slave of purgatory", ch, None, kind=merc.TARGET_NONE)
    assert "Two Slave of Purgatories are more than you can control!" in said(ch)
    gone(slave)


def test_shroud(players, said):
    ch = players("Mbshroud", guild="assassin")
    hitroll = ch.hitroll
    cast_on("shroud", ch, None, kind=merc.TARGET_NONE)
    assert "You become shrouded in darkness." in said(ch)
    assert ch.hitroll == hitroll + 5 and ch.is_affected(AffectFlag.PROTECT_GOOD) and ch.is_affected("protection good")
    assert kbk(ch.affected[0]).affect_list_msg == "reduces damage from good opponents by 25%"
    cast_on("shroud", ch, None, kind=merc.TARGET_NONE)
    assert "You are still shrouded." in said(ch)


def test_frostbolt(players, said, guard, no_save, dealt, monkeypatch):
    ch = players("Mbfrost", guild="elementalist")
    mob = guard(ch)
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("frostbolt", ch, mob)
    assert "a bolt of ice flies forth!" in said(ch) and dealt == [(mob, 50 * 1, "frostbolt", merc.DAM_COLD)]
    fight.stop_fighting(ch, True)


def test_icelance_wounds(players, said, guard, no_save, dealt, monkeypatch):
    ch = players("Mbicelance", guild="elementalist")
    mob = guard(ch)
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("icelance", ch, mob)
    out = said(ch)
    assert dealt == [(mob, 50, "icelance", merc.DAM_COLD)]
    assert "throw forth a shard of ice!" in out and "as your icelance pierces deep into" in out
    wound = next(paf for paf in mob.affected if paf.type == "icelance")
    assert (kbk(wound).name, kbk(wound).owner_name, wound.duration) == ("icelance wound", "Mbicelance", 5)
    fight.stop_fighting(ch, True)


def test_earthfade(players, said):
    ch = players("Mbearth", guild="druid")
    cast_on("earthfade", ch, ch)
    assert "You vanish into the ground!" in said(ch) and ch.affected[0].duration == 10
    cast_on("earthfade", ch, ch)
    assert "You are already melded with the ground." in said(ch)
    other = players("Mbearthglow", guild="druid")
    other.affect_add(handler_game.AFFECT_DATA(type="faerie fire", duration=5))
    cast_on("earthfade", other, other)
    assert "You are glowing too much to hide in the ground." in said(other)


def test_forget_and_earthbind(players, said, no_save):
    ch = players("Mbforget", guild="channeler")
    victim = players("Mbforgot")
    cast_on("forget", ch, victim)
    assert "You feel your memories slip away." in said(victim) and victim.affected[0].duration == 5
    cast_on("forget", ch, victim)
    assert "They are already affected by a forget spell." in said(ch)
    cast_on("earthbind", ch, victim)
    assert "Their feet are already on the ground." in said(ch)
    victim.affected_by |= AffectFlag.FLYING
    cast_on("earthbind", ch, victim)
    assert "Your feet suddenly become heavy and earthbound." in said(victim) and victim.is_affected("earthbind")


def test_divine_touch_and_grounding(players, said):
    ch = players("Mbtouch", guild="healer")
    cast_on("divine touch", ch, ch)
    assert "Your hands are surrounded in holy energy." in said(ch) and ch.is_affected("divine touch")
    cast_on("grounding", ch, ch)
    assert "Your body loses all affinity to electricity." in said(ch)
    assert ch.affected[0].duration == 50 // 8
    cast_on("grounding", ch, ch)
    assert "Your body is already at a ground potential." in said(ch)


def test_transfer_object(players, said):
    ch = players("Mbsender", guild="channeler")
    other = players("Mbreceiver")
    sword = spawn_item(3022, ch)
    handler_magic.target_name = "sword"
    cast_on("transfer object", ch, None, kind=merc.TARGET_NONE)
    assert "Send what to whom?" in said(ch)
    handler_magic.target_name = "sword mbreceiver"
    cast_on("transfer object", ch, None, kind=merc.TARGET_NONE)
    assert "glows softly and vanishes!" in said(ch)
    assert sword.instance_id in other.inventory and "pops into your inventory!" in said(other)
    sword.extra_flags |= ExtraFlag.NO_DROP
    handler_magic.target_name = "sword mbsender"
    cast_on("transfer object", other, None, kind=merc.TARGET_NONE)
    assert "You can't seem to remove it from yourself" in said(other)


def test_disintegrate_kills_or_hurts(players, said, guard, dealt, monkeypatch):
    ch = players("Mbdisint", guild="elementalist")
    mob = guard(ch)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: True)
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("disintegrate", ch, mob)
    assert dealt == [(mob, 25, "disintegrate", merc.DAM_ENERGY)] and ch.wait == 2 * merc.PULSE_VIOLENCE
    assert "shudders and spasms momentarily." in said(ch)
    fight.stop_fighting(ch, True)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    pin_range(monkeypatch, lambda low, high: high)
    sword = spawn_item(3022, mob)
    cast_on("disintegrate", ch, mob)
    assert "disintergrates in a flash of light!" in said(ch)
    assert mob.instance_id not in instance.characters and sword.instance_id not in instance.items


def test_disintegrate_is_kbks_death(players, monkeypatch):
    """KBK magic.c spell_disintegrate ends in raw_kill (fight.c 4362), KBK's
    death: a player it kills is a short ghost after it (raw_kill_new 4212)."""
    ch, victim = players("Mbdisinter", guild="elementalist"), players("Mbdisinted")
    for one in (ch, victim):
        one.packs["kbk"].newbie = False
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("disintegrate", ch, victim)
    assert victim.packs["kbk"].ghost_timer == 8
    fight.stop_fighting(ch, True)


def test_shock_sphere_deafens(players, said, guard, no_save, dealt, monkeypatch):
    ch = players("Mbshock", guild="elementalist")
    mob = guard(ch)
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("shock sphere", ch, mob)
    assert dealt == [(mob, 50, "shock sphere", merc.DAM_SOUND)] and "appears deafened." in said(ch)
    paf = next(paf for paf in mob.affected if paf.type == "shock sphere")
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_HITROLL, -2, 2)
    fight.stop_fighting(ch, True)
