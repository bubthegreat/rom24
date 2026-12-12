"""Wave 3, Task 12: stock act_wiz.c audit, Part 1.

Part 1 covers wiznet(), find_location(), do_wiznet, and every command from
do_advance to do_mwhere. One test (or one parametrized case) per divergence
found. Each test states the stock behavior with its file and line, and
drives the real command through run() where it can.

Raw output keeps the port's colour escapes: "[[" prints as "[".
"""
import json
import os
import time

import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import (
    comm,
    flags,
    handler_game,
    handler_item,
    handler_pc,
    instance,
    merc,
    settings,
    world_classes,
)
from rom24.flags import AffectFlag, ExtraFlag, PlrFlag, WizFlag

ROOM = 3008  # The Defunct Reception: lit, not safe, one exit (down)
TEMPLE = 3001  # The Temple Of Mota: north leads to 3054
TEMPLE_NORTH = 3054
CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
VEST = merc.OBJ_VNUM_SCHOOL_VEST


def _gone(*things):
    for thing in things:
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            if thing.instance_id in instance.items:
                thing.extract()
        elif thing.instance_id in instance.characters:
            thing.extract(True)


def _made_since(before):
    """Every character registered after the `before` snapshot of ids."""
    return [instance.characters[i] for i in set(instance.characters) - before]


# --- do_wiznet (act_wiz.c 49-151) ------------------------------------------


