"""The questions that the engine asks (rom24.hooks), each at its place."""

import os
import typing
from types import SimpleNamespace

import pytest
from helpers import _room, corpse_in_room, make_pc, run, spawn_item, spawn_mob

from rom24 import (
    comm,
    const,
    db,
    fight,
    handler_magic,
    handler_pc,
    hooks,
    instance,
    interp,
    merc,
    nanny,
    registry,
    settings,
)
from rom24.flags import AffectFlag, PlrFlag

CITYGUARD, SWORD, BAG = 3060, 3022, 3032
HEAD = "from rom24 import api\ntold = []\n"


@pytest.fixture
def pack(booted_world, tmp_path):
    """pack(text, source): load a pack file. Gives back its `told` list."""
    sources = []

    def load(text, source="a/one.py"):
        path = tmp_path / source.replace("/", "_")
        path.write_text(HEAD + text)
        registry.load(str(path), source)
        sources.append(source)
        import sys

        return sys.modules[registry._module_name(source)].told

    yield load
    registry.change([], gone=sources)


REFUSE = """
@api.hook(api.hooks.refusal)
def no(ch, deed, target):
    told.append((deed, target))
    return "No %s." % deed if deed in {deeds!r} else None
"""


@pytest.fixture
def no(pack):
    return lambda *deeds: pack(REFUSE.replace("{deeds!r}", repr(deeds)))


@pytest.fixture
def two(booted_world):
    two = [make_pc(name=name, level=50) for name in ("Askone", "Asktwo")]
    for ch in two:
        ch.mana = ch.max_mana = 1000
    yield two
    for ch in two:
        if ch.instance_id in instance.characters:
            ch.extract(True)


def said(ch):
    text = "".join(ch.captured)
    ch.captured.clear()
    return text


def test_the_first_reason_of_several_files_counts(pack, two, discord):
    ch, other = two
    assert hooks.refusal(ch, "take", other) == "" and not hooks.refused(ch, "take", other)
    pack(REFUSE.replace("{deeds!r}", "('take',)"))
    pack(
        "@api.hook(api.hooks.refusal)\ndef no(ch, deed, target):\n    return 'Never.' if deed == 'sell' else None\n",
        "b/two.py",
    )
    assert hooks.refused(ch, "take", other) and said(ch) == "No take.\n"
    assert hooks.refusal(ch, "sell", other) == "Never." and hooks.refusal(ch, "give", other) == ""
    pack("@api.hook(api.hooks.refusal)\ndef no(ch, deed, target):\n    return 5\n", "c/three.py")
    assert hooks.refusal(ch, "sell", other) == "Never."
    assert "the answer must be of type str" in "".join(discord.drain())


SAFE = """
@api.hook(api.hooks.is_safe)
def safe(ch, victim):
    told.append(("melee", victim))
    if victim is ch:
        return None
    ch.send("No attack.\\n")
    return True

@api.hook(api.hooks.is_safe_spell)
def spell(ch, victim, area):
    told.append(("spell", victim))
    return True if area else None
"""


