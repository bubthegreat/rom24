"""Parity wave 5 Task 7 (backlog Data 2 and Data 3): object ids in pfiles.
Stock is ROM 2.4b6 (.superpowers/ref/rom24b6/src).

Stock objects have no ids. fread_obj (save.c 1344) makes a new object
for each one a pfile holds (create_object, 1375) and gives it to the
character or to its container (obj_to_char / obj_to_obj, 1527-1530). So
two pfiles that hold "the same" object give each character its own copy.

The port saves each carried object under its instance id
(<Name>/inventory/<id>-item.json). Two pfiles can hold the same id: a
crash between two saves, or data an old bug left behind. The second
character to log in kept the id in its list while the first held the
live object, so both listed one object. Now the second pfile's copy
loads as a new object with a fresh id (owner ruling, wave 5: "an object
id held by two pfiles becomes two objects"). A duplicate inside one
pfile keeps the old rule: the first holder keeps it.

The boot counts instance ids on from the highest id in any pfile's item
file names and login stubs (db._max_pfile_instance_id). A hand-made name
of 245 nines pushed the counter so far that the next item file name was
too long to open. Now an id above db.MAX_PFILE_ID (10**18 - 1) is
ignored, with a warning, in an item file name and in a login stub.
"""
import json
import logging
import os
import shutil

import pytest
from helpers import _room, make_pc, spawn_item

from rom24 import comm, db, handler_item, handler_pc, instance, merc, nanny, settings
from rom24.miniboa.telnet import TelnetClient

# midgaard "a small sword" (weapon, level 0). The brief's 3022, "a long
# sword", is level 7: a level 1 character's save does not write it (stock
# fwrite_obj, save.c 420-423, skips an object more than two levels above
# the character), and a level 1 character may not wield it.
SWORD = 3021
BAG = 3032  # midgaard "a bag" (container)
ITEM_KEY = "__class__/rom24.handler_item.Items"
PC_KEY = "__class__/rom24.handler_pc.Pc"


# --- copied from tests/gameplay/test_unique_player_ids.py -----------------


class _FakeSock:
    """Just enough of a socket for TelnetClient: captures what gets sent."""

    def __init__(self):
        self.sent = []

    def fileno(self):
        return 1

    def send(self, data):
        self.sent.append(data)
        return len(data)

    def close(self):
        pass


def _type(d, line):
    """One input line through the game loop's input pass, then one output
    pass. Returns what reached the socket."""
    start = len(d.sock.sent)
    d.command_list.append(line)
    d.cmd_ready = True
    comm.process_input()
    d.socket_send()
    return b"".join(d.sock.sent[start:]).decode("cp1252").replace("\r\n", "\n")


@pytest.fixture
def logins(booted_world, monkeypatch, tmp_path):
    """Opens connections at the "Name:" prompt, wired the way the game loop
    wires them. Each one is closed (its character extracted) afterwards."""
    # Every pfile here goes to this test's tmp dir, never src/data/players.
    player_dir = os.path.realpath(settings.PLAYER_DIR)
    assert player_dir.startswith(os.path.realpath(str(tmp_path)) + os.sep)
    monkeypatch.setattr(merc, "descriptor_list", [])
    # Not the first player ever, so no promotion to implementor.
    open(os.path.join(settings.PLAYER_DIR, "someone"), "w").close()
    made = []

    def connect():
        d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
        comm.init_descriptor(d)
        d.send_buffer = ""  # drop the greeting
        made.append(d)
        return d

    yield connect
    for d in made:
        ch = d.character
        if (
            d.is_connected(nanny.con_playing)
            and ch is not None
            and ch.instance_id in instance.characters
        ):
            ch.extract(True)
        comm.close_socket(d)


# con_get_name, con_confirm_new_name, con_get_new_password,
# con_confirm_new_password, con_get_new_race, con_get_new_sex,
# con_get_new_class, con_get_alignment, con_default_choice,
# con_pick_weapon, and a Return for con_read_motd.
def _creation(name):
    return [name, "y", "secret1", "secret1", "human", "m", "warrior", "n", "n", "sword", ""]


def _settle(d):
    """Run any line still queued, and page through paged text (the newbie
    help), which takes every line until it ends."""
    while d.cmd_ready:
        comm.process_input()
    while d.showstr_point is not None:
        _type(d, "")


def _play(d, line):
    """Type a command once in the game."""
    _settle(d)
    return _type(d, line)


def _enter_game(d, name):
    """Create `name` on d and enter the game."""
    for line in _creation(name):
        _type(d, line)
    assert d.is_connected(nanny.con_playing)
    _settle(d)
    return d.character


def _saved(name):
    """The saved player.json for `name`."""
    path = os.path.join(settings.PLAYER_DIR, name[0].lower(), name, "player.json")
    with open(path) as fp:
        return json.load(fp)[PC_KEY]


