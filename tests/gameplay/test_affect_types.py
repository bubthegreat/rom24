"""Affect types are spell names, never skill objects.

Stock ROM stores ``paf->type = sn``, an index into ``skill_table``. The port
indexes ``const.skill_table`` by spell name, so every affect type must be the
name string. Player casts and object casts (potions, scrolls) used to pass the
skill object instead. Those affects never wore off (``char_update`` crashed
looking them up), the player could not be saved (the object is not JSON), and
name checks such as ``cure poison`` missed them.
"""
from helpers import make_pc, spawn_item, spawn_mob, run
from rom24 import (
    const,
    fight,
    game_utils,
    handler_game,
    handler_magic,
    handler_pc,
    instance,
    merc,
    settings,
    special,
    update,
)

POTION_ARMOR = 3089  # midgaard "potion armor": [10, 'armor', '', '', '']
SCROLL_DETECT_EVIL = 7819  # valley of the elves scroll: [10, 'detect evil', ...]


def _sober_cleric(name):
    """A level 30 cleric. Sober, so a skill at 100% never fails its roll."""
    pc = make_pc(name=name, guild="cleric", level=30, room_vnum=3001)
    pc.condition[merc.COND_DRUNK] = 0
    return pc


def _armored_pc(name):
    """A cleric who has cast armor on himself."""
    pc = _sober_cleric(name)
    pc.learned["armor"] = 100
    pc.mana = 200
    run(pc, "cast armor")
    return pc


def test_cast_armor_stores_spell_name(booted_world, discord):
    pc = _armored_pc("Armorcaster")

    assert [paf.type for paf in pc.affected] == ["armor"]
    assert discord.drain() == []


def test_cast_armor_wears_off(booted_world, discord, monkeypatch):
    pc = _armored_pc("Armorfader")
    duration = pc.affected[0].duration
    monkeypatch.setattr(instance, "characters", {pc.instance_id: pc})

    # Duration ticks count it down to 0; the next tick removes it.
    for _ in range(duration + 1):
        monkeypatch.setattr(update, "save_number", 0)  # no autosave
        pc.timer = 0  # no idle void / autoquit
        update.char_update()

    assert pc.affected == []
    assert "You feel less armored.\n" in pc.captured
    assert discord.drain() == []


def test_player_with_spell_affect_saves(booted_world, discord, monkeypatch, tmp_path):
    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path))
    pc = _armored_pc("Armorsaver")

    pc.save(force=True)
    loaded = handler_pc.Pc.load("Armorsaver")

    assert [paf.type for paf in loaded.affected] == ["armor"]
    assert discord.drain() == []


def test_old_skill_object_type_loads_as_name(booted_world):
    """Defensive: an affect saved with a skill object type loads as its name."""
    key = "__class__/rom24.handler_game.AFFECT_DATA"
    spell = handler_game.AFFECT_DATA.from_json(
        {key: {"type": const.skill_table["armor"], "duration": 5}}, instance.from_json
    )
    item_af = handler_game.AFFECT_DATA.from_json(
        {key: {"type": -1, "duration": -1}}, instance.from_json
    )

    assert spell.type == "armor"
    assert item_af.type == -1


def test_quaffed_potion_stores_spell_name(booted_world, discord):
    pc = make_pc(name="Quaffer", level=30, room_vnum=3001)
    spawn_item(POTION_ARMOR, pc)

    run(pc, "quaff potion")

    assert [paf.type for paf in pc.affected] == ["armor"]
    assert discord.drain() == []


def test_recited_scroll_stores_spell_name(booted_world, discord, monkeypatch):
    pc = _sober_cleric("Reciter")
    pc.learned["scrolls"] = 100
    # Stock do_recite fails when number_percent() >= 20 + skill * 4/5, so at
    # 100% a roll of 100 still fails. Pin the roll: the session RNG state
    # here depends on test order.
    real = game_utils.number_range
    monkeypatch.setattr(
        game_utils, "number_range", lambda a, b: 1 if (a, b) == (1, 100) else real(a, b)
    )
    spawn_item(SCROLL_DETECT_EVIL, pc)

    run(pc, "recite scroll")

    assert [paf.type for paf in pc.affected] == ["detect evil"]
    assert discord.drain() == []


def test_cure_poison_removes_poison_spell(booted_world, discord, monkeypatch):
    """A snake bite (spec_poison casts 'poison') is cured by 'cure poison'."""
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    monkeypatch.setattr(handler_magic, "saves_dispel", lambda *a, **k: False)
    pc = _sober_cleric("Snakebit")
    pc.learned["cure poison"] = 100
    pc.mana = 200
    snake = spawn_mob(3068, pc.in_room, level=50)
    try:
        snake.fighting = pc
        snake.position = merc.POS_FIGHTING
        assert special.spec_poison(snake)
        assert [paf.type for paf in pc.affected] == ["poison"]

        out = run(pc, "cast 'cure poison'")
    finally:
        fight.stop_fighting(snake, True)
        snake.extract(True)

    assert "A warm feeling runs through your body." in out
    assert pc.affected == []
    assert not pc.is_affected(merc.AFF_POISON)
    assert discord.drain() == []


def test_spell_damage_message_uses_damage_noun(booted_world):
    """Stock dam_message names a spell by its noun_damage, not its name."""
    pc = make_pc(name="Toucher", level=30, room_vnum=3001)
    victim = make_pc(name="Touched", level=30, room_vnum=3001)

    fight.dam_message(pc, victim, 10, "chill touch", False)

    assert "chilling touch" in "".join(pc.captured)
