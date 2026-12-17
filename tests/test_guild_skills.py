"""What a class can learn: the skills' rows, or what the class itself says."""

import json
import os

from rom24 import const, merc, settings


def _stock(table):
    with open(os.path.join(settings.PACKS_DIR, "core", table + ".json")) as fp:
        return json.load(fp)


def test_the_stock_classes_are_as_their_rows_say(booted_world):
    for guild in const.guild_table.values():
        for skill in const.skill_table.values():
            assert guild.level_of(skill) == skill.skill_level[guild.name]
            assert guild.rating_of(skill) == skill.rating[guild.name]
        for name, row in _stock("group_table").items():
            assert guild.cost_of(const.group_table[name]) == row["rating"][guild.name]
        for race in const.pc_race_table.values():
            assert race.exp_mult(guild) == race.class_mult[guild.name]
    assert const.first_guild().name == "mage"


def test_a_class_no_row_knows_learns_what_it_says(booted_world):
    row = const.guild_table["mage"].model_dump(mode="json")
    guild = const.Guild.model_validate({**row, "name": "zznew", "skills": {"armor": [7, 2]}, "groups": {"weather": 5}})
    assert (guild.level_of(const.skill_table["armor"]), guild.rating_of(const.skill_table["armor"])) == (7, 2)
    for skill in const.skill_table.values():
        if skill.name != "armor":
            assert (guild.level_of(skill), guild.rating_of(skill)) == (merc.LEVEL_IMMORTAL + 1, 0)
    assert guild.cost_of(const.group_table["weather"]) == 5
    assert guild.cost_of(const.group_table["attack"]) == -1
    assert const.pc_race_table["elf"].exp_mult(guild) == 100


def test_such_a_class_can_use_every_command_about_skills(booted_world, monkeypatch):
    from helpers import make_pc, run

    row = const.guild_table["mage"].model_dump(mode="json")
    monkeypatch.setitem(
        const.guild_table, "zznew", const.Guild.model_validate({**row, "name": "zznew", "skills": {"armor": [1, 1]}})
    )
    ch = make_pc(name="Zznewclass", guild="mage", level=10)
    ch.guild = "zznew"
    ch.learned.update({name: 100 for name in const.skill_table})
    for line in (
        "skills all",
        "spells all",
        "practice",
        "practice fireball",
        "groups all",
        "gain list",
        "score",
        "bash",
        "kick",
        "berserk",
        "dirt",
        "trip",
        "rescue",
    ):
        run(ch, line)
    assert "armor" in run(ch, "spells") and "fireball" not in run(ch, "spells")
    ch.mana = 100
    assert run(ch, "cast fireball") == "You don't know any spells of that name.\n"
    assert run(ch, "cast armor") == "You feel someone protecting you.\n"
    assert ch.exp_per_level(40) == 1000
    ch.extract(True)
