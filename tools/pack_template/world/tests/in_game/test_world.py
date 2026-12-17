"""The barebones world: it is this pack's alone, it has every room, object and
mob the engine names, and a new player can be made and play in it."""

from __future__ import annotations

import os
import socket
from typing import TYPE_CHECKING

import pytest

from rom24 import comm, fight, instance, merc, settings
from rom24.handler_pc import Pc
from rom24.miniboa.telnet import TelnetClient

if TYPE_CHECKING:
    from collections.abc import Callable, Iterator

    Player = Callable[..., Pc]

# What the engine puts characters in, makes, or falls back to.
ROOMS = {
    merc.ROOM_VNUM_LIMBO: "boot, and a player away from the game",
    merc.ROOM_VNUM_TEMPLE: "boot, recall, and a player with no room",
    merc.ROOM_VNUM_SCHOOL: "boot, and a new player",
    merc.ROOM_VNUM_CHAT: "an immortal with no room",
    3054: "a dead player (clan_table.json's hall)",
}
OBJECTS = {
    1: "money",
    2: "money",
    3: "money",
    4: "money",
    5: "money",
    10: "a mob's corpse",
    11: "a player's corpse",
    12: "death cry",
    13: "death cry",
    14: "death cry",
    15: "death cry",
    16: "death cry",
    17: "death cry",
    20: "create food",
    21: "continual light",
    22: "create spring",
    23: "floating disc",
    25: "portal and nexus",
    1001: "create rose",
    3162: "a new player's map",
    3703: "outfit",
    3704: "outfit",
    3716: "outfit",
    **dict.fromkeys((3700, 3701, 3702, 3718, 3719, 3720, 3721, 3722), "outfit (weapon_table.json)"),
}
MOBS = {merc.MOB_VNUM_FIDO: "a saved pet whose mob is gone"}


def test_the_world_is_this_packs(booted_world: object) -> None:
    """The world holds this pack's areas and no stock ones."""
    names = sorted(area.file_name for area in instance.area_templates.values())
    assert names == ["chat.are", "glade.are", "limbo.are", "school.are", "town.are"]


@pytest.mark.parametrize(
    ("vnum", "kind"), [*((v, "room") for v in ROOMS), *((v, "object") for v in OBJECTS), *((v, "mob") for v in MOBS)]
)
def test_what_the_engine_needs_is_there(booted_world: object, vnum: int, kind: str) -> None:
    """Each room, object and mob that the engine needs is in the world."""
    templates = {"room": instance.room_templates, "object": instance.item_templates, "mob": instance.npc_templates}[
        kind
    ]
    assert vnum in templates


@pytest.fixture
def connection(booted_world: object, monkeypatch: pytest.MonkeyPatch) -> Iterator[tuple[TelnetClient, socket.socket]]:
    """A new connection at the name prompt, as the game loop makes one."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    open(os.path.join(settings.PLAYER_DIR, "someone"), "w").close()  # not the first player: no implementor
    ours, theirs = socket.socketpair()
    theirs.setblocking(False)
    d = TelnetClient(ours, ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    yield d, theirs
    ours.close()
    theirs.close()


def _type(d: TelnetClient, other_end: socket.socket, line: str) -> str:
    """One line in, through the game loop's input and output passes."""
    d.command_list.append(line)
    d.cmd_ready = True
    comm.process_input()
    comm.process_output_pass()
    d.socket_send()
    text = b""
    while True:
        try:
            text += other_end.recv(65536)
        except BlockingIOError:
            return text.decode("cp1252", "replace")


def test_a_new_player_starts_in_the_school(connection: tuple[TelnetClient, socket.socket]) -> None:
    """A new player goes through creation and starts in the school, can use the pack's hello command, and can walk
    to the temple.
    """
    d, other_end = connection
    for line in ("Newbie", "y", "secret1", "secret1", "sprite", "f", "druid", "n", "n", "mace", ""):
        _type(d, other_end, line)
    ch = d.character
    assert isinstance(ch, Pc) and ch.in_room is not None
    assert ch.in_room.vnum == merc.ROOM_VNUM_SCHOOL
    assert "Hello, everyone!" in _type(d, other_end, "hello")
    assert "The Temple" in _type(d, other_end, "down")
    _type(d, other_end, "quit")


def test_a_dead_player_wakes_by_the_altar(player: Player) -> None:
    """A player who dies wakes by the altar."""
    ch = player("Mortal", level=5)
    fight.raw_kill(ch)
    assert ch.in_room is not None and ch.in_room.vnum == 3054
