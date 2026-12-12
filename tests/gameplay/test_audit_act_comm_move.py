"""Wave 3, Task 11: stock act_comm.c, act_move.c and act_enter.c audit.

One test (or one parametrized case) per divergence found. Each test states
the stock behavior with its file and line, and drives the real command
through run() where it can. The lock and pick section also fills the test
gaps the audit hints listed: lacking the key, pickproof containers, portals
and doors, a failed roll, and one roll per pick.

Doors are real area doors. Each door test saves the exit (and the far
side's exit) and restores both, so the shared world is left as booted.

Raw output keeps the port's colour escapes: "[[" prints as "[".
"""
import contextlib
import json
import os

import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import (
    comm,
    game_utils,
    handler_ch,
    handler_magic,
    handler_pc,
    instance,
    merc,
    nanny,
    settings,
    update,
)
from test_new_character_login import (  # noqa: F401 (new_login is a fixture)
    _enter_game,
    _log_back_in,
    _type,
    new_login,
)
from rom24.flags import ActFlag, AffectFlag, CommFlag, ContainerFlag, ExitFlag, GateFlag

ROOM = 3008  # The Defunct Reception: lit, not safe, one exit (down)
TEMPLE = 3001  # The Temple Of Mota: north leads to 3054
TEMPLE_NORTH = 3054
SQUARE = 3005  # The Temple Square
HQ = 3110  # Cityguard Head Quarters: east 'door' (no key), west 'door' (key 3120)
ELM = 3124  # Elm Street: south 'grate' (key 3121)
WEST_GATE = 3040  # Inside the West Gate: west 'gate' (key 3133)
CHAPEL = 3414  # chapel: north 'door' with key 0
STORE_ROOM = 6526  # A store room: down 'trapdoor' with key 0
CITYGUARD = 3068
BAG = 3032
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


@contextlib.contextmanager
def _door(vnum, door):
    """Yield room vnum's exit `door`; afterwards restore its flags and key,
    and the far side's."""
    pexit = _room(vnum).exit[door]
    exits = [pexit]
    far = instance.rooms.get(pexit.to_room) if pexit.to_room else None
    if far is not None and far.exit[merc.rev_dir[door]] is not None:
        exits.append(far.exit[merc.rev_dir[door]])
    saved = [(e, e.exit_info, e.key) for e in exits]
    try:
        yield pexit
    finally:
        for e, bits, key in saved:
            e.exit_info = ExitFlag(bits)
            e.key = key


def _closed(pexit, locked=False):
    pexit.exit_info |= ExitFlag.CLOSED
    if locked:
        pexit.exit_info |= ExitFlag.LOCKED
    else:
        pexit.exit_info &= ~ExitFlag.LOCKED


# --- act_comm.c: channels --------------------------------------------------------


@pytest.mark.parametrize("command", ["gossip", "question"])
def test_channel_refusal_spells_priviliges_as_stock(discord, booted_world, command):
    """act_comm.c do_gossip (352) and do_question (518): "The gods have
    revoked your channel priviliges." (stock's spelling, which every other
    channel in the port already used)."""
    pc = make_pc(name="Chanpriv" + command[:3], room_vnum=ROOM)
    try:
        pc.comm |= CommFlag.NOCHANNELS
        out = run(pc, "%s hello" % command)
        assert out == "The gods have revoked your channel priviliges.\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- act_comm.c: tell and reply ----------------------------------------------


@pytest.mark.parametrize("why", ["linkdead", "afk"])
def test_tell_to_an_absent_player_buffers_a_capitalized_line(discord, booted_world, why):
    """act_comm.c do_tell (857-858, 886-887): the buffered line is
    sprintf("%s tells you '%s'", PERS(ch, victim), ...) and then
    buf[0] = UPPER(buf[0]). A victim who cannot see the teller gets
    "Someone tells you ...", with a capital S."""
    teller = make_pc(name="Telltell" + why[:2], room_vnum=ROOM)
    victim = make_pc(name="Tellvict" + why[:2], room_vnum=ROOM)
    try:
        teller.affected_by |= AffectFlag.INVISIBLE
        if why == "linkdead":
            victim.desc = None
        else:
            victim.comm |= CommFlag.AFK
        run(teller, "tell %s hello there" % victim.name)
        assert victim.buffer.string == "Someone tells you 'hello there'\n"
        assert discord.drain() == []
    finally:
        _gone(teller, victim)


