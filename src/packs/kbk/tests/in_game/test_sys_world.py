"""KBK's internal rules of the world (hooks/sys_world.py, lib/sys_world.py,
and the delete of hooks/ghosts.py)."""

import os

import pytest
from helpers import _room, pin_bits, pin_range, run, spawn_item, spawn_mob

from rom24 import api, const, handler_game, handler_pc, hooks, instance, merc, settings
from rom24.flags import ActFlag, AffectFlag, ExitFlag, OffFlag, WearFlag

CITYGUARD = 3060
HOUR = 3600


def kbk(thing):
    return thing.packs["kbk"]


def lib():
    return api.pack_module("kbk/lib/sys_world.py")


def affect(ch, name, bit=0, duration=10):
    af = handler_game.AFFECT_DATA()
    af.where, af.type, af.level, af.duration = merc.TO_AFFECTS, name, ch.level, duration
    af.location, af.modifier, af.bitvector = merc.APPLY_NONE, 0, bit
    ch.affect_add(af)


def move_to(ch, room):
    ch.in_room.get(ch)
    room.put(ch)


def explores(room):
    return bool(room.in_area and kbk(room.in_area).explore)


def a_way(test=lambda room, to: True):
    """A room, an open way out of it (no door) and where it leads."""
    for room in sorted(instance.rooms.values(), key=lambda room: room.vnum):
        if room.room_flags:
            continue
        for door in range(6):
            pexit = room.exit[door]
            if pexit is None or not pexit.to_room or pexit.exit_info & (ExitFlag.ISDOOR | ExitFlag.CLOSED):
                continue
            to = instance.rooms[pexit.to_room]
            if not to.room_flags and to.sector_type == room.sector_type == merc.SECT_INSIDE and test(room, to):
                return room, door, to
    raise LookupError


@pytest.fixture
def walker(players):
    """A player who is no newbie, in a room with an open way out of it."""
    ch = players("Swwalker")
    kbk(ch).newbie = False
    room, door, to = a_way(lambda room, to: not explores(to))
    move_to(ch, room)
    return ch, door, to


# --- out of hiding (act_move.c un_*) --------------------------------------------------------


HIDDEN = ("invisibility", "mass invis", "duo dimension", "earthfade")


def hide_every_way(ch):
    affect(ch, "invisibility", AffectFlag.INVISIBLE)
    affect(ch, "mass invis", AffectFlag.INVISIBLE)
    affect(ch, "duo dimension")
    affect(ch, "earthfade")
    affect(ch, "sneak", AffectFlag.SNEAK)


@pytest.mark.parametrize("race", ["human", "svirfnebli"])
def test_an_attack_ends_every_way_of_hiding(players, said, race):
    """KBK fight.c damage_newer 1655-1663. The spells end too, not only
    their flags (un_invis strips gsn_invis, "invisibility", 2329; un_duo
    gsn_duo, "duo dimension", 2368). KBK's races 3, 4 and 5 (elf,
    svirfnebli, dark-elf) go on sneaking (un_sneak 2339)."""
    ch, victim = players("Swhidden", race=race), players("Swfound")
    kbk(ch).newbie = kbk(victim).newbie = False
    hide_every_way(ch)
    api.pack_module("kbk/lib/fight.py").damage(ch, victim, 5, merc.TYPE_HIT, merc.DAM_BASH)
    assert not any(ch.is_affected(sn) for sn in HIDDEN) and not ch.affected_by & AffectFlag.INVISIBLE
    assert bool(ch.is_affected("sneak")) is (race == "svirfnebli")
    text = said(ch)
    assert "You fade into existence.\n" in text and "You step back into three dimensions.\n" in text
    assert ("You trample around loudly again.\n" in text) is (race == "human")


def test_the_healer_sees_one_out_of_hiding(players):
    """KBK healer.c: do_visible after its spell (act_move.c 2378-2387)."""
    ch = players("Swhealed")
    healer = spawn_mob(CITYGUARD, ch.in_room)
    healer.act |= ActFlag.HEALER
    hide_every_way(ch)
    ch.gold = 100000
    run(ch, "heal refresh")
    healer.extract(True)
    assert not any(ch.is_affected(sn) for sn in HIDDEN) and not ch.is_affected("sneak")


