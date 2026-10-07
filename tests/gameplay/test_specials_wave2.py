"""Wave 2 parity: spec_nasty's victim match and obj_cast_spell's killer flag.

Both bugs let the wrong character get attacked: spec_nasty's do_murder call
ran outside the victim-match check, and obj_cast_spell's killer-flag loop
compared a Living object to a raw instance id (always False), so it never
retaliated.
"""
import random

import pytest

from helpers import _room, make_pc, spawn_mob
from rom24 import fight, handler_magic, instance, merc, special

MOB_VNUM = 3068


@pytest.fixture
def limbo(booted_world):
    return _room(merc.ROOM_VNUM_LIMBO)


def test_spec_nasty_attacks_only_the_matched_victim(limbo):
    """A victim outside the level window must be left alone; only the PC
    inside (ch.level, ch.level + 10) gets backstabbed/murdered."""
    random.seed(1)
    bystander = make_pc(name="Bystander", room_vnum=merc.ROOM_VNUM_LIMBO, level=50)
    target = make_pc(name="Quarry", room_vnum=merc.ROOM_VNUM_LIMBO, level=15)
    mugger = spawn_mob(MOB_VNUM, limbo, level=10)
    mugger.position = merc.POS_STANDING

    try:
        assert special.spec_nasty(mugger) is True

        assert bystander.fighting is None
        assert bystander.hit == bystander.max_hit

        assert mugger.fighting == target or target.fighting == mugger
    finally:
        fight.stop_fighting(mugger, True)


def test_obj_cast_spell_killer_flag_makes_npc_attack_back(limbo):
    """Casting an offensive, non-damaging spell (blindness) at an NPC must
    still make the NPC retaliate via multi_hit, per stock obj_cast_spell."""
    random.seed(1)
    caster = make_pc(name="Zapper", room_vnum=merc.ROOM_VNUM_LIMBO, level=20)
    victim = spawn_mob(MOB_VNUM, limbo, level=10)
    victim.position = merc.POS_STANDING

    try:
        handler_magic.obj_cast_spell("blindness", 20, caster, victim, None)

        assert victim.fighting == caster
        assert caster.fighting == victim
    finally:
        fight.stop_fighting(victim, True)
        fight.stop_fighting(caster, True)
