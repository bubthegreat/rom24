"""KBK morecabal.c's spells (spells/cabals_spells.py)."""

import pytest
from helpers import pin_range, spawn_mob

from rom24 import api, const, fight, handler_magic, instance, merc
from rom24.flags import AffectFlag, ImmFlag, PlrFlag, RoomFlag, WeaponFlag

CITYGUARD = 3060
SPELLS = (
    "guard call", "bloodthirst", "scourge", "divine aura", "darkforge", "stalker", "pandemonium", "wall of thorns",
    "shield of the onyx vanguard", "mantle of maehslin", "dragonweapon", "eavesdrop", "hallow cry", "vigilance",
    "shield of order",
)


def cast_on(name, ch, target=None, arg="", level=None):
    handler_magic.target_name = arg
    const.skill_table[name].spell_fun(name, ch.level if level is None else level, ch, target, merc.TARGET_CHAR)


def kbk(thing):
    return thing.packs["kbk"]


def gone(*things):
    for thing in things:
        if getattr(thing, "is_living", False):
            thing.fighting = None
            if thing.instance_id in instance.characters:
                thing.extract(True)
        elif thing.instance_id in instance.items:
            thing.extract()


def room_where(test):
    return next(room for room in instance.rooms.values() if test(room))


def mine(ch, before):
    return [instance.items[i] for i in ch.inventory if i not in before]


@pytest.fixture(autouse=True)
def powered(monkeypatch):
    """No cabal has lost its power (the items lie where the area puts them)."""
    helpers = api.pack_module("kbk/lib/cabals_helpers.py")
    monkeypatch.setattr(helpers, "cabal_down", lambda ch, cabal, show: False)


@pytest.fixture
def no_save(monkeypatch):
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)


def member(players, name, cabal, **more):
    ch = players(name, **more)
    kbk(ch).cabal = cabal
    return ch


def test_all_are_kbks(booted_world):
    for name in SPELLS:
        assert const.SPELLS.source(name).startswith("kbk/spells/cabals_spells"), name


def test_a_ghost_has_no_cabal_powers(players, said):
    ch = players("Cbghost", ghost=True)
    kbk(ch).cabal = "enforcer"
    cast_on("vigilance", ch, ch)
    assert said(ch) == "The dead have no part in cabals.\n" and not ch.is_affected("vigilance")


def test_the_power_is_lost_with_the_item(players, said, monkeypatch):
    helpers = api.pack_module("kbk/lib/cabals_helpers.py")
    monkeypatch.setattr(helpers, "cabal_down", lambda ch, cabal, show: ch.send("You cannot find the Cabal power within you.\n") or True)
    ch = member(players, "Cbdown", "enforcer")
    cast_on("vigilance", ch, ch)
    assert said(ch) == "You cannot find the Cabal power within you.\n" and not ch.is_affected("vigilance")


def test_bloodthirst(players, said, monkeypatch):
    ch = member(players, "Cbblood", "rager")
    ch.learned["bloodthirst"] = 100
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("bloodthirst", ch)
    assert "You hunger for blood!" in said(ch)
    mods = {paf.location: paf.modifier for paf in ch.affected if paf.type == "bloodthirst"}
    assert mods == {merc.APPLY_HITROLL: 20, merc.APPLY_DAMROLL: 20, merc.APPLY_AC: 100, merc.APPLY_DEX: 4}
    assert ch.affected_by & AffectFlag.HASTE and kbk(ch.affected[0]).aftype == 2
    cast_on("bloodthirst", ch)
    assert said(ch) == "Your thirst for blood continues.\n"


def test_bloodthirst_passes_and_needs_the_skill(players, said, monkeypatch):
    ch = member(players, "Cbthirst", "rager")
    cast_on("bloodthirst", ch)
    assert said(ch) == "Huh?\n"
    ch.learned["bloodthirst"] = 1
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("bloodthirst", ch)
    assert said(ch) == "You feel bloodthirsty for a moment, but it passes.\n" and not ch.is_affected("bloodthirst")


def test_divine_aura(players, said):
    ch = players("Cbaura")
    cast_on("divine aura", ch)
    assert said(ch) == "You feel an aura surround you and lift you from the ground.\n"
    assert {(paf.type, paf.location, paf.modifier) for paf in ch.affected} == {
        ("divine aura", merc.APPLY_AC, -150), ("divine aura", merc.APPLY_HITROLL, 15),
        ("divine aura", merc.APPLY_SAVING_SPELL, -15), ("fly", merc.APPLY_NONE, 0),
    }
    assert ch.affected_by & AffectFlag.FLYING
    cast_on("divine aura", ch)
    assert said(ch) == "You already have an aura.\n"


