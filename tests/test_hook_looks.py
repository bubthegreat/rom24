"""The hooks of how things and people are shown (rom24.hooks, "what one
sees"), and the words of a worn place (api.wear_label): stock's answer with no
pack, and a pack's answer in stock's own commands."""

import sys

import pytest
from helpers import make_pc, run, spawn_item

from rom24 import equipment, hooks, instance, merc, registry, state_checks
from rom24.flags import AffectFlag, CommFlag, ExtraFlag, PlrFlag

SWORD, BAG, PLATE = 3022, 3032, 3046
HEAD = "from rom24 import api\ntold = []\n"


@pytest.fixture
def pack(booted_world, tmp_path):
    """pack(text, source): load a pack file. Gives back its `told` list."""
    sources = []

    def load(text, source="a/one.py"):
        path = tmp_path / source.replace("/", "_")
        path.write_text(HEAD + text)
        registry.load(str(path), source)
        sources.append(source)
        return sys.modules[registry._module_name(source)].told

    yield load
    registry.change([], gone=sources)


@pytest.fixture
def two(booted_world):
    two = [make_pc(name=name, level=50) for name in ("Seeone", "Seetwo")]
    yield two
    for ch in two:
        if ch.instance_id in instance.characters:
            ch.extract(True)


def said(ch):
    text = "".join(ch.captured)
    ch.captured.clear()
    return text


def told(ch, line):
    said(ch)
    run(ch, line)
    return said(ch)


# --- things --------------------------------------------------------------------------


def test_item_line_is_how_every_list_shows_an_object(pack, two):
    ch, other = two
    plate, bag = spawn_item(PLATE, ch), spawn_item(BAG, ch)
    sword = spawn_item(SWORD, bag)
    ch.equip(plate, True, False)
    sword.extra_flags |= ExtraFlag.HUM
    assert hooks.item_line(sword, ch, True) == "(Humming) a long sword"
    lines = {line: told(ch, line) for line in ("inventory", "equipment", "look in bag")}
    asked = pack(
        "@api.hook(api.hooks.item_line)\ndef line(item, viewer, short):\n    told.append((item.vnum, short))\n"
        "    return '<%%d>' %% item.vnum if item.vnum != %d else None\n" % BAG
    )
    assert told(ch, "look in bag") == "A bag holds:\n     <3022>\n" != lines["look in bag"]
    assert told(ch, "inventory") == lines["inventory"]  # None: stock's
    assert told(ch, "equipment") == "You are using:\n<worn on torso>     <3046>\n"
    assert "<worn on torso>     <3046>\n" in told(other, "look seeone")
    assert asked.count((SWORD, True)) == 1
    for item in (sword, bag, plate):
        item.extract()


def test_an_object_whose_line_is_empty_is_left_out(pack, two):
    ch, _other = two
    sword = spawn_item(SWORD, ch.in_room)
    words = sword.description
    assert words in told(ch, "look")
    pack("@api.hook(api.hooks.item_line)\ndef line(item, viewer, short):\n    return None if short else ''\n")
    assert words not in told(ch, "look")
    sword.extract()


def test_a_list_asks_item_line_once_for_each_object(pack, two):
    ch, _other = two
    items = [spawn_item(SWORD, ch) for _ in range(30)]
    asked = pack("@api.hook(api.hooks.item_line)\ndef line(item, viewer, short):\n    told.append(item)\n")
    assert told(ch, "inventory") == "You are carrying:\n(30) a long sword\n"
    assert len(asked) == 30
    for item in items:
        item.extract()


# --- people --------------------------------------------------------------------------


def test_char_marks_and_marks(pack, two):
    ch, other = two
    other.affected_by |= AffectFlag.HIDE | AffectFlag.SANCTUARY
    ch.affected_by |= AffectFlag.DETECT_HIDDEN
    other.act |= PlrFlag.KILLER
    assert hooks.char_marks(other, ch) == "(Hide) (White Aura) (KILLER) "
    pack("@api.hook(api.hooks.marks)\ndef mark(ch):\n    return '(M) '\n")
    assert hooks.char_marks(other, ch) == "(Hide) (White Aura) (KILLER) (M) "
    assert "(Hide) (White Aura) (KILLER) (M) Seetwo is here.\n" in told(ch, "look")
    pack(
        "@api.hook(api.hooks.char_marks)\ndef m(victim, viewer):\n    return '<%s by %s> ' % (victim.name, viewer.name)\n",
        "b/two.py",
    )
    assert "<Seetwo by Seeone> Seetwo is here.\n" in told(ch, "look")


def test_char_line(pack, two):
    ch, other = two
    other.title = "the Tall"
    assert hooks.char_line(other, ch) == "Seetwo the Tall is here.\n"
    ch.comm |= CommFlag.BRIEF
    other.position = merc.POS_SLEEPING
    assert hooks.char_line(other, ch) == "Seetwo is sleeping here.\n"
    pack("@api.hook(api.hooks.char_line)\ndef line(victim, viewer):\n    return 'A shape is here.\\n'\n")
    assert told(ch, "look").endswith("A shape is here.\n")


