"""KBK magic.c spells, second half: the ones stock also has, protection evil
to lightning breath (spells/spells_magicB_d.py)."""

import pytest
from helpers import _room, pin_range, spawn_item, spawn_mob

from rom24 import api, const, fight, handler_game, handler_magic, instance, merc
from rom24.flags import AffectFlag, ExtraFlag

VAGABOND = 3063  # Midgaard: no special, no shop, not aggressive


def cast_on(name, ch, target, level=None, kind=merc.TARGET_CHAR):
    const.skill_table[name].spell_fun(name, ch.level if level is None else level, ch, target, kind)


@pytest.fixture
def no_saves(monkeypatch):
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)


@pytest.fixture
def mobs():
    made = []

    def make(room, vnum=VAGABOND, level=None, hit=30000):
        mob = spawn_mob(vnum, room, level=level)
        mob.hit = mob.max_hit = hit
        made.append(mob)
        return mob

    yield make
    for mob in made:
        if mob.instance_id in instance.characters:
            fight.stop_fighting(mob, True)
            mob.extract(True)


def move(ch, vnum):
    ch.in_room.get(ch)
    _room(vnum).put(ch)


def stop(*chars):
    for ch in chars:
        fight.stop_fighting(ch, True)


@pytest.mark.parametrize(
    "spell", ["protection evil", "protection good", "ray of truth", "remove curse", "sanctuary", "shield",
              "shocking grasp", "sleep", "slow", "stone skin", "summon", "teleport", "weaken", "word of recall",
              "acid breath", "fire breath", "frost breath", "gas breath", "lightning breath"],
)
def test_each_is_kbks(booted_world, spell):
    assert const.SPELLS.source(spell).startswith("kbk/spells/spells_magicB_d")


# --- protection --------------------------------------------------------------------------


def test_protection_evil_two_affects_and_the_evil_reject_it(players, said):
    ch = players("Mbprotevil", guild="healer")
    ch.alignment = 0
    cast_on("protection evil", ch, ch)
    assert "You feel holy and pure." in said(ch)
    told, saves = ch.affected[:2]  # newest first
    assert (saves.location, saves.modifier, saves.duration) == (merc.APPLY_SAVING_SPELL, -1, 24)
    assert told.bitvector == AffectFlag.PROTECT_EVIL and told.location == merc.APPLY_NONE
    assert told.packs["kbk"].affect_list_msg == "reduces damage from evil opponents by 25%"
    assert told.packs["kbk"].aftype == 4  # a healer communes
    cast_on("protection evil", ch, ch)
    assert "You are already protected." in said(ch)
    evil = players("Mbevil")
    evil.alignment = -1
    cast_on("protection evil", evil, evil)
    assert "Your soul rejects the purity." in said(evil) and not evil.affected


def test_protection_good(players, said):
    ch = players("Mbprotgood", guild="necromancer")
    ch.alignment = -500
    cast_on("protection good", ch, ch)
    assert "You feel aligned with darkness." in said(ch) and ch.is_affected(AffectFlag.PROTECT_GOOD)
    assert ch.affected[0].packs["kbk"].affect_list_msg == "reduces damage from good opponents by 25%"
    good = players("Mbgood")
    good.alignment = 1
    cast_on("protection good", good, good)
    assert "Your soul rejects the corruption." in said(good) and not good.affected


# --- ray of truth, remove curse ------------------------------------------------------------


