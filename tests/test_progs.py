"""The prog trigger system fires area progs with a curated ctx.

Wave-4 Task 2 (owner ruling 2026-10-12, backlog item 4) removed the demo
progs the port used to ship on the Midgaard wizard (mob vnum 3000). These
tests no longer rely on any shipped area's progs: each one registers its own
throwaway handler with ``monkeypatch.setitem`` on the registry dict, so the
registration is undone after the test, and tests the trigger mechanism
itself rather than any particular area's content.
"""
from rom24 import instance, merc, object_creator, prog_triggers


def _spawn(vnum, room):
    mob = object_creator.create_mobile(instance.npc_templates[vnum])
    mob.position = merc.POS_STANDING
    room.put(mob)
    return mob


def _room():
    room_id = instance.instances_by_room[merc.ROOM_VNUM_SCHOOL][0]
    return instance.global_instances[room_id]


def test_speech_prog_fires_on_keyword(booted_world, monkeypatch):
    room = _room()
    mob = _spawn(3001, room)
    said = []
    mob.do_say = lambda text: said.append(text)

    def _handler(ctx):
        ctx.say("Greetings, traveller.")

    monkeypatch.setitem(prog_triggers.PROGS.table, ("speech", mob.vnum), [("hello", _handler)])

    speaker = _spawn(3002, room)
    prog_triggers.fire_speech(mob, speaker, "hello there", room)

    assert said, "speech prog did not fire"


def test_speech_prog_ignores_other_keywords(booted_world, monkeypatch):
    room = _room()
    mob = _spawn(3001, room)
    said = []
    mob.do_say = lambda text: said.append(text)

    def _handler(ctx):
        ctx.say("Greetings, traveller.")

    monkeypatch.setitem(prog_triggers.PROGS.table, ("speech", mob.vnum), [("hello", _handler)])

    prog_triggers.fire_speech(mob, mob, "goodbye", room)
    assert not said, "speech prog fired on a non-matching keyword"


def test_greet_prog_registered(booted_world, monkeypatch):
    room = _room()
    mob = _spawn(3001, room)
    fired = []
    monkeypatch.setitem(prog_triggers.PROGS.table, ("greet", mob.vnum), [(None, lambda ctx: fired.append(1))])
    enterer = _spawn(3002, room)
    prog_triggers.fire_greet(mob, enterer, room)  # must not raise
    assert fired


def test_give_prog_fires(booted_world, monkeypatch):
    room = _room()
    mob = _spawn(3001, room)
    said = []
    monkeypatch.setitem(
        prog_triggers.PROGS.table, ("give", mob.vnum), [(None, lambda ctx: said.append("gift, thanks"))]
    )
    giver = _spawn(3002, room)
    prog_triggers.fire_give(mob, giver, None, room)
    assert said and "gift" in said[0].lower()


def test_death_prog_fires(booted_world, monkeypatch):
    room = _room()
    mob = _spawn(3001, room)
    fired = []
    monkeypatch.setitem(prog_triggers.PROGS.table, ("death", mob.vnum), [(None, lambda ctx: fired.append(1))])
    killer = _spawn(3002, room)
    prog_triggers.fire_death(mob, killer, room)  # must not raise
    assert fired


def test_random_prog_only_fires_for_registered_vnum(booted_world, monkeypatch):
    room = _room()
    # A mob with no random prog registered: fire_random is a no-op, no raise.
    plain = _spawn(3001, room)
    prog_triggers.fire_random(plain)

    # A mob with one registered: firing must not raise.
    registered = _spawn(3002, room)
    fired = []
    monkeypatch.setitem(
        prog_triggers.PROGS.table, ("random", registered.vnum), [(None, lambda ctx: fired.append(1))]
    )
    prog_triggers.fire_random(registered)
    assert fired
