"""Wave 3, Task 10: odd-input fuzz over every act_obj.c command.

Each command runs at level 1 and level 60 with the audit protocol's
arguments, plus odd forms of its own: containers (a bag, a pit, an NPC
corpse and another player's corpse), worn gear, coin amounts, `N*item`
multipliers, and every item type the commands handle (drink, food, pill,
potion, scroll, wand, staff, light). The shop commands also run beside a
real shopkeeper (the Midgaard grocer) and in the Midgaard pet shop.

Every line goes through the same boundary.guard("command") the live comm
loop uses, so a crash anywhere reaches discord. The test asserts discord
stays empty.

The world is booted once per session, so each test also checks that it
left the world alone, as the magic.c fuzz does: no character it did not
make moved or vanished, and every object that was in the test rooms (or
with the grocer) before the test is still there. The shopkeepers are boot
mobs, and buy, sell and give move coins into and out of them, so the test
puts every keeper's gold and silver back when it ends.
"""

import pytest
from helpers import _room, make_pc, spawn_item, spawn_mob

from rom24 import boundary, fight, instance, merc
from rom24.flags import WearFlag

ROOM = 3008  # The Defunct Reception: lit, not safe; a notice and a letter
SHOP = 3010  # The General Store: the grocer (a real area shopkeeper)
PET_SHOP = 3031  # The Pet Shop; its kennel is room 3032
CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
VEST = merc.OBJ_VNUM_SCHOOL_VEST
SHIELD = merc.OBJ_VNUM_SCHOOL_SHIELD
MACE = merc.OBJ_VNUM_SCHOOL_MACE
DAGGER = merc.OBJ_VNUM_SCHOOL_DAGGER
BAG = 3032
SKIN = 3138  # a buffalo water skin (drink container)
BREAD = 3011
POTION = 3041
WAND = 3044
RING = 3043
TORCH = 3030
FOUNTAIN = 3135

