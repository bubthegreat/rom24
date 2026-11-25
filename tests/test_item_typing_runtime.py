"""The two runtime changes wave 7 Task 10 made in handler_item.py.

Typing handler_item changed two things that typing_ast_diff reports. Each
keeps the old behavior; these tests pin it (they pass on the code before
the change too).

1. ``ItemValue`` names its element type in its base,
   ``collections.abc.Sequence["int | str"]``. At run time the subscript is
   a GenericAlias whose ``__mro_entries__`` gives the plain Sequence ABC,
   so the bases, the MRO and the slots are as before.

2. ``Items.load`` with ``fresh_id`` makes the fresh copy inside the branch
   that reads the file (it was a second ``if fresh:`` after the ``with``,
   which ty cannot match with the first). The steps and their order are
   the same: read the raw JSON, give the object a new id and no holder,
   record the copy, then decode it. Only the file is still open while the
   copy is made. Stock has no ids: fread_obj (save.c 1375) makes a new
   object for every one a pfile holds (wave-5 ruling "an object id held by
   two pfiles becomes two objects").
"""

import collections.abc
import json
import os

import pytest
from helpers import make_pc, spawn_item

from rom24 import handler_item, handler_pc, instance

pytestmark = pytest.mark.usefixtures("booted_world")

BAG = 3032  # a container (Midgaard's general store bag)
SWORD = 3021  # a sword (as tests/gameplay/test_wave5_pfile_ids.py)


def test_item_value_keeps_the_plain_sequence_base():
    cls = handler_item.ItemValue
    assert cls.__bases__ == (collections.abc.Sequence,)
    assert cls.__mro__ == (
        cls,
        collections.abc.Sequence,
        collections.abc.Reversible,
        collections.abc.Collection,
        collections.abc.Sized,
        collections.abc.Iterable,
        collections.abc.Container,
        object,
    )
    assert cls.__slots__ == ("_item",)


def test_item_value_is_still_a_slotted_sequence_view():
    pc = make_pc(name="Valview", level=10)
    sword = spawn_item(SWORD, pc)
    try:
        view = sword.value
        assert isinstance(view, collections.abc.Sequence)
        assert not hasattr(view, "__dict__")
        assert list(view) == list(sword._value[:4]) + [handler_item.stock_weapon_flags(sword)]
        assert view[1:3] == sword._value[1:3]
    finally:
        pc.extract(True)


def test_a_fresh_load_records_its_copy_before_its_contents_load():
    pc = make_pc(name="Freshrec", level=10)
    bag = spawn_item(BAG, pc)
    sword = spawn_item(SWORD, bag)
    pc.save()
    copies = {}
    copy = None
    try:
        copy = handler_item.Items.load(
            instance_id=bag.instance_id,
            player_name="Freshrec",
            fresh_id=True,
            live_before=set(instance.items),
            copies=copies,
        )
        (inner,) = copy.inventory
        # The bag's copy and then its content's copy, each under its old id.
        assert copies == {bag.instance_id: copy.instance_id, sword.instance_id: inner}
        assert copy._environment is None
        assert instance.items[bag.instance_id] is bag
    finally:
        if copy is not None:
            copy.extract()
        pc.extract(True)


def test_a_fresh_load_of_a_file_with_no_object_raises_and_makes_nothing():
    pc = make_pc(name="Freshbad", level=10)
    bag = spawn_item(BAG, pc)
    pc.save()
    path = os.path.join(handler_pc.pfile_dir("Freshbad"), "inventory", "%d-item.json" % bag.instance_id)
    with open(path, "w") as fp:
        json.dump({"not": "an object"}, fp)
    before = set(instance.items)
    top = instance.max_instance_id
    copies = {}
    try:
        with pytest.raises(TypeError, match="Could not load instance"):
            handler_item.Items.load(
                instance_id=bag.instance_id,
                player_name="Freshbad",
                fresh_id=True,
                copies=copies,
            )
        # No id was handed out, no copy recorded, and no object made.
        assert instance.max_instance_id == top
        assert copies == {}
        assert set(instance.items) == before
    finally:
        pc.extract(True)
