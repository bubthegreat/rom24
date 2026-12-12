"""The flag families (rom24.flags): stock's names and bits, the bits a pack
adds, and the form flags are saved in."""

import copy
import enum
import json

import pytest

from rom24 import const, flags, instance, merc
from rom24.flags import (
    ActFlag, AffectFlag, CommFlag, ExtraFlag, FormFlag, ImmFlag, PlrFlag, RoomFlag, WeaponFlag, WearFlag, WizFlag,
)

FAMILIES = [
    v for v in vars(flags).values() if isinstance(v, type) and issubclass(v, enum.IntFlag) and v is not enum.IntFlag
]
CAMOUFLAGE = 1 << 30  # KBK's ee; stock's highest affect bit is dd (29)


@pytest.fixture
def registry(monkeypatch):
    """Put the flag registry back after a test that adds flags."""
    monkeypatch.setattr(flags, "_names", copy.deepcopy(flags._names))
    monkeypatch.setattr(flags, "_unsettable", dict(flags._unsettable))


def test_there_are_seventeen_families():
    assert len(FAMILIES) == 17


@pytest.mark.parametrize("family", FAMILIES)
def test_clearing_a_flag_keeps_a_bit_above_the_class(family):
    """Python builds ~ only as wide as the class. Each class ends with ANY
    (64 bits), so clearing a core flag leaves a pack's higher bit alone."""
    first, high = next(iter(family)), family(1 << 62)
    assert (first | high) & ~first == high


# --- names ------------------------------------------------------------------

# tables.c affect_flags, in its order. Bit 11 (AFF_UNUSED_FLAG) has no name.
AFFECT_NAMES = (
    "blind invisible detect_evil detect_invis detect_magic detect_hidden detect_good sanctuary faerie_fire "
    "infrared curse - poison protect_evil protect_good sneak hide sleep charm flying pass_door haste calm plague "
    "weaken dark_vision berserk swim regeneration slow"
).split()


def test_the_affect_names_and_bits_are_stocks():
    expected = {name: 1 << bit for bit, name in enumerate(AFFECT_NAMES) if name != "-"}
    assert list(flags.names(AffectFlag).items()) == list(expected.items())


def test_the_flags_the_flag_command_leaves_alone_are_stocks():
    """tables.c marks these FALSE."""
    fixed = {family.__name__: [name for name, flag in flags.names(family).items() if not flags.is_settable(flag)]
             for family in FAMILIES}
    assert {family: found for family, found in fixed.items() if found} == {
        "ActFlag": ["npc"],
        "PlrFlag": [name for name in flags.names(PlrFlag) if name != "permit"],
        "CommFlag": ["noemote", "noshout", "notell", "nochannels", "snoop_proof"],
    }


def test_wiznet_names_match_the_table(booted_world):
    rows = [(row.name, row.bit) for row in const.wiznet_table.values()]
    assert [(name, int(f)) for name, f in flags.names(WizFlag).items()] == rows


def test_lookup_takes_the_first_prefix_in_any_case():
    assert flags.lookup(AffectFlag, "DETECT") is AffectFlag.DETECT_EVIL
    assert flags.lookup(AffectFlag, "sl") is AffectFlag.SLEEP
    assert flags.lookup(AffectFlag, "nosuch") is None
    assert flags.lookup(AffectFlag, "") is None


def test_the_omni_flag_is_hidden_from_names():
    assert "omni" not in flags.names(PlrFlag)
    assert PlrFlag.OMNI == 1 << 27
    assert not flags.is_settable(PlrFlag.OMNI)


# --- a pack's flags ---------------------------------------------------------


def test_a_pack_adds_a_flag(registry):
    flag = flags.flag(AffectFlag, "camouflage", CAMOUFLAGE)
    assert type(flag) is AffectFlag and flag == CAMOUFLAGE
    assert list(flags.names(AffectFlag))[-1] == "camouflage"
    assert flags.lookup(AffectFlag, "camo") == flag
    assert flags.is_settable(flag)
    assert "camouflage" not in flags.names(ActFlag)
    # Found while planning: without ANY, this cleared CAMOUFLAGE too.
    assert (flag | AffectFlag.BLIND) & ~AffectFlag.BLIND == flag


