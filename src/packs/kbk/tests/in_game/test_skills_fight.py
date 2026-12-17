"""KBK's fight skills (fight.c, morefight.c): the defenses of lib/fight.py,
KBK's death (hooks/skills_fight_death.py), and the commands and spells of
commands/skills_fight_*.py and spells/skills_fight_spells.py."""

import pytest
from helpers import pin_bits, pin_range, run, spawn_item, spawn_mob

from rom24 import api, const, fight, game_utils, handler_game, instance, merc
from rom24.flags import ActFlag, AffectFlag, ImmFlag, WeaponFlag

CITYGUARD, SWORD, DAGGER, SHIELD = 3060, 3022, 3021, 3097

SPECCED = [1, 2, 3, 4, 5, 6, 8, 10]  # KBK merc.h WEAPON_*: all, staff as spear and whip as flail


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
    """``ch`` has learned the skill, and its class may use it from level 1;
    one is specialized in every weapon (KBK get_skill)."""
    if ch.is_pc:
        ch.packs["kbk"].warrior_specs = SPECCED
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
    assert any(
        line % noun in text
        for line in (
            "You deftly dodge Sfatt's %s.",
            "You gracefully sidestep Sfatt's %s.",
            "You dodge Sfatt's %s.",
        )
    )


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


def test_a_bards_phantom_kills_for_its_owner(pair, said, monkeypatch):
    """KBK fight.c raw_kill_new 4046-4048: the phantom's kill is its
    owner's, and the owner gets the quest credits (4258-4265)."""
    from helpers import spawn_mob

    ch, victim = pair
    phantom = spawn_mob(3060, ch.in_room)
    kstate().char(phantom).owner = ch.instance_id
    real = kstate().mob_vnum
    monkeypatch.setattr(kstate(), "mob_vnum", lambda one: 2929 if one is phantom else real(one))
    kfight().raw_kill(phantom, victim)
    assert kstate().char(ch).quest_credits == 5 and "quest credits!" in said(ch)
    phantom.extract(True)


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


# ============================================================================================
# KBK's versions of stock's fight commands (commands/skills_fight_changed.py).
# ============================================================================================


CH_CITYGUARD, CH_SWORD, CH_DAGGER = 3060, 3022, 3020  # KBK: 3021 is a small sword


def ch_low(a, b):
    return a


@pytest.fixture
def ch_mob():
    made = []

    def make(ch, hit=100000):
        guard = spawn_mob(CH_CITYGUARD, ch.in_room)
        guard.hit = guard.max_hit = hit
        guard.imm_flags = guard.res_flags = guard.vuln_flags = ImmFlag(0)
        guard.affected_by = AffectFlag(0)
        made.append(guard)
        return guard

    yield make
    for guard in made:
        if guard.instance_id in instance.characters:
            guard.fighting = None
            guard.extract(True)


@pytest.fixture
def ch_pvp(monkeypatch):
    """Players may fight here (the engine asks for a clan)."""
    monkeypatch.setattr(fight, "is_safe", lambda ch, victim: False)


def ch_stop(*chars):
    for ch in chars:
        ch.fighting = None
        ch.position = merc.POS_STANDING


# --- berserk ---------------------------------------------------------------------------


def test_berserk_rages_with_kbks_numbers(players, monkeypatch):
    ch = players("Fcberserk")
    ch.learned = {"berserk": 100}
    ch.hit = 500
    pin_range(monkeypatch, ch_low)
    out = run(ch, "berserk")
    assert "Your pulse races as you are consumed by rage!" in out
    assert ch.mana == 900 and ch.hit == 500 + 50 * 4 and ch.move == int(1000 / 1.2)
    mods = {paf.location: paf.modifier for paf in ch.affected if paf.type == "berserk"}
    assert mods == {merc.APPLY_HITROLL: 10, merc.APPLY_DAMROLL: 10, merc.APPLY_AC: 150}
    assert all(paf.duration == 4 for paf in ch.affected if paf.type == "berserk")
    assert run(ch, "berserk") == "You get a little madder.\n"


def test_berserk_fails_for_one_without_mana(players):
    ch = players("Fcberserk2")
    ch.learned = {"berserk": 100}
    ch.mana = 50
    assert run(ch, "berserk") == "You can't get up enough energy.\n"
    ch.learned = {}
    assert run(ch, "berserk") == "You turn red in the face, but nothing happens.\n"


# --- bash -------------------------------------------------------------------------------


def test_bash_sends_the_victim_sprawling(players, ch_mob, monkeypatch):
    ch = players("Fcbash")
    ch.learned = {"bash": 100}
    guard = ch_mob(ch)
    guard.sex = merc.SEX_MALE
    pin_range(monkeypatch, ch_low)
    out = run(ch, "bash cityguard")
    assert "You slam into" in out and "and send him flying!" in out
    assert guard.position == merc.POS_RESTING and guard.wait >= 2 * merc.PULSE_VIOLENCE
    assert ch.wait == 24
    ch_stop(ch, guard)


def test_bash_fails_flat_and_slides_off_a_shield(players, ch_mob, monkeypatch):
    ch = players("Fcbash2")
    ch.learned = {"bash": 100}
    guard = ch_mob(ch)
    guard.level = 90
    pin_range(monkeypatch, lambda a, b: b)
    out = run(ch, "bash cityguard")
    assert "You fall flat on your face!" in out and ch.position == merc.POS_RESTING
    ch_stop(ch, guard)
    guard.affected.append(handler_game.AFFECT_DATA(type="protective shield", duration=5))
    ch.wait = 0
    assert "bash seems to slide around" in run(ch, "bash cityguard")
    assert ch.wait == merc.PULSE_VIOLENCE // 2


# --- dirt -------------------------------------------------------------------------------


def test_dirt_blinds_for_a_tick(players, ch_mob, monkeypatch):
    ch = players("Fcdirt")
    ch.learned = {"dirt kicking": 100}
    guard = ch_mob(ch)
    pin_range(monkeypatch, ch_low)
    run(ch, "dirt cityguard")
    paf = next(paf for paf in guard.affected if paf.type == "dirt kicking")
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_HITROLL, -4, 0)
    assert guard.is_affected(AffectFlag.BLIND)
    assert kstate().affect(paf).aftype == kstate().AFT_MALADY
    assert "already been blinded" in run(ch, "dirt cityguard")
    ch_stop(ch, guard)


def test_dirt_yells_between_players(players, ch_pvp, monkeypatch):
    ch, victim = players("Fcdirter"), players("Fcdirtee")
    ch.learned = {"dirt kicking": 100}
    pin_range(monkeypatch, ch_low)
    run(ch, "dirt fcdirtee")
    assert "You yell 'Help! Someone just kicked dirt in my eyes!'" in "".join(victim.captured)
    ch_stop(ch, victim)


# --- trip -------------------------------------------------------------------------------


def test_trip_puts_the_victim_down(players, ch_mob, monkeypatch):
    ch = players("Fctrip")
    ch.learned = {"trip": 100}
    guard = ch_mob(ch)
    pin_range(monkeypatch, ch_low)
    out = run(ch, "trip cityguard")
    assert "You trip the cityguard and the cityguard goes down!" in out.replace("The cityguard", "the cityguard")
    # KBK puts it down, and its own damage_newer stands it up to fight: it waits.
    assert guard.wait >= 2 * merc.PULSE_VIOLENCE and ch.wait == 24
    guard.position = merc.POS_RESTING
    assert "is already down." in run(ch, "trip cityguard")
    ch_stop(ch, guard)


def test_trip_into_a_prepared_assassin_breaks_a_leg(players, ch_mob, monkeypatch):
    ch = players("Fctrip2")
    ch.learned = {"trip": 100}
    guard = ch_mob(ch)
    guard.level = 50
    guard.affected.append(handler_game.AFFECT_DATA(type="preparation", duration=5))
    pin_range(monkeypatch, ch_low)
    out = run(ch, "trip cityguard")
    assert "dodges your trip, then kicks the inside of your knee!" in out
    paf = next(paf for paf in ch.affected if paf.type == "legbreak")
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_DEX, -9, 10)
    assert not guard.is_affected("preparation")
    ch_stop(ch, guard)


# --- kill, murder -------------------------------------------------------------------------