def test_attack(pack, two):
    """is_safe and is_safe_spell are the one check of an attack (there is no
    refusal "attack"): stock's rules, or a pack's answer."""
    ch, other = two
    assert "attack" not in deeds()
    mob = spawn_mob(CITYGUARD, ch.in_room)
    asked = pack("@api.hook(api.hooks.refusal)\ndef any(ch, deed, target):\n    told.append(deed)\n", "b/asked.py")
    for victim in (mob, other):
        fight.is_safe(ch, victim), fight.is_safe_spell(ch, victim, False)
    assert not (fight.is_safe(ch, mob) or fight.is_safe_spell(ch, mob, False)) and asked == []
    said(ch)
    heard = pack(SAFE)
    run(ch, "kill cityguard")
    assert said(ch) == "No attack.\n" and ch.fighting is None and ("melee", mob) in heard
    assert fight.is_safe_spell(ch, mob, True) and said(ch) == "" and ("spell", mob) in heard
    assert not fight.is_safe(ch, ch)
    hit = mob.hit
    fight.damage(ch, mob, 50, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert mob.hit == hit
    mob.extract(True)


def test_cast_reaches_each_spell_at_another(no, two, monkeypatch):
    ch, other = two
    ch.guild = const.guild_table["cleric"]
    ch.learned = dict.fromkeys(const.skill_table, 100)
    other.hit, other.max_hit, ch.hit, ch.max_hit = 10, 500, 10, 500
    heard = no("cast")
    run(ch, "cast 'heal' asktwo")
    assert other.hit == 10 and "No cast." in said(ch)
    const.skill_table["mass healing"].spell_fun("mass healing", 50, ch, None, merc.TARGET_NONE)
    assert other.hit == 10 and ch.hit > 10
    for spell in ("calm", "faerie fog"):
        ch.position = other.position = merc.POS_STANDING
        other.affected_by |= AffectFlag.HIDE
        const.skill_table[spell].spell_fun(spell, 50, ch, None, merc.TARGET_NONE)
        assert other.affected == [] and other.affected_by & AffectFlag.HIDE, spell
    other.in_room.get(other)
    _room(merc.ROOM_VNUM_ALTAR).put(other)
    handler_magic.target_name = "asktwo"
    other.act &= ~PlrFlag.NOSUMMON
    other.affected_by &= ~AffectFlag.HIDE
    for room in (ch.in_room, other.in_room):
        monkeypatch.setattr(room, "room_flags", 0)
    said(ch)
    const.skill_table["summon"].spell_fun("summon", 60, ch, None, merc.TARGET_NONE)
    assert other.in_room.vnum == merc.ROOM_VNUM_ALTAR and "No cast." in said(ch)
    assert all(target is not ch for _deed, target in heard)


def deeds():
    return typing.get_args(hooks.Deed.__value__)


WEAR_GATE = """
@api.hook(api.hooks.may_wear)
def gate(ch, item):
    told.append(item.level)
    if item.level > 60:
        ch.send("Too grand.\\n")
        return False
    return True if item.level > ch.level else None
"""


def test_wearing_is_one_decision(pack, two):
    """may_wear is wear_obj's one check (there is no refusal "wear"): stock's
    level gate, or a pack's answer, which may lift the gate, refuse with its
    own words, or pass (None) to stock's."""
    ch, _other = two
    assert "wear" not in deeds()
    sword = spawn_item(SWORD, ch)
    sword.level = ch.level + 1
    run(ch, "wield sword")
    assert said(ch) == "You must be level %d to use this object.\n" % sword.level and not sword.equipped_to
    told = pack(WEAR_GATE)
    run(ch, "wield sword")
    assert sword.equipped_to and told == [sword.level]
    run(ch, "remove sword")
    sword.level = 61
    said(ch)
    run(ch, "wield sword")
    assert said(ch) == "Too grand.\n" and not sword.equipped_to
    sword.level = 1
    run(ch, "wield sword")
    assert sword.equipped_to
    sword.extract()


@pytest.mark.parametrize(
    "deed, command",
    [
        ("follow", "follow asktwo"),
        ("give", "give sword asktwo"),
        ("give coins", "give 5 gold asktwo"),
        ("drop coins", "drop 5 gold"),
        ("take", "get bag"),
        ("sacrifice", "sacrifice bag"),
        ("group", "group asktwo"),
        ("rescue", "rescue asktwo"),
    ],
)
def test_a_command_is_refused(no, two, deed, command):
    ch, other = two
    ch.gold = 5
    sword, bag = spawn_item(SWORD, ch), spawn_item(BAG, ch.in_room)
    sword.level = 1
    if deed == "group":
        other.master = ch.instance_id
    if deed == "rescue":
        ch.learned["rescue"] = 100
        other.fighting = ch.fighting = None
        mob = spawn_mob(CITYGUARD, ch.in_room)
        other.leader = ch.instance_id
        other.fighting = mob
    heard = no(deed)
    run(ch, command)
    assert said(ch) == "No %s.\n" % deed
    assert (deed, {"drop coins": None, "take": bag, "sacrifice": bag}.get(deed, other)) in heard
    assert ch.gold == 5 and sword.in_living is ch and not sword.equipped_to and bag.in_room is ch.in_room
    assert ch.master is None and other.leader in (None, ch.instance_id)
    other.master = other.leader = other.fighting = None
    bag.extract()
    if deed == "rescue":
        mob.extract(True)


def test_buy_and_sell(no, two):
    ch, _other = two
    ch.in_room.get(ch)
    _room(3011).put(ch)  # the weaponsmith's
    ch.gold = 1000
    no("buy", "sell")
    run(ch, "buy sword")
    assert said(ch) == "No buy.\n" and ch.gold == 1000
    sword = spawn_item(SWORD, ch)
    run(ch, "sell sword")
    assert said(ch) == "No sell.\n" and sword.in_living is ch


def test_buy_many_asks_twice(no, two):
    ch, _other = two
    ch.in_room.get(ch)
    _room(3011).put(ch)
    ch.gold = 1000
    no("buy many")
    run(ch, "buy 2*sword")
    assert said(ch) == "No buy many.\n"
    run(ch, "buy sword")
    assert "You buy" in said(ch)


def test_use_of_what_lies_in_the_room(no, two):
    ch, _other = two
    ch.in_room.get(ch)
    _room(3005).put(ch)  # the temple square, with a fountain
    skin = spawn_item(3138, ch)
    skin.value[1] = 0
    no("use")
    for command in ("drink", "fill buffalo"):
        run(ch, command)
        assert said(ch) == "No use.\n", command
    portal = spawn_item(merc.OBJ_VNUM_PORTAL, ch.in_room)
    portal.value = [1, 0, 0, 3001, 0]
    run(ch, "enter %s" % portal.name.split()[0])
    assert said(ch) == "No use.\n" and ch.in_room.vnum == 3005
    portal.extract()


def test_pour_for_another_is_a_gift(no, two):
    ch, other = two
    skin, cup = spawn_item(3138, ch), spawn_item(3138, other)
    skin.value[1], cup.value[1] = 5, 0
    other.raw_equip(cup, "held")
    no("give")
    run(ch, "pour buffalo asktwo")
    assert said(ch) == "No give.\n" and cup.value[1] == 0


def test_a_spell_at_what_is_not_ones_own(no, two):
    ch, _other = two
    ch.guild = const.guild_table["cleric"]
    ch.learned = dict.fromkeys(const.skill_table, 100)
    mine, floor = spawn_item(SWORD, ch), spawn_item(BAG, ch.in_room)
    heard = no("take", "cast")
    run(ch, "cast curse bag")
    assert said(ch) == "No take.\n" and ("take", floor) in heard and not floor.extra_flags
    mana = ch.mana
    run(ch, "cast 'cure light' asktwo")
    assert said(ch) == "No cast.\n" and ch.mana == mana and ch.wait == 0
    floor.extract()
    assert mine.in_living is ch


def test_brought(pack, two, monkeypatch):
    ch, other = two
    told = pack("@api.hook(api.hooks.brought)\ndef made(ch, obj):\n    told.append((ch, obj.vnum, obj.in_room))\n")
    for spell, vnum in (
        ("create food", merc.OBJ_VNUM_MUSHROOM),
        ("create spring", merc.OBJ_VNUM_SPRING),
        ("continual light", merc.OBJ_VNUM_LIGHT_BALL),
    ):
        handler_magic.target_name = ""
        const.skill_table[spell].spell_fun(spell, 50, ch, None, merc.TARGET_NONE)
        assert told.pop() == (ch, vnum, ch.in_room)
    sword = spawn_item(SWORD, other)
    other.raw_equip(sword, "main_hand")
    fight.disarm(ch, other)
    assert told == [(ch, SWORD, ch.in_room)] and sword.in_room is ch.in_room
    for number in list(ch.in_room.items):
        if instance.items[number].vnum in (
            merc.OBJ_VNUM_MUSHROOM,
            merc.OBJ_VNUM_SPRING,
            merc.OBJ_VNUM_LIGHT_BALL,
            SWORD,
        ):
            instance.items[number].extract()


def test_a_thief_is_refused_and_a_purge_is_a_logout(no, pack, two, monkeypatch):
    from rom24 import game_utils, special

    ch, other = two
    other.gold = 1000
    thief = spawn_mob(CITYGUARD, ch.in_room, level=50)
    monkeypatch.setattr(game_utils, "number_bits", lambda width: 0)
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: high)
    heard = no("steal")
    special.spec_thief(thief)
    assert other.gold == 1000 and ("steal", other) in heard
    thief.extract(True)
    told = pack("@api.hook(api.hooks.logged_out)\ndef bye(ch):\n    told.append(ch.name)\n", "b/two.py")
    ch.trust = ch.level = merc.MAX_LEVEL
    run(ch, "purge asktwo")
    assert told == ["Asktwo"] and other.instance_id not in instance.characters


