"""Argument case: read_word lowercases only the word it returns.

Stock interp.c one_argument copies the first word through LOWER() and returns
the rest of the argument untouched. The port's game_utils.read_word lowercased
the whole input before splitting, so the remainder came back lowercased too.
Every command that prints its argument (say, tell, emote, title, ...) lost
the player's capitals.
"""
import random

from helpers import make_pc, spawn_item, spawn_mob, run
from rom24 import game_utils, handler_game


def test_read_word_lowercases_only_the_word():
    rest, word = game_utils.read_word("TELL Bob Hi There")
    assert word == "tell"
    assert rest.strip() == "Bob Hi There"


def test_read_word_lowercases_a_quoted_word_and_keeps_the_rest():
    rest, word = game_utils.read_word("'Magic Missile' Cityguard")
    assert word == "magic missile"
    assert rest.strip() == "Cityguard"


def test_say_keeps_case(booted_world, discord):
    pc = make_pc(name="CaseSayer")
    out = run(pc, "say Hello There")
    assert "You say 'Hello There'" in out, out
    assert discord.drain() == []


def test_tell_keeps_case(booted_world, discord):
    teller = make_pc(name="CaseTeller")
    bob = make_pc(name="Casebob")
    out = run(teller, "tell Casebob Hi Bob")
    assert "You tell Casebob 'Hi Bob'" in out, out
    assert "tells you 'Hi Bob'" in "".join(bob.captured), bob.captured
    assert discord.drain() == []


def test_emote_keeps_case(booted_world, discord):
    pc = make_pc(name="CaseEmoter")
    out = run(pc, "emote Waves Happily")
    assert "CaseEmoter Waves Happily" in out, out
    assert discord.drain() == []


def test_title_keeps_case(booted_world, discord):
    pc = make_pc(name="CaseTitler")
    run(pc, "title The Great")
    # Compare stripped: the title setter's leading-space handling is a separate
    # issue (see the task 1 report); this test is about case.
    assert pc.title.strip() == "The Great", pc.title
    assert discord.drain() == []


def test_get_uppercase_name_still_finds_the_item(booted_world, discord):
    pc = make_pc(name="CaseGetter", room_vnum=3001)
    sword = spawn_item(3022, pc.in_room)
    run(pc, "get SWORD")
    assert sword.instance_id in pc.inventory, "get SWORD did not pick up the sword"
    assert discord.drain() == []


def test_cast_quoted_mixed_case_spell_resolves(booted_world, monkeypatch, discord):
    monkeypatch.setattr(random, "randint", lambda a, b: 1)  # always win the skill roll
    pc = make_pc(name="CaseCaster", guild="mage", level=20, room_vnum=3001)
    pc.learned["magic missile"] = 100
    pc.mana = 100
    mob = spawn_mob(3068, pc.in_room, level=50)
    out = run(pc, "cast 'Magic Missile' Cityguard")
    assert "don't know any spells" not in out.lower(), out
    assert "aren't here" not in out.lower(), out
    assert pc.mana < 100, "the spell was not cast: %r" % out
    assert pc.fighting is mob or mob.fighting is pc, out
    assert discord.drain() == []


def test_uppercase_command_word_resolves(booted_world, discord):
    pc = make_pc(name="CaseLooker")
    out = run(pc, "LOOK")
    assert "Huh" not in out, out
    assert out.strip(), "LOOK produced no output"
    assert discord.drain() == []


class _AliasDesc:
    def __init__(self, ch):
        self.original = None
        self.character = ch


def test_alias_expansion_keeps_mixed_case(booted_world, discord):
    pc = make_pc(name="CaseAliaser")
    pc.alias = {"gr": "say Good Morning"}
    start = len(pc.captured)
    handler_game.substitute_alias(_AliasDesc(pc), "gr Everyone")
    # Collapse whitespace: substitute_alias's spacing is a separate issue
    # (see the task 1 report); this test is about case.
    out = " ".join("".join(pc.captured[start:]).split())
    assert "You say 'Good Morning Everyone'" in out, out
    assert discord.drain() == []


# --- Callers that compared the (formerly lowercased) argument -------------
# Stock compares these with str_cmp / str_prefix, which ignore case.


def test_prefix_lookup_ignores_case(booted_world):
    from rom24 import const, state_checks

    assert state_checks.prefix_lookup(const.skill_table, "Magic Mis").name == "magic missile"


def test_train_uppercase_stat(booted_world, discord):
    from rom24 import merc

    pc = make_pc(name="CaseTrainee", room_vnum=3001)
    trainer = spawn_mob(3068, pc.in_room)
    trainer.act.set_bit(merc.ACT_TRAIN)
    pc.train = 1
    pc.perm_stat[merc.STAT_STR] = 13
    out = run(pc, "train STR")
    assert "Your strength increases!" in out, out
    assert pc.perm_stat[merc.STAT_STR] == 14
    assert discord.drain() == []


def test_practice_mixed_case_skill(booted_world, discord):
    from rom24 import merc

    pc = make_pc(name="CasePracticer", room_vnum=3001)
    teacher = spawn_mob(3068, pc.in_room)
    teacher.act.set_bit(merc.ACT_PRACTICE)
    pc.practice = 1
    pc.learned["dagger"] = 1
    out = run(pc, "practice Dagger")
    assert "You practice dagger." in out, out
    assert pc.learned["dagger"] > 1
    assert discord.drain() == []


def test_exits_uppercase_auto(booted_world, discord):
    pc = make_pc(name="CaseExiter", room_vnum=3001)
    out = run(pc, "exits AUTO")
    # The auto form is the one-line "[Exits: ...]" list, not "Obvious exits:".
    assert "Exits: north" in out and "Obvious exits" not in out, out
    assert discord.drain() == []


def test_wiznet_uppercase_option(booted_world, discord):
    from rom24 import merc

    imm = make_pc(name="CaseWiznetter", level=merc.MAX_LEVEL)
    out = run(imm, "wiznet ON")
    assert "Welcome to Wiznet!" in out, out
    assert discord.drain() == []


def test_mwhere_mixed_case_name(booted_world, discord):
    from rom24 import merc

    imm = make_pc(name="CaseMwherer", level=merc.MAX_LEVEL, room_vnum=3001)
    spawn_mob(3068, imm.in_room)
    out = run(imm, "mwhere Cityguard")
    assert "You didn't find any" not in out, out
    assert discord.drain() == []


def test_outfit_mixed_case_weapon(booted_world, discord):
    from rom24 import const

    pc = make_pc(name="CaseOutfitter", level=1)
    run(pc, "outfit Dagger")
    wielded = pc.slots.main_hand
    assert wielded is not None
    assert wielded.vnum == const.weapon_table["dagger"].vnum, wielded.vnum
    assert discord.drain() == []
