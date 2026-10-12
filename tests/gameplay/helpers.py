"""Gameplay test harness: drive commands through interpret(), capture output.

Tests build a real playable Pc + mobs/items in a room, run command STRINGS via
``ch.interpret(...)`` (the full dispatch path -> ctx shim -> command logic), and
assert on captured output + world state.
"""
import hashlib
import logging
import os
import random

from rom24 import handler_pc, const, merc, instance, object_creator
from rom24 import handler_item, living

logger = logging.getLogger(__name__)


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
    """Seed the game's RNG (the module-level random) for the test
    `nodeid`, from the first 8 bytes of seed_digest(nodeid). The root
    conftest's autouse _seed_rng calls this before every test."""
    random.seed(int.from_bytes(seed_digest(nodeid)[:8], "big"))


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
