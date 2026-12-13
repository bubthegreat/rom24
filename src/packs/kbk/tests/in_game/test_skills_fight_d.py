"""KBK's fight skills of fight.c 8203-9338 (commands/skills_fight_d.py):
shieldcleave, breath, rear, forage, defend, pugil, protection, executioner
and spike."""

import pytest
from helpers import pin_bits, pin_range, run, spawn_item, spawn_mob

from rom24 import api, fight, handler_game, instance, merc
from rom24.flags import AffectFlag, ImmFlag

CITYGUARD, SWORD, STAFF, SHIELD, BERRY, FOREST = 3060, 3022, 3027, 3117, 2924, 3256


def kstate():
    return api.pack_module("kbk/lib/state.py")


@pytest.fixture
def guard():
    """guard(ch): a cityguard by ``ch`` with much life; gone after the test."""
    made = []

    def make(ch):
        mob = spawn_mob(CITYGUARD, ch.in_room)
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


def wield(ch, vnum, slot="main_hand"):
    item = spawn_item(vnum, ch)
    ch.equip(item, True, False, False, slot)
    return item


def low(monkeypatch):
    """Every draw is its lowest: number_percent() is 1."""
    pin_range(monkeypatch, lambda a, b: a)


# --- shieldcleave --------------------------------------------------------------------------


def test_shieldcleave_cleaves_the_shield(players, guard, said, monkeypatch):
    ch = players("Sfdcleave")
    ch.learned = {"shield cleave": 100}
    wield(ch, SWORD)
    mob = guard(ch)
    shield = wield(mob, SHIELD, "off_hand")
    low(monkeypatch)
    out = run(ch, "shieldcleave cityguard")
    assert "Your mighty blow cleaves the cityguard's shield in half!" in out
    assert shield.instance_id not in instance.items
    assert ch.wait >= 12
    assert ch.fighting is mob  # the guard strikes back (multi_hit)


def test_shieldcleave_needs_an_edge_and_a_shield(players, guard):
    ch = players("Sfdcleave2")
    ch.learned = {"shield cleave": 100}
    guard(ch)
    assert run(ch, "shieldcleave cityguard") == "You must be wielding an axe or sword to shield cleave.\n"
    wield(ch, SWORD)
    assert run(ch, "shieldcleave cityguard") == "But they aren't using a shield.\n"
    ch.learned = {}
    assert run(ch, "shieldcleave cityguard") == "You don't know the methods to cleave a shield in two.\n"


# --- breath ---------------------------------------------------------------------------------


def test_breath_fire_burns_and_must_cool(players, guard, monkeypatch):
    ch = players("Sfdbreath")
    ch.learned = {"breath fire": 100}
    mob = guard(ch)
    scroll = spawn_item(SWORD, mob)
    scroll.item_type = merc.ITEM_SCROLL
    low(monkeypatch)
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


def test_breath_fire_may_only_smoke(players, guard, monkeypatch):
    ch = players("Sfdbreath2")
    ch.learned = {"breath fire": 50}
    guard(ch)
    pin_range(monkeypatch, lambda a, b: b)
    assert "only smokes comes out" in run(ch, "breath cityguard")
    assert ch.mana == 990


# --- rear -----------------------------------------------------------------------------------


def test_rear_kick_is_a_centaurs(players, guard, monkeypatch):
    ch = players("Sfdrear", race="centaur")
    ch.learned = {"rear kick": 100}
    assert run(ch, "rear") == "You are not fighting anyone.\n"
    mob = guard(ch)
    fight.set_fighting(ch, mob)
    low(monkeypatch)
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
    forest = players("Sfdforest", guild="ranger", room_vnum=FOREST)
    forest.learned = {"forage": 100}
    pin_range(monkeypatch, lambda a, b: 3 if (a, b) == (1, 3) else a)
    assert run(forest, "forage") == "You search around and find some edible berries in the bushes.\n"
    berries = [instance.items[n] for n in forest.items if instance.items[n].vnum == BERRY]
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


def test_pugil_smashes_with_a_staff(players, guard, monkeypatch):
    ch = players("Sfdpugil")
    ch.learned = {"pugil": 100}
    mob = guard(ch)
    assert run(ch, "pugil cityguard") == "You can't pugil someone like that.\n"
    fight.set_fighting(ch, mob)
    assert run(ch, "pugil") == "You must be wielding a staff to pugil.\n"
    wield(ch, STAFF)
    low(monkeypatch)
    assert "You smash the cityguard with a bone crushing pugil!" in run(ch, "pugil")
    assert ch.wait == 12


# --- protection -----------------------------------------------------------------------------


def test_protection_from_heat_and_cold(players, monkeypatch):
    ch = players("Sfdprot", guild="ranger")
    ch.learned = {"protection heat cold": 100}
    low(monkeypatch)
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
    low(monkeypatch)
    assert run(ch, "executioner") == "You begin to flow with the deadly grace of an executioner.\n"
    paf = next(paf for paf in ch.affected if paf.type == "executioners grace")
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_DAMROLL, 25, 25)
    assert ch.is_affected(AffectFlag.BERSERK) and ch.mana == 700
    assert "already moving" in run(ch, "executioner")


# --- spike ----------------------------------------------------------------------------------


def test_spike_kills_or_hurts(players, guard, monkeypatch):
    ch = players("Sfdspike")
    monkeypatch.setitem(ch.guild.skills, "spike", (25, 1))
    ch.learned = {"spike": 100}
    assert run(ch, "spike") == "Attempt to spike which person?\n"
    mob = guard(ch)
    pin_range(monkeypatch, lambda a, b: b)  # number_percent 100: it fails
    out = run(ch, "spike cityguard")
    assert "You strike out at the cityguard with deadly intensity." in out
    assert "Your deathstrike smashes the cityguard's skull but fails to kill." in out
    assert mob.hit < mob.max_hit
    mob.fighting = ch.fighting = None
    ch.position = merc.POS_STANDING
    mob.extract(True)
    other = guard(ch)
    low(monkeypatch)
    out = run(ch, "spike cityguard")
    assert "Your blow shatters the cityguard's skull into bloody fragments!" in out
    assert other.instance_id not in instance.characters