def test_kill_a_mob_but_murder_a_player(players, ch_mob):
    ch, other = players("Fckill"), players("Fckilled")
    assert run(ch, "kill fckilled") == "You must MURDER a player.\n"
    guard = ch_mob(ch)
    run(ch, "kill cityguard")
    assert ch.fighting == guard and ch.wait >= merc.PULSE_VIOLENCE
    ch_stop(ch, guard, other)


def test_murder_makes_the_victim_yell(players, ch_pvp, monkeypatch):
    ch, victim = players("Fcmurderer"), players("Fcmurdered")
    assert run(ch, "murde fcmurdered") == "If you want to MURDER, spell it out.\n"
    pin_range(monkeypatch, ch_low)
    run(ch, "murder fcmurdered")
    assert "You yell 'Help!  I am being attacked by Fcmurderer!'" in "".join(victim.captured)
    assert ch.fighting == victim
    ch_stop(ch, victim)


# --- backstab -------------------------------------------------------------------------------


def test_backstab_needs_a_dagger_and_strikes(players, ch_mob, monkeypatch):
    ch = players("Fcbackstab", guild="thief")
    assert run(ch, "backstab cityguard") == "You don't know how to backstab.\n"
    ch.learned = {"backstab": 100}
    guard = ch_mob(ch)
    assert run(ch, "bs cityguard") == "You must be wielding a weapon to backstab.\n"
    sword = spawn_item(CH_SWORD, ch)
    ch.equip(sword, True, False, False, "main_hand")
    # KBK: a main hand that is no dagger sends one to the second hand.
    assert run(ch, "backstab cityguard") == "You must be wielding a weapon to backstab.\n"
    second = spawn_item(CH_SWORD, ch)
    ch.raw_equip(second, "dual_wield")
    assert run(ch, "backstab cityguard") == "You need to be wielding a dagger to backstab.\n"
    ch.raw_unequip(second)
    ch.unequip("main_hand", silent=True)
    dagger = spawn_item(CH_DAGGER, ch)
    ch.equip(dagger, True, False, False, "main_hand")
    pin_range(monkeypatch, ch_low)
    out = run(ch, "backstab cityguard")
    assert "backstab" in out
    assert guard.hit < guard.max_hit and ch.fighting == guard
    assert ch.wait >= 24
    ch_stop(ch, guard)
    guard.hit = guard.max_hit // 2
    assert "is hurt and suspicious" in run(ch, "backstab cityguard")


# --- rescue, kick, disarm -------------------------------------------------------------------


def test_rescue_takes_the_fight(players, ch_mob, monkeypatch):
    ch, friend = players("Fcrescuer"), players("Fcrescued")
    ch.learned = {"rescue": 100}
    guard = ch_mob(ch)
    fight.set_fighting(friend, guard)
    fight.set_fighting(guard, friend)
    pin_range(monkeypatch, ch_low)
    assert "You rescue Fcrescued!" in run(ch, "rescue fcrescued")
    assert guard.fighting == ch and ch.fighting == guard and friend.wait >= 12
    assert run(ch, "rescue cityguard") == "Doesn't need your help!\n"
    ch_stop(ch, friend, guard)


def test_kick_deals_kbks_damage(players, ch_mob, monkeypatch):
    ch = players("Fckick")
    ch.learned = {"kick": 100}
    guard = ch_mob(ch)
    assert run(ch, "kick") == "You aren't fighting anyone.\n"
    fight.set_fighting(ch, guard)
    pin_range(monkeypatch, ch_low)
    out = run(ch, "kick")
    assert "kick" in out and guard.hit < guard.max_hit
    assert ch.wait >= 12
    ch_stop(ch, guard)


def test_disarm_sends_the_weapon_flying(players, ch_mob, monkeypatch):
    ch = players("Fcdisarm")
    ch.learned = {"disarm": 100, "sword": 100}
    assert run(ch, "disarm") == "You must wield a weapon to disarm.\n"
    ch.equip(spawn_item(CH_SWORD, ch), True, False, False, "main_hand")
    guard = ch_mob(ch)
    for number in list(guard.equipped.values()):
        if number:
            guard.get(instance.items[number])
    assert run(ch, "disarm") == "You aren't fighting anyone.\n"
    fight.set_fighting(ch, guard)
    assert run(ch, "disarm") == "Your opponent is not wielding a weapon.\n"
    guard.equip(spawn_item(CH_SWORD, guard), True, False, False, "main_hand")
    guard.wait = 5  # it does not pick the sword up again
    pin_range(monkeypatch, ch_low)
    out = run(ch, "disarm")
    assert "You disarm the cityguard!" in out.replace("The cityguard", "the cityguard")
    assert guard.get_eq("main_hand") is None
    ch_stop(ch, guard)


# --- slay -----------------------------------------------------------------------------------


def test_slay_stops_the_heart(players, ch_mob):
    ch = players("Fcslay", level=60)
    guard = ch_mob(ch)
    assert run(ch, "sla cityguard") == "If you want to SLAY, spell it out.\n"
    assert "You point at him and his heart stops!" in run(ch, "slay cityguard")
    assert guard.instance_id not in instance.characters


# --- flee -----------------------------------------------------------------------------------


def ch__exit_of(room):
    return next(door for door in range(6) if room.exit[door] and room.exit[door].to_room is not None)


def test_flee_leaves_the_fight_without_losing_experience(players, ch_mob, monkeypatch):
    ch = players("Fcflee", room_vnum=merc.ROOM_VNUM_TEMPLE)
    assert run(ch, "flee") == "You aren't fighting anyone.\n"
    guard = ch_mob(ch)
    fight.set_fighting(ch, guard)
    fight.set_fighting(guard, ch)
    door = ch__exit_of(ch.in_room)
    pin_range(monkeypatch, lambda a, b: door if (a, b) == (0, 5) else a)
    was_in, exp = ch.in_room, ch.exp
    out = run(ch, "flee")
    assert "You flee from combat!" in out and "exp" not in out
    assert ch.in_room != was_in and ch.fighting is None and ch.exp == exp
    ch_stop(guard)


def test_flee_held_by_aristaeia_and_binds(players, ch_mob):
    ch = players("Fcflee2")
    guard = ch_mob(ch)
    fight.set_fighting(ch, guard)
    ch.affected.append(handler_game.AFFECT_DATA(type="aristaeia", duration=5))
    assert run(ch, "flee") == "You are too filled with righteous wrath to flee!\n"
    ch.affected.clear()
    ch.affected.append(handler_game.AFFECT_DATA(type="binds", duration=5))
    assert "your bindings cause you to trip up and fall!" in run(ch, "flee")
    assert ch.fighting == guard
    ch_stop(ch, guard)


def test_flee_cut_off_by_a_polearm(players, ch_mob, monkeypatch):
    ch = players("Fcflee3")
    guard = ch_mob(ch)
    for number in list(guard.equipped.values()):
        if number:
            guard.get(instance.items[number])
    pole = spawn_item(CH_SWORD, guard)
    pole.value[0] = "polearm"
    guard.equip(pole, True, False, False, "main_hand")
    monkeypatch.setattr(guard, "get_skill", lambda name: 50 if name == "cutoff" else 0)
    fight.set_fighting(ch, guard)
    pin_range(monkeypatch, ch_low)
    assert "Your route of escape is cut off by" in run(ch, "flee")
    assert ch.fighting == guard
    ch_stop(ch, guard)


# ============================================================================================
# KBK's fight skills of fight.c 6211-7344 (commands/skills_fight_b.py) and its
# ============================================================================================


B_CITYGUARD, B_SWORD, B_DAGGER = 3060, 3022, 3021


@pytest.fixture
def b_mobs():
    made = []

    def make(room, hit=5000):
        mob = spawn_mob(B_CITYGUARD, room)
        mob.hit = mob.max_hit = hit
        mob.imm_flags = mob.res_flags = mob.vuln_flags = ImmFlag(0)
        made.append(mob)
        return mob

    yield make
    for mob in made:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def b_wield(ch, vnum, kind):
    weapon = spawn_item(vnum, ch)
    weapon.value[0] = kind
    ch.equip(weapon, True, False, False, "main_hand")
    assert ch.get_eq("main_hand") is weapon
    return weapon


def b_low(monkeypatch):
    """Every roll at its lowest: number_percent() is 1."""
    pin_range(monkeypatch, lambda a, b: a)


def b_high(monkeypatch):
    """Every roll at its highest: number_percent() is 100."""
    pin_range(monkeypatch, lambda a, b: b)


