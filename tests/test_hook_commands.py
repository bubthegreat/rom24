"""The parts of stock's commands that a pack may change without a copy of the
command: each hook and prog at its place, and stock's way when none answers."""

import pytest
from helpers import _room, make_pc, run, spawn_item, spawn_mob

from rom24 import const, hooks, instance, merc, nanny, registry
from rom24.flags import AffectFlag, ExtraFlag, FurnitureFlag

CITYGUARD, SWORD, BAG, WAND, FURNITURE, POTION, SCROLL = 3060, 3022, 3032, 3044, 3134, 3083, 3040
FLAGS = int(FurnitureFlag.STAND_ON | FurnitureFlag.SIT_ON | FurnitureFlag.REST_ON | FurnitureFlag.SLEEP_ON)
HEAD = "from rom24 import api\ntold = []\n"


@pytest.fixture
def pack(booted_world, tmp_path):
    """pack(text, source): load a pack file. Gives back its `told` list."""
    sources = []

    def load(text, source="a/one.py"):
        import sys

        path = tmp_path / source.replace("/", "_")
        path.write_text(HEAD + text)
        registry.load(str(path), source)
        sources.append(source)
        return sys.modules[registry._module_name(source)].told

    yield load
    registry.change([], gone=sources)


@pytest.fixture
def no(pack):
    """no("drop", ...): a pack that refuses these deeds."""
    return lambda *deeds: pack(
        "@api.hook(api.hooks.refusal)\n"
        "def no(ch, deed, target):\n"
        "    if deed in %r:\n"
        "        told.append((deed, target))\n"
        "        return 'No %%s.' %% deed\n" % (deeds,)
    )


@pytest.fixture
def make(booted_world):
    made = []

    def make(name, level=50, **more):
        ch = make_pc(name=name, level=level, **more)
        made.append(ch)
        return ch

    yield make
    for ch in made:
        if ch.instance_id in instance.characters:
            ch.fighting = None
            ch.position = merc.POS_STANDING
            ch.extract(True)


def said(ch):
    text = "".join(ch.captured)
    ch.captured.clear()
    return text


# --- before a command runs ---------------------------------------------------------


def test_command_refusal_hears_the_argument(pack, make):
    """The text after the command's word, as the command will get it. A
    handler with fewer parameters still answers."""
    ch = make("Cmdarg")
    assert hooks.command_refusal(ch, "say", merc.POS_RESTING, "hello") == ""
    told = pack(
        "@api.hook(api.hooks.command_refusal)\n"
        "def no(ch, command, argument):\n"
        "    told.append((command, argument))\n"
        "    return 'Not those words.' if argument.startswith('bad') else None\n"
    )
    pack(
        "@api.hook(api.hooks.command_refusal)\n"
        "def nor(ch, command):\n"
        "    return 'Not that.' if command == 'sit' else None\n",
        "b/two.py",
    )
    assert run(ch, "say  bad words here") == "Not those words.\n"
    assert run(ch, "'bad word") == "Not those words.\n"
    assert run(ch, "say good words") == "You say 'good words'\n"
    assert run(ch, "sit") == "Not that.\n"
    assert run(ch, "smile bad") == "Not those words.\n"
    assert told == [("say", "bad words here"), ("'", "bad word"), ("say", "good words"), ("", "bad")]


# --- deeds of the refusal hook -----------------------------------------------------


class _Playing:
    def __init__(self, ch):
        self.character = ch

    def is_connected(self, state):
        return state is nanny.con_playing


def test_transfer_asks_for_each(no, make, monkeypatch):
    imm, one, two = make("Cmdimm", level=60), make("Cmdone"), make("Cmdtwo")
    one.in_room.get(one)
    there = _room(3005)
    there.put(one)
    told = no("transfer")
    monkeypatch.setattr(merc, "descriptor_list", [_Playing(ch) for ch in (imm, one, two)])
    assert run(imm, "transfer cmdone") == "No transfer.\n" and one.in_room is there
    assert run(imm, "transfer all") == "No transfer.\nNo transfer.\n" and one.in_room is there
    assert told == [("transfer", one), ("transfer", one), ("transfer", two)]