def _write_saved(name, data):
    path = os.path.join(settings.PLAYER_DIR, name[0].lower(), name, "player.json")
    with open(path, "w") as fp:
        json.dump({PC_KEY: data}, fp)


def _make_saved_player(logins, name):
    """A finished character with a pfile, logged out."""
    d = logins()
    _enter_game(d, name)
    _play(d, "quit")
    assert not d.active
    _saved(name)  # the pfile is there


def _log_in(logins, name):
    """A new connection that logs `name` back in and enters the game."""
    d = logins()
    _type(d, name)
    _type(d, "secret1")
    assert d.is_connected(nanny.con_read_motd)
    _type(d, "")
    assert d.is_connected(nanny.con_playing)
    _settle(d)
    return d


# --- this task's helpers ---------------------------------------------------


def _held_ids(ch):
    """Every object id ch holds: carried, worn, and inside carried
    containers, at any depth."""
    ids = set()
    stack = list(ch.inventory) + [i for i in ch.equipped.values() if i]
    while stack:
        item_id = stack.pop()
        if item_id in ids:
            continue
        ids.add(item_id)
        stack.extend(getattr(instance.items[item_id], "inventory", []) or [])
    return ids


def _with_vnum(ch, vnum):
    """The ids ch holds (see _held_ids) of objects with this vnum."""
    return {i for i in _held_ids(ch) if instance.items[i].vnum == vnum}


def _quit(d):
    """Quit (which saves) and wait until the connection is gone."""
    _play(d, "quit")
    _settle(d)
    assert not d.active


def _item_dir(name):
    return os.path.join(handler_pc.pfile_dir(name), "inventory")


def _item_files(name):
    """Each item file in name's pfile: {file name: its JSON}."""
    folder = _item_dir(name)
    found = {}
    for fname in sorted(os.listdir(folder)):
        with open(os.path.join(folder, fname)) as fp:
            found[fname] = json.load(fp)
    return found


def _without_ids(files):
    """The item files' contents with the ids taken out: each object's own
    id, its holder's id and its contents' ids. Sorted, so the files'
    order does not matter."""
    out = []
    for data in files.values():
        fields = dict(data[ITEM_KEY])
        for key in ("instance_id", "_environment", "inventory"):
            fields.pop(key, None)
        out.append(fields)
    return sorted(out, key=lambda f: json.dumps(f, sort_keys=True))


def _copy_items(src_name, dst_name):
    for folder in ("inventory", "equipment"):
        src = os.path.join(handler_pc.pfile_dir(src_name), folder)
        dst = os.path.join(handler_pc.pfile_dir(dst_name), folder)
        if os.path.isdir(src):
            shutil.copytree(src, dst, dirs_exist_ok=True)


@pytest.fixture
def two_pfiles_at(logins):
    """A with a sword (carried, worn, in a bag, or in a bag inside a bag),
    saved and logged out;
    B, saved and logged out, whose pfile lists A's sword id at the same
    place, with a copy of A's item file.

    The objects are put on A with spawn_item (no immortal commands). The
    worn and bag cases then use the real "wield" and "put" commands. A new
    character carries and wears its starting outfit too, so A's whole
    pfile (outfit and sword) is what B's pfile shares."""

    def make(where, a_name="Holda", b_name="Holdb"):
        _make_saved_player(logins, a_name)
        _make_saved_player(logins, b_name)
        d = _log_in(logins, a_name)
        ch = d.character
        if where == "in a bag":
            spawn_item(BAG, ch)
        if where == "in a bag in a bag":
            outer = spawn_item(BAG, ch)
            inner = spawn_item(BAG, outer)
            sword = spawn_item(SWORD, inner)
        else:
            sword = spawn_item(SWORD, ch)
        if where == "worn":
            out = _play(d, "wield small")
            assert "You wield a small sword." in out
            assert ch.equipped["main_hand"] == sword.instance_id
        if where == "in a bag":
            out = _play(d, "put small bag")
            assert "You put a small sword in a bag." in out
        _quit(d)
        a = _saved(a_name)
        b = _saved(b_name)
        # Pc.to_json writes the carried list as "inventory" and the worn
        # slots as "slots".
        for key in ("inventory", "slots"):
            b[key] = a[key]
        _write_saved(b_name, b)
        _copy_items(a_name, b_name)
        return a_name, b_name

    return make


def _both_in(logins, a_name, b_name, order):
    """Log both in, in the given order. Returns (A's d, B's d)."""
    if order == "A first":
        da = _log_in(logins, a_name)
        db_ = _log_in(logins, b_name)
    else:
        db_ = _log_in(logins, b_name)
        da = _log_in(logins, a_name)
    return da, db_


# --- Data 2: an id two pfiles hold -----------------------------------------


