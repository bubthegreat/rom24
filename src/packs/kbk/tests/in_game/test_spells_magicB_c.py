"""KBK magic.c spells, second half: the ones stock also has (spells/spells_magicB_c.py)."""

import pytest
from helpers import _room, pin_range, spawn_item, spawn_mob

from rom24 import const, handler_game, handler_magic, instance, merc
from rom24.flags import ActFlag, AffectFlag, ExtraFlag, WeaponFlag

CITYGUARD = 3060
LONGSWORD = 3022
BEER = 3001


@pytest.fixture
def no_saves(monkeypatch):
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)


def gone(*mobs):
    for mob in mobs:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def cast_on(name, ch, target, level=None, kind=merc.TARGET_CHAR):
    const.skill_table[name].spell_fun(name, ch.level if level is None else level, ch, target, kind)


def test_fly_is_kbks_and_a_bolo_stops_it(players, said):
    assert const.SPELLS.source("fly").startswith("kbk/spells/")
    ch = players("Mbflyer", guild="healer")
    cast_on("fly", ch, ch)
    assert ch.is_affected(AffectFlag.FLYING) and "Your feet rise off the ground." in said(ch)
    paf = ch.affected[-1]
    assert (paf.duration, paf.packs["kbk"].affect_list_msg, paf.packs["kbk"].aftype) == (53, "grants flight", 4)
    cast_on("fly", ch, ch)
    assert "You are already airborne." in said(ch)
    other = players("Mbbolo", guild="channeler")
    other.affect_add(handler_game.AFFECT_DATA(type="bolo toss", duration=2))
    cast_on("fly", other, other)
    assert not other.is_affected(AffectFlag.FLYING)
    assert "Your magic cannot overcome the weight of the bolo" in said(other)



def test_frenzy_is_a_commune_with_kbks_armor(players, said):
    ch = players("Mbfrenzy", guild="healer", level=36)
    cast_on("frenzy", ch, ch)
    assert "You are filled with holy wrath!" in said(ch)
    held = {(paf.location, paf.modifier, paf.duration, paf.packs["kbk"].aftype) for paf in ch.affected}
    assert held == {(merc.APPLY_HITROLL, 6, 12, 4), (merc.APPLY_DAMROLL, 6, 12, 4), (merc.APPLY_AC, 150, 12, 4)}
    cast_on("frenzy", ch, ch)
    assert "You are already in a frenzy." in said(ch)


def test_frenzy_asks_the_same_alignment_and_no_calm(players, said):
    ch = players("Mbfrenzyg", guild="healer")
    other = players("Mbfrenzye", guild="healer")
    ch.alignment, other.alignment = 1, -1
    cast_on("frenzy", ch, other)
    assert "Your god doesn't seem to like Mbfrenzye" in said(ch) and not other.affected
    other.alignment = 1
    other.affect_add(handler_game.AFFECT_DATA(type="calm", duration=2))
    cast_on("frenzy", ch, other)
    assert "Mbfrenzye doesn't look like it wants to fight anymore." in said(ch)


def test_gate_takes_one_to_the_one_sought(players, said, no_saves):
    ch = players("Mbgater", guild="channeler")
    far = _room(3054)
    guard = spawn_mob(CITYGUARD, far, level=5)
    guard.name = handler_magic.target_name = "mbgatetarget"
    guard.imm_flags = guard.res_flags = 0
    cast_on("gate", ch, None, kind=merc.TARGET_NONE)
    assert ch.in_room is far and "You step through a gate and vanish." in said(ch)
    gone(guard)


def test_a_svirfnebli_sneaks_on_through_a_gate(players, no_saves):
    """KBK magic.c 3549 un_sneak: not races 3, 4 and 5 (act_move.c 2339),
    which are elf, svirfnebli and dark-elf (const.c race_table 183-210)."""
    ch, friend = players("Mbgatesn", guild="channeler", race="svirfnebli"), players("Mbgatefr", room_vnum=3001)
    ch.packs["kbk"].newbie = friend.packs["kbk"].newbie = False
    ch.affected_by |= AffectFlag.SNEAK
    handler_magic.target_name = "mbgatefr"
    cast_on("gate", ch, None, kind=merc.TARGET_NONE)
    assert ch.in_room is friend.in_room and ch.affected_by & AffectFlag.SNEAK


