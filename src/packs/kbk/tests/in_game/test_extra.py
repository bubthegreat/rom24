"""KBK's extra.c: its commands (commands/extra_*.py), its spells
(spells/extra_spells.py) and the helpers they share (lib/extra_helpers.py)."""

import pytest
from helpers import pin_bits, pin_range, run, spawn_item, spawn_mob

from rom24 import api, const, fight, instance, merc
from rom24.flags import AffectFlag, ImmFlag, RoomFlag

CITYGUARD, SWORD, DAGGER = 3060, 3022, 3021

SPECCED = [1, 2, 3, 4, 5, 6, 8, 10]  # KBK merc.h WEAPON_*: all, staff as spear and whip as flail


def kstate():
    return api.pack_module("kbk/lib/state.py")


def helpers():
    return api.pack_module("kbk/lib/extra_helpers.py")


def cast_on(sn, ch, target, level=50):
    const.skill_table[sn].spell_fun(sn, level, ch, target, merc.TARGET_CHAR)


@pytest.fixture
def mob(players):
    """A cityguard by a player, with much life and nothing that lessens a blow."""
    made = []

    def make(ch, level=None):
        guard = spawn_mob(CITYGUARD, ch.in_room, level=level)
        guard.hit = guard.max_hit = 100000
        guard.imm_flags = guard.res_flags = guard.vuln_flags = ImmFlag(0)
        guard.affected_by = AffectFlag(0)
        made.append(guard)
        return guard

    yield make
    for guard in made:
        if guard.instance_id in instance.characters:
            guard.fighting = None
            guard.extract(True)


def fighting(ch, victim):
    ch.fighting, victim.fighting = victim, ch
    ch.position = victim.position = merc.POS_FIGHTING


def weapon(ch, kind, vnum=SWORD, second=False):
    """A weapon of ``kind`` in ``ch``'s main hand, or second hand."""
    item = spawn_item(vnum, ch)
    item.value[0] = kind
    if second:
        kstate().char(ch).dual_wield = item.instance_id
    else:
        ch.raw_equip(item, "main_hand")
    return item


# --- the spells ------------------------------------------------------------------------


def test_the_spells_are_kbks(booted_world):
    for sn in ("randomizer", "divine aid", "rejuvenate", "spiderhands", "looking glass", "barrier", "aura"):
        assert const.skill_table[sn].spell_fun, sn


def test_randomizer_resists_or_is_not_here_yet(players, said, monkeypatch):
    ch = players("Exrandom")
    pin_bits(monkeypatch, lambda width: 0)
    cast_on("randomizer", ch, None)
    assert said(ch) == "Despite your efforts, the universe resisted chaos.\n"
    paf = ch.affected[0]
    assert paf.type == "randomizer" and paf.duration == 5
    assert kstate().affect(paf).affect_list_msg == "prevents usage of randomizer"
    cast_on("randomizer", ch, None)
    assert said(ch) == "Your power of randomness has been exhausted for now.\n"
    ch.affect_strip("randomizer")
    pin_bits(monkeypatch, lambda width: 1)
    cast_on("randomizer", ch, None)
    assert "cannot be randomized yet" in said(ch) and not ch.affected
    monkeypatch.setattr(ch.in_room, "room_flags", RoomFlag.LAW)
    cast_on("randomizer", ch, None)
    assert said(ch) == "This room is far too orderly for your powers to work on it.\n"


def test_divine_aid_strikes_three_times(players, mob, said, monkeypatch):
    ch = players("Exaid")
    ch.alignment = 1000
    victim = mob(ch)
    struck = []
    monkeypatch.setattr(api.pack_module("kbk/lib/fight.py"), "damage", lambda *a: struck.append(a[2:5]))
    pin_range(monkeypatch, lambda a, b: b)
    cast_on("divine aid", ch, victim)
    assert struck == [(250, "wrath", merc.DAM_HOLY)] * 3
    assert "You summon forth an angel to aid you!" in said(ch)
    struck.clear()
    ch.alignment = 0  # neutral: either, and less
    cast_on("divine aid", ch, victim)
    assert struck == [(150 - 75 + 100, "dark wrath", merc.DAM_NEGATIVE)] * 3
    assert "You summon forth a demon to aid you!" in said(ch)


