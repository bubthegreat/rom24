"""The JSON codec of auth.TwoFactorAuth.

TwoFactorAuth has ``to_json(outer_encoder=None)`` and
``from_json(data, outer_decoder=None)``. instance.to_json and
instance.from_json pass themselves in as the outer codec. Before wave 7
Task 13 the defaults were json.JSONEncoder.default and
json.JSONDecoder.decode, taken unbound, so a call with no codec raised
TypeError ("missing 1 required positional argument"). Tasks 8, 9, 10 and 12
fixed the same fault in the other codec classes (tests/test_bit_codec.py,
tests/test_character_codecs.py, tests/test_world_codecs.py,
tests/test_game_codecs.py). With no codec, TwoFactorAuth now uses the
instance codec. No stock counterpart: stock ROM has no authenticator.
"""

from rom24 import auth, instance


def _auth():
    return auth.TwoFactorAuth("abcd-efgh-ijkl-mnop")


def test_to_json_with_no_encoder_uses_the_instance_codec():
    obj = _auth()
    assert obj.to_json() == obj.to_json(instance.to_json)


def test_from_json_with_no_decoder_uses_the_instance_codec():
    original = _auth()
    data = original.to_json(instance.to_json)
    loaded = auth.TwoFactorAuth.from_json(data)
    expected = auth.TwoFactorAuth.from_json(data, instance.from_json)
    assert type(loaded) is type(expected) is auth.TwoFactorAuth
    assert loaded.secret == expected.secret == original.secret
    assert loaded.__dict__ == expected.__dict__ == original.__dict__


def test_from_json_with_no_decoder_returns_other_data_as_it_is():
    data = {"not": "an authenticator"}
    assert auth.TwoFactorAuth.from_json(data) is data