@pytest.mark.parametrize("level, wait", [(merc.MAX_LEVEL, 0), (50, 10)])
def test_the_highest_trust_waits_for_nothing(players, level, wait):
    """KBK tracerah.c WAIT_STATE 618-628, which is a function of KBK's own:
    one of trust MAX_LEVEL does not wait (stock's macro has no such test)."""
    ch = players("Swwaiter", level=level)
    affect(ch, "earthfade")
    ch.do_visible("")  # un_earthfade: 8
    assert ch.wait == (8 if wait else 0)
    run(ch, "pray hello")  # 10
    assert ch.wait == wait
    ch.wait = 0
    run(ch, "pick north")  # stock's command: it asks the same rule (hooks.wait_pulses)
    assert ch.wait == (const.skill_table["pick lock"].beats if wait else 0)


# --- wear_obj: no level gate --------------------------------------------------------------


def test_one_may_wear_what_is_above_ones_level(players, said):
    """KBK act_obj.c wear_obj 1630: no level test (stock's 1379 has one)."""
    ch = players("Swwear", level=5)
    vnum = next(
        vnum
        for vnum, item in sorted(instance.item_templates.items())
        if item.wear_flags & WearFlag.BODY and item.level > 20 and item.item_type == merc.ITEM_ARMOR
    )
    item = spawn_item(vnum, ch)
    item.level = 40
    run(ch, "wear %s" % item.name.split()[0])
    assert item.equipped_to and "You must be level" not in said(ch)


# --- create_mobile: no comm flags --------------------------------------------------------------


def test_a_mob_starts_with_no_comm_flags(players):
    """KBK db.c create_mobile sets none (stock's 1562 sets no channels,
    shouts or tells)."""
    mob = spawn_mob(CITYGUARD, players("Swcomm").in_room)
    try:
        assert int(mob.comm) == 0
    finally:
        mob.extract(True)


# --- is_same_group ---------------------------------------------------------------------------


def test_a_charmie_of_a_follower_is_in_the_leaders_group(players):
    """KBK act_comm.c is_same_group 2448: a mob counts in its leader's
    leader's group."""
    leader, follower = players("Swleader"), players("Swfollow")
    mob = spawn_mob(CITYGUARD, leader.in_room)
    try:
        follower.leader = leader.instance_id
        mob.leader = follower.instance_id
        assert mob.is_same_group(leader) and leader.is_same_group(mob)
        assert not follower.is_same_group(players("Swother"))
    finally:
        mob.extract(True)


# --- die_follower ---------------------------------------------------------------------------


def test_a_charmie_fades_when_its_master_leaves(players, said):
    """KBK act_comm.c die_follower 2072-2083: a charmed mob of one who leaves
    the game fades away; one who only follows stops following."""
    master, friend, seer = players("Swmaster"), players("Swfriend"), players("Swseer")
    mob = spawn_mob(CITYGUARD, master.in_room)
    mob.master, mob.affected_by = master.instance_id, mob.affected_by | AffectFlag.CHARM
    friend.master = master.instance_id
    said(seer)
    run(master, "nofollow")
    assert mob.instance_id not in instance.characters
    assert "slowly fades away." in said(seer)
    assert friend.master is None and friend.instance_id in instance.characters


def test_a_pet_stays_at_a_death_and_fades_when_its_master_quits(players, said):
    """KBK handler.c extract_char 2661-2665: no pet is nuked. Pulled, KBK's
    die_follower: the charmed pet fades away."""
    master, seer = players("Swquit"), players("Swseen")
    pet = spawn_mob(CITYGUARD, master.in_room)
    pet.master, master.pet = master.instance_id, pet.instance_id
    pet.affected_by |= AffectFlag.CHARM
    hooks.followers_at_extract(master, False)
    assert pet.instance_id in instance.characters and pet.master == master.instance_id
    said(seer)
    hooks.followers_at_extract(master, True)
    assert pet.instance_id not in instance.characters and "slowly fades away." in said(seer)


# --- move_char -------------------------------------------------------------------------------


def test_a_closed_door_says_you_cannot_go(players, said):
    """KBK act_move.c 224-228: "You can't go that way." (stock: "The $d is
    closed.")."""
    ch = players("Swdoor")
    kbk(ch).newbie = False
    for room in sorted(instance.rooms.values(), key=lambda room: room.vnum):
        door = next(
            (d for d in range(6) if room.exit[d] and room.exit[d].to_room and room.exit[d].exit_info & ExitFlag.ISDOOR),
            None,
        )
        if door is not None:
            break
    pexit = room.exit[door]
    was = pexit.exit_info
    pexit.exit_info |= ExitFlag.CLOSED
    try:
        move_to(ch, room)
        said(ch)
        hooks.char_moves(ch, door, False)
        assert said(ch) == "You can't go that way.\n" and ch.in_room is room
    finally:
        pexit.exit_info = was