def test_rejuvenate(players, said):
    ch, other = players("Exrejuv"), players("Exrejuv2")
    other.hit = 100
    cast_on("rejuvenate", ch, other)
    assert other.hit == 400 and said(ch) == "Ok.\n"
    assert said(other) == "A very warm feeling fills your body.\n"
    other.hit = 900
    cast_on("rejuvenate", ch, other)
    assert other.hit == 1000


def test_spiderhands(players, said):
    ch, other = players("Exspider"), players("Exspider2")
    cast_on("spiderhands", ch, other)
    assert said(ch) == "You cannot cast this power on another.\n"
    cast_on("spiderhands", ch, ch)
    assert said(ch) == "Your hands are covered in a sticky coating.\n"
    assert ch.affected[0].duration == 10 and kstate().affect(ch.affected[0]).aftype == kstate().AFT_POWER
    cast_on("spiderhands", ch, ch)
    assert said(ch) == "Your hands are already covered in a sticky coating.\n"


def test_looking_glass(players, said, monkeypatch):
    ch, other = players("Exglass"), players("Exglass2")
    pin_range(monkeypatch, lambda a, b: 6)
    cast_on("looking glass", ch, other)
    assert said(other) == "You pass through a looking glass and everything seems suddenly strange.\n"
    assert "passed through the looking glass" in said(ch)
    assert other.affected[0].duration == 6 and other.is_affected(kstate().flag(AffectFlag, "looking_glass"))


def test_barrier(players, said):
    ch = players("Exbarrier")
    ac = ch.armor[0]
    cast_on("barrier", ch, ch)
    assert said(ch) == "You are surrounded by a mystical barrier.\n" and ch.armor[0] == ac - 50
    cast_on("barrier", ch, ch)
    assert said(ch) == "A mystical barrier already surrounds you.\n"
    ch.affect_strip("barrier")
    ch.affected_by |= AffectFlag.SANCTUARY
    cast_on("barrier", ch, ch)
    assert "interference of your sanctuary" in said(ch) and ch.mana == 980 and ch.wait == 24


def test_barrier_of_a_mortal_is_its_own(players, said):
    ch, other = players("Exbarr1", level=40), players("Exbarr2")
    cast_on("barrier", ch, other)
    assert ch.is_affected("barrier") and not other.is_affected("barrier")


def test_aura(players, said):
    ch, other = players("Exaura"), players("Exaura2")
    cast_on("aura", ch, other)
    assert said(other) == "You are surrounded by a magical aura.\n"
    assert "is surrounded by a magical aura." in said(ch)
    paf = other.affected[0]
    assert paf.duration == 8 and kstate().affect(paf).owner_name == "Exaura"
    assert kstate().affect(paf).affect_list_msg == "reduces damage taken by 30%"
    cast_on("aura", ch, other)
    assert said(ch) == "They are already protected by a magical aura\n"


# --- the fight skills ------------------------------------------------------------------


def kfight():
    return api.pack_module("kbk/lib/fight.py")


@pytest.fixture
def blows(monkeypatch):
    """What KBK's combat is asked: ("hit", dt, multiplier), ("one", dt),
    ("dam", dam, dt), ("new", dam, dnoun), ("round", attacker)."""
    seen = []
    k = kfight()
    monkeypatch.setattr(k, "one_hit_new", lambda ch, v, dt, sp, bl, add, mult, noun: seen.append(("hit", dt, mult)))
    monkeypatch.setattr(k, "one_hit", lambda ch, v, dt: seen.append(("one", dt)))
    monkeypatch.setattr(k, "damage", lambda ch, v, dam, dt, dtype, show=True: seen.append(("dam", dam, dt)) or True)
    monkeypatch.setattr(
        k, "damage_new", lambda ch, v, dam, dt, dtype, show, bl, add, mult, noun: seen.append(("new", dam, noun)) or True
    )
    monkeypatch.setattr(k, "multi_hit", lambda ch, v, dt: seen.append(("round", ch.name)))
    return seen