def test_reply_answers_the_last_teller(discord, booted_world):
    """act_comm.c do_reply (912, 964-966): victim = ch->reply, the last
    character who told ch something. The port set victim = ch, so a reply
    went to the replier."""
    first = make_pc(name="Replyfirst", room_vnum=ROOM)
    second = make_pc(name="Replysecond", room_vnum=SQUARE)
    try:
        run(first, "tell replysecond are you there")
        assert second.reply is first
        start = len(first.captured)
        out = run(second, "reply yes I am")
        assert out == "You tell Replyfirst 'yes I am'\n"
        assert "".join(first.captured[start:]) == "Replysecond tells you 'yes I am'\n"
        assert first.reply is second
        assert discord.drain() == []
    finally:
        _gone(first, second)


def test_reply_to_an_afk_player_buffers_a_capitalized_line(discord, booted_world):
    """act_comm.c do_reply (958-959): the AFK buffer line also gets
    buf[0] = UPPER(buf[0])."""
    first = make_pc(name="Replyafkone", room_vnum=ROOM)
    second = make_pc(name="Replyafktwo", room_vnum=ROOM)
    try:
        run(first, "tell replyafktwo ping")
        first.comm |= CommFlag.AFK
        second.affected_by |= AffectFlag.INVISIBLE
        out = run(second, "reply pong")
        # $E is he_she[sex]; make_pc leaves sex 0, so "it".
        assert out == "It is AFK, but your tell will go through when it returns.\n"
        assert first.buffer.string == "Someone tells you 'pong'\n"
        assert discord.drain() == []
    finally:
        _gone(first, second)


def test_players_who_traded_tells_still_save(discord, booted_world):
    """save.c fwrite_char writes no reply pointer: ch->reply lives only in
    memory. The port's Pc.to_json wrote every attribute, so after two
    players traded tells each one's reply held the other, and saving either
    pfile recursed until RecursionError. Saving now leaves reply out."""
    one = make_pc(name="Savetellone", room_vnum=ROOM)
    two = make_pc(name="Savetelltwo", room_vnum=ROOM)
    try:
        run(one, "tell savetelltwo hi")
        run(two, "tell savetellone hi back")
        assert one.reply is two and two.reply is one
        one.save(force=True)
        two.save(force=True)
        for pc in (one, two):
            path = os.path.join(handler_pc.pfile_dir(pc.name), "player.json")
            with open(path) as fp:
                data = json.load(fp)
            fields = next(iter(data.values()))
            assert "reply" not in fields
        assert discord.drain() == []
    finally:
        _gone(one, two)