# --- circle -----------------------------------------------------------------------------------


def test_circle_needs_the_skill(players):
    ch = players("Sfbcircw", guild="warrior")
    assert run(ch, "circle") == "Circling? What's that?\n"


def test_circle_stabs_the_one_fought(players, b_mobs, monkeypatch):
    ch = players("Sfbcirc", guild="thief", level=30)
    ch.learned = {"circle stab": 100}
    b_wield(ch, B_DAGGER, "dagger")
    mob = b_mobs(ch.in_room)
    assert run(ch, "circle") == "But you aren't fighting anyone.\n"
    ch.fighting = mob
    b_low(monkeypatch)
    out = run(ch, "circle")
    assert "You circle around" in out and "to land a critical strike." in out
    assert mob.hit < mob.max_hit
    assert ch.wait >= const.skill_table["circle stab"].beats
    mob.fighting = ch
    assert run(ch, "circle") == "Not while you're defending yourself!\n"


# --- lunge ------------------------------------------------------------------------------------


def test_lunge_needs_a_long_blade(players, b_mobs):
    ch = players("Sfblungw", guild="warrior")
    ch.learned = {"lunge": 100}
    b_mobs(ch.in_room)
    assert run(ch, "lunge guard") == "You must be wielding a sword, spear or polearm to lunge.\n"


def test_lunge_impales(players, b_mobs, monkeypatch):
    ch = players("Sfblung", guild="warrior")
    ch.learned = {"lunge": 100}
    b_wield(ch, B_SWORD, "sword")
    mob = b_mobs(ch.in_room)
    b_low(monkeypatch)
    out = run(ch, "lunge guard")
    assert "You attempt to impale" in out and "with a quick lunge!" in out
    assert mob.hit < mob.max_hit
    assert ch.fighting is mob


# --- bandage, herb ----------------------------------------------------------------------------


def test_bandage_heals_and_waits(players, monkeypatch):
    ch = players("Sfbband", level=20)
    ch.learned = {"bandage": 100}
    ch.hit = 100
    b_low(monkeypatch)
    out = run(ch, "bandage")
    assert "You apply battle dressing to yourself." in out and "You feel better." in out
    assert ch.hit == 100 + 9 * 20 and ch.mana == 1000 - 50
    assert ch.is_affected("bandage")
    assert run(ch, "bandage") == "You can't apply more aid yet.\n"


def test_herb_only_in_the_wild(players, monkeypatch):
    ch = players("Sfbherb", guild="ranger", level=20)
    ch.learned = {"herb": 100}
    ch.hit = 100
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_INSIDE)
    assert run(ch, "herb") == "You can't find any herbs here.\n"
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FOREST)
    b_low(monkeypatch)
    out = run(ch, "herb")
    assert "You find herbs and apply them to yourself." in out
    assert ch.hit == 100 + 4 * 20 and ch.is_affected("herb")
    assert run(ch, "herb") == "You can't find any more herbs.\n"


# --- cleave, deathstrike ----------------------------------------------------------------------


def test_cleave_cuts_in_half(players, b_mobs, monkeypatch):
    ch = players("Sfbcleav", guild="anti-paladin", level=40)
    ch.learned = {"cleave": 100}
    b_wield(ch, B_SWORD, "sword")
    mob = b_mobs(ch.in_room)
    b_low(monkeypatch)
    out = run(ch, "cleave guard")
    assert "You make a brutal swing at" in out
    assert "Your cleave slices" in out
    assert mob.instance_id not in instance.characters


def test_cleave_misses_and_hurts(players, b_mobs, monkeypatch):
    ch = players("Sfbcleam", guild="anti-paladin", level=40)
    ch.learned = {"cleave": 100}
    b_wield(ch, B_SWORD, "sword")
    mob = b_mobs(ch.in_room)
    b_high(monkeypatch)
    out = run(ch, "cleave guard")
    assert "Your cleave slices" not in out
    assert mob.hit < mob.max_hit and ch.wait >= 3 * merc.PULSE_VIOLENCE
    ch.fighting, ch.position = None, merc.POS_STANDING
    assert run(ch, "cleave guard") == "They are moving too much to cleave.\n"


def test_deathstrike_kills_or_wounds(players, b_mobs, monkeypatch):
    ch = players("Sfbdeath")
    ch.learned = {"deathstrike": 100}
    assert run(ch, "deathstrike") == "Attempt to destroy who's skull?\n"
    mob = b_mobs(ch.in_room)
    b_high(monkeypatch)
    out = run(ch, "deathstrike guard")
    assert "You strike out at" in out and "smashes" in out and "fails to kill." in out
    assert mob.hit < mob.max_hit and mob.fighting is ch
    mob.fighting = None
    mob.extract(True)
    other = b_mobs(ch.in_room)
    ch.fighting, ch.position = None, merc.POS_STANDING
    b_low(monkeypatch)
    out = run(ch, "deathstrike guard")
    assert "Your blow shatters" in out and "skull into bloody fragments!" in out
    assert other.instance_id not in instance.characters


# --- crush, tail ------------------------------------------------------------------------------


def test_crush_slams_to_the_ground(players, b_mobs, monkeypatch):
    ch = players("Sfbcrush")
    ch.learned = {"crush": 100}
    assert run(ch, "crush") == "You aren't fighting anyone.\n"
    mob = b_mobs(ch.in_room)
    ch.fighting = mob
    b_low(monkeypatch)
    out = run(ch, "crush")
    assert "You grab" in out and "to the ground with bone crushing force!" in out
    assert mob.hit < mob.max_hit
    assert mob.wait >= 2 * merc.PULSE_VIOLENCE


def test_tail_lashes_and_knocks_down(players, b_mobs, monkeypatch, said):
    ch = players("Sfbtail")
    assert run(ch, "tail") == "You don't have a tail to strike with like that.\n"
    ch.learned = {"tail": 100}
    mob = b_mobs(ch.in_room)
    ch.fighting = mob
    b_low(monkeypatch)
    out = run(ch, "tail")
    assert "You violently lash out with your tail!" in out
    assert "is sent crashing to the ground by the force of the blow!" in out
    assert mob.hit < mob.max_hit and mob.wait >= 3 * merc.PULSE_VIOLENCE // 2


# --- spellbane --------------------------------------------------------------------------------


