"""KBK's fight skills (fight.c, morefight.c): the defenses of lib/fight.py,
KBK's death (hooks/skills_fight_death.py), and the commands and spells of
commands/skills_fight_*.py and spells/skills_fight_spells.py."""

import pytest
from helpers import _room, pin_range, run, spawn_item, spawn_mob

from rom24 import api, const, fight, game_utils, handler_game, instance, merc
from rom24.flags import AffectFlag

CITYGUARD, SWORD, DAGGER, SHIELD = 3060, 3022, 3021, 3097


def kfight():
    return api.pack_module("kbk/lib/fight.py")


def kstate():
    return api.pack_module("kbk/lib/state.py")


def gone(*mobs):
    for mob in mobs:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


@pytest.fixture
def pair(players):
    """An attacker and a defender, both bare-handed warriors of level 50,
    with no hitroll."""
    ch, victim = players("Sfatt"), players("Sfdef")
    for one in (ch, victim):
        one.hitroll = 0
        one.learned = {}
    return ch, victim


def teach(monkeypatch, ch, name, percent=100):
    """``ch`` has learned the skill, and its class may use it from level 1."""
    monkeypatch.setitem(ch.guild.skills, name, (1, 1))
    ch.learned[name] = percent


def wield(ch, vnum, kind=None, to_loc="main_hand"):
    item = spawn_item(vnum, ch)
    if kind:
        item.value[0] = kind
    ch.equip(item, True, False, False, to_loc)
    return item


# --- the defenses ------------------------------------------------------------------------------


def test_parry_needs_a_weapon_and_says_how_well(pair, said, monkeypatch):
    ch, victim = pair
    teach(monkeypatch, victim, "parry")
    rolls = []
    pin_range(monkeypatch, lambda a, b: rolls.append((a, b)) or a)
    assert not kfight().check_parry(ch, victim, merc.TYPE_HIT)  # a player with bare hands does not parry
    assert rolls == []
    wield(victim, SWORD, "sword")
    said(victim)
    assert kfight().check_parry(ch, victim, merc.TYPE_HIT)
    noun = kfight().attack_noun(ch, merc.TYPE_HIT)
    assert "You masterfully deflect Sfatt's %s with your sword." % noun in said(victim)
    assert "Sfdef masterfully deflects your %s with its sword." % noun in said(ch)


def test_parry_misses_on_a_high_roll(pair, monkeypatch):
    ch, victim = pair
    teach(monkeypatch, victim, "parry")
    wield(victim, SWORD, "sword")
    pin_range(monkeypatch, lambda a, b: b)
    assert not kfight().check_parry(ch, victim, merc.TYPE_HIT)


def test_dodge(pair, said, monkeypatch):
    ch, victim = pair
    teach(monkeypatch, victim, "dodge")
    pin_range(monkeypatch, lambda a, b: a)
    said(victim)
    assert kfight().check_dodge(ch, victim, merc.TYPE_HIT)
    text = said(victim)
    noun = kfight().attack_noun(ch, merc.TYPE_HIT)
    assert any(line % noun in text for line in (
        "You deftly dodge Sfatt's %s.", "You gracefully sidestep Sfatt's %s.", "You dodge Sfatt's %s.",
    ))


def test_shield_block_and_the_strike_of_justice(pair, said, monkeypatch):
    ch, victim = pair
    teach(monkeypatch, victim, "shield block")
    pin_range(monkeypatch, lambda a, b: a)
    assert not kfight().check_shield_block(ch, victim, merc.TYPE_HIT)  # no shield
    wield(victim, SHIELD, to_loc="off_hand")
    said(victim)
    assert kfight().check_shield_block(ch, victim, merc.TYPE_HIT)
    noun = kfight().attack_noun(ch, merc.TYPE_HIT)
    assert "You block Sfatt's %s with your shield." % noun in said(victim)
    victim.affect_add(handler_game.AFFECT_DATA(type="shield of justice", duration=5))
    mob = spawn_mob(CITYGUARD, victim.in_room)
    hp = mob.hit
    assert kfight().check_shield_block(mob, victim, merc.TYPE_HIT)
    assert "you execute a powerful counterattack!" in said(victim)
    assert mob.hit < hp  # the strike of justice
    fight.stop_fighting(victim, True)
    gone(mob)