WHERE = ["carried", "worn", "in a bag", "in a bag in a bag"]


@pytest.mark.parametrize("order", ["A first", "B first"])
@pytest.mark.parametrize("where", WHERE)
def test_a_shared_id_gives_each_character_its_own_object(
    two_pfiles_at, logins, where, order, discord, caplog
):
    caplog.set_level(logging.INFO)
    a_name, b_name = two_pfiles_at(where)
    shared = _saved(a_name)["inventory"]
    da, db_ = _both_in(logins, a_name, b_name, order)
    a_ids = _held_ids(da.character)
    b_ids = _held_ids(db_.character)
    assert a_ids.isdisjoint(b_ids)
    assert len(a_ids) == len(b_ids)
    assert sorted(instance.items[i].vnum for i in a_ids) == sorted(
        instance.items[i].vnum for i in b_ids
    )
    # Each object is held by the character that lists it.
    for d, ids in ((da, a_ids), (db_, b_ids)):
        for item_id in ids:
            assert instance.items[item_id].in_living is d.character
    if where == "worn":
        assert any(db_.character.equipped.values())
        assert any(da.character.equipped.values())
    if where == "worn":
        for d in (da, db_):
            (sword_id,) = _with_vnum(d.character, SWORD)
            assert d.character.equipped["main_hand"] == sword_id
    if where == "in a bag":
        for d in (da, db_):
            (bag_id,) = _with_vnum(d.character, BAG)
            (sword_id,) = instance.items[bag_id].inventory
            assert instance.items[sword_id].vnum == SWORD
            assert instance.items[sword_id]._environment == bag_id
    if where == "in a bag in a bag":
        for d in (da, db_):
            (outer_id,) = [
                i for i in d.character.inventory if instance.items[i].vnum == BAG
            ]
            (inner_id,) = instance.items[outer_id].inventory
            assert instance.items[inner_id].vnum == BAG
            assert instance.items[inner_id]._environment == outer_id
            (sword_id,) = instance.items[inner_id].inventory
            assert instance.items[sword_id].vnum == SWORD
            assert instance.items[sword_id]._environment == inner_id
            assert instance.items[sword_id].in_living is d.character
    # The second to log in loads the copies: one INFO line per object split,
    # nested ones too. Its carried list keeps the pfile's order.
    second = db_.character if order == "A first" else da.character
    first = da.character if order == "A first" else db_.character
    splits = [r for r in caplog.records if "loaded as" in r.getMessage()]
    assert len(splits) == len(a_ids)
    assert len(second.inventory) == len(shared)
    for old, new in zip(shared, second.inventory):
        assert (
            "Pc.__init__: %s's item %d is also %s's; loaded as %d."
            % (second.name, old, first.name, new)
        ) in caplog.text
    assert "already loaded" not in caplog.text
    assert discord.drain() == []


@pytest.mark.parametrize("where", WHERE)
def test_the_split_is_stable_over_two_saves_and_loads(two_pfiles_at, logins, where, discord):
    a_name, b_name = two_pfiles_at(where)
    a_files_before = _item_files(a_name)
    da = _log_in(logins, a_name)
    db_ = _log_in(logins, b_name)
    a_first, b_first = _held_ids(da.character), _held_ids(db_.character)
    assert a_first.isdisjoint(b_first)
    _quit(da)
    _quit(db_)
    a_files = _item_files(a_name)
    b_files = _item_files(b_name)
    a_lists = [_saved(a_name)[key] for key in ("inventory", "slots")]
    b_lists = [_saved(b_name)[key] for key in ("inventory", "slots")]
    # A's objects kept their ids; B's pfile now holds only its own new ids.
    assert set(a_files) == {f"{i}-item.json" for i in a_first}
    assert set(b_files) == {f"{i}-item.json" for i in b_first}
    assert a_files == a_files_before
    # B's copies match A's objects in every field but the ids.
    assert _without_ids(b_files) == _without_ids(a_files)
    db_ = _log_in(logins, b_name)  # the other order this time
    da = _log_in(logins, a_name)
    assert _held_ids(db_.character) == b_first
    assert _held_ids(da.character) == a_first
    stale = os.path.join(handler_pc.pfile_dir(b_name), "inventory")
    assert not (set(os.listdir(stale)) & {f"{i}-item.json" for i in a_first})
    _quit(db_)
    _quit(da)
    # The second save writes the same files again, byte for byte the same
    # data.
    assert _item_files(a_name) == a_files
    assert _item_files(b_name) == b_files
    assert [_saved(a_name)[key] for key in ("inventory", "slots")] == a_lists
    assert [_saved(b_name)[key] for key in ("inventory", "slots")] == b_lists
    assert discord.drain() == []


