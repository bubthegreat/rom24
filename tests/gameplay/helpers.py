"""Gameplay test harness: drive commands through interpret(), capture output.

Tests build a real playable Pc + mobs/items in a room, run command STRINGS via
``ch.interpret(...)`` (the full dispatch path -> ctx shim -> command logic), and
assert on captured output + world state.
"""
import hashlib
import json
import logging
import os
import pathlib
import random
import shutil
import sys

from rom24 import handler_pc, const, merc, instance, object_creator
from rom24 import handler_item, living
from rom24 import game_utils

logger = logging.getLogger(__name__)

_PC_KEY = "__class__/rom24.handler_pc.Pc"
_ITEM_KEY = "__class__/rom24.handler_item.Items"
_EQUIPPED_KEY = "__class__/rom24.equipment.Equipped"


class _Desc:
    """Descriptor stand-in with the surface commands read off ch.desc."""

    def __init__(self, character=None, sink=None):
        self.character = character
        self._sink = sink
        self.original = None
        self.snoop_by = None
        self.showstr_point = None  # comm.page_to_char's waiting text
        self.terminal_type = "ANSI"
        self.ansi = True
        self.connected = None
        self.columns = 80
        self.lines = 24
        self.rows = 24
        # A real descriptor's socket number (stock d->descriptor), which
        # char_update's autosave turn reads (update.c 832).
        self.fileno = 0

    def is_connected(self, *args, **kwargs):
        return False

    def send(self, text):
        # A live descriptor and its character share one output (every login
        # path binds ch.send = d.send), so text the pager writes to the
        # descriptor lands in the character's capture too.
        if self._sink is not None:
            self._sink(text)

    def __bool__(self):
        return True


def make_pc(name="Tester", guild="warrior", race="human",
            room_vnum=merc.ROOM_VNUM_SCHOOL, level=10):
    """A real playable Pc with a capturing send, placed in a room."""
    pc = handler_pc.Pc(name)
    pc.is_pc = True
    pc.captured = []
    pc.send = lambda text: pc.captured.append(text)
    # Looks pc.captured up at send time, so a test may rebind it. Not via
    # pc.send: after `switch`, that is the descriptor's own send.
    pc.desc = _Desc(pc, lambda text: pc.captured.append(text))
    # No paging, so run() returns all of a command's output. The paging
    # tests (test_help_paging.py) set scroll on a real descriptor.
    pc.lines = 0

    pc.race = const.race_table[race]
    pc._race = race
    pc.guild = const.guild_table[guild]
    for i in range(merc.MAX_STATS):
        pc.perm_stat[i] = 18
    pc.level = level
    pc.trust = level
    pc.position = merc.POS_STANDING
    pc.learned = {}
    pc.group_known = {}

    room = _room(room_vnum)
    room.put(pc)
    # Register as a live character so commands that scan instance.characters
    # (gtell, who, etc.) see the pc like a real logged-in player.
    if pc.instance_id is not None:
        instance.characters[pc.instance_id] = pc
    return pc


def _room(vnum):
    room_id = instance.instances_by_room[vnum][0]
    return instance.global_instances[room_id]


def spawn_mob(vnum, room, level=None):
    mob = object_creator.create_mobile(instance.npc_templates[vnum])
    mob.position = merc.POS_STANDING
    if level is not None:
        mob.level = level
    room.put(mob)
    return mob


def spawn_item(vnum, dest):
    """Create an item and put it in a room or a container/inventory (anything
    with .put)."""
    item = object_creator.create_item(instance.item_templates[vnum], 0)
    dest.put(item)
    return item


# --- pinned rolls ---------------------------------------------------------
#
# Every game roll draws from the stock generator through game_utils
# (number_range, number_bits, number_percent, number_door, number_fuzzy,
# dice). A test that needs a roll pins the helper, not Python's random.


def pin_range(monkeypatch, roll):
    """Pin game_utils.number_range: roll(a, b) is the result of every call
    that draws. The calls stock answers without a draw (0 and 0 gives 0;
    b <= a gives a, db.c 2959-2963) keep their stock answer, so roll only
    ever sees a < b. dice() rolls through number_range, so it is pinned
    too. number_percent() draws exactly as number_range(1, 100) does
    (db.c 2979-2986), so it is pinned as roll(1, 100)."""

    def number_range(a, b):
        if a == 0 and b == 0:
            return 0
        if b - a + 1 <= 1:
            return a
        return roll(a, b)

    monkeypatch.setattr(game_utils, "number_range", number_range)
    monkeypatch.setattr(game_utils, "number_percent", lambda: roll(1, 100))


def pin_bits(monkeypatch, roll):
    """Pin game_utils.number_bits: roll(width) is the result of each call.
    number_fuzzy draws number_bits(2), so it is pinned too."""
    monkeypatch.setattr(game_utils, "number_bits", roll)


