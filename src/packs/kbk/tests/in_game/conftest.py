import pytest
from helpers import make_pc

from rom24 import instance, merc


@pytest.fixture
def players(booted_world):
    """players(name, ghost=False, **make_pc's): each is gone after the test."""
    made = []

    def make(name, ghost=False, level=50, **more):
        ch = make_pc(name=name, level=level, **more)
        ch.hit = ch.max_hit = ch.mana = ch.max_mana = ch.max_move = ch.move = 1000
        if ghost:
            ch.packs["kbk"].die_for_good("CON-DIE", 0)
        made.append(ch)
        return ch

    yield make
    for ch in made:
        if ch.instance_id in instance.characters:
            ch.fighting = None
            ch.position = merc.POS_STANDING
            ch.extract(True)


@pytest.fixture
def said():
    def said(ch):
        text = "".join(ch.captured)
        ch.captured.clear()
        return text

    return said
