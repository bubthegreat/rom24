"""KBK's extra.c: its commands (commands/extra_*.py), its spells
(spells/extra_spells.py) and the helpers they share (lib/extra_helpers.py)."""

import pytest
from helpers import pin_bits, pin_range, run, spawn_item, spawn_mob

from rom24 import api, const, fight, instance, merc
from rom24.flags import AffectFlag, ImmFlag, RoomFlag

CITYGUARD, SWORD, DAGGER = 3060, 3022, 3021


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
