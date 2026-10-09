"""Task 1 (wave 3 backlog item 3): pfile_dir must stay inside PLAYER_DIR.

Why: handler_pc.pfile_dir(name) (src/rom24/handler_pc.py) joins `name` into
settings.PLAYER_DIR with no check, and do_delete (act_comm.c do_delete's
unlink() becomes shutil.rmtree in the port, src/packs/core/commands/
do_delete.py) rmtree's the result. Today every name passes
nanny.check_parse_name (isalpha, 2-12 chars), so this path cannot be
reached yet. This is defense in depth against a future caller with an
unchecked name deleting outside PLAYER_DIR.
"""
import os
import shutil

import pytest

from helpers import make_pc, run, spawn_item

from rom24 import handler_pc, settings


@pytest.mark.parametrize(
    "bad", ["../evil", "a/../../x", "/abs", "..", "b/Bub", "", None]
)
def test_pfile_dir_refuses_names_that_escape_player_dir(bad):
    with pytest.raises(ValueError):
        handler_pc.pfile_dir(bad)


def test_pfile_dir_accepts_a_normal_name():
    path = handler_pc.pfile_dir("Bub")
    assert os.path.realpath(path).startswith(
        os.path.realpath(settings.PLAYER_DIR) + os.sep
    )


def test_do_delete_skips_rmtree_when_pfile_dir_refuses_the_path(booted_world, monkeypatch, discord):
    """A refused pfile_dir must not stop the quit, and must not rmtree.

    do_quit's own ch.save(logout=True, force=True) calls the module-global
    pfile_dir twice (save_stub, then save) before do_delete makes its own
    post-quit lookup to find the folder to remove. Let the quit's own calls
    through so the save (stock's do_quit via do_delete) really happens, and
    raise only on do_delete's later lookup -- the one this task guards.
    """
    pc = make_pc(name="Dlescape")
    real_pfile_dir = handler_pc.pfile_dir
    calls = {"n": 0}

    def _flaky(name):
        calls["n"] += 1
        if calls["n"] <= 2:
            return real_pfile_dir(name)
        raise ValueError("pfile path escapes PLAYER_DIR: %r" % name)

    monkeypatch.setattr(handler_pc, "pfile_dir", _flaky)

    rmtree_calls = []
    monkeypatch.setattr(shutil, "rmtree", lambda *a, **k: rmtree_calls.append((a, k)))

    out = run(pc, "delete")
    assert "Type delete again to confirm this command." in out

    out = run(pc, "delete")
    assert "Alas, all good things must come to an end." in out
    assert rmtree_calls == []
    assert discord.drain() == []


def test_item_save_refuses_an_escaping_player_name_before_writing(booted_world):
    """Fix round 1: Item.save built the same unchecked PLAYER_DIR path
    handler_pc.pfile_dir used to build (src/rom24/handler_item.py, the
    player_name branch of save()). It now routes through
    handler_pc.pfile_dir, so an escaping name raises before anything is
    written -- no new folder under PLAYER_DIR, no item file."""
    pc = make_pc(name="Itemowner")
    item = spawn_item(3032, pc)  # a bag, landed in pc's inventory

    with pytest.raises(ValueError, match="escapes PLAYER_DIR"):
        item.save(in_inventory=True, player_name="../evil", force=True)

    assert os.listdir(settings.PLAYER_DIR) == []


def test_item_load_refuses_an_escaping_player_name_before_reading(booted_world):
    """Items.load had its own fallback `raise ValueError("Cannot find
    %s" % target_file)` for an ordinary missing file (line 647), so a
    plain pytest.raises(ValueError) alone cannot tell "refused for
    escaping PLAYER_DIR" apart from "walked PLAYER_DIR and found
    nothing". Match on pfile_dir's own message to pin down which one
    actually fired, and use an instance_id nothing has registered so the
    "already loaded" early return (line 613) cannot hide either case."""
    from rom24 import handler_item

    with pytest.raises(ValueError, match="escapes PLAYER_DIR"):
        handler_item.Items.load(instance_id=999999999, player_name="../evil")


def test_item_save_and_load_round_trip_through_pfile_dir(booted_world):
    """A normal player_name still saves to exactly where pfile_dir says."""
    pc = make_pc(name="Itemrt")
    item = spawn_item(3032, pc)

    item.save(in_inventory=True, player_name=pc.name, force=True)

    expected_dir = handler_pc.pfile_dir(pc.name)
    saved_file = os.path.join(expected_dir, "inventory", "%d-item.json" % item.instance_id)
    assert os.path.isfile(saved_file)
