"""What the tests of the pack in the game share."""

from __future__ import annotations

import importlib
from typing import TYPE_CHECKING, cast

import pytest

from rom24 import instance, merc

if TYPE_CHECKING:
    from collections.abc import Callable, Iterator
    from types import ModuleType

    from rom24.handler_pc import Pc

# The engine's test helpers (tests/gameplay/helpers.py): its conftest puts them
# on sys.path. make_pc(name, guild, race, room_vnum, level) makes a player whose
# output is kept; run(ch, "a command") gives what that command sent.
helpers = importlib.import_module("helpers")


@pytest.fixture
def player(booted_world: ModuleType) -> Iterator[Callable[..., Pc]]:
    """player(name, **make_pc's): each is gone after the test."""
    made: list[Pc] = []

    def make(name: str = "Tester", **more: object) -> Pc:
        ch = cast("Pc", helpers.make_pc(name=name, **more))
        made.append(ch)
        return ch

    yield make
    for ch in made:
        if ch.instance_id in instance.characters:
            ch.fighting = None
            ch.position = merc.POS_STANDING
            ch.extract(True)


@pytest.fixture
def run() -> Callable[[Pc, str], str]:
    """run(ch, "a command"): what the command sent to ch."""
    return cast("Callable[[Pc, str], str]", helpers.run)