def test_spin_with_a_staff(pair, said, monkeypatch):
    ch, victim = pair
    teach(monkeypatch, victim, "spin")
    teach(monkeypatch, victim, "staff")
    pin_range(monkeypatch, lambda a, b: a)
    assert not kfight().check_spin(ch, victim, merc.TYPE_HIT)
    wield(victim, SWORD, "staff")
    said(victim)
    assert kfight().check_spin(ch, victim, merc.TYPE_HIT)
    assert "You masterfully spin your staff, blocking Sfatt's" in said(victim)


def test_distance_keeps_at_bay_or_strikes_back(pair, said, monkeypatch):
    ch, victim = pair
    teach(monkeypatch, victim, "distance")
    pole = wield(victim, SWORD, "polearm")
    rolls = iter([1, 100])  # within the chance, not within a quarter of it
    pin_range(monkeypatch, lambda a, b: next(rolls) if (a, b) == (1, 100) else a)
    said(victim)
    assert kfight().check_distance(ch, victim, merc.TYPE_HIT)
    assert "You keep Sfatt's %s at bay with your polearm." % kfight().attack_noun(ch, merc.TYPE_HIT) in said(victim)
    pin_range(monkeypatch, lambda a, b: a)
    ch.wait = 0
    assert kfight().check_distance(ch, victim, merc.TYPE_HIT)
    assert "You keep Sfatt at bay with your %s, knocking" % pole.short_descr in said(victim)
    assert ch.wait == int(merc.PULSE_VIOLENCE * 1.5)


def test_ironhands_and_unarmed_defense(pair, said, monkeypatch):
    ch, victim = pair
    teach(monkeypatch, victim, "ironhands")
    pin_range(monkeypatch, lambda a, b: a)
    noun = kfight().attack_noun(ch, merc.TYPE_HIT)
    said(victim)
    assert kfight().check_ironhands(ch, victim, merc.TYPE_HIT)
    assert "You parry Sfatt's %s." % noun in said(victim)
    teach(monkeypatch, victim, "unarmed defense")
    assert kfight().check_unarmed_defense(ch, victim, merc.TYPE_HIT)
    assert "You deftly avoid Sfatt's %s." % noun in said(victim)
    wield(victim, SWORD, "sword")
    assert not kfight().check_unarmed_defense(ch, victim, merc.TYPE_HIT)


def test_a_ward_of_magnetism_repels_metal(pair, said, monkeypatch):
    ch, victim = pair
    sword = wield(ch, SWORD, "sword")
    sword.material = "iron"
    victim.affect_add(handler_game.AFFECT_DATA(type="ward of magnetism", duration=5))
    pin_range(monkeypatch, lambda a, b: a)
    said(victim)
    assert kfight().check_shield_magnetism(ch, victim, merc.TYPE_HIT)
    assert "is repelled by your ward of magnetism." in said(victim)
    sword.material = "wood"
    assert not kfight().check_shield_magnetism(ch, victim, merc.TYPE_HIT)


def test_agility_is_the_quest_dodge(pair, said, monkeypatch):
    ch, victim = pair
    teach(monkeypatch, victim, "agility")
    pin_range(monkeypatch, lambda a, b: a)
    said(victim)
    assert kfight().check_questdodge(ch, victim, merc.TYPE_HIT)
    assert "evade Sfatt's" in said(victim)


def test_restrike_after_a_parry(pair, said, monkeypatch):
    ch, victim = pair
    teach(monkeypatch, ch, "restrike")
    wield(ch, DAGGER, "dagger")
    pin_range(monkeypatch, lambda a, b: a)
    said(ch)
    kfight().check_restrike(ch, victim)
    assert "You rapidly redirect your dagger midway through Sfdef's parry." in said(ch)


