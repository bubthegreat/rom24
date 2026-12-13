"""KBK's fight skills of morefight.c (commands/skills_fight_more.py)."""

import pytest
from helpers import pin_range, run, spawn_item, spawn_mob

from rom24 import api, instance, merc

SWORD, CITYGUARD = 3022, 3060
WOOD_MAPLE, STAFF_MAPLE = 2960, 2963


def kstate():
    return api.pack_module("kbk/lib/state.py")


def armed(ch, kind, second=None):
    """``ch`` wields a weapon of that kind (a sword, retyped), and a second."""
    weapon = spawn_item(SWORD, ch)
    weapon.value[0] = kind
    ch.equip(weapon, to_loc="main_hand")
    assert ch.get_eq("main_hand") is weapon
    if second:
        other = spawn_item(SWORD, ch)
        other.value[0] = second
        kstate().char(ch).dual_wield = other.instance_id
    return weapon


def percents(monkeypatch, *rolls):
    """number_percent gives ``rolls`` in turn (then 1); any other range its least."""
    left = list(rolls)

    def roll(a, b):
        if (a, b) == (1, 100):
            return left.pop(0) if left else 1
        return a

    pin_range(monkeypatch, roll)


def fighting(ch, victim):
    ch.fighting, victim.fighting = victim, ch
    ch.position = victim.position = merc.POS_FIGHTING


@pytest.fixture
def pair(players):
    """A player, and a cityguard by it with much life."""
    made = []

    def make(guild="warrior"):
        ch = players("Mfch", guild=guild)
        guard = spawn_mob(CITYGUARD, ch.in_room)
        guard.hit = guard.max_hit = 100000
        made.append(guard)
        return ch, guard

    yield make
    for guard in made:
        guard.fighting = None
        if guard.instance_id in instance.characters:
            guard.extract(True)


# --- pincer -------------------------------------------------------------------------------


def test_pincer_needs_two_axes(pair):
    ch, victim = pair()
    ch.learned["pincer"] = 100
    armed(ch, "axe")
    assert run(ch, "pincer guard") == "You must be dual wielding axes to do that.\n"


def test_pincer_hacks_and_stuns(pair, monkeypatch):
    ch, victim = pair()
    ch.learned["pincer"] = 100
    armed(ch, "axe", second="axe")
    percents(monkeypatch)
    out = run(ch, "pincer guard")
    assert "You brutally hack your axes together into the cityguard, momentarily stunning" in out
    assert ch.wait == 3 * merc.PULSE_VIOLENCE and victim.wait == 2 * merc.PULSE_VIOLENCE
    assert victim.hit < victim.max_hit


# --- strip --------------------------------------------------------------------------------


def test_strip_sends_the_weapon_flying(pair, monkeypatch):
    ch, victim = pair()
    ch.learned["strip"] = 100
    armed(ch, "whip")
    sword = armed(victim, "sword")
    percents(monkeypatch, 1, 1)  # it lands; no catch
    out = run(ch, "strip guard")
    assert "You strip the cityguard's weapon from" in out
    victim.wait = 0
    # a mob picks its weapon up again (KBK get_obj), but does not wield it
    assert victim.get_eq("main_hand") is None and sword.instance_id in victim.inventory


def test_strip_moves_the_second_weapon_to_the_main_hand(pair, monkeypatch):
    ch, victim = pair()
    ch.learned["strip"] = 100
    armed(ch, "flail")
    armed(victim, "sword", second="dagger")
    second = kstate().second_weapon(victim)
    percents(monkeypatch, 1, 70)  # it lands; a roll of 70 catches it at 98%
    run(ch, "strip guard")
    assert "You snatch the cityguard's weapon in midflight!" in "".join(ch.captured)
    assert victim.get_eq("main_hand") is second and kstate().second_weapon(victim) is None


def test_strip_needs_a_whip_or_flail(pair):
    ch, victim = pair()
    ch.learned["strip"] = 100
    assert run(ch, "strip guard") == "You must be wielding a whip or flail to do that.\n"


# --- choke ---------------------------------------------------------------------------------


def test_choke_knocks_out(pair, monkeypatch):
    ch, victim = pair()
    ch.learned["choke"] = 100
    armed(ch, "whip")
    percents(monkeypatch)
    out = run(ch, "choke guard")
    assert "and wrap it around the cityguard's neck!" in out
    assert victim.position == merc.POS_SLEEPING and victim.is_affected("choke")
    assert victim.is_affected(api.AffectFlag.SLEEP)
    assert run(ch, "choke guard") == "They are already choked.\n"


# --- overhead ------------------------------------------------------------------------------