def test_the_old_shared_file_is_gone_from_b_after_its_save(two_pfiles_at, logins, discord):
    """B's pfile folder held a copy of A's item file under A's id. B's next
    save writes the new id's file and removes that one (Pc.save removes the
    file of every object it did not write). A's own file stays."""
    a_name, b_name = two_pfiles_at("carried")
    shared = _saved(a_name)["inventory"]
    assert {f"{i}-item.json" for i in shared} <= set(os.listdir(_item_dir(b_name)))
    da = _log_in(logins, a_name)
    db_ = _log_in(logins, b_name)
    fresh = list(db_.character.inventory)
    assert set(fresh).isdisjoint(shared)
    _quit(db_)
    assert set(os.listdir(_item_dir(b_name))) == {f"{i}-item.json" for i in fresh}
    assert _saved(b_name)["inventory"] == fresh
    assert set(os.listdir(_item_dir(a_name))) == {f"{i}-item.json" for i in shared}
    assert da.character.inventory == shared
    assert discord.drain() == []


@pytest.mark.parametrize("order", ["A first", "B first"])
def test_an_own_bag_keeps_a_copy_of_an_object_another_pfile_holds(
    logins, order, discord
):
    """B's own bag lists A's sword (a crash between saves after A gave it
    to B, who put it in the bag). Each character keeps a sword."""
    _make_saved_player(logins, "Holdc")
    _make_saved_player(logins, "Holdd")
    d = _log_in(logins, "Holdc")
    sword = spawn_item(SWORD, d.character)
    sword_id = sword.instance_id
    _quit(d)
    d = _log_in(logins, "Holdd")
    bag = spawn_item(BAG, d.character)
    bag_id = bag.instance_id
    _quit(d)
    src = os.path.join(_item_dir("Holdc"), f"{sword_id}-item.json")
    shutil.copy(src, _item_dir("Holdd"))
    bag_file = os.path.join(_item_dir("Holdd"), f"{bag_id}-item.json")
    with open(bag_file) as fp:
        data = json.load(fp)
    data[ITEM_KEY]["inventory"] = [sword_id]
    with open(bag_file, "w") as fp:
        json.dump(data, fp)

    dc, dd = _both_in(logins, "Holdc", "Holdd", order)
    c_ids, d_ids = _held_ids(dc.character), _held_ids(dd.character)
    assert c_ids.isdisjoint(d_ids)
    (c_sword,) = _with_vnum(dc.character, SWORD)
    assert c_sword in dc.character.inventory
    assert instance.items[c_sword].in_living is dc.character
    (d_bag,) = _with_vnum(dd.character, BAG)
    (d_sword,) = instance.items[d_bag].inventory
    assert instance.items[d_sword].vnum == SWORD
    assert instance.items[d_sword]._environment == d_bag
    assert instance.items[d_sword].in_living is dd.character
    assert discord.drain() == []


def test_an_id_a_world_object_holds_loads_as_a_copy(logins, discord):
    """Pfiles saved before Task 17 can hold an id the boot gave a world
    object. The world object stays where it is; the character gets its own."""
    room = _room(3001)
    world = spawn_item(BAG, room)
    world_id = world.instance_id
    _make_saved_player(logins, "Holde")
    d = _log_in(logins, "Holde")
    sword = spawn_item(SWORD, d.character)
    sword_id = sword.instance_id
    _quit(d)
    path = os.path.join(_item_dir("Holde"), f"{sword_id}-item.json")
    with open(path) as fp:
        data = json.load(fp)
    os.remove(path)
    data[ITEM_KEY]["instance_id"] = world_id
    with open(os.path.join(_item_dir("Holde"), f"{world_id}-item.json"), "w") as fp:
        json.dump(data, fp)
    saved = _saved("Holde")
    saved["inventory"] = [world_id]
    _write_saved("Holde", saved)

    d = _log_in(logins, "Holde")
    assert world_id not in _held_ids(d.character)
    (mine,) = _with_vnum(d.character, SWORD)
    assert mine in d.character.inventory
    assert instance.items[mine].in_living is d.character
    assert instance.items[world_id] is world
    assert world.in_room is room and world_id in room.inventory
    assert discord.drain() == []
    world.extract()