def test_a_pfile_holding_an_inlined_reply_loads_without_it(discord, booted_world):
    """save.c fread_char reads no reply, so a loaded character has none.
    Before reply was left out, a failed "buy" (do_buy sets ch->reply =
    keeper) inlined the whole shopkeeper into the pfile. Decoding it built a
    copy of the mob and registered it under the live mob's id, so the live
    mob dropped out of instance.characters. Pc.load now drops reply before
    decoding."""
    pc = make_pc(name="Replyloader", room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    loaded = None
    try:
        pc.save(force=True)
        path = os.path.join(handler_pc.pfile_dir(pc.name), "player.json")
        with open(path) as fp:
            data = json.load(fp)
        next(iter(data.values()))["reply"] = {
            "__class__/rom24.handler_npc.Npc": {"instance_id": mob.instance_id, "vnum": mob.vnum}
        }
        with open(path, "w") as fp:
            json.dump(data, fp)
        pc.extract(True)
        loaded = handler_pc.Pc.load(player_name="Replyloader")
        _room(ROOM).put(loaded)  # as nanny does after the load
        assert not loaded.reply
        assert instance.characters[mob.instance_id] is mob
        assert instance.instances_by_npc[mob.vnum].count(mob.instance_id) == 1
        assert discord.drain() == []
    finally:
        _gone(loaded, pc, mob)


# --- act_comm.c: pmote ----------------------------------------------------------


def test_pmote_keeps_its_match_count_from_one_listener_to_the_next(discord, booted_world):
    """act_comm.c do_pmote (1032, 1048-1105): `matches` is declared once for
    the whole command and never reset per listener. The first listener here
    (the newest, Pmbob) ends the text on a full match, so the next listener
    (Pmal) starts with matches 5, never reaches strlen("Pmal"), and sees the
    text unchanged."""
    pmal = make_pc(name="Pmal", room_vnum=ROOM)
    pmbob = make_pc(name="Pmbob", room_vnum=ROOM)
    pmoter = make_pc(name="Pmoter", room_vnum=ROOM)
    try:
        listeners = [instance.characters[c] for c in _room(ROOM).people]
        assert listeners.index(pmbob) < listeners.index(pmal)
        start_bob, start_al = len(pmbob.captured), len(pmal.captured)
        out = run(pmoter, "pmote hugs Pmal and Pmbob")
        assert out == "Pmoter hugs Pmal and Pmbob\n"
        assert "".join(pmbob.captured[start_bob:]) == "Pmoter hugs Pmal and you\n"
        assert "".join(pmal.captured[start_al:]) == "Pmoter hugs Pmal and Pmbob\n"
        assert discord.drain() == []
    finally:
        _gone(pmal, pmbob, pmoter)


# --- act_comm.c: bug and typo (db.c append_file) ---------------------------------


@pytest.mark.parametrize("command,setting", [("bug", "BUG_FILE"), ("typo", "TYPO_FILE")])
def test_bug_and_typo_write_nothing_for_an_empty_line(discord, booted_world, command, setting):
    """act_comm.c do_bug (1365-1370) and do_typo (1372-1377) call
    append_file, which returns at once for an NPC or an empty string
    (db.c append_file: `if (IS_NPC(ch) || str[0] == '\\0') return;`).
    The message still prints."""
    pc = make_pc(name="Bugempty" + command, room_vnum=ROOM)
    try:
        out = run(pc, command)
        assert out == ("Bug logged.\n" if command == "bug" else "Typo logged.\n")
        assert not os.path.exists(getattr(settings, setting))
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize("command,setting", [("bug", "BUG_FILE"), ("typo", "TYPO_FILE")])
def test_bug_and_typo_write_nothing_for_an_npc(discord, booted_world, command, setting):
    """db.c append_file: IS_NPC(ch) returns before the file is opened."""
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    try:
        mob.interpret("%s the floor is lava" % command)
        assert not os.path.exists(getattr(settings, setting))
        assert discord.drain() == []
    finally:
        _gone(mob)


def test_bug_writes_the_room_name_and_text(discord, booted_world):
    """db.c append_file: fprintf(fp, "[%5d] %s: %s\\n", vnum, name, str)."""
    pc = make_pc(name="Bugwriter", room_vnum=ROOM)
    try:
        run(pc, "bug the floor is lava")
        with open(settings.BUG_FILE) as fp:
            assert fp.read() == "[ 3008] Bugwriter: the floor is lava\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- act_comm.c: save -------------------------------------------------------------


def test_save_writes_the_pfile_even_right_after_a_save(discord, booted_world):
    """act_comm.c do_save (1449-1458): save_char_obj every time. The port's
    Pc.save skips a save within SAVE_LIMITER (300 seconds) of the last one
    unless forced, so "save" two minutes after an autosave wrote nothing."""
    pc = make_pc(name="Saveagain", room_vnum=ROOM)
    try:
        pc.save(force=True)
        pc.gold = 4321
        out = run(pc, "save")
        assert out == "Saving. Remember that ROM has automatic saving now.\n"
        path = os.path.join(handler_pc.pfile_dir(pc.name), "player.json")
        with open(path) as fp:
            fields = next(iter(json.load(fp).values()))
        assert fields["gold"] == 4321
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- act_comm.c: followers, order, group, split ----------------------------------


def test_order_compares_the_raw_trust_fields(discord, booted_world):
    """act_comm.c do_order (1660-1661): IS_IMMORTAL(victim) &&
    victim->trust >= ch->trust, the raw trust fields, not get_trust. Two
    players with trust 0 (the usual case) compare equal, so a charmed
    immortal is never ordered."""
    boss = make_pc(name="Orderboss", room_vnum=ROOM, level=60)
    imm = make_pc(name="Orderimm", room_vnum=ROOM, level=55)
    try:
        boss.trust = 0
        imm.trust = 0
        imm.affected_by |= AffectFlag.CHARM
        imm.master = boss.instance_id
        out = run(boss, "order orderimm say hi")
        assert out == "Do it yourself!\n"
        assert discord.drain() == []
    finally:
        imm.master = None
        _gone(boss, imm)


def test_die_follower_stops_the_newest_follower_first(discord, booted_world):
    """act_comm.c die_follower (1596-1602) walks char_list, newest first
    (create_mobile and nanny put each new character at its head). The
    leader sees the newest follower stop first."""
    leader = make_pc(name="Dieleader", room_vnum=ROOM)
    older = make_pc(name="Dieolder", room_vnum=ROOM)
    newer = make_pc(name="Dienewer", room_vnum=ROOM)
    try:
        older.master = newer.master = leader.instance_id
        start = len(leader.captured)
        handler_ch.die_follower(leader)
        assert "".join(leader.captured[start:]) == (
            "Dienewer stops following you.\nDieolder stops following you.\n"
        )
        assert discord.drain() == []
    finally:
        _gone(leader, older, newer)


def test_group_refuses_a_follower_with_stock_text(discord, booted_world):
    """act_comm.c do_group (1740): "But you are following someone else!"."""
    leader = make_pc(name="Grpleader", room_vnum=ROOM)
    follower = make_pc(name="Grpfollower", room_vnum=ROOM)
    try:
        follower.master = leader.instance_id
        out = run(follower, "group grpleader")
        assert out == "But you are following someone else!\n"
        assert discord.drain() == []
    finally:
        follower.master = None
        _gone(leader, follower)


def test_group_list_is_newest_first_and_capitalizes_each_name(discord, booted_world):
    """act_comm.c do_group (1713-1727): the list walks char_list (newest
    first) and prints capitalize(PERS(gch, ch)), so a mob's short
    description starts with a capital."""
    leader = make_pc(name="Grplister", room_vnum=ROOM, level=20)
    member = make_pc(name="Grpmember", room_vnum=ROOM, level=12)
    mob = spawn_mob(CITYGUARD, _room(ROOM), level=7)
    try:
        mob.short_descr = "a fuzzy helper"
        member.leader = leader.instance_id
        mob.leader = leader.instance_id
        out = run(leader, "group")
        lines = out.splitlines()
        assert lines[0] == "Grplister's group:"
        assert [line[line.index("]]") + 3:][:16].rstrip() for line in lines[1:]] == [
            "A fuzzy helper",
            "Grpmember",
            "Grplister",
        ]
        assert discord.drain() == []
    finally:
        member.leader = None
        mob.leader = None
        _gone(leader, member, mob)


@pytest.mark.parametrize(
    "line,expected",
    [
        ("split -5", "Your group wouldn't like that.\n"),
        ("split 6 -1", "Your group wouldn't like that.\n"),
        ("split 6abc", "You split 6 silver coins. Your share is 3 silver.\n"),
        ("split +6", "You split 6 silver coins. Your share is 3 silver.\n"),
        ("split 0 4x", "You split 4 gold coins. Your share is 2 gold.\n"),
    ],
)
def test_split_reads_its_amounts_with_atoi(discord, booted_world, line, expected):
    """act_comm.c do_split (1806-1809): amount_silver = atoi(arg1) and
    amount_gold = atoi(arg2). A sign counts, and digits stop at the first
    non-digit. The port took only all-digit words, so "-5" was zero coins
    and "6abc" was nothing."""
    leader = make_pc(name="Splitlead", room_vnum=ROOM)
    member = make_pc(name="Splitmember", room_vnum=ROOM)
    try:
        leader.silver = leader.gold = 100
        member.leader = leader.instance_id
        assert run(leader, line) == expected
        assert discord.drain() == []
    finally:
        member.leader = None
        _gone(leader, member)


# --- act_move.c: move_char -------------------------------------------------------


def test_a_moving_mob_is_seen_leaving_and_arriving(discord, booted_world):
    """act_move.c move_char (192-200): "$n leaves $T." and "$n has
    arrived." for every character without AFF_SNEAK and below invis level
    LEVEL_HERO, mobs included. The port showed them only for players."""
    here = make_pc(name="Watchhere", room_vnum=TEMPLE)
    there = make_pc(name="Watchthere", room_vnum=TEMPLE_NORTH)
    mob = spawn_mob(CITYGUARD, _room(TEMPLE))
    try:
        mob.short_descr = "a walking guard"
        start_here, start_there = len(here.captured), len(there.captured)
        handler_ch.move_char(mob, merc.DIR_NORTH, False)
        assert mob.in_room is _room(TEMPLE_NORTH)
        assert "".join(here.captured[start_here:]) == "A walking guard leaves north.\n"
        assert "".join(there.captured[start_there:]) == "A walking guard has arrived.\n"
        assert discord.drain() == []
    finally:
        _gone(here, there, mob)


# --- act_move.c: find_door ---------------------------------------------------------


def test_find_door_finds_a_door_down(discord, booted_world):
    """act_move.c find_door (300-307): the keyword loop runs door 0..5. The
    port's range(0, 5) never reached door 5, so the store room's trapdoor
    (6526, down) could not be opened by name."""
    pc = make_pc(name="Trapdoorer", room_vnum=STORE_ROOM)
    try:
        with _door(STORE_ROOM, merc.DIR_DOWN) as pexit:
            _closed(pexit)
            out = run(pc, "open trapdoor")
            assert out == "Ok.\n"
            assert not pexit.exit_info & ExitFlag.CLOSED
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize("word,found", [("rate", False), ("gra", True), ("grate", True)])
def test_find_door_matches_a_keyword_by_word_prefix(discord, booted_world, word, found):
    """act_move.c find_door (305): is_name(arg, pexit->keyword), a prefix
    of a keyword word. The port tested `arg in keyword`, a substring, so
    "rate" opened the grate."""
    pc = make_pc(name="Grater" + word, room_vnum=ELM)
    try:
        with _door(ELM, merc.DIR_SOUTH) as pexit:
            _closed(pexit)
            out = run(pc, "open %s" % word)
            assert out == ("Ok.\n" if found else "I see no %s here.\n" % word)
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_close_reports_a_missing_door_once(discord, booted_world):
    """act_move.c do_close (476): find_door runs once. The port called it
    twice, so "I see no nosuchthing here." printed twice."""
    pc = make_pc(name="Closeonce", room_vnum=ROOM)
    try:
        assert run(pc, "close nosuchthing") == "I see no nosuchthing here.\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize("command", ["open", "close"])
def test_open_and_close_a_door_that_leads_nowhere(discord, booted_world, command):
    """act_move.c do_open (406-415) and do_close (492-501): the other side
    is touched only when pexit->u1.to_room is not NULL. The port indexed
    instance.rooms with it first, a KeyError for a door to nowhere."""
    pc = make_pc(name="Nowhere" + command, room_vnum=HQ)
    try:
        with _door(HQ, merc.DIR_EAST) as pexit:
            to_room = pexit.to_room
            pexit.to_room = None
            try:
                if command == "open":
                    _closed(pexit)
                else:
                    pexit.exit_info &= ~ExitFlag.CLOSED
                assert run(pc, "%s door" % command) == "Ok.\n"
            finally:
                pexit.to_room = to_room
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- act_move.c: lock, unlock, pick -------------------------------------------------


@pytest.mark.parametrize("key", [-1, None])
@pytest.mark.parametrize(
    "command,expected",
    [
        ("lock", "It can't be locked.\n"),
        ("unlock", "It can't be unlocked.\n"),
        ("pick", "It can't be picked.\n"),
    ],
)
def test_a_keyless_door_cannot_be_locked_unlocked_or_picked(
    monkeypatch, discord, booted_world, command, expected, key
):
    """act_move.c do_lock (607), do_unlock (715), do_pick (844): an exit
    whose key is below 0 (the area file's -1) can't be locked. The port's
    Exit turned every key <= 0 into None, and `None < 0` raised TypeError.
    The Exit now keeps -1. An exit built with no key at all still has None
    (world_classes.Exit's default), which the three commands read as -1."""
    monkeypatch.setattr(game_utils, "number_range", lambda lo, hi: lo)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)  # do_pick's roll (act_move.c 768)
    pc = make_pc(name="Keyless" + command, room_vnum=HQ, level=30)
    pc.learned["pick lock"] = 100
    try:
        with _door(HQ, merc.DIR_EAST) as pexit:
            pexit.key = key
            _closed(pexit, locked=(command != "lock"))
            assert run(pc, "%s door" % command) == expected
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize("command", ["lock", "unlock"])
def test_a_door_with_key_zero_wants_its_key(discord, booted_world, command):
    """act_move.c do_lock (607-610) and do_unlock (715-718): a key of 0 is
    not below 0, so stock goes on to has_key(ch, 0), and no object has vnum
    0: "You lack the key.". The chapel door (3414 north) has key 0 in its
    area file."""
    pc = make_pc(name="Keyzero" + command, room_vnum=CHAPEL)
    try:
        with _door(CHAPEL, merc.DIR_NORTH) as pexit:
            assert pexit.key == 0
            _closed(pexit, locked=(command == "unlock"))
            assert run(pc, "%s door" % command) == "You lack the key.\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize("command", ["lock", "unlock"])