def test_zap_and_brandish_ask_of_what_is_held(no, make):
    ch = make("Cmdzap")
    told = no("zap", "brandish")
    sword = spawn_item(SWORD, ch)
    ch.raw_equip(sword, "held")
    assert run(ch, "zap cmdzap") == "You can zap only with a wand.\n" and not told
    ch.raw_unequip(sword)
    wand = spawn_item(WAND, ch)
    ch.raw_equip(wand, "held")
    charges = wand.value[2]
    assert run(ch, "zap nobody") == "No zap.\n"  # before it looks for the target
    assert run(ch, "brandish") == "No brandish.\n"  # before it looks what the thing is
    assert told == [("zap", wand), ("brandish", wand)] and wand.value[2] == charges and ch.wait == 0


@pytest.fixture
def couch(make):
    """One who is by a couch that takes two, to sit, rest, sleep or stand on."""
    ch = make("Cmdcouch")
    one = spawn_item(FURNITURE, ch.in_room)
    one.name, one.value = "couch", [2, 0, FLAGS, 0, 0]
    yield ch, one
    one.extract()


def test_drop_put_and_remove_ask(no, make):
    ch = make("Cmddrop")
    sword, bag = spawn_item(SWORD, ch), spawn_item(BAG, ch)
    bag.value[0] = bag.value[3] = 1000
    told = no("drop", "put", "remove")
    assert run(ch, "drop sword") == "No drop.\n" and sword.in_living is ch
    assert run(ch, "drop all") == "No drop.\n" * 2 and len(ch.inventory) == 2
    assert run(ch, "put sword bag") == "No put.\n" and sword.in_living is ch
    assert run(ch, "put all bag") == "" and sword.in_living is ch  # left out, as what will not fit is
    ch.raw_equip(sword, "main_hand")
    assert run(ch, "remove sword") == "No remove.\n" and sword.equipped_to == "main_hand"
    assert told[0] == ("drop", sword) and told[3:] == [("put", sword), ("put", sword), ("remove", sword)]


def test_taking_a_place_asks_first_of_nothing_then_of_the_furniture(pack, couch):
    ch, one = couch
    told = pack(
        "@api.hook(api.hooks.refusal)\n"
        "def no(ch, deed, target):\n"
        "    told.append((deed, target))\n"
        "    return 'Not there.' if target is not None else None\n"
    )
    for command in ("rest", "sit", "sleep"):
        assert run(ch, command + " couch") == "Not there.\n", command
        assert told == [(command, None), (command, one)] and not ch.on and ch.position == merc.POS_STANDING
        told.clear()
    ch.position = merc.POS_RESTING
    assert run(ch, "stand couch") == "Not there.\n" and told == [("stand", None), ("stand", one)]
    ch.position = merc.POS_FIGHTING
    told.clear()
    run(ch, "rest"), run(ch, "sit"), run(ch, "sleep"), run(ch, "stand")
    assert told == []  # one who fights is told so, and nothing is asked


def test_waking_asks_tells_and_looks(pack, no, make):
    ch, other = make("Cmdsleeper"), make("Cmdwaker")
    told = pack(
        "@api.hook(api.hooks.wakes)\n"
        "def wakes(ch, position, furniture):\n"
        "    told.append((position, furniture, len(ch.captured)))\n"
    )
    for command, position in (("stand", merc.POS_STANDING), ("rest", merc.POS_RESTING), ("sit", merc.POS_SITTING)):
        ch.position = merc.POS_SLEEPING
        ch.captured.clear()
        text = run(ch, command)
        assert ch.position == position and text.startswith("You wake")
        assert (ch.in_room.name in text) is (command == "stand")  # stock looks about
        assert told.pop() == (position, None, 0) and told == []
    pack("@api.hook(api.hooks.looks_on_waking)\ndef no_look(ch):\n    return False\n", "b/look.py")
    ch.position = merc.POS_SLEEPING
    assert run(ch, "stand") == "You wake and stand up.\n"
    ch.position, told[:] = merc.POS_SLEEPING, []
    asked = no("wake")
    for command in ("stand", "rest", "sit"):
        assert run(ch, command) == "No wake.\n" and ch.position == merc.POS_SLEEPING
    assert run(other, "wake cmdsleeper") == "No wake.\n"
    assert asked == [("wake", ch)] * 4 and told == []
    ch.position = merc.POS_STANDING


