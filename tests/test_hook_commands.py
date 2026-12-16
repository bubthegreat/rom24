"""The parts of stock's commands that a pack may change without a copy of the
command: each hook and prog at its place, and stock's way when none answers."""

import pytest
from helpers import _room, make_pc, run, spawn_item, spawn_mob

from rom24 import hooks, instance, merc, nanny, registry
from rom24.flags import AffectFlag

CITYGUARD, SWORD, WAND = 3060, 3022, 3044
HEAD = "from rom24 import api\ntold = []\n"


@pytest.fixture
def pack(booted_world, tmp_path):
    """pack(text, source): load a pack file. Gives back its `told` list."""
    sources = []

    def load(text, source="a/one.py"):
        import sys

        path = tmp_path / source.replace("/", "_")
        path.write_text(HEAD + text)
        registry.load(str(path), source)
        sources.append(source)
        return sys.modules[registry._module_name(source)].told

    yield load
    registry.change([], gone=sources)


@pytest.fixture
def no(pack):
    """no("drop", ...): a pack that refuses these deeds."""
    return lambda *deeds: pack(
        "@api.hook(api.hooks.refusal)\n"
        "def no(ch, deed, target):\n"
        "    if deed in %r:\n"
        "        told.append((deed, target))\n"
        "        return 'No %%s.' %% deed\n" % (deeds,)
    )


@pytest.fixture
def make(booted_world):
    made = []

    def make(name, level=50, **more):
        ch = make_pc(name=name, level=level, **more)
        made.append(ch)
        return ch

    yield make
    for ch in made:
        if ch.instance_id in instance.characters:
            ch.fighting = None
            ch.position = merc.POS_STANDING
            ch.extract(True)


def said(ch):
    text = "".join(ch.captured)
    ch.captured.clear()
    return text


# --- before a command runs ---------------------------------------------------------


def test_command_refusal_hears_the_argument(pack, make):
    """The text after the command's word, as the command will get it. A
    handler with fewer parameters still answers."""
    ch = make("Cmdarg")
    assert hooks.command_refusal(ch, "say", merc.POS_RESTING, "hello") == ""
    told = pack(
        "@api.hook(api.hooks.command_refusal)\n"
        "def no(ch, command, argument):\n"
        "    told.append((command, argument))\n"
        "    return 'Not those words.' if argument.startswith('bad') else None\n"
    )
    pack(
        "@api.hook(api.hooks.command_refusal)\n"
        "def nor(ch, command):\n"
        "    return 'Not that.' if command == 'sit' else None\n",
        "b/two.py",
    )
    assert run(ch, "say  bad words here") == "Not those words.\n"
    assert run(ch, "'bad word") == "Not those words.\n"
    assert run(ch, "say good words") == "You say 'good words'\n"
    assert run(ch, "sit") == "Not that.\n"
    assert run(ch, "smile bad") == "Not those words.\n"
    assert told == [("say", "bad words here"), ("'", "bad word"), ("say", "good words"), ("", "bad")]


# --- deeds of the refusal hook -----------------------------------------------------


class _Playing:
    def __init__(self, ch):
        self.character = ch

    def is_connected(self, state):
        return state is nanny.con_playing


def test_transfer_asks_for_each(no, make, monkeypatch):
    imm, one, two = make("Cmdimm", level=60), make("Cmdone"), make("Cmdtwo")
    one.in_room.get(one)
    there = _room(3005)
    there.put(one)
    told = no("transfer")
    monkeypatch.setattr(merc, "descriptor_list", [_Playing(ch) for ch in (imm, one, two)])
    assert run(imm, "transfer cmdone") == "No transfer.\n" and one.in_room is there
    assert run(imm, "transfer all") == "No transfer.\nNo transfer.\n" and one.in_room is there
    assert told == [("transfer", one), ("transfer", one), ("transfer", two)]


def test_zap_and_brandish_ask_of_what_is_held(no, make):
    ch = make("Cmdzap")
    told = no("zap", "brandish")
    sword = spawn_item(SWORD, ch)
    ch.raw_equip(sword, "held")
    assert run(ch, "zap cmdzap") == "You can zap only with a wand.\n" and not told
    ch.raw_unequip(sword)
    wand = spawn_item(WAND, ch)
    ch.raw_equip(wand, "held")
    charges = wand.value[2]
    assert run(ch, "zap nobody") == "No zap.\n"  # before it looks for the target
    assert run(ch, "brandish") == "No brandish.\n"  # before it looks what the thing is
    assert told == [("zap", wand), ("brandish", wand)] and wand.value[2] == charges and ch.wait == 0
