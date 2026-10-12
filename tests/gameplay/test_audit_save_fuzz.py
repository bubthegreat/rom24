"""Wave 3 Task 17 fuzz: every pfile under src/data/players round-trips.

Each test copies one real pfile into the test's scratch PLAYER_DIR (the
root conftest points settings.PLAYER_DIR at tmp_path), so the real folder
is only read. The copy's instance ids are moved above every id the test
world holds, as a live boot's would be (the instance tracker is kept across
reboots). Then the character loads, saves and loads again.

What must hold:
- The first load keeps every field stock fwrite_char writes and fread_char
  reads as it is, except the ones stock sets at load (save.c 539-693):
  those are listed in LOAD_SETS below.
- The save and the second load give back every field the first load had.
  Only the affect and extra description lists come back reversed (stock
  fread_char/fread_obj/fread_pet prepend each one), and only the objects
  stock fwrite_obj writes come back (save.c 420-423).
- No error reaches Discord.
"""
import json
import logging
import pathlib

import pytest

from helpers import copy_pfile_with_fresh_ids

from rom24 import handler_item, handler_pc, instance, merc, settings

REPO_PLAYERS = pathlib.Path(__file__).resolve().parents[2] / "src" / "data" / "players"
PC_KEY = "__class__/rom24.handler_pc.Pc"
ITEM_KEY = "__class__/rom24.handler_item.Items"
AFFECT_KEY = "__class__/rom24.handler_game.AFFECT_DATA"
BIT_KEY = "__class__/rom24.bit.Bit"

# Fields a load sets whatever the pfile holds (stock load_char_obj and
# fread_char), the port's own bookkeeping, and the ids the port clears.
LOAD_SETS = {
    # fread_char "Room" finds the room by vnum (1036-1043).
    "_environment",
    "_room_vnum",
    # never written: new_char / new_pcdata / load_char_obj values.
    "confirm_delete",
    "prefix",
    "buffer",
    "gen_data",
    "timer",
    "wait",
    "daze",
    "reply",
    "was_in_room",
    "on",
    "master",
    "leader",
    "pet",
    "_fighting",
    # "initialize race" (631-653).
    "dam_type",
    "size",
    "form",
    "parts",
    "imm_flags",
    "res_flags",
    "vuln_flags",
    "affected_by",
    # Sk/Gr read back through skill_lookup and gn_add; race skills added.
    "learned",
    "group_known",
    # Affc prepends; objects only as fwrite_obj writes them.
    "affected",
    "inventory",
    "slots",
    "carry_number",
    "carry_weight",
    # Titl, End (hit/mana/move for the time away), Act 0, Pos fighting.
    "_title",
    "hit",
    "mana",
    "move",
    "act",
    "position",
    # Vers 5, Gold/Silv clamps and the version < 4 gold fixup.
    "version",
    "gold",
    "silver",
    # The port's login and played-time bookkeeping and file markers.
    "_last_login",
    "_last_logout",
    "logon",
    "played",
    "list_order",
    "logoff",
    "pet_save",
    "alias",
    "id",
}

# Parity wave 4 Task 3: the one-time repairs in Pc._repair_wave4 (items 23
# and 36) can change _trust or condition on the very first load of a pfile
# with no "wave4" in its "repairs" list -- but only for the exact saved
# value each repair targets, never any other. Rather than exempting both
# fields outright (which would hide an over-broad repair touching a value
# it should leave alone), the first-load check below computes the one
# value each repair is allowed to produce and requires every other value
# to survive unchanged. Of the local pfiles, Ztestchar's saved trust is 1,
# but at level 1, so the trust repair (item 23) leaves it alone; Bub's
# trust is 0. Bub, Smoke165 and Ztestchar all hold condition
# [48, 48, 48, 0], so all three change on load (item 36).
_WAVE4_FIELDS = {"_trust", "condition"}


