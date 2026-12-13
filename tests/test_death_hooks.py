"""The engine's death asks kept_at_death of each affect of a dying player, and
tells character_dead after the corpse (rom24.hooks). With no pack, a death is
stock's: every affect goes."""

import pytest

from helpers import corpse_in_room, make_pc, spawn_mob

from rom24 import fight, handler_game, instance, merc, registry

CITYGUARD = 3060
HEAD = "from rom24 import api\ntold = []\n"


@pytest.fixture
def pack(booted_world, tmp_path):
    """pack(text): load a pack file. Gives back its `told` list."""
    sources = []

    def load(text, source="a/death.py"):
        path = tmp_path / source.replace("/", "_")
        path.write_text(HEAD + text)
        registry.load(str(path), source)
        sources.append(source)
        import sys

        return sys.modules[registry._module_name(source)].told

    yield load
    registry.change([], gone=sources)


@pytest.fixture
def dying(booted_world):
    ch = make_pc(name="Deathhook", level=10)
    ch.affect_add(handler_game.AFFECT_DATA(type="bless", duration=5, location=merc.APPLY_HITROLL, modifier=1))
    ch.affect_add(handler_game.AFFECT_DATA(type="armor", duration=5, location=merc.APPLY_AC, modifier=-20))
    mob = spawn_mob(CITYGUARD, ch.in_room)
    yield ch, mob
    for one in (ch, mob):
        one.fighting = None
        if one.instance_id in instance.characters:
            one.extract(True)


def test_stock_keeps_no_affect(dying):
    ch, mob = dying
    fight.damage(mob, ch, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert ch.affected == []


def test_a_pack_keeps_an_affect_and_hears_of_the_death(pack, dying):
    ch, mob = dying
    room = ch.in_room
    told = pack(
        "@api.hook(api.hooks.kept_at_death)\n"
        "def keep(victim, paf):\n"
        "    return True if paf.type == 'bless' else None\n"
        "@api.hook(api.hooks.character_dead)\n"
        "def dead(victim, killer):\n"
        "    told.append((victim, killer, bool(victim.affected)))\n"
    )
    fight.damage(mob, ch, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert [paf.type for paf in ch.affected] == ["bless"]
    assert told == [(ch, mob, True)]
    assert corpse_in_room(room) is not None


def test_a_pack_hears_one_is_dying_before_its_death_may_be_stopped(pack, dying):
    """hooks.dying comes first in fight.is_saved, before death_stopped."""
    ch, mob = dying
    told = pack(
        "@api.hook(api.hooks.dying)\n"
        "def dying(victim, killer):\n"
        "    told.append(('dying', victim, killer))\n"
        "@api.hook(api.hooks.death_stopped)\n"
        "def stopped(victim, killer):\n"
        "    told.append(('stopped', victim, killer))\n"
        "    return True\n"
    )
    fight.damage(mob, ch, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert told == [("dying", ch, mob), ("stopped", ch, mob)]
    assert ch.instance_id in instance.characters and corpse_in_room(ch.in_room) is None
