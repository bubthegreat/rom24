"""The engine's ways for a pack's rules of a fight and a death: the decisions
is_safe, is_safe_spell, assist, check_killer, group_gain, make_corpse and
death_cry_part, and the event fight_started. Stock is unchanged when no pack
answers; a pack's answer is used when one does."""

import pytest

from helpers import _room, corpse_in_room, make_pc, pin_bits, spawn_mob

from rom24 import fight, merc, registry

CITYGUARD = 3060
HEAD = "from rom24 import api\ntold = []\n"


@pytest.fixture
def hook_file(booted_world, tmp_path):
    """hook_file(text): load a pack file of hook handlers. Gives back its `told`."""
    sources = []

    def load(text):
        source = "zz/fighthooks%d.py" % len(sources)
        path = tmp_path / source.replace("/", "_")
        path.write_text(HEAD + text)
        registry.load(str(path), source)
        sources.append(source)
        return registry.module_of(source).told

    yield load
    registry.change([], gone=sources)


@pytest.fixture
def pair(booted_world):
    ch = make_pc(name="Hookfight", level=10)
    guard = spawn_mob(CITYGUARD, _room(merc.ROOM_VNUM_SCHOOL))
    yield ch, guard
    for one in (ch, guard):
        one.fighting = None
        one.extract(True)


# Each wrapper of fight.py, the stock function it calls when no pack answers,
# and the arguments.
STOCK = [
    ("is_safe", "stock_is_safe", 2),
    ("is_safe_spell", "stock_is_safe_spell", 3),
    ("check_assist", "stock_check_assist", 2),
    ("check_killer", "stock_check_killer", 2),
    ("group_gain", "stock_group_gain", 2),
]


@pytest.mark.parametrize(("name", "stock", "count"), STOCK)
def test_stock_answers_when_no_pack_does(pair, monkeypatch, name, stock, count):
    ch, guard = pair
    calls = []
    monkeypatch.setattr(fight, stock, lambda *args: calls.append(args) or False)
    args = (ch, guard, False)[:count]
    getattr(fight, name)(*args)
    assert calls == [args]


def test_a_corpse_is_stocks_with_the_killer_known(pair, monkeypatch):
    ch, guard = pair
    calls = []
    monkeypatch.setattr(fight, "stock_make_corpse", lambda dead: calls.append(dead))
    fight.make_corpse(guard, ch)
    fight.make_corpse(guard)
    assert calls == [guard, guard]


def test_a_packs_answers_are_used(pair, hook_file, monkeypatch):
    ch, guard = pair
    for _name, stock, _count in STOCK:
        monkeypatch.setattr(fight, stock, lambda *args: pytest.fail("stock's ran"))
    monkeypatch.setattr(fight, "stock_make_corpse", lambda *args: pytest.fail("stock's ran"))
    told = hook_file(
        "@api.hook(api.hooks.is_safe)\n"
        "def safe(ch, victim):\n"
        "    told.append('safe'); return True\n"
        "@api.hook(api.hooks.is_safe_spell)\n"
        "def spell(ch, victim, area):\n"
        "    told.append(('spell', area)); return False\n"
        "@api.hook(api.hooks.assist)\n"
        "def assist(ch, victim):\n"
        "    told.append('assist'); return True\n"
        "@api.hook(api.hooks.check_killer)\n"
        "def killer(ch, victim):\n"
        "    told.append('killer'); return True\n"
        "@api.hook(api.hooks.group_gain)\n"
        "def gain(ch, victim):\n"
        "    told.append('gain'); return True\n"
        "@api.hook(api.hooks.make_corpse)\n"
        "def corpse(ch, killer):\n"
        "    told.append(('corpse', killer.name)); return True\n"
    )
    assert fight.is_safe(ch, guard) is True
    assert fight.is_safe_spell(ch, guard, True) is False
    fight.check_assist(ch, guard)
    fight.check_killer(ch, guard)
    fight.group_gain(ch, guard)
    fight.make_corpse(guard, ch)
    assert told == ["safe", ("spell", True), "assist", "killer", "gain", ("corpse", "Hookfight")]


def test_a_death_cry_is_stocks_or_the_packs(pair, hook_file, monkeypatch):
    ch, guard = pair
    pin_bits(monkeypatch, lambda width: 0)
    fight.death_cry(guard)
    assert "hits the ground ... DEAD." in "".join(ch.captured)
    ch.captured.clear()
    hook_file(
        "@api.hook(api.hooks.death_cry_part)\n"
        "def part(ch, msg, vnum):\n"
        "    told.append((msg, vnum)); return ('$n falls apart.', 0)\n"
    )
    fight.death_cry(guard)
    assert "falls apart." in "".join(ch.captured)


def test_a_fight_starts(pair, hook_file):
    ch, guard = pair
    told = hook_file(
        "@api.hook(api.hooks.fight_started)\n"
        "def began(ch, victim):\n"
        "    told.append((ch.name, ch.fighting is victim))\n"
    )
    fight.set_fighting(ch, guard)
    assert told == [("Hookfight", True)]


def test_the_engines_kill_tells_the_corpse_its_killer(pair, hook_file):
    ch, guard = pair
    room = guard.in_room
    told = hook_file(
        "@api.hook(api.hooks.make_corpse)\n"
        "def corpse(ch, killer):\n"
        "    told.append(killer.name)\n"
        "    return None\n"  # None: stock makes it
    )
    guard.hit = 1
    fight.damage(ch, guard, 1000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert told == ["Hookfight"] and corpse_in_room(room) is not None
    corpse_in_room(room).extract()
