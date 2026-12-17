"""What a pack may change of one spell without a copy of it: the affects it
puts on, its damage, who may cast it at what, its numbers; and what counts as
good and evil (rom24.hooks, the tables)."""

import ast
import json
import pathlib

import pytest
from helpers import make_pc, spawn_item, spawn_mob

from rom24 import const, fight, game_utils, handler_game, handler_magic, hooks, instance, merc, registry, state_checks
from rom24.database.read import read_tables
from rom24.flags import AffectFlag

CITYGUARD, SWORD = 3060, 3022
HEAD = "import copy\nfrom rom24 import api, merc\ntold = []\n"
ROOT = pathlib.Path(__file__).parents[1]


@pytest.fixture
def pack(booted_world, tmp_path):
    """pack(source, text): load a pack file. Gives back its `told` list."""
    import sys

    sources = []

    def load(source, text):
        path = tmp_path / source.replace("/", "_")
        path.write_text(HEAD + text)
        registry.load(str(path), source)
        sources.append(source)
        return sys.modules[registry._module_name(source)].told

    yield load
    registry.change([], gone=sources)


@pytest.fixture
def two(booted_world):
    ch = make_pc(name="Hookmage", level=50)
    mob = spawn_mob(CITYGUARD, ch.in_room)
    mob.hit = mob.max_hit = 5000
    yield ch, mob
    for one in (mob, ch):
        one.fighting = None
        if one.instance_id in instance.characters:
            one.extract(True)


def cast_at(spell, ch, target, level=50, kind=merc.TARGET_CHAR):
    const.skill_table[spell].spell_fun(spell, level, ch, target, kind)


# --- the affects ----------------------------------------------------------------------


def test_the_stock_affect_of_a_spell(two):
    ch, _mob = two
    paf = handler_game.AFFECT_DATA(type="armor")
    assert hooks.spell_affects(ch, "armor", ch, paf) == [paf]


def test_a_pack_changes_adds_and_drops_a_spells_affects(pack, two):
    ch, mob = two
    told = pack(
        "a/one.py",
        """
@api.hook(api.hooks.spell_affects)
def change(ch, sn, target, paf):
    told.append((sn, target, paf.location))
    if sn == "armor":
        paf.modifier, paf.duration = -99, 3
        more = copy.copy(paf)
        more.location, more.modifier = merc.APPLY_STR, 2
        return [paf, more]
    return [] if sn == "fly" else None
""",
    )
    cast_at("armor", ch, ch)
    assert [(af.location, af.modifier, af.duration) for af in ch.affected] == [
        (merc.APPLY_STR, 2, 3),
        (merc.APPLY_AC, -99, 3),
    ]
    cast_at("fly", ch, ch)
    assert not ch.is_affected(AffectFlag.FLYING)
    cast_at("shield", ch, mob)  # None: stock's
    assert [(af.type, af.modifier) for af in mob.affected] == [("shield", -20)]
    assert told == [("armor", ch, merc.APPLY_AC), ("fly", ch, merc.APPLY_NONE), ("shield", mob, merc.APPLY_AC)]


def test_a_change_of_one_affect_does_not_reach_the_spells_next(pack, two):
    """frenzy puts on one affect three times, with another place each time."""
    ch, _mob = two
    pack(
        "a/one.py",
        """
@api.hook(api.hooks.spell_affects)
def change(ch, sn, target, paf):
    if paf.location == merc.APPLY_HITROLL:
        paf.duration = 99
    return [paf]
""",
    )
    cast_at("frenzy", ch, ch)
    assert [(af.location, af.duration) for af in ch.affected] == [
        (merc.APPLY_AC, 16),
        (merc.APPLY_DAMROLL, 16),
        (merc.APPLY_HITROLL, 99),
    ]


# --- the damage -----------------------------------------------------------------------


def test_a_pack_changes_a_spells_damage_before_the_save(pack, two, monkeypatch):
    ch, mob = two
    rolled, blows = [], []
    monkeypatch.setattr(game_utils, "dice", lambda number, size: rolled.append((number, size)) or 100)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: True)
    monkeypatch.setattr(fight, "damage", lambda a, b, dam, *rest: blows.append(dam))
    cast_at("acid blast", ch, mob)
    assert blows == [50] and rolled == [(50, 12)]
    told = pack(
        "a/one.py",
        """
@api.hook(api.hooks.spell_damage)
def change(ch, victim, sn, level, roll):
    told.append((sn, level, victim))
    return 30 if sn == "acid blast" else roll() * 2
""",
    )
    cast_at("acid blast", ch, mob)
    assert blows == [50, 15] and len(rolled) == 1  # stock's dice are not thrown when the pack does not ask for them
    cast_at("flamestrike", ch, mob)
    assert blows[-1] == 100 and told == [("acid blast", 50, mob), ("flamestrike", 50, mob)]


