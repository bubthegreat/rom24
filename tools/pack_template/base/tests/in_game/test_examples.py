"""Each example of the pack works in a running game. Change these tests as the
examples become your game."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from rom24 import const, hooks, instance, loading, object_creator, packs, state_checks
from rom24.handler_npc import Npc

if TYPE_CHECKING:
    from collections.abc import Callable

    import pytest

    from rom24.handler_pc import Pc
    from rom24.handler_room import Room

    Player = Callable[..., Pc]
    Run = Callable[[Pc, str], str]

GLADE, POOL, SPRITE, ACORN = 60000, 60001, 60000, 60000


def _room(vnum: int) -> Room:
    return instance.rooms[instance.instances_by_room[vnum][0]]


def test_the_pack_is_on_and_loaded_whole(player: Player) -> None:
    """The pack is switched on and every file of it loaded."""
    assert "__PACK__" in packs.running
    assert not [source for source in loading.report.failed if source.startswith("__PACK__/")]


def test_the_command(player: Player, run: Run) -> None:
    """The hello command greets the room, or a named player, and the others in the room see it."""
    ch = player("Greeter", room_vnum=GLADE)
    other = player("Watcher", room_vnum=GLADE)
    assert "Hello, everyone! This is the __PACK__ pack." in run(ch, "hello")
    assert "Hello, Watcher!" in run(ch, "hello Watcher")
    assert "Greeter waves hello." in "".join(getattr(other, "captured", []))  # make_pc keeps what is sent


def test_the_hook_marks_a_sprite_only(player: Player, run: Run) -> None:
    """The marks hook shows (Sprite) before a sprite's name, and nothing before anyone else's."""
    viewer = player("Viewer", room_vnum=GLADE)
    player("Pixie", race="sprite", room_vnum=GLADE)
    assert "(Sprite) " in run(viewer, "look")
    assert hooks.marks(viewer) == ""


def test_the_listener_logs_a_death(player: Player, run: Run, caplog: pytest.LogCaptureFixture) -> None:
    """The death listener writes a log line when a mob is slain."""
    caplog.set_level(logging.INFO)
    imm = player("Slayer", level=60, room_vnum=GLADE)
    _room(GLADE).put(object_creator.create_mobile(instance.npc_templates[SPRITE]))
    run(imm, "slay sprite")
    assert "__PACK__: sprite glade was killed by Slayer" in caplog.text


def test_the_race(player: Player) -> None:
    """The sprite race can be picked, and it shrugs off sleep but not blindness."""
    assert "sprite" in const.races_to_pick()
    ch = player("Pixie", race="sprite")
    assert ch.race.shrugs_off(ch, "sleep")
    assert not ch.race.shrugs_off(ch, "blindness")


def test_the_class(player: Player) -> None:
    """The druid class has the glimmer spell and the mace skill at level 1, and the druid groups have the costs set."""
    druid = const.guild_table["druid"]
    assert druid.level_of(const.skill_table["glimmer"]) == 1
    assert druid.level_of(const.skill_table["mace"]) == 1
    assert druid.cost_of(const.group_table["druid default"]) == 40
    assert "glimmer" in const.group_table["druid basics"].spells


def test_the_spell(player: Player, run: Run) -> None:
    """A druid can cast glimmer on itself, and is then affected by it."""
    ch = player("Caster", guild="druid", level=10)
    ch.learned["glimmer"] = 100
    ch.mana = ch.max_mana = 100
    run(ch, "cast glimmer")
    assert state_checks.is_affected(ch, "glimmer")


def test_the_area_and_its_resets(player: Player) -> None:
    """The pack's area is loaded, with its rooms, the sprite in the pool and the acorn in the glade."""
    assert {GLADE, POOL} <= instance.room_templates.keys()
    pool = _room(POOL)
    assert any(isinstance(mob := instance.characters[who], Npc) and mob.vnum == SPRITE for who in pool.people)
    assert any(instance.items[what].vnum == ACORN for what in _room(GLADE).items)


def test_the_prog(player: Player, run: Run) -> None:
    """The room program greets the player who walks north."""
    ch = player("Walker", room_vnum=GLADE)
    assert "Welcome to the glade, Walker." in run(ch, "north")
