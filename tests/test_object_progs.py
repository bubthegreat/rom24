"""Objects have progs (rom24.prog_triggers), and some stop what would happen."""

import pytest
from helpers import _room, corpse_in_room, make_pc, run, spawn_item, spawn_mob

from rom24 import fight, handler_game, instance, merc, prog_triggers, special
from rom24.flags import AffectFlag

SWORD = 3022
CITYGUARD = 3060
CLUB = 3023


@pytest.fixture
def prog(booted_world, monkeypatch):
    """prog(trigger, answer): put a prog on the sword; gives what it heard."""

    def put(trigger, answer=None, keyword=None):
        heard = []

        def listen(ctx):
            heard.append((ctx.actor, ctx.obj, ctx.arg))
            return answer

        monkeypatch.setitem(prog_triggers.PROGS.table, ("object " + trigger, SWORD), [(keyword, listen)])
        return heard

    return put


@pytest.fixture
def ch(booted_world):
    ch = make_pc(name="Objprog", level=20)
    yield ch
    ch.extract(True)


def test_wear_remove_and_get(prog, ch):
    worn, removed, got = prog("wear"), prog("remove"), prog("get")
    sword = spawn_item(SWORD, ch.in_room)
    run(ch, "get sword")
    assert got == [(ch, sword, "")] and worn == []
    run(ch, "wield sword")
    assert worn == [(ch, sword, "")] and removed == []
    run(ch, "remove sword")
    assert removed == [(ch, sword, "")]


def test_a_sacrifice_can_be_stopped(prog, ch):
    stopped = prog("sacrifice", True)
    sword = spawn_item(SWORD, ch.in_room)
    run(ch, "sacrifice sword")
    assert stopped == [(ch, sword, "")] and sword.in_room is ch.in_room
    prog("sacrifice", None)
    run(ch, "sacrifice sword")
    assert sword.instance_id not in instance.items