def _wave4_expected(key, value, original):
    """What `key` must read after a first load, given its saved `value` in
    `original` (the full saved Pc fields) -- the repair's own narrow
    condition from Pc._repair_wave4, or `value` unchanged if it does not
    apply. Mirrors the repair exactly, so a mutant that is broader (or
    narrower) than the real one shows up as a mismatch here."""
    if "wave4" in (original.get("repairs") or []):
        return value
    level = original.get("level", 0)
    if key == "_trust":
        return 0 if (value == 1 and level > 1) else value
    if key == "condition":
        return [0, 48, 48, 48] if value == [48, 48, 48, 0] else value
    return value


def _player_names():
    if not REPO_PLAYERS.is_dir():
        return []
    return sorted(p.parent.name for p in REPO_PLAYERS.glob("*/*/player.json"))


def _encode(obj):
    return json.loads(json.dumps(obj, default=instance.to_json, sort_keys=True))


def _objects(ch):
    """{id: encoded object} for everything ch carries, nested too."""
    found = {}
    stack = list(ch.inventory) + [i for i in ch.equipped.values() if i]
    while stack:
        item_id = stack.pop()
        item = instance.items.get(item_id)
        if item is None or item_id in found:
            continue
        found[item_id] = _encode(item)[ITEM_KEY]
        stack.extend(item.inventory)
    return found


def _kept_ids(ch):
    return ch._pfile_object_ids()


def _gone(ch):
    if ch is None or ch.instance_id not in instance.characters:
        return
    room = ch.in_room
    if room is not None and ch.instance_id not in room.people:
        ch._environment = None
        room.put(ch)
    ch.extract(True)