def test_a_keyed_door_without_its_key_says_so(discord, booted_world, command):
    """act_move.c do_lock (609-610) and do_unlock (717-718): has_key fails, so
    "You lack the key." (test gap from the audit hints)."""
    pc = make_pc(name="Nokey" + command, room_vnum=WEST_GATE)
    try:
        with _door(WEST_GATE, merc.DIR_WEST) as pexit:
            assert pexit.key == 3133
            _closed(pexit, locked=(command == "unlock"))
            assert run(pc, "%s gate" % command) == "You lack the key.\n"
            assert bool(pexit.exit_info & ExitFlag.LOCKED) == (command == "unlock")
        assert discord.drain() == []
    finally:
        _gone(pc)


def _pickproof_bag(room):
    bag = spawn_item(BAG, room)
    bag.name = "pickbag " + bag.name
    bag.value[1] = ContainerFlag.CLOSEABLE | ContainerFlag.CLOSED | ContainerFlag.LOCKED | ContainerFlag.PICKPROOF
    bag.value[2] = 3133
    return bag


def _pickproof_portal(room):
    portal = spawn_item(merc.OBJ_VNUM_PORTAL, room)
    portal.value[1] = ExitFlag.ISDOOR | ExitFlag.CLOSED | ExitFlag.LOCKED | ExitFlag.PICKPROOF
    portal.value[4] = 3133
    return portal