def low(monkeypatch):
    pin_range(monkeypatch, lambda a, b: a)


def high(monkeypatch):
    pin_range(monkeypatch, lambda a, b: b)


def test_gouge_blinds(players, mob, blows, said, monkeypatch):
    ch = players("Exgouge")
    ch.learned["gouge"] = 100
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    victim = mob(ch)
    assert run(ch, "gouge") == "But you aren't fighting anyone!\n"
    fighting(ch, victim)
    assert run(ch, "gouge") == "You must be wielding a dagger in your main hand to gouge with.\n"
    weapon(ch, "dagger", DAGGER)
    low(monkeypatch)
    said(ch)
    run(ch, "gouge")
    assert "You attempt to gouge at" in said(ch) and victim.is_affected(AffectFlag.BLIND)
    assert blows == [("hit", "gouge", 100)] and victim.affected[0].modifier == -10
    assert run(ch, "gouge") == "They're already blind.\n"


def test_gouge_misses(players, mob, blows, monkeypatch):
    ch = players("Exgouge2")
    ch.learned["gouge"] = 1
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    victim = mob(ch)
    fighting(ch, victim)
    weapon(ch, "dagger", DAGGER)
    high(monkeypatch)
    run(ch, "gouge")
    assert blows == [("dam", 0, "gouge")] and not victim.is_affected(AffectFlag.BLIND)


def test_stab(players, mob, blows, said, monkeypatch):
    ch = players("Exstab")
    ch.learned["stab"] = 75
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    victim = mob(ch)
    fighting(ch, victim)
    weapon(ch, "dagger", DAGGER)
    low(monkeypatch)
    said(ch)
    run(ch, "stab")
    assert "You unleash with a viscious stab on" in said(ch) and blows == [("hit", "stab", 120)]
    assert ch.wait == const.skill_table["stab"].beats


def test_knife(players, mob, blows, said, monkeypatch):
    ch = players("Exknife", guild="thief")
    ch.learned["knife"] = 100
    mob(ch)
    assert run(ch, "knife") == "Knife whom?\n"
    assert run(ch, "knife guard") == "You need to be wielding a dagger to knife.\n"
    weapon(ch, "dagger", DAGGER)
    low(monkeypatch)
    run(ch, "knife guard")
    assert blows == [("hit", "knife", 125)] and ch.wait == merc.PULSE_VIOLENCE


@pytest.fixture
def yells(monkeypatch):
    """Each yell for help: (who, what)."""
    heard = []
    monkeypatch.setattr(helpers(), "myell", lambda ch, text: heard.append((ch.name, text)))
    return heard


@pytest.fixture
def unsafe(monkeypatch):
    """Players may fight players (stock's is_safe asks for clans)."""
    monkeypatch.setattr(fight, "is_safe", lambda ch, victim: False)


def test_knife_is_stopped_by_a_set_polearm(players, said, blows, unsafe, monkeypatch):
    ch = players("Exknife2", guild="thief")
    guard = players("Exknifeguard")
    ch.learned["knife"] = 100
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    guard.learned["charge set"] = 100
    guard.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    weapon(ch, "dagger", DAGGER)
    weapon(guard, "polearm")
    low(monkeypatch)
    said(ch)
    run(ch, "knife exknifeguard")
    assert "Your attack is suddenly halted by the tip of" in said(ch)
    assert blows == [("hit", "charge set", 350)]


def test_knife_makes_a_player_yell(players, said, blows, unsafe, monkeypatch):
    ch, victim = players("Exknife3", guild="thief"), players("Exknife4")
    ch.learned["knife"] = 100
    weapon(ch, "dagger", DAGGER)
    low(monkeypatch)
    said(victim)
    run(ch, "knife exknife4")
    assert "You yell 'Die, Exknife3 you knifing fool!'" in said(victim)
    assert blows == [("hit", "knife", 125)]


