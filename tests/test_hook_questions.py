"""The questions that the engine asks (rom24.hooks), each at its place."""
import os
from types import SimpleNamespace

import pytest

from helpers import _room, corpse_in_room, make_pc, run, spawn_item, spawn_mob

from rom24 import comm, const, db, fight, handler_pc, hooks, instance, interp, merc, nanny, registry, settings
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
    pack("@api.hook(api.hooks.refusal)\ndef no(ch, deed, target):\n    return 'Never.' if deed == 'wear' else None\n", "b/two.py")
    assert hooks.refused(ch, "take", other) and said(ch) == "No take.\n"
    assert hooks.refusal(ch, "wear", other) == "Never." and hooks.refusal(ch, "give", other) == ""
    pack("@api.hook(api.hooks.refusal)\ndef no(ch, deed, target):\n    return 5\n", "c/three.py")
    assert hooks.refusal(ch, "wear", other) == "Never."
    assert "the answer must be of type str" in "".join(discord.drain())


def test_attack(no, two):
    ch, other = two
    mob = spawn_mob(CITYGUARD, ch.in_room)
    for victim in (mob, other):
        assert not (victim is mob and (fight.is_safe(ch, mob) or fight.is_safe_spell(ch, mob, False)))
    heard = no("attack")
    run(ch, "kill cityguard")
    assert said(ch) == "No attack.\n" and ch.fighting is None and ("attack", mob) in heard
    assert fight.is_safe_spell(ch, mob, True) and said(ch) == ""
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
    from rom24 import handler_magic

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


@pytest.mark.parametrize(
    "deed, command",
    [
        ("follow", "follow asktwo"), ("give", "give sword asktwo"), ("give coins", "give 5 gold asktwo"),
        ("drop coins", "drop 5 gold"), ("take", "get bag"), ("wear", "wield sword"), ("sacrifice", "sacrifice bag"),
        ("group", "group asktwo"), ("rescue", "rescue asktwo"),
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
    assert (deed, {"drop coins": None, "take": bag, "wear": sword, "sacrifice": bag}.get(deed, other)) in heard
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


def test_enter(no, two):
    ch, _other = two
    heard = no("enter")
    room = _room(merc.ROOM_VNUM_TEMPLE)
    assert not ch.can_see_room(room) and ("enter", room) in heard


def test_marks_are_put_together(pack, two, monkeypatch):
    ch, other = two
    playing = SimpleNamespace(is_connected=lambda state: state == nanny.con_playing, character=other, original=None, snoop_by=None)
    monkeypatch.setattr(merc, "descriptor_list", [playing])
    run(ch, "look")
    plain = said(ch)
    for number in "12":
        pack("@api.hook(api.hooks.marks)\ndef mark(ch):\n    return '(M%s) ' if ch.name == 'Asktwo' else None\n" % number, number + "/m.py")
    assert hooks.marks(ch) == "" and sorted(hooks.marks(other).split()) == ["(M1)", "(M2)"]
    run(ch, "look")
    assert said(ch) == plain.replace("Asktwo", hooks.marks(other) + "Asktwo")
    for command in ("who", "whois asktwo"):
        run(ch, command)
        assert hooks.marks(other) + "Asktwo" in said(ch), command


def test_a_death_is_stopped(pack, two):
    ch, _other = two
    told = pack("@api.hook(api.hooks.death_stopped)\ndef stop(victim, killer):\n    told.append((victim, killer))\n    return True\n")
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
    told = pack("@api.hook(api.hooks.may_reset)\ndef may(template):\n    told.append(template.vnum)\n    return False\n")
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
    assert handler_ch.answers_for(mob) is mob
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