@pytest.mark.parametrize("kind", ["container", "portal"])
def test_pick_a_pickproof_object_fails(monkeypatch, discord, booted_world, kind):
    """act_move.c do_pick: a PICKPROOF portal (798-802) or container
    (824-825) gives "You failed." and stays locked (test gap)."""
    monkeypatch.setattr(game_utils, "number_range", lambda lo, hi: lo)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)  # do_pick's roll (act_move.c 768)
    room = _room(ROOM)
    pc = make_pc(name="Pickproof" + kind[:4], room_vnum=ROOM, level=30)
    pc.learned["pick lock"] = 100
    obj = _pickproof_bag(room) if kind == "container" else _pickproof_portal(room)
    try:
        word = "pickbag" if kind == "container" else "gate"
        assert run(pc, "pick %s" % word) == "You failed.\n"
        locked = ContainerFlag.LOCKED if kind == "container" else ExitFlag.LOCKED
        assert obj.value[1] & locked
        assert discord.drain() == []
    finally:
        _gone(obj, pc)


@pytest.mark.parametrize("immortal", [False, True])
def test_pick_a_pickproof_door(monkeypatch, discord, booted_world, immortal):
    """act_move.c do_pick (848-849): a PICKPROOF door fails for a mortal and
    opens its lock for an immortal (test gap)."""
    monkeypatch.setattr(game_utils, "number_range", lambda lo, hi: lo)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)  # do_pick's roll (act_move.c 768)
    pc = make_pc(name="Pickdoor%d" % immortal, room_vnum=HQ, level=55 if immortal else 30)
    pc.learned["pick lock"] = 100
    try:
        with _door(HQ, merc.DIR_WEST) as pexit:
            _closed(pexit, locked=True)
            pexit.exit_info |= ExitFlag.PICKPROOF
            out = run(pc, "pick west")
            if immortal:
                assert out == "*Click*\n"
                assert not pexit.exit_info & ExitFlag.LOCKED
            else:
                assert out == "You failed.\n"
                assert pexit.exit_info & ExitFlag.LOCKED
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_pick_rolls_once_and_a_failed_roll_leaves_the_lock(monkeypatch, discord, booted_world):
    """act_move.c do_pick (768-773): one number_percent roll against the
    skill, after the guard check over the whole room. A roll above the
    skill prints "You failed." and leaves the lock (test gap)."""
    rolls = []

    def roll():
        rolls.append(1)
        return 100

    monkeypatch.setattr(game_utils, "number_percent", roll)
    monkeypatch.setattr(game_utils, "number_range", lambda lo, hi: lo)
    pc = make_pc(name="Pickroller", room_vnum=HQ, level=30)
    others = [make_pc(name="Pickwatch%d" % i, room_vnum=HQ) for i in range(3)]
    pc.learned["pick lock"] = 50
    # check_improve rolls number_percent too; count only do_pick's roll.
    pc.check_improve = lambda *args, **kwargs: None
    try:
        with _door(HQ, merc.DIR_WEST) as pexit:
            _closed(pexit, locked=True)
            assert run(pc, "pick west") == "You failed.\n"
            assert pexit.exit_info & ExitFlag.LOCKED
            assert rolls == [1]
        assert discord.drain() == []
    finally:
        _gone(pc, *others)