def test_a_newbie_may_not_go_where_one_explores(players, said):
    """KBK act_move.c 242-246."""
    ch = players("Swnewbie")
    room, door, to = a_way(lambda room, to: explores(to))
    move_to(ch, room)
    said(ch)
    hooks.char_moves(ch, door, False)
    assert said(ch) == "You are too young to go there.\n" and ch.in_room is room
    kbk(ch).newbie = False
    hooks.char_moves(ch, door, False)
    assert ch.in_room is to


def test_a_short_ghost_that_explores_is_a_ghost_no_more(players):
    """KBK act_move.c 248-249: a short ghost (ch->ghost) that walks into a
    room for exploration takes its form at once."""
    ch = players("Swghostexp")
    kbk(ch).newbie, kbk(ch).ghost_timer = False, 6
    room, door, to = a_way(lambda room, to: explores(to))
    move_to(ch, room)
    hooks.char_moves(ch, door, False)
    assert ch.in_room is to and kbk(ch).ghost_timer == 0


def test_a_short_ghost_passes_the_centurions(walker, said, monkeypatch):
    """KBK act_move.c 183: the centurions ask no toll of a short ghost."""
    ch, door, to = walker
    room = ch.in_room
    centurion = spawn_mob(CITYGUARD, room)
    monkeypatch.setattr(
        api.pack_module("kbk/lib/state.py"), "mob_vnum", lambda one: lib().MOB_VNUM_CENTURION if one is centurion else 0
    )
    try:
        kbk(ch).ghost_timer, kbk(ch).empire_prev = 4, 1
        said(ch)
        hooks.char_moves(ch, door, False)
        assert ch.in_room is to and "Centurion" not in said(ch)
        move_to(ch, room)
        kbk(ch).ghost_timer, kbk(ch).empire_prev = 0, 1
        hooks.char_moves(ch, door, False)
        assert ch.in_room is room and "An Imperial Centurion blocks the way." in said(ch)
    finally:
        centurion.extract(True)


def test_who_flies_is_seen_flying(walker, players, said):
    """KBK act_move.c 361 and 400: "$n flies $T." and "$n flies into the
    room."."""
    ch, door, to = walker
    here, there = players("Swhere"), players("Swthere")
    move_to(here, ch.in_room)
    move_to(there, to)
    affect(ch, "fly", AffectFlag.FLYING)
    said(here), said(there)
    hooks.char_moves(ch, door, False)
    assert "Swwalker flies %s." % merc.dir_name[door] in said(here)
    assert "Swwalker flies into the room." in said(there)


def test_who_sneaks_is_seen_by_an_immortal(walker, players, said):
    """KBK act_move.c 375 and 412: TO_IMMINROOM."""
    ch, door, _to = walker
    imm, mortal = players("Swimm", level=merc.MAX_LEVEL), players("Swmortal")
    move_to(imm, ch.in_room)
    move_to(mortal, ch.in_room)
    affect(ch, "sneak", AffectFlag.SNEAK)
    said(imm), said(mortal)
    hooks.char_moves(ch, door, False)
    assert "IMM: Swwalker sneaks %s." % merc.dir_name[door] in said(imm)
    assert "Swwalker" not in said(mortal)


def test_forest_blending_ends_with_a_step(walker, said):
    """KBK act_move.c 337 and un_forest_blend 3384."""
    ch, door, _to = walker
    affect(ch, "forest blending")
    said(ch)
    hooks.char_moves(ch, door, False)
    assert "You step into the open from the surrounding forest." in said(ch)
    assert not ch.is_affected("forest blending")


def test_an_alarm_tells_its_caster(walker, players, said):
    """KBK act_move.c 553-565."""
    ch, door, to = walker
    caster = players("Swcaster")
    kbk(caster).alarm = to.vnum
    said(caster)
    hooks.char_moves(ch, door, False)
    assert said(caster) == "Swwalker has entered %s.\n" % to.name
    assert kbk(caster).alarm == 0


def test_a_hobbled_step_costs_ten_times(walker):
    """KBK act_move.c 297-322: two inside rooms are 1 each, halved: 1, ten
    times for a hobble; the wait is 3."""
    ch, door, _to = walker
    affect(ch, "hobble")
    ch.move, ch.wait = 100, 0
    hooks.char_moves(ch, door, False)
    assert ch.move == 90 and ch.wait == 3


