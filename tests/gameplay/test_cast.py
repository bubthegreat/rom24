"""Task 8: `cast` targeting (TAR_OBJ_CHAR_DEF) and skill improvement.

Bug 1: the TAR_OBJ_CHAR_DEF branch of do_cast was inverted, so casting a
TAR_OBJ_CHAR_DEF spell (bless, invis, remove curse) on another player or on
an item gave the spell a None target and still spent mana.

Bug 2: a successful cast by an fMana (spellcasting) class -- mage or cleric --
never called check_improve, because the call lived inside the wrong else
branch (the non-fMana, 3/4-level branch).
"""
import random

from helpers import make_pc, spawn_item, run


def test_cast_bless_other_player_blesses_target(booted_world, monkeypatch, discord):
    """`cast bless <other player>` blesses the target (TAR_OBJ_CHAR_DEF char path)."""
    monkeypatch.setattr(random, "randint", lambda a, b: 1)  # always win the skill roll
    caster = make_pc(name="Blesser", guild="cleric", level=20, room_vnum=3001)
    target = make_pc(name="Blessee", guild="cleric", level=20, room_vnum=3001)
    caster.learned["bless"] = 100
    caster.mana = 100

    out = run(caster, "cast bless Blessee")

    assert "favor" in out.lower(), "bless cast on another player did not land: %r" % out
    assert any(af.type == "bless" for af in target.affected), (
        "target was not affected by bless: %r" % target.affected
    )
    assert discord.drain() == []


def test_cast_remove_curse_item_in_inventory_resolves_to_the_item(booted_world, monkeypatch, discord):
    """`cast 'remove curse' <item in inventory>` resolves to the item (TAR_OBJ_CHAR_DEF obj path).

    `remove curse` on an uncursed item takes the early "no curse" branch in
    spell_remove_curse, which never touches the object's affect list. That makes
    it a clean probe for do_cast's object-routing fix: with the old inverted
    branch, `vo` stayed None and the spell crashed trying to read obj.flags on
    None (see the RED run). It also sidesteps an unrelated, pre-existing bug in
    handler_item.affect_add (see report, "Other bugs found") that currently
    crashes any TAR_OBJ_CHAR_DEF spell -- bless or invis included -- cast on an
    object when it tries to add a real affect with a bitvector.
    """
    monkeypatch.setattr(random, "randint", lambda a, b: 1)  # always win the skill roll
    pc = make_pc(name="Uncurser", guild="cleric", level=20, room_vnum=3001)
    pc.learned["remove curse"] = 100
    pc.mana = 100
    bag = spawn_item(3032, pc)

    out = run(pc, "cast 'remove curse' bag")

    assert "doesn't seem to be a curse" in out.lower(), (
        "cast did not resolve to the carried item: %r" % out
    )
    assert discord.drain() == []


def test_successful_cast_calls_check_improve_true_for_mana_class(booted_world, monkeypatch, discord):
    """A successful cast by an fMana class calls check_improve(.., True, 1)."""
    monkeypatch.setattr(random, "randint", lambda a, b: 1)  # always win the skill roll
    pc = make_pc(name="Improver", guild="cleric", level=20, room_vnum=3001)
    pc.learned["bless"] = 100
    pc.mana = 100
    calls = []
    monkeypatch.setattr(pc, "check_improve", lambda *args, **kw: calls.append(args))

    run(pc, "cast bless")

    assert calls, "check_improve was never called on a successful mana-class cast"
    success_arg = calls[0][1]
    assert success_arg is True, "check_improve was not called with success=True: %r" % (calls[0],)
    assert discord.drain() == []


def test_cast_bless_nobody_gives_stock_message_and_spends_no_mana(booted_world, discord):
    """An invalid TAR_OBJ_CHAR_DEF target gives the stock message and spends no mana."""
    pc = make_pc(name="Fumbler", guild="cleric", level=20, room_vnum=3001)
    pc.learned["bless"] = 100
    pc.mana = 100
    before = pc.mana

    out = run(pc, "cast bless nobody")

    assert "you don't see that here" in out.lower(), "wrong message: %r" % out
    assert pc.mana == before, "mana was spent despite an invalid target (%d -> %d)" % (
        before,
        pc.mana,
    )
    assert discord.drain() == []


# --- Final fix wave: a switched NPC casting a real spell. --------------------
# Stock magic.c do_cast prices the spell with ch->level and
# skill_level[ch->class]. An NPC's class is new_char's 0, the mage
# (create_mobile never sets it). The port read ch.guild.name, and an NPC's
# guild is None, so a switched immortal casting any spell crashed.
#
# Wave 3 Task 4 precision fix: the original version of this test picked
# "armor" at mob level 30. At that level stock's formula --
# ``UMAX(min_mana, 100 / (2 + level - skill_level[class]))`` -- floors to
# the same min_mana (5) for every one of armor's four skill_level columns
# (mage 7, cleric 2, thief 10, warrior 5), so the test passed even with
# do_cast's ``skill_level[ch.guild.name]`` bug reintroduced: a wrong column
# still priced the spell at 5. A test that cannot fail on a wrong column
# is not testing the column at all.
#
# "word of recall" (const.c skill_level {mage 32, cleric 28, thief 40,
# warrior 30}, min_mana 5) at mob level 32 gives four columns that all
# differ: mage 50, cleric 16, thief 5, warrior 25 (checked against stock
# magic.c's formula directly, not re-derived from the port's own code -- see
# the report). Any of those three wrong columns changes the mana spent, so
# this version fails if do_cast ever again reads a column other than mage
# for a switched NPC.


def test_switched_npc_pays_mage_column_mana_for_a_real_spell(booted_world, discord):
    from helpers import spawn_mob

    holder = make_pc(name="Castswitcher", room_vnum=3001)
    mob = spawn_mob(3020, holder.in_room, level=32)
    mob.desc = holder.desc  # switched: do_cast lets a mob with a desc cast
    mob.send = lambda text: None
    mob.mana = mob.max_mana = 500

    # A mob's spell skill is 40 + 2 * level = 104: the cast always lands.
    mob.interpret("cast 'word of recall'")

    # Stock: skill_level[mage] == 32, ch->level + 2 == 34 != 32, so
    # mana = UMAX(5, 100 / (2 + 32 - 32)) = UMAX(5, 50) = 50. The cleric
    # (16), thief (5) and warrior (25) columns would each give a different,
    # wrong number here.
    assert mob.mana == 500 - 50
    assert discord.drain() == []
