"""Faults that tools/exercise.py found by playing every command, spell, room,
mob and object of KBK as immortals."""

import logging

from helpers import run

from rom24 import merc


def _errors(caplog):
    return [r for r in caplog.records if r.levelno >= logging.ERROR]


def test_create_rose_without_a_rose_in_the_world(players, caplog):
    """KBK's create rose (level 53, immortals only) makes object 1001, which
    KBK's world lacks (it is in air.are, which KBK's area.lst leaves out).
    KBK's create_object(NULL) ends the game; here the spell raised a
    KeyError. Now the caster is told, and the log gets a warning, no error."""
    imm = players("Exrose", level=merc.MAX_LEVEL)
    imm.learned["create rose"] = 100
    with caplog.at_level(logging.WARNING):
        told = run(imm, "cast 'create rose'")
    assert _errors(caplog) == []
    assert "rose" in told.lower()
    assert not [item for item in imm.inventory if "rose" in str(item)]


def test_create_fire_elemental_without_its_mob_in_the_world(players, caplog):
    """KBK moremagic.c 2088: conjure fire elemental makes mob 28025, which no
    KBK area has (28025 is an object in obsidian.are). KBK's create_mobile(NULL)
    ends the game; here the spell logged an ERROR. Now the caster is told, and
    the log gets a warning, no error."""
    imm = players("Exfire", level=merc.MAX_LEVEL)
    victim = players("Exfiretarget")
    imm.learned["conjure fire elemental"] = 100
    with caplog.at_level(logging.WARNING):
        told = run(imm, f"cast 'conjure fire elemental' {victim.name}")
    assert _errors(caplog) == []
    assert "elemental" in told.lower()
    assert not [mob for mob in victim.in_room.people if "elemental" in str(mob).lower()]