# --- progs of one object -----------------------------------------------------------


def test_a_sit_prog_sees_to_it_all(pack, couch):
    ch, one = couch
    told = pack(
        "@api.on_sit(%d)\n"
        "def seat(ctx):\n"
        "    told.append((ctx.actor, ctx.obj, ctx.arg))\n"
        "    ctx.send('It is wet.')\n"
        "    return ctx.arg != 'sit'\n" % FURNITURE
    )
    for command in ("rest", "sleep"):
        assert run(ch, command + " couch") == "It is wet.\n"
        assert told.pop() == (ch, one, command) and not ch.on and ch.position == merc.POS_STANDING
    assert run(ch, "sit couch").startswith("It is wet.\nYou sit") and ch.on == one.instance_id
    assert (
        run(ch, "stand couch") == "It is wet.\n" and told[-1] == (ch, one, "stand") and ch.position == merc.POS_SITTING
    )


# --- one rule of a command ---------------------------------------------------------


def test_recall_goes_where_the_hook_says(pack, make):
    ch, mage = make("Cmdrecall"), make("Cmdmage", guild="mage")
    ch.in_room.get(ch)
    _room(3005).put(ch)
    assert hooks.recall_room(ch) == merc.ROOM_VNUM_TEMPLE
    run(ch, "recall")
    assert ch.in_room.vnum == merc.ROOM_VNUM_TEMPLE
    told = pack(
        "@api.hook(api.hooks.recall_room)\ndef home(ch):\n    told.append(ch)\n    return 3054 if ch.level else 99999\n"
    )
    run(ch, "/")
    assert ch.in_room.vnum == 3054 and told == [ch]
    const.skill_table["word of recall"].spell_fun("word of recall", 50, mage, mage, merc.TARGET_CHAR)
    assert mage.in_room.vnum == 3054 and told == [ch, mage]
    mage.level = 0  # a room that the world has not
    mage.captured.clear()
    assert "You are completely lost.\n" in run(mage, "recall") and mage.in_room.vnum == 3054


def test_mana_cost(pack, make):
    """Stock's price: by level, 50 two levels below; cast and spells use it."""
    ch = make("Cmdmana", guild="mage", level=50)
    ch.learned["armor"] = 100
    armor = const.skill_table["armor"]
    learned_at = ch.guild.level_of(armor)
    assert hooks.mana_cost(ch, armor) == 5
    for level, cost in ((learned_at - 2, 50), (learned_at, 50), (learned_at + 2, 25), (learned_at + 40, 5)):
        ch.level = level
        assert hooks.mana_cost(ch, armor) == cost, level
    ch.level = 50
    pack("@api.hook(api.hooks.mana_cost)\ndef dear(ch, skill):\n    return 33 if skill.name == 'armor' else None\n")
    assert "armor                33 mana" in run(ch, "spells all")
    ch.mana = 32
    assert run(ch, "cast armor") == "You don't have enough mana.\n"
    ch.mana = 100
    run(ch, "cast armor")
    assert ch.mana in (100 - 33, 100 - 16)