def test_the_same_flag_added_again_is_the_same_flag(registry):
    first = flags.flag(AffectFlag, "camouflage", CAMOUFLAGE)
    assert flags.flag(AffectFlag, "camouflage", CAMOUFLAGE) == first
    assert list(flags.names(AffectFlag)).count("camouflage") == 1


def test_a_flag_can_be_kept_from_the_flag_command(registry):
    assert not flags.is_settable(flags.flag(AffectFlag, "camouflage", CAMOUFLAGE, settable=False))


@pytest.mark.parametrize(
    "family, name, bit, told",
    [
        (AffectFlag, "waterbreathing", 1 << 27, "swim"),  # stock's bit
        (AffectFlag, "camouflage", 1 << 31, "camouflage"),  # the name has another bit
        (AffectFlag, "other", CAMOUFLAGE, "camouflage"),  # another pack's bit
        (PlrFlag, "seeall", 1 << 27, "omni"),  # a hidden flag's bit
        (AffectFlag, "two", 3, "one bit"),
        (AffectFlag, "none", 0, "one bit"),
        (AffectFlag, "wide", 1 << 64, "one bit"),
    ],
)
def test_a_clash_is_refused_and_names_both(registry, family, name, bit, told):
    flags.flag(AffectFlag, "camouflage", CAMOUFLAGE)
    before = flags.names(family)
    with pytest.raises(flags.FlagError) as caught:
        flags.flag(family, name, bit)
    assert name in str(caught.value) and told in str(caught.value)
    assert flags.names(family) == before


def test_a_declared_override_takes_the_bit_and_its_place(registry):
    place = list(flags.names(AffectFlag)).index("swim")
    flag = flags.flag(AffectFlag, "waterbreathing", 1 << 27, override=True)
    names = flags.names(AffectFlag)
    assert "swim" not in names
    assert list(names).index("waterbreathing") == place and names["waterbreathing"] == flag


def test_names_gives_a_copy():
    flags.names(AffectFlag).clear()
    assert flags.names(AffectFlag)


# --- the saved form ---------------------------------------------------------

KEY = "__class__/rom24.bit.Bit"
SAVED = [
    (ActFlag, {"flags_refs": ["act_flags", "plr_flags"]}),
    (PlrFlag, {"flags_refs": ["act_flags", "plr_flags"]}),
    (AffectFlag, {"flags_ref": "affect_flags"}),
    (flags.OffFlag, {"flags_ref": "off_flags"}),
    (ImmFlag, {"flags_ref": "imm_flags"}),
    (FormFlag, {"flags_ref": "form_flags"}),
    (flags.PartFlag, {"flags_ref": "part_flags"}),
    (CommFlag, {"flags_ref": "comm_flags"}),
    (flags.ExitFlag, {"flags_ref": "exit_flags"}),
    (WizFlag, {"flags_ref": "wiznet_table"}),
]


@pytest.mark.parametrize("family, ref", SAVED)
def test_a_flag_value_is_saved_in_the_old_form_and_read_back(family, ref):
    """A bit no name knows (a pack that is off) is kept."""
    value = family((1 << 41) | (0 if family is PlrFlag else 1))
    data = json.loads(json.dumps(flags.saved(value)))
    assert data == {KEY: {"bits": int(value), **ref}}
    loaded = flags.from_saved(data)
    assert type(loaded) is family and loaded == value


def test_a_room_flag_is_saved_as_a_number():
    value = flags.saved(RoomFlag.DARK | RoomFlag.LAW)
    assert type(value) is int and value == (1 << 0) | (1 << 18)


