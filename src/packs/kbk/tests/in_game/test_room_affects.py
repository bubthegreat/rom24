"""KBK's affects of rooms: lib/room_affects_helpers.py, hooks/room_affects.py,
spells/room_affects_spells.py and the stubs
of other parts that waited for them."""

import pytest
from helpers import pin_bits, pin_range, run, spawn_item, spawn_mob

from rom24 import api, const, fight, handler_room, hooks, instance, merc, state_checks
from rom24.flags import ExitFlag

DIRS = ("north", "east", "south", "west", "up", "down")
CITYGUARD = 3060
EXPLOSIVE = 218  # KBK merc.h 1310 OBJ_VNUM_THIEF_PLANT_EXPLOSIVE


def raffects():
    return api.pack_module("kbk/lib/room_affects_helpers.py")


def kstate():
    return api.pack_module("kbk/lib/state.py")


def cast_at(sn, ch, target=None, level=50, kind=merc.TARGET_NONE):
    const.skill_table[sn].spell_fun(sn, level, ch, target, kind)


@pytest.fixture(autouse=True)
def bare_rooms(booted_world):
    """Every room's affects are gone after each test."""
    yield
    for room in handler_room.affected_rooms[:]:
        for paf in room.affected[:]:
            room.affect_remove(paf)
    assert handler_room.affected_rooms == []


def ways(room):
    """The open doors of the room to another room that leads back."""
    found = []
    for door in range(6):
        pexit = room.exit[door]
        if pexit is None or not pexit.to_room or pexit.exit_info & (ExitFlag.CLOSED | ExitFlag.ISDOOR):
            continue
        other = instance.rooms[pexit.to_room]
        back = other.exit[merc.rev_dir[door]]
        if other is not room and back is not None and back.to_room == room.instance_id:
            found.append((door, other))
    return found


def street():
    """A room with two ways out, and no flags that stop a walker."""
    return next(
        room
        for room in sorted(instance.rooms.values(), key=lambda room: room.vnum)
        if not room.room_flags
        and room.sector_type not in (merc.SECT_AIR, merc.SECT_WATER_NOSWIM)
        and len([1 for door, other in ways(room) if not other.room_flags and other.sector_type != merc.SECT_AIR]) >= 2
    )


def move_to(ch, room):
    ch.in_room.get(ch)
    room.put(ch)


@pytest.fixture
def unsafe(monkeypatch):
    """Players may harm players (stock's is_safe asks for clans)."""
    monkeypatch.setattr(fight, "is_safe", lambda ch, victim: False)


@pytest.fixture
def pc(players):
    """pc(name, **players'): a player who is no newbie, in a street."""

    def make(name, **more):
        ch = players(name, **more)
        ch.packs["kbk"].newbie = False
        move_to(ch, street())
        return ch

    return make


def walk_from(ch, room):
    """Put ch next door to room; give the way back into it."""
    door, other = next((door, other) for door, other in ways(room) if not other.room_flags)
    move_to(ch, other)
    return DIRS[merc.rev_dir[door]]


# --- the mechanism ------------------------------------------------------------------------


def test_room_affects_count_down_at_the_area_pulse(booted_world):
    """KBK update.c 2138-2153 and room_update 2195-2228."""
    assert hooks.room_affects_count_down("area") and not hooks.room_affects_count_down("tick")
    room = street()
    raf = raffects().new_affect("ice slick", 50, 1, bitvector=raffects().AFF_ROOM_ICE_SLICK, owner="Nobody")
    raffects().affect_to_room(room, raf)
    held = raffects().room_affect_find(room, "ice slick")
    assert held is not raf and raffects().owner_name(held) == "Nobody" and raffects().aftype(held) == 0
    assert raffects().room_affected(room, raffects().AFF_ROOM_ICE_SLICK)
    raffects().room_update()
    assert held.duration == 0 and raffects().room_affected(room, "ice slick")
    raffects().room_update()
    assert not room.affected and not room.affected_by and room not in handler_room.affected_rooms