def test_bobbit(players, said, blows, yells, monkeypatch):
    ch, victim = players("Exbobbit"), players("Exbobbit2")
    ch.learned["bobbit"] = 100
    victim.sex = merc.SEX_MALE
    weapon(ch, "dagger", DAGGER)
    assert run(ch, "bobbit exbobbit2") == "You need to find another weapon to Bobbit with.\n"
    weapon(ch, "sword", second=True)
    assert run(ch, "bobbit exbobbit2") == "You cannot do this when that person is awake!\n"
    victim.position = merc.POS_SLEEPING
    low(monkeypatch)
    run(ch, "bobbit exbobbit2")
    assert yells == [("Exbobbit2", "Help! Exbobbit is severing my private parts!")]
    assert blows == [("one", "bobbit")]
    assert [(paf.location, paf.modifier) for paf in victim.affected] == [(merc.APPLY_SEX, 2), (merc.APPLY_DEX, -15)]
    assert kstate().affect(victim.affected[0]).owner_name == "Exbobbit"


def test_preparation(players, mob, said, monkeypatch):
    ch = players("Exprep", guild="assassin", level=51)
    ch.learned["preparation"] = 100
    victim = mob(ch)
    fighting(ch, victim)
    low(monkeypatch)
    run(ch, "preparation")
    assert "Heightening your senses" in said(ch) and ch.mana == 950
    paf = ch.affected[0]
    assert paf.duration == 1 and kstate().affect(paf).name == "Prep Skill Counter"
    assert kstate().affect(paf).aftype == kstate().AFT_INVIS
    assert run(ch, "preparation") == "You cannot counter again so soon.\n"


def test_flurry(players, mob, blows, said, monkeypatch):
    ch = players("Exflurry")
    ch.learned["flurry"] = 100
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    victim = mob(ch)
    fighting(ch, victim)
    weapon(ch, "sword")
    assert run(ch, "flurry") == "You need to find another weapon to flurry with.\n"
    weapon(ch, "dagger", DAGGER, second=True)
    assert run(ch, "flurry") == "You must be wielding two swords to flurry.\n"
    kstate().second_weapon(ch).value[0] = "sword"
    rolls = iter([100])  # 80 and 100 make 7 blows; then each lands, unblocked
    pin_range(monkeypatch, lambda a, b: next(rolls, 1))
    run(ch, "flurry")
    assert "You begin a wild flurry of attacks!" in said(ch)
    assert blows == [("hit", "flurry", kfight().HIT_NOMULT)] * 7
    assert ch.move == 1000 - 175 and ch.wait == merc.PULSE_VIOLENCE * 5


def test_drum(players, mob, blows, said, monkeypatch):
    ch = players("Exdrum")
    ch.learned["drum"] = 100
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    victim = mob(ch)
    fighting(ch, victim)
    weapon(ch, "mace")
    weapon(ch, "mace", second=True)
    low(monkeypatch)
    run(ch, "drum")
    assert "You drum at" in said(ch)
    assert blows == [("hit", "drum", 110), ("hit", "drum", 110), ("hit", "drum", 150)]


def test_decapitate_kills(players, mob, said, monkeypatch):
    ch = players("Exdecap")
    ch.learned["decapitate"] = 100
    victim = mob(ch)
    victim.hit = victim.max_hit = 300
    weapon(ch, "axe")
    weapon(ch, "axe", second=True)
    low(monkeypatch)
    run(ch, "decapitate guard")
    assert "You +++ DECAPITATE +++" in said(ch)
    assert victim.instance_id not in instance.characters


def test_decapitate_sends_the_axe_flying(players, mob, blows, said, monkeypatch):
    ch = players("Exdecap2")
    ch.learned["decapitate"] = 100
    victim = mob(ch)
    victim.hit = victim.max_hit = 300
    weapon(ch, "axe")
    axe = weapon(ch, "axe", second=True)
    high(monkeypatch)  # 100: past a tenth of the skill by much
    run(ch, "decapitate guard")
    assert "Your grip on" in said(ch) and axe.instance_id in ch.in_room.items
    assert kstate().second_weapon(ch) is None and blows == [("dam", 0, "decapitate")]


def test_decapitate_needs_a_clean_neck(players, mob):
    ch = players("Exdecap3")
    ch.learned["decapitate"] = 100
    victim = mob(ch)
    victim.hit = victim.max_hit - 351
    weapon(ch, "axe")
    weapon(ch, "axe", second=True)
    assert run(ch, "decapitate guard").startswith("They are too bloody")