@pytest.mark.parametrize("order", ["A first", "B first"])
def test_a_worn_only_id_another_holds_is_not_taken_from_its_holder(
    two_pfiles_at, logins, order, discord
):
    """A pfile saved before Task 20 can list a worn object in a slot but not
    in the carried list. When another character holds that id, the load
    must give this character its own copy, not take the other's. Checked
    in both login orders, and again after both save and log back in."""
    a_name, b_name = two_pfiles_at("worn")
    b = _saved(b_name)
    b["inventory"] = []
    _write_saved(b_name, b)
    da, db_ = _both_in(logins, a_name, b_name, order)
    a_sword = da.character.equipped["main_hand"]
    a_held = _held_ids(da.character)
    b_held = _held_ids(db_.character)
    b_sword = db_.character.equipped["main_hand"]

    def check(da, db_, a_held, b_held, a_sword, b_sword):
        assert da.character.equipped["main_hand"] == a_sword
        assert a_sword in da.character.inventory
        for item_id in a_held:
            assert instance.items[item_id].in_living is da.character
        assert a_held.isdisjoint(b_held)
        assert b_sword != a_sword
        assert instance.items[b_sword].vnum == SWORD
        assert db_.character.equipped["main_hand"] == b_sword
        for item_id in b_held:
            assert item_id in db_.character.inventory
            assert instance.items[item_id].in_living is db_.character

    check(da, db_, a_held, b_held, a_sword, b_sword)
    # Across a save and a reload (the other order this time): each pfile now
    # lists its own worn object in both lists, and nothing is shared.
    _quit(da)
    _quit(db_)
    assert a_sword in _saved(a_name)["inventory"]
    assert b_sword in _saved(b_name)["inventory"]
    assert a_sword not in _saved(b_name)["inventory"]
    if order == "A first":
        db_ = _log_in(logins, b_name)
        da = _log_in(logins, a_name)
    else:
        da = _log_in(logins, a_name)
        db_ = _log_in(logins, b_name)
    check(da, db_, a_held, b_held, a_sword, b_sword)
    assert discord.drain() == []


def test_items_load_with_fresh_id_copies_a_live_object_and_its_contents(booted_world):
    """Items.load(fresh_id=True) on a live id reads the file into a new
    object with a new id; what it holds is copied the same way. The live
    objects are not touched. Without fresh_id, a live id still loads
    nothing ("already loaded")."""
    pc = make_pc(name="Holdf", level=10)
    bag = spawn_item(BAG, pc)
    sword = spawn_item(SWORD, bag)
    pc.save()
    copy = None
    try:
        assert handler_item.Items.load(instance_id=bag.instance_id, player_name="Holdf") is None
        copy = handler_item.Items.load(
            instance_id=bag.instance_id, player_name="Holdf", fresh_id=True
        )
        assert copy is not bag and copy.vnum == BAG
        assert copy.instance_id not in (bag.instance_id, sword.instance_id)
        assert instance.items[copy.instance_id] is copy
        assert instance.items[bag.instance_id] is bag
        assert instance.items[sword.instance_id] is sword
        assert bag.inventory == [sword.instance_id]
        assert sword._environment == bag.instance_id
        (inner,) = copy.inventory
        assert inner != sword.instance_id
        assert instance.items[inner].vnum == SWORD
        assert instance.items[inner]._environment == copy.instance_id
    finally:
        if copy is not None:
            copy.extract()
        pc.extract(True)


@pytest.mark.parametrize("order", ["A first", "B first"])
def test_a_cycle_of_two_bags_loads_once_and_leaks_nothing(
    two_pfiles_at, logins, order, discord, caplog
):
    """A save cut short can leave two bag files that list each other (the
    outer bag's old file and the inner bag's new one). With a crash
    duplicate, another character holds both bags. The copy of the outer
    bag then meets its own id again inside the inner bag's copy. It is a
    duplicate inside one pfile, so the first holder keeps it (wave-5
    ruling): the repeat is dropped. Copying it again recursed until
    Python's recursion limit and left hundreds of copies that nothing
    held."""
    a_name, b_name = two_pfiles_at("in a bag in a bag")
    outer_id = next(
        i for i in _saved(a_name)["inventory"]
        if f"{i}-item.json" in os.listdir(_item_dir(b_name))
        and json.load(open(os.path.join(_item_dir(b_name), f"{i}-item.json")))[ITEM_KEY]["vnum"] == BAG
    )
    outer_path = os.path.join(_item_dir(b_name), f"{outer_id}-item.json")
    with open(outer_path) as fp:
        (inner_id,) = json.load(fp)[ITEM_KEY]["inventory"]
    inner_path = os.path.join(_item_dir(b_name), f"{inner_id}-item.json")
    with open(inner_path) as fp:
        data = json.load(fp)
    data[ITEM_KEY]["inventory"].append(outer_id)
    with open(inner_path, "w") as fp:
        json.dump(data, fp)
    before = set(instance.items)

    da, db_ = _both_in(logins, a_name, b_name, order)

    a_ids, b_ids = _held_ids(da.character), _held_ids(db_.character)
    assert a_ids.isdisjoint(b_ids)
    # Every object the two logins made is held by one of them.
    assert set(instance.items) - before == a_ids | b_ids
    for d in (da, db_):
        (outer,) = [i for i in d.character.inventory if instance.items[i].vnum == BAG]
        (inner,) = instance.items[outer].inventory
        (sword,) = instance.items[inner].inventory
        assert instance.items[sword].vnum == SWORD
    assert "is already loaded; dropping it here" in caplog.text
    assert discord.drain() == []