def _old_table(family):
    """The whole flag table, as old player files hold it."""
    return {
        "__type__/OrderedDict": [
            [name, {"__type__/namedtuple": {"type": "flag_type", "fields": ["name", "bit", "settable"],
                                            "values": [name, int(flag), True]}}]
            for name, flag in flags.names(family).items()
        ]
    }


@pytest.mark.parametrize("family", [AffectFlag, ImmFlag, FormFlag, flags.PartFlag, CommFlag, WizFlag])
@pytest.mark.parametrize("decoded", [False, True])
def test_a_whole_saved_table_gives_its_family(family, decoded):
    table = _old_table(family)
    if decoded:  # json.load's object_hook has already been through it
        table = json.loads(json.dumps(table), object_hook=instance.from_json)
    loaded = flags.from_saved({KEY: {"bits": 5, "flags": table}})
    assert type(loaded) is family and loaded == 5


@pytest.mark.parametrize("bits, family", [(1 | 1 << 8, ActFlag), (1 << 16, PlrFlag)])
def test_a_saved_act_is_a_mobs_when_it_has_the_npc_bit(bits, family):
    both = _old_table(ActFlag)
    both["__type__/OrderedDict"] += _old_table(PlrFlag)["__type__/OrderedDict"]
    for inner in ({"flags_refs": ["act_flags", "plr_flags"]}, {"flags": both}):
        loaded = flags.from_saved({KEY: {"bits": bits, **inner}})
        assert type(loaded) is family and loaded == bits


def test_a_saved_value_with_no_table_is_a_number():
    assert flags.from_saved({KEY: {"bits": 5, "flags": None}}) == 5


# --- an object's saved flags -------------------------------------------------


def _sets(**names):
    keys = ("equips_to", "item_attributes", "item_restrictions", "weapon_attributes")
    return {flags.ITEM_KEY: {key: {"__type__/set": names.get(key, [])} for key in keys}}


def test_an_objects_flags_are_saved_as_the_old_name_sets():
    held = flags.ItemFlags(
        ExtraFlag.GLOW | ExtraFlag.NO_DROP, WearFlag.TAKE | WearFlag.FINGER | WearFlag.NO_SAC, WeaponFlag.SHARP
    )
    data = flags.saved_item(held, light=False)
    assert data == _sets(
        equips_to=["left_finger", "right_finger"],
        item_attributes=["glow", "take"],
        item_restrictions=["no_drop", "no_sac"],
        weapon_attributes=["sharp"],
    )
    assert flags.item_from_saved(json.loads(json.dumps(data))) == held


def test_a_lights_slot_is_written_and_is_no_wear_flag():
    data = flags.saved_item(flags.ItemFlags(ExtraFlag(0), WearFlag.TAKE, WeaponFlag(0)), light=True)
    assert data[flags.ITEM_KEY]["equips_to"] == {"__type__/set": ["light"]}
    assert flags.item_from_saved(data).wear == WearFlag.TAKE


def test_every_object_flag_survives_the_name_sets():
    for member in ExtraFlag:
        held = flags.ItemFlags(member, WearFlag(0), WeaponFlag(0))
        assert flags.item_from_saved(flags.saved_item(held, False)) == held
    for member in WearFlag:
        held = flags.ItemFlags(ExtraFlag(0), member, WeaponFlag(0))
        assert flags.item_from_saved(flags.saved_item(held, False)) == held
    for member in WeaponFlag:
        held = flags.ItemFlags(ExtraFlag(0), WearFlag(0), member)
        assert flags.item_from_saved(flags.saved_item(held, False)) == held


def test_the_old_shop_inventory_name_is_the_inventory_flag():
    """The reset used to store ITEM_INVENTORY as "shop_inventory"."""
    loaded = flags.item_from_saved(_sets(item_attributes=["shop_inventory", "glow"]))
    assert loaded.extra == ExtraFlag.INVENTORY | ExtraFlag.GLOW


def test_a_name_no_core_flag_has_is_dropped():
    assert flags.item_from_saved(_sets(item_attributes=["camouflage"])) == (0, 0, 0)
