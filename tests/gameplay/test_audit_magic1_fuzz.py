"""Wave 3, Task 7: odd-input fuzz over `cast` and every magic.c spell from
acid blast through locate object, plus magic2.c (farsight, portal, nexus).

Each spell is cast at level 1 and level 60 with no target, a missing
target, a self target and an object target, and once more with no target
while fighting a mob. `cast` itself also runs with the audit protocol's
argument set. Every line goes through the same boundary.guard("command")
the live comm loop uses, so a crash anywhere reaches discord. The test
asserts discord stays empty.
"""

import pytest
from helpers import _room, make_pc, spawn_item, spawn_mob

from rom24 import boundary, fight, handler_magic, instance, merc

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
VEST = merc.OBJ_VNUM_SCHOOL_VEST

SPELLS = [
    "acid blast",
    "armor",
    "bless",
    "blindness",
    "burning hands",
    "call lightning",
    "calm",
    "cancellation",
    "cause light",
    "cause critical",
    "cause serious",
    "chain lightning",
    "change sex",
    "charm person",
    "chill touch",
    "colour spray",
    "continual light",
    "control weather",
    "create food",
    "create rose",
    "create spring",
    "create water",
    "cure blindness",
    "cure critical",
    "cure disease",
    "cure light",
    "cure poison",
    "cure serious",
    "curse",
    "demonfire",
    "detect evil",
    "detect good",
    "detect hidden",
    "detect invis",
    "detect magic",
    "detect poison",
    "dispel evil",
    "dispel good",
    "dispel magic",
    "earthquake",
    "enchant armor",
    "enchant weapon",
    "energy drain",
    "fireball",
    "fireproof",
    "flamestrike",
    "faerie fire",
    "faerie fog",
    "floating disc",
    "fly",
    "frenzy",
    "gate",
    "giant strength",
    "harm",
    "haste",
    "heal",
    "heat metal",
    "holy word",
    "identify",
    "infravision",
    "invisibility",
    "know alignment",
    "lightning bolt",
    "locate object",
    # magic2.c
    "farsight",
    "portal",
    "nexus",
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


def _gone(ch):
    if ch is not None and ch.instance_id in instance.characters:
        ch.fighting = None
        ch.extract(True)


def _reset(pc, room):
    fight.stop_fighting(pc, True)
    if pc.in_room is not room:
        if pc.in_room is not None:
            pc.in_room.get(pc)
        room.put(pc)
    pc.hit = pc.max_hit = 500
    pc.mana = pc.max_mana = 5000
    pc.move = pc.max_move = 500
    pc.position = merc.POS_STANDING
    pc.wait = pc.daze = 0


def _guarded(pc, line):
    with boundary.guard("command", ch=pc, cmd=line[:40], room=ROOM, trips=False):
        pc.interpret(line)


def _restock(pc):
    """Keep a sword, a vest and a scroll in the pc's hands: object-target
    spells may destroy or move them."""
    names = {instance.items[i].name for i in pc.inventory if i in instance.items}
    if not any("sword" in n for n in names):
        spawn_item(SWORD, pc)
    if not any("vest" in n for n in names):
        spawn_item(VEST, pc)
    if "fuzzscroll" not in names:
        scroll = spawn_item(VEST, pc)
        scroll.item_type = merc.ITEM_SCROLL
        scroll.name = "fuzzscroll"
        scroll.value = [10, "armor", "", "", ""]


@pytest.mark.parametrize("level", [1, 60])
def test_cast_survives_odd_input(discord, booted_world, level):
    room = _room(ROOM)
    pc = make_pc(name="Fuzzcast%d" % level, guild="mage", room_vnum=ROOM, level=level)
    pc.learned = {name: 100 for name in SPELLS}
    try:
        for arg in ARGS:
            _reset(pc, room)
            _guarded(pc, ("cast " + arg).strip())
        assert discord.drain() == []
    finally:
        _reset(pc, room)
        _gone(pc)


@pytest.mark.parametrize("level", [1, 60])
@pytest.mark.parametrize("spell", SPELLS)
def test_cast_spell_survives_every_target(discord, booted_world, spell, level):
    room = _room(ROOM)
    name = "Fuzzspell%s%d" % ("".join(w.capitalize() for w in spell.split()), level)
    pc = make_pc(name=name, guild="mage", room_vnum=ROOM, level=level)
    pc.learned = {spell: 100}
    mob = None
    try:
        for target in ["", "nosuchthing", "self", name.lower(), "sword", "vest", "fuzzscroll"]:
            _reset(pc, room)
            _restock(pc)
            _guarded(pc, ("cast '%s' %s" % (spell, target)).strip())
        # No target while fighting a mob (the TAR_*_OFF fallbacks).
        _reset(pc, room)
        mob = spawn_mob(CITYGUARD, room, level=5)
        mob.hit = mob.max_hit = 1000
        pc.fighting = mob
        mob.fighting = pc
        pc.position = mob.position = merc.POS_FIGHTING
        _guarded(pc, "cast '%s'" % spell)
        _guarded(pc, "cast '%s' guard" % spell)
        assert discord.drain() == []
    finally:
        handler_magic.target_name = ""
        _gone(mob)
        _reset(pc, room)
        _gone(pc)