# --- wave-6 Robustness 3: a failed nanny cleanup -----------------------------


def test_a_failed_nanny_cleanup_leaves_no_object_behind(logins, monkeypatch, discord):
    """A login that drops at the MOTD is freed by
    comm._free_unplaced_character (stock free_char, recycle.c 342-381).
    If that cleanup raises partway, the objects it did not reach stay
    live, and each still names the character's instance id as its
    holder. The next login of that character loaded a copy of each (the
    wave-5 copy path), so the old objects leaked: live, pointing at the
    character, held by no one. Now Pc.__init__ keeps a live object whose
    holder id is the character's own id as the character's object."""
    _make_saved_player(logins, "Leaky")
    d = _log_in(logins, "Leaky")
    ch = d.character
    worn = spawn_item(SWORD, ch)
    out = _play(d, "wield small")
    assert "You wield a small sword." in out
    assert ch.equipped["main_hand"] == worn.instance_id
    spawn_item(SWORD, ch)
    bag = spawn_item(BAG, ch)
    spawn_item(SWORD, bag)
    _quit(d)

    before = set(instance.items)
    first = logins()
    _type(first, "Leaky")
    _type(first, "secret1")
    assert first.is_connected(nanny.con_read_motd)
    pc_id = first.character.instance_id
    saved_vnums = sorted(instance.items[i].vnum for i in _held_ids(first.character))
    top = [i for i in first.character.inventory]
    assert len(top) >= 3

    # The cleanup frees the first carried object, then the second one's
    # extract raises: it is never freed. (Before wave-7 Robustness 8 that
    # raise also stopped the cleanup; now the cleanup reports it and frees
    # the rest, so only that one object is left.)
    real_extract = handler_item.Items.extract
    reached = []

    def extract_raises_once(self):
        if self._environment == pc_id:
            reached.append(self.instance_id)
            if len(reached) == 2:
                raise RuntimeError("extract failed in the nanny cleanup")
        return real_extract(self)

    monkeypatch.setattr(handler_item.Items, "extract", extract_raises_once)
    first.active = False  # the client's read failed (miniboa marks it)
    comm.process_input()  # the input pass closes it (close_lost_socket)
    assert first not in merc.descriptor_list
    (post,) = discord.drain()
    assert "RuntimeError: extract failed in the nanny cleanup" in post
    assert "subsystem=free_char" in post  # the cleanup's own guard (Robustness 8)
    left = {i for i, obj in instance.items.items() if obj._environment == pc_id}
    assert left and top[0] not in left, "the cleanup failed partway"

    d = _log_in(logins, "Leaky")
    ch = d.character
    assert ch.instance_id == pc_id
    held = _held_ids(ch)
    # Each saved object once: the kept ones, and fresh loads of the rest.
    assert sorted(instance.items[i].vnum for i in held) == saved_vnums
    assert left <= set(ch.inventory)
    assert ch.equipped["main_hand"] in ch.inventory
    # No object points at the character without being held, and every
    # object the two logins made is one the character holds.
    for item_id, obj in instance.items.items():
        if obj._environment == pc_id:
            assert item_id in ch.inventory, item_id
    assert set(instance.items) - before == held
    for item_id in held:
        assert instance.items[item_id].in_living is ch
    assert discord.drain() == [post]  # drain() lists every post so far
    _quit(d)
    comm.close_socket(first)  # the dropped login's Pc: nothing left to free


# --- Data 3: a huge id in a pfile ------------------------------------------


def _stub(tmp_path, name, instance_id):
    folder = tmp_path / name[0].lower() / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "login.json").write_text(json.dumps({"name": name, "instance_id": instance_id}))


def test_a_huge_item_id_is_ignored_at_boot(tmp_path, caplog):
    inv = tmp_path / "z" / "Zed" / "inventory"
    inv.mkdir(parents=True)
    (inv / ("9" * 245 + "-item.json")).write_text("{}")
    (inv / "1234-item.json").write_text("{}")
    assert db._max_pfile_instance_id(str(tmp_path)) == 1234
    assert "its id is above %d" % db.MAX_PFILE_ID in caplog.text