def test_every_spell_of_stock_asks():
    """Each affect and each damage of a core spell goes through SpellCtx, so
    that a pack can change it."""
    direct = []
    for path in sorted((ROOT / "src/packs/core/spells").glob("*.py")):
        source = path.read_text(encoding="utf-8")
        tree = ast.parse(source)
        deals = damages = False
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                if node.func.attr in ("affect_add", "affect_join"):
                    direct.append("%s:%d %s" % (path.name, node.lineno, node.func.attr))
                deals |= node.func.attr == "damage" and ast.unparse(node.func.value) == "fight"
                damages |= node.func.attr == "roll_damage"
        if deals and not damages:
            direct.append("%s: damage with no roll_damage" % path.name)
    assert direct == []


# --- who may cast it ------------------------------------------------------------------


def test_a_pack_stops_a_spell_as_it_takes_effect(pack, two):
    ch, mob = two
    assert hooks.spell_stopped(ch, "fly", ch) is False
    told = pack(
        "a/one.py",
        """
@api.hook(api.hooks.spell_stopped)
def no(ch, sn, target):
    told.append((sn, target))
    if sn != "fly":
        return None
    ch.send("Too heavy.\\n")
    return True
""",
    )
    ch.captured.clear()
    cast_at("fly", ch, ch)
    assert "".join(ch.captured) == "Too heavy.\n" and not ch.is_affected(AffectFlag.FLYING)
    sword = spawn_item(SWORD, ch)
    cast_at("bless", ch, sword, kind=merc.TARGET_ITEM)
    cast_at("mass invis", ch, None, kind=merc.TARGET_NONE)
    assert told == [("fly", ch), ("bless", sword), ("mass invis", None)]
    sword.extract()


# --- its numbers ----------------------------------------------------------------------


@pytest.fixture
def tables(booted_world):
    yield
    read_tables.read_tables()
    assert const.skill_table["acid blast"].beats == 12


def _folder(tmp_path, name, rows):
    folder = tmp_path / name
    folder.mkdir()
    (folder / "skill_table.json").write_text(json.dumps(rows))
    return str(folder)


def _core():
    from rom24 import packs

    return [pack.data_dir for pack in packs.active()]


def test_a_row_changes_the_numbers_of_another_packs_spell(tables, tmp_path):
    spell = const.skill_table["acid blast"]
    rows = {"acid blast": {"__override__": True, "beats": 24, "min_mana": 3, "msg_off": "Gone."}}
    read_tables.read_tables(locs=[*_core(), _folder(tmp_path, "zz", rows)])
    now = const.skill_table["acid blast"]
    assert (now.beats, now.min_mana, now.msg_off) == (24, 3, "Gone.")
    assert (now.slot, now.spell_fun, now.noun_damage) == (spell.slot, spell.spell_fun, spell.noun_damage)
    const.SPELLS.restore()  # as a live reload of the spell's code does
    assert const.skill_table["acid blast"].beats == 24
    more = {"acid blast": {"__override__": True, "beats": 36}}
    read_tables.read_tables(locs=[*_core(), str(tmp_path / "zz"), _folder(tmp_path, "yy", more)])
    now = const.skill_table["acid blast"]
    assert (now.beats, now.min_mana) == (36, 3)


@pytest.mark.parametrize(
    ("row", "told"),
    [
        ({"beats": 24}, "registers a spell of that name"),
        ({"__override__": True, "beats": "24"}, "row 'acid blast', field 'beats'"),
        ({"__override__": True, "beets": 24}, "row 'acid blast', field 'beets'"),
    ],
)
def test_a_wrong_row_for_a_spell(tables, tmp_path, row, told):
    with pytest.raises(ValueError, match=told):
        read_tables.read_tables(locs=[*_core(), _folder(tmp_path, "zz", {"acid blast": row})])
    assert const.skill_table["acid blast"].beats == 12


# --- good and evil --------------------------------------------------------------------


def test_the_stock_sides(two):
    ch, _mob = two
    for alignment, side in ((350, "good"), (349, "neutral"), (-349, "neutral"), (-350, "evil")):
        ch.alignment = alignment
        assert hooks.alignment_side(ch) == side
        for owner in (ch.is_good(), state_checks.IS_GOOD(ch)):
            assert owner == (side == "good")
        for owner in (ch.is_evil(), state_checks.IS_EVIL(ch)):
            assert owner == (side == "evil")
        for owner in (ch.is_neutral(), state_checks.IS_NEUTRAL(ch)):
            assert owner == (side == "neutral")


def test_a_pack_says_what_is_good(pack, two):
    ch, mob = two
    pack(
        "a/one.py",
        """
@api.hook(api.hooks.alignment_side)
def side(ch):
    return "good" if ch.alignment > 0 else "evil" if ch.alignment < 0 else "neutral"
""",
    )
    ch.alignment = 1
    assert ch.is_good() and state_checks.IS_GOOD(ch) and not ch.is_neutral()
    ch.alignment = -1
    assert ch.is_evil() and state_checks.IS_EVIL(ch)
    mob.alignment = 1
    ch.captured.clear()
    cast_at("frenzy", ch, mob)
    assert "".join(ch.captured) == "Your god doesn't seem to like the cityguard\n" and not mob.is_affected("frenzy")