def test_spellbane_turns_spells(players, monkeypatch):
    ch = players("Sfbbane")
    ch.learned = {"spellbane": 100}
    b_low(monkeypatch)
    out = run(ch, "spellbane")
    assert "You surround yourself with your hatred of magic." in out
    banes = [af for af in ch.affected if af.type == "spellbane"]
    assert sorted((af.location, af.modifier) for af in banes) == sorted(
        [(merc.APPLY_SAVES, -5 - 50 // 4), (merc.APPLY_NONE, 0)]
    )
    assert ch.mana == 1000 - 50
    assert run(ch, "spellbane") == "You are already turning spells.\n"


# --- evil eye, power word kill ----------------------------------------------------------------


def b_cast(ch, name, victim):
    const.skill_table[name].spell_fun(name, ch.level, ch, victim, merc.TARGET_CHAR)


def test_evil_eye_burns(players, b_mobs, monkeypatch, said):
    ch = players("Sfbeye", guild="necromancer")
    mob = b_mobs(ch.in_room)
    b_high(monkeypatch)
    b_cast(ch, "evil eye", mob)
    out = said(ch)
    assert "Your eyes turn pitch-black and a stream of pure negative energy streams out at" in out
    assert mob.hit < mob.max_hit


def test_power_word_kill_bursts_the_heart(players, b_mobs, monkeypatch, said):
    ch = players("Sfbpwk", guild="necromancer")
    mob = b_mobs(ch.in_room)
    b_high(monkeypatch)  # every save fails
    b_cast(ch, "power word kill", mob)
    out = said(ch)
    assert "You intone a word of unholy power." in out
    assert "Your word of power vaporises" in out and "heart, killing" in out
    assert mob.instance_id not in instance.characters


def test_power_word_kill_saved_wounds(players, b_mobs, monkeypatch, said):
    ch = players("Sfbpwks", guild="necromancer")
    mob = b_mobs(ch.in_room)
    b_low(monkeypatch)  # every save made
    b_cast(ch, "power word kill", mob)
    assert "vaporises" not in said(ch)
    assert mob.instance_id in instance.characters and mob.hit < mob.max_hit


# ============================================================================================
# KBK's fight skills of fight.c 7403-8202 (commands/skills_fight_c.py):
# ============================================================================================


C_CITYGUARD = 3060


@pytest.fixture
def c_mob(players):
    """A cityguard by a player, with much life and no flags of its own."""
    made = []

    def make(ch, level=10):
        guard = spawn_mob(C_CITYGUARD, ch.in_room, level=level)
        guard.hit = guard.max_hit = 100000
        guard.imm_flags = guard.res_flags = guard.vuln_flags = ImmFlag(0)
        guard.affected_by = AffectFlag(0)
        guard.act &= ~(ActFlag.AGGRESSIVE | ActFlag.WARRIOR)
        made.append(guard)
        return guard

    yield make
    for guard in made:
        if guard.instance_id in instance.characters:
            guard.fighting = None
            guard.extract(True)


def c_percents(monkeypatch, *rolls):
    """number_percent gives ``rolls`` in turn, then 50; every other draw its
    lowest value."""
    left = list(rolls)

    def roll(a, b):
        if (a, b) == (1, 100):
            return left.pop(0) if left else 50
        return a

    pin_range(monkeypatch, roll)


def c_engaged(ch, victim):
    fight.set_fighting(ch, victim)
    fight.set_fighting(victim, ch)


# --- throw ------------------------------------------------------------------------------


def test_throw_throws_the_foe_to_the_ground(players, c_mob, monkeypatch):
    ch = players("Sfcthrow", guild="assassin")
    ch.learned = {"throw": 100}
    victim = c_mob(ch)
    c_engaged(ch, victim)
    c_percents(monkeypatch, 1)
    out = run(ch, "throw")
    assert "You grab" in out and "to the ground with stunning force!" in out
    assert victim.wait >= 2 * merc.PULSE_VIOLENCE
    assert ch.wait >= 2 * merc.PULSE_VIOLENCE


def test_throw_needs_a_fight_and_the_skill(players, c_mob):
    ch = players("Sfcthrow2", guild="assassin")
    assert run(ch, "throw") == "Throwing? What's that?\n"
    ch.learned = {"throw": 100}
    victim = c_mob(ch)
    assert run(ch, "throw " + victim.name.split()[0]) == "But you aren't engaged in combat with them.\n"


# --- palm -------------------------------------------------------------------------------


def test_palm_opens_the_hands(players, monkeypatch):
    ch = players("Sfcpalm", guild="warrior", level=53)
    ch.learned = {"palm": 100}
    c_percents(monkeypatch, 1)
    assert run(ch, "palm") == "You feel your mind relax and pass power to your opened hands.\n"
    paf = next(paf for paf in ch.affected if paf.type == "palm")
    assert paf.duration == 53 // 3
    assert paf.packs["kbk"].affect_list_msg == "utilizing open palm martial arts"
    assert run(ch, "palm") == "You're already fighting with concentrated open hand martial arts.\n"


# --- nerve ------------------------------------------------------------------------------


def test_nerve_weakens_strength(players, c_mob, monkeypatch):
    ch = players("Sfcnerve", guild="assassin")
    ch.learned = {"nerve": 100}
    victim = c_mob(ch)
    c_engaged(ch, victim)
    c_percents(monkeypatch, 1)
    out = run(ch, "nerve")
    assert "You grasp" in out and "with pressure points." in out
    paf = next(paf for paf in victim.affected if paf.type == "nerve")
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_STR, -3, 10)
    assert run(ch, "nerve") == "They have already been weakened using nerve pressure.\n"


# --- blindness and poison dust ------------------------------------------------------------


def test_blindness_dust_blinds_the_room(players, c_mob, monkeypatch):
    ch = players("Sfcblind", guild="assassin")
    ch.learned = {"blindness dust": 100}
    victim = c_mob(ch)
    c_percents(monkeypatch, 1, 100)  # the skill, then the victim's save
    out = run(ch, "blindness")
    assert "You throw a handful of blindness dust into the room!" in out
    assert victim.is_affected(AffectFlag.BLIND) and victim.is_affected("blindness dust")
    assert victim.fighting is ch  # it fights back
    assert ch.mana == 1000 - 18


def test_poison_dust_poisons_and_a_miss_costs_half(players, c_mob, monkeypatch):
    empty = next(room.vnum for room in instance.rooms.values() if not room.people and not room.room_flags)
    ch = players("Sfcpoison", guild="assassin", room_vnum=empty)  # else the smith of the school strikes back too
    ch.learned = {"poisondust": 100}
    victim = c_mob(ch)
    c_percents(monkeypatch, 1, 100)
    assert "You throw a handful of poison dust into the room!" in run(ch, "poisondust")
    assert victim.is_affected(AffectFlag.POISON) and victim.is_affected("poisondust")
    ch.learned = {"poisondust": 50}
    ch.mana = 1000
    c_percents(monkeypatch, 100)
    assert run(ch, "poisondust") == "You throw out some dust but it is blown away.\n"
    assert ch.mana == 990


# --- warcry -----------------------------------------------------------------------------


def test_warcry_gives_hitroll_and_saves(players, monkeypatch):
    ch = players("Sfcwarcry", guild="warrior", level=35)
    ch.learned = {"warcry": 100}
    hitroll, saves = ch.hitroll, ch.saving_throw
    c_percents(monkeypatch, 1)
    assert run(ch, "warcry") == "You let out a fierce warcry!\n"
    assert ch.hitroll == hitroll + 5 and ch.saving_throw == saves - 3
    assert ch.mana == 980
    assert run(ch, "warcry") == "You are already affected by a warcry.\n"


# --- enlist -----------------------------------------------------------------------------


def test_enlist_charms_a_warrior(players, c_mob, monkeypatch):
    ch = players("Sfcenlist", guild="warrior")
    ch.learned = {"enlist": 100}
    victim = c_mob(ch)
    assert run(ch, "enlist cityguard") == "You may only enlist the aid of those trained as warriors.\n"
    victim.act |= ActFlag.WARRIOR
    c_percents(monkeypatch, 100)  # no save
    out = run(ch, "enlist cityguard")
    assert "salutes you and prepares to follow into combat." in out
    assert victim.master == ch.instance_id and victim.is_affected(AffectFlag.CHARM)
    assert ch.is_affected("enlist")
    assert run(ch, "enlist cityguard") == "You haven't built up the nerve to recruit anyone else yet.\n"


def test_enlist_refused_means_a_fight(players, c_mob, monkeypatch):
    ch = players("Sfcenlist2", guild="warrior")
    ch.learned = {"enlist": 100}
    victim = c_mob(ch, level=45)  # too high: level 50 - 4 for neutral, less than 45 + 8
    victim.act |= ActFlag.WARRIOR
    c_percents(monkeypatch, 100, 1)
    out = run(ch, "enlist cityguard")
    assert "You yell 'Help! I'm being attacked by" in out
    assert victim.fighting is ch


# --- tame -------------------------------------------------------------------------------


def test_tame_calms_an_aggressive_mob(players, c_mob, monkeypatch):
    ch = players("Sfctame", guild="ranger")
    ch.learned = {"tame": 100}
    victim = c_mob(ch)
    assert run(ch, "tame cityguard") == "They are as tame as they can be.\n"
    victim.act |= ActFlag.AGGRESSIVE
    c_percents(monkeypatch, 1)
    assert "You calm" in run(ch, "tame cityguard")
    assert not victim.act & ActFlag.AGGRESSIVE


# --- find water -------------------------------------------------------------------------


def test_find_water_digs_a_spring(players, monkeypatch):
    ch = players("Sfcwater", guild="ranger")
    ch.learned = {"find water": 100}
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FIELD)
    before = set(ch.in_room.items)
    c_percents(monkeypatch, 1)
    assert run(ch, "fw") == "You poke about for a bit and eventually dig up a spring of water.\n"
    new = [instance.items[i] for i in ch.in_room.items if i not in before]
    assert [item.vnum for item in new] == [merc.OBJ_VNUM_SPRING]
    assert ch.mana == 985
    for item in new:
        item.extract()
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_WATER_SWIM)
    assert run(ch, "fw") == "Water water all around but not a drop to drink..\n"


# --- track ------------------------------------------------------------------------------