def test_names_of_locations_and_bits():
    """KBK handler.c raffect_loc_name 4194, raffect_bit_name 4215."""
    names = raffects()
    assert names.raffect_loc_name(merc.APPLY_ROOM_MANA) == "mana rate" and names.raffect_loc_name(9) == "(unknown)"
    assert names.raffect_bit_name(names.AFF_ROOM_CURSE | names.AFF_ROOM_TRIPWIRE) == "curse tripwire"
    assert names.raffect_bit_name(names.AFF_ROOM_ICE_SLICK) == "none"


def test_an_owner_who_leaves_takes_them(pc):
    """KBK handler.c extract_char 2714-2724, by a quit or a death."""
    ch = pc("Raowner")
    room = ch.in_room
    raffects().affect_to_room(room, raffects().new_affect("snare", 50, 5, owner="Raowner"))
    raffects().affect_to_room(room, raffects().new_affect("hurricane", 50, 5, owner="Raother"))
    hooks.logged_out(ch)
    assert [paf.type for paf in room.affected] == ["hurricane"]
    raffects().affect_to_room(room, raffects().new_affect("snare", 50, 5, owner="Raowner"))
    hooks.character_dead(ch, ch)
    assert [paf.type for paf in room.affected] == ["hurricane"]


def test_raffects_and_rastrip(pc):
    """KBK act_wiz.c do_raffects 6472, do_rastrip 6448."""
    imm = pc("Raimm", level=60)
    room = imm.in_room
    assert (
        run(imm, "raffects") == "The room is affected by:\n"
        if room.affected
        else "The room is not affected by anything.\n"
    )
    raffects().affect_to_room(room, raffects().new_affect("ice slick", 50, 10, bitvector=raffects().AFF_ROOM_ICE_SLICK))
    raffects().affect_to_room(
        room,
        raffects().new_affect(
            "hallow cry", 40, 9, aftype=2, owner="Raimm", location=merc.APPLY_ROOM_MANA, modifier=-100
        ),
    )
    assert run(imm, "raffects") == (
        "The room is affected by:\n"
        "Power: 'hallow cry' modifies mana rate by -100 for 9 hours with aff-bits NULL, owner Raimm, level 40.\n"
        "Spell: 'ice slick' modifies none by 0 for 10 hours with aff-bits NULL, owner none, level 50.\n"
    )
    assert run(imm, "rastrip") == "All affects stripped from '%s'.\n" % room.name
    assert not room.affected and room.mana_rate == 100
    assert run(imm, "rastrip 99999999") == "No such room exists.\n"


# --- the spells ----------------------------------------------------------------------------------


def test_electric_storm(pc, said, monkeypatch):
    """KBK magic.c spell_electric_storm 2024-2074."""
    ch = pc("Rastorm", guild="channeler")
    ch.learned["electric storm"] = 50
    pin_range(monkeypatch, lambda a, b: b)  # 100: past what it knows
    cast_at("electric storm", ch)
    assert said(ch) == (
        "You call to the storm but it does not heed your summons.\n"
        "The storm heads your summons as a massive electric storm begins to brew overhead!\n"
    )
    raf = ch.in_room.affected[0]
    assert (raf.type, raf.level, raf.duration) == ("electric storm", 50, 5)
    assert raffects().room_affected(ch.in_room, raffects().AFF_ROOM_ELECTRIC_STORM) and ch.wait == merc.PULSE_TICK
    assert kstate().affect(ch.affected[0]).affect_list_msg == "unable to summon an electrical storm"
    cast_at("electric storm", ch)
    assert said(ch) == "Your unable to call upon the storm again so soon.\n"
    ch.affect_strip("electric storm")
    cast_at("electric storm", ch)
    assert said(ch) == "The storm already obeys your will here.\n"