COMMANDS = [
    "get",
    "take",
    "put",
    "drop",
    "give",
    "envenom",
    "fill",
    "pour",
    "drink",
    "eat",
    "wear",
    "wield",
    "hold",
    "remove",
    "sacrifice",
    "junk",
    "tap",
    "quaff",
    "recite",
    "brandish",
    "zap",
    "steal",
    "buy",
    "list",
    "sell",
    "value",
]
ARGS = [
    "",
    "x",
    "nosuchthing",
    "0",
    "-1",
    "99999",
    "all",
    "all.x",
    "2.x",
    "'a b'",
    "a" * 300,
]
EXTRA = {
    "get": [
        "all fuzzbag",
        "all.x fuzzbag",
        "fuzzinner fuzzbag",
        "x fuzzbag",
        "all from fuzzbag",
        "fuzzbag all",
        "fuzzbag all.x",
        "all.",
        "all. fuzzbag",
        "2.fuzzinner fuzzbag",
        "fuzzinner 2.fuzzbag",
        "allsorts",
        "all fuzzpit",
        "fuzzpitted fuzzpit",
        "all fuzzcorpse",
        "all fuzzpccorpse",
        "fuzzsword",
        "fuzzsword fuzzsword",
        "fuzzcoins",
        "all.fuzz",
    ],
    "put": [
        "fuzzsword fuzzbag",
        "all fuzzbag",
        "all.fuzzsword fuzzbag",
        "fuzzbag fuzzbag",
        "fuzzsword in fuzzbag",
        "fuzzsword on fuzzbag",
        "all all",
        "x all.x",
        "fuzzsword",
        "all. fuzzbag",
        "fuzzsword fuzzpit",
        "all fuzzpit",
        "fuzzsword allsorts",
        "fuzzvest fuzzbag",
        "fuzzsword fuzzcorpse",
    ],
    "drop": [
        "5 coins",
        "-5 coins",
        "+5 coins",
        "0 gold",
        "5 gold",
        "99999 silver",
        "5 coin",
        "5",
        "5 x",
        "all.",
        "all.fuzzsword",
        "allsorts",
        "fuzzsword",
        "fuzzvest",
        "1 silver",
        "1 gold",
    ],
    "give": [
        "5 coins guard",
        "5 gold guard",
        "-5 coins guard",
        "+5 coins guard",
        "5 silver self",
        "5 coins",
        "5 coins nosuchthing",
        "fuzzsword guard",
        "fuzzsword self",
        "fuzzvest guard",
        "fuzzsword nosuchthing",
        "99999 gold guard",
        "fuzzsword grocer",
        "5 gold grocer",
    ],
    "envenom": ["fuzzsword", "fuzzbread", "fuzzskin", "fuzzvest", "fuzzmace"],
    "fill": ["fuzzskin", "fuzzsword"],
    "pour": [
        "fuzzskin out",
        "fuzzskin fuzzskin",
        "fuzzskin guard",
        "fuzzskin self",
        "fuzzskin",
        "fuzzskin 2.fuzzskin",
        "fuzzskin nosuchthing",
        "fuzzsword out",
        "fuzzskin out now",
        "fuzzskin fuzzsword",
        "fuzzskin fuzzspare",
    ],
    "drink": ["fuzzskin", "fountain", "fuzzsword"],
    "eat": ["fuzzbread", "fuzzpill", "fuzzsword"],
    "wear": ["fuzzsword", "fuzzvest", "fuzzring", "fuzzlight", "fuzzshield", "fuzzbag"],
    "wield": ["fuzzsword", "fuzzmace", "fuzzshield"],
    "hold": ["fuzzwand", "fuzzstaff", "fuzzlight"],
    "remove": ["fuzzsword", "fuzzvest", "fuzzring", "fuzzlight"],
    "sacrifice": ["fuzzsword", "self", "notice", "letter", "fuzzcorpse", "fuzzpccorpse"],
    "quaff": ["fuzzpotion", "fuzzsword"],
    "recite": [
        "fuzzscroll",
        "fuzzscroll guard",
        "fuzzscroll fuzzsword",
        "fuzzscroll self",
        "fuzzscroll nosuchthing",
        "fuzzsword",
        "fuzzscroll fuzzscroll",
    ],
    "zap": ["guard", "fuzzsword", "self", "fuzzwand"],
    "steal": [
        "fuzzsword guard",
        "coins guard",
        "gold guard",
        "x guard",
        "x self",
        "x nosuchthing",
        "torch grocer",
        "coins grocer",
    ],
    "buy": [
        "torch",
        "2*torch",
        "0*torch",
        "-1*torch",
        "99*torch",
        "100*torch",
        "a*torch",
        "*",
        "2*",
        "*torch",
        "2.torch",
        "sword",
        "lantern",
        "3*lantern",
        "kitten",
        "kitten fluffy",
        "kitten flu~ffy",
        "2.dog",
    ],
    "list": ["torch", "to", "dog"],
    "sell": ["fuzzsword", "fuzzlight", "fuzzvest", "fuzzbag", "fuzzpotion"],
    "value": ["fuzzsword", "fuzzlight", "fuzzvest", "fuzzbag", "fuzzpotion"],
}
SHOP_COMMANDS = ["buy", "list", "sell", "value", "give", "steal", "get", "drop", "put"]
PET_SHOP_COMMANDS = ["buy", "list"]
# A staff or wand may hold any of these: a spell, a skill, nothing, and a
# name that is no skill at all.
STAFF_SPELLS = ["armor", "kick", "", "nosuchspell", "enchant weapon", "magic missile"]


def _gone(ch):
    if ch is not None and ch.instance_id in instance.characters:
        fight.stop_fighting(ch, True)
        ch.extract(True)


def _move(pc, room):
    if pc.in_room is not room:
        if pc.in_room is not None:
            pc.in_room.get(pc)
        room.put(pc)


def _reset(pc, room):
    fight.stop_fighting(pc, True)
    _move(pc, room)
    pc.hit = pc.max_hit = 5000
    pc.mana = pc.max_mana = 5000
    pc.move = pc.max_move = 500
    pc.position = merc.POS_STANDING
    pc.wait = pc.daze = 0
    pc.silver = pc.gold = 1000
    pc.condition = [0, 20, 20, 20]
    for cid in room.people:
        ch = instance.characters.get(cid)
        if ch is not None and ch is not pc and ch.fighting is not None:
            fight.stop_fighting(ch, True)
            ch.position = merc.POS_STANDING


def _named(pc, name):
    for item_id in pc.inventory:
        item = instance.items.get(item_id)
        if item is not None and item.name.split()[0] == name:
            return item
    return None


def _make(vnum, dest, name, item_type=None, value=None, level=None):
    item = spawn_item(vnum, dest)
    item.name = "%s %s" % (name, item.name)
    if item_type is not None:
        item.item_type = item_type
    if value is not None:
        item.value = value
    if level is not None:
        item.level = level
    return item