def test_ray_of_truth_halves_for_one_not_evil(players, said, mobs, monkeypatch, no_saves):
    ch = players("Mbray", guild="healer")
    ch.alignment = 1000
    victim = mobs(ch.in_room, level=40)
    victim.alignment = 0
    seen = []
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    monkeypatch.setattr(kbk_fight, "damage", lambda c, v, dam, *a: seen.append(dam))
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("ray of truth", ch, victim)
    assert "You raise your hand and a blinding ray of light shoots forth!" in said(ch)
    assert seen == [(50 * 5 + 20) // 2]
    assert victim.is_affected(AffectFlag.BLIND)  # the blindness that follows
    good = mobs(ch.in_room)
    good.alignment = 1
    cast_on("ray of truth", ch, good)
    assert seen == [135] and not good.is_affected(AffectFlag.BLIND)
    stop(ch, victim)


def test_remove_curse_an_object_and_a_character(players, said, monkeypatch):
    ch = players("Mbuncurse", guild="healer")
    sword = spawn_item(3022, ch)
    sword.extra_flags |= ExtraFlag.NO_DROP | ExtraFlag.NO_REMOVE | ExtraFlag.NO_UNCURSE
    pin_range(monkeypatch, lambda low, high: high)  # number_percent 100: no save
    cast_on("remove curse", ch, sword, kind=merc.TARGET_ITEM)
    assert not sword.extra_flags & (ExtraFlag.NO_DROP | ExtraFlag.NO_REMOVE)  # KBK: NO_UNCURSE does not stop it
    assert "glows blue." in said(ch)
    cast_on("remove curse", ch, sword, kind=merc.TARGET_ITEM)
    assert "There doesn't seem to be a curse on" in said(ch)
    sword.extra_flags |= ExtraFlag.NO_DROP
    ch.affect_add(handler_game.AFFECT_DATA(type="curse", level=10, duration=5, bitvector=AffectFlag.CURSE))
    cast_on("remove curse", ch, ch)
    out = said(ch)
    assert not ch.is_affected("curse") and "You feel better." in out and "glows blue." in out
    assert not sword.extra_flags & ExtraFlag.NO_DROP


# --- sanctuary, shield, stone skin -----------------------------------------------------------


def test_sanctuary_white_and_zealots_only_on_themselves(players, said):
    ch = players("Mbsanc", guild="healer")
    cast_on("sanctuary", ch, ch)
    assert "You are surrounded by a white aura." in said(ch)
    assert ch.affected[0].packs["kbk"].affect_list_msg == "reduces damage taken by 50%"
    assert ch.affected[0].duration == 50 // 6
    cast_on("sanctuary", ch, ch)
    assert "You are already in sanctuary." in said(ch)
    zealot = players("Mbzealot", guild="zealot")
    other = players("Mbsancother")
    cast_on("sanctuary", zealot, other)
    assert "You can only grant this supplications on yourself." in said(zealot)
    assert not other.is_affected(AffectFlag.SANCTUARY)


def test_sanctuary_black_with_shroud(players, said, monkeypatch):
    state = api.pack_module("kbk/lib/state.py")
    monkeypatch.setattr(state, "skill", lambda ch, name: 75 if name == "shroud" else 0)
    ch = players("Mbblack", guild="anti-paladin")
    ch.alignment = -1000
    cast_on("sanctuary", ch, ch)
    out = said(ch)
    assert "You reverse the polarity of your sanctuary to negative energy." in out
    assert "You are surrounded by a black aura." in out
    paf = ch.affected[0]
    assert paf.type == "shroud" and paf.bitvector == AffectFlag.SANCTUARY
    assert (paf.packs["kbk"].aftype, paf.packs["kbk"].affect_list_msg) == (state.AFT_POWER, "reduces damage taken by 65%")


def test_shield_and_stone_skin_cut_damage_not_armor(players, said):
    ch = players("Mbshield", guild="channeler")
    armor = list(ch.armor)
    cast_on("shield", ch, ch)
    assert "You are surrounded by a force shield." in said(ch)
    assert (ch.affected[0].duration, ch.affected[0].packs["kbk"].affect_list_msg) == (64, "reduces damage taken by 5%")
    cast_on("stone skin", ch, ch)
    assert "Your skin turns to stone." in said(ch)
    assert ch.affected[0].packs["kbk"].affect_list_msg == "reduces damage taken by 20%"
    assert list(ch.armor) == armor
    cast_on("stone skin", ch, ch)
    assert "Your skin is already as hard as a rock." in said(ch)


# --- shocking grasp, sleep, slow, weaken ---------------------------------------------------------


def test_shocking_grasp_hurts_from_level_four(players, mobs, monkeypatch, no_saves):
    ch = players("Mbgrasp", level=4)
    victim = mobs(ch.in_room)
    seen = []
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    monkeypatch.setattr(kbk_fight, "damage", lambda c, v, dam, dt, kind, show: seen.append((dam, dt, kind)))
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("shocking grasp", ch, victim)
    assert seen == [(32, "shocking grasp", merc.DAM_LIGHTNING)]  # 16 * 2 (stock: 0 below level 7)


def test_sleep(players, said, mobs, no_saves):
    ch = players("Mbsleep", guild="channeler")
    victim = mobs(ch.in_room, level=10)
    cast_on("sleep", ch, victim)
    assert victim.position == merc.POS_SLEEPING and victim.affected[0].duration == 5
    assert victim.affected[0].packs["kbk"].affect_list_msg == "afflicts sleep"
    lich = mobs(ch.in_room, level=10)
    lich.race = const.race_table["lich"]
    cast_on("sleep", ch, lich)
    assert "resisted your sleep spell." in said(ch) and lich.position == merc.POS_STANDING


def test_slow_oneself_and_a_foe_who_fights_back(players, said, mobs, no_saves):
    ch = players("Mbslow", guild="channeler")
    cast_on("slow", ch, ch)
    assert ch.is_affected(AffectFlag.SLOW) and "You feel yourself moving more slowly." in said(ch)
    paf = ch.affected[0]
    assert (paf.modifier, paf.duration) == (-4, 12)
    assert paf.packs["kbk"].affect_list_msg == "reduces likelihood of attacks and decreases dexterity by -4"
    other = players("Mbslower", guild="channeler")
    victim = mobs(other.in_room, level=10)
    victim.affected_by |= AffectFlag.HASTE
    cast_on("slow", other, victim)
    assert victim.fighting is other  # it yells and attacks
    assert not victim.is_affected(AffectFlag.HASTE) and not victim.is_affected(AffectFlag.SLOW)
    assert "starts moving at normal speed again." in said(other)
    stop(other, victim)


def test_weaken(players, said, mobs, monkeypatch):
    ch = players("Mbweaken", guild="channeler")
    victim = mobs(ch.in_room, level=10)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: True)
    cast_on("weaken", ch, victim)
    assert "You failed to weaken them." in said(ch)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    cast_on("weaken", ch, victim)
    paf = victim.affected[0]
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_STR, -6, 25)
    stop(ch, victim)