def test_who_may_join_a_fight(pack, make):
    """The one rule against stealing a kill, in each command that has it."""
    ch, other = make("Cmdjoin", guild="thief"), make("Cmdfirst")
    ch.learned.update({"backstab": 100, "bash": 100, "dirt kicking": 100, "trip": 100, "rescue": 100})
    guard = spawn_mob(CITYGUARD, ch.in_room)
    guard.hit = guard.max_hit = 30000
    words = "Kill stealing is not permitted.\n"
    commands = ["kill", "murder", "backstab", "dirt", "trip", "rescue"]
    try:
        guard.fighting, other.fighting = other, guard
        assert not hooks.may_join_fight(ch, guard, other) and hooks.may_join_fight(ch, guard, None)
        for command in commands:
            assert run(ch, command + (" cmdfirst" if command == "rescue" else " cityguard")).startswith(
                words.rstrip("\n")
            ), command
        ch.leader = other.instance_id
        assert hooks.may_join_fight(ch, guard, other)
        ch.leader = None
        told = pack(
            "@api.hook(api.hooks.may_join_fight)\n"
            "def anyone(ch, victim, foe):\n"
            "    told.append((ch, victim, foe))\n"
            "    return True\n"
        )
        for command in commands:
            for one in (ch, guard):
                one.position, one.wait = merc.POS_STANDING, 0
            ch.fighting, guard.fighting, other.fighting = None, other, guard
            guard.affected_by &= ~AffectFlag.BLIND
            text = run(ch, command + (" cmdfirst" if command == "rescue" else " cityguard"))
            assert words.rstrip("\n") not in text and told.pop() == (ch, guard, other) and not told, command
    finally:
        for one in (ch, other):
            one.fighting = None
        guard.fighting = None
        guard.extract(True)


def test_kill_asks_of_whom_it_found(no, make):
    ch, other = make("Cmdkiller"), make("Cmdkilled")
    told = no("kill")
    assert run(ch, "kill nobody") == "They aren't here.\n" and told == []
    assert run(ch, "kill cmdkilled") == "No kill.\n" == run(ch, "kill cmdkiller")
    assert told == [("kill", other), ("kill", ch)] and ch.fighting is None


def test_the_chance_of_a_skill(pack, make):
    """Asked just before the roll; 0 always fails, and stock's is its own."""
    ch = make("Cmdchance")
    assert hooks.skill_chance(ch, ch, "bash", 37) == 37
    names = ("bash", "dirt kicking", "trip", "disarm", "kick", "rescue", "backstab")
    ch.learned.update(dict.fromkeys((*names, "sword"), 100))
    ch.raw_equip(spawn_item(SWORD, ch), "main_hand")
    told = pack(
        "@api.hook(api.hooks.skill_chance)\n"
        "def never(ch, victim, sn, chance):\n"
        "    if ch.name == 'Cmdchance':\n"
        "        told.append((victim.name, sn))\n"
        "        return 0\n"
    )
    guard = spawn_mob(CITYGUARD, ch.in_room)
    guard.hit = guard.max_hit = 30000
    guard.raw_equip(spawn_item(SWORD, guard), "main_hand")
    friend = make("Cmdfriend")
    words = {"bash": "fall flat", "disarm": "fail to disarm", "rescue": "fail the rescue"}
    try:
        for sn in names:
            for one in (ch, guard, friend):
                one.position, one.wait, one.fighting, one.hit = merc.POS_STANDING, 0, None, one.max_hit
            if sn in ("disarm", "kick"):
                ch.fighting, ch.position = guard, merc.POS_FIGHTING
            if sn == "rescue":
                friend.leader, guard.fighting, friend.fighting = ch.instance_id, friend, guard
            target = {"rescue": " cmdfriend", "disarm": "", "kick": ""}.get(sn, " cityguard")
            text = run(ch, sn.split()[0] + target)
            assert told.pop() == (friend.name if sn == "rescue" else guard.name, sn) and not told, (sn, text)
            assert words.get(sn, "") in text, (sn, text)
    finally:
        for one in (ch, guard, friend):
            one.fighting = None
        guard.extract(True)