def test_under_water_one_holds_ones_breath(players, said):
    """KBK act_move.c 140-160."""
    ch = players("Swdiver")
    kbk(ch).newbie = False
    for room in sorted(instance.rooms.values(), key=lambda room: room.vnum):
        way = next(
            (
                d
                for d in range(6)
                if room.exit[d]
                and room.exit[d].to_room
                and not room.exit[d].exit_info & ExitFlag.CLOSED
                and instance.rooms[room.exit[d].to_room].sector_type == 12
                and room.sector_type != 12
            ),
            None,
        )
        if way is not None:
            break
    move_to(ch, room)
    affect(ch, "fly", AffectFlag.FLYING)  # the way in may be over water or air
    ch.move = 1000
    said(ch)
    hooks.char_moves(ch, way, False)
    assert "You take a deep breath and plunge below the water's surface." in said(ch)
    assert ch.is_affected("drowning")


def test_a_murderer_mob_falls_on_who_comes(walker, monkeypatch):
    """KBK act_move.c murder_entry_trigger 2755: a spam_murder mob attacks."""
    ch, door, to = walker
    mob = spawn_mob(CITYGUARD, to, level=60)
    mob.off_flags |= api.pack_module("kbk/lib/state.py").flag(OffFlag, "spam_murder")
    mob.act |= ActFlag.NOALIGN
    try:
        hooks.char_moves(ch, door, False)
        assert mob.fighting is ch or ch.fighting is mob
    finally:
        mob.fighting = ch.fighting = None
        mob.extract(True)


def test_bones_rise_in_the_boneyard(players, monkeypatch, said):
    """KBK act_move.c move_prog_bones 3011: one step in five (pinned), one
    skeleton (number_range(1, 4) pinned to 1), which says its line."""
    ch = players("Swbones")
    move_to(ch, _room(13868))
    pin_range(monkeypatch, lambda a, b: {(1, 100): 20, (0, 5): 2, (1, 4): 1}.get((a, b), a))
    pin_bits(monkeypatch, lambda width: 1)
    said(ch)
    lib().move_prog_bones(ch)
    text = said(ch)
    assert "The bones around you suddenly stir and rise up!" in text
    assert "Swbones, you shall pay for your desecration of our bones!" in text
    bones = [instance.characters[i] for i in ch.in_room.people if getattr(instance.characters[i], "vnum", 0) == 13725]
    assert len(bones) == 1
    for bone in bones:
        bone.fighting = None
        bone.extract(True)
    ch.fighting = None


def test_no_bones_rise_on_four_steps_of_five(players, monkeypatch, said):
    ch = players("Swbonesb")
    move_to(ch, _room(13868))
    pin_range(monkeypatch, lambda a, b: 21 if (a, b) == (1, 100) else a)
    said(ch)
    lib().move_prog_bones(ch)
    assert said(ch) == ""


def test_the_hydra_rises_once(players, said):
    """KBK act_move.c move_prog_hydra 3108."""
    ch = players("Swhydra")
    move_to(ch, _room(13874))
    for number in list(instance.instances_by_npc.get(13724, ())):
        instance.characters[number].extract(True)
    lib().move_prog_hydra(ch)
    hydras = list(instance.instances_by_npc.get(13724, ()))
    assert len(hydras) == 1 and instance.characters[hydras[0]].in_room is ch.in_room
    lib().move_prog_hydra(ch)
    assert len(instance.instances_by_npc.get(13724, ())) == 1
    instance.characters[hydras[0]].fighting = ch.fighting = None
    instance.characters[hydras[0]].extract(True)


def test_a_piranha_darts_on_the_river(players, monkeypatch, said):
    """KBK act_move.c EsiraenPiranhaCheck 3472: one step in ten (pinned)."""
    ch = players("Swfish")
    kbk(ch).newbie = False
    move_to(ch, _room(27505))
    pin_range(monkeypatch, lambda a, b: 10 if (a, b) == (1, 100) else a)
    said(ch)
    lib().piranha_check(ch)
    assert "A vicious piranha appears out of nowhere and darts towards you!" in said(ch)
    for number in list(ch.in_room.people):
        fish = instance.characters[number]
        if getattr(fish, "vnum", 0) == 27501:
            fish.fighting = None
            fish.extract(True)
    ch.fighting = None


# --- the looking glass ----------------------------------------------------------------------