def _restock(pc, magic="armor"):
    """Keep one of each fuzz item on the pc, the sword wielded and the vest
    worn: the commands drop, sell, eat and destroy them."""
    if _named(pc, "fuzzsword") is None:
        _make(SWORD, pc, "fuzzsword")
    if _named(pc, "fuzzvest") is None:
        _make(VEST, pc, "fuzzvest")
    if _named(pc, "fuzzbag") is None:
        bag = _make(BAG, pc, "fuzzbag")
        _make(DAGGER, bag, "fuzzinner")
        _make(DAGGER, bag, "fuzzinner")
    if _named(pc, "fuzzskin") is None:
        _make(SKIN, pc, "fuzzskin")
    if _named(pc, "fuzzspare") is None:
        _make(SKIN, pc, "fuzzspare", value=[10, 0, "beer", 0, 0])
    if _named(pc, "fuzzbread") is None:
        _make(BREAD, pc, "fuzzbread")
    if _named(pc, "fuzzpill") is None:
        _make(VEST, pc, "fuzzpill", merc.ITEM_PILL, [5, magic, "", "", ""], 0)
    if _named(pc, "fuzzpotion") is None:
        _make(POTION, pc, "fuzzpotion", level=0)
    if _named(pc, "fuzzscroll") is None:
        _make(VEST, pc, "fuzzscroll", merc.ITEM_SCROLL, [5, magic, "", "", ""], 0)
    if _named(pc, "fuzzwand") is None:
        _make(WAND, pc, "fuzzwand", value=[5, 5, 5, magic, 0], level=0)
    if _named(pc, "fuzzstaff") is None:
        staff = _make(VEST, pc, "fuzzstaff", merc.ITEM_STAFF, [5, 5, 5, magic, 0], 0)
        staff.wear_flags = WearFlag.TAKE | WearFlag.HOLD
    if _named(pc, "fuzzring") is None:
        _make(RING, pc, "fuzzring", level=0)
    if _named(pc, "fuzzlight") is None:
        _make(TORCH, pc, "fuzzlight")
    if _named(pc, "fuzzshield") is None:
        _make(SHIELD, pc, "fuzzshield")
    if _named(pc, "fuzzmace") is None:
        _make(MACE, pc, "fuzzmace")
    if _named(pc, "fuzzcoins") is None:
        _make(VEST, pc, "fuzzcoins", merc.ITEM_MONEY, [3, 2, 0, 0, 0])
    sword, vest = _named(pc, "fuzzsword"), _named(pc, "fuzzvest")
    if pc.equipped["main_hand"] is None and not sword.equipped_to:
        pc.equip(sword, to_loc="main_hand")
    if pc.equipped["body"] is None and not vest.equipped_to:
        pc.equip(vest, to_loc="body")


def _furnish(room):
    """A pit with something in it, an NPC corpse and another player's
    corpse, each holding an object, and the guard to give and steal to."""
    pit = _make(merc.OBJ_VNUM_PIT, room, "fuzzpit")
    _make(DAGGER, pit, "fuzzpitted", level=55)
    corpse = _make(VEST, room, "fuzzcorpse", merc.ITEM_CORPSE_NPC, [0, 0, 0, 0, 0])
    corpse.wear_flags &= ~WearFlag.TAKE
    _make(DAGGER, corpse, "fuzzloot")
    pccorpse = _make(VEST, room, "fuzzpccorpse", merc.ITEM_CORPSE_PC, [0, 0, 0, 0, 0])
    pccorpse.owner = "Someoneelse"
    _make(DAGGER, pccorpse, "fuzzloot")
    return [pit, corpse, pccorpse]


def _world():
    """{id: room id} for every character alive now (the boot mobs, and
    anything earlier tests left)."""
    return {
        cid: (ch.in_room.instance_id if ch.in_room is not None else None) for cid, ch in instance.characters.items()
    }


def _world_changes(before):
    return sorted(
        cid
        for cid, room_id in before.items()
        if cid not in instance.characters
        or (instance.characters[cid].in_room.instance_id if instance.characters[cid].in_room is not None else None)
        != room_id
    )