def test_weaponbreaker_shatters(players, mob, blows, said, monkeypatch):
    ch = players("Exbreak")
    ch.learned["weaponbreaker"] = 100
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    victim = mob(ch, level=10)
    fighting(ch, victim)
    weapon(ch, "axe")
    assert run(ch, "weaponbreaker") == "But they aren't using a weapon.\n"
    sword = weapon(victim, "sword")
    sword.level = 1
    low(monkeypatch)
    run(ch, "weaponbreaker")
    assert "Your mighty blow shatters" in said(ch) and sword.instance_id not in instance.items
    assert blows == [("round", victim.name)]


def test_boneshatter(players, mob, blows, said, monkeypatch):
    ch = players("Exbone")
    ch.learned["boneshatter"] = 100
    ch.packs["kbk"].warrior_specs = SPECCED  # KBK get_skill: a weapon's skills need its specialization
    victim = mob(ch)
    fighting(ch, victim)
    weapon(ch, "sword")
    assert run(ch, "boneshatter") == "You must be wielding a weapon to for that.\n"
    weapon(ch, "mace", second=True)
    low(monkeypatch)
    run(ch, "boneshatter")
    assert "bone-shattering force" in said(ch) and blows == [("hit", "boneshatter", 175)]
    assert sorted(paf.modifier for paf in victim.affected) == [-9, -9]
    assert run(ch, "boneshatter") == "Those bones are already shattered.\n"


def test_stun(players, mob, said, monkeypatch):
    ch = players("Exstun")
    ch.learned["stun"] = 100
    victim = mob(ch, level=50)
    fighting(ch, victim)
    low(monkeypatch)
    run(ch, "stun")
    assert "You pummel" in said(ch) and victim.position == merc.POS_SLEEPING
    assert victim.is_affected(AffectFlag.SLEEP) and victim.fighting is None
    assert kstate().affect(victim.affected[0]).affect_list_msg == "knocked unconscious"


def test_stun_needs_bare_hands(players, mob):
    ch = players("Exstun2")
    ch.learned["stun"] = 100
    fighting(ch, mob(ch))
    weapon(ch, "sword")
    assert run(ch, "stun") == "You cannot stun while wielding a weapon.\n"


def test_headclap_deafens(players, said, blows, unsafe, monkeypatch):
    ch, victim = players("Exclap", level=55), players("Exclap2")
    ch.learned["headclap"] = 100
    low(monkeypatch)
    said(victim)
    run(ch, "headclap exclap2")
    assert "You yell 'Help! Exclap is slapping my head!'" in said(victim)
    assert blows == [("one", "headclap")]
    assert victim.is_affected("deafen") and victim.is_affected("head guard")
    assert run(ch, "headclap exclap2") == "They are guarding their ears to well.\n"


def test_siton(players, said, blows, unsafe, monkeypatch):
    ch, victim = players("Exsiton", level=55), players("Exsiton2")
    ch.learned["siton"] = 100
    high(monkeypatch)
    said(victim)
    run(ch, "siton exsiton2")
    assert "You shriek, waddle furiously" in said(ch)
    assert blows == [("dam", 55 * 2 + 200 - 50, "siton"), ("dam", 55 * 2 + 200 - 50 + 100, "gas breath")]
    assert "Help! Exsiton is farting on me!" in said(victim)
    assert ch.wait == 3 * merc.PULSE_VIOLENCE and victim.wait == 2 * merc.PULSE_VIOLENCE


def shield(ch):
    item = spawn_item(SWORD, ch)
    ch.raw_equip(item, "off_hand")
    return item


def test_shieldbash(players, mob, blows, said, monkeypatch):
    ch = players("Exbash", guild="paladin", level=51)
    ch.learned["shieldbash"] = 100
    victim = mob(ch)
    assert run(ch, "shieldbash guard") == "You need a shield to bash it with!\n"
    shield(ch)
    low(monkeypatch)
    pin_bits(monkeypatch, lambda width: 3)
    run(ch, "shieldbash guard")
    assert "You slam into" in said(ch) and victim.position == merc.POS_RESTING
    assert blows == [("dam", 4, "shieldbash")] and victim.wait == 3 * merc.PULSE_VIOLENCE