# --- act_move.c: train -----------------------------------------------------------


def test_train_lists_what_can_be_trained_with_a_period(discord, booted_world):
    """act_move.c do_train (1554-1571): "You can train: ... hp mana" then
    strcat(buf, ".\\n\\r"). The port sent no period and no newline."""
    pc = make_pc(name="Trainlist", room_vnum=ROOM)
    trainer = spawn_mob(CITYGUARD, _room(ROOM))
    try:
        trainer.act |= ActFlag.TRAIN
        pc.train = 3
        for stat in range(merc.MAX_STATS):
            pc.perm_stat[stat] = 3
        out = run(pc, "train")
        assert out == "You have 3 training sessions.\nYou can train: str int wis dex con hp mana.\n"
        assert discord.drain() == []
    finally:
        _gone(trainer, pc)


# --- act_enter.c: do_enter ----------------------------------------------------------


def _portal(room, value3, flags=0):
    portal = spawn_item(merc.OBJ_VNUM_PORTAL, room)
    portal.value[2] = flags
    portal.value[3] = value3
    return portal


def test_enter_a_portal_goes_to_the_room_vnum_in_value3(discord, booted_world):
    """act_enter.c do_enter (111): location = get_room_index(value[3]),
    a room vnum. The port read value[3] as a room instance id. The walk
    line is "You walk through $p and find yourself somewhere else..."
    (134-135); the port had "else:...". """
    pc = make_pc(name="Enterer", room_vnum=ROOM)
    portal = _portal(_room(ROOM), SQUARE)
    try:
        out = run(pc, "enter gate")
        assert out.startswith(
            "You walk through a shimmering gate and find yourself somewhere else...\n"
        )
        assert pc.in_room is _room(SQUARE)
        assert discord.drain() == []
    finally:
        _gone(portal, pc)