def test_wiznet_status_lists_every_flag_that_is_set(discord, booted_world):
    """act_wiz.c do_wiznet 84-102: "status" walks the whole wiznet_table
    and adds the name of every flag that is set, then sends the heading and
    the line once. The port sent from inside the loop, after the first
    table entry, so only "on" could ever show."""
    imm = make_pc(name="Wizstatus", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        imm.wiznet |= WizFlag.ON
        imm.wiznet |= WizFlag.PREFIX
        imm.wiznet |= WizFlag.DEATHS
        assert run(imm, "wiznet status") == "Wiznet status:\non prefix deaths \n"
        imm.wiznet &= ~WizFlag.ON
        assert run(imm, "wiznet status") == "Wiznet status:\noff prefix deaths \n"
        assert discord.drain() == []
    finally:
        _gone(imm)


# --- do_guild (act_wiz.c 177-229) ------------------------------------------


def test_guild_none_makes_the_victim_clanless(discord, booted_world):
    """act_wiz.c do_guild 198-204: "none" sends both lines and sets
    victim->clan = 0, no clan. The port stores the clan table key, and set
    the number 0, which the clan setter ignores: the victim kept the clan."""
    imm = make_pc(name="Guildimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    victim = make_pc(name="Guildvictim", level=10, room_vnum=ROOM)
    try:
        victim.clan = "rom"
        assert run(imm, "guild guildvictim none") == "They are now clanless.\n"
        assert victim.captured[-1] == "You are now a member of no clan!\n"
        assert victim.clan.name == ""
        assert not victim.is_clan()
        assert discord.drain() == []
    finally:
        _gone(imm, victim)


def test_guild_sends_only_the_stock_lines(discord, booted_world):
    """act_wiz.c do_guild 212-228: the joiner's lines, then victim->clan =
    clan. The port also sent a stray "dbeug" to the immortal."""
    imm = make_pc(name="Guildimmtwo", level=merc.MAX_LEVEL, room_vnum=ROOM)
    victim = make_pc(name="Guildvictimtwo", level=10, room_vnum=ROOM)
    try:
        assert run(imm, "guild guildvictimtwo loner") == "They are now a loner.\n"
        assert victim.captured[-1] == "You are now a loner.\n"
        assert victim.clan.name == "loner"
        assert run(imm, "guild guildvictimtwo rom") == (
            "They are now a member of clan Rom.\n"
        )
        assert victim.clan.name == "rom"
        assert discord.drain() == []
    finally:
        _gone(imm, victim)


# --- do_bamfin, do_bamfout (act_wiz.c 436-494) ------------------------------


@pytest.mark.parametrize("command,field", [("poofin", "bamfin"), ("poofout", "bamfout")])
def test_poof_messages_smash_tildes(discord, booted_world, command, field):
    """act_wiz.c do_bamfin 442 and do_bamfout 472: smash_tilde(argument)
    before the name check and the copy, so every "~" becomes "-"."""
    imm = make_pc(name="Poofer", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        out = run(imm, "%s Poofer ~swirls~ in" % command)
        assert getattr(imm, field) == "Poofer -swirls- in"
        assert out.endswith(" is now Poofer -swirls- in\n")
        assert discord.drain() == []
    finally:
        _gone(imm)


# --- do_disconnect (act_wiz.c 542-596) --------------------------------------


class _NumberedDesc:
    def __init__(self, fileno):
        self.fileno = fileno
        self.character = None
        self.original = None
        self.snoop_by = None

    def is_connected(self, state):
        return False


def test_disconnect_takes_a_signed_descriptor_number(discord, booted_world, monkeypatch):
    """act_wiz.c do_disconnect 555-566: is_number(arg) allows a leading
    sign, and atoi("+42") is 42. The port used isdigit(), so "+42" fell
    through to get_char_world and "They aren't here."."""
    closed = []
    monkeypatch.setattr(comm, "close_socket", lambda d: closed.append(d))
    imm = make_pc(name="Signeddisc", level=merc.MAX_LEVEL, room_vnum=ROOM)
    target = _NumberedDesc(42)
    monkeypatch.setattr(merc, "descriptor_list", [target])
    try:
        assert run(imm, "disconnect +42") == "Ok.\n"
        assert closed == [target]
        assert discord.drain() == []
    finally:
        _gone(imm)


# --- find_location (act_wiz.c 761-776) --------------------------------------


def test_goto_takes_a_signed_room_number(discord, booted_world):
    """act_wiz.c find_location 766-767: is_number(arg) allows a sign, then
    get_room_index(atoi(arg)). So "goto +3001" goes to room 3001."""
    imm = make_pc(name="Signedgoto", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        out = run(imm, "goto +%d" % TEMPLE)
        assert imm.in_room.vnum == TEMPLE, out
        assert run(imm, "goto -1") == "No such location.\n"
        assert discord.drain() == []
    finally:
        _gone(imm)


def test_goto_an_object_someone_carries_is_no_location(discord, booted_world):
    """act_wiz.c find_location 772-773: return obj->in_room. A carried
    object has no in_room (NULL), so it is "No such location.". The port
    walked up to the carrier's room."""
    imm = make_pc(name="Carrygoto", level=merc.MAX_LEVEL, room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(TEMPLE))
    item = spawn_item(SWORD, mob)
    item.name = "zzcarriedthing"
    floor = None
    try:
        assert run(imm, "goto zzcarriedthing") == "No such location.\n"
        assert imm.in_room.vnum == ROOM
        floor = spawn_item(VEST, _room(TEMPLE))
        floor.name = "zzfloorthing"
        run(imm, "goto zzfloorthing")
        assert imm.in_room.vnum == TEMPLE
        assert discord.drain() == []
    finally:
        _gone(imm, mob, floor)


# --- do_at (act_wiz.c 863-914) ----------------------------------------------


def test_at_returns_from_wherever_the_command_left_you(discord, booted_world):
    """act_wiz.c do_at 902-911: after interpret, char_from_room(ch) takes ch
    out of the room it is in NOW, then char_to_room(ch, original). "at 3001
    north" walks ch out of 3001, and the port took ch out of 3001 anyway:
    KeyError. Stock puts ch back in the first room."""
    imm = make_pc(name="Atwalker", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        run(imm, "at %d north" % TEMPLE)
        assert imm.in_room.vnum == ROOM
        assert imm.instance_id not in _room(TEMPLE_NORTH).people
        assert imm.instance_id not in _room(TEMPLE).people
        assert discord.drain() == []
    finally:
        _gone(imm)


# --- do_clone (act_wiz.c 2312-2427; obj_check 2281-2291; db.c clone_object) ----


def _restrung(item):
    item.name = "zzclonething sword"
    item.short_descr = "a restrung blade"
    item.description = "A restrung blade lies here."
    item.value = [0, 9, 9, 3, 0]
    item.level = 7
    item.cost = 3
    item.weight = 11
    item.timer = 5
    item.condition = 50
    item.material = "glass"
    item.extra_flags |= ExtraFlag.GLOW
    item.enchanted = True
    item.affected = []
    item.affect_add(
        handler_game.AFFECT_DATA(
            where=merc.TO_OBJECT, type="bless", level=7, duration=3,
            location=merc.APPLY_HITROLL, modifier=2, bitvector=0,
        )
    )
    item.extra_descr = [
        world_classes.ExtraDescrData(keyword="zzrune", description="A rune.\n")
    ]
    return item


def _fields(item):
    return (
        item.name, item.short_descr, item.description, item.item_type,
        list(item.value), item.level, item.cost, item.weight, item.timer,
        item.condition, item.material, bool(item.extra_flags & ExtraFlag.GLOW), item.enchanted,
        [(a.where, a.type, a.level, a.duration, a.location, a.modifier)
         for a in item.affected],
        [(e.keyword, e.description) for e in item.extra_descr],
    )


def test_clone_object_copies_the_parent_and_leaves_no_orphan(discord, booted_world):
    """db.c clone_object 1969-2011 fills `clone` in place: name, short and
    long text, type, flags, weight, cost, level, condition, material,
    timer, the five values, enchanted, the affects and the extra
    descriptions. The port built a new Items(parent), returned it, and every
    caller threw it away: the clone kept the template's values, and the
    thrown-away copy stayed registered as an orphan item."""
    imm = make_pc(name="Cloneobj", level=merc.MAX_LEVEL, room_vnum=ROOM)
    parent = _restrung(spawn_item(SWORD, imm))
    before = set(instance.items)
    try:
        assert run(imm, "clone object zzclonething") == "You clone a restrung blade.\n"
        new = set(instance.items) - before
        assert len(new) == 1
        clone = instance.items[new.pop()]
        assert clone.instance_id == imm.inventory[0]
        assert _fields(clone) == _fields(parent)
        assert clone.affected[0] is not parent.affected[0]
        assert clone.extra_descr[0] is not parent.extra_descr[0]
        assert discord.drain() == []
    finally:
        _gone(imm)


def test_clone_object_reverses_the_affects_and_extra_descriptions(discord, booted_world):
    """db.c clone_object 1998-2010: affect_to_obj puts each of the parent's
    affects at the head of the clone's list, and each extra description
    goes at the head too, so the clone holds both lists reversed. The
    port matches (Items.affect_add prepends; clone_item reverses the
    parent's own descriptions); this pins it with two of each. The parent
    keeps its index's copy at the tail, as every object made from an index
    does: a list with no such copy cannot be split, and clone_item copies
    it in its own order (wave 4 Task 5 fix round 3)."""
    imm = make_pc(name="Cloneorder", level=merc.MAX_LEVEL, room_vnum=ROOM)
    parent = _restrung(spawn_item(SWORD, imm))
    parent.affect_add(
        handler_game.AFFECT_DATA(
            where=merc.TO_OBJECT, type="curse", level=7, duration=4,
            location=merc.APPLY_DAMROLL, modifier=1, bitvector=0,
        )
    )
    parent.extra_descr.append(world_classes.ExtraDescrData(keyword="zzmark", description="A mark.\n"))
    index_eds = instance.item_templates[SWORD].extra_descr
    assert [e.keyword for e in index_eds] == ["sword"]
    parent.extra_descr += [
        world_classes.ExtraDescrData(keyword=e.keyword, description=e.description) for e in index_eds
    ]
    before = set(instance.items)
    try:
        run(imm, "clone object zzclonething")
        (clone_id,) = set(instance.items) - before
        clone = instance.items[clone_id]
        assert [a.type for a in parent.affected] == ["curse", "bless"]
        assert [a.type for a in clone.affected] == ["bless", "curse"]
        assert [e.keyword for e in clone.extra_descr] == ["zzmark", "zzrune", "sword"]
        assert discord.drain() == []
    finally:
        _gone(imm)


def test_clone_object_copies_the_contents_through_clone_object(discord, booted_world):
    """act_wiz.c recursive_clone 2294-2309: each content object passes
    obj_check, is made from its index, clone_object fills it, and it goes
    into the new container."""
    imm = make_pc(name="Clonebag", level=merc.MAX_LEVEL, room_vnum=ROOM)
    bag = spawn_item(3032, imm)
    bag.name = "zzclonebag bag"
    inner = _restrung(spawn_item(SWORD, bag))
    try:
        run(imm, "clone object zzclonebag")
        clone = instance.items[imm.inventory[0]]
        assert clone is not bag and clone.vnum == bag.vnum
        assert len(clone.inventory) == 1
        assert _fields(instance.items[clone.inventory[0]]) == _fields(inner)
        assert discord.drain() == []
    finally:
        _gone(imm)


@pytest.mark.parametrize(
    "trust,level,cost,allowed",
    [
        (merc.L4, 50, 50000, True),  # GOD (56) clones anything
        (merc.L5, 20, 1000, True),  # IMMORTAL (55): level <= 20, cost <= 1000
        (merc.L5, 21, 1000, False),
        (merc.L5, 20, 1001, False),
    ],
)
def test_clone_object_power_follows_stock_obj_check(discord, booted_world, trust, level, cost, allowed):
    """act_wiz.c obj_check 2281-2291: GOD (56) clones any object, IMMORTAL
    (55) level <= 20 and cost <= 1000, DEMI (54) 10 and 500, ANGEL (53) 5
    and 250, AVATAR (52) level 0 and cost <= 100. clone is an L5 (55)
    command. The port asked for 60, 55, 53, 52 and 51, so a level 56-59
    immortal was held to the IMMORTAL limits."""
    imm = make_pc(name="Clonepower", level=trust, room_vnum=ROOM)
    item = spawn_item(SWORD, imm)
    item.name = "zzpowerthing"
    item.level, item.cost = level, cost
    try:
        out = run(imm, "clone object zzpowerthing")
        if allowed:
            assert out.startswith("You clone "), out
        else:
            assert out == "Your powers are not great enough for such a task.\n"
        assert handler_item.item_check(imm, item) is allowed
        assert discord.drain() == []
    finally:
        _gone(imm)


def test_obj_check_levels_match_stock(discord, booted_world):
    """act_wiz.c obj_check 2281-2291, every trust band at its edge."""
    imm = make_pc(name="Objcheck", level=merc.MAX_LEVEL, room_vnum=ROOM)
    item = spawn_item(SWORD, imm)
    cases = [
        (56, 60, 99999, True), (55, 20, 1000, True), (55, 21, 0, False),
        (54, 10, 500, True), (54, 11, 0, False), (54, 0, 501, False),
        (53, 5, 250, True), (53, 6, 0, False), (53, 0, 251, False),
        (52, 0, 100, True), (52, 1, 0, False), (52, 0, 101, False),
        (51, 0, 0, False),
    ]
    try:
        for trust, level, cost, allowed in cases:
            imm.trust = trust
            item.level, item.cost = level, cost
            assert handler_item.item_check(imm, item) is allowed, (trust, level, cost)
        assert discord.drain() == []
    finally:
        _gone(imm)


def test_clone_mobile_copies_its_objects_through_clone_object(discord, booted_world):
    """act_wiz.c do_clone 2409-2419: each carried object that passes
    obj_check is made from its index and filled by clone_object, and keeps
    its wear location."""
    imm = make_pc(name="Clonemob", level=merc.MAX_LEVEL, room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.name = "zzclonemob"
    sword = _restrung(spawn_item(SWORD, mob))
    mob.equip(sword, to_loc="main_hand")
    before = set(instance.characters)
    try:
        assert run(imm, "clone mobile zzclonemob") == "You clone the cityguard.\n"
        (clone_id,) = set(instance.characters) - before
        clone = instance.characters[clone_id]
        worn = instance.items[clone.equipped["main_hand"]]
        assert worn.instance_id != sword.instance_id
        assert _fields(worn) == _fields(sword)
        assert discord.drain() == []
    finally:
        _gone(imm, mob, *_made_since(before))


# --- do_mload (act_wiz.c 2461-2489) ------------------------------------------


def test_mload_reads_a_signed_vnum(discord, booted_world):
    """act_wiz.c do_mload 2470-2476: is_number(arg) allows a sign. "-1" is
    a number, and get_mob_index(-1) finds nothing: "No mob has that vnum.".
    "+3068" loads mob 3068. The port's isdigit() gave the syntax line for
    both."""
    imm = make_pc(name="Signedmload", level=merc.MAX_LEVEL, room_vnum=ROOM)
    before = set(instance.characters)
    try:
        assert run(imm, "mload -1") == "No mob has that vnum.\n"
        assert run(imm, "load mob +%d" % CITYGUARD) == "Ok.\n"
        (mob_id,) = set(instance.characters) - before
        assert instance.characters[mob_id].vnum == CITYGUARD
        assert discord.drain() == []
    finally:
        _gone(imm, *_made_since(before))


# --- do_advance (act_wiz.c 2623-2710) ----------------------------------------


def test_advance_reads_a_signed_level(discord, booted_world):
    """act_wiz.c do_advance 2635 and 2653: is_number(arg2) allows a sign,
    then atoi. "-1" reaches the range check, "Level must be 1 to 60.";
    "+5" raises to 5. The port's isdigit() gave the syntax line."""
    imm = make_pc(name="Advancer", level=merc.MAX_LEVEL, room_vnum=ROOM)
    victim = make_pc(name="Advancee", level=1, room_vnum=ROOM)
    try:
        assert run(imm, "advance advancee -1") == "Level must be 1 to 60.\n"
        assert run(imm, "advance advancee +5") == "Raising a player's level!\n"
        assert victim.level == 5
        assert discord.drain() == []
    finally:
        _gone(imm, victim)


def test_advance_always_saves_the_victim(discord, booted_world):
    """act_wiz.c do_advance 2708: save_char_obj(victim), every time. The
    port's Pc.save skips a save within SAVE_LIMITER of the last one, so a
    level set right after a save was not written."""
    imm = make_pc(name="Advancesaver", level=merc.MAX_LEVEL, room_vnum=ROOM)
    victim = make_pc(name="Advancesaved", level=1, room_vnum=ROOM)
    try:
        victim.save(force=True)
        victim._last_saved = time.time()
        run(imm, "advance advancesaved 7")
        path = os.path.join(handler_pc.pfile_dir(victim.name), "player.json")
        with open(path) as f:
            assert next(iter(json.load(f).values()))["level"] == 7
        assert discord.drain() == []
    finally:
        _gone(imm, victim)


# --- do_log (act_wiz.c 2898-2953) --------------------------------------------


def test_log_all_turns_on_the_flag_interpret_reads(discord, booted_world, monkeypatch):
    """act_wiz.c do_log 2911-2923: "log all" flips fLogAll, the flag
    interpret (interp.c 437-445) reads to log every command. The port
    flipped a module variable in do_log.py; interpret reads
    settings.LOGALL, so "log all" changed nothing."""
    monkeypatch.setattr(settings, "LOGALL", False)
    imm = make_pc(name="Logger", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        assert run(imm, "log all") == "Log ALL on.\n"
        assert settings.LOGALL is True
        assert run(imm, "log all") == "Log ALL off.\n"
        assert settings.LOGALL is False
        assert discord.drain() == []
    finally:
        _gone(imm)


# --- do_mfind (act_wiz.c 1765-1812) ------------------------------------------


def test_mfind_walks_the_vnums_in_order(discord, booted_world):
    """act_wiz.c do_mfind 1793-1806: `for (vnum = 0; ...; vnum++)`, so the
    matches print in vnum order. The port walked the template dict in area
    load order: "mfind grocer" printed 1119, 3002, 915."""
    imm = make_pc(name="Mfinder", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        expected = "".join(
            "[[%5d]] %s\n" % (vnum, instance.npc_templates[vnum].short_descr)
            for vnum in (915, 1119, 3002)
        )
        assert run(imm, "mfind grocer") == expected
        assert discord.drain() == []
    finally:
        _gone(imm)


def test_mfind_matches_the_whole_argument(discord, booted_world):
    """act_wiz.c do_mfind 1798: is_name(argument, player_name) with the
    whole argument, so every word must match. The port matched only the
    first word."""
    imm = make_pc(name="Mfindtwo", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        out = run(imm, "mfind cityguard oldstyle")
        vnums = [int(line[2:7]) for line in out.splitlines()]
        assert 3068 not in vnums
        assert 600 in vnums
        assert run(imm, "mfind cityguard zzznothing") == "No mobiles by that name.\n"
        assert discord.drain() == []
    finally:
        _gone(imm)


# --- do_mstat (act_wiz.c 1524-1722) ------------------------------------------


def _line(out, start):
    return next(line for line in out.split("\n") if line.startswith(start))


def test_mstat_finds_the_victim_by_the_whole_argument(discord, booted_world):
    """act_wiz.c do_mstat 1539: get_char_world(ch, argument), the whole
    argument. "mstat <name> nosuch" needs a character named both."""
    imm = make_pc(name="Mstatwhole", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        assert run(imm, "mstat mstatwhole zzznosuch") == "They aren't here.\n"
        assert run(imm, "mstat mstatwhole").startswith("Name: Mstatwhole\n")
        assert discord.drain() == []
    finally:
        _gone(imm)


def test_mstat_uses_the_stock_sex_names(discord, booted_world):
    """act_wiz.c do_mstat 1549-1556 prints sex_table[victim->sex].name;
    tables.c 64-71: none, male, female, either. The port's sex table names
    sex 0 "either"."""
    imm = make_pc(name="Mstatsex", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        for sex, name in ((0, "none"), (1, "male"), (2, "female")):
            imm.sex = sex
            assert "  Sex: %s  " % name in run(imm, "mstat mstatsex")
        assert discord.drain() == []
    finally:
        _gone(imm)


def test_mstat_practices_depend_on_the_viewer(discord, booted_world):
    """act_wiz.c do_mstat 1580-1584: `IS_NPC(ch) ? 0 : victim->practice`. The
    viewer (ch) decides, not the victim. The port tested the victim, so a
    mob viewer saw a player's practices, and a mob's own count never
    showed."""
    imm = make_pc(name="Mstatprac", level=merc.MAX_LEVEL, room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.trust = merc.MAX_LEVEL
    mob.captured = []
    mob.send = lambda text: mob.captured.append(text)
    try:
        imm.practice = 7
        mob.practice = 4
        assert _line(run(imm, "mstat mstatprac"), "Hp:").endswith("Practices: 7")
        assert _line(run(imm, "mstat cityguard"), "Hp:").endswith("Practices: 4")
        mob.interpret("mstat mstatprac")
        assert _line("".join(mob.captured), "Hp:").endswith("Practices: 0")
        assert discord.drain() == []
    finally:
        _gone(imm, mob)


def test_mstat_names_a_packs_flag(booted_world, monkeypatch):
    monkeypatch.setattr(flags, "_names", {family: dict(known) for family, known in flags._names.items()})
    imm = make_pc(name="Mstatpack", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        imm.affected_by |= flags.flag(AffectFlag, "camouflage", 1 << 30) | AffectFlag.HASTE
        assert "Affected by haste camouflage\n" in run(imm, "mstat mstatpack")
    finally:
        _gone(imm)


def test_mstat_flag_lines_use_the_stock_bit_names(discord, booted_world):
    """act_wiz.c do_mstat 1645-1686: act_bit_name, comm_bit_name,
    off_bit_name, imm_bit_name, form_bit_name, part_bit_name and
    affect_bit_name (handler.c). A player's bits are not
    named from the mob flag table ("cleric" for "no_summon")."""
    imm = make_pc(name="Mstatflags", level=merc.MAX_LEVEL, room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    try:
        imm.act |= PlrFlag.HOLYLIGHT
        out = run(imm, "mstat mstatflags")
        assert "Act: %s\n" % flags.text(imm.act) in out
        assert "player" in _line(out, "Act:") and "cleric" not in _line(out, "Act:")
        assert "Comm: %s\n" % flags.text(imm.comm) in out
        out = run(imm, "mstat cityguard")
        assert "Act: %s\n" % flags.text(mob.act) in out
        assert "Comm: %s\n" % flags.text(mob.comm) in out
        assert "Offense: %s\n" % flags.text(mob.off_flags) in out
        assert "Resist: %s\n" % flags.text(mob.res_flags) in out
        assert "Form: %s\nParts: %s\n" % (
            flags.text(mob.form), flags.text(mob.parts)
        ) in out
        mob.affected_by |= AffectFlag.SANCTUARY
        assert "Affected by sanctuary\n" in run(imm, "mstat cityguard")
        assert discord.drain() == []
    finally:
        _gone(imm, mob)


def test_mstat_long_description_and_special_lines(discord, booted_world):
    """act_wiz.c do_mstat 1695-1704: the long description is printed as it
    is (in a stock area it ends in a newline), then "Mobile has special
    procedure %s.". The JSON areas drop that newline (backlog item 8), so
    the port ran the two lines together, and it said "Npc has"."""
    imm = make_pc(name="Mstatlong", level=merc.MAX_LEVEL, room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    try:
        out = run(imm, "mstat cityguard")
        assert (
            "Long  description: %s\nMobile has special procedure spec_guard.\n"
            % mob.long_descr.rstrip("\n")
        ) in out
        assert discord.drain() == []
    finally:
        _gone(imm, mob)


# --- do_mwhere (act_wiz.c 1927-1993) -----------------------------------------


def test_mwhere_lists_the_newest_character_first(discord, booted_world):
    """act_wiz.c do_mwhere 1969: the walk is over char_list, newest first.
    The port walked instance.characters oldest first."""
    imm = make_pc(name="Mwherer", level=merc.MAX_LEVEL, room_vnum=ROOM)
    older = spawn_mob(CITYGUARD, _room(ROOM))
    older.name = "zzmwherething"
    older.short_descr = "the older one"
    newer = spawn_mob(CITYGUARD, _room(TEMPLE))
    newer.name = "zzmwherething"
    newer.short_descr = "the newer one"
    try:
        out = run(imm, "mwhere zzmwherething")
        assert out.index("the newer one") < out.index("the older one"), out
        assert discord.drain() == []
    finally:
        _gone(imm, older, newer)


# --- do_mset (act_wiz.c 3324-3698) -------------------------------------------


@pytest.fixture
def mset_pair(booted_world):
    imm = make_pc(name="Msetimm", level=merc.MAX_LEVEL, room_vnum=ROOM)
    victim = make_pc(name="Msetvictim", level=10, room_vnum=ROOM)
    yield imm, victim
    _gone(imm, victim)


def test_mset_reads_a_signed_value(discord, mset_pair):
    """act_wiz.c do_mset 3361: `value = is_number(arg3) ? atoi(arg3) : -1`.
    is_number allows a sign, so "align -500" sets -500. The port's
    isdigit() turned "-500" into -1."""
    imm, victim = mset_pair
    assert run(imm, "mset msetvictim align -500") == ""
    assert victim.alignment == -500
    run(imm, "mset msetvictim hp -5")
    assert victim.max_hit == -5 and victim.perm_hit == -5
    assert discord.drain() == []


def test_mset_value_is_the_rest_of_the_line(discord, mset_pair):
    """act_wiz.c do_mset 3334-3336: arg3 is the rest of the line
    (strcpy(arg3, argument)), not one more word. "gold 5 6" is not a
    number, so the value is -1."""
    imm, victim = mset_pair
    victim.gold = 100
    assert run(imm, "mset msetvictim gold 5 6") == ""
    assert victim.gold == -1
    assert discord.drain() == []


def test_mset_smashes_tildes_first(discord, mset_pair):
    """act_wiz.c do_mset 3333: smash_tilde(argument) runs before the value
    is read, so "~5" is "-5", a number. The port had no smash_tilde, and
    "~5" was not a number (-1)."""
    imm, victim = mset_pair
    assert run(imm, "mset msetvictim gold ~5") == ""
    assert victim.gold == -5
    assert discord.drain() == []


@pytest.mark.parametrize(
    "field,value,check",
    [
        ("str", "18", lambda v: v.perm_stat[merc.STAT_STR] == 18),
        ("int", "17", lambda v: v.perm_stat[merc.STAT_INT] == 17),
        # The port never had a "Wis set to" line; kept to cover the field.
        pytest.param(
            "wis", "14", lambda v: v.perm_stat[merc.STAT_WIS] == 14, id="wis-was-already-silent"
        ),
        ("dex", "16", lambda v: v.perm_stat[merc.STAT_DEX] == 16),
        ("con", "15", lambda v: v.perm_stat[merc.STAT_CON] == 15),
        ("sex", "2", lambda v: v.sex == 2 and v.true_sex == 2),
        ("class", "mage", lambda v: v.guild.name == "mage"),
        ("gold", "77", lambda v: v.gold == 77),
        ("silver", "78", lambda v: v.silver == 78),
        ("hp", "500", lambda v: v.max_hit == 500 and v.perm_hit == 500),
        ("mana", "501", lambda v: v.max_mana == 501 and v.perm_mana == 501),
        ("move", "502", lambda v: v.max_move == 502 and v.perm_move == 502),
        ("practice", "12", lambda v: v.practice == 12),
        ("train", "13", lambda v: v.train == 13),
        ("align", "350", lambda v: v.alignment == 350),
        ("thirst", "40", lambda v: v.condition[merc.COND_THIRST] == 40),
        ("drunk", "41", lambda v: v.condition[merc.COND_DRUNK] == 41),
        ("full", "42", lambda v: v.condition[merc.COND_FULL] == 42),
        ("hunger", "43", lambda v: v.condition[merc.COND_HUNGER] == 43),
        ("race", "elf", lambda v: v.race.name == "elf"),
    ],
)
def test_mset_sets_without_a_message(discord, mset_pair, field, value, check):
    """act_wiz.c do_mset 3366-3693: a field that is set returns with no
    message. The port added "Str set to 18." and the like."""
    imm, victim = mset_pair
    assert run(imm, "mset msetvictim %s %s" % (field, value)) == ""
    assert check(victim)
    assert discord.drain() == []


def test_mset_level_on_a_mob_sets_without_a_message(discord, mset_pair):
    """act_wiz.c do_mset 3492-3505: "level" works only on an NPC, and a
    value in range is set with no message. The port added "Level set to
    20."."""
    imm, victim = mset_pair
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.name = "zzmsetmob"
    try:
        assert run(imm, "mset zzmsetmob level 20") == ""
        assert mob.level == 20
        assert run(imm, "mset msetvictim level 20") == "Not on PC's.\n"
        assert run(imm, "mset zzmsetmob level 61") == "Level range is 0 to 60.\n"
        assert mob.level == 20
        assert discord.drain() == []
    finally:
        _gone(mob)


def test_mset_class_lists_the_classes_in_one_line(discord, mset_pair):
    """act_wiz.c do_mset 3468-3478: "Possible classes are: " and the class
    names joined by single spaces, then ".". The port put a space after the
    last name too."""
    imm, victim = mset_pair
    assert run(imm, "mset msetvictim class nosuch") == (
        "Possible classes are: mage cleric thief warrior.\n"
    )
    assert discord.drain() == []


def test_mset_race_zero_is_not_a_race(discord, mset_pair):
    """act_wiz.c do_mset 3663-3675 with handler.c race_lookup (116-128): the
    lookup's 0 is "not found", and race 0 is "unique". So "race unique" is
    "That is not a valid race.". The port set it."""
    imm, victim = mset_pair
    assert run(imm, "mset msetvictim race unique") == "That is not a valid race.\n"
    assert victim.race.name == "human"
    assert run(imm, "mset msetvictim race bat") == "That is not a valid player race.\n"
    assert discord.drain() == []


# --- do_force (act_wiz.c 4090-4224) -------------------------------------------


def test_force_all_walks_the_newest_character_first(discord, booted_world):
    """act_wiz.c do_force 4125-4133: the "all" walk is over char_list,
    newest first. The port walked instance.characters oldest first."""
    imm = make_pc(name="Forcer", level=merc.MAX_LEVEL, room_vnum=ROOM)
    older = make_pc(name="Forceolder", level=5, room_vnum=ROOM)
    newer = make_pc(name="Forcenewer", level=5, room_vnum=ROOM)
    try:
        out = run(imm, "force all emote waves.")
        assert out.index("Forcenewer waves.") < out.index("Forceolder waves."), out
        assert out.endswith("Ok.\n")
        assert discord.drain() == []
    finally:
        _gone(imm, older, newer)


@pytest.mark.parametrize("who", ["all", "players"])
def test_force_all_quit_survives_the_characters_leaving(discord, booted_world, who):
    """act_wiz.c do_force 4125-4133: vch_next is read before interpret, so
    a forced quit does not break the walk. The port iterated the live
    character dict, and a quit removed an entry mid-walk:
    RuntimeError."""
    imm = make_pc(name="Forcequitter", level=merc.MAX_LEVEL, room_vnum=ROOM)
    one = make_pc(name="Forcequitone", level=5, room_vnum=ROOM)
    two = make_pc(name="Forcequittwo", level=5, room_vnum=ROOM)
    try:
        assert run(imm, "force %s quit" % who).endswith("Ok.\n")
        assert one.instance_id not in instance.characters
        assert two.instance_id not in instance.characters
        assert discord.drain() == []
    finally:
        _gone(imm, one, two)


def test_force_checks_a_mobs_trust_too(discord, booted_world):
    """act_wiz.c do_force 4206-4210: `get_trust(victim) >= get_trust(ch)`
    for any victim, mob or player. The port checked it only for a player,
    so a mob with a trust (a switched immortal's body has its player's)
    could be forced."""
    imm = make_pc(name="Forcemob", level=merc.L5, room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.name = "zzforcedmob"
    mob.trust = merc.L4
    try:
        assert run(imm, "force zzforcedmob say hi") == "Do it yourself!\n"
        assert discord.drain() == []
    finally:
        _gone(imm, mob)


# --- do_invis, do_incognito (act_wiz.c 4231-4318) ------------------------------


@pytest.mark.parametrize(
    "command,field,arg,level",
    [
        ("invis", "invis_level", "5abc", 5),
        ("invis", "invis_level", "+7", 7),
        ("incognito", "incog_level", "5abc", 5),
        ("incognito", "incog_level", "+7", 7),
    ],
)
def test_invis_and_incognito_read_the_level_with_atoi(discord, booted_world, command, field, arg, level):
    """act_wiz.c do_invis 4257 and do_incognito 4302: level = atoi(arg).
    atoi reads "5abc" as 5 and "+7" as 7. The port's isdigit() refused
    both."""
    imm = make_pc(name="Invisatoi", level=merc.MAX_LEVEL, room_vnum=ROOM)
    try:
        out = run(imm, "%s %s" % (command, arg))
        assert getattr(imm, field) == level, out
        assert discord.drain() == []
    finally:
        _gone(imm)