def test_globe_of_darkness(pc, said):
    """KBK magic.c spell_globe_of_darkness 8646-8698; act_info.c 685, 1488."""
    ch, viewer = pc("Raglobe"), pc("Raviewer")
    move_to(viewer, ch.in_room)
    said(viewer)
    cast_at("globe of darkness", ch)
    assert said(ch) == "You utter a word of drow power and darkness enshrouds the room!\n"
    assert said(viewer) == "Raglobe utters a word of drow power and the room becomes as black as darkest night.\n"
    assert ch.in_room.affected[0].duration == 6 and ch.affected[0].duration == 24
    assert run(viewer, "look") == "It is pitch black ... \n"
    viewer.race = const.race_table["dark-elf"]
    assert run(viewer, "look").startswith(ch.in_room.name)
    cast_at("globe of darkness", ch)
    assert said(ch) == "You are not yet able to call upon your power of the darkness.\n"


def test_ice_slick(pc, said, monkeypatch):
    """KBK moremagic.c spell_ice_slick 575-621; act_move.c check_ice_slick 581; act_info.c 1547."""
    ch, walker = pc("Raice", guild="elementalist"), pc("Raslip")
    ch.learned["ice slick"] = 100
    pin_range(monkeypatch, lambda a, b: a)
    cast_at("ice slick", ch)
    assert said(ch) == "You freeze the ground around you!\n"
    room = ch.in_room
    assert room.affected[0].duration == 10 and raffects().room_affected(room, raffects().AFF_ROOM_ICE_SLICK)
    assert "\nThe ground here is covered in a sheet of ice.\n" in run(ch, "look")
    move_to(walker, room)
    pin_range(monkeypatch, lambda a, b: b if (a, b) == (80, 100) else 1)
    door, _ = ways(room)[0]
    assert "You slip on the ice and fall to the ground!\n" in run(walker, DIRS[door])
    assert walker.in_room is room
    said(ch)
    cast_at("ice slick", ch)
    assert said(ch) == "You cannot make another ice slick so soon.\n"


def test_wall_of_thorns(pc, said, monkeypatch):
    """KBK morecabal.c spell_wall_of_thorns 2497; act_move.c check_wall_thorns 609; fight.c 8748."""
    ch, walker = pc("Rathorn"), pc("Rathwalk")
    ch.learned["wall of thorns"] = 100
    room = ch.in_room
    cast_at("wall of thorns", ch)
    assert said(ch) == "There isn't enough foliage here to call a wall of thorns.\n"
    monkeypatch.setattr(room, "sector_type", merc.SECT_FOREST)
    pin_range(monkeypatch, lambda a, b: 50)
    cast_at("wall of thorns", ch)
    assert said(ch) == "Using the nearby foliage, you craft a makeshift wall of thorns here to attack intruders.\n"
    assert raffects().room_affected(room, raffects().AFF_ROOM_WALL_THORNS) and room.affected[0].duration == 10
    move_to(walker, room)
    door, _ = ways(room)[0]
    assert "A wall of thorns entraps you, shredding any unprotected skin!\n" in run(walker, DIRS[door])
    assert walker.in_room is room
    guard = spawn_mob(CITYGUARD, room)
    walker.fighting, guard.fighting = guard, walker
    walker.position = merc.POS_FIGHTING
    walker.wait = 0
    assert "A wall of thorns entraps you" in run(walker, "flee") and walker.in_room is room
    walker.fighting = guard.fighting = None
    guard.extract(True)


def test_create_vacume(pc, said, monkeypatch):
    """KBK moremagic.c spell_create_vacume 623-668."""
    ch = pc("Ravacume")
    pin_range(monkeypatch, lambda a, b: b)
    cast_at("create vacume", ch)
    assert said(ch) == (
        "You attempt to pull all the air out of the room but fail.\n"
        "You suck all the air out of this place and make a vacume!\n"
    )
    assert raffects().room_affected(ch.in_room, raffects().AFF_ROOM_VACUME) and ch.in_room.affected[0].duration == 4
    cast_at("create vacume", ch)
    assert said(ch) == "You cannot create another vacume yet.\n"


def test_hallow_cry(pc, said, monkeypatch):
    """KBK morecabal.c spell_hallow_cry 2665-2709: the room's mana rate less 100."""
    ch = pc("Rahallow")
    room = ch.in_room
    pin_range(monkeypatch, lambda a, b: 10)
    cast_at("hallow cry", ch, level=40)
    assert said(ch) == "You cry out with an ancestral war cry, hallowing the ground you stand upon!\n"
    assert room.mana_rate == 0 and room.affected[0].duration == 10 and ch.affected[0].duration == 12
    assert raffects().owner_name(room.affected[0]) == "Rahallow"
    cast_at("hallow cry", ch)
    assert said(ch) == "This ground is already halllowed.\n"
    room.affect_strip("hallow cry")
    assert room.mana_rate == 100


