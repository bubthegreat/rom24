"""The JSON codecs of the row-10 object and world classes.

Items, ExtraDescrData and Gen each
have ``to_json(outer_encoder=None)`` and ``from_json(data,
outer_decoder=None)``. instance.to_json and instance.from_json pass
themselves in as the outer codec. Before wave 7 Task 10 each default was
json.JSONEncoder.default or json.JSONDecoder.decode, taken unbound, so a
call with no codec raised TypeError ("missing 1 required positional
argument"). Task 8 fixed the same fault in Bit (since deleted),
and Task 9 in the character classes (tests/test_character_codecs.py). With
no codec, each class now uses the instance codec. No stock counterpart:
stock writes a pfile as text (save.c fwrite_obj), and saves no rooms or
areas.
"""

import pytest
from helpers import _room, spawn_item

from rom24 import handler_item, instance, merc, world_classes
from rom24.flags import ExtraFlag

pytestmark = pytest.mark.usefixtures("booted_world")


def _gen():
    gen = world_classes.Gen()
    gen.skill_chosen = {"dagger": True}
    gen.points_chosen = 7
    return gen


def _extra_descr():
    return world_classes.ExtraDescrData(keyword="sign", description="It reads: hello.\n")


@pytest.fixture
def item():
    obj = spawn_item(merc.OBJ_VNUM_SCHOOL_DAGGER, _room(merc.ROOM_VNUM_TEMPLE))
    obj.extra_flags |= ExtraFlag.GLOW
    yield obj
    obj.extract()


def test_items_to_json_with_no_encoder_uses_the_instance_codec(item):
    assert item.to_json() == item.to_json(instance.to_json)


@pytest.mark.parametrize("make", [_extra_descr, _gen])
def test_world_class_to_json_with_no_encoder_uses_the_instance_codec(make):
    obj = make()
    assert obj.to_json() == obj.to_json(instance.to_json)


class _ItemsProbe(handler_item.Items):
    """Records what from_json builds it with, and builds nothing else."""

    def __init__(self, **kwargs):
        self.kwargs = kwargs

    def __del__(self):
        pass


@pytest.mark.parametrize("probe", [_ItemsProbe])
def test_registered_class_from_json_with_no_decoder_uses_the_instance_codec(probe):
    # from_json builds its key from the module that defines from_json and
    # the class it is called on. A real Items, Room or Area would register
    # itself, so a probe records the fields instead.
    key = "__class__/%s.%s" % (probe.__mro__[1].__module__, probe.__name__)
    data = {key: {"name": "Probe", "vnum": 3}}
    loaded = probe.from_json(data)
    expected = probe.from_json(data, instance.from_json)
    assert type(loaded) is type(expected) is probe
    assert loaded.kwargs == expected.kwargs == {"name": "Probe", "vnum": 3}


@pytest.mark.parametrize("make", [_extra_descr, _gen])
def test_world_class_from_json_with_no_decoder_uses_the_instance_codec(make):
    original = make()
    data = original.to_json(instance.to_json)
    loaded = type(original).from_json(data)
    expected = type(original).from_json(data, instance.from_json)
    assert type(loaded) is type(expected) is type(original)
    assert loaded.__dict__.keys() == expected.__dict__.keys()
    assert loaded.to_json(instance.to_json) == expected.to_json(instance.to_json) == data


@pytest.mark.parametrize(
    "cls",
    [
        handler_item.Items,
        world_classes.ExtraDescrData,
        world_classes.Gen,
    ],
)
def test_from_json_with_no_decoder_returns_other_data_as_it_is(cls):
    data = {"not": "a world object"}
    assert cls.from_json(data) is data