def test_a_ward_of_diminution_takes_the_pain(pair, said, monkeypatch):
    ch, victim = pair
    victim.affect_add(handler_game.AFFECT_DATA(type="ward of diminution", duration=5, modifier=0))
    pin_range(monkeypatch, lambda a, b: a)
    said(victim)
    assert kfight().check_ward_diminution(victim, ch, 40, merc.DAM_BASH, merc.TYPE_HIT)
    ward = next(paf for paf in victim.affected if paf.type == "ward of diminution")
    assert ward.modifier == 40 and kstate().affect(ward).aftype == kstate().AFT_POWER
    assert "Your ward absorbs the pain of Sfatt's attack!" in said(victim)
    assert not kfight().check_ward_diminution(victim, ch, 40, merc.DAM_FIRE, merc.TYPE_HIT)


def test_a_blow_is_parried_in_damage(pair, said, monkeypatch):
    """damage_newer asks the defenses in KBK's order: a parry stops the blow."""
    ch, victim = pair
    teach(monkeypatch, victim, "parry")
    wield(victim, SWORD, "sword")
    pin_range(monkeypatch, lambda a, b: a)
    mob = spawn_mob(CITYGUARD, victim.in_room)
    hp = victim.hit
    said(victim)
    assert not kfight().damage(mob, victim, 50, merc.TYPE_HIT, merc.DAM_BASH, True)
    assert victim.hit == hp and "masterfully deflect" in said(victim)
    fight.stop_fighting(victim, True)
    gone(mob)


# --- death ---------------------------------------------------------------------------------


def test_a_player_dies_and_rises_at_recall(pair, said, monkeypatch):
    ch, victim = pair
    victim.perm_hit, victim.perm_mana, victim.perm_move = 500, 300, 200
    held = kstate().char(victim)
    held.last_fight_name = "Sfatt"
    kfight().raw_kill(ch, victim)
    assert victim.in_room.vnum == 3054
    assert (victim.hit, victim.mana, victim.move) == (250, 150, 100)
    assert victim.condition[merc.COND_HUNGER] == 48 and held.last_fight_name == ""
    spirit = next(paf for paf in victim.affected if kstate().affect(paf).name == "ghost")
    assert spirit.bitvector & AffectFlag.PASS_DOOR and spirit.duration == 20
    assert "You have died and turned into an invincible ghost for a few minutes." in said(victim)
    assert "you find yourself holding 5 quest credits!" in said(ch)
    assert kstate().char(ch).quest_credits == 5
    # The quest guard stays at the next death: no credits again.
    victim.position = merc.POS_STANDING
    kfight().raw_kill(ch, victim)
    assert kstate().char(ch).quest_credits == 5
    assert victim.is_affected("quest guard")


def test_the_practice_dummy_rises(players, said):
    ch = players("Sfdummy")
    dummy = spawn_mob(3059, ch.in_room)
    said(ch)
    kfight().raw_kill(ch, dummy)
    assert dummy.instance_id in instance.characters
    assert "skull glows brightly" in said(ch)
    gone(dummy)


def test_a_bond_with_necruvian_siphons_life(pair, said):
    ch, victim = pair
    victim.alignment = 1000
    ch.affect_add(handler_game.AFFECT_DATA(type="darkshout", duration=5, modifier=6))
    ch.hit = 10
    kfight().raw_kill(ch, victim)
    assert "siphon life from the lifeless body of Sfdef" in said(ch)
    assert ch.hit > 10


def test_followers_go_with_the_dead(players):
    ch = players("Sffollow")
    pet = spawn_mob(CITYGUARD, ch.in_room)
    pet.master = ch.instance_id
    mob = spawn_mob(CITYGUARD, ch.in_room)
    kfight().raw_kill(mob, ch)
    assert pet.instance_id not in instance.characters
    gone(mob)