def pin_bits_by_caller(monkeypatch, rolls):
    """Pin game_utils.number_bits by the function that calls it, not by the
    width or by the call's place in the order. ``rolls`` maps a caller's
    function name to the result (or to a function of the width); any other
    caller gets the real draw. number_fuzzy's own draw has the caller
    "number_fuzzy". Returns the list of (caller, width) of every call."""
    real = game_utils.number_bits
    seen = []

    def bits(width):
        caller = sys._getframe(1).f_code.co_name
        seen.append((caller, width))
        roll = rolls.get(caller)
        if roll is None:
            return real(width)
        return roll(width) if callable(roll) else roll

    monkeypatch.setattr(game_utils, "number_bits", bits)
    return seen


def run(pc, command):
    """Interpret a command string; return only the output it produced."""
    start = len(pc.captured)
    pc.interpret(command)
    return "".join(pc.captured[start:])


def room_items(room):
    return [instance.items[i] for i in room.items if i in instance.items]


def corpse_in_room(room):
    for item in room_items(room):
        it = getattr(item, "item_type", "")
        if it in (merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC) or "corpse" in (item.name or "").lower():
            return item
    return None


def _fresh_instance_id():
    instance.max_instance_id += 1
    return instance.max_instance_id


def copy_pfile_with_fresh_ids(src_dir, name):
    """Copy a pfile tree (player.json, login.json, inventory/*.json, and
    the legacy equipment/ folder if present) from `src_dir` into this
    test's PLAYER_DIR under `name` (handler_pc.pfile_dir), with every
    instance id moved to a fresh one above any id the booted test world
    has already handed out this run -- the same remap a live reboot's
    instance tracker applies. Returns (the copied player.json's Pc
    fields, {new id: the copied object file's fields}). Two ids are not
    moved: the Pc's `pet` id and its room `_environment`. That is
    harmless, because the load clears pet and finds the room by its vnum.

    A pfile or fixture with its own saved ids can collide with ids the
    booted world mints during the test (parity wave 4 Task 3 round 1,
    finding I5): copying it in under its original ids risks reusing one
    that is already live. Shared by test_audit_save_fuzz.py (every real
    pfile under src/data/players) and test_wave4_pfile_repairs.py (the
    wave4 fixtures); Task 5 can reuse it too.
    """
    src_dir = pathlib.Path(src_dir)
    dst = pathlib.Path(handler_pc.pfile_dir(name))
    # A fixture folder's own README.md (how it was made) is not part of
    # the pfile format; never copy it in alongside player.json.
    shutil.copytree(src_dir, dst, ignore=shutil.ignore_patterns("README.md"))
    with open(dst / "player.json") as fp:
        player = json.load(fp)
    fields = player[_PC_KEY]
    item_files = {}
    for folder in ("inventory", "equipment"):
        folder_path = dst / folder
        if folder_path.is_dir():
            for path in folder_path.glob("*-item.json"):
                item_files[int(path.name.split("-")[0])] = path
    files = {}
    old_ids = {fields["instance_id"], *item_files}
    new_id = {old: _fresh_instance_id() for old in sorted(old_ids)}

    def moved(value):
        return new_id.get(value, value) if isinstance(value, int) else value

    fields["instance_id"] = moved(fields["instance_id"])
    fields["inventory"] = [moved(i) for i in fields.get("inventory", [])]
    slots = fields.get("slots")
    if isinstance(slots, dict) and _EQUIPPED_KEY in slots:
        pairs = slots[_EQUIPPED_KEY]["equipped"]["__type__/OrderedDict"]
        slots[_EQUIPPED_KEY]["equipped"]["__type__/OrderedDict"] = [
            [slot, moved(item_id)] for slot, item_id in pairs
        ]
    with open(dst / "player.json", "w") as fp:
        json.dump(player, fp)
    # Read and remove every object file before writing any: a fresh id can
    # equal an old id whose file is not renamed yet, and writing in place
    # would overwrite it.
    datas = {}
    for old, path in item_files.items():
        with open(path) as fp:
            datas[old] = json.load(fp)
        os.remove(path)
    for old, path in item_files.items():
        data = datas[old]
        item = data[_ITEM_KEY]
        item["instance_id"] = moved(item["instance_id"])
        item["inventory"] = [moved(i) for i in item.get("inventory", [])]
        item["_environment"] = moved(item.get("_environment"))
        with open(path.parent / ("%d-item.json" % new_id[old]), "w") as fp:
            json.dump(data, fp)
        files[new_id[old]] = item
    return fields, files


class TickCharList(dict):
    """A char_list that holds only a test's characters, for driving the
    update loops (update.c walks char_list) without ticking the boot world.

    Walking it (keys, values, items, len, reversed) sees only the test's
    characters, oldest first. A lookup by id (``[]``, ``get``, ``in``)
    still finds any character, so a room's other occupants resolve. An add
    or a removal also reaches the real registry, so a character extracted
    during the tick (a death, a quit) leaves the real one too."""

    def __init__(self, real, chars):
        super().__init__((c.instance_id, c) for c in chars)
        self.real = real

    def __getitem__(self, key):
        return self.real[key]

    def get(self, key, default=None):
        return self.real.get(key, default)

    def __contains__(self, key):
        return key in self.real

    def __setitem__(self, key, value):
        super().__setitem__(key, value)
        self.real[key] = value

    def __delitem__(self, key):
        super().pop(key, None)
        del self.real[key]