def test_gate_fails_in_a_fight_and_past_ones_level(players, said, no_saves):
    ch = players("Mbgatef", guild="channeler", level=20)
    guard = spawn_mob(CITYGUARD, _room(3054), level=30)
    handler_magic.target_name = "cityguard"
    start = ch.in_room
    cast_on("gate", ch, None, kind=merc.TARGET_NONE)
    assert ch.in_room is start and "You failed." in said(ch)
    ch.fighting = guard
    cast_on("gate", ch, None, kind=merc.TARGET_NONE)
    assert "You can't concentrate enough." in said(ch)
    ch.fighting = None
    gone(guard)


def test_giant_strength_adds_damage_dealt(players, said):
    ch = players("Mbgiant", guild="channeler", level=30)
    cast_on("giant strength", ch, ch)
    assert {(paf.location, paf.modifier, paf.duration) for paf in ch.affected} == {(merc.APPLY_STR, 3, 30), (30, 2, 30)}
    assert "Your muscles surge with heightened power!" in said(ch)
    cast_on("giant strength", ch, ch)
    assert "You are already as strong as you can get!" in said(ch)


def test_harm_never_deals_past_100(players, monkeypatch, no_saves):
    ch = players("Mbharm", guild="healer")
    guard = spawn_mob(CITYGUARD, ch.in_room)
    guard.hit = guard.max_hit = 5000
    dealt = []
    fight_lib = __import__("rom24").api.pack_module("kbk/lib/fight.py")
    monkeypatch.setattr(fight_lib, "damage", lambda ch, victim, dam, dt, dam_type, show=True: dealt.append((dam, dt, dam_type)))
    cast_on("harm", ch, guard)
    assert dealt == [(100, "harm", merc.DAM_HARM)]
    gone(guard)


def test_haste_takes_slow_off_first(players, said):
    ch = players("Mbhaste", guild="channeler", level=32)
    ch.affect_add(handler_game.AFFECT_DATA(type="slow", duration=5, bitvector=AffectFlag.SLOW))
    ch.affected_by |= AffectFlag.SLOW
    cast_on("haste", ch, ch)
    assert "You start moving at normal speed again." in said(ch)
    assert not ch.is_affected("slow") and not ch.is_affected(AffectFlag.HASTE)
    cast_on("haste", ch, ch)
    paf = ch.affected[-1]
    assert (paf.modifier, paf.duration, paf.packs["kbk"].affect_list_msg) == (
        4, 16, "increases likelihood of attacks and dexterity by 4",
    )
    assert "You feel yourself moving more quickly." in said(ch)
    cast_on("haste", ch, ch)
    assert "You can't move any faster!" in said(ch)


def test_heat_metal_does_nothing(players, said):
    ch = players("Mbheat", guild="channeler")
    guard = spawn_mob(CITYGUARD, ch.in_room)
    hit = guard.hit
    cast_on("heat metal", ch, guard)
    assert guard.hit == hit and said(ch) == "" and const.SPELLS.source("heat metal").startswith("kbk/")
    gone(guard)


def test_identify_shows_kbks_lines(players, said):
    ch = players("Mbident", guild="channeler")
    sword = spawn_item(LONGSWORD, ch)
    cast_on("identify", ch, sword, kind=merc.TARGET_ITEM)
    out = said(ch)
    assert "Weight is %d, value is" % sword.weight in out
    assert "Material is %s.\n" % sword.material in out
    assert "restrict flags none.\n" in out
    assert "Weapon type is sword.\n" in out and "Damage is 7d6 (average 24).\n" in out


def test_identify_names_restrictions_and_a_staff(players, said):
    ch = players("Mbident2", guild="channeler")
    sword = spawn_item(LONGSWORD, ch)
    sword.value[0] = "staff"
    instance.item_templates[LONGSWORD].packs["kbk"].restrict = ["human", "assassin"]
    try:
        cast_on("identify", ch, sword, kind=merc.TARGET_ITEM)
    finally:
        instance.item_templates[LONGSWORD].packs["kbk"].restrict = []
    out = said(ch)
    assert "restrict flags human_onlyassassin_only.\n" in out and "Weapon type is staff.\n" in out