def test_enter(no, two):
    ch, _other = two
    heard = no("enter")
    room = _room(merc.ROOM_VNUM_TEMPLE)
    assert not ch.can_see_room(room) and ("enter", room) in heard


def test_marks_are_put_together(pack, two, monkeypatch):
    ch, other = two
    playing = SimpleNamespace(
        is_connected=lambda state: state == nanny.con_playing, character=other, original=None, snoop_by=None
    )
    monkeypatch.setattr(merc, "descriptor_list", [playing])
    run(ch, "look")
    plain = said(ch)
    for number in "12":
        pack(
            "@api.hook(api.hooks.marks)\ndef mark(ch):\n    return '(M%s) ' if ch.name == 'Asktwo' else None\n"
            % number,
            number + "/m.py",
        )
    assert hooks.marks(ch) == "" and sorted(hooks.marks(other).split()) == ["(M1)", "(M2)"]
    run(ch, "look")
    assert said(ch) == plain.replace("Asktwo", hooks.marks(other) + "Asktwo")
    for command in ("who", "whois asktwo"):
        run(ch, command)
        assert hooks.marks(other) + "Asktwo" in said(ch), command


def test_a_death_is_stopped(pack, two):
    ch, _other = two
    told = pack(
        "@api.hook(api.hooks.death_stopped)\ndef stop(victim, killer):\n    told.append((victim, killer))\n    return True\n"
    )
    mob = spawn_mob(CITYGUARD, ch.in_room)
    fight.damage(mob, ch, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert told == [(ch, mob)] and ch.position == merc.POS_STANDING and corpse_in_room(ch.in_room) is None
    mob.extract(True)


def test_a_reset_may_be_refused(pack, booted_world):
    area = next(a for a in instance.areas.values() if a.name == "Midgaard")
    assert area.player_count == 0
    reset = next(r for r in area.reset_list if r.command == "O" and instance.instances_by_item.get(r.arg1))
    room = _room(reset.arg3)

    def lie():
        return [instance.items[number] for number in room.items if instance.items[number].vnum == reset.arg1]

    there = lie()
    for item in there:
        room.get(item)
    told = pack(
        "@api.hook(api.hooks.may_reset)\ndef may(template):\n    told.append(template.vnum)\n    return False\n"
    )
    db.reset_area(area)
    assert reset.arg1 in told and lie() == []
    registry.unload("a/one.py")
    db.reset_area(area)
    (new,) = lie()
    new.extract()
    for item in there:
        room.put(item)


def test_carried_and_corpse_made(pack, two):
    ch, _other = two
    told = pack(
        "@api.hook(api.hooks.carried)\ndef got(ch, obj):\n    told.append((ch, obj))\n"
        "@api.hook(api.hooks.corpse_made)\ndef made(dead, corpse):\n    told.append((dead, corpse, corpse.in_room, len(corpse.inventory)))\n"
    )
    sword = spawn_item(SWORD, ch.in_room)
    run(ch, "get sword")
    assert told == [(ch, sword)]
    room = ch.in_room
    fight.raw_kill(ch)
    corpse = corpse_in_room(room)
    assert told[1:] == [(ch, corpse, room, 1)]
    corpse.extract()


def test_age(pack, two):
    ch, _other = two
    assert ch.get_age() == hooks.age_of(ch) == 17
    pack("@api.hook(api.hooks.age_of)\ndef age(ch):\n    return 99\n")
    run(ch, "score")
    assert "99 years old" in said(ch)


def test_a_command_may_come_before_another(pack, booted_world):
    assert interp.find_command("go", 1).name == "gossip"
    pack("@api.command('go', pos=api.POS_DEAD, override=True, before='gossip')\ndef do_zzgo(ctx):\n    pass\n")
    assert interp.find_command("go", 1).name == "go" and interp.find_command("gos", 1).name == "gossip"
    assert interp.find_command("go", merc.MAX_LEVEL).name == "goto"
    registry.unload("a/one.py")
    assert interp.find_command("go", 1).name == "gossip"


def test_who_answers_for_a_charmed_mob(two):
    from rom24 import handler_ch

    ch, _other = two
    mob = spawn_mob(CITYGUARD, ch.in_room)
    assert handler_ch.answers_for(mob) is mob and handler_ch.answers_for(ch) is ch
    mob.master = ch.instance_id
    assert handler_ch.answers_for(mob) is mob  # it only follows
    mob.affected_by |= AffectFlag.CHARM
    assert handler_ch.answers_for(mob) is ch
    mob.in_room.get(mob)
    _room(merc.ROOM_VNUM_TEMPLE).put(mob)
    assert handler_ch.answers_for(mob) is ch  # wherever it is
    mob.master = None
    mob.extract(True)


def test_a_pfile_moves_to_the_dead_or_is_gone(two):
    for ch, dead in zip(two, (True, False)):
        ch.save(force=True)
        folder = handler_pc.pfile_dir(ch.name)
        handler_pc.retire_pfile(ch.name, dead=dead)
        assert not os.path.exists(folder) and handler_pc.Pc.load_stub(ch.name) is None
        assert os.path.isfile(os.path.join(settings.PLAYER_DIR, "dead", ch.name, "player.json")) is dead


def test_a_new_name_may_be_refused(pack, booted_world, monkeypatch):
    from test_new_character_login import _FakeSock, _type  # the login's own helpers

    from rom24.miniboa.telnet import TelnetClient

    pack("@api.hook(api.hooks.name_refused)\ndef no(name):\n    return name == 'Asktaken' or None\n")
    monkeypatch.setattr(merc, "descriptor_list", [])
    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    assert "Illegal name, try another.\nName: " in _type(d, "asktaken")
    assert "Did I get that right, Askfree" in _type(d, "askfree")
    comm.close_socket(d)


def test_command(pack, two):
    """hooks.command_refusal: asked by interpret for each line, with the
    command's name and position ("" and POS_DEAD for no command)."""
    ch, _other = two
    assert run(ch, "score") != "" and hooks.command_refusal(ch, "score", merc.POS_DEAD, "") == ""
    told = pack(
        "@api.hook(api.hooks.command_refusal)\n"
        "def no(ch, command, position):\n"
        "    told.append((command, position))\n"
        "    return 'You cannot.' if command in ('kill', '') else None\n"
    )
    assert run(ch, "kill nobody") == "You cannot.\n"
    assert run(ch, "smile") == "You cannot.\n"
    assert run(ch, "score") != "You cannot.\n"
    assert told == [("kill", merc.POS_FIGHTING), ("", merc.POS_DEAD), ("score", merc.POS_DEAD)]