def test_track_finds_nothing_as_in_kbk(players):
    """KBK's gsn_track is never set: no mortal has the skill."""
    ch = players("Sfctrack", guild="ranger")
    assert run(ch, "track someone") == "You peer intently at the ground but discern nothing.\n"


def test_unpinned_draws_still_run(players, c_mob):
    """The commands run with real draws too."""
    ch = players("Sfcreal", guild="assassin")
    ch.learned = {"throw": 100, "nerve": 100}
    victim = c_mob(ch)
    c_engaged(ch, victim)
    game_utils.number_percent()
    run(ch, "throw")
    run(ch, "nerve")


# ============================================================================================
# KBK's fight skills of fight.c 8203-9338 (commands/skills_fight_d.py):
# ============================================================================================


D_CITYGUARD, D_SWORD, D_STAFF, D_SHIELD, D_BERRY, D_FOREST = 3060, 3022, 3027, 3117, 2924, 3256


@pytest.fixture
def d_guard():
    """guard(ch): a cityguard by ``ch`` with much life; gone after the test."""
    made = []

    def make(ch):
        mob = spawn_mob(D_CITYGUARD, ch.in_room)
        mob.hit = mob.max_hit = 100000
        mob.imm_flags = mob.res_flags = mob.vuln_flags = ImmFlag(0)
        mob.affected_by = AffectFlag(0)
        made.append(mob)
        return mob

    yield make
    for mob in made:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def d_wield(ch, vnum, slot="main_hand"):
    item = spawn_item(vnum, ch)
    ch.equip(item, True, False, False, slot)
    return item


def d_low(monkeypatch):
    """Every draw is its lowest: number_percent() is 1."""
    pin_range(monkeypatch, lambda a, b: a)


# --- shieldcleave --------------------------------------------------------------------------


def test_shieldcleave_cleaves_the_shield(players, d_guard, said, monkeypatch):
    ch = players("Sfdcleave")
    ch.learned = {"shield cleave": 100}
    d_wield(ch, D_SWORD)
    mob = d_guard(ch)
    shield = d_wield(mob, D_SHIELD, "off_hand")
    d_low(monkeypatch)
    out = run(ch, "shieldcleave cityguard")
    assert "Your mighty blow cleaves the cityguard's shield in half!" in out
    assert shield.instance_id not in instance.items
    assert ch.wait >= 12
    assert ch.fighting is mob  # the guard strikes back (multi_hit)


def test_shieldcleave_needs_an_edge_and_a_shield(players, d_guard):
    ch = players("Sfdcleave2")
    ch.learned = {"shield cleave": 100}
    d_guard(ch)
    assert run(ch, "shieldcleave cityguard") == "You must be wielding an axe or sword to shield cleave.\n"
    d_wield(ch, D_SWORD)
    assert run(ch, "shieldcleave cityguard") == "But they aren't using a shield.\n"
    ch.learned = {}
    assert run(ch, "shieldcleave cityguard") == "You don't know the methods to cleave a shield in two.\n"


# --- breath ---------------------------------------------------------------------------------


def test_breath_fire_burns_and_must_cool(players, d_guard, monkeypatch):
    ch = players("Sfdbreath")
    ch.learned = {"breath fire": 100}
    mob = d_guard(ch)
    scroll = spawn_item(D_SWORD, mob)
    scroll.item_type = merc.ITEM_SCROLL
    d_low(monkeypatch)
    pin_bits(monkeypatch, lambda width: 0)
    monkeypatch.setattr("rom24.handler_magic.saves_spell", lambda level, victim, dam_type: False)
    out = run(ch, "breath cityguard")
    assert "You breath forth a cone of searing flames!" in out
    assert scroll.instance_id not in instance.items
    assert mob.hit < mob.max_hit
    paf = next(paf for paf in ch.affected if paf.type == "breath fire")
    assert paf.duration == 4 and kstate().affect(paf).affect_list_msg == "unable to breath fire"
    assert ch.mana == 1000  # KBK takes no mana when it works
    assert run(ch, "breath cityguard") == "You haven't yet regained the heat in your body to create more flames.\n"


def test_breath_fire_may_only_smoke(players, d_guard, monkeypatch):
    ch = players("Sfdbreath2")
    ch.learned = {"breath fire": 50}
    d_guard(ch)
    pin_range(monkeypatch, lambda a, b: b)
    assert "only smokes comes out" in run(ch, "breath cityguard")
    assert ch.mana == 990


# --- rear -----------------------------------------------------------------------------------


def test_rear_kick_is_a_centaurs(players, d_guard, monkeypatch):
    ch = players("Sfdrear", race="centaur")
    ch.learned = {"rear kick": 100}
    assert run(ch, "rear") == "You are not fighting anyone.\n"
    mob = d_guard(ch)
    fight.set_fighting(ch, mob)
    d_low(monkeypatch)
    out = run(ch, "rear")
    assert "You whip about and kick out with your hind legs!" in out
    assert mob.hit < mob.max_hit
    assert ch.wait == 24
    human = players("Sfdrearh")
    assert run(human, "rear") == "You don't have a centaur's rear legs to kick like that.\n"


# --- forage ---------------------------------------------------------------------------------


def test_forage_finds_berries_in_a_forest(players, monkeypatch):
    ch = players("Sfdforage", guild="ranger")
    ch.learned = {"forage": 100}
    assert "suitable forest region" in run(ch, "forage")
    forest = players("Sfdforest", guild="ranger", room_vnum=D_FOREST)
    forest.learned = {"forage": 100}
    pin_range(monkeypatch, lambda a, b: 3 if (a, b) == (1, 3) else a)
    assert run(forest, "forage") == "You search around and find some edible berries in the bushes.\n"
    berries = [instance.items[n] for n in forest.items if instance.items[n].vnum == D_BERRY]
    assert len(berries) == 2


# --- defend ---------------------------------------------------------------------------------


def test_defend_names_whom_one_defends(players, said):
    ch, friend = players("Sfddefend"), players("Sfdfriend")
    ch.learned = {"defend": 100}
    assert run(ch, "defend") == "You aren't defending anyone right now.\n"
    said(friend)
    assert run(ch, "defend Sfdfriend") == "You start defending Sfdfriend.\n"
    assert "Sfddefend is now defending you." in said(friend)
    assert kstate().char(ch).defending == friend.instance_id
    assert run(ch, "defend") == "You are defending Sfdfriend.\n"
    assert run(ch, "defend Sfddefend") == "You no longer defend anyone.\n"
    assert kstate().char(ch).defending == 0


# --- pugil ----------------------------------------------------------------------------------


def test_pugil_smashes_with_a_staff(players, d_guard, monkeypatch):
    ch = players("Sfdpugil")
    ch.learned = {"pugil": 100}
    mob = d_guard(ch)
    assert run(ch, "pugil cityguard") == "You can't pugil someone like that.\n"
    fight.set_fighting(ch, mob)
    assert run(ch, "pugil") == "You must be wielding a staff to pugil.\n"
    d_wield(ch, D_STAFF)
    d_low(monkeypatch)
    assert "You smash the cityguard with a bone crushing pugil!" in run(ch, "pugil")
    assert ch.wait == 12


# --- protection -----------------------------------------------------------------------------


def test_protection_from_heat_and_cold(players, monkeypatch):
    ch = players("Sfdprot", guild="ranger")
    ch.learned = {"protection heat cold": 100}
    d_low(monkeypatch)
    assert run(ch, "protection") == "You are protected from the elements.\n"
    paf = next(paf for paf in ch.affected if paf.type == "protection heat cold")
    assert paf.duration == ch.level and kstate().affect(paf).aftype == kstate().AFT_SKILL
    assert run(ch, "protection") == "You are already protected from the elements.\n"


# --- executioner ----------------------------------------------------------------------------


def test_executioners_grace_is_stronger_at_night(players, monkeypatch):
    ch = players("Sfdexec")
    monkeypatch.setitem(ch.guild.skills, "executioners grace", (1, 1))
    ch.learned = {"executioners grace": 100}
    monkeypatch.setattr(handler_game.weather_info, "sunlight", merc.SUN_DARK)
    d_low(monkeypatch)
    assert run(ch, "executioner") == "You begin to flow with the deadly grace of an executioner.\n"
    paf = next(paf for paf in ch.affected if paf.type == "executioners grace")
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_DAMROLL, 25, 25)
    assert ch.is_affected(AffectFlag.BERSERK) and ch.mana == 700
    assert "already moving" in run(ch, "executioner")