def test_ids_are_bounded_by_value_in_item_names_and_login_stubs(tmp_path, caplog):
    """One value bound, db.MAX_PFILE_ID (10**18 - 1), for every id the boot
    reads from the pfiles: an id above it is ignored and logged, so the
    walk never sets the counter above it. An id at the bound still counts."""
    assert db.MAX_PFILE_ID == 10**18 - 1
    inv = tmp_path / "z" / "Zed" / "inventory"
    inv.mkdir(parents=True)
    (inv / ("%d-item.json" % (db.MAX_PFILE_ID + 1))).write_text("{}")
    (inv / ("0%d-item.json" % (db.MAX_PFILE_ID + 1))).write_text("{}")
    (inv / "1234-item.json").write_text("{}")
    _stub(tmp_path, "Zed", db.MAX_PFILE_ID + 1)
    _stub(tmp_path, "Yod", 10**300)
    _stub(tmp_path, "Xan", 77)
    assert db._max_pfile_instance_id(str(tmp_path)) == 1234
    assert caplog.text.count("its id is above %d" % db.MAX_PFILE_ID) == 2
    assert caplog.text.count("its instance id is above %d" % db.MAX_PFILE_ID) == 2
    assert os.path.join(str(tmp_path), "z", "Zed", "login.json") in caplog.text

    _stub(tmp_path, "Wil", db.MAX_PFILE_ID)
    assert db._max_pfile_instance_id(str(tmp_path)) == db.MAX_PFILE_ID
    (tmp_path / "w" / "Wil" / "login.json").unlink()
    (inv / ("%d-item.json" % db.MAX_PFILE_ID)).write_text("{}")
    assert db._max_pfile_instance_id(str(tmp_path)) == db.MAX_PFILE_ID


# --- wave-6 Robustness 4: the id ceiling -------------------------------------
#
# Controller ruling (wave 6 Task 3): the boot walk keeps its bound and
# accepts every id at or below db.MAX_PFILE_ID. An accepted id within
# 10**12 of it draws one warning per boot. instancer() never hands out an
# id above it. So the next boot's walk sees every id instancer() made.


def _boot_counter(monkeypatch, tracker="5"):
    """Run db.init_instance (the boot's counter setup) on this test's
    PLAYER_DIR, with the tracker file holding `tracker`. The counter, the
    tracker path and not_to_instance (init_instance appends to it) are
    put back after the test."""
    monkeypatch.setattr(instance, "max_instance_id", instance.max_instance_id)
    monkeypatch.setattr(instance, "not_to_instance", list(instance.not_to_instance))
    path = os.path.join(settings.PLAYER_DIR, os.pardir, "ceiling_tracker.txt")
    with open(path, "w") as fp:
        fp.write(tracker)
    monkeypatch.setattr(settings, "INSTANCE_NUM_FILE", path)
    db.init_instance()
    return instance.max_instance_id


def _stub_here(name, instance_id):
    folder = os.path.join(settings.PLAYER_DIR, name[0].lower(), name)
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "login.json"), "w") as fp:
        json.dump({"name": name, "instance_id": instance_id}, fp)


def test_an_id_at_the_ceiling_counts_and_the_next_id_is_refused(
    logins, monkeypatch, discord, caplog
):
    """A pfile id of exactly MAX_PFILE_ID is accepted: the counter starts
    there. The next instancer() call refuses, and the counter does not
    move, so no id the next boot's walk would ignore is ever made. A new
    character at the "Name:" prompt makes a Pc (an instancer() call):
    the refusal reaches Discord through the input pass's command guard.
    An id above the ceiling is still ignored, with a log."""
    ceiling = db.MAX_PFILE_ID
    _stub_here("Ceilone", ceiling)
    _stub_here("Ceiltwo", ceiling + 1)
    assert _boot_counter(monkeypatch) == ceiling
    assert "Ignoring %s: its instance id is above %d." % (
        os.path.join(settings.PLAYER_DIR, "c", "Ceiltwo", "login.json"),
        ceiling,
    ) in caplog.text
    assert caplog.text.count("0 ids are left") == 1

    ticket = instance.Instancer()
    with pytest.raises(instance.InstanceIdCeilingError, match="above the ceiling %d" % ceiling):
        ticket.instancer()
    assert ticket.instance_id is None
    assert instance.max_instance_id == ceiling

    d = logins()
    _type(d, "Ceilnew")
    (post,) = discord.drain()
    assert post.startswith("🔴 **InstanceIdCeilingError: No instance id is left:")
    assert "subsystem=command" in post
    assert instance.max_instance_id == ceiling


def test_an_id_in_the_warning_band_warns_once_and_new_ids_still_work(
    booted_world, monkeypatch, discord, caplog
):
    """An accepted id above MAX_PFILE_ID - 10**12 leaves fewer than 10**12
    new ids. The boot warns once, naming the counter it starts from (here
    the highest such id) and how many ids are left. instancer() still
    hands out the next ids. Since wave 7 the warning is on the counter
    init_instance ends with, not the walk's highest id, so a tracker near
    the ceiling warns too (test_wave7_boot_reporting.py); its text names
    the counter, not the pfiles."""
    band = db.MAX_PFILE_ID - 10**12
    _stub_here("Bandone", band + 1)
    _stub_here("Bandtwo", band + 7)
    assert _boot_counter(monkeypatch) == band + 7
    warning = "The instance id counter starts at %d; the ceiling is %d, so %d ids are left." % (
        band + 7,
        db.MAX_PFILE_ID,
        10**12 - 7,
    )
    assert caplog.text.count(warning) == 1
    assert caplog.text.count("ids are left") == 1
    ticket = instance.Instancer()
    ticket.instancer()
    assert ticket.instance_id == band + 8
    assert discord.drain() == []