def test_blizzard(pc, said, unsafe, monkeypatch):
    """KBK tracerah.c spell_blizzard 2059, blizzard_update 2021."""
    ch, victim = pc("Rablizz", guild="elementalist"), pc("Rablvic")
    move_to(victim, ch.in_room)
    monkeypatch.setattr(state_checks, "IS_OUTSIDE", lambda who: False)
    cast_at("blizzard", ch)
    assert said(ch) == "You can't cast this spell outside.\n"
    monkeypatch.setattr(state_checks, "IS_OUTSIDE", lambda who: True)
    cast_at("blizzard", ch)
    assert said(ch) == "You intone a word of magic, and with that create a fierce blizzard!\n"
    raf = ch.in_room.affected[0]
    assert (raf.duration, raffects().owner_name(raf)) == (10, "Rablizz")
    assert kstate().affect(ch.affected[0]).aftype == kstate().AFT_INVIS
    said(victim)
    before = victim.hit
    pin_range(monkeypatch, lambda a, b: a)
    raffects().room_update()
    assert "extreme cold" in said(victim) and victim.hit < before and raf.duration == 9
    kstate().affect(raf).owner_name = "Nobody"
    raffects().room_update()
    assert not ch.in_room.affected


def test_hurricane(pc, said, monkeypatch):
    """KBK moremagic.c spell_hurricane 2876-3021; act_move.c 107-135; act_info.c 1550."""
    ch, victim, other = pc("Rahurr"), pc("Rahvic"), pc("Rahother")
    room = ch.in_room
    move_to(victim, room)
    move_to(other, room)
    door, beyond = ways(room)[0]
    pin_range(monkeypatch, lambda a, b: door if (a, b) == (0, 5) else a)
    cast_at("hurricane", ch, victim, kind=merc.TARGET_CHAR)
    assert said(ch).startswith("Focusing intently on the wind, you conjure a powerful hurricane!\n")
    assert other.in_room is beyond and "You are violently blown out of the room by the billowing winds!\n" in said(
        other
    )
    raf = room.affected[0]
    assert (raf.type, raf.level, raf.duration) == ("hurricane", 50, 3)
    assert "\nThe billowing winds of a hurricane rage in this room.\n" in run(ch, "look")
    other.wait = 0
    out = run(other, DIRS[merc.rev_dir[door]])
    assert out.startswith("A billowing wind knocks you down, preventing you from heading that way!\n")
    assert other.in_room is beyond and other.wait == 2 * merc.PULSE_VIOLENCE
    for one in (ch, victim):
        one.fighting, one.position, one.wait = None, merc.POS_STANDING, 0
    assert run(victim, DIRS[door]).startswith("A billowing wind knocks you down") and victim.in_room is room
    said(ch)
    cast_at("hurricane", ch, victim, kind=merc.TARGET_CHAR)
    assert said(ch) == "There is already a hurricane here.\n"


def test_randomizer(pc, said, monkeypatch):
    """KBK extra.c spell_randomizer 270-339; act_move.c 162-174."""
    ch = pc("Rarand")
    room = ch.in_room
    pin_bits(monkeypatch, lambda width: 0)
    cast_at("randomizer", ch)
    assert said(ch) == "Despite your efforts, the universe resisted chaos.\n" and not room.affected
    ch.affect_strip("randomizer")
    pin_bits(monkeypatch, lambda width: 1)
    cast_at("randomizer", ch)
    assert said(ch) == "The room was successfully randomized!\nYou feel very drained from the effort.\n"
    assert ch.hit == 800 and room.affected[0].duration == 3 and ch.affected[0].duration == 10
    assert raffects().room_affected(room, raffects().AFF_ROOM_RANDOMIZER)
    (typed, _), (sent, there) = ways(room)[:2]
    pin_range(monkeypatch, lambda a, b: sent if (a, b) == (0, 5) else a)
    run(ch, DIRS[typed])
    assert ch.in_room is there
    move_to(ch, room)
    ch.affect_strip("randomizer")
    said(ch)
    cast_at("randomizer", ch)
    assert said(ch) == "This room has already been randomized.\n"