def test_shield_of_the_onyx_vanguard(players, said):
    ch = member(players, "Cbonyx", "ancient")
    cast_on("shield of the onyx vanguard", ch)
    assert "A putrid black ooze begins to seep" in said(ch)
    assert ch.res_flags & ImmFlag.HOLY
    assert any(paf.location == merc.APPLY_SAVES and paf.modifier == -8 and paf.duration == 10 for paf in ch.affected)


def test_mantle_of_maehslin(players, said):
    ch = players("Cbmantle")
    cast_on("mantle of maehslin", ch, ch)
    assert said(ch) == "A fitful violet glow begins to surround you, radiating a chill wind.\n"
    paf = next(paf for paf in ch.affected if paf.type == "mantle of maehslin")
    assert paf.duration == 50 // 6 and kbk(paf).affect_list_msg == "grants a chance to deliver an additional attack"
    cast_on("mantle of maehslin", ch, ch)
    assert said(ch) == "You already have it.\n"


def test_darkforge(players, said):
    ch = players("Cbforge")
    before = list(ch.inventory)
    cast_on("darkforge", ch, arg="sword")
    assert said(ch) == "You master the unholy and darkforge yourself a sword.\n"
    (sword,) = mine(ch, before)
    assert sword.vnum == 3811 and sword.timer == 60 and ch.mana == 970 and ch.is_affected("dark sword")
    cast_on("darkforge", ch, arg="sword")
    assert said(ch) == "You cannot darkforge another sword yet.\n"
    cast_on("darkforge", ch)
    assert said(ch) == "You must choose either a sword, dagger or whip.\n"
    gone(sword)


def test_pandemonium(players, said, no_save, monkeypatch):
    ch = member(players, "Cbpande", "outlaw")
    victim = players("Cbvictim")
    friend = member(players, "Cboutlaw", "outlaw")
    there = room_where(lambda room: room.vnum == 3001)
    monkeypatch.setattr(api.pack_module("kbk/lib/progs_helpers.py"), "random_room", lambda vch: there)
    cast_on("pandemonium", ch)
    out = said(victim)
    assert "Pandemonium has been perpetrated.\n" in out and "The world spins around ou" in out
    assert victim.in_room is there and friend.in_room is ch.in_room
    assert all(victim.is_affected(name) for name in ("confuse", "garble", "blindness", "change sex"))
    assert sum(paf.type == "pandemonium" for paf in ch.affected) == 1
    said(ch)
    cast_on("pandemonium", ch)
    assert said(ch) == "You haven't regained enough energy to cause such great pandemonium.\n"


def test_dragonweapon(players, said):
    ch = member(players, "Cbdragon", "knight")
    before = list(ch.inventory)
    cast_on("dragonweapon", ch, arg="'two-handed sword'")
    assert said(ch) == "You create a two-handed bastard sword named 'Virtue'.\n"
    (blade,) = mine(ch, before)
    assert blade.value[0] == "sword" and blade.value[1:3] == [5, 12] and blade.timer == 24
    assert const.attack_table[blade.value[3]].name == "slash" and blade.weapon_flags & WeaponFlag.TWO_HANDED
    assert blade.description == "A two-handed bastard sword named 'Virtue' is here."
    assert sorted(paf.location for paf in blade.affected) == [merc.APPLY_HITROLL, merc.APPLY_DAMROLL]
    kbk(ch).induct = 5
    cast_on("dragonweapon", ch, arg="dagger")
    (shadowbane,) = [obj for obj in mine(ch, before) if obj is not blade]
    assert shadowbane.short_descr == "'Shadowbane' the Bringer of Light" and shadowbane.timer == 0
    assert said(ch) == "You create 'Shadowbane' the Bringer of Light.\n"
    gone(blade, shadowbane)


def test_dragonweapon_dagger_is_capitalized_and_a_bad_word_is_refused(players, said):
    ch = member(players, "Cbdagger", "knight")
    before = list(ch.inventory)
    cast_on("dragonweapon", ch, arg="dagger")
    (dagger,) = mine(ch, before)
    assert dagger.description == "A gleaming dagger named 'light' is here."
    said(ch)
    cast_on("dragonweapon", ch, arg="bow")
    assert said(ch).startswith("You can't make a dragonweapon like that!\n")
    assert mine(ch, before) == [dagger]
    gone(dagger)


def test_scourge(players, said, no_save, monkeypatch):
    ch = member(players, "Cbscourge", "arcana")
    mob = spawn_mob(CITYGUARD, ch.in_room)
    mob.hit = mob.max_hit = 30000
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("scourge", ch)
    assert "You conjure a fireball into the room!" in said(ch)
    assert mob.is_affected("blindness") and mob.is_affected("poison") and mob.is_affected("weaken")
    assert mob.hit < 30000
    fight.stop_fighting(ch, True)
    gone(mob)