def _meaning(value):
    """A Bit is its bits (an older pfile wrote the whole flag table with
    them, a newer one names the table), and a set has no order."""
    if isinstance(value, dict) and BIT_KEY in value:
        return ("bits", value[BIT_KEY]["bits"])
    if isinstance(value, dict) and "__type__/set" in value:
        return ("set", sorted(json.dumps(_meaning(v), sort_keys=True) for v in value["__type__/set"]))
    if isinstance(value, dict):
        return {k: _meaning(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_meaning(v) for v in value]
    return value


def _keyword(ed):
    return ed.keyword if hasattr(ed, "keyword") else next(iter(ed.values()))["keyword"]


def _text(ed):
    return ed.description if hasattr(ed, "description") else next(iter(ed.values()))["description"]


def _own_reversed(vnum, encoded_eds):
    """An object's extra descriptions after a reload: its own (the head)
    reversed, then a fresh copy of its index's list as it is now (wave 4
    Task 5, item 21: the saved copy is never kept). When no tail can be
    split off as the index's copy and there are entries that could be a
    stale one, the load keeps them all in the file's order and adds no
    copy (fix rounds 2 and 3)."""
    index_eds = instance.item_templates[vnum].extra_descr
    own, tail = handler_item.split_index_tail(encoded_eds, index_eds, key=_keyword, text=_text)
    if index_eds and not tail and own:
        return own
    return own[::-1] + json.loads(json.dumps(list(index_eds), default=instance.to_json))


# Object fields a pfile load sets (fread_obj): checked one by one above.
OBJECT_LOAD_SETS = {"owner", "material", "condition", "affected", "extra_descr"}


def _type_of(encoded_affect):
    return next(iter(encoded_affect.values()))["type"]


def _location_of(encoded_affect):
    return next(iter(encoded_affect.values()))["location"]


def _affect_types(encoded):
    return [a[AFFECT_KEY]["type"] if AFFECT_KEY in a else a for a in encoded]


@pytest.mark.parametrize("name", _player_names())
def test_every_pfile_round_trips(booted_world, discord, monkeypatch, caplog, name):
    monkeypatch.setattr(merc, "current_time", 1_800_000_000)
    caplog.set_level(logging.WARNING, logger="rom24.handler_item")
    original, files = copy_pfile_with_fresh_ids(REPO_PLAYERS / name[0].lower() / name, name)

    first = second = None
    try:
        first = handler_pc.Pc.load(name)
        assert first is not None, "%s did not load" % name
        snap1 = _encode(first)[PC_KEY]
        objects1 = _objects(first)
        kept = _kept_ids(first)
        assert bool(objects1) == bool(original.get("inventory")), "%s: no objects loaded" % name

        # The first load keeps every field of each object's file, except
        # the ones stock's fread_obj sets (save.c 1344-1664, row 9).
        for item_id, fields1 in objects1.items():
            saved = files[item_id]
            for key, value in saved.items():
                if key in OBJECT_LOAD_SETS:
                    continue
                assert _meaning(fields1.get(key)) == _meaning(value), (
                    "%s: object %d's %s changed at load" % (name, item_id, key)
                )
            assert fields1["owner"] == ""
            template = instance.item_templates[saved["vnum"]]
            assert fields1["material"] == template.material
            want = 0 if saved.get("condition") == template.condition else saved.get("condition")
            assert fields1["condition"] == want
            assert fields1["extra_descr"] == _own_reversed(saved["vnum"], saved.get("extra_descr", []))
            kept_affects = [
                a for a in saved.get("affected", [])
                if not (_type_of(a) == -1 and (not saved.get("enchanted") or _location_of(a) == merc.APPLY_SPELL_AFFECT))
            ]
            assert _affect_types(fields1["affected"])[: len(kept_affects)] == _affect_types(kept_affects)[::-1]

        # The first load keeps every field it does not set itself. _trust
        # and condition are not in LOAD_SETS: they may change, but only to
        # the one value Pc._repair_wave4 would produce (_wave4_expected);
        # any other saved value must survive untouched.
        for key, value in original.items():
            if key in LOAD_SETS or key not in snap1:
                continue
            want = _wave4_expected(key, value, original) if key in _WAVE4_FIELDS else value
            assert _meaning(snap1[key]) == _meaning(want), "%s: %s changed at load" % (name, key)

        first.save()
        _gone(first)
        first = None
        second = handler_pc.Pc.load(name)
        assert second is not None, "%s did not load after a save" % name
        snap2 = _encode(second)[PC_KEY]
        objects2 = _objects(second)

        # Every field survives the save and the second load.
        assert set(snap2) == set(snap1)
        for key in snap1:
            if key in ("affected", "_last_login"):
                continue
            assert _meaning(snap2[key]) == _meaning(snap1[key]), "%s: %s did not survive" % (name, key)
        assert _affect_types(snap2["affected"]) == _affect_types(snap1["affected"])[::-1]

        # Every object fwrite_obj writes survives with its fields.
        assert set(objects2) == set(objects1) & kept
        for item_id, fields2 in objects2.items():
            fields1 = objects1[item_id]
            for key in fields1:
                if key == "affected":
                    assert _affect_types(fields2[key]) == _affect_types(fields1[key])[::-1]
                elif key == "extra_descr":
                    assert fields2[key] == _own_reversed(fields1["vnum"], fields1[key])
                elif key == "inventory":
                    assert fields2[key] == [i for i in fields1[key] if i in kept]
                else:
                    assert _meaning(fields2[key]) == _meaning(fields1[key]), (
                        "%s: object %d's %s did not survive" % (name, item_id, key)
                    )
        # Every real pfile's extra descriptions end in a copy that matches
        # its index's today (wave 4 Task 5). _own_reversed uses the same
        # split_index_tail as the load, so check the load's own verdict
        # too: a split that never found the copy would warn here.
        assert "adding no index copy" not in caplog.text
        assert discord.drain() == []
    finally:
        _gone(first)
        _gone(second)


def test_the_real_player_folder_is_only_read(booted_world):
    """The fuzz copies from src/data/players; it never writes there."""
    assert pathlib.Path(settings.PLAYER_DIR).resolve() != REPO_PLAYERS.resolve()