def test_infravision(players, said):
    ch = players("Mbinfra", guild="channeler", level=20)
    cast_on("infravision", ch, ch)
    paf = ch.affected[-1]
    assert (paf.duration, paf.packs["kbk"].affect_list_msg) == (40, "grants dark vision")
    assert "Your eyes glow red." in said(ch)
    cast_on("infravision", ch, ch)
    assert "You can already see in the dark." in said(ch)


def test_invisibility_and_the_faerie_fire_that_stops_it(players, said):
    ch = players("Mbinvis", guild="channeler", level=20)
    cast_on("invisibility", ch, ch)
    assert ch.is_affected(AffectFlag.INVISIBLE) and ch.affected[-1].duration == 32
    assert "You fade out of existence." in said(ch)
    sword = spawn_item(LONGSWORD, ch)
    cast_on("invisibility", ch, sword, kind=merc.TARGET_ITEM)
    assert "You must be crazy." in said(ch) and not sword.extra_flags & ExtraFlag.INVIS
    other = players("Mbinvisf", guild="channeler")
    other.affect_add(handler_game.AFFECT_DATA(type="faerie fire", duration=2))
    cast_on("invisibility", other, other)
    assert "You can't turn invisible while revealed." in said(other)


def test_know_alignment_tells_the_ethos(players, said):
    ch = players("Mbknow", guild="healer")
    other = players("Mbknown", guild="healer")
    other.alignment = 0
    other.packs["kbk"].ethos = -1000
    cast_on("know alignment", ch, other)
    out = said(ch)
    assert "Mbknown doesn't have a firm moral commitment." in out
    assert "Mbknown has absolutely no cares for the law." in out


def test_lightning_bolt_and_grounding(players, said, monkeypatch, no_saves):
    ch = players("Mbbolt", guild="elementalist", level=20)
    guard = spawn_mob(CITYGUARD, ch.in_room)
    dealt = []
    fight_lib = __import__("rom24").api.pack_module("kbk/lib/fight.py")
    monkeypatch.setattr(fight_lib, "damage", lambda ch, victim, dam, dt, dam_type, show=True: dealt.append((dam, dam_type)))
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("lightning bolt", ch, guard)
    assert dealt == [(88, merc.DAM_LIGHTNING)]  # 2 * dam_each[20]; no spellcraft
    ch.affect_add(handler_game.AFFECT_DATA(type="grounding", duration=2))
    cast_on("lightning bolt", ch, guard)
    assert "The electricity fizzles at your feet." in said(ch) and len(dealt) == 1
    gone(guard)


def test_magic_missile(players, monkeypatch):
    ch = players("Mbmissile", guild="elementalist", level=60)
    guard = spawn_mob(CITYGUARD, ch.in_room)
    dealt = []
    fight_lib = __import__("rom24").api.pack_module("kbk/lib/fight.py")
    monkeypatch.setattr(fight_lib, "damage", lambda ch, victim, dam, dt, dam_type, show=True: dealt.append((dam, dam_type)))
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: True)
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("magic missile", ch, guard)
    assert dealt == [(3, merc.DAM_ENERGY)]  # level 50's row: 14 / 2 = 7, halved on the save
    gone(guard)


def test_locate_object_names_the_thing_and_its_carrier(players, said, monkeypatch):
    ch = players("Mblocate", guild="channeler", level=50)
    guard = spawn_mob(CITYGUARD, _room(3054), level=5)
    sword = spawn_item(LONGSWORD, guard)
    sword.name = handler_magic.target_name = "mblocatesword"
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("locate object", ch, None, kind=merc.TARGET_NONE)
    out = said(ch)
    assert out == "A polished steel longsword is carried by %s\n" % guard.short_descr
    guard.affect_add(handler_game.AFFECT_DATA(type="cloak form", duration=2))
    cast_on("locate object", ch, None, kind=merc.TARGET_NONE)
    assert "Nothing like that in heaven or earth." in said(ch)
    gone(guard)