def test_the_looking_glass_turns_words_around(players, monkeypatch):
    """KBK comm.c write_to_buffer 1512 and reverse_txt 3638: each word
    backward, the capitals in place; a colour code and a last word stay."""
    ch = players("Swglass")
    assert hooks.text_out(ch, "You see Bob.\n") == "You see Bob.\n"
    affect(ch, "confuse", api.pack_module("kbk/lib/state.py").flag(AffectFlag, "looking_glass"))
    assert hooks.text_out(ch, "You see Bob.\n") == "You see Bob.\n"  # not while one does not play
    monkeypatch.setattr(ch.desc, "is_connected", lambda state: True)
    assert hooks.text_out(ch, "You see Bob.\n") == "Uoy ees Bob.\n"
    assert hooks.text_out(ch, "{Rred{x don't-go end") == "{Rder{x og-t'nod end"


# --- delete ------------------------------------------------------------------------------------


def _deaths():
    path = os.path.join(settings.SYSTEM_DIR, "permanent_deaths.txt")
    if not os.path.exists(path):
        return ""
    with open(path) as fp:
        return fp.read()


def test_delete_after_15_hours_keeps_the_name(players, said):
    """KBK act_comm.c do_delete 45-99 and perm_death_log 2580."""
    ch = players("Swdelete")
    ch.played = 20 * HOUR
    kbk(ch).kills = [3, 1, 1, 1]
    ch.save(force=True)
    folder = handler_pc.pfile_dir(ch.name)
    run(ch, "delete")
    text = said(ch)
    assert "Type delete again to confirm this command." in text
    assert "ALERT: Deletion will render this name unusable." in text
    assert ch.wait == 3 * merc.PULSE_VIOLENCE
    before = _deaths()
    run(ch, "delete")
    assert ch.instance_id not in instance.characters and not os.path.exists(folder)
    assert os.path.isdir(os.path.join(settings.PLAYER_DIR, "dead", "Swdelete"))
    assert hooks.name_denied("swdelete")
    line = _deaths()[len(before) :]
    assert line.startswith("DELETED||[50 Human War]||Swdelete") and "||3||1||1||1||0||0||20||" in line


def test_a_short_life_deletes_freely(players, said):
    ch = players("Swshort")
    ch.played = 2 * HOUR
    ch.save(force=True)
    folder = handler_pc.pfile_dir(ch.name)
    run(ch, "delete")
    assert "ALERT" not in said(ch)
    run(ch, "delete x")
    assert said(ch) == "Delete status removed.\n"
    run(ch, "delete x")
    assert said(ch) == "Just type delete. No argument.\n"
    run(ch, "delete")
    before = _deaths()
    run(ch, "delete")
    assert not os.path.exists(folder) and not hooks.name_denied("Swshort")
    assert _deaths() == before


# --- area_update -----------------------------------------------------------------------------


def test_an_area_for_exploration_waits_for_its_players(players):
    """KBK db.c area_update 2207: an explore area resets only when empty, at
    15; another as stock's."""
    explore = next(area for area in instance.areas.values() if kbk(area).explore)
    other = next(area for area in instance.areas.values() if not kbk(area).explore)
    ch = players("Swexplore")
    room = next(room for room in instance.rooms.values() if room.in_area is explore)
    move_to(ch, room)
    try:
        explore.age, explore.empty = 40, False
        assert not hooks.area_due(explore)  # a player is there
        move_to(ch, _room(merc.ROOM_VNUM_SCHOOL))
        explore.age = 14
        assert not hooks.area_due(explore)
        explore.age = 15
        assert hooks.area_due(explore)
        other.age, other.empty = 31, True
        assert hooks.area_due(other)
    finally:
        explore.age = other.age = 0


def test_four_areas_reset_quickly():
    """KBK db.c area_update 2214-2223: the school's and those of rooms 9401,
    23100 and 26000."""
    for vnum in (merc.ROOM_VNUM_SCHOOL, 23100, 26000):  # 9401's area is not in the pack
        assert hooks.quick_reset(_room(vnum).in_area)
    assert not hooks.quick_reset(_room(3001).in_area)


# --- check_parse_name ------------------------------------------------------------------------


@pytest.mark.parametrize("name", ["Al", "Arc", "Rager", "Sylv", "Builder", "Zzz"])
def test_kbk_refuses_these_names(name):
    """KBK comm.c check_parse_name 2688-2695."""
    assert hooks.name_refused(name)


def test_kbk_takes_other_names():
    assert not hooks.name_refused("Bobbo")
