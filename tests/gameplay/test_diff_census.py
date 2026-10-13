"""Parity wave 4, Task 9 (the world census): differences the census found
in the port's area data.

Stock fread_string (db.c 2293-2390, case '\\r' at 2344) skips every '\\r' it reads. Four
strings in the stock area files hold a bare '\\r' at the start of a line.
The old conversion read the files with Python's universal newlines, which
turn a lone '\\r' into '\\n', so the port's strings had one line end too
many: an extra blank line in `look` and in `stat room`
(tools/stock_audit/fix_area_cr.py).
"""
from rom24 import instance

EXIT = "__class__/rom24.world_classes.Exit"


def _exit_keyword(vnum, door):
    room = instance.room_templates[vnum]
    return room.exit[door].keyword


def test_black_gyvel_long_description_has_one_line_end(booted_world):
    """plains.are #301: "...and tiny\\n\\rblood red flowers." in stock."""
    assert instance.item_templates[301].description == (
        "Some black gyvel is lying here, dark green with black leaves and tiny\nblood red flowers."
    )


def test_new_thalos_exit_keywords_have_one_line_end(booted_world):
    """newthalos.are rooms 9689 (door 2), 9703 and 9704 (door 0)."""
    assert _exit_keyword(9689, 2) == "secret door\n"
    assert _exit_keyword(9703, 0) == "cell\ncell"
    assert _exit_keyword(9704, 0) == "cell\ncell"


# --- census_descs_objs: an extra description with an empty text --------------
#
# sewer.are object 7209 (muddy boots) has one 'E' block whose keyword is a
# whole sentence ("The boots are muddy ...") and whose description is
# empty. Stock do_look (act_info.c 1117-1179) tests `pdesc != NULL`, so
# "look the" matches it and sends the empty text: only the prompt follows.
# The port tested the text for truth, so an empty one fell through to
# "You do not see that here."

import pytest  # noqa: E402

from helpers import _room, make_pc, run, spawn_item  # noqa: E402
from rom24 import world_classes  # noqa: E402

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
MUDDY_BOOTS = 7209


@pytest.mark.parametrize("where", ["carried", "room"])
def test_an_empty_object_extra_description_still_matches(booted_world, discord, where):
    """act_info.c 1120-1127 (carried) and 1151-1157 (in the room)."""
    pc = make_pc(name="Muddylook", room_vnum=ROOM)
    boots = spawn_item(MUDDY_BOOTS, pc if where == "carried" else _room(ROOM))
    try:
        assert run(pc, "look the") == ""
        assert discord.drain() == []
    finally:
        boots.extract()
        pc.extract(True)


def test_an_empty_room_extra_description_still_matches(booted_world, discord, monkeypatch):
    """act_info.c 1172-1179: the room's own extra descriptions."""
    pc = make_pc(name="Emptyedlook", room_vnum=ROOM)
    room = _room(ROOM)
    blank = world_classes.ExtraDescrData(keyword="blankness", description="")
    monkeypatch.setattr(room, "extra_descr", [blank])
    try:
        assert run(pc, "look blankness") == ""
        assert discord.drain() == []
    finally:
        pc.extract(True)
