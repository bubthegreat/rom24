"""Task 19 fix round 1: skill groups, gain, and the creation skill picker.

Stock references: skills.c (group_add, group_remove, gn_add, gn_remove,
group_lookup, do_gain, do_groups, parse_gen_groups, list_group_costs),
magic.c (skill_lookup), save.c (fread_char "Gr": gn_add for every saved
group), const.c (skill_table row 0, "reserved", has a NULL spell_fun),
database/write (tabledump writes the tables back to JSON).
"""

import json

from helpers import make_pc, run, spawn_mob
from test_new_character_login import _creation, _type, new_login  # noqa: F401

from rom24 import comm, const, handler_pc, instance, merc, nanny
from rom24.database.tracker import tables
from rom24.database.write import write_tables
from rom24.flags import ActFlag, AffectFlag

# --- group_add / group_remove -------------------------------------------------


def test_group_remove_of_a_skill_name_never_removes_a_group(booted_world):
    """Stock group_remove returns as soon as skill_lookup finds the skill,
    learned or not. The port fell through to the group lookup, now a prefix
    match, so removing "heal" removed the whole "healing" group."""
    pc = make_pc(name="Sgremover", guild="cleric")
    pc.group_add("healing", False)
    del pc.learned["heal"]

    pc.group_remove("heal")

    assert "healing" in pc.group_known
    assert "cure light" in pc.learned


def test_group_add_charges_points_only_the_first_time(booted_world):
    """Stock group_add adds the rating to points only when it first marks
    the skill learned or the group known."""
    pc = make_pc(name="Sgpoints", guild="warrior")
    pc.points = 0

    pc.group_add("axe", True)
    pc.group_add("axe", True)
    assert pc.points == 4  # axe costs a warrior 4

    pc.group_add("weaponsmaster", True)
    pc.group_add("weaponsmaster", True)
    assert pc.points == 4 + 20  # weaponsmaster costs a warrior 20


# --- pfile load ----------------------------------------------------------------


def test_pfile_load_relearns_every_member_of_a_known_group(booted_world):
    """Stock fread_char calls gn_add for every saved group ("Gr"), so a
    skill added to a group later reaches existing characters. An unknown
    group name is dropped (stock logs a bug)."""
    pc = make_pc(name="Sgloader", guild="mage")
    pc.group_known = {"illusion": True, "no such group": True}
    pc.learned = {"mass invis": 75}
    pc.save(force=True)

    loaded = handler_pc.Pc.load("Sgloader")

    assert loaded.learned == {"mass invis": 75, "invisibility": 1, "ventriloquate": 1}
    assert loaded.group_known == {"illusion": True}


# --- stock's NULL spell_fun ("reserved") -------------------------------------------


def test_reserved_has_stock_null_spell_fun(booted_world):
    """Neither a spell nor spell_null (the port's None), and falsy, so no
    cast path calls it."""
    fun = const.skill_table["reserved"].spell_fun
    assert fun is const.SPELL_FUN_NULL
    assert fun is not None
    assert not fun


def test_switched_mob_cannot_cast_reserved(booted_world, discord):
    """Stock do_cast refuses `sn < 1`, so nothing ever calls reserved's NULL
    spell_fun. An NPC skips the level check, so the port must refuse it on
    the spell_fun itself."""
    holder = make_pc(name="Sgswitcher")
    mob = spawn_mob(3020, holder.in_room)
    mob.desc = holder.desc  # switched: do_cast lets a mob with a desc cast
    captured = []
    mob.send = captured.append

    mob.interpret("cast reserved")

    assert captured == ["You don't know any spells of that name.\n"]
    assert discord.drain() == []


def test_tabledump_writes_null_spell_fun_as_null(booted_world, tmp_path):
    token = next(tok for tok in tables if tok.name == "skill_table")
    path = tmp_path / "skill_table.json"

    write_tables.write_table(str(path), token)

    with open(path) as fp:
        assert json.load(fp)["reserved"]["spell_fun"] == "NULL"


# --- do_gain and do_groups ---------------------------------------------------------


def _trainee(name):
    pc = make_pc(name=name, guild="warrior")
    trainer = spawn_mob(3020, pc.in_room)
    trainer.act |= ActFlag.GAIN
    pc.train = 50
    pc.practice = 20
    return pc


def test_gain_takes_prefix_names_as_stock_does(booted_world, discord):
    """Stock do_gain finds the group with group_lookup and the skill with
    skill_lookup, both prefix matches. "list", "convert" and "points" are
    checked first."""
    pc = _trainee("Sggainer")

    assert "trains you in the art of combat" in run(pc, "gain comb")
    assert "combat" in pc.group_known
    assert pc.train == 50 - 9

    assert "trains you in the art of fast healing" in run(pc, "gain fast")
    assert pc.learned["fast healing"] == 1

    assert "apply your practice to training" in run(pc, "gain conv")
    assert pc.practice == 10
    assert discord.drain() == []


