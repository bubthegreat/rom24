"""What a pack may add that stock never uses: a place to wear things
(api.wear_slot), and a mob's attack, move and pulse progs and the other one of
an object's prog (whom it is given to). With none of them, nothing changes."""

import pytest
from helpers import _room, make_pc, run, spawn_item, spawn_mob

from rom24 import equipment, fight, flags, handler_pc, hooks, instance, merc, prog_triggers, registry, special, update
from rom24.flags import ActFlag, WearFlag

SWORD = 3022
CITYGUARD = 3060
TAIL = """from rom24 import api
TAIL = api.flag(api.WearFlag, "tail", 1 << 20)
api.wear_slot("tail", TAIL, "<worn on tail>      ", "You wear $p on your tail.", "$n wears $p on $s tail.", armor=2)
"""


@pytest.fixture
def tail_pack(booted_world, tmp_path, monkeypatch):
    """A pack that adds a tail to wear things on. It is gone after the test."""
    monkeypatch.setattr(flags, "_names", {family: dict(held) for family, held in flags._names.items()})
    monkeypatch.setattr(flags, "_unsettable", dict(flags._unsettable))
    path = tmp_path / "tail.py"
    path.write_text(TAIL)
    registry.load(str(path), "a/tail.py")
    yield WearFlag(1 << 20)
    registry.unload("a/tail.py")


@pytest.fixture
def ch(booted_world):
    ch = make_pc(name="Wearslot", level=20)
    yield ch
    if ch.instance_id in instance.characters:
        ch.extract(True)


def _tail_armor(ch, flag):
    item = spawn_item(SWORD, ch)
    item.item_type = merc.ITEM_ARMOR
    item.value = [5, 5, 5, 5, 0]
    item.wear_flags = WearFlag.TAKE | flag
    return item


def test_without_a_pack_the_places_are_stocks(ch):
    assert "tail" not in ch.equipped and "tail" not in merc.eq_slot_strings
    assert hooks.armor_times("tail") == 0


def test_a_packs_place_is_worn_listed_and_counts_its_armor(tail_pack):
    ch = make_pc(name="Wearslot", level=20)
    assert "tail" in ch.equipped and merc.eq_slot_strings["tail"] == "<worn on tail>      "
    item = _tail_armor(ch, tail_pack)
    armor = list(ch.armor)
    assert run(ch, "wear sword") == "You wear a long sword on your tail.\n"
    assert ch.get_eq("tail") is item and item.equipped_to == "tail"
    assert ch.armor == [value - 10 for value in armor[:3]] + [armor[3] - 10]
    assert "<worn on tail>      a long sword" in run(ch, "equipment")
    assert run(ch, "remove sword") == "You stop using a long sword.\n" and ch.armor == armor
    ch.extract(True)


def test_what_is_worn_there_is_saved(tail_pack):
    ch = make_pc(name="Wearsave", level=20)
    item = _tail_armor(ch, tail_pack)
    ch.wear_obj(item, True)
    ch.save(force=True)
    ch.extract(True)
    back = handler_pc.Pc.load("Wearsave")
    worn = back.equipped["tail"]
    assert worn is not None and instance.items[worn].vnum == SWORD
    back._environment = None
    _room(merc.ROOM_VNUM_TEMPLE).put(back)
    back.extract(True)


def test_the_place_goes_with_its_pack(booted_world, tmp_path, monkeypatch):
    monkeypatch.setattr(flags, "_names", {family: dict(held) for family, held in flags._names.items()})
    monkeypatch.setattr(flags, "_unsettable", dict(flags._unsettable))
    path = tmp_path / "tail.py"
    path.write_text(TAIL)
    registry.load(str(path), "a/tail.py")
    assert "tail" in equipment.PLACES.table and "tail" in merc.eq_slot_strings
    registry.unload("a/tail.py")
    assert "tail" not in equipment.PLACES.table and "tail" not in merc.eq_slot_strings


def listen(monkeypatch, key, answer=None):
    heard = []

    def prog(ctx):
        heard.append(ctx)
        return answer

    monkeypatch.setitem(prog_triggers.PROGS.table, key, [(None, prog)])
    return heard


def test_a_mob_hears_who_starts_to_fight_it(ch, monkeypatch):
    heard = listen(monkeypatch, ("attack", CITYGUARD))
    mob = spawn_mob(CITYGUARD, ch.in_room)
    fight.set_fighting(ch, mob)
    assert [(ctx.mob, ctx.actor) for ctx in heard] == [(mob, ch)]
    fight.set_fighting(mob, ch)  # a player has no attack prog
    assert len(heard) == 1
    fight.stop_fighting(ch, True)
    mob.extract(True)


@pytest.mark.parametrize("answer", [True, None])
def test_a_mob_may_keep_a_player_in(ch, monkeypatch, answer):
    heard = listen(monkeypatch, ("move", CITYGUARD), answer)
    ch.in_room.get(ch)
    temple = _room(merc.ROOM_VNUM_TEMPLE)
    temple.put(ch)
    mob = spawn_mob(CITYGUARD, temple)
    move = ch.move
    run(ch, "south")
    assert [(ctx.mob, ctx.actor, ctx.arg, ctx.room) for ctx in heard] == [(mob, ch, "south", temple)]
    assert (ch.in_room is temple) is bool(answer) and (ch.move == move) is bool(answer)
    mob.extract(True)


def test_a_mob_that_moves_is_not_kept(ch, monkeypatch):
    heard = listen(monkeypatch, ("move", CITYGUARD), True)
    temple = _room(merc.ROOM_VNUM_TEMPLE)
    keeper, walker = spawn_mob(CITYGUARD, temple), spawn_mob(CITYGUARD, temple)
    from rom24 import handler_ch

    handler_ch.move_char(walker, merc.DIR_SOUTH, False)
    assert heard == [] and walker.in_room is not temple
    keeper.extract(True)
    walker.extract(True)


