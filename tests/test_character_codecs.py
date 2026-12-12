"""The JSON codecs of the row-9 character classes.

Equipped and Pc each have ``to_json(outer_encoder=None)`` and
``from_json(data, outer_decoder=None)``. instance.to_json and
instance.from_json pass themselves in as the outer codec. Before wave 7
Task 9 each default was json.JSONEncoder.default or json.JSONDecoder.decode,
taken unbound, so a call with no codec raised TypeError ("missing 1
required positional argument"). Task 8 fixed the same fault in Bit
(since deleted). With no codec, each class now uses the instance
codec. No stock counterpart: stock writes a pfile as text (save.c
fwrite_char, fwrite_obj).
"""

import pytest
from helpers import make_pc

from rom24 import equipment, handler_pc, instance

pytestmark = pytest.mark.usefixtures("booted_world")


def _equipped():
    slots = equipment.Equipped()
    slots._equipped["light"] = 7
    slots._equipped["main_hand"] = 11
    return slots


def test_equipped_to_json_with_no_encoder_uses_the_instance_codec():
    slots = _equipped()
    assert slots.to_json() == slots.to_json(instance.to_json)


def test_pc_to_json_with_no_encoder_uses_the_instance_codec():
    pc = make_pc("Codecone")
    assert pc.to_json() == pc.to_json(instance.to_json)


def test_equipped_from_json_with_no_decoder_uses_the_instance_codec():
    data = _equipped().to_json(instance.to_json)
    loaded = equipment.Equipped.from_json(data)
    expected = equipment.Equipped.from_json(data, instance.from_json)
    assert type(loaded) is type(expected) is equipment.Equipped
    assert loaded._equipped == expected._equipped == _equipped()._equipped


class _PcProbe(handler_pc.Pc):
    """Records what from_json builds it with, and builds nothing else."""

    def __init__(self, **kwargs):
        self.kwargs = kwargs

    def __del__(self):
        pass


@pytest.mark.parametrize("probe", [_PcProbe])
def test_character_from_json_with_no_decoder_uses_the_instance_codec(probe):
    # from_json builds its key from the module that defines from_json
    # (Npc's or Pc's) and the class it is called on.
    key ="__class__/%s.%s" % (probe.__mro__[1].__module__, probe.__name__)
    data = {key: {"name": "Probe", "level": 3}}
    loaded = probe.from_json(data)
    expected = probe.from_json(data, instance.from_json)
    assert type(loaded) is type(expected) is probe
    assert loaded.kwargs == expected.kwargs == {"name": "Probe", "level": 3}


@pytest.mark.parametrize(
    "cls", [equipment.Equipped, handler_pc.Pc]
)
def test_from_json_with_no_decoder_returns_other_data_as_it_is(cls):
    data = {"not": "a character"}
    assert cls.from_json(data) is data