def test_the_progs_of_using_one_thing(pack, make):
    """A prog of a potion, a scroll, a held thing, and of one given or dropped
    sees to it all, or (a pass) leaves it to stock."""
    ch, other = make("Cmdprogs"), make("Cmdtaker")
    told = pack(
        "def prog(ctx):\n"
        "    told.append((ctx.obj.vnum, ctx.arg, ctx.victim))\n"
        "    ctx.send('A prog.')\n"
        "    return ctx.actor.gold == 0\n"
        "api.on_quaff(%d)(prog)\napi.on_recite(%d)(prog)\napi.on_brandish(%d)(prog)\n"
        "api.on_give(obj=%d)(prog)\napi.on_drop(%d)(prog)\n" % (POTION, SCROLL, SWORD, SWORD, SWORD)
    )
    for gold in (0, 1):  # 0: the prog has seen to it
        ch.gold = gold
        potion, scroll, sword = spawn_item(POTION, ch), spawn_item(SCROLL, ch), spawn_item(SWORD, ch)
        assert "You quaff %s.\nA prog.\n" % potion.short_descr in run(ch, "quaff potion")
        assert (potion.instance_id in instance.items) is (gold == 0)
        assert run(ch, "recite scroll cmdtaker").startswith("You recite %s.\nA prog.\n" % scroll.short_descr)
        assert (scroll.instance_id in instance.items) is (gold == 0)
        ch.raw_equip(sword, "held")
        assert run(ch, "brandish") == "A prog.\n" + ("You can brandish only with a staff.\n" if gold else "")
        ch.raw_unequip(sword)
        text = run(ch, "drop sword")
        assert text == "You drop %s.\nA prog.\n" % sword.short_descr and sword.in_room is ch.in_room
        run(ch, "get sword")
        text = run(ch, "give sword cmdtaker")
        assert text.startswith("A prog.\n") and sword.in_living is (other if gold else ch)
        assert told == [
            (POTION, "", None),
            (SCROLL, "cmdtaker", other),
            (SWORD, "", None),
            (SWORD, "", None),
            (SWORD, "", other),
        ]
        told.clear()
        for one in (potion, scroll, sword):
            if one.instance_id in instance.items:
                one.extract()


def test_a_melting_thing_and_its_drop_prog(pack, make):
    ch = make("Cmdmelt")
    sword = spawn_item(SWORD, ch)
    sword.extra_flags |= ExtraFlag.MELT_DROP
    pack("@api.on_drop(%d)\ndef keeps(ctx):\n    return True\n" % SWORD)
    assert "dissolves" not in run(ch, "drop all") and sword.in_room is ch.in_room
    registry.change([], gone=["a/one.py"])
    run(ch, "get sword")
    assert "dissolves into smoke" in run(ch, "drop sword") and sword.instance_id not in instance.items


def test_quaff_and_recite_ask(pack, no, make):
    ch = make("Cmdquaff", level=1)
    potion, scroll = spawn_item(POTION, ch), spawn_item(SCROLL, ch)
    potion.level = scroll.level = 10
    assert hooks.level_to_use(potion) == 10
    told = no("quaff", "recite")
    assert run(ch, "quaff potion") == "This liquid is too powerful for you to drink.\n" and told == []
    assert run(ch, "recite scroll") == "This scroll is too complex for you to comprehend.\n" and told == []
    pack(
        "@api.hook(api.hooks.level_to_use)\ndef any_level(item):\n    return 0\n"
        "@api.hook(api.hooks.wait_pulses)\ndef slow(ch, pulses, what):\n    return 12 if what == 'quaff' else None\n",
        "b/two.py",
    )
    assert run(ch, "quaff potion") == "No quaff.\n" and run(ch, "recite scroll") == "No recite.\n"
    assert told == [("quaff", potion), ("recite", scroll)] and ch.wait == 0
    registry.change([], gone=["a/one.py"])
    run(ch, "quaff potion")
    assert potion.instance_id not in instance.items and ch.wait == 12


def test_a_pack_takes_over_a_quit(pack, booted_world):
    """hooks.quits: one's own quit, and one that the game makes."""
    ch = make_pc(name="Hookquits")
    told = pack(
        "@api.hook(api.hooks.quits)\ndef stay(ch):\n    told.append(ch.name)\n    ch.send('You stay.\\n')\n    return True\n"
    )
    ch.captured.clear()
    run(ch, "quit")
    ch.do_quit("")
    assert "".join(ch.captured) == "You stay.\nYou stay.\n" and told == ["Hookquits"] * 2
    assert ch.instance_id in instance.characters
    ch.extract(True)
