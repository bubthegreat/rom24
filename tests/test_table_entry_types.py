"""The table entry types of const.py and tables.py (wave 7 Task 8).

For the type checker, each entry type is a NamedTuple class with typed
fields, under ``if TYPE_CHECKING:``. At run time the ``else`` branch runs:
the same collections.namedtuple call as before. typing_ast_diff reports
both files as changed, because it keeps an ``if TYPE_CHECKING:`` that has
an ``else``. This pins that the run-time classes did not change: the same
name, module and fields, built by collections.namedtuple (a
typing.NamedTuple class would keep ``__annotations__`` and
``__orig_bases__``).
"""

from collections import OrderedDict

import pytest

from rom24 import const, tables

ENTRY_TYPES = [
    (tables, "clan_type", ("name", "who_name", "hall", "independent")),
    (tables, "position_type", ("name", "short_name")),
    (tables, "flag_type", ("name", "bit", "settable")),
    (const, "race_type", ("name", "pc_race", "act", "aff", "off", "imm", "res", "vuln", "form", "parts")),
    (
        const,
        "pc_race_type",
        ("name", "who_name", "points", "class_mult", "skills", "stats", "max_stats", "size"),
    ),
    (
        const,
        "skill_type",
        (
            "name",
            "skill_level",
            "rating",
            "spell_fun",
            "target",
            "minimum_position",
            "pgsn",
            "slot",
            "min_mana",
            "beats",
            "noun_damage",
            "msg_off",
            "msg_obj",
        ),
    ),
    (const, "group_type", ("name", "rating", "spells")),
    (
        const,
        "guild_type",
        (
            "name",
            "who_name",
            "attr_prime",
            "weapon",
            "guild_rooms",
            "skill_adept",
            "thac0_00",
            "thac0_32",
            "hp_min",
            "hp_max",
            "fMana",
            "base_group",
            "default_group",
        ),
    ),
    (const, "weapon_type", ("name", "vnum", "type", "gsn")),
    (const, "str_app_type", ("tohit", "todam", "carry", "wield")),
    (const, "int_app_type", ("learn",)),
    (const, "wis_app_type", ("practice",)),
    (const, "dex_app_type", ("defensive",)),
    (const, "con_app_type", ("hitp", "shock")),
    (const, "attack_type", ("name", "noun", "damage")),
    (const, "wiznet_type", ("name", "bit", "level")),
    (const, "liq_type", ("name", "color", "proof", "full", "thirst", "food", "ssize")),
]


@pytest.mark.parametrize("module, name, fields", ENTRY_TYPES, ids=[name for _, name, _ in ENTRY_TYPES])
def test_each_entry_type_is_still_the_plain_namedtuple(module, name, fields):
    cls = getattr(module, name)
    assert cls.__name__ == name
    assert cls.__module__ == module.__name__
    assert cls._fields == fields
    assert cls.__bases__ == (tuple,)
    assert not getattr(cls, "__annotations__", None)
    assert "__orig_bases__" not in vars(cls)


def test_every_namedtuple_in_the_two_modules_is_pinned():
    found = {
        (module.__name__, name)
        for module in (const, tables)
        for name, value in vars(module).items()
        if isinstance(value, type) and issubclass(value, tuple) and hasattr(value, "_fields")
    }
    assert found == {(module.__name__, name) for module, name, _ in ENTRY_TYPES}


# const.py dropped `from typing import *` (wave 7 Task 8). Before, that
# import replaced collections.OrderedDict with typing.OrderedDict, whose
# call also builds a collections.OrderedDict. Each table is still one.
ORDERED_TABLES = [
    (tables, "clan_table"),
    (tables, "position_table"),
    (tables, "sex_table"),
    (tables, "act_flags"),
    (tables, "plr_flags"),
    (tables, "affect_flags"),
    (tables, "off_flags"),
    (tables, "imm_flags"),
    (tables, "form_flags"),
    (tables, "part_flags"),
    (tables, "comm_flags"),
    (tables, "exit_flags"),
    (tables, "vuln_flags"),
    (const, "race_table"),
    (const, "pc_race_table"),
    (const, "skill_table"),
    (const, "group_table"),
    (const, "guild_table"),
    (const, "weapon_table"),
    (const, "str_app"),
    (const, "int_app"),
    (const, "wis_app"),
    (const, "dex_app"),
    (const, "con_app"),
    (const, "attack_table"),
    (const, "wiznet_table"),
    (const, "liq_table"),
]


def test_each_table_is_a_collections_ordered_dict():
    assert [name for module, name in ORDERED_TABLES if type(getattr(module, name)) is not OrderedDict] == []
    assert type(const.title_table) is dict
    assert type(const.spell_lookup_dict) is dict
    assert type(tables.size_table) is list
    assert const.OrderedDict is OrderedDict


# Each entry type has a twin for the type checker: a NamedTuple class under
# `if TYPE_CHECKING:`. ty reads only the twin's fields, and the game uses
# only the runtime namedtuple's, so a field added to one and not the other
# would type-check against fields the game does not have.
def _type_checking_twins(module):
    import ast
    import inspect

    tree = ast.parse(inspect.getsource(module))
    twins = {}
    for node in ast.walk(tree):
        test = getattr(node, "test", None)
        if not isinstance(node, ast.If) or getattr(test, "id", getattr(test, "attr", None)) != "TYPE_CHECKING":
            continue
        for stub in node.body:
            if isinstance(stub, ast.ClassDef) and any(
                getattr(base, "id", getattr(base, "attr", None)) == "NamedTuple" for base in stub.bases
            ):
                twins[stub.name] = tuple(
                    stmt.target.id
                    for stmt in stub.body
                    if isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name)
                )
    return twins


def test_each_type_checking_twin_has_the_runtime_fields():
    found = {}
    for module in (const, tables):
        for name, fields in _type_checking_twins(module).items():
            found[(module.__name__, name)] = fields
    assert set(found) == {(module.__name__, name) for module, name, _ in ENTRY_TYPES}
    wrong = {
        key: (fields, getattr(module, key[1])._fields)
        for module in (const, tables)
        for key, fields in found.items()
        if key[0] == module.__name__ and fields != getattr(module, key[1])._fields
    }
    assert wrong == {}
