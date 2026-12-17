"""The rows of the pack tables: pydantic models in const.py and tables.py.

Each row is a JSON object with named fields, checked as it is read. Stock's
tables are C arrays of structs (const.c, tables.c); the fields keep the names
the engine always read.
"""

import json
from collections import OrderedDict

import pytest
from pydantic import ValidationError

from rom24 import const, flags, tables
from rom24.flags import ActFlag, AffectFlag, FormFlag, ImmFlag, WizFlag

ELF = {
    "name": "elf",
    "act": [],
    "aff": ["infrared"],
    "off": [],
    "imm": [],
    "res": ["charm"],
    "vuln": ["iron"],
    "form": ["edible", "sentient"],
    "parts": ["head"],
}


def _errors(row, data):
    with pytest.raises(ValidationError) as caught:
        row.model_validate(data)
    return {".".join(map(str, e["loc"])): e["msg"] for e in caught.value.errors()}


def test_a_race_row_holds_flag_values_and_writes_their_names():
    row = const.Race.model_validate(json.loads(json.dumps(ELF)))
    assert row.aff is AffectFlag.INFRARED and row.act == ActFlag(0)
    assert row.form == FormFlag.EDIBLE | FormFlag.SENTIENT and type(row.form) is FormFlag
    assert row.res == ImmFlag.CHARM and row.vuln == ImmFlag.IRON
    assert row.model_dump(mode="json") == ELF


def test_a_wiznet_row_holds_one_flag():
    row = const.wiznet_type.model_validate({"name": "ticks", "bit": "ticks", "level": 52})
    assert row.bit is WizFlag.TICKS
    assert row.model_dump(mode="json") == {"name": "ticks", "bit": "ticks", "level": 52}


def test_a_wiznet_row_takes_one_name_only():
    row = {"name": "ticks", "bit": "ticks", "level": 52}
    assert "['ticks']" in _errors(const.wiznet_type, {**row, "bit": ["ticks"]})["bit"]
    for bits in (WizFlag(0), WizFlag.TICKS | WizFlag.SITES):
        with pytest.raises(Exception, match="is not one WizFlag"):
            const.wiznet_type.model_validate({**row, "bit": bits}).model_dump(mode="json")


def test_a_row_takes_a_packs_flag(monkeypatch):
    monkeypatch.setattr(flags, "_names", {family: dict(known) for family, known in flags._names.items()})
    camouflage = flags.flag(AffectFlag, "camouflage", 1 << 30)
    row = const.Race.model_validate({**ELF, "aff": ["camouflage"]})
    assert row.aff == camouflage
    assert row.model_dump(mode="json")["aff"] == ["camouflage"]


def test_a_bit_with_no_name_is_written_by_its_number():
    """Stock's areas set a few bits that stock has no name for, and the pack
    that named a bit may be off."""
    row = const.Race.model_validate({**ELF, "aff": AffectFlag(1 << 40 | 1)})
    assert row.model_dump(mode="json")["aff"] == ["blind", "bit_40"]
    assert const.Race.model_validate({**ELF, "aff": ["bit_40", "blind"]}) == row
    assert "'bit_64'" in _errors(const.Race, {**ELF, "aff": ["bit_64"]})["aff"]


@pytest.mark.parametrize(
    "change, field, told",
    [
        ({"aff": ["nope"]}, "aff", "'nope'"),
        ({"aff": 512}, "aff", "list of flag names"),
        ({"aff": [512]}, "aff", "512"),
        ({"aff": ["infra"]}, "aff", "'infra'"),  # a file holds whole names
        ({"aff": [["infrared"]]}, "aff", "['infrared']"),
        ({"affects": []}, "affects", "Extra inputs"),
        ({"name": 1}, "name", "valid string"),
        ({"name": 3}, "name", "valid string"),
    ],
)
def test_a_bad_field_is_refused_and_named(change, field, told):
    errors = _errors(const.Race, {**ELF, **change})
    assert list(errors) == [field] and told in errors[field]


def test_a_number_as_text_is_refused():
    assert "valid integer" in _errors(const.con_app_type, {"hitp": "3", "shock": 20})["hitp"]


def test_a_missing_field_is_named():
    assert _errors(const.con_app_type, {"hitp": 3}) == {"shock": "Field required"}


def test_a_row_cannot_be_changed():
    row = const.con_app_type(hitp=3, shock=20)
    with pytest.raises(ValidationError, match="frozen"):
        row.hitp = 4


def _skill(**change):
    return {
        "name": "axe",
        "skill_level": {"mage": 1},
        "rating": {"mage": 6},
        "spell_fun": None,
        "target": 0,
        "minimum_position": 7,
        "pgsn": None,
        "slot": 0,
        "min_mana": 0,
        "beats": 0,
        "noun_damage": "",
        "msg_off": "!Axe!",
        "msg_obj": "",
        **change,
    }


def test_a_skills_spell_function():
    """None is spell_null; "NULL" in a file is stock's NULL, "reserved"'s."""
    assert const.skill_type.model_validate(_skill()).spell_fun is None
    null = const.skill_type.model_validate(_skill(spell_fun="NULL"))
    assert null.spell_fun is const.SPELL_FUN_NULL
    assert null.model_dump(mode="json") == _skill(spell_fun="NULL")
    assert const.skill_type.model_validate(_skill()).model_dump(mode="json") == _skill()

    def cast(*args):
        pass

    spell = const.skill_type(**_skill(spell_fun=cast))
    assert spell.spell_fun is cast
    with pytest.raises(Exception, match="a spell's function cannot be written"):
        spell.model_dump(mode="json")
    assert "spell_fun" in _errors(const.skill_type, _skill(spell_fun="fireball"))


def test_each_table_keeps_its_order():
    """Prefix lookups walk the tables in order."""
    ordered = (
        tables.clan_table,
        tables.position_table,
        tables.sex_table,
        const.race_table,
        const.pc_race_table,
        const.skill_table,
        const.group_table,
        const.guild_table,
        const.weapon_table,
        const.str_app,
        const.int_app,
        const.wis_app,
        const.dex_app,
        const.con_app,
        const.attack_table,
        const.wiznet_table,
        const.liq_table,
    )
    assert {type(table) for table in ordered} == {OrderedDict}