def test_name_seen_is_what_every_line_calls_one(pack, two, monkeypatch):
    ch, other = two
    assert hooks.name_seen(other, ch) == state_checks.PERS(other, ch) == "Seetwo"
    other.affected_by |= AffectFlag.INVISIBLE
    assert state_checks.PERS(other, ch) == "someone"
    pack(
        "@api.hook(api.hooks.name_seen)\ndef n(ch, viewer):\n    return 'a veiled one' if ch.name == 'Seetwo' else None\n"
    )
    assert state_checks.PERS(other, ch) == "a veiled one" and state_checks.PERS(ch, other) == "Seeone"
    said(ch)
    run(other, "say hi")
    assert said(ch) == "A veiled one says 'hi'\n"


def test_a_look_at_one(pack, two, monkeypatch):
    from rom24 import game_utils

    ch, other = two
    plate = spawn_item(PLATE, other)
    other.equip(plate, True, False)
    other.hit, other.max_hit = 80, 100
    monkeypatch.setattr(game_utils, "number_percent", lambda: 100)
    assert (hooks.description_seen(other, ch), hooks.gear_seen(other, ch)) == ("", True)
    assert [hooks.condition_words(other, n) for n in (100, 99, 89, 74, 49, 29, 14, -1)] == [
        " is in excellent condition.",
        " has a few scratches.",
        " has some small wounds and bruises.",
        " has quite a few wounds.",
        " has some big nasty wounds and scratches.",
        " looks pretty hurt.",
        " is in awful condition.",
        " is bleeding to death.",
    ]
    text = told(ch, "look seetwo")
    assert text.startswith("You see nothing special about") and "Seetwo has some small wounds and bruises.\n" in text
    assert text.endswith("Seetwo is using:\n<worn on torso>     a bronze breast plate\n")
    pack(
        "@api.hook(api.hooks.description_seen)\ndef d(victim, viewer):\n    return 'Only a [cloak].\\n'\n"
        "@api.hook(api.hooks.condition_words)\ndef c(victim, percent):\n    return ' is at %d.' % percent\n"
        "@api.hook(api.hooks.gear_seen)\ndef g(victim, viewer):\n    return False\n"
    )
    assert told(ch, "look seetwo") == "Only a [[cloak]].\nSeetwo is at 80.\n"
    plate.extract()


def test_show_people_may_take_the_whole_list(pack, two):
    ch, other = two
    assert "Seetwo is here.\n" in told(ch, "look")
    asked = pack(
        "@api.hook(api.hooks.show_people)\ndef p(viewer, people):\n    told.append(list(people))\n"
        "    viewer.send('A crowd.\\n')\n    return True\n"
    )
    assert told(ch, "look").endswith("A crowd.\n") and other.instance_id in asked[0]


# --- the room ------------------------------------------------------------------------


def test_too_dark_room_mark_and_room_lines(pack, two, monkeypatch):
    ch, _other = two
    room = ch.in_room
    assert not hooks.too_dark(ch, room) and hooks.room_mark(room, ch) == "" and hooks.room_lines(room, ch) == ""
    plain = told(ch, "look")
    for number in "12":
        pack("@api.hook(api.hooks.room_lines)\ndef l(room, viewer):\n    return 'Line.\\n'\n", number + "/l.py")
    pack("@api.hook(api.hooks.room_mark)\ndef m(room, viewer):\n    return ' <%d>' % room.vnum\n")
    assert told(ch, "look") == plain.replace(
        "%s\n  %s" % (room.name, room.description),
        "%s <%d>\n  %sLine.\nLine.\n" % (room.name, room.vnum, room.description),
    )
    monkeypatch.setattr(type(room), "is_dark", lambda room: True)
    assert hooks.too_dark(ch, room) and told(ch, "look").startswith("It is pitch black ... \n")
    pack("@api.hook(api.hooks.too_dark)\ndef d(ch, room):\n    return False\n", "b/d.py")
    assert told(ch, "look").startswith(room.name)


def test_an_immortal_with_holylight_sees_the_rooms_vnum(two):
    ch, _other = two
    ch.level = ch.trust = merc.MAX_LEVEL
    ch.act |= PlrFlag.HOLYLIGHT
    assert hooks.room_mark(ch.in_room, ch) == " [[Room %d]]" % ch.in_room.vnum


# --- the places -----------------------------------------------------------------------


def test_wear_label(pack, two):
    ch, _other = two
    before = list(merc.eq_slot_strings.items())
    cloak = spawn_item(PLATE, ch)
    ch.raw_equip(cloak, "about_body")
    assert told(ch, "equipment") == "You are using:\n<worn about body>   a bronze breast plate\n"
    pack("api.wear_label('about_body', '<over it all>       ')\n")
    assert told(ch, "equipment") == "You are using:\n<over it all>       a bronze breast plate\n"
    assert list(merc.eq_slot_strings) == [name for name, _words in before]  # it keeps its place
    registry.unload("a/one.py")
    assert list(merc.eq_slot_strings.items()) == before
    with pytest.raises(ValueError, match="no place of stock's"):
        pack("api.wear_label('tail', '<worn on tail>      ')\n", "b/tail.py")
    cloak.extract()


def test_a_pack_place_and_a_label_go_together_and_come_back(pack, two):
    before = list(merc.eq_slot_strings.items())
    pack("api.wear_slot('tail', 0, '<worn on tail>      ', '')\napi.wear_label('waist', '<girt>              ')\n")
    assert (
        merc.eq_slot_strings["tail"] == "<worn on tail>      "
        and merc.eq_slot_strings["waist"] == "<girt>              "
    )
    assert "tail" in equipment.PLACES.table
    registry.unload("a/one.py")
    assert list(merc.eq_slot_strings.items()) == before
