"""Wave 3, Task 7: function-by-function audit of stock magic.c (the core and
spells acid blast through locate object) and magic2.c.

Each test pins one divergence the audit found, against the stock C under
.superpowers/ref/rom24b6/src/magic.c and magic2.c. The audit table is
docs/superpowers/audits/2026-10-09-magic-audit.md (Part 1).

RNG is pinned by monkeypatching handler_magic.saves_spell / saves_dispel
or game_utils.number_range (stock number_range / number_percent).
"""
import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import (
    const,
    fight,
    game_utils,
    handler_game,
    handler_magic,
    instance,
    merc,
)

CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
VEST = merc.OBJ_VNUM_SCHOOL_VEST
ROOM = 3008  # The Defunct Reception: empty, lit, indoors, not safe
FAR_ROOM = 3005  # The Temple Square


def _gone(*things):
    for thing in things:
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            if thing.instance_id in instance.items:
                thing.extract()
            continue
        if thing.instance_id in instance.characters:
            thing.fighting = None
            thing.extract(True)


def _fight(a, b):
    a.fighting = b
    b.fighting = a
    a.position = b.position = merc.POS_FIGHTING


def _caster(name, level=30, guild="mage", room_vnum=ROOM, spells=()):
    pc = make_pc(name=name, guild=guild, level=level, room_vnum=room_vnum)
    pc.mana = pc.max_mana = 5000
    pc.hit = pc.max_hit = 500
    for spell in spells:
        pc.learned[spell] = 100
    return pc


def _cast(spell, level, ch, vo, target=merc.TARGET_CHAR):
    """Call a spell function the way do_cast does."""
    const.skill_table[spell].spell_fun(spell, level, ch, vo, target)


def _never_saves(monkeypatch):
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)


def _plain_mob(room, level=10):
    mob = spawn_mob(CITYGUARD, room, level=level)
    mob.off_flags.bits = 0
    mob.hit = mob.max_hit = 1000
    return mob


# --- say_spell ---------------------------------------------------------------


@pytest.mark.parametrize(
    "spell, words",
    [
        # f->y, i->u, "re"->candus, b->b, a->a, l->r, l->r
        ("fireball", "yucandusbarr"),
        # a, c->q, i->u, d->e, " ", b, l->r, a, s->g, t->h
        ("acid blast", "aque bragh"),
        # "cu"->judi, "re"->candus, " ", "light"->dies
        ("cure light", "judicandus dies"),
    ],
)
def test_say_spell_scans_syllables_left_to_right(discord, booted_world, spell, words):
    """magic.c say_spell (131-213): walk the name left to right; at each
    point take the FIRST syl_table entry that prefixes the rest, append its
    `new`, and skip its `old`. The port ran str.replace for every entry over
    the whole name, so later entries rewrote earlier output."""
    caster = _caster("Sayer", guild="mage")
    listener = make_pc(name="Hearer", guild="warrior", room_vnum=ROOM)
    try:
        listener.captured.clear()
        handler_magic.say_spell(caster, const.skill_table[spell])
        assert "Sayer utters the words, '%s'.\n" % words in "".join(listener.captured)
        assert discord.drain() == []
    finally:
        _gone(caster, listener)


# --- find_spell ----------------------------------------------------------------


def test_find_spell_skips_a_spell_learned_at_zero(discord, booted_world):
    """magic.c find_spell (72-97): a match counts only when
    `ch->pcdata->learned[sn] > 0`. A spell set to 0 (sset) is skipped, so
    "fire" goes on to fireproof. The port took any key in ch.learned."""
    pc = _caster("Finder")
    pc.learned = {"fireball": 0, "fireproof": 100}
    try:
        assert handler_magic.find_spell(pc, "fire").name == "fireproof"
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- do_cast -------------------------------------------------------------------


def test_do_cast_char_self_accepts_own_name_in_any_case(discord, booted_world):
    """magic.c do_cast TAR_CHAR_SELF (433-441): `!is_name(target_name,
    ch->name)` refuses. is_name is a case-insensitive word-prefix match, so
    `cast 'detect evil' Selfer` works on Selfer. The port tested a
    case-sensitive substring of the lowercased name and refused it."""
    pc = _caster("Selfer", spells=["detect evil"])
    try:
        out = run(pc, "cast 'detect evil' Selfer")
        assert "Your eyes tingle." in out, out
        assert pc.is_affected(merc.AFF_DETECT_EVIL)
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_do_cast_char_self_refusal_text(discord, booted_world):
    """magic.c do_cast TAR_CHAR_SELF (435): "You cannot cast this spell on
    another." The port said "can't"."""
    pc = _caster("Selfrefuser", spells=["detect evil"])
    try:
        out = run(pc, "cast 'detect evil' bob")
        assert out == "You cannot cast this spell on another.\n", out
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_do_cast_obj_char_off_no_arg_uses_fighting_victim(monkeypatch, discord, booted_world):
    """magic.c do_cast TAR_OBJ_CHAR_OFF (459-495): with no argument, victim
    is ch->fighting and target TARGET_CHAR, then the shared sanity block
    sets `vo = victim`. The port set the target but left vo None, so
    `cast curse` in a fight handed the spell a None victim."""
    _never_saves(monkeypatch)
    pc = _caster("Curser", spells=["curse"])
    mob = _plain_mob(_room(ROOM))
    try:
        _fight(pc, mob)
        run(pc, "cast curse")
        assert mob.is_affected(merc.AFF_CURSE)
        assert discord.drain() == []
    finally:
        _gone(mob, pc)


# --- obj_cast_spell ------------------------------------------------------------


def test_obj_cast_spell_clears_target_name(monkeypatch, discord, booted_world):
    """magic.c obj_cast_spell (695): `target_name = "";` sets the GLOBAL
    before the spell runs, so a scroll or wand never sees the last cast's
    argument. The port assigned a local variable instead."""
    seen = []
    entry = const.skill_table["farsight"]
    monkeypatch.setitem(
        const.skill_table,
        "farsight",
        entry._replace(spell_fun=lambda *a: seen.append(handler_magic.target_name)),
    )
    pc = _caster("Reciter")
    try:
        handler_magic.target_name = "stale argument"
        handler_magic.obj_cast_spell("farsight", 20, pc, None, None)
        assert seen == [""]
        assert discord.drain() == []
    finally:
        handler_magic.target_name = ""
        _gone(pc)