# --- summon, teleport, word of recall -------------------------------------------------------


def test_summon_within_the_area(players, said, mobs, no_saves):
    ch = players("Mbsummon", guild="channeler")
    move(ch, 3005)
    victim = mobs(_room(3014), level=5)
    handler_magic.target_name = "vagabond"
    cast_on("summon", ch, None, kind=merc.TARGET_NONE)
    assert victim.in_room is ch.in_room
    victim.spec_fun = "spec_thief"
    move(victim, 3014)
    cast_on("summon", ch, None, kind=merc.TARGET_NONE)
    assert "You failed." in said(ch) and victim.in_room is _room(3014)  # KBK: never a mob with a special


def test_teleport_only_oneself(players, said):
    ch = players("Mbteleport", guild="channeler")
    other = players("Mbteleported")
    cast_on("teleport", ch, other)
    assert "You failed." in said(ch)
    start = ch.in_room
    cast_on("teleport", ch, ch)
    assert ch.in_room is not start and not ch.in_room.packs["kbk"].cabal


def test_word_of_recall_to_ones_hometown(players, said):
    ch = players("Mbrecall", guild="healer")
    ch.packs["kbk"].hometown = 2  # New Thalos
    ch.move = 100
    cast_on("word of recall", ch, ch)
    assert ch.in_room.vnum == 9609 and ch.move == 50
    other = players("Mbnotgroup")
    cast_on("word of recall", ch, other)
    assert "You can only recall those in your own group." in said(ch)


# --- the breaths -------------------------------------------------------------------------------


def test_acid_and_lightning_breath(players, said, mobs, monkeypatch, no_saves):
    ch = players("Mbacid", guild="channeler")
    victim = mobs(ch.in_room, level=10)
    seen = []
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    monkeypatch.setattr(kbk_fight, "damage", lambda c, v, dam, dt, kind, show: seen.append((dam, dt)))
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("acid breath", ch, victim)
    assert "You spit acid at" in said(ch) and seen == [(1000 // 9 + 200, "acid breath")]
    cast_on("lightning breath", ch, victim)
    assert "You breathe a bolt of lightning at" in said(ch) and seen[-1] == (1000 // 9 + 250, "lightning breath")
    ch.hit = 100
    cast_on("lightning breath", ch, victim)
    assert seen[-1] == (100, "lightning breath")  # never past one's hit points


def test_fire_and_frost_breath_spread(players, said, mobs, monkeypatch, no_saves):
    ch = players("Mbfire", guild="channeler")
    victim = mobs(ch.in_room, level=10)
    bystander = mobs(ch.in_room, level=10)
    seen = {}
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    monkeypatch.setattr(kbk_fight, "damage", lambda c, v, dam, dt, kind, show: seen.setdefault(dt, []).append((v, dam)))
    pin_range(monkeypatch, lambda low, high: high)
    dam = 1000 // 9 + 250
    cast_on("fire breath", ch, victim)
    assert "You breath forth a cone of fire." in said(ch)
    assert (victim, dam) in seen["fire breath"] and (bystander, dam // 2) in seen["fire breath"]
    assert ch not in [v for v, _ in seen["fire breath"]]
    cast_on("frost breath", ch, victim)
    assert "You breath out a cone of frost." in said(ch)
    assert (victim, dam) in seen["frost breath"] and (bystander, dam // 2) in seen["frost breath"]


def test_gas_breath_spares_the_group(players, said, mobs, monkeypatch, no_saves):
    ch = players("Mbgas", guild="channeler")
    victim = mobs(ch.in_room, level=10)
    seen = []
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    monkeypatch.setattr(kbk_fight, "damage", lambda c, v, dam, dt, kind, show: seen.append((v, dam)))
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("gas breath", ch, None, kind=merc.TARGET_NONE)
    assert "You breath out a cloud of poisonous gas." in said(ch)
    assert (victim, 1000 // 9 + 250) in seen and ch not in [v for v, _ in seen]
