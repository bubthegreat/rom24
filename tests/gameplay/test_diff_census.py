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
