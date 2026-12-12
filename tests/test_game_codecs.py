"""The JSON codec of handler_game.AFFECT_DATA.

It has ``to_json(outer_encoder=None)``
and ``from_json(data, outer_decoder=None)``. instance.to_json and
instance.from_json pass themselves in as the outer codec. Before wave 7 Task 12
each default was json.JSONEncoder.default or json.JSONDecoder.decode, taken
unbound, so a call with no codec raised TypeError ("missing 1 required
positional argument"). Tasks 8, 9 and 10 fixed the same fault in Bit, the
character classes and the world classes (since deleted,
tests/test_character_codecs.py, tests/test_world_codecs.py). With no codec,
each class now uses the instance codec. No stock counterpart: stock writes an
affect as text (save.c fwrite_char "Affc"), and saves no socials or helps.
"""

import pytest

from rom24 import handler_game, instance


def _affect():
    return handler_game.AFFECT_DATA(
        where=0, type="armor", level=12, duration=24, location=17, modifier=-20, bitvector=0
    )


@pytest.mark.parametrize("make", [_affect])
def test_to_json_with_no_encoder_uses_the_instance_codec(make):
    obj = make()
    assert obj.to_json() == obj.to_json(instance.to_json)


@pytest.mark.parametrize("make", [_affect])
def test_from_json_with_no_decoder_uses_the_instance_codec(make):
    original = make()
    data = original.to_json(instance.to_json)
    loaded = type(original).from_json(data)
    expected = type(original).from_json(data, instance.from_json)
    assert type(loaded) is type(expected) is type(original)
    assert loaded.__dict__ == expected.__dict__ == original.__dict__


@pytest.mark.parametrize(
    "cls", [handler_game.AFFECT_DATA]
)
def test_from_json_with_no_decoder_returns_other_data_as_it_is(cls):
    data = {"not": "a game object"}
    assert cls.from_json(data) is data