# --- the skills and the walk --------------------------------------------------------------------


def test_snare(pc, said, unsafe, monkeypatch):
    """KBK extra.c do_snare 430-489; act_move.c 421-447, 530-531."""
    ranger, walker = pc("Rasnare", guild="ranger"), pc("Rasnwalk")
    ranger.learned["snare"] = 75
    room = ranger.in_room
    monkeypatch.setattr(room, "sector_type", merc.SECT_CITY)
    assert run(ranger, "snare") == "You cannot create a snare in this environment.\n"
    monkeypatch.setattr(room, "sector_type", merc.SECT_FOREST)
    assert run(ranger, "snare") == "You lay down vines and plants in a cunningly concealed snare to trap the unwary.\n"
    assert raffects().owner_name(room.affected[0]) == "Rasnare" and room.affected[0].duration == 24
    assert ranger.is_affected("snaretimer") and ranger.wait == 4 * merc.PULSE_VIOLENCE
    ranger.affect_strip("snaretimer")
    assert run(ranger, "snare") == "There is already a snare here.\n"
    way = walk_from(walker, room)
    run(walker, way)  # of one cabal with its maker (KBK's no cabal is one): it holds not
    assert walker.in_room is room and raffects().room_affected(room, "snare") and not walker.is_affected("snare")
    move_to(walker, instance.rooms[room.exit[merc.rev_dir[DIRS.index(way)]].to_room])
    kstate().char(walker).cabal = "outlaw"
    said(ranger)
    out = run(walker, way)
    assert "A tangled mass of vines descends upon you, entangling you and rendering you immobile!\n" in out
    assert walker.is_affected("snare") and not raffects().room_affected(room, "snare")
    assert said(ranger).endswith("You hear a loud cracking noise as Rasnwalk stumbles into your snares.\n")


def test_dragsnare(pc, said, monkeypatch):
    """KBK ranger.c do_dragsnare 140-191; act_move.c 449-469."""
    ranger, walker = pc("Radrag", guild="ranger"), pc("Radrwalk")
    room = ranger.in_room
    assert run(ranger, "dragsnare n") == "You must be in the wilds to set a dragging snare.\n"
    monkeypatch.setattr(room, "sector_type", merc.SECT_FOREST)
    assert run(ranger, "dragsnare") == "Invalid direction.\n"
    assert run(ranger, "dragsnare up") == "Invalid direction.\n"
    door, beyond = next((door, other) for door, other in ways(room) if door < 4)
    out = run(ranger, "dragsnare " + DIRS[door])
    assert out.startswith(
        "You carefully lay down a snare to catch the foot of the next passerby and step back to catch them.\n"
    )
    assert (
        ranger.in_room is beyond and ranger.is_affected("drag snare") and raffects().room_affected(room, "drag snare")
    )
    move_to(walker, beyond)
    said(ranger)
    out = run(walker, DIRS[merc.rev_dir[door]])
    assert "You feel a pull on your foot and suddenly you're somewhere else!\n" in out and walker.in_room is beyond
    assert said(ranger).endswith(
        "You feel someone step into your snare and give it a sharp pull!\n"
        "Radrwalk is dragged into the room on the end of your rope!\n"
    )
    assert not ranger.is_affected("drag snare") and walker.wait == merc.PULSE_VIOLENCE
    assert raffects().room_affected(room, "drag snare")  # KBK strips the room one came from