def test_enter_a_portal_to_no_room(discord, booted_world):
    """act_enter.c do_enter (111-120): get_room_index(0) is NULL, so "$p
    doesn't seem to go anywhere.". The port raised KeyError."""
    pc = make_pc(name="Enternowhere", room_vnum=ROOM)
    portal = _portal(_room(ROOM), 0)
    try:
        out = run(pc, "enter gate")
        assert out == "A shimmering gate doesn't seem to go anywhere.\n"
        assert pc.in_room is _room(ROOM)
        assert discord.drain() == []
    finally:
        _gone(portal, pc)


def test_enter_a_go_with_portal_takes_it_along(discord, booted_world):
    """act_enter.c do_enter (140-144): GATE_GOWITH moves the portal to the
    new room (obj_from_room, obj_to_room). The port called portal.get()
    and portal.put(location), which raised."""
    pc = make_pc(name="Entergowith", room_vnum=ROOM)
    portal = _portal(_room(ROOM), SQUARE, GateFlag.GOWITH)
    try:
        run(pc, "enter gate")
        assert pc.in_room is _room(SQUARE)
        assert portal.instance_id in _room(SQUARE).items
        assert portal.instance_id not in _room(ROOM).items
        assert discord.drain() == []
    finally:
        _gone(portal, pc)


def test_enter_the_last_charge_fades_for_the_room_left_behind(discord, booted_world):
    """act_enter.c do_enter (195-207): when the last charge is used, ch sees
    the fade, and the room left behind sees it through
    act(..., old_room->people, ..., TO_CHAR) and TO_ROOM. The port passed
    the people list itself to act()."""
    pc = make_pc(name="Enterlast", room_vnum=ROOM)
    watcher = make_pc(name="Enterwatch", room_vnum=ROOM)
    other = make_pc(name="Enterother", room_vnum=ROOM)
    portal = _portal(_room(ROOM), SQUARE)
    portal.value[0] = 1
    try:
        start_w, start_o = len(watcher.captured), len(other.captured)
        out = run(pc, "enter gate")
        assert out.endswith("A shimmering gate fades out of existence.\n")
        for ch, start in ((watcher, start_w), (other, start_o)):
            assert "".join(ch.captured[start:]).endswith(
                "A shimmering gate fades out of existence.\n"
            )
        assert portal.instance_id not in instance.items
        assert discord.drain() == []
    finally:
        _gone(portal, pc, watcher, other)


@pytest.mark.parametrize("spell", ["portal", "nexus"])
def test_portal_spells_store_the_target_room_vnum(monkeypatch, discord, booted_world, spell):
    """magic2.c spell_portal (97) and spell_nexus (151, 165): value[3] =
    the room's vnum, which do_enter reads with get_room_index. The port
    stored room instance ids, matching its own do_enter only."""
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    caster = make_pc(name="Portalcast" + spell[:3], room_vnum=ROOM, level=60, guild="mage")
    caster.mana = caster.max_mana = 5000
    caster.learned[spell] = 100
    target = make_pc(name="Portaltarget" + spell[:3], room_vnum=SQUARE, level=10)
    made = []
    try:
        run(caster, "cast %s portaltarget%s" % (spell, spell[:3]))
        made = [
            instance.items[i]
            for room in (_room(ROOM), _room(SQUARE))
            for i in room.items
            if instance.items[i].vnum == merc.OBJ_VNUM_PORTAL
        ]
        here = [p for p in made if p.in_room is _room(ROOM)]
        assert [p.value[3] for p in here] == [SQUARE]
        if spell == "nexus":
            there = [p for p in made if p.in_room is _room(SQUARE)]
            assert [p.value[3] for p in there] == [ROOM]
        run(caster, "enter gate")
        assert caster.in_room is _room(SQUARE)
        assert discord.drain() == []
    finally:
        _gone(*made)
        _gone(caster, target)