def tick_only(monkeypatch, *chars):
    """Make char_list (instance.characters) hold just these characters,
    oldest first, for the rest of the test."""
    monkeypatch.setattr(instance, "characters", TickCharList(instance.characters, chars))


# --- test isolation -----------------------------------------------------------


SEED_SALT_ENV = "PYROM_TEST_SEED_SALT"


def seed_digest(nodeid):
    """The per-test RNG seed digest: sha256 of the salt, then the node id.

    The salt is the PYROM_TEST_SEED_SALT environment variable (empty by
    default). The root conftest's _seed_rng seeds the game's RNG from the
    first 8 bytes. A stable hash (not hash(), which changes per process)
    keeps each test's seed the same in every order and every run; a run
    with another salt gives every test other rolls, which shows a test
    that passes only by luck (wave-4 backlog item 41)."""
    salt = os.environ.get(SEED_SALT_ENV, "")
    return hashlib.sha256((salt + nodeid).encode("utf-8")).digest()


def seed_rng(nodeid):
    """Seed the game's RNGs for the test `nodeid`, from the first 8 bytes
    of seed_digest(nodeid): the stock generator (rom24.stock_rng, every
    game roll) with their low 32 bits, as srandom takes an unsigned int,
    and the module-level random (port extras) with all 64. The root
    conftest's autouse _seed_rng calls this before every test."""
    from rom24 import stock_rng

    seed = int.from_bytes(seed_digest(nodeid)[:8], "big")
    stock_rng.srandom(seed & 0xFFFFFFFF)
    random.seed(seed)


class BootWorldChangedWarning(UserWarning):
    """A test moved or destroyed a character or object of the booted
    world, which every later test shares. The repo-root conftest raises it
    after a test; it is defined here so pytest-xdist can import it by its
    module name."""

# The booted world is shared by every test. The repo-root conftest snapshots
# live_ids() before each test and calls extract_new_objects() after it.


def live_ids():
    """Every registered game-object id: rooms, characters and items."""
    return set(instance.global_instances) | set(instance.characters) | set(instance.items)


def _lookup(oid):
    for registry in (instance.global_instances, instance.characters, instance.items):
        obj = registry.get(oid)
        if obj is not None:
            return obj
    return None


def _remove_by_hand(oid, obj):
    """Last resort when an extract raised: take the object out of its holder
    and out of every registry and index, so later tests cannot see it."""
    holder = instance.global_instances.get(getattr(obj, "_environment", None))
    if holder is not None and oid in getattr(holder, "inventory", ()):
        try:
            holder.get(obj)
        except Exception:
            holder.inventory.remove(oid)
    for registry in (
        instance.global_instances,
        instance.characters,
        instance.players,
        instance.npcs,
        instance.items,
    ):
        registry.pop(oid, None)
    for index in (
        instance.instances_by_npc,
        instance.instances_by_item,
        instance.instances_by_player,
    ):
        for ids in index.values():
            while oid in ids:
                ids.remove(oid)


def extract_new_objects(before):
    """Extract every character and item registered since ``before`` (a
    ``live_ids()`` snapshot); return their ids, newest first.

    Characters go first, newest first, through the production
    ``extract(True)`` (stock extract_char with fPull): it also extracts what
    they carry, and a switched mob returns its player before the player
    goes. Then the remaining items, newest first, through ``extract()``.
    Anything already extracted is skipped. Rooms and anything older than
    the snapshot are never touched. This never raises: a failing extract is
    logged and the object is removed by hand.
    """
    found = {oid: _lookup(oid) for oid in sorted(live_ids() - before, reverse=True)}
    for kind in (living.Living, handler_item.Items):
        for oid, obj in found.items():
            if not isinstance(obj, kind) or _lookup(oid) is None:
                continue  # another kind, or already extracted
            try:
                if kind is living.Living:
                    obj.extract(True)
                else:
                    obj.extract()
                error = None
            except Exception as exc:
                error = exc
            if _lookup(oid) is not None or oid in instance.players or error:
                logger.warning(
                    "test isolation: extracting %s %d (%s) left it behind (%r); "
                    "removing it by hand",
                    type(obj).__name__,
                    oid,
                    getattr(obj, "name", "?"),
                    error,
                )
                try:
                    _remove_by_hand(oid, obj)
                except Exception:
                    logger.exception("test isolation: could not remove %d by hand", oid)
    return [
        oid for oid, obj in found.items()
        if isinstance(obj, (living.Living, handler_item.Items))
    ]