def test_shieldbash_with_the_shield_of_truth(players, mob, blows, said, monkeypatch):
    ch = players("Exbash2", guild="paladin", level=51)
    ch.learned["shieldbash"] = 100
    ch.damroll, ch.hit = 40, 500
    ch.affect_add(handler_game_affect("shield of truth"))
    mob(ch)
    shield(ch)
    low(monkeypatch)
    pin_bits(monkeypatch, lambda width: 0)
    run(ch, "shieldbash guard")
    assert "saps the cityguard's health, using it to fuel your own!" in said(ch)
    sap = int(kstate().damroll(ch) * 0.75)
    assert blows == [("new", sap, "strike of truth")] and ch.hit == 500 + sap


def test_shieldbash_misses(players, mob, blows, said, monkeypatch):
    ch = players("Exbash3", guild="paladin", level=51)
    ch.learned["shieldbash"] = 1
    victim = mob(ch, level=50)
    shield(ch)
    high(monkeypatch)
    run(ch, "shieldbash guard")
    assert "You fall flat on your face!" in said(ch) and ch.position == merc.POS_RESTING
    assert blows == [("dam", 0, "shieldbash")] and victim.position != merc.POS_RESTING


def test_sbash_needs_a_name(players, mob, blows, said, monkeypatch):
    ch = players("Exsbash")
    victim = mob(ch)
    fighting(ch, victim)
    shield(ch)
    assert run(ch, "sbash") == "They aren't here.\n"  # KBK's: no name finds nobody
    low(monkeypatch)
    pin_bits(monkeypatch, lambda width: 0)
    run(ch, "sbash guard")
    assert "You slam into" in said(ch) and victim.wait == merc.PULSE_VIOLENCE
    assert blows == [("dam", 4, "shieldbash")]


def handler_game_affect(sn):
    from rom24 import handler_game

    return handler_game.AFFECT_DATA(type=sn, duration=5)


# --- stance, march, lightwalk, snare, assess ---------------------------------------------


def test_stance_wolf_and_none(players, said):
    ch = players("Exstance", guild="ranger")
    assert run(ch, "stance wolf") == "You do not know how to take an effective combat stance.\n"
    ch.learned["stance"] = 75
    assert run(ch, "stance") == "Which combat stance do you wish to take?\n"
    assert run(ch, "stance none") == "You aren't in a combat stance!\n"
    assert "You drop into the Wolf stance." in run(ch, "stance wolf")
    assert [(paf.location, paf.modifier, paf.duration) for paf in ch.affected] == [
        (kstate().APPLY_ENHANCED_MOD, 5, -1), (kstate().APPLY_ATTACK_MOD, 1, -1)
    ]
    assert kstate().affect(ch.affected[0]).name == "wolf stance"
    assert run(ch, "stance hawk") == "You are already in a combat stance!\n"
    assert run(ch, "stance none") == "You come up from your fighting stance.\n" and not ch.affected


def test_stance_is_for_some_races(players):
    ch = players("Exstance2", guild="ranger")
    ch.learned["stance"] = 75
    assert run(ch, "stance rabbit") == "Only elves and wood-elves are capable of adopting the Rabbit stance.\n"
    assert run(ch, "stance zzz") == "That is not a valid stance.\n"
    ac = ch.armor[0]
    run(ch, "stance ent")
    assert ch.armor[0] == ac - 4500


def test_stance_diamondback_leaves_with_its_diamond(players):
    ch = players("Exstance3", guild="ranger")
    ch.learned["stance"] = 75
    run(ch, "stance diamondback")
    assert {paf.type for paf in ch.affected} == {"stance", "body of diamond"}
    run(ch, "stance none")
    assert not ch.affected


def test_march(players, said):
    ch = players("Exmarch")
    ch.learned["march"] = 75
    ch.move, ch.hit = 300, 1000
    run(ch, "march")
    assert "you summon divine winds to aid you!" in said(ch)
    assert (ch.move, ch.hit) == (600, 800) and ch.is_affected(AffectFlag.FLYING)
    assert run(ch, "march") == "You are already marching effectively.\n"


