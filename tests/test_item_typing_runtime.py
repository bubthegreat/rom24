"""Items.load with ``fresh_id``.

It reads the raw JSON, gives the object a new id and no holder, records the
copy, then decodes it. Stock has no ids: fread_obj (save.c 1375) makes a new
   object for every one a pfile holds (wave-5 ruling "an object id held by
   two pfiles becomes two objects").
"""

import json
import os

import pytest
from helpers import make_pc, spawn_item

from rom24 import handler_item, handler_pc, instance, player_files

pytestmark = pytest.mark.usefixtures("booted_world")

BAG = 3032  # a container (Midgaard's general store bag)
SWORD = 3021  # a sword (as tests/gameplay/test_wave5_pfile_ids.py)


def test_a_fresh_load_records_the_copy_of_a_bag_and_of_its_content():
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
        # The bag's copy and its content's copy, each under its old id.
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
        with pytest.raises(player_files.PlayerFileError, match="is in the old form"):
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