def test_overhead_swings_or_misses(pair, monkeypatch):
    ch, victim = pair()
    ch.learned["overhead"] = 100
    armed(ch, "axe")
    assert run(ch, "overhead") == "You need to be fighting someone to overhead them.\n"
    fighting(ch, victim)
    percents(monkeypatch)
    out = run(ch, "overhead")
    assert "You attempt to bring your axe down in a wild overhead swing!" in out
    assert ch.wait == 4 * merc.PULSE_VIOLENCE and victim.hit < victim.max_hit
    ch.wait = 0
    percents(monkeypatch, 100)
    run(ch, "overhead")
    assert ch.wait == 2 * merc.PULSE_VIOLENCE


# --- bearcharge ----------------------------------------------------------------------------


def test_bearcharge_floors_the_victim(pair, monkeypatch):
    ch, victim = pair(guild="ranger")
    ch.learned["bearcharge"] = 100
    percents(monkeypatch)
    out = run(ch, "bearcharge guard")
    assert "You slam into the cityguard, and send" in out
    assert victim.position == merc.POS_RESTING and victim.wait == 2 * merc.PULSE_VIOLENCE


def test_bearcharge_unknown(pair):
    ch, victim = pair(guild="warrior")
    assert run(ch, "bearcharge guard") == "You dont know how to Bear Charge.\n"


# --- whirl ---------------------------------------------------------------------------------


def test_whirl_weakens(pair, monkeypatch):
    ch, victim = pair()
    ch.learned["whirl"] = 100
    armed(ch, "axe")
    fighting(ch, victim)
    percents(monkeypatch)
    out = run(ch, "whirl")
    assert "You whirl your axe in an attempt to strike the cityguard with its points!" in out
    found = [paf for paf in victim.affected if paf.type == "whirl"]
    assert sorted(paf.location for paf in found) == sorted([merc.APPLY_DEX, merc.APPLY_STR])
    assert all(paf.modifier == -5 and paf.duration == 5 for paf in found)


# --- crushing blow -------------------------------------------------------------------------


def test_crushing_blow_needs_free_hands(pair):
    ch, victim = pair()
    ch.learned["crushing blow"] = 100
    fighting(ch, victim)
    armed(ch, "sword")
    assert run(ch, "crushing") == "You need your hands free to be able to land a crushing blow!\n"


def test_crushing_blow_knocks_down(pair, monkeypatch):
    ch, victim = pair()
    ch.learned["crushing blow"] = 100
    fighting(ch, victim)
    percents(monkeypatch, 1, 61)
    out = run(ch, "crushing blow")
    assert "You lace your fingers together and hammer your fists at the cityguard!" in out
    assert "Your crushing blow knocks the cityguard down!" in out
    assert victim.wait == 2 * merc.PULSE_VIOLENCE


# --- fwood, carve --------------------------------------------------------------------------


def test_fwood_finds_a_log_in_a_forest(pair, monkeypatch):
    ch, _victim = pair(guild="ranger")
    ch.learned["fwood"] = 100
    assert run(ch, "fwood maple") == "Does it look like theres wood here?\n"
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FOREST)
    assert run(ch, "fwood") == "You can find: Maple, Magic or Oak.\n"
    percents(monkeypatch)
    assert run(ch, "fwood maple") == "You search about and find yourself a large log.\n"
    assert any(instance.items[i].vnum == WOOD_MAPLE for i in ch.inventory)


def test_carve_makes_a_staff(pair, monkeypatch):
    ch, _victim = pair(guild="ranger")
    ch.learned["carve"] = 100
    wood = spawn_item(WOOD_MAPLE, ch)
    percents(monkeypatch)
    assert run(ch, "carve maple") == "You make yourself a beautiful staff out of wood.\n"
    staff = next(instance.items[i] for i in ch.inventory if instance.items[i].vnum == STAFF_MAPLE)
    assert (staff.level, staff.value[1], staff.value[2]) == (ch.level, 6, 9)
    assert wood.instance_id not in ch.inventory
    spawn_item(WOOD_MAPLE, ch)
    percents(monkeypatch, 100)
    assert run(ch, "carve maple") == "You fail and destroy the wood!\n"
    assert not any(instance.items[i].vnum == WOOD_MAPLE for i in ch.inventory)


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
    percents(monkeypatch)
    out = run(ch, "dash %s say hi" % merc.dir_name[door])
    assert ch.in_room is there, out
    assert "You say 'hi'" in out


# --- crossslice ----------------------------------------------------------------------------


def test_crossslice_tears_a_wound(pair, monkeypatch):
    ch, victim = pair()
    ch.learned["crossslice"] = 100
    armed(ch, "sword", second="sword")
    fighting(ch, victim)
    percents(monkeypatch)
    out = run(ch, "crossslice")
    assert "You slice your swords across the cityguard in a smooth scissor motion." in out
    wound = next(paf for paf in victim.affected if paf.type == "crossslice")
    assert (wound.location, wound.modifier, wound.duration) == (merc.APPLY_STR, -3, 2)
    assert kstate().affect(wound).owner_name == "Mfch"
    assert ch.wait == 24
