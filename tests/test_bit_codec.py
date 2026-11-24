"""Bit's JSON codec (rom24.bit.Bit.to_json and Bit.from_json).

instance.to_json and instance.from_json pass themselves in as the outer
codec. Each one is optional: with none given, Bit uses the same instance
codec. Before wave 7 the defaults were json.JSONEncoder.default and
json.JSONDecoder.decode, taken unbound, so a call with no codec raised
TypeError (found while typing bit.py, wave 7 Task 8). No stock
counterpart: stock writes flags as letters (save.c fwrite_flag).
"""

import json
from collections import OrderedDict

from rom24 import bit, instance, merc, tables


def _unregistered_table():
    """A flag table flag_registry does not know, so it is embedded."""
    return OrderedDict(
        [
            ("npc", tables.flag_type("npc", merc.ACT_IS_NPC, False)),
            ("sentinel", tables.flag_type("sentinel", merc.ACT_SENTINEL, True)),
        ]
    )


def test_to_json_with_no_encoder_uses_the_instance_codec():
    shared = bit.Bit(merc.ACT_IS_NPC, flags=tables.act_flags)
    embedded = bit.Bit(merc.ACT_SENTINEL, flags=_unregistered_table())
    assert shared.to_json() == shared.to_json(instance.to_json)
    assert embedded.to_json() == embedded.to_json(instance.to_json)


def _saved(original):
    """The Bit's JSON as the pfile loader hands it over: json.load's
    object_hook (instance.from_json) has already decoded every inner object,
    so only the Bit's own object is left."""

    def hook(obj):
        if any(key.startswith("__class__/") for key in obj):
            return obj
        return instance.from_json(obj)

    return json.loads(json.dumps(original.to_json(instance.to_json)), object_hook=hook)


def test_from_json_with_no_decoder_uses_the_instance_codec():
    for original in (
        bit.Bit(merc.ACT_IS_NPC, flags=tables.act_flags),
        bit.Bit(merc.ACT_SENTINEL, flags=_unregistered_table()),
        bit.Bit(merc.ACT_IS_NPC, flags=[tables.act_flags, tables.plr_flags]),
    ):
        data = _saved(original)
        loaded = bit.Bit.from_json(data)
        expected = bit.Bit.from_json(data, instance.from_json)
        assert isinstance(loaded, bit.Bit)
        assert loaded.bits == expected.bits == original.bits
        assert repr(loaded) == repr(expected) == repr(original)


def test_from_json_with_no_decoder_returns_other_data_as_it_is():
    data = {"not": "a bit"}
    assert bit.Bit.from_json(data) is data
