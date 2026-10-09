"""Wave 3, Task 8: function-by-function audit of stock magic.c, spells
magic missile through high explosive.

Each test pins one divergence the audit found, against the stock C under
.superpowers/ref/rom24b6/src/magic.c. The audit table is
docs/superpowers/audits/2026-10-09-magic-audit.md (Part 2).

RNG is pinned by monkeypatching handler_magic.saves_spell or
game_utils.number_range (stock number_range / number_percent).
"""
import pytest

from helpers import _room, make_pc, spawn_item, spawn_mob
from rom24 import (
    const,
    effects,
    fight,
    game_utils,
    handler_game,
    handler_magic,
    instance,
    magic,
    merc,
)

CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
VEST = merc.OBJ_VNUM_SCHOOL_VEST
ROOM = 3008  # The Defunct Reception: empty, lit, indoors, not safe

# Stock const.c skill_table index (the sn) of "magic missile". Stock wands
# and staves hold this number in value[3]; the port holds the name.
MAGIC_MISSILE_SN = 66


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


def _pc(name, level=30):
    pc = make_pc(name=name, guild="mage", level=level, room_vnum=ROOM)
    pc.mana = pc.max_mana = 5000
    pc.hit = pc.max_hit = 30000
    return pc


def _cast(spell, level, ch, vo, target=merc.TARGET_CHAR):
    """Call a spell function the way do_cast does."""
    const.skill_table[spell].spell_fun(spell, level, ch, vo, target)


def _never_saves(monkeypatch):
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)


def _percent(monkeypatch, value):
    """Pin stock number_percent() (number_range(1, 100) in the port)."""
    real = game_utils.number_range

    def pinned(low, high):
        if (low, high) == (1, 100):
            return value
        return real(low, high)

    monkeypatch.setattr(game_utils, "number_range", pinned)


def _wand(holder, spell="magic missile", charges=2, max_charges=5):
    wand = spawn_item(VEST, holder)
    wand.item_type = merc.ITEM_WAND
    wand.name = "testwand"
    wand.value = [10, max_charges, charges, spell, 0]
    return wand


def _clear(*pcs):
    for pc in pcs:
        pc.captured.clear()


# --- spell_null ----------------------------------------------------------------


def test_spell_null_text(discord, booted_world):
    """magic.c spell_null (3718-3722, 3720): "That's not a spell!\\n\\r". The
    port's copy carried a space before the newline."""
    pc = _pc("Nuller")
    try:
        _clear(pc)
        magic.spell_null("axe", 10, pc, None, merc.TARGET_NONE)
        assert pc.captured == ["That's not a spell!\n"], pc.captured
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_obj_cast_spell_runs_spell_null_for_a_skill(discord, booted_world):
    """magic.c obj_cast_spell (590-594, 691-692) bugs out only when
    `spell_fun == 0` (stock's "reserved"). A skill such as "axe" has
    spell_fun == spell_null and target TAR_IGNORE, so a potion, scroll,
    pill, wand or staff that holds a skill runs spell_null, which prints
    "That's not a spell!". The port stores spell_null as None and treated it
    like 0: it logged a bug and the user saw nothing."""
    pc = _pc("Skillpotter")
    try:
        _clear(pc)
        handler_magic.obj_cast_spell("axe", 10, pc, None, None)
        assert "".join(pc.captured) == "That's not a spell!\n", pc.captured
        _clear(pc)
        handler_magic.obj_cast_spell("reserved", 10, pc, None, None)
        assert pc.captured == []
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- spell_poison ----------------------------------------------------------------


def test_poison_weapon_is_already_envenomed_after_one_cast(discord, booted_world):
    """magic.c spell_poison (3822-3826): IS_WEAPON_STAT(obj, WEAPON_POISON)
    reads value[4], which affect_to_obj sets from the TO_WEAPON affect the
    first cast added (3828-3836). The port keeps weapon flags in obj.flags,
    and its IS_WEAPON_STAT read value[4], which nothing updates, so a second
    cast coated the weapon again."""
    pc = _pc("Venomer")
    sword = spawn_item(SWORD, pc)
    try:
        _cast("poison", 30, pc, sword, merc.TARGET_ITEM)
        assert sword.flags.poison
        _clear(pc)
        _cast("poison", 30, pc, sword, merc.TARGET_ITEM)
        assert "".join(pc.captured) == "A sub issue sword is already envenomed.\n", pc.captured
        assert len([paf for paf in sword.affected if paf.type == "poison"]) == 1
        assert discord.drain() == []
    finally:
        _gone(sword, pc)