def test_lightwalk(players, said, monkeypatch):
    ch, friend = players("Exlight"), players("Exlight2", room_vnum=3001)
    ch.learned["lightwalk"] = 100
    low(monkeypatch)
    monkeypatch.setattr(api.pack_module("kbk/lib/extra_helpers.py"), "un_earthfade", lambda ch: None)
    monkeypatch.setattr("rom24.handler_magic.saves_spell", lambda *a: False)
    run(ch, "lightwalk exlight2")
    assert "appear at your target" in said(ch) and ch.in_room is friend.in_room and ch.mana == 930


def test_lightwalk_fails(players, said, monkeypatch):
    ch = players("Exlight3")
    ch.learned["lightwalk"] = 100
    low(monkeypatch)
    assert run(ch, "lightwalk nobody") == "You failed.\n" and ch.mana == 965 and ch.wait == 12


def test_snare_is_not_here_yet(players, monkeypatch):
    ch = players("Exsnare", guild="ranger")
    ch.learned["snare"] = 75
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_CITY)
    assert run(ch, "snare") == "You cannot create a snare in this environment.\n"
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FOREST)
    assert "Snares cannot be laid yet" in run(ch, "snare")


def test_assess(players, said, monkeypatch):
    ch, other = players("Exassess", guild="healer"), players("Exassess2")
    ch.learned["assess"] = 100
    assert run(ch, "assess") == "Syntax: assess <target>\n"
    assert run(ch, "assess exassess2").endswith("You are unable to find any signs of affliction.\n")
    other.affect_add(handler_game_affect("bless"))
    pin_range(monkeypatch, lambda a, b: a)
    out = run(ch, "assess exassess2")
    assert "Exassess2 seems to be affected by bless for about 5 hours.\n" in out
    assert ch.mana == 1000 - 80


# --- newbie, powers, dedicate --------------------------------------------------------------


def test_newbie(players):
    ch = players("Exnewbie")
    assert run(ch, "newbie") == "To remove newbie protection, type newbie off.\n"
    assert run(ch, "newbie off") == "You are no longer a protected newbie.\n"
    assert run(ch, "newbie off") == "You are not a newbie.\n"


def test_powers(players):
    ch = players("Expowers")
    assert run(ch, "powers") == "You are homeless; you have no powers.\n"
    kstate().char(ch).cabal = "sylvan"
    assert run(ch, "powers") == "No powers found.\n"
    ch.learned["spiderhands"] = 80
    level = ch.guild.level_of(const.skill_table["spiderhands"])
    assert "Level %2d: spiderhands         80%%" % level in run(ch, "powers")
    assert run(ch, "powers x") == "Arguments must be numerical or all.\n"


def test_dedicate(players, said):
    ch = players("Exdedicate")
    assert run(ch, "dedicate shield") == "You cannot dedicate unless you are a Paladin.\n"
    ch = players("Exdedicat", guild="paladin")
    assert run(ch, "dedicate sword") == "That is not a valid dedication.\nValid dedications: two-hand, shield.\n"
    out = run(ch, "dedicate shield")
    assert "You have chosen to dedicate your life to the Shield." in out
    assert kstate().char(ch).dedication == kstate().DED_SHIELD
    assert ch.learned.get("shield of purity") == 1
    assert run(ch, "dedicate two-hand") == "You've already dedicated.\n"


# --- the immortals' -------------------------------------------------------------------------


def test_crumble(players, said):
    god, ch = players("Excrumble", level=60), players("Excrumble2")
    sword = weapon(ch, "sword")
    assert run(god, "crumble excrumble2 eq nothing") == "You can't find it.\n"
    out = run(god, "crumble excrumble2 eq sword")
    assert "crumbles into dust." in out and sword.instance_id not in instance.items
    assert "crumbles into dust." in said(ch) and ch.get_eq("main_hand") is None


def test_praclist(players):
    god, ch = players("Expraclist", level=60), players("Expraclist2")
    ch.learned = {"gouge": 50, "stab": 60}
    ch.practice = 7
    out = run(god, "praclist expraclist2")
    assert "%-24s %3d%%  " % ("gouge", 50) in out and out.endswith("7 practice sessions left.\n")