def test_mass_healing_heals_ones_group(players, said):
    ch = players("Mbmass", guild="healer")
    friend = players("Mbmassf", guild="healer")
    stranger = players("Mbmasss", guild="healer")
    friend.leader = ch.instance_id
    for one in (ch, friend, stranger):
        one.hit, one.move = 100, 990
    cast_on("mass healing", ch, None, kind=merc.TARGET_NONE)
    assert (ch.hit, friend.hit, stranger.hit) == (200, 200, 100)
    assert (ch.move, friend.move) == (1000, 1000)
    assert "A warm feeling fills your body." in said(friend) and "You feel fully refreshed!" in said(ch)


def test_mass_invis(players, said):
    ch = players("Mbminvis", guild="channeler", level=40)
    friend = players("Mbminvisf", guild="channeler")
    friend.leader = ch.instance_id
    cast_on("mass invis", ch, None, kind=merc.TARGET_NONE)
    assert friend.is_affected(AffectFlag.INVISIBLE) and ch.is_affected(AffectFlag.INVISIBLE)
    paf = friend.affected[-1]
    assert (paf.level, paf.duration, paf.packs["kbk"].affect_list_msg) == (20, 24, "grants invisibility")
    assert "You slowly fade out of existence." in said(friend) and "Ok." in said(ch)


def test_pass_door(players, said, monkeypatch):
    ch = players("Mbpass", guild="channeler", level=40)
    monkeypatch.setattr(__import__("rom24").game_utils, "number_bits", lambda width: 1)
    cast_on("pass door", ch, ch)
    paf = ch.affected[-1]
    assert (paf.duration, paf.packs["kbk"].affect_list_msg) == (10, "grants the ability to pass through doors")
    assert "You turn translucent." in said(ch)
    cast_on("pass door", ch, ch)
    assert "You are already out of phase." in said(ch)


def test_plague_is_a_malady_of_the_caster(players, said, no_saves):
    ch = players("Mbplague", guild="necromancer", level=40)
    guard = spawn_mob(CITYGUARD, ch.in_room)
    cast_on("plague", ch, guard)
    paf = guard.affected[-1]
    assert (paf.level, paf.duration, paf.packs["kbk"].aftype, paf.packs["kbk"].owner_name) == (30, 12, 3, "Mbplague")
    assert guard.is_affected(AffectFlag.PLAGUE)
    guard.affect_strip("plague")
    guard.act |= ActFlag.UNDEAD
    cast_on("plague", ch, guard)
    assert not guard.is_affected("plague") and "seems to be unaffected." in said(ch)
    gone(guard)


def test_poison_lasts_level_over_8(players, said, no_saves):
    ch = players("Mbpoison", guild="necromancer", level=40)
    guard = spawn_mob(CITYGUARD, ch.in_room)
    cast_on("poison", ch, guard)
    paf = guard.affected[-1]
    assert (paf.duration, paf.modifier, paf.packs["kbk"].owner_name) == (5, -2, "Mbpoison")
    assert guard.is_affected(AffectFlag.POISON)
    gone(guard)


def test_poison_envenoms_a_weapon_only_by_kbks_object_target(players, said):
    ch = players("Mbenvenom", guild="necromancer", level=40)
    sword = spawn_item(LONGSWORD, ch)
    cast_on("poison", ch, sword, kind=merc.TAR_OBJ_INV)
    assert "You can't seem to envenom" in said(ch)  # it is blessed or burn-proof
    sword.extra_flags &= ~(ExtraFlag.BLESS | ExtraFlag.BURN_PROOF)
    cast_on("poison", ch, sword, kind=merc.TAR_OBJ_INV)
    assert sword.weapon_flags & WeaponFlag.POISON and "is coated with deadly venom." in said(ch)
    beer = spawn_item(BEER, ch)
    cast_on("poison", ch, beer, kind=merc.TAR_OBJ_INV)
    assert beer.value[3] == 1


def test_the_stock_spells_here_are_kbks():
    names = (
        "frenzy gate|giant strength|harm|haste|heat metal|identify|infravision|invisibility|know alignment|"
        "lightning bolt|locate object|magic missile|mass healing|mass invis|pass door|plague|poison"
    ).replace("frenzy gate", "frenzy|gate").split("|")
    assert all(const.SPELLS.source(name).startswith("kbk/spells/") for name in names)
