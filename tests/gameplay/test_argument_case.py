"""Argument case: read_word lowercases only the word it returns.

Stock interp.c one_argument copies the first word through LOWER(), skips the
spaces after it, and returns the rest of the argument untouched. The port's
game_utils.read_word lowercased the whole input before splitting, so the
remainder came back lowercased too. Every command that prints its argument
(say, tell, emote, title, ...) lost the player's capitals.
"""
import hashlib
import random

from helpers import make_pc, spawn_item, spawn_mob, run
from rom24 import game_utils, handler_game, instance, merc, settings


def _gone(ch):
    """Extract a spawned mob so it doesn't leak into a shared room for the
    rest of the (session-scoped) booted_world."""
    if ch.instance_id in instance.characters:
        ch.extract(True)


def test_read_word_lowercases_only_the_word():
    assert game_utils.read_word("TELL Bob Hi There") == ("Bob Hi There", "tell")


def test_read_word_lowercases_a_quoted_word_and_keeps_the_rest():
    assert game_utils.read_word("'Magic Missile' Cityguard") == ("Cityguard", "magic missile")


def test_read_word_skips_the_spaces_after_the_word():
    """Stock one_argument skips whitespace after the word; trailing text is kept."""
    assert game_utils.read_word("  hi   There ") == ("There ", "hi")
    assert game_utils.read_word('"Two Words"   rest') == ("rest", "two words")
    assert game_utils.read_word("last   ") == ("", "last")


def test_read_word_on_whitespace_only_input_returns_empty_word_and_remainder():
    """Task 10 carry-in 13: stock one_argument (interp.c) skips the leading
    spaces, finds the string already exhausted, and returns an empty word
    with an empty remainder. The port's read_word left `start` at None and
    sliced `pstr[None:len(pstr)]`, which Python reads as `pstr[0:len(pstr)]`
    -- the whole whitespace run came back as the "word" instead of ""."""
    assert game_utils.read_word("   ") == ("", "")
    assert game_utils.read_word("\t\t") == ("", "")


def test_is_name_on_whitespace_only_argument_is_true():
    """Task 10 carry-in 13: stock handler.c is_name treats a whitespace-only
    `string` as having no words left to match, which the while loop's
    `str_prefix` check never fails on -- so it falls out the far side TRUE
    (vacuously, like an empty-string argument matching everything the
    caller then filters by other means). Before the read_word fix, the
    "word" extracted from "   " was "   " itself, which no namelist word
    starts with, so is_name returned False."""
    assert game_utils.is_name("   ", "longsword sword") is True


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
    try:
        out = run(pc, "cast 'Magic Missile' Cityguard")
        assert "don't know any spells" not in out.lower(), out
        assert "aren't here" not in out.lower(), out
        assert pc.mana < 100, "the spell was not cast: %r" % out
        assert pc.fighting is mob or mob.fighting is pc, out
        assert discord.drain() == []
    finally:
        _gone(mob)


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
    # Stock: alias_sub + " " + one_argument's remainder -> one space.
    out = "".join(pc.captured[start:])
    assert "You say 'Good Morning Everyone'\n" in out, out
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
    try:
        trainer.act.set_bit(merc.ACT_TRAIN)
        pc.train = 1
        pc.perm_stat[merc.STAT_STR] = 13
        out = run(pc, "train STR")
        assert "Your strength increases!" in out, out
        assert pc.perm_stat[merc.STAT_STR] == 14
        assert discord.drain() == []
    finally:
        _gone(trainer)


def test_practice_mixed_case_skill(booted_world, discord):
    from rom24 import merc

    pc = make_pc(name="CasePracticer", room_vnum=3001)
    teacher = spawn_mob(3068, pc.in_room)
    try:
        teacher.act.set_bit(merc.ACT_PRACTICE)
        pc.practice = 1
        pc.learned["dagger"] = 1
        out = run(pc, "practice Dagger")
        assert "You practice dagger." in out, out
        assert pc.learned["dagger"] > 1
        assert discord.drain() == []
    finally:
        _gone(teacher)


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
    mob = spawn_mob(3068, imm.in_room)
    try:
        out = run(imm, "mwhere Cityguard")
        assert "You didn't find any" not in out, out
        assert discord.drain() == []
    finally:
        _gone(mob)


def test_outfit_equips_banner_vest_weapon_and_shield(booted_world, discord):
    """Task 16, item 6/8: stock do_outfit never reads its argument -- it
    equips the school banner/vest/shield and picks the weapon whose skill
    the character knows best, over weapon_table order. "mace" is fed as
    the argument below to prove it's ignored; the dagger skill decides.
    """
    from rom24 import merc

    pc = make_pc(name="CaseOutfitter", level=1)
    pc.learned["dagger"] = 75
    run(pc, "outfit mace")

    assert pc.slots.light is not None and pc.slots.light.vnum == merc.OBJ_VNUM_SCHOOL_BANNER
    assert pc.slots.body is not None and pc.slots.body.vnum == merc.OBJ_VNUM_SCHOOL_VEST
    assert pc.slots.main_hand is not None and pc.slots.main_hand.vnum == merc.OBJ_VNUM_SCHOOL_DAGGER
    assert pc.slots.off_hand is not None and pc.slots.off_hand.vnum == merc.OBJ_VNUM_SCHOOL_SHIELD
    assert discord.drain() == []


# --- Callers fed the remainder's leading space ------------------------------


def test_oset_numeric_value(booted_world, discord):
    imm = make_pc(name="CaseOsetter", level=merc.MAX_LEVEL)
    widget = spawn_item(3022, imm)
    widget.name = "caseosetwidget"
    run(imm, "oset caseosetwidget level 7")
    assert widget.level == 7, widget.level
    assert discord.drain() == []


def test_clone_object_by_name(booted_world, discord):
    imm = make_pc(name="CaseCloner", level=merc.MAX_LEVEL)
    widget = spawn_item(3022, imm)
    widget.name = "caseclonewidget"
    out = run(imm, "clone object caseclonewidget")
    assert "You clone" in out, out
    assert discord.drain() == []


def _pwd_hash(text):
    if settings.ENCRYPT_PASSWORD:
        return hashlib.sha512(text.encode()).hexdigest()
    return text


def test_password_keeps_case(booted_world, discord):
    pc = make_pc(name="CasePassworder")
    pc.pwd = _pwd_hash("Secret1")
    out = run(pc, "password Secret1 NewPass1")
    assert "Ok." in out, out
    assert pc.pwd == _pwd_hash("NewPass1")
    assert discord.drain() == []