# --- spike ----------------------------------------------------------------------------------


def test_spike_kills_or_hurts(players, d_guard, monkeypatch):
    ch = players("Sfdspike")
    monkeypatch.setitem(ch.guild.skills, "spike", (25, 1))
    ch.learned = {"spike": 100}
    assert run(ch, "spike") == "Attempt to spike which person?\n"
    mob = d_guard(ch)
    pin_range(monkeypatch, lambda a, b: b)  # number_percent 100: it fails
    out = run(ch, "spike cityguard")
    assert "You strike out at the cityguard with deadly intensity." in out
    assert "Your deathstrike smashes the cityguard's skull but fails to kill." in out
    assert mob.hit < mob.max_hit
    mob.fighting = ch.fighting = None
    ch.position = merc.POS_STANDING
    mob.extract(True)
    other = d_guard(ch)
    d_low(monkeypatch)
    out = run(ch, "spike cityguard")
    assert "Your blow shatters the cityguard's skull into bloody fragments!" in out
    assert other.instance_id not in instance.characters


# ============================================================================================
# KBK's fight skills of fight.c 9534-10993 (commands/skills_fight_e.py):
# ============================================================================================


E_CITYGUARD, E_SWORD = 3060, 3022


@pytest.fixture
def e_mob(players):
    """A cityguard by a player, with much life and no resistances."""
    made = []

    def make(ch):
        guard = spawn_mob(E_CITYGUARD, ch.in_room)
        guard.hit = guard.max_hit = 100000
        guard.imm_flags = guard.res_flags = guard.vuln_flags = ImmFlag(0)
        guard.affected_by = AffectFlag(0)
        guard.sex = 0
        made.append(guard)
        return guard

    yield make
    for guard in made:
        guard.fighting = None
        if guard.instance_id in instance.characters:
            guard.extract(True)


def e_percents(monkeypatch, rolls, other=min):
    """number_percent() gives each of ``rolls`` in turn (then 50); every other
    draw ``other`` of its two ends."""
    rolls = list(rolls)

    def roll(a, b):
        if (a, b) == (1, 100):
            return rolls.pop(0) if rolls else 50
        return other(a, b)

    pin_range(monkeypatch, roll)


def e_weapon(ch, kind, two_handed=False):
    item = spawn_item(E_SWORD, ch)
    item.value[0] = kind
    if two_handed:
        item.weapon_flags |= WeaponFlag.TWO_HANDED
    ch.equip(item, True, False, False)
    return item


# --- drive ---------------------------------------------------------------------------------


def e__open_door(room):
    return next(door for door in range(6) if room.exit[door] and room.exit[door].to_room in instance.rooms)


def test_drive_drives_the_foe_out_and_follows(players, said, monkeypatch):
    ch = players("Sfedrive", guild="paladin", room_vnum=merc.ROOM_VNUM_TEMPLE)
    victim = players("Sfedriven", room_vnum=merc.ROOM_VNUM_TEMPLE)
    victim.sex = 1
    ch.learned["drive"] = 100
    ch.fighting = victim
    here = ch.in_room
    door = e__open_door(here)
    pin_range(monkeypatch, lambda a, b: a)
    out = run(ch, "drive " + merc.dir_name[door])
    where = "%swards" % merc.dir_name[door] if door >= 4 else "to the %s" % merc.dir_name[door]
    assert "You charge at Sfedriven and drive him %s!" % where in out
    assert "Sfedrive charges at you, driving you %s!" % where in said(victim)
    assert ch.in_room is not here and victim.in_room is ch.in_room, out
    assert ch.fighting is victim
    assert victim.is_affected("drive")  # as KBK: it stays until the next tick
    assert ch.wait == 2 * merc.PULSE_VIOLENCE


def test_drive_may_fail_and_refuses_a_mob(players, e_mob, monkeypatch):
    ch = players("Sfedrive", guild="paladin")
    victim = players("Sfedriven")
    victim.sex = 2
    ch.learned["drive"] = 100
    ch.fighting = victim
    here = ch.in_room
    pin_range(monkeypatch, lambda a, b: b)
    assert "You charge at Sfedriven, but fail to drive her to the north!" in run(ch, "drive north")
    assert ch.in_room is here
    assert run(ch, "drive sideways") == "That is not a valid direction."
    ch.fighting = e_mob(ch)
    assert run(ch, "drive north") == "You cannot seem to budge them.\n"


# --- binds, unbind ----------------------------------------------------------------------------


def test_binds_a_sleeper_blind(players, e_mob, monkeypatch):
    ch = players("Sfebind", guild="thief")
    ch.learned["binds"] = 100
    victim = e_mob(ch)
    assert run(ch, "binds guard") == "They must be sleeping for you to bind them.\n"
    victim.position = merc.POS_SLEEPING
    pin_range(monkeypatch, lambda a, b: a)
    out = run(ch, "binds guard")
    assert "You put a sack over the cityguard's head and tie a rope around his legs tightly." in out
    assert victim.is_affected("binds") and victim.is_affected(AffectFlag.BLIND)
    paf = next(paf for paf in victim.affected if paf.type == "binds")
    assert (paf.duration, paf.location, paf.modifier) == (-1, merc.APPLY_DEX, -5)
    assert api.pack_module("kbk/lib/state.py").affect(paf).aftype == 1  # AFT_SKILL
    assert run(ch, "binds guard") == "They are already bound.\n"


def test_unbind_breaks_free_seven_times_in_ten(players, monkeypatch):
    ch = players("Sfeunbind")
    assert run(ch, "unbind") == "You are not bound.\n"
    ch.affect_add(handler_game.AFFECT_DATA(type="binds", duration=-1, bitvector=AffectFlag.BLIND))
    pin_range(monkeypatch, lambda a, b: 30)
    assert "You fail to break free" in run(ch, "unbind")
    assert ch.is_affected("binds")
    pin_range(monkeypatch, lambda a, b: 31)
    assert "You break free of the bindings on your head and legs." in run(ch, "unbind")
    assert not ch.is_affected("binds") and not ch.is_affected(AffectFlag.BLIND)


# --- blitz -------------------------------------------------------------------------------------


def test_blitz_pummels_and_may_strip_sanctuary(players, e_mob, said, monkeypatch):
    ch = players("Sfeblitz")
    ch.learned["blitz"] = 100
    victim = e_mob(ch)
    victim.affect_add(handler_game.AFFECT_DATA(type="sanctuary", level=10, duration=5, bitvector=AffectFlag.SANCTUARY))
    e_percents(monkeypatch, [1, 91, 1, 99])  # it lands, 1 in 10, the sanctuary is hit, and fails its save
    out = run(ch, "blitz guard")
    assert "You slam into the cityguard, pummeling it into the ground!" in out
    assert victim.hit < victim.max_hit
    assert not victim.is_affected("sanctuary")
    assert ch.wait == 2 * merc.PULSE_VIOLENCE and victim.wait == merc.PULSE_VIOLENCE * 3 // 2


def test_blitz_that_misses_eats_dirt(players, e_mob, monkeypatch):
    ch = players("Sfeblitz")
    ch.learned["blitz"] = 1
    victim = e_mob(ch)
    victim.level = 200
    pin_range(monkeypatch, lambda a, b: b)
    assert "You fall over and bite the dust!" in run(ch, "blitz guard")
    assert ch.position == merc.POS_RESTING and victim.hit == victim.max_hit


# --- ambush ---------------------------------------------------------------------------------


def test_ambush_from_cover(players, e_mob, monkeypatch):
    ch = players("Sfeambush", guild="ranger")
    ch.learned["ambush"] = 100
    victim = e_mob(ch)
    assert run(ch, "ambush guard") == "But they can still see you.\n"
    ch.affected_by |= api.pack_module("kbk/lib/state.py").flag(AffectFlag, "camouflage")
    victim.affected_by |= AffectFlag.BLIND
    pin_range(monkeypatch, lambda a, b: a)
    out = run(ch, "ambush guard")
    assert "Your surprise attack" in out
    assert victim.hit < victim.max_hit
    assert run(ch, "ambush guard") == "But you're still fighting!\n"


# --- swordplay ----------------------------------------------------------------------------------


