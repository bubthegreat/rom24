"""The prog triggers a pack may need that stock never uses: a mob's fight, a
mob's death that its prog stops, an object's entry, pulse and invoke. With no
prog, nothing changes and nothing is drawn."""

import logging

import pytest
from helpers import _room, corpse_in_room, make_pc, run, spawn_item, spawn_mob

from rom24 import fight, game_utils, handler_game, hooks, instance, merc, prog_triggers, special, update

SWORD = 3022
CITYGUARD = 3060


@pytest.fixture
def ch(booted_world):
    ch = make_pc(name="Moreprog", level=20)
    yield ch
    ch.extract(True)


def listen(monkeypatch, key, answer=None):
    heard = []

    def prog(ctx):
        heard.append(ctx)
        return answer

    monkeypatch.setitem(prog_triggers.PROGS.table, key, [(None, prog)])
    return heard


def test_a_mob_fights_with_its_prog_when_it_is_not_waiting(ch, monkeypatch):
    heard = listen(monkeypatch, ("fight", CITYGUARD))
    mob = spawn_mob(CITYGUARD, ch.in_room, level=1)
    monkeypatch.setitem(special.spec_table, "spec_guard", lambda mob: False)
    monkeypatch.setattr(fight, "multi_hit", lambda ch, victim, dt: None)
    fight.set_fighting(mob, ch)
    fight.set_fighting(ch, mob)
    monkeypatch.setattr(instance, "characters", {ch.instance_id: ch, mob.instance_id: mob})
    fight.violence_update()
    assert [(ctx.mob, ctx.victim, ctx.actor) for ctx in heard] == [(mob, ch, ch)]
    mob.wait = 3
    fight.violence_update()
    assert len(heard) == 1
    fight.stop_fighting(ch, True)
    monkeypatch.undo()
    mob.extract(True)


def test_a_mobs_prog_may_stop_its_death(ch, monkeypatch):
    heard = listen(monkeypatch, ("death", CITYGUARD), True)
    mob = spawn_mob(CITYGUARD, ch.in_room)
    fight.damage(ch, mob, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert [(ctx.mob, ctx.actor) for ctx in heard] == [(mob, ch)]
    assert mob.position == merc.POS_STANDING and corpse_in_room(ch.in_room) is None
    imm = make_pc(name="Moreimm", level=merc.MAX_LEVEL)
    run(imm, "slay guard")
    assert len(heard) == 2 and mob.instance_id in instance.characters
    imm.extract(True)
    fight.stop_fighting(mob, True)
    mob.extract(True)


def test_what_one_carries_enters_with_it_where_a_player_is(ch, monkeypatch):
    heard = listen(monkeypatch, ("object entry", SWORD))
    sword = spawn_item(SWORD, ch)
    ch.in_room.get(ch)
    _room(merc.ROOM_VNUM_TEMPLE).put(ch)
    said = run(ch, "south")
    assert ch.in_room.vnum == 3005, said
    assert [(ctx.actor, ctx.obj, ctx.room) for ctx in heard] == [(ch, sword, ch.in_room)]
    sword.extract()


def test_an_object_pulses_while_a_player_is_in_its_area(ch, monkeypatch):
    heard = listen(monkeypatch, ("object pulse", SWORD))
    carried, lying = spawn_item(SWORD, ch), spawn_item(SWORD, ch.in_room)
    prog_triggers.fire_pulses(True)
    assert sorted((ctx.obj.instance_id, ctx.actor, ctx.arg) for ctx in heard) == sorted(
        [(carried.instance_id, ch, "tick"), (lying.instance_id, None, "tick")]
    )
    heard.clear()
    area = ch.in_room.in_area
    players, area.player_chars = area.player_chars, []
    prog_triggers.fire_pulses(False)
    area.player_chars = players
    assert heard == []
    carried.extract()
    lying.extract()


def test_the_pulse_is_once_a_second_and_knows_the_tick(booted_world, monkeypatch):
    seen = []
    monkeypatch.setattr(prog_triggers, "fire_pulses", seen.append)
    for name in ("pulse_area", "pulse_npc", "pulse_violence", "pulse_music"):
        monkeypatch.setattr(update, name, 999)
    monkeypatch.setattr(update, "pulse_point", 2 * merc.PULSE_PER_SECOND + 1)
    monkeypatch.setattr(update, "pulse_second", 1)
    monkeypatch.setattr(update, "aggr_update", lambda: None)
    for _pulse in range(2 * merc.PULSE_PER_SECOND + 1):
        update.pulse_once()
    assert seen == [False, False, True]


def test_no_pulse_prog_draws_nothing(booted_world, monkeypatch):
    def no_draw(*args):
        raise AssertionError("a draw")

    monkeypatch.setattr(game_utils, "number_range", no_draw)
    prog_triggers.fire_pulses(True)


def test_an_invoke_prog_is_an_objects(booted_world, monkeypatch):
    monkeypatch.setattr(prog_triggers.PROGS, "table", dict(prog_triggers.PROGS.table))
    with pytest.raises(TypeError, match="an entry prog needs"):
        prog_triggers.on_entry()
    assert prog_triggers._vnum_of("fight", 5, None) == ("fight", 5)
    assert prog_triggers._vnum_of("fight", None, 5) == ("object fight", 5)


def test_a_location_the_engine_does_not_know(ch, monkeypatch, caplog):
    paf = handler_game.AFFECT_DATA(type="armor", location=99, modifier=3)
    with caplog.at_level(logging.ERROR):
        ch.affect_add(paf)
    assert "unknown location 99" in caplog.text
    caplog.clear()
    monkeypatch.setattr(hooks, "affect_location", lambda ch, location, modifier: location == 99)
    with caplog.at_level(logging.ERROR):
        ch.affect_strip("armor")
    assert "unknown location" not in caplog.text


def test_a_death_without_its_cry(ch):
    mob = spawn_mob(CITYGUARD, ch.in_room)
    fight.raw_kill(mob, cry=False)
    said = "".join(ch.captured)
    assert "death cry" not in said and corpse_in_room(ch.in_room) is not None
    corpse_in_room(ch.in_room).extract()
