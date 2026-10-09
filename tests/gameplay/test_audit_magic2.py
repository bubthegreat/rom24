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
    """magic.c obj_cast_spell (587-594, 691-692) returns at `sn <= 0`, and
    its bad-sn bug fires only for `spell_fun == 0`, which only "reserved"
    (sn 0) has. A skill such as "axe" has spell_fun == spell_null and target
    TAR_IGNORE, so a potion, scroll, pill, wand or staff that holds a skill
    runs spell_null, which prints "That's not a spell!". The port stores
    spell_null as None and treated it like 0: it logged a bug and the user
    saw nothing."""
    pc = _pc("Skillpotter")
    try:
        _clear(pc)
        handler_magic.obj_cast_spell("axe", 10, pc, None, None)
        assert "".join(pc.captured) == "That's not a spell!\n", pc.captured
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize("sn", ["reserved", "nosuchspell", ""])
def test_obj_cast_spell_ignores_sn_zero_and_unknown_silently(capsys, discord, booted_world, sn):
    """magic.c obj_cast_spell (587-588): `if ( sn <= 0 ) return;` with no
    bug line. "reserved" is sn 0, and an unknown spell loads as
    skill_lookup's -1 (db2.c), so both return silently. The port printed
    "BUG: Obj_cast_spell: bad sn ..." for them."""
    pc = _pc("Skillpotter")
    try:
        capsys.readouterr()
        _clear(pc)
        handler_magic.obj_cast_spell(sn, 10, pc, None, None)
        assert pc.captured == []
        assert "BUG" not in capsys.readouterr().out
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


# --- message text ------------------------------------------------------------
# Each case drives one spell and checks its stock lines exactly. The port's
# copies carried a stray space before the newline ("You feel fully
# refreshed! ").


def _msg_ray_of_truth_evil(monkeypatch):
    c = _pc("Mcaster")
    c.alignment = -1000
    _clear(c)
    _cast("ray of truth", 20, c, c)
    return [c], {c: ["The energy explodes inside you!\n"]}


def _msg_ray_of_truth_good_victim(monkeypatch):
    c, v, o = _pc("Mcaster"), _pc("Mvictim"), _pc("Mobserver")
    c.alignment = 0
    v.alignment = 1000
    _clear(c, v, o)
    _cast("ray of truth", 20, c, v)
    return [c, v, o], {
        c: ["You raise your hand and a blinding ray of light shoots forth!\n"],
        o: ["Mcaster raises its hand, and a blinding ray of light shoots forth!\n"],
    }


def _msg_recharge_explodes(monkeypatch):
    _percent(monkeypatch, 83)  # > UMIN(95, 3*55/2 = 82)
    c, o = _pc("Mcaster"), _pc("Mobserver")
    wand = _wand(c)
    _clear(c, o)
    _cast("recharge", 45, c, wand, merc.TARGET_ITEM)
    assert wand.instance_id not in instance.items
    return [c, o], {
        c: ["A sub issue vest glows brightly and explodes!\n"],
        o: ["A sub issue vest glows brightly and explodes!\n"],
    }


def _msg_refresh(monkeypatch):
    c = _pc("Mcaster")
    c.move = c.max_move - 1
    _clear(c)
    _cast("refresh", 20, c, c)
    return [c], {c: ["You feel fully refreshed!\n"]}


def _msg_slow(monkeypatch):
    c = _pc("Mcaster")
    c.affected_by.set_bit(merc.AFF_SLOW)
    _clear(c)
    _cast("slow", 20, c, c)
    return [c], {c: ["You can't move any slower!\n"]}


def _msg_teleport(monkeypatch):
    c, v, o = _pc("Mcaster"), _pc("Mvictim"), _pc("Mobserver")
    _clear(c, v, o)
    _cast("teleport", 20, c, v)
    return [c, v, o], {
        v: ["You have been teleported!\n"],
        o: ["Mvictim vanishes!\n"],
    }


def _breath(spell, victim_lines, observer_lines):
    def run_case(monkeypatch):
        monkeypatch.setattr(fight, "damage", lambda *a, **k: False)
        for name in ("acid_effect", "cold_effect", "fire_effect", "poison_effect", "shock_effect"):
            monkeypatch.setattr(effects, name, lambda *a, **k: None)
        m = spawn_mob(CITYGUARD, _room(ROOM), level=20)
        v, o = _pc("Mvictim"), _pc("Mobserver")
        _clear(v, o)
        target = merc.TARGET_NONE if spell == "gas breath" else merc.TARGET_CHAR
        _cast(spell, 20, m, None if spell == "gas breath" else v, target)
        return [m, v, o], {v: victim_lines, o: observer_lines}

    return run_case


MESSAGE_CASES = {
    "ray of truth evil caster": _msg_ray_of_truth_evil,
    "ray of truth good victim": _msg_ray_of_truth_good_victim,
    "recharge explodes": _msg_recharge_explodes,
    "refresh": _msg_refresh,
    "slow": _msg_slow,
    "teleport": _msg_teleport,
    "fire breath": _breath(
        "fire breath",
        ["The cityguard breathes a cone of hot fire over you!\n"],
        ["The cityguard breathes forth a cone of fire.\n"],
    ),
    "frost breath": _breath(
        "frost breath",
        ["The cityguard breathes a freezing cone of frost over you!\n"],
        ["The cityguard breathes out a freezing cone of frost!\n"],
    ),
    "gas breath": _breath(
        "gas breath",
        ["The cityguard breathes out a cloud of poisonous gas!\n"],
        ["The cityguard breathes out a cloud of poisonous gas!\n"],
    ),
    "lightning breath": _breath(
        "lightning breath",
        ["The cityguard breathes a bolt of lightning at you!\n"],
        ["The cityguard breathes a bolt of lightning at Mvictim.\n"],
    ),
}


@pytest.mark.parametrize("case", list(MESSAGE_CASES))
def test_spell_message_text_matches_stock(monkeypatch, discord, booted_world, case):
    """Stock magic.c message text, line for line: ray of truth 3936,
    3941-3945; recharge 4044-4045; refresh 4055; slow 4238; teleport 4370,
    4372; fire breath 4503; frost breath 4557-4559; gas breath 4614;
    lightning breath 4652."""
    _never_saves(monkeypatch)
    things, expected = MESSAGE_CASES[case](monkeypatch)
    try:
        for pc, lines in expected.items():
            out = "".join(pc.captured)
            for line in lines:
                assert line in out.splitlines(keepends=True), (case, pc.name, line, out)
        assert discord.drain() == []
    finally:
        _gone(*things)