def _restore_world(before):
    for cid, room_id in before.items():
        ch = instance.characters.get(cid)
        if ch is None or room_id is None:
            continue
        if ch.in_room is not None and ch.in_room.instance_id == room_id:
            continue
        fight.stop_fighting(ch, True)
        if ch.in_room is not None:
            ch.in_room.get(ch)
        instance.global_instances[room_id].put(ch)


def _holders():
    """The rooms the fuzz plays in, and the grocer."""
    keeper = next(instance.characters[c] for c in _room(SHOP).people if instance.characters[c].is_npc())
    return [_room(ROOM), _room(SHOP), _room(PET_SHOP), keeper]


def _objects(holders):
    return {holder.instance_id: set(holder.inventory) & set(instance.items) for holder in holders}


def _lost_objects(before):
    lost = []
    for holder_id, item_ids in before.items():
        holder = instance.global_instances[holder_id]
        lost += sorted(item_ids - set(holder.inventory))
    return lost


def _guarded(pc, line):
    with boundary.guard("command", ch=pc, cmd=line[:40], room=pc.in_room.vnum, trips=False):
        pc.interpret(line)


def _lines(command):
    return [("%s %s" % (command, arg)).strip() for arg in ARGS + EXTRA.get(command, [])]


def _drop_pets(pc):
    for ch in list(instance.characters.values()):
        if ch is not pc and ch.master == pc.instance_id and ch.is_npc():
            _gone(ch)
    pc.pet = None


@pytest.mark.parametrize("level", [1, 60])
def test_act_obj_commands_survive_odd_input(discord, booted_world, level):
    room = _room(ROOM)
    shop = _room(SHOP)
    pet_shop = _room(PET_SHOP)
    before = _world()
    holders = _holders()
    objects_before = _objects(holders)
    pc = make_pc(name="Fuzzobj%d" % level, guild="thief", room_vnum=ROOM, level=level)
    pc.learned = {name: 100 for name in ("envenom", "haggle", "steal", "scrolls", "staves", "wands")}
    guard = None
    furniture = []
    try:
        furniture = _furnish(room)
        for command in COMMANDS:
            for line in _lines(command):
                if guard is None or guard.instance_id not in instance.characters:
                    guard = spawn_mob(CITYGUARD, room, level=5)
                    guard.hit = guard.max_hit = 100000
                _reset(pc, room)
                _restock(pc)
                _guarded(pc, line)
        # A fountain for fill and drink, then the staff and wand with
        # every kind of contents, held and used.
        fountain = spawn_item(FOUNTAIN, room)
        for line in _lines("fill") + _lines("drink") + _lines("pour"):
            _reset(pc, room)
            _restock(pc)
            _guarded(pc, line)
        fountain.extract()
        for magic in STAFF_SPELLS:
            for line in (
                "hold fuzzstaff",
                "brandish",
                "brandish x",
                "hold fuzzwand",
                "zap",
                "zap guard",
                "zap fuzzsword",
                "zap self",
                "recite fuzzscroll guard",
                "eat fuzzpill",
            ):
                if guard is None or guard.instance_id not in instance.characters:
                    guard = spawn_mob(CITYGUARD, room, level=5)
                    guard.hit = guard.max_hit = 100000
                _reset(pc, room)
                for name in ("fuzzstaff", "fuzzwand", "fuzzscroll", "fuzzpill"):
                    old = _named(pc, name)
                    if old is not None and line.startswith(("hold", "recite", "eat")):
                        old.extract()
                _restock(pc, magic)
                _guarded(pc, line)
            # zap with no argument while fighting
            _reset(pc, room)
            _restock(pc, magic)
            _guarded(pc, "hold fuzzwand")
            pc.fighting = guard
            guard.fighting = pc
            pc.position = guard.position = merc.POS_FIGHTING
            _guarded(pc, "zap")
        # The shop commands beside a real shopkeeper.
        for command in SHOP_COMMANDS:
            for line in _lines(command):
                _reset(pc, shop)
                _restock(pc)
                _guarded(pc, line)
        for command in PET_SHOP_COMMANDS:
            for line in _lines(command):
                _reset(pc, pet_shop)
                _restock(pc)
                _guarded(pc, line)
                _drop_pets(pc)
        _reset(pc, room)
        assert discord.drain() == []
        assert _world_changes(before) == []
        assert _lost_objects(objects_before) == []
    finally:
        _restore_world(before)
        _drop_pets(pc)
        _reset(pc, room)
        _gone(guard)
        _gone(pc)
        for item in furniture:
            if item.instance_id in instance.items:
                item.extract()
