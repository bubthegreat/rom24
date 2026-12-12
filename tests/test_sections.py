"""Pack sections (rom24.sections): the data a pack keeps on an area, a room, a
mob, an object or a player, in its own part of the file."""

import datetime
import json
from typing import Annotated

import pytest

from rom24 import sections
from rom24.flags import AffectFlag, Names


@pytest.fixture(autouse=True)
def registry(monkeypatch):
    monkeypatch.setattr(sections, "_sections", {})


def _cabal():
    @sections.section("player", "kbk")
    class Cabal(sections.Section):
        cabal: str = ""
        merits: int = 0
        kills: list[str] = []

    return Cabal


def test_a_packs_data_becomes_its_model():
    Cabal = _cabal()
    held = sections.read("player", {"kbk": {"cabal": "knight", "merits": 3}})
    assert held == {"kbk": Cabal(cabal="knight", merits=3)}
    assert json.loads(json.dumps(sections.write(held))) == {"kbk": {"cabal": "knight", "merits": 3}}


def test_a_missing_section_starts_with_its_defaults_and_is_not_written():
    Cabal = _cabal()
    held = sections.read("player", {})
    assert held == {"kbk": Cabal()}
    assert sections.write(held) == {}
    assert sections.read("room", {}) == {}  # another kind has none


def test_two_things_never_share_a_default():
    _cabal()
    one, two = sections.read("player", {}), sections.read("player", {})
    one["kbk"].kills.append("ogre")
    assert two["kbk"].kills == []


def test_the_data_of_a_pack_that_is_off_is_kept_unread():
    _cabal()
    saved = {"other": {"deep": [1, {"a": None}]}, "odd": 3}
    held = sections.read("player", saved)
    assert sections.write(held) == saved


@pytest.mark.parametrize(
    "saved, told",
    [
        ({"merrits": 3}, "section 'kbk', field 'merrits': Extra inputs"),
        ({"merits": "3"}, "section 'kbk', field 'merits': Input should be a valid integer"),
        ([], "section 'kbk': "),
    ],
)
def test_a_wrong_section_is_refused_and_named(saved, told):
    _cabal()
    with pytest.raises(sections.SectionError, match=told):
        sections.read("player", {"kbk": saved})


def test_a_wrong_value_cannot_be_set_later():
    held = _cabal()()
    held.merits = 4
    with pytest.raises(ValueError):
        held.merits = "many"
    with pytest.raises(ValueError):
        held.merrits = 4


def test_every_field_needs_a_default():
    """A player made before the pack came has no saved value."""
    with pytest.raises(sections.SectionError, match="Bad.*'cabal' has no default"):

        @sections.section("player", "kbk")
        class Bad(sections.Section):
            cabal: str


def test_one_class_for_each_kind_and_pack():
    Cabal = _cabal()
    sections.section("player", "kbk")(Cabal)  # the same one again

    class Second(sections.Section):
        pass

    with pytest.raises(sections.SectionError, match="kbk.*player.*Cabal.*Second"):
        sections.section("player", "kbk")(Second)
    sections.section("room", "kbk")(Second)


def test_every_kind_of_value_survives_a_file():
    """JSON has no set, tuple, number key or flag. What write makes of one,
    read must take back."""

    @sections.section("player", "kbk")
    class Rich(sections.Section):
        marks: set[str] = set()
        home: tuple[int, int] = (0, 0)
        kills: dict[int, int] = {}
        aff: AffectFlag = AffectFlag(0)
        named: Annotated[AffectFlag, Names(AffectFlag)] = AffectFlag(0)
        since: datetime.datetime | None = None

    held = {
        "kbk": Rich(
            marks={"a", "b"}, home=(1, 2), kills={3000: 2}, aff=AffectFlag.HASTE, named=AffectFlag.SLOW,
            since=datetime.datetime(2026, 12, 12, 8, 30),
        )
    }
    saved = json.loads(json.dumps(sections.write(held)))
    assert saved["kbk"]["named"] == ["slow"]
    assert sections.read("player", saved) == held


def test_a_section_that_could_not_be_read_back_is_not_written():
    """A change inside a list is not checked when it is made."""
    held = {"kbk": _cabal()()}
    held["kbk"].kills.append(3)
    with pytest.raises(sections.SectionError, match="section 'kbk', field 'kills.0'"):
        sections.write(held)


def test_a_wrong_default_is_refused():
    with pytest.raises(sections.SectionError, match="Bad.*'merits'"):

        @sections.section("player", "kbk")
        class Bad(sections.Section):
            merits: int = "none"