def e__paladin(players, e_mob):
    ch = players("Sfesword", guild="paladin", level=51)
    ch.learned["swordplay"] = 100
    blade = e_weapon(ch, "sword", two_handed=True)
    victim = e_mob(ch)
    ch.fighting = victim
    victim.fighting = ch
    return ch, blade, victim


def test_swordplay_needs_a_two_handed_sword(players, e_mob):
    ch = players("Sfesword", guild="paladin", level=51)
    ch.learned["swordplay"] = 100
    assert run(ch, "swordplay jab") == "You must be using a two-handed sword to use the paladin techniques.\n"
    e_weapon(ch, "sword", two_handed=True)
    assert run(ch, "swordplay jab") == "You aren't fighting anyone.\n"


def test_swordplay_slash_wounds_and_counts(players, e_mob, monkeypatch):
    ch, _blade, victim = e__paladin(players, e_mob)
    pin_range(monkeypatch, lambda a, b: a)
    out = run(ch, "swordplay slash")
    assert "you slash the cityguard across the stomach!" in out
    assert "Your slash leaves a deep wound within the cityguard!" in out
    assert "You gain 3 combo points!" in out
    assert victim.is_affected("crossslice") and victim.hit < victim.max_hit
    counters = [paf for paf in ch.affected if paf.type == "paladin combo counter PC"]
    assert [paf.level for paf in counters] == [3]


def test_swordplay_combo_at_five_points(players, e_mob, said, monkeypatch):
    ch, _blade, victim = e__paladin(players, e_mob)
    ch.affect_add(handler_game.AFFECT_DATA(type="paladin combo counter PC", level=3, duration=1))
    pin_range(monkeypatch, lambda a, b: a)
    out = run(ch, "swordplay jab")
    assert "You gain 2 combo points!" in out
    assert "Raaaagh!!" in out
    assert "glows softly." in out and "You slash the cityguard with great force!" in out
    assert not ch.is_affected("paladin combo counter PC")


def test_swordplay_botched(players, e_mob, monkeypatch):
    ch, _blade, victim = e__paladin(players, e_mob)
    ch.learned["swordplay"] = 50
    pin_range(monkeypatch, lambda a, b: b)
    assert run(ch, "swordplay jab") == "You attempt to execute a swordplay maneuver, but botch it.\n"
    assert victim.hit == victim.max_hit and ch.wait == merc.PULSE_VIOLENCE


# --- lash ---------------------------------------------------------------------------------------


def test_lash_brings_the_foe_down(players, e_mob, monkeypatch):
    ch = players("Sfelash")
    ch.learned["lash"] = 100
    victim = e_mob(ch)
    assert run(ch, "lash guard") == "You aren't wielding any weapon to lash with.\n"
    e_weapon(ch, "whip")
    e_percents(monkeypatch, [1], other=max)
    out = run(ch, "lash guard")
    assert "You lash the cityguard's legs, sending it crashing to the ground." in out
    assert victim.position == merc.POS_RESTING and victim.hit < victim.max_hit
    assert run(ch, "lash guard") == "The cityguard isn't on its feet.\n"


# ============================================================================================
# KBK's fight skills of morefight.c (commands/skills_fight_more.py).
# ============================================================================================


M_SWORD, M_CITYGUARD = 3022, 3060
M_WOOD_MAPLE, M_STAFF_MAPLE = 2960, 2963


def m_armed(ch, kind, second=None):
    """``ch`` wields a weapon of that kind (a sword, retyped), and a second."""
    weapon = spawn_item(M_SWORD, ch)
    weapon.value[0] = kind
    ch.equip(weapon, to_loc="main_hand")
    assert ch.get_eq("main_hand") is weapon
    if second:
        other = spawn_item(M_SWORD, ch)
        other.value[0] = second
        ch.raw_equip(other, "dual_wield")
    return weapon


def m_percents(monkeypatch, *rolls):
    """number_percent gives ``rolls`` in turn (then 1); any other range its least."""
    left = list(rolls)

    def roll(a, b):
        if (a, b) == (1, 100):
            return left.pop(0) if left else 1
        return a

    pin_range(monkeypatch, roll)


def m_fighting(ch, victim):
    ch.fighting, victim.fighting = victim, ch
    ch.position = victim.position = merc.POS_FIGHTING


@pytest.fixture
def m_pair(players):
    """A player, and a cityguard by it with much life."""
    made = []

    def make(guild="warrior"):
        ch = players("Mfch", guild=guild)
        guard = spawn_mob(M_CITYGUARD, ch.in_room)
        guard.hit = guard.max_hit = 100000
        made.append(guard)
        return ch, guard

    yield make
    for guard in made:
        guard.fighting = None
        if guard.instance_id in instance.characters:
            guard.extract(True)


# --- pincer -------------------------------------------------------------------------------


def test_pincer_needs_two_axes(m_pair):
    ch, victim = m_pair()
    ch.learned["pincer"] = 100
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    m_armed(ch, "axe")
    assert run(ch, "pincer guard") == "You must be dual wielding axes to do that.\n"


def test_pincer_hacks_and_stuns(m_pair, monkeypatch):
    ch, victim = m_pair()
    ch.learned["pincer"] = 100
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    m_armed(ch, "axe", second="axe")
    m_percents(monkeypatch)
    out = run(ch, "pincer guard")
    assert "You brutally hack your axes together into the cityguard, momentarily stunning" in out
    assert ch.wait == 3 * merc.PULSE_VIOLENCE and victim.wait == 2 * merc.PULSE_VIOLENCE
    assert victim.hit < victim.max_hit


# --- strip --------------------------------------------------------------------------------


def test_strip_sends_the_weapon_flying(m_pair, monkeypatch):
    ch, victim = m_pair()
    ch.learned["strip"] = 100
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    m_armed(ch, "whip")
    sword = m_armed(victim, "sword")
    m_percents(monkeypatch, 1, 1)  # it lands; no catch
    out = run(ch, "strip guard")
    assert "You strip the cityguard's weapon from" in out
    victim.wait = 0
    # a mob picks its weapon up again (KBK get_obj), but does not wield it
    assert victim.get_eq("main_hand") is None and sword.instance_id in victim.inventory


def test_strip_moves_the_second_weapon_to_the_main_hand(m_pair, monkeypatch):
    ch, victim = m_pair()
    ch.learned["strip"] = 100
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    m_armed(ch, "flail")
    m_armed(victim, "sword", second="dagger")
    second = kstate().second_weapon(victim)
    m_percents(monkeypatch, 1, 70)  # it lands; a roll of 70 catches it at 98%
    run(ch, "strip guard")
    assert "You snatch the cityguard's weapon in midflight!" in "".join(ch.captured)
    assert victim.get_eq("main_hand") is second and kstate().second_weapon(victim) is None


def test_strip_needs_a_whip_or_flail(m_pair):
    ch, victim = m_pair()
    ch.learned["strip"] = 100
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    assert run(ch, "strip guard") == "You must be wielding a whip or flail to do that.\n"


# --- choke ---------------------------------------------------------------------------------


def test_choke_knocks_out(m_pair, monkeypatch):
    ch, victim = m_pair()
    ch.learned["choke"] = 100
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    m_armed(ch, "whip")
    m_percents(monkeypatch)
    out = run(ch, "choke guard")
    assert "and wrap it around the cityguard's neck!" in out
    assert victim.position == merc.POS_SLEEPING and victim.is_affected("choke")
    assert victim.is_affected(api.AffectFlag.SLEEP)
    assert run(ch, "choke guard") == "They are already choked.\n"


# --- overhead ------------------------------------------------------------------------------


def test_overhead_swings_or_misses(m_pair, monkeypatch):
    ch, victim = m_pair()
    ch.learned["overhead"] = 100
    m_armed(ch, "axe")
    assert run(ch, "overhead") == "You need to be fighting someone to overhead them.\n"
    m_fighting(ch, victim)
    m_percents(monkeypatch)
    out = run(ch, "overhead")
    assert "You attempt to bring your axe down in a wild overhead swing!" in out
    assert ch.wait == 4 * merc.PULSE_VIOLENCE and victim.hit < victim.max_hit
    ch.wait = 0
    m_percents(monkeypatch, 100)
    run(ch, "overhead")
    assert ch.wait == 2 * merc.PULSE_VIOLENCE


# --- bearcharge ----------------------------------------------------------------------------