# --- comm.c stop_idling, update.c char_update, save.c: the void (fix round 1) --


def _limbo():
    return _room(merc.ROOM_VNUM_LIMBO)


def _school():
    return _room(merc.ROOM_VNUM_SCHOOL)


def _void(d, ch):
    """update.c char_update (686-697): at timer 12 a mortal's room goes to
    was_in_room, the pfile is saved (level above 1), and ch moves to limbo."""
    ch.level = 2
    ch.timer = 11
    update.char_update()
    assert ch.in_room is _limbo()
    assert ch.was_in_room is _school()


def test_input_brings_an_idle_player_back_from_the_void(new_login, discord):
    """comm.c game_loop (763) calls stop_idling(d->character) for every
    line read. stop_idling (2315-2330) puts a playing character in limbo
    back in was_in_room, clears it, resets the timer and shows "$n has
    returned from the void.". The port had no stop_idling, so an idle
    player stayed in limbo for good."""
    d = new_login
    ch = None
    watcher = make_pc(name="Voidwatcher", room_vnum=merc.ROOM_VNUM_SCHOOL)
    try:
        ch = _enter_game(d, "Voidreturner")
        _void(d, ch)
        start = len(watcher.captured)
        _type(d, "look")
        assert ch.in_room is _school()
        assert ch.was_in_room is None
        assert ch.timer == 0
        assert "".join(watcher.captured[start:]) == (
            "Voidreturner has returned from the void.\n"
        )
        assert discord.drain() == []
    finally:
        if d.character is not None:
            d.character.extract(True)
        comm.close_socket(d)
        _gone(watcher)


def test_a_player_saved_in_the_void_logs_back_in_to_the_room_left(new_login, discord):
    """save.c fwrite_char (197-201) writes "Room was_in_room->vnum" while
    the character is in limbo, and never the was_in_room pointer itself
    (fread_char reads only the room). The port wrote the live Room into the
    pfile, and its room was limbo, so the player came back in limbo."""
    d = new_login
    ch = None
    try:
        ch = _enter_game(d, "Voidsaver")
        _void(d, ch)
        ch.save(force=True)  # an autosave while in limbo
        path = os.path.join(handler_pc.pfile_dir("Voidsaver"), "player.json")
        with open(path) as fp:
            fields = next(iter(json.load(fp).values()))
        assert "was_in_room" not in fields
        assert fields["_environment"] == _school().instance_id
        assert fields["_room_vnum"] == merc.ROOM_VNUM_SCHOOL
        # The connection drops and the character is gone (a reboot).
        comm.close_socket(d)
        ch.extract(True)
        d = _log_back_in("Voidsaver")
        ch = d.character
        assert ch.in_room is _school()
        assert ch.was_in_room is None
        assert discord.drain() == []
    finally:
        if d.character is not None and d.character.instance_id in instance.characters:
            d.character.extract(True)
        comm.close_socket(d)


def test_an_old_pfile_with_an_inlined_room_loads_without_replacing_it(discord, booted_world):
    """fread_char never reads was_in_room. A pfile saved while voided held
    the whole Room; decoding it built a copy and registered it over the
    live room, so instance.rooms[id] was replaced. Pc.load now drops it
    before decoding."""
    pc = make_pc(name="Roomloader", room_vnum=ROOM)
    square = _room(SQUARE)
    loaded = None
    try:
        pc.save(force=True)
        path = os.path.join(handler_pc.pfile_dir(pc.name), "player.json")
        with open(path) as fp:
            data = json.load(fp)
        next(iter(data.values()))["was_in_room"] = {
            "__class__/rom24.handler_room.Room": {"instance_id": square.instance_id, "vnum": square.vnum}
        }
        with open(path, "w") as fp:
            json.dump(data, fp)
        pc.extract(True)
        loaded = handler_pc.Pc.load(player_name="Roomloader")
        _room(ROOM).put(loaded)  # as nanny does after the load
        assert loaded.was_in_room is None
        assert instance.rooms[square.instance_id] is square
        assert instance.global_instances[square.instance_id] is square
        assert discord.drain() == []
    finally:
        # Put the live room back if a regression replaced it.
        instance.rooms[square.instance_id] = square
        instance.global_instances[square.instance_id] = square
        _gone(loaded, pc)