def test_gain_never_offers_rom_basics_or_reserved(booted_world, discord):
    """Stock do_gain takes a group only when `gn > 0`, so "rom basics"
    (group 0) is never gainable, and "rom" is no skill either. "reserved"
    has a NULL spell_fun, which is not spell_null: stock leaves it out of
    `gain list` and calls it a spell."""
    pc = _trainee("Sgreserved")

    assert "I do not understand" in run(pc, "gain rom")
    assert "You must learn the full group" in run(pc, "gain reserved")
    assert "reserved" not in pc.learned
    assert "reserved" not in run(pc, "gain list")
    assert discord.drain() == []


def test_gain_uses_the_first_trainer_in_the_room(booted_world, discord):
    """Stock do_gain breaks out of the people loop at the FIRST ACT_GAIN
    mob, then refuses when ch cannot see that one. The port kept looping and
    used the last trainer."""
    pc = make_pc(name="Sgfirstgain", guild="warrior", room_vnum=merc.ROOM_VNUM_LIMBO)
    room = pc.in_room
    assert not [
        i for i in room.people
        if instance.characters[i].is_npc()
        and instance.characters[i].act & ActFlag.GAIN
    ]
    # char_to_room prepends: the hidden trainer arrives last, so it is the
    # first one in the people list.
    seen = spawn_mob(3020, room)
    seen.act |= ActFlag.GAIN
    hidden = spawn_mob(3020, room)
    hidden.act |= ActFlag.GAIN
    hidden.affected_by |= AffectFlag.INVISIBLE
    trainers = [
        i for i in room.people
        if instance.characters[i].is_npc()
        and instance.characters[i].act & ActFlag.GAIN
    ]
    assert trainers == [hidden.instance_id, seen.instance_id]

    assert run(pc, "gain list") == "You can't do that here.\n"
    assert discord.drain() == []


def test_one_check_improve_and_a_pc_dodge_uses_it(booted_world, monkeypatch, discord):
    """Stock has one check_improve (skills.c). The port kept a copy on Pc
    and one in skills; fight's parry, shield block and dodge used the
    skills copy. Pc.check_improve is now the only one."""
    from rom24 import fight, game_utils, skills

    assert not hasattr(skills, "check_improve")
    attacker = spawn_mob(3020, make_pc(name="Sgdodgeroom").in_room)
    pc = make_pc(name="Sgdodger", guild="warrior", level=30)
    pc.learned["dodge"] = 100
    calls = []
    monkeypatch.setattr(pc, "check_improve", lambda *args: calls.append(args))
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: low)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)

    assert fight.check_dodge(attacker, pc) is True
    assert calls == [("dodge", True, 6)]
    assert discord.drain() == []


def test_groups_takes_a_prefix_group_name(booted_world, discord):
    pc = make_pc(name="Sggroups")

    assert "acid blast" in run(pc, "groups comb")
    assert "ventriloquate" in run(pc, "info ill")
    assert discord.drain() == []


# --- the creation skill picker (nanny CON_GEN_GROUPS) ------------------------------


def _to_gen_groups(d, name, guild):
    for line in _creation(name, guild=guild)[:8] + ["y"]:  # customize
        _type(d, line)
    assert d.is_connected(nanny.con_gen_groups)
    return d.character


def test_creation_add_and_drop_a_group_and_a_skill(new_login, discord):  # noqa: F811
    """Stock parse_gen_groups: `add` and `drop` find groups and skills by
    prefix; the learned table is keyed by skill name; only the exact word
    "drop" drops (`!strcmp(arg, "drop")`); and dropping a group removes
    every one of its skills, even one another chosen group also teaches.
    Stock's re-add loop after gn_remove tests group_chosen[gn], which it
    has just cleared, so it never re-adds anything."""
    d = new_login
    try:
        ch = _to_gen_groups(d, "Sgcreator", "mage")
        start = ch.points

        assert "combat group added" in _type(d, "add comb")
        assert "weather group added" in _type(d, "add weath")
        assert "fast healing skill added" in _type(d, "add fast")
        assert ch.learned["fast healing"] == 1
        assert {"fireball", "lightning bolt", "faerie fire"} <= set(ch.learned)
        assert ch.points == start + 6 + 4 + 8
        assert ch.gen_data.points_chosen == start + 6 + 4 + 8

        assert "Choices are:" in _type(d, "dro weather")
        assert "weather" in ch.gen_data.group_chosen

        assert "Group dropped." in _type(d, "drop weath")
        assert "weather" not in ch.gen_data.group_chosen
        assert "weather" not in ch.group_known
        assert "faerie fire" not in ch.learned
        assert "lightning bolt" not in ch.learned  # combat has it too
        assert "fireball" in ch.learned

        assert "Skill dropped." in _type(d, "drop fast")
        assert "fast healing" not in ch.learned
        assert "fast healing" not in ch.gen_data.skill_chosen
        assert ch.points == start + 6
        assert ch.gen_data.points_chosen == start + 6
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


def test_creation_never_offers_reserved(new_login, discord):  # noqa: F811
    d = new_login
    try:
        ch = _to_gen_groups(d, "Sgcreatres", "warrior")

        assert "reserved" not in _type(d, "list")
        assert "That skill is not available." in _type(d, "add reserved")
        assert "reserved" not in ch.learned
        assert discord.drain() == []
    finally:
        comm.close_socket(d)