def test_wall_of_thorns_waits_for_room_affects(players, said):
    ch = member(players, "Cbthorns", "sylvan")
    cast_on("wall of thorns", ch)
    assert said(ch) == "There isn't enough foliage here to call a wall of thorns.\n"
    wilds = api.pack_module("kbk/commands/cmds_world_move2.py").WILDERNESS
    room_where(lambda room: room.sector_type in wilds).put(ch)
    cast_on("wall of thorns", ch)
    assert said(ch) == "The wall of thorns spell does not work yet: it needs KBK's room affects.\n"


def test_eavesdrop(players, said):
    ch = member(players, "Cbears", "ancient")
    cast_on("eavesdrop", ch, arg="knight")
    assert said(ch) == "You open your spy network with the knight cabal.\n" and kbk(ch).eavesdrop == 2
    cast_on("eavesdrop", ch, arg="ancient")
    assert said(ch) == "You cannot eavesdrop on yourself.\n"
    cast_on("eavesdrop", ch, arg="none")
    assert said(ch) == "You close your spy network to the knight cabal.\n" and kbk(ch).eavesdrop == 0
    cast_on("eavesdrop", ch, arg="none")
    assert said(ch) == "You are not currently eavesdropping on any cabal.\n"
    cast_on("eavesdrop", ch, arg="nobody")
    assert said(ch) == "Syntax: call eavesdrop <cabal>\n"


def test_hallow_cry_waits_for_room_affects(players, said):
    ch = member(players, "Cbcry", "rager")
    cast_on("hallow cry", ch)
    assert said(ch) == "The hallow cry spell does not work yet: it needs KBK's room affects.\n"


def test_guard_call(players, said):
    ch = member(players, "Cbguards", "enforcer")
    room_where(lambda room: room.room_flags & RoomFlag.LAW and not kbk(room).cabal).put(ch)
    cast_on("guard call", ch)
    out = said(ch)
    assert "You shout out for guards!\nA guard contingent arrives to aid you.\n" in out
    guards = [who for who in instance.characters.values() if who.is_npc() and who.master == ch.instance_id]
    assert len(guards) == 3 and all(g.level == 50 and g.hitroll == 13 and g.damroll == 20 for g in guards)
    assert all(g.affected_by & AffectFlag.CHARM and g.leader == ch.instance_id for g in guards)
    ch.affect_strip("guard call")
    cast_on("guard call", ch)
    assert said(ch) == "You still have guards under your command!\n"
    gone(*guards)


def test_guard_call_needs_the_law(players, said):
    ch = member(players, "Cbnolaw", "enforcer")
    room_where(lambda room: not room.room_flags & RoomFlag.LAW and not kbk(room).cabal).put(ch)
    cast_on("guard call", ch)
    assert said(ch) == "You cannot call guards outside of protected areas!\n"


def test_vigilance(players, said):
    ch = member(players, "Cbvigil", "enforcer")
    cast_on("vigilance", ch, ch)
    assert said(ch) == "You become more alert.\n"
    assert ch.affected_by & AffectFlag.DETECT_INVIS and ch.affected_by & AffectFlag.DETECT_HIDDEN
    cast_on("vigilance", ch, ch)
    assert said(ch) == "You are already vigilant.\n"


def test_shield_of_order(players, said, monkeypatch):
    ch = member(players, "Cborder", "enforcer")
    before = list(ch.inventory)
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("shield of order", ch)
    (shield,) = mine(ch, before)
    assert said(ch) == "The Immortal lords of Enforcer provide you with %s.\n" % shield.short_descr
    assert shield.vnum == 4523 and shield.timer == 24 and shield.owner == "Cborder"
    assert next(paf for paf in ch.affected if paf.type == "shield of order").duration == 26
    gone(shield)


def test_stalker(players, said, monkeypatch):
    ch = member(players, "Cbstalk", "enforcer")
    victim = players("Cbcrook")
    cast_on("stalker", ch, arg="Cbcrook")
    assert said(ch).endswith("You can't do that.\n")
    victim.act |= api.flag(PlrFlag, "criminal", 1 << 28)
    run = []
    monkeypatch.setattr(api.pack_module("kbk/lib/progs_helpers.py"), "command", lambda who, name, arg: run.append((name, arg)))
    cast_on("stalker", ch, arg="Cbcrook")
    out = said(ch)
    assert out.startswith("You attempt to summon a stalker.\n") and "An invisible stalker arrives to stalk Cbcrook!\n" in out
    assert out.endswith("An invisible stalker has been sent to destroy the criminal!\n")
    assert "An invisible stalker arrives to stalk you!\n" in said(victim)
    stalker = next(who for who in instance.characters.values() if who.is_npc() and who.vnum == 2925)
    assert stalker.in_room is victim.in_room and stalker.level == 50 and stalker.damroll == 75
    assert kbk(stalker).last_fought == victim.instance_id and stalker.invis_level == merc.LEVEL_HERO
    assert run == [("shackles", "Cbcrook"), ("murder", "Cbcrook")]
    assert ch.is_affected("stalker")
    gone(stalker)