def test_bearcharge_floors_the_victim(m_pair, monkeypatch):
    ch, victim = m_pair(guild="ranger")
    ch.learned["bearcharge"] = 100
    m_percents(monkeypatch)
    out = run(ch, "bearcharge guard")
    assert "You slam into the cityguard, and send" in out
    assert victim.position == merc.POS_RESTING and victim.wait == 2 * merc.PULSE_VIOLENCE


def test_bearcharge_unknown(m_pair):
    ch, victim = m_pair(guild="warrior")
    assert run(ch, "bearcharge guard") == "You dont know how to Bear Charge.\n"


# --- whirl ---------------------------------------------------------------------------------


def test_whirl_weakens(m_pair, monkeypatch):
    ch, victim = m_pair()
    ch.learned["whirl"] = 100
    m_armed(ch, "axe")
    m_fighting(ch, victim)
    m_percents(monkeypatch)
    out = run(ch, "whirl")
    assert "You whirl your axe in an attempt to strike the cityguard with its points!" in out
    found = [paf for paf in victim.affected if paf.type == "whirl"]
    assert sorted(paf.location for paf in found) == sorted([merc.APPLY_DEX, merc.APPLY_STR])
    assert all(paf.modifier == -5 and paf.duration == 5 for paf in found)


# --- crushing blow -------------------------------------------------------------------------


def test_crushing_blow_needs_free_hands(m_pair):
    ch, victim = m_pair()
    ch.learned["crushing blow"] = 100
    m_fighting(ch, victim)
    m_armed(ch, "sword")
    assert run(ch, "crushing") == "You need your hands free to be able to land a crushing blow!\n"


def test_crushing_blow_knocks_down(m_pair, monkeypatch):
    ch, victim = m_pair()
    ch.learned["crushing blow"] = 100
    m_fighting(ch, victim)
    m_percents(monkeypatch, 1, 61)
    out = run(ch, "crushing blow")
    assert "You lace your fingers together and hammer your fists at the cityguard!" in out
    assert "Your crushing blow knocks the cityguard down!" in out
    assert victim.wait == 2 * merc.PULSE_VIOLENCE


# --- fwood, carve --------------------------------------------------------------------------


def test_fwood_finds_a_log_in_a_forest(m_pair, monkeypatch):
    ch, _victim = m_pair(guild="ranger")
    ch.learned["fwood"] = 100
    assert run(ch, "fwood maple") == "Does it look like theres wood here?\n"
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FOREST)
    assert run(ch, "fwood") == "You can find: Maple, Magic or Oak.\n"
    m_percents(monkeypatch)
    assert run(ch, "fwood maple") == "You search about and find yourself a large log.\n"
    assert any(instance.items[i].vnum == M_WOOD_MAPLE for i in ch.inventory)


def test_carve_makes_a_staff(m_pair, monkeypatch):
    ch, _victim = m_pair(guild="ranger")
    ch.learned["carve"] = 100
    wood = spawn_item(M_WOOD_MAPLE, ch)
    m_percents(monkeypatch)
    assert run(ch, "carve maple") == "You make yourself a beautiful staff out of wood.\n"
    staff = next(instance.items[i] for i in ch.inventory if instance.items[i].vnum == M_STAFF_MAPLE)
    assert (staff.level, staff.value[1], staff.value[2]) == (ch.level, 6, 9)
    assert wood.instance_id not in ch.inventory
    spawn_item(M_WOOD_MAPLE, ch)
    m_percents(monkeypatch, 100)
    assert run(ch, "carve maple") == "You fail and destroy the wood!\n"
    assert not any(instance.items[i].vnum == M_WOOD_MAPLE for i in ch.inventory)


# --- dash ----------------------------------------------------------------------------------


def test_dash_moves_and_acts(players, monkeypatch):
    ch = players("Mfdash", room_vnum=merc.ROOM_VNUM_TEMPLE)
    ch.learned["dash"] = 100
    ch.move = 1000
    assert run(ch, "dash north north") == "You can't do that.\n"
    assert run(ch, "dash nowhere say hi") == "That is not a direction!\n"
    here = ch.in_room
    door = next(d for d, pexit in enumerate(here.exit) if pexit and pexit.to_room is not None)
    there = instance.rooms[here.exit[door].to_room]
    m_percents(monkeypatch)
    out = run(ch, "dash %s say hi" % merc.dir_name[door])
    assert ch.in_room is there, out
    assert "You say 'hi'" in out


# --- crossslice ----------------------------------------------------------------------------


def test_crossslice_tears_a_wound(m_pair, monkeypatch):
    ch, victim = m_pair()
    ch.learned["crossslice"] = 100
    m_armed(ch, "sword", second="sword")
    m_fighting(ch, victim)
    m_percents(monkeypatch)
    out = run(ch, "crossslice")
    assert "You slice your swords across the cityguard in a smooth scissor motion." in out
    wound = next(paf for paf in victim.affected if paf.type == "crossslice")
    assert (wound.location, wound.modifier, wound.duration) == (merc.APPLY_STR, -3, 2)
    assert kstate().affect(wound).owner_name == "Mfch"
    assert ch.wait == 24


# --- a strapped thing, a brand and the duel room at a death ------------------------------------


def together(one, other):
    one.in_room.get(one)
    other.in_room.put(one)


def test_a_strapped_bag_of_explosives_goes_off_at_death(players, said):
    """KBK fight.c raw_kill_new 4123-4128 and do_strap 8533-8566: the bag
    explodes; every player here up to a hero dies of it, by the dead one's
    hand, the killer too; the bag is gone."""
    ch, victim, near, god = players("Sfstrapk"), players("Sfstrapv"), players("Sfstrapn"), players("Sfstrapg", level=60)
    for one in (victim, near, god):
        together(one, ch)
    bag = spawn_item(5750, victim)
    victim.raw_equip(bag, "strapped")
    room = ch.in_room
    said(near)
    kfight().raw_kill(ch, victim)
    heard = said(near)
    assert "Sfstrapv's small bag of explosives explodes in a blinding flash of light!" in heard
    assert "You detonate in an eruption of blood and fluids!\nYou have been KILLED!!\n\n" in heard
    assert near.in_room.vnum == ch.in_room.vnum == 3054 and god.in_room is room
    assert bag.instance_id not in instance.items


def test_a_strapped_vest_is_lost_at_death(players):
    """KBK do_strap 8567-8572: the vest is gone, with no word."""
    ch, victim = players("Sfvestk"), players("Sfvestv")
    vest = spawn_item(5751, victim)
    victim.raw_equip(vest, "strapped")
    kfight().raw_kill(ch, victim)
    assert vest.instance_id not in instance.items


def test_a_brand_stays_on_the_dead(players):
    """KBK fight.c make_corpse 3778, 3816: the brand is not taken."""
    ch, victim = players("Sfbrandk"), players("Sfbrandv")
    brand = spawn_item(SWORD, victim)
    victim.raw_equip(brand, "brand")
    kfight().raw_kill(ch, victim)
    assert victim.get_eq("brand") is brand


def test_a_duel_won_sends_the_winner_back_with_the_corpse(players, said):
    """KBK fight.c raw_kill_new 4318-4355: the winner of honorable combat
    goes back to where it was called from, and the dead one is safe from
    another call for 50 ticks. KBK's bug, copied: of what lies in the duel
    room only the first thing goes along (its loop walks on into the other
    room's list)."""
    ch, victim, watcher = players("Sfduelk"), players("Sfduelv"), players("Sfduelw")
    together(watcher, ch)
    arena = instance.rooms[instance.instances_by_room[4510][0]]
    home = ch.in_room
    kstate().char(ch).old_room = home.vnum
    old_thing = spawn_item(SWORD, ch)
    ch.get(old_thing)
    arena.put(old_thing)
    for one in (ch, victim):
        one.in_room.get(one)
        arena.put(one)
    said(watcher)
    kfight().raw_kill(ch, victim)
    assert ch.in_room is home
    assert "Sfduelk arrives in a blaze of white light, having triumphed honorably over Sfduelv!" in said(watcher)
    safe = next(paf for paf in victim.affected if paf.type == "honorable combat")
    assert safe.duration == 50 and kstate().affect(safe).affect_list_msg == "safe from honorable combat"
    corpse = instance.items[home.items[0]]
    assert corpse.item_type == merc.ITEM_CORPSE_PC and old_thing.in_room is arena
    old_thing.extract()