@pytest.mark.parametrize(
    "bit",
    [
        merc.WEAPON_FLAMING,
        merc.WEAPON_FROST,
        merc.WEAPON_VAMPIRIC,
        merc.WEAPON_SHARP,
        merc.WEAPON_VORPAL,
        merc.WEAPON_SHOCKING,
    ],
)
def test_poison_refuses_a_weapon_enchanted_by_an_affect(discord, booted_world, bit):
    """magic.c spell_poison (3810-3820): a flaming, frost, vampiric, sharp,
    vorpal or shocking weapon cannot be envenomed. A TO_WEAPON affect sets
    that bit in value[4] (handler.c affect_to_obj); the port sets it in
    obj.flags, so the port's value[4] test let the poison through."""
    pc = _pc("Venomer")
    sword = spawn_item(SWORD, pc)
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_WEAPON
    af.type = "enchant weapon"
    af.level = 30
    af.duration = 10
    af.location = 0
    af.modifier = 0
    af.bitvector = bit
    sword.affect_add(af)
    try:
        _clear(pc)
        _cast("poison", 30, pc, sword, merc.TARGET_ITEM)
        assert "".join(pc.captured) == "You can't seem to envenom a sub issue sword.\n", pc.captured
        assert not sword.flags.poison
        assert discord.drain() == []
    finally:
        _gone(sword, pc)


# --- spell_recharge ----------------------------------------------------------------


@pytest.mark.parametrize(
    "level, refused",
    [(44, True), (45, False)],
)
def test_recharge_compares_the_spells_sn_with_the_level(
    monkeypatch, discord, booted_world, level, refused
):
    """magic.c spell_recharge (3984): `obj->value[3] >= 3 * level / 2`
    refuses. Stock value[3] is the spell's sn (magic missile is sn 66), so
    level 44 (66) refuses and level 45 (67) goes on. The port holds the
    spell's name in value[3] and the comparison raised TypeError."""
    _percent(monkeypatch, 1)
    pc = _pc("Recharger")
    wand = _wand(pc)
    try:
        _clear(pc)
        _cast("recharge", level, pc, wand, merc.TARGET_ITEM)
        out = "".join(pc.captured)
        if refused:
            assert out == "Your skills are not great enough for that.\n", out
            assert wand.value[1:3] == [5, 2]
        else:
            assert out == "A sub issue vest glows softly.\n", out
            assert wand.value[1:3] == [0, 5]
        assert discord.drain() == []
    finally:
        _gone(wand, pc)


@pytest.mark.parametrize(
    "percent, out, values",
    [
        # chance = 40 + 2*45 - 66 - (5-2)^2 = 55
        (26, "A sub issue vest glows softly.\n", [0, 5]),  # < chance/2 (27)
        (55, "A sub issue vest glows softly.\nA sub issue vest glows softly.\n", [0, 3]),
        (56, "Nothing seems to happen.\n", [4, 2]),  # <= UMIN(95, 3*55/2 = 82)
        (82, "Nothing seems to happen.\n", [4, 2]),
    ],
)
def test_recharge_chance_subtracts_the_spells_sn(
    monkeypatch, discord, booted_world, percent, out, values
):
    """magic.c spell_recharge (3996-4041): `chance -= obj->value[3]`, the
    sn, then the four bands of number_percent(). The port's value[3] is a
    name, so this raised TypeError."""
    _percent(monkeypatch, percent)
    pc = _pc("Recharger")
    wand = _wand(pc)
    try:
        _clear(pc)
        _cast("recharge", 45, pc, wand, merc.TARGET_ITEM)
        assert "".join(pc.captured) == out, pc.captured
        assert wand.value[1:3] == values
        assert discord.drain() == []
    finally:
        _gone(wand, pc)


def test_recharge_unknown_spell_is_sn_minus_one(monkeypatch, discord, booted_world):
    """A wand whose spell is unknown holds skill_lookup's -1 in stock
    (db2.c load_objects), so the level check passes and chance gains 1."""
    _percent(monkeypatch, 1)
    pc = _pc("Recharger")
    wand = _wand(pc, spell="")
    try:
        _clear(pc)
        _cast("recharge", 1, pc, wand, merc.TARGET_ITEM)
        assert "".join(pc.captured) == "A sub issue vest glows softly.\n", pc.captured
        assert discord.drain() == []
    finally:
        _gone(wand, pc)