def test_a_death_can_be_stopped(prog, ch):
    """Before the experience is lost and the corpse is made."""
    saved = prog("death", True)
    sword = spawn_item(SWORD, ch)
    mob = spawn_mob(CITYGUARD, ch.in_room)
    ch.exp = before = 90000
    fight.damage(mob, ch, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert saved == [(ch, sword, "")]
    assert ch.position == merc.POS_STANDING and ch.exp == before
    assert corpse_in_room(ch.in_room) is None
    prog("death", False)
    ch.hit = 10
    fight.damage(mob, ch, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    corpse = corpse_in_room(_room(merc.ROOM_VNUM_SCHOOL))
    assert corpse is not None and ch.exp < before
    corpse.extract()
    mob.extract(True)


def test_each_round_of_a_fight(prog, ch, monkeypatch):
    heard = prog("fight")
    sword = spawn_item(SWORD, ch)
    mob = spawn_mob(CITYGUARD, ch.in_room, level=1)
    monkeypatch.setitem(special.spec_table, "spec_guard", lambda mob: False)
    mob.hit = mob.max_hit = 30000
    fight.set_fighting(ch, mob)
    monkeypatch.setattr(instance, "characters", {ch.instance_id: ch, mob.instance_id: mob})
    fight.violence_update()
    fight.violence_update()
    assert heard == [(ch, sword, "")] * 2
    fight.stop_fighting(ch, True)
    monkeypatch.undo()
    mob.extract(True)


def test_speech_reaches_what_one_carries_and_what_lies_there(prog, ch):
    heard = prog("speech", keyword="home")
    other = make_pc(name="Objother")
    mine, floor, theirs = spawn_item(SWORD, ch), spawn_item(SWORD, ch.in_room), spawn_item(SWORD, other)
    run(ch, "say Take me HOME")
    run(ch, "say no")
    assert heard == [(ch, mine, "Take me HOME"), (ch, floor, "Take me HOME")]
    assert theirs.instance_id in other.inventory
    other.extract(True)
    floor.extract()


def test_a_mob_and_an_object_of_one_vnum_are_apart(booted_world):
    with pytest.raises(TypeError, match="a death prog needs the vnum of a mob or of an object"):
        prog_triggers.on_death()
    with pytest.raises(TypeError, match="speech prog needs"):
        prog_triggers.on_speech(mob=1, obj=1)
    assert prog_triggers._vnum_of("death", 5, None) != prog_triggers._vnum_of("death", None, 5)


def test_the_killer_is_paid_before_a_death_is_stopped(prog, ch, monkeypatch):
    """KBK fight.c 1840-1863: group_gain, then raw_kill, which asks the prog."""
    monkeypatch.setattr(fight, "is_safe", lambda ch, victim: False)
    prog("death", True)
    spawn_item(SWORD, ch)
    killer = make_pc(name="Objkiller", level=20)
    before = killer.exp
    fight.damage(killer, ch, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert ch.position == merc.POS_STANDING
    assert "experience points" in "".join(killer.captured) and killer.exp != before
    fight.stop_fighting(killer, True)
    killer.extract(True)


def test_a_slay_asks_the_object_too(prog, ch):
    """KBK act_wiz.c do_slay calls raw_kill."""
    saved = prog("death", True)
    sword = spawn_item(SWORD, ch)
    imm = make_pc(name="Objimm", level=merc.MAX_LEVEL)
    run(imm, "slay objprog")
    assert saved == [(ch, sword, "")] and ch.position == merc.POS_STANDING and corpse_in_room(ch.in_room) is None
    imm.extract(True)


def test_a_prog_may_kill_the_mob_that_gets(ch, monkeypatch):
    mob = spawn_mob(CITYGUARD, ch.in_room)
    items = [spawn_item(vnum, ch.in_room) for vnum in (CLUB, SWORD)]
    for vnum in (CLUB, SWORD):
        monkeypatch.setitem(
            prog_triggers.PROGS.table, ("object get", vnum), [(None, lambda ctx: ctx.actor.extract(True))]
        )
    mob.do_get("all")
    assert mob.instance_id not in instance.characters
    assert sum(item.in_room is ch.in_room for item in items) == 1  # the other went with the mob


def test_a_prog_may_move_the_one_who_gets_or_sacrifices(ch, monkeypatch):
    """The command goes on with the object where it lies."""

    def away(ctx):
        ctx.actor.in_room.get(ctx.actor)
        _room(merc.ROOM_VNUM_TEMPLE).put(ctx.actor)

    first, second = spawn_item(CLUB, ch.in_room), spawn_item(SWORD, ch.in_room)
    lies = [
        instance.items[number].vnum for number in ch.in_room.items if number in (first.instance_id, second.instance_id)
    ]
    here = ch.in_room
    monkeypatch.setitem(prog_triggers.PROGS.table, ("object get", lies[0]), [(None, away)])
    run(ch, "get all")
    assert ch.in_room.vnum == merc.ROOM_VNUM_TEMPLE
    assert {first.instance_id, second.instance_id} <= set(ch.inventory)
    ch.get(second)
    ch.in_room.put(second)
    monkeypatch.setitem(
        prog_triggers.PROGS.table,
        ("object sacrifice", SWORD),
        [(None, lambda ctx: (ctx.actor.in_room.get(ctx.actor), here.put(ctx.actor))[:0])],
    )
    run(ch, "sacrifice sword")
    assert second.instance_id not in instance.items and ch.in_room is here


# --- what a race shrugs off ---------------------------------------------------------


def test_a_race_shrugs_off_poison_plague_and_blindness(ch, monkeypatch):
    from rom24 import const, handler_magic, update

    asked = []

    class Undead(const.PcRace):
        def shrugs_off(self, ch, skill, tick=False):
            asked.append((skill, tick))
            return True

    elf = const.race_table["elf"]
    undead = Undead.model_validate(dict(elf))
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    victim = make_pc(name="Objlich", race="elf")
    for race, hurt in ((undead, False), (elf, True)):
        monkeypatch.setitem(const.race_table, "elf", race)
        for skill in ("poison", "blindness"):
            const.skill_table[skill].spell_fun(skill, 20, ch, victim, merc.TARGET_CHAR)
            assert any(af.type == skill for af in victim.affected) is hurt, skill
    assert asked == [("poison", False), ("blindness", False)]
    del asked[:], victim.affected[:]
    victim.affected_by = AffectFlag(0)
    for skill, flag in (("plague", AffectFlag.PLAGUE), ("poison", AffectFlag.POISON)):
        for race, hurt in ((undead, False), (elf, True)):
            monkeypatch.setitem(const.race_table, "elf", race)
            victim.hit = victim.max_hit = 500
            victim.affect_add(
                handler_game.AFFECT_DATA(type=skill, level=40, duration=9, location=merc.APPLY_NONE, bitvector=flag)
            )
            del victim.captured[:]
            with monkeypatch.context() as only:
                only.setattr(instance, "characters", {victim.instance_id: victim})
                update.char_update()
            assert ("suffer" in "".join(victim.captured) or "agony" in "".join(victim.captured)) is hurt, skill
            victim.affect_strip(skill)
    assert asked == [("plague", True), ("poison", True)]
    victim.extract(True)