def test_a_mob_pulses_while_it_stands_where_a_player_is(ch, monkeypatch):
    heard = listen(monkeypatch, ("pulse", CITYGUARD))
    mob = spawn_mob(CITYGUARD, ch.in_room)
    monkeypatch.setitem(special.spec_table, "spec_guard", lambda mob: False)
    monkeypatch.setattr(instance, "characters", {ch.instance_id: ch, mob.instance_id: mob})
    update.npc_update()
    assert [ctx.mob for ctx in heard] == [mob]
    mob.position = merc.POS_RESTING
    update.npc_update()
    assert len(heard) == 1
    mob.position = merc.POS_STANDING
    monkeypatch.setattr(mob.in_area, "player_chars", [])
    monkeypatch.setattr(mob.in_area, "empty", False)
    update.npc_update()
    assert len(heard) == 1
    mob.act |= ActFlag.UPDATE_ALWAYS
    update.npc_update()
    assert len(heard) == 2
    monkeypatch.undo()
    mob.extract(True)


def test_an_objects_prog_hears_whom_it_is_given_to(ch, monkeypatch):
    heard = listen(monkeypatch, ("object give", SWORD))
    sword = spawn_item(SWORD, ch)
    mob = spawn_mob(CITYGUARD, ch.in_room)
    prog_triggers.fire_object("give", sword, ch, victim=mob)
    assert [(ctx.actor, ctx.victim, ctx.obj) for ctx in heard] == [(ch, mob, sword)]
    mob.extract(True)


def test_the_new_triggers_key_their_progs(monkeypatch):
    monkeypatch.setattr(prog_triggers.PROGS, "table", {})

    def prog(ctx):
        return None

    prog_triggers.on_give(obj=SWORD)(prog)
    prog_triggers.on_give(CITYGUARD)(prog)
    prog_triggers.on_pulse(mob=CITYGUARD)(prog)
    prog_triggers.on_pulse(obj=SWORD)(prog)
    prog_triggers.on_attack(CITYGUARD)(prog)
    prog_triggers.on_move(CITYGUARD)(prog)
    assert set(prog_triggers.PROGS.table) == {
        ("object give", SWORD),
        ("give", CITYGUARD),
        ("pulse", CITYGUARD),
        ("object pulse", SWORD),
        ("attack", CITYGUARD),
        ("move", CITYGUARD),
    }


def test_a_reset_puts_a_mobs_thing_on_a_packs_place(tail_pack):
    """An "E" reset may name a pack's place (area_files.ResetRow.slot); its
    arg3 then is not read. Stock's resets name none."""
    from rom24 import area_files, db, world_classes

    assert area_files.dump(area_files.ResetRow(command="E", arg1=SWORD, arg2=-1, arg3=0)) == {
        "command": "E",
        "arg1": SWORD,
        "arg2": -1,
        "arg3": 0,
    }
    mob = spawn_mob(CITYGUARD, _room(merc.ROOM_VNUM_TEMPLE))
    for slot in list(mob.equipped):
        if mob.equipped[slot]:
            mob.unequip(slot, silent=True)
    mob.equipped["tail"] = None  # its template was made before the test's pack; a booted pack's template has it
    reset = world_classes.Reset(command="E", arg1=SWORD, arg2=-1, arg3=0, slot="tail")
    db.g_e_reset(reset, True, 1, mob)
    worn = mob.get_eq("tail")
    assert worn is not None and worn.vnum == SWORD and mob.get_eq("light") is None
    mob.extract(True)


def _anti_good_reset(monkeypatch, mob):
    from rom24 import db, world_classes

    template = instance.item_templates[SWORD]
    monkeypatch.setattr(template, "extra_flags", template.extra_flags | flags.ExtraFlag.ANTI_GOOD)
    for slot in list(mob.equipped):
        if mob.equipped[slot]:
            mob.unequip(slot, silent=True)
    db.g_e_reset(world_classes.Reset(command="E", arg1=SWORD, arg2=-1, arg3=merc.WEAR_WIELD), True, 1, mob)


def test_a_resets_zap_is_stocks_alignment(booted_world, monkeypatch):
    """Stock db.c reset_room calls equip_char: good is 350 and up. A mob of
    100 wears the anti-good sword; one of 350 is zapped and drops it."""
    mob = spawn_mob(CITYGUARD, _room(merc.ROOM_VNUM_TEMPLE))
    mob.alignment = 100
    _anti_good_reset(monkeypatch, mob)
    assert mob.get_eq("main_hand") is not None
    mob.alignment = 350
    _anti_good_reset(monkeypatch, mob)
    assert mob.get_eq("main_hand") is None
    mob.extract(True)


def test_a_pack_may_equip_a_resets_thing_by_its_rule(booted_world, monkeypatch, tmp_path):
    """hooks.equip_char: a pack's answer puts the reset's thing on its way."""
    import sys

    path = tmp_path / "rule.py"
    path.write_text(
        "from rom24 import api\nasked = []\n"
        "@api.hook(api.hooks.equip_char)\n"
        "def rule(ch, obj, slot):\n"
        "    asked.append((ch, obj.vnum, slot))\n"
        "    return True\n"
    )
    registry.load(str(path), "a/rule.py")
    try:
        mob = spawn_mob(CITYGUARD, _room(merc.ROOM_VNUM_TEMPLE))
        _anti_good_reset(monkeypatch, mob)
        asked = sys.modules[registry._module_name("a/rule.py")].asked
        assert asked == [(mob, SWORD, "main_hand")] and mob.get_eq("main_hand") is None
        mob.extract(True)
    finally:
        registry.change([], gone=["a/rule.py"])