def test_alarm_on_a_walk(pc, said):
    """KBK act_move.c 552-564: a player sets off the alarm once; a mob never."""
    owner, walker = pc("Raalarm"), pc("Raalwalk")
    room = street()
    kstate().char(owner).alarm = room.vnum
    way = walk_from(walker, room)
    said(owner)
    run(walker, way)
    assert said(owner).endswith("Raalwalk has entered %s.\n" % room.name) and kstate().char(owner).alarm == 0
    run(walker, DIRS[merc.rev_dir[DIRS.index(way)]])
    run(walker, way)
    assert "has entered" not in said(owner)


def test_plant_explosive_bursts(pc, said, monkeypatch):
    """KBK update.c obj_update 1459-1506."""
    sys_update = api.pack_module("kbk/lib/sys_update.py")
    pc("Rathief")  # the bomb's owner: the blow is his
    carrier = pc("Racarry")
    bomb = spawn_item(EXPLOSIVE, carrier)
    bomb.level, bomb.owner, bomb.short_descr = 4, "Rathief", "a small package"
    pin_range(monkeypatch, lambda a, b: 20 if (a, b) == (1, 100) else a)
    before = carrier.hit
    sys_update._explodes(bomb, carrier)
    out = said(carrier)
    assert out.startswith("a small package suddenly ignites and explodes into a million fragments!\n")
    assert "Fragments of the explosive pierce deep into your flesh!\n" in out
    assert "Everything goes silent as the loud explosion consumes your hearing.\n" in out
    assert carrier.is_affected("critical strike") and carrier.is_affected("deafen") and carrier.hit < before
    carrier.packs["kbk"].newbie = True
    sys_update._explodes(bomb, carrier)
    assert said(carrier).endswith("The gods protect you from harm.\n")
    bomb.extract()


def test_tripwire(pc, said, monkeypatch):
    """KBK tracerah.c do_trip_wire 945-1052; handler.c char_to_room 1963, char_from_room 1803."""
    ch, walker = pc("Ratrip", guild="thief"), pc("Ratrwalk")
    monkeypatch.setitem(ch.guild.skills, "tripwire", (1, 1))
    ch.learned["tripwire"] = 100
    room = ch.in_room
    assert run(ch, "tripwire") == "Set a high tripwire or a low tripwire?\n"
    pin_range(monkeypatch, lambda a, b: 91)  # past 100 - 10
    assert run(ch, "tripwire low") == "You attempt to set up a tripwire, but botch the effort.\n"
    pin_range(monkeypatch, lambda a, b: 90)
    assert run(ch, "tripwire low") == "You carefully conceal a tripwire low in the room.\n"
    raf = room.affected[0]
    assert (raf.type, raf.level, raf.duration, raffects().owner_name(raf)) == ("tripwire", 75, 3, "Ratrip")
    assert ch.is_affected("tripwire") and ch.is_affected("wire delay")
    assert run(ch, "tripwire low") == "There is already a tripwire here.\n"
    way = walk_from(walker, room)
    run(walker, way)  # of one cabal with its maker (KBK's no cabal is one): no trip
    assert raffects().room_affected(room, "tripwire")
    move_to(walker, instance.rooms[room.exit[merc.rev_dir[DIRS.index(way)]].to_room])
    kstate().char(walker).cabal = "outlaw"
    said(ch)
    out = run(walker, way)
    assert "As you walk into the room, you stumble and fall over a concealed tripwire!\n" in out
    assert "Ratrwalk wanders into your tripwire!\n" in said(ch) and walker.wait == 2 * merc.PULSE_VIOLENCE
    assert not raffects().room_affected(room, "tripwire") and not ch.is_affected("tripwire")
    ch.affect_strip("wire delay")
    assert run(ch, "tripwire high") == "You carefully conceal a tripwire high in the room.\n"
    door, other = ways(room)[0]
    said(ch)
    move_to(ch, other)
    assert said(ch) == "You lost your trip wire.\n" and not room.affected and not ch.is_affected("tripwire")


def test_clearbrush_reads_the_room(pc, monkeypatch):
    """KBK ranger.c do_clearbrush 48: a room cleared once is too thin."""
    ch = pc("Rabrush")
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FOREST)
    raffects().affect_to_room(ch.in_room, raffects().new_affect("clear brush", 0, -1))
    assert run(ch, "clearbrush north") == "The brush here is too thin to clear.\n"