def test_affrem(players, said):
    god, ch = players("Exaffrem", level=60), players("Exaffrem2")
    assert run(god, "affrem exaffrem2 bless") == "Target is not affected by that.\n"
    ch.affect_add(handler_game_affect("bless"))
    said(ch)
    assert run(god, "affrem exaffrem2 bless") == "The bless affect is removed from Exaffrem2.\n"
    assert not ch.is_affected("bless") and said(ch) == const.skill_table["bless"].msg_off + "\n"
    assert run(god, "affrem exaffrem2 zzzz") == "No such skill or spell.\n"


def test_divine(players, said):
    god, ch = players("Exdivine", level=60), players("Exdivine2")
    hitroll = ch.hitroll
    assert run(god, "divine exdivine2 hitroll 5 10") == "Exdivine2 is blessed with hitroll.\n"
    assert said(ch) == "You have been blessed by the Immortals.\n" and ch.hitroll == hitroll + 5
    assert run(god, "divine exdivine2 ac 5 10") == "Exdivine2 is cursed with ac.\n"
    assert run(god, "divine exdivine2 luck 5 10") == "No affect of that name.\n"
    assert run(god, "divine exdivine2 hp x 10") == "Value must be numeric.\n"


def test_ccb(players, said, monkeypatch):
    god = players("Exccb", level=60)
    assert run(god, "ccb nothing hello") == "That's not a valid cabal.\n"
    assert run(god, "ccb knight") == "Syntax: ccb <cabal> <message>\n"
    monkeypatch.setattr(helpers(), "timestamp", lambda: " 3:04pm")
    assert run(god, "ccb kn hello there") == "[KNIGHT] Exccb ( 3:04pm): hello there\n"


def test_pload_and_punload(players, said, booted_world):
    from rom24 import handler_pc

    god = players("Expload", level=60)
    away = players("Exaway")
    away.save(force=True)
    away.extract(True)
    assert run(god, "pload nobodyhere") == "Load Who? Are you sure? I can't seem to find them.\n"
    assert run(god, "pload exaway") == "You pull Exaway from the pattern!\n"
    loaded = god.get_char_world("exaway")
    assert loaded is not None and loaded.in_room is god.in_room and loaded.desc is None
    assert run(god, "pload exaway") == "That person is already connected!\n"
    assert run(god, "punload exaway") == "You release Exaway back to the pattern.\n"
    assert god.get_char_world("exaway") is None
    assert handler_pc.Pc.load_stub("Exaway") is not None
    handler_pc.retire_pfile("Exaway")


def test_finger(players, booted_world):
    from rom24 import handler_pc

    god, ch = players("Exfinger", level=60), players("Exfinger2")
    kstate().char(ch).sitetrack = "a.example b.example"
    kstate().char(ch).history = "Was here."
    sword = weapon(ch, "sword")
    ch.save(force=True)
    out = run(god, "finger exfinger2")
    assert "Name: Exfinger2" in out and "Level: 50, Class: warrior, Race: human, Sex: none" in out
    assert "Site 1) a.example\nSite 2) b.example\n" in out and "History: Yes" in out
    assert run(god, "finger exfinger2 history") == "FINGER: Exfinger2's player history:\nWas here."
    eq = run(god, "finger exfinger2 equipment")
    assert "<wielded>           %s (%d)\n" % (sword.short_descr, SWORD) in eq
    assert run(god, "finger nobodyhere") == "No such character.\n"
    handler_pc.retire_pfile("Exfinger2")


def test_otrack(players, booted_world):
    from rom24 import handler_pc

    god, ch = players("Exotrack", level=60), players("Exotrack2")
    weapon(ch, "sword")
    ch.save(force=True)
    out = run(god, "otrack %d" % SWORD)
    assert out.startswith("Tracking ") and "is carried by Exotrack2\n" in out
    assert run(god, "otrack nothingbythisname") == "No objects by that name found to track.\n"
    handler_pc.retire_pfile("Exotrack2")