def test_an_id_just_below_the_warning_band_does_not_warn(booted_world, monkeypatch, caplog):
    """MAX_PFILE_ID - 10**12 itself leaves exactly 10**12 ids: no warning."""
    band = db.MAX_PFILE_ID - 10**12
    _stub_here("Bandedge", band)
    assert _boot_counter(monkeypatch) == band
    assert "ids are left" not in caplog.text


def _boot_at_the_ceiling(monkeypatch):
    """A stand-in for db.boot_db (the real one is not idempotent): its
    counter setup (db.init_instance) reads a pfile id of exactly
    MAX_PFILE_ID, then load_areas_json's first step makes the first
    area, as the real boot does (area_loader_json.load_areas_json)."""
    from rom24 import world_classes

    _stub_here("Ceilboot", db.MAX_PFILE_ID)
    first_area = next(iter(instance.area_templates.values()))

    def boot_db():
        assert _boot_counter(monkeypatch) == db.MAX_PFILE_ID
        world_classes.Area(first_area)

    return boot_db


def _pyom_until_boot(monkeypatch, boot_db):
    """pyom.pyom() up to and including the boot. Since wave 7 (backlog
    Robustness 9) the boot runs in comm.boot_game, under pyom's one
    boot-failure wrap, not in comm.game_loop. The game port, the pack
    code load and the signal handlers are stood in for. Every step after
    the boot is stood in for, and records that it ran."""
    import signal
    import sys
    from types import SimpleNamespace

    from rom24 import pyom

    after_boot = []
    monkeypatch.setattr(sys, "path", list(sys.path))  # pyom() appends the cwd
    monkeypatch.delenv("PYROM_HARNESS", raising=False)
    monkeypatch.setattr(comm, "harness_epoch", comm.harness_epoch)
    monkeypatch.setattr(comm, "harness_passes", comm.harness_passes)
    monkeypatch.setattr(merc, "current_time", merc.current_time)  # tick_clock moves it
    monkeypatch.setattr(merc, "boot_time", merc.boot_time)
    monkeypatch.setattr(comm, "done", True)
    monkeypatch.setattr(pyom, "TelnetServer", lambda port: SimpleNamespace(port=4000))
    monkeypatch.setattr(pyom, "init_monitoring", lambda: None)
    monkeypatch.setattr(signal, "signal", lambda signum, handler: None)
    monkeypatch.setattr(comm.db, "boot_db", boot_db)
    monkeypatch.setattr(comm.instance, "save", lambda: after_boot.append("save"))
    monkeypatch.setattr(comm.lifecycle, "on_boot", lambda *a, **k: after_boot.append("on_boot"))
    monkeypatch.setattr(comm.lifecycle, "on_shutdown", lambda *a, **k: after_boot.append("on_shutdown"))
    pyom.pyom()
    return after_boot


def test_a_boot_that_fails_at_the_ceiling_reaches_discord_and_still_fails(
    booted_world, monkeypatch, discord
):
    """Fix round 1. A pfile id of MAX_PFILE_ID puts the counter at the
    ceiling before the areas load, so the first Area(...) raises
    InstanceIdCeilingError, and no guard is around the boot. The boot
    must still fail (the process exits), but loudly: the boot wrap in
    pyom.pyom() (game_loop's until wave 7) reports the error (subsystem
    "boot") and flushes it to Discord before it raises again. on_boot
    never runs."""
    with pytest.raises(instance.InstanceIdCeilingError):
        _pyom_until_boot(monkeypatch, _boot_at_the_ceiling(monkeypatch))
    # Flushed inside pyom.pyom(): posted before the error left it.
    (post,) = discord.posts
    assert post.startswith("🔴 **InstanceIdCeilingError: No instance id is left:")
    assert "subsystem=boot" in post
    assert instance.max_instance_id == db.MAX_PFILE_ID
    assert discord.drain() == [post]


def test_a_boot_failure_report_that_fails_does_not_hide_the_boot_error(
    booted_world, monkeypatch, discord, caplog
):
    """If the report itself raises, the boot's own error still leaves
    pyom.pyom(), and the report's failure is logged."""

    def broken(exc, **context):
        raise OSError("notify down")

    monkeypatch.setattr(comm.lifecycle.notify, "report_exception", broken)
    with pytest.raises(instance.InstanceIdCeilingError):
        _pyom_until_boot(monkeypatch, _boot_at_the_ceiling(monkeypatch))
    assert "Could not report the boot failure" in caplog.text
    assert discord.drain() == []
