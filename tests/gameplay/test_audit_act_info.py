"""Wave 3, Task 9: stock act_info.c audit. One test (or one parametrized
case) per divergence found. Each test states the stock behavior with its
act_info.c line, and drives the real command through run().

Raw output keeps the port's colour escapes: "[[" prints as "[", and "]]"
prints as "]".
"""
import hashlib
import time
from types import SimpleNamespace

import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import const, instance, interp, merc, settings

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
TEMPLE = 3001  # The Temple Of Mota: a north exit and a "plaque" extra descr
GUILD = 3019  # the guildmaster (ACT_PRACTICE)
SWORD = 3022  # a long sword
VEST = merc.OBJ_VNUM_SCHOOL_VEST
BAG = 3032  # a bag (container)
BEER = 3000  # a drink container of beer (300/300)
SCIMITAR = 3005  # Hassan's scimitar: name "scimitar blade", extra descr "scimitar blade"
SHIELD = 3097  # a small metal shield (off_hand)
CAPE = 3361  # a standard issue cape (about_body)
SLEEVES = 3065  # a pair of leather sleeves (arms)
TORCH = 3030
LANTERN = 3031
CITYGUARD = 3068


def _gone(*chars):
    for ch in chars:
        if ch is not None and ch.instance_id in instance.characters:
            ch.extract(True)


def _playing(character, original=None):
    """A descriptor stand-in at CON_PLAYING for who/where/count."""
    return SimpleNamespace(
        character=character, original=original, is_connected=lambda *a: True
    )


def _switch(imm, mob):
    """Switch the immortal into the mob through the real command."""
    mob.name = "zzauditmob"
    out = run(imm, "switch zzauditmob")
    assert out == "Ok.\n", out
    assert mob.desc is not None and mob.desc.original is imm


def _mob_run(imm, mob, line):
    """Run a line as the switched mob; its output lands in imm.captured."""
    start = len(imm.captured)
    mob.interpret(line)
    return "".join(imm.captured[start:])


# --- format_obj_to_char (act_info.c 87-119) ---------------------------------


def test_format_obj_shows_every_aura_under_detect_spells(booted_world):
    """Stock 97-105: (Invis), (Red Aura), (Blue Aura), (Magical), (Glowing),
    (Humming), in that order. The port read item.evil / item.bless /
    item.magic, which do not exist, so any character under detect evil,
    good or magic crashed on every item list."""
    pc = make_pc(name="Auditaura", room_vnum=ROOM)
    sword = spawn_item(SWORD, pc)
    for flag in ("invis", "evil", "bless", "magic", "glow", "hum"):
        setattr(sword.flags, flag, True)
    for aff in (
        merc.AFF_DETECT_EVIL,
        merc.AFF_DETECT_GOOD,
        merc.AFF_DETECT_MAGIC,
        merc.AFF_DETECT_INVIS,
    ):
        pc.affected_by.set_bit(aff)
    try:
        out = run(pc, "inventory")
        assert out == (
            "You are carrying:\n     (Invis) (Red Aura) (Blue Aura) (Magical) "
            "(Glowing) (Humming) %s\n" % sword.short_descr
        )
    finally:
        _gone(pc)


# --- show_list_to_char (act_info.c 127-239) ----------------------------------


def test_list_without_combine_keeps_order_and_has_no_indent(booted_world):
    """Stock 206-219: only a combining viewer gets the "     " / "(%2d) "
    column, and each object keeps its own line in list order. The port
    grouped equal lines together and indented them anyway."""
    pc = make_pc(name="Auditlong", room_vnum=ROOM)
    pc.comm.rem_bit(merc.COMM_COMBINE)
    first = spawn_item(SWORD, pc)
    vest = spawn_item(VEST, pc)
    spawn_item(SWORD, pc)  # newest: inventory is sword, vest, sword
    try:
        assert run(pc, "inventory") == "You are carrying:\n%s\n%s\n%s\n" % (
            first.short_descr,
            vest.short_descr,
            first.short_descr,
        )
    finally:
        _gone(pc)


def test_list_with_combine_counts_duplicates(booted_world):
    """Stock 166-216: a combining viewer sees "( 2) " for a repeated line in
    first-seen order and "     " before a single one (already right; kept
    as a guard for the rewrite)."""
    pc = make_pc(name="Auditcombine", room_vnum=ROOM)
    pc.comm.set_bit(merc.COMM_COMBINE)
    sword = spawn_item(SWORD, pc)
    vest = spawn_item(VEST, pc)
    spawn_item(SWORD, pc)
    try:
        assert run(pc, "inventory") == "You are carrying:\n( 2) %s\n     %s\n" % (
            sword.short_descr,
            vest.short_descr,
        )
    finally:
        _gone(pc)


def test_list_skips_an_object_with_no_description(booted_world):
    """Stock 93-95 and 200-204: format_obj_to_char returns "" for an object
    with no description, and the empty line is skipped. It still counts as
    shown, so "Nothing." is not printed either. The port printed an
    indented blank line."""
    pc = make_pc(name="Auditblank", room_vnum=ROOM)
    pc.comm.set_bit(merc.COMM_COMBINE)
    vest = spawn_item(VEST, pc)
    vest.description = ""
    try:
        assert run(pc, "inventory") == "You are carrying:\n"
    finally:
        _gone(pc)


def test_switched_npc_list_single_item_has_blank_column(booted_world):
    """Stock 206-216: an NPC viewer always combines, and a count of one gets
    "     ", not "( 1) "."""
    imm = make_pc(name="Auditswlist", room_vnum=ROOM, level=60)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    sword = spawn_item(SWORD, mob)
    try:
        _switch(imm, mob)
        out = _mob_run(imm, mob, "inventory")
        assert out == "You are carrying:\n     %s\n" % sword.short_descr
    finally:
        if mob.desc is not None:
            _mob_run(imm, mob, "return")
        _gone(mob, imm)


# --- show_char_to_char_0 (act_info.c 243-403) --------------------------------


def test_room_line_upper_cases_only_the_first_letter(booted_world):
    """Stock 400: buf[0] = UPPER(buf[0]). The port called str.capitalize(),
    which also lower-cased the rest: "Bob the great warrior is here."."""
    viewer = make_pc(name="Auditviewer", room_vnum=ROOM)
    hero = make_pc(name="Audithero", room_vnum=ROOM)
    hero.title = "the Great Warrior"
    try:
        out = run(viewer, "look")
        assert "Audithero the Great Warrior is here.\n" in out
    finally:
        _gone(viewer, hero)


def test_room_long_descr_with_its_own_newline_is_not_doubled(booted_world):
    """Stock 265-270: a long description is sent as it is; it already ends
    in a newline (area files, and `string ... long`), and stock adds none.
    The port added a newline after every character line, so a long
    description that kept its newline printed a blank line."""
    viewer = make_pc(name="Auditlongd", room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.long_descr = "A test mob stands here.\n"
    mob.position = mob.start_pos
    try:
        out = run(viewer, "look")
        assert "A test mob stands here.\n" in out
        assert "A test mob stands here.\n\n" not in out
    finally:
        _gone(viewer, mob)


# --- show_char_to_char_1 (act_info.c 407-490) --------------------------------


def test_look_at_char_condition_line_keeps_case(booted_world):
    """Stock 459: only the first letter is raised."""
    viewer = make_pc(name="Auditcond", room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    mob.name = "zzmayor"
    mob.short_descr = "the Grand Mayor"
    try:
        out = run(viewer, "look zzmayor")
        assert "The Grand Mayor is in excellent condition.\n" in out
    finally:
        _gone(viewer, mob)


def test_look_at_char_description_ends_in_one_newline(booted_world):
    """Stock 426-429 sends the description as it is (it ends in a newline).
    The port added another, so a player's description (stored with its
    newline by `description`) printed a blank line."""
    viewer = make_pc(name="Auditdescv", room_vnum=ROOM)
    hero = make_pc(name="Auditdesch", room_vnum=ROOM)
    hero.description = "A plain test hero.\n"
    try:
        out = run(viewer, "look auditdesch")
        assert "A plain test hero.\nAuditdesch is in excellent condition.\n" in out
    finally:
        _gone(viewer, hero)


def _dress(pc):
    for vnum in (SLEEVES, SHIELD, CAPE, SWORD):
        spawn_item(vnum, pc)
    for line in ("wear sleeves", "wear shield", "wear cape", "wield sword"):
        run(pc, line)


def _worn_lines(pc):
    return [
        "<worn on arms>      a pair of leather sleeves\n",
        "<worn as shield>    a small metal shield\n",
        "<worn about body>   a standard issue cape\n",
        "<wielded>           a long sword\n",
    ]


def test_look_at_char_lists_gear_in_wear_order(booted_world):
    """Stock 463-478 walks iWear 0..MAX_WEAR: WEAR_SHIELD (11) comes after
    the arms and before about body. The port walked its equipped dict,
    which puts the shield after the weapon."""
    viewer = make_pc(name="Auditgearv", room_vnum=ROOM)
    hero = make_pc(name="Auditgearh", room_vnum=ROOM, level=20)
    try:
        _dress(hero)
        out = run(viewer, "look auditgearh")
        assert "Auditgearh is using:\n" + "".join(_worn_lines(hero)) in out
    finally:
        _gone(viewer, hero)


# --- do_socials (act_info.c 586-605) -----------------------------------------


def test_socials_breaks_after_every_sixth_name(booted_world):
    """Stock 598: `if (++col % 6 == 0)`. The port broke the line after the
    first name, then after every sixth."""
    pc = make_pc(name="Auditsocial", room_vnum=ROOM)
    try:
        out = run(pc, "socials")
        names = [s.name for s in merc.social_list]
        assert out.split("\n")[0] == "".join("%-12s" % n for n in names[:6])
        assert out.split("\n")[1] == "".join("%-12s" % n for n in names[6:12])
    finally:
        _gone(pc)


# --- do_scroll (act_info.c 538-583) ------------------------------------------


@pytest.mark.parametrize(
    "arg,expected,lines",
    [
        ("-5", "You must provide a reasonable number.\n", 0),
        ("+20", "Scroll set to 20 lines.\n", 18),
        ("-0", "Paging disabled.\n", 0),
    ],
)
def test_scroll_takes_a_signed_number(booted_world, arg, expected, lines):
    """Stock 559 uses is_number (interp.c 640: a leading + or - is allowed)
    and atoi. The port only took plain digits, so "-5" said "You must
    provide a number." and "+20" was refused."""
    pc = make_pc(name="Auditscroll", room_vnum=ROOM)
    pc.lines = 0
    try:
        assert run(pc, "scroll " + arg) == expected
        assert pc.lines == lines
    finally:
        _gone(pc)


# --- do_prompt / do_title / do_description: smash_tilde ---------------------


def test_prompt_title_description_smash_tildes(booted_world):
    """Stock do_prompt 888, do_title 2405 and do_description 2419 call
    smash_tilde (db.c 3116: every "~" becomes "-")."""
    pc = make_pc(name="Audittilde", room_vnum=ROOM)
    try:
        assert run(pc, "prompt <%h~>") == "Prompt set to <%h-> \n"
        run(pc, "title the ~Bold~")
        assert pc.title == " the -Bold-"
        run(pc, "description a~b")
        assert pc.description == "a-b\n"
    finally:
        _gone(pc)


def test_title_keeps_trailing_spaces(booted_world):
    """Stock do_title (2391-2408) truncates at 45 and never strips."""
    pc = make_pc(name="Audittitle", room_vnum=ROOM)
    try:
        assert run(pc, "title the Bold  ") == "Ok.\n"
        assert pc.title == " the Bold  "
    finally:
        _gone(pc)


# --- do_look (act_info.c 980-1239) -------------------------------------------


def test_switched_npc_can_look(booted_world):
    """Stock 993 returns only when ch->desc is NULL. The port also returned
    for every NPC, so a switched immortal saw nothing."""
    imm = make_pc(name="Auditswlook", room_vnum=ROOM, level=60)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    try:
        _switch(imm, mob)
        out = _mob_run(imm, mob, "look")
        assert out.startswith(_room(ROOM).name)
    finally:
        if mob.desc is not None:
            _mob_run(imm, mob, "return")
        _gone(mob, imm)


def test_holylight_look_shows_room_vnum_in_stock_form(booted_world):
    """Stock 1030-1034: " [Room %d]" after the room name."""
    imm = make_pc(name="Auditholy", room_vnum=TEMPLE, level=60)
    imm.act.set_bit(merc.PLR_HOLYLIGHT)
    try:
        out = run(imm, "look")
        assert out.split("\n")[0] == "%s [[Room %d]]" % (_room(TEMPLE).name, TEMPLE)
    finally:
        _gone(imm)


def test_look_in_drink_container_stock_text(booted_world):
    """Stock 1084-1090: "It's %sfilled with  a %s liquid." (two spaces) and
    "about half-". The port said "abount half-" with one space."""
    pc = make_pc(name="Auditdrink", room_vnum=ROOM)
    beer = spawn_item(BEER, pc)
    beer.value[1] = 100  # 75 <= 100 < 225: about half
    try:
        assert run(pc, "look in beer") == (
            "It's about half-filled with  a %s liquid.\n"
            % const.liq_table[beer.value[2]].color
        )
    finally:
        _gone(pc)


def test_look_direction_shows_the_exit_description(booted_world):
    """Stock 1213-1222 sends the exit's description (it ends in a newline).
    The port tested `door not in room.exit`, a list of exits, so every
    direction said "Nothing special there."."""
    pc = make_pc(name="Auditlookdir", room_vnum=TEMPLE)
    try:
        assert run(pc, "look north") == (
            "At the northern end of the temple hall is a statue and a huge altar.\n"
        )
        assert run(pc, "look n") == run(pc, "look north")
    finally:
        _gone(pc)


def test_look_direction_needs_an_exact_word(booted_world):
    """Stock 1200-1205 takes only "n"/"north" and so on (str_cmp). The port
    took any prefix of the direction."""
    pc = make_pc(name="Auditlooknor", room_vnum=TEMPLE)
    try:
        assert run(pc, "look nor") == "You do not see that here.\n"
    finally:
        _gone(pc)


def test_look_direction_door_keyword_starting_with_space(booted_world):
    """Stock 1224-1226: no door line when the keyword starts with a space."""
    pc = make_pc(name="Auditlookkw", room_vnum=TEMPLE)
    pexit = _room(TEMPLE).exit[0]
    saved = (pexit.keyword, pexit.exit_info.bits)
    pexit.keyword = " gate"
    pexit.exit_info.set_bit(merc.EX_ISDOOR)
    pexit.exit_info.set_bit(merc.EX_CLOSED)
    try:
        out = run(pc, "look north")
        assert "closed" not in out
        pexit.keyword = "gate"
        assert run(pc, "look north").endswith("The gate is closed.\n")
    finally:
        pexit.keyword, pexit.exit_info.bits = saved
        _gone(pc)


def test_look_extra_description_ends_in_newline(booted_world):
    """Stock 1179-1186 sends the extra description, which ends in a newline
    in the area file. The JSON areas drop it."""
    pc = make_pc(name="Auditplaque", room_vnum=TEMPLE)
    try:
        out = run(pc, "look plaque")
        assert out.startswith("This entire world has been integrated")
        assert out.endswith("ROM enhancements by Alander.\n")
    finally:
        _gone(pc)


def test_look_extra_description_matches_by_word_prefix(booted_world):
    """db.c get_extra_descr (2052-2060) uses is_name. The port matched any
    substring of the keyword, so "look laq" read the plaque."""
    pc = make_pc(name="Auditlaq", room_vnum=TEMPLE)
    try:
        assert run(pc, "look laq") == "You do not see that here.\n"
        assert run(pc, "look pla").startswith("This entire world")
    finally:
        _gone(pc)


def test_look_room_object_counts_extra_descr_and_name_separately(booted_world):
    """Stock 1149-1177: the room loop has no `else continue`, so an object
    whose extra description and name both match counts twice: with one
    scimitar on the floor, "look 2.scimitar" shows its description. The
    carried loop (1117-1147) does continue, so the same scimitar carried
    counts once."""
    pc = make_pc(name="Auditscim", room_vnum=ROOM)
    floor = spawn_item(SCIMITAR, _room(ROOM))
    try:
        assert run(pc, "look 2.scimitar") == floor.description + "\n"
        floor.extract()
        spawn_item(SCIMITAR, pc)
        assert run(pc, "look 2.scimitar") == "You only see one scimitar here.\n"
    finally:
        _gone(pc)


# --- do_examine (act_info.c 1247-1310) ---------------------------------------


def test_examine_container_looks_in_the_whole_argument(booted_world):
    """Stock 1304: sprintf(buf, "in %s", argument), the whole argument with
    its quotes. The port used the first word only, so "examine 'big bag'"
    looked in the first "big" item."""
    pc = make_pc(name="Auditexam", room_vnum=ROOM)
    bag = spawn_item(BAG, pc)
    bag.name = "big bag"
    sword = spawn_item(SWORD, pc)  # newer, so "big" alone finds the sword
    sword.name = "big sword"
    try:
        out = run(pc, "examine 'big bag'")
        assert "That is not a container." not in out
        holder = bag.short_descr[0].upper() + bag.short_descr[1:]  # act() raises $p
        assert out.endswith("%s holds:\n     Nothing.\n" % holder)
    finally:
        _gone(pc)


# --- do_exits (act_info.c 1317-1377) -----------------------------------------


@pytest.mark.parametrize("arg", ["", "auto"])
def test_exits_skip_an_exit_with_no_room(booted_world, arg):
    """Stock 1341-1344 skips an exit whose to_room is NULL. The port showed
    such an exit to immortals as " #dir#"."""
    broken = None
    for room in instance.rooms.values():
        if any(ex and ex.is_broken for ex in room.exit):
            broken = room
            break
    assert broken is not None
    imm = make_pc(name="Auditexits", room_vnum=broken.vnum, level=60)
    try:
        out = run(imm, ("exits " + arg).strip())
        assert "#" not in out
    finally:
        _gone(imm)


# --- do_score (act_info.c 1402-1621) -----------------------------------------


def test_score_hours_use_the_game_clock(booted_world, monkeypatch):
    """Stock 1412: (played + (current_time - logon)) / 3600, on the game
    clock. The port read the wall clock."""
    monkeypatch.setattr(merc, "current_time", 1_000_000)
    pc = make_pc(name="Auditscore", room_vnum=ROOM)
    pc.played = 0
    pc.logon = 1_000_000 - 7200
    try:
        assert "years old (2 hours).\n" in run(pc, "score")
    finally:
        _gone(pc)


def test_switched_npc_score_does_not_crash(booted_world, discord):
    """Stock do_score works for an NPC (get_age is a macro on any char). The
    port called Pc.get_age and read played/logon, which an Npc lacks."""
    imm = make_pc(name="Auditswscore", room_vnum=ROOM, level=60)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    try:
        _switch(imm, mob)
        out = _mob_run(imm, mob, "score")
        assert out.startswith("You are zzauditmob, level %d, 17 years old" % mob.level)
        assert "Race: " in out
        assert discord.drain() == []
    finally:
        if mob.desc is not None:
            _mob_run(imm, mob, "return")
        _gone(mob, imm)


# --- do_time (act_info.c 1683-1713) ------------------------------------------


def test_time_keeps_stocks_ctime_newlines(booted_world, monkeypatch):
    """Stock 1706-1709: str_boot_time and ctime() both end in a newline, so
    stock prints a blank line after the boot time and the period on a line
    of its own. The time is the game clock (current_time), and the boot
    time is the clock as boot stamped it (merc.boot_time)."""
    monkeypatch.setattr(merc, "current_time", 1_000_000)
    monkeypatch.setattr(merc, "boot_time", 999_000)
    pc = make_pc(name="Audittime", room_vnum=ROOM)
    try:
        out = run(pc, "time")
        assert out.split("\n", 1)[1] == (
            "ROM started up at %s\n\nThe system time is %s\n.\n"
            % (time.ctime(999_000), time.ctime(1_000_000))
        )
    finally:
        _gone(pc)


# --- do_who (act_info.c 1892-2080) -------------------------------------------


@pytest.mark.parametrize(
    "arg,shown",
    [
        ("c", "Auditwhocler"),  # class_lookup: "c" is cleric, not "clan"
        ("mag", "Auditwhomage"),  # class_lookup takes a prefix
        ("e", "Auditwhoelf"),  # race_lookup takes a prefix
        ("lon", "Auditwhoclan"),  # clan_lookup takes a prefix
        ("-1", "Auditwhomage"),  # is_number takes a sign: level -1..60
    ],
)
def test_who_lookups_take_prefixes(booted_world, monkeypatch, arg, shown):
    """Stock 1938-1999: is_number allows a sign, and class_lookup,
    race_lookup and clan_lookup (handler.c 116/237, lookup.c 52) match a
    prefix. The port wanted digits and exact names."""
    cleric = make_pc(name="Auditwhocler", guild="cleric", room_vnum=ROOM)
    mage = make_pc(name="Auditwhomage", guild="mage", room_vnum=ROOM)
    elf = make_pc(name="Auditwhoelf", race="elf", room_vnum=ROOM)
    clan = make_pc(name="Auditwhoclan", room_vnum=ROOM)
    clan.clan = "loner"
    everyone = (cleric, mage, elf, clan)
    monkeypatch.setattr(merc, "descriptor_list", [_playing(c) for c in everyone])
    try:
        out = run(cleric, "who " + arg)
        assert "That's not a valid race, class, or clan." not in out
        assert shown in out
    finally:
        _gone(*everyone)


# --- do_count (act_info.c 2082-2104) -----------------------------------------


def test_count_sees_the_switched_body(booted_world, monkeypatch):
    """Stock 2091: can_see(ch, d->character), the body in use. The port
    tested the original, so a wizi immortal switched into a visible mob
    was not counted."""
    viewer = make_pc(name="Auditcountv", room_vnum=ROOM)
    imm = make_pc(name="Auditcounti", room_vnum=TEMPLE, level=60)
    imm.invis_level = 60
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    monkeypatch.setattr(merc, "descriptor_list", [_playing(viewer), _playing(mob, imm)])
    # do_count keeps max_on (stock's file global); put it back afterwards.
    shim = interp.cmd_table["count"].do_fun
    func = shim.__closure__[shim.__code__.co_freevars.index("func")].cell_contents
    monkeypatch.setitem(func.__globals__, "max_on", 0)
    try:
        assert run(viewer, "count").startswith("There are 2 characters on")
    finally:
        _gone(viewer, imm, mob)


# --- do_equipment (act_info.c 2115-2145) -------------------------------------


def test_equipment_lists_in_wear_order(booted_world):
    """Stock 2123 walks iWear 0..MAX_WEAR: the shield (11) sits between the
    arms (10) and about body (12)."""
    pc = make_pc(name="Auditequip", room_vnum=ROOM, level=20)
    try:
        _dress(pc)
        assert run(pc, "equipment") == "You are using:\n" + "".join(_worn_lines(pc))
    finally:
        _gone(pc)


# --- do_compare (act_info.c 2149-2245) ---------------------------------------


def test_compare_light_with_worn_light_is_not_comparable(booted_world):
    """Stock 2177-2181 needs a shared wear flag other than ITEM_TAKE. A stock
    light's wear flags are just "take" (it is worn by item type), so a worn
    torch is not comparable. The port's slot set holds "light" for lights."""
    pc = make_pc(name="Auditcomp", room_vnum=ROOM)
    spawn_item(TORCH, pc)
    run(pc, "wear torch")
    spawn_item(LANTERN, pc)
    try:
        assert run(pc, "compare lantern") == "You aren't wearing anything comparable.\n"
    finally:
        _gone(pc)


def test_compare_armor_with_worn_armor(booted_world):
    """Guard: armor sharing a wear slot still compares (stock 2217-2220)."""
    pc = make_pc(name="Auditcomparm", room_vnum=ROOM, level=20)
    spawn_item(SHIELD, pc)
    run(pc, "wear shield")
    spawn_item(3116, pc)  # a large metal shield
    try:
        out = run(pc, "compare large")
        assert out == "A large metal shield looks better than a small metal shield.\n"
    finally:
        _gone(pc)


# --- do_where (act_info.c 2257-2316) -----------------------------------------


def test_where_lists_the_body_not_the_switched_original(booted_world, monkeypatch):
    """Stock 2274-2275: victim = d->character, and an NPC is skipped. The
    port listed the switched immortal's original body."""
    viewer = make_pc(name="Auditwherev", room_vnum=ROOM)
    imm = make_pc(name="Auditwherei", room_vnum=TEMPLE, level=60)
    mob = spawn_mob(CITYGUARD, _room(ROOM))
    monkeypatch.setattr(merc, "descriptor_list", [_playing(mob, imm)])
    try:
        assert run(viewer, "where") == "Players near you:\nNone\n"
    finally:
        _gone(viewer, imm, mob)


def test_where_name_matches_by_word_prefix(booted_world):
    """Stock 2302: is_name(arg, victim->name). The port matched any
    substring, so "where uard" found a cityguard."""
    viewer = make_pc(name="Auditwhereuard", room_vnum=ROOM)
    try:
        assert run(viewer, "where uard") == "You didn't find any uard.\n"
    finally:
        _gone(viewer)


def test_where_name_finds_the_newest_match(booted_world):
    """Stock 2295 walks char_list, newest first, and stops at the first
    match. The port walked oldest first."""
    viewer = make_pc(name="Auditwherenew", room_vnum=ROOM)
    older = spawn_mob(CITYGUARD, _room(ROOM))
    older.name, older.short_descr = "zzwhere", "the older zz"
    newer = spawn_mob(CITYGUARD, _room(ROOM))
    newer.name, newer.short_descr = "zzwhere", "the newer zz"
    try:
        out = run(viewer, "where zzwhere")
        assert out == "%-28s %s\n" % ("the newer zz", _room(ROOM).name)
    finally:
        _gone(viewer, older, newer)


# --- do_description (act_info.c 2412-2486) -----------------------------------


def test_description_minus_removes_the_last_line(booted_world):
    """Stock 2421-2460 cuts the description after its second-to-last line
    end, and clears it when only one line is left. The port only dropped
    the final newline."""
    pc = make_pc(name="Auditdescm", room_vnum=ROOM)
    pc.description = "line one\nline two\n"
    try:
        assert run(pc, "description -") == "Your description is:\nline one\n"
        assert pc.description == "line one\n"
        assert run(pc, "description -") == "Description cleared.\n"
        assert pc.description == ""
        assert run(pc, "description -") == "No lines left to remove.\n"
        # Only "string desc" leaves a description with no final line end
        # (area text keeps its own; Task 16). Stock then takes the last
        # line end found as the final one, and "+" runs on after the text.
        pc.description = "line one\nline two"
        assert run(pc, "description -") == "Description cleared.\n"
        pc.description = "line one\nline two\nline three"
        assert run(pc, "description -") == "Your description is:\nline one\n"
        pc.description = "line one\nline two"
        run(pc, "description + line three")
        assert pc.description == "line one\nline twoline three\n"
    finally:
        _gone(pc)


def test_description_plus_checks_only_the_old_length(booted_world):
    """Stock 2471 checks strlen(buf) >= 1024 before it appends, where buf is
    the old description with "\\n\\r" line ends. The port added the new
    text to the count and counted one byte per line end."""
    pc = make_pc(name="Auditdescp", room_vnum=ROOM)
    try:
        pc.description = "x" * 1000 + "\n"  # stock length 1002
        run(pc, "description + " + "y" * 40)
        assert pc.description == "x" * 1000 + "\n" + "y" * 40 + "\n"
        pc.description = "abc\n" * 250  # 1000 here, 1250 in stock
        assert run(pc, "description + z") == "Description too long.\n"
    finally:
        _gone(pc)


def test_description_shows_empty_text_not_none(booted_world):
    """Stock 2484: ch->description is never NULL (it is "" when empty), so
    stock prints nothing after the header, never "(None).". """
    pc = make_pc(name="Auditdesce", room_vnum=ROOM)
    pc.description = ""
    try:
        assert run(pc, "description") == "Your description is:\n"
    finally:
        _gone(pc)


# --- do_practice (act_info.c 2516-2622) --------------------------------------


def test_practice_picks_a_known_skill_by_prefix(booted_world):
    """Stock 2580 uses find_spell, which prefers a prefix match the player
    knows. The port took the first prefix match ("demonfire")."""
    pc = make_pc(name="Auditprac", room_vnum=GUILD, level=30)
    pc.learned = {"dirt kicking": 40}
    pc.practice = 5
    try:
        out = run(pc, "practice d")
        assert out == "You practice dirt kicking.\n"
        assert pc.learned["dirt kicking"] > 40
    finally:
        _gone(pc)


def test_practice_unlearned_skill_does_not_crash(booted_world):
    """Stock learned[sn] is 0 for a skill never learned: "You can't
    practice that.". The port indexed its learned dict and raised
    KeyError."""
    pc = make_pc(name="Auditpracx", room_vnum=GUILD, level=30)
    pc.learned = {}
    pc.practice = 5
    try:
        assert run(pc, "practice dirt") == "You can't practice that.\n"
        assert pc.practice == 5
    finally:
        _gone(pc)


# --- do_wimpy (act_info.c 2629-2658) -----------------------------------------


@pytest.mark.parametrize(
    "arg,expected",
    [
        ("abc", "Wimpy set to 0 hit points.\n"),
        ("12abc", "Wimpy set to 12 hit points.\n"),
        ("+12", "Wimpy set to 12 hit points.\n"),
    ],
)
def test_wimpy_reads_its_number_with_atoi(booted_world, arg, expected):
    """Stock 2640: wimpy = atoi(arg). A word reads as 0, and digits stop at
    the first non-digit. The port refused anything but digits with a
    message stock never sends."""
    pc = make_pc(name="Auditwimpy", room_vnum=ROOM)
    pc.max_hit = 100
    try:
        assert run(pc, "wimpy " + arg) == expected
    finally:
        _gone(pc)


# --- do_password (act_info.c 2662-2755) --------------------------------------


def test_password_length_is_checked_before_hashing(booted_world, monkeypatch):
    """Stock 2729 checks strlen(arg2) < 5 on the typed password. The port
    hashed arg2 first, and a hash is never short, so any length passed."""
    monkeypatch.setattr(settings, "ENCRYPT_PASSWORD", True)
    pc = make_pc(name="Auditpass", room_vnum=ROOM)
    old = hashlib.sha512("oldpass".encode()).hexdigest()
    pc.pwd = old
    try:
        out = run(pc, "password oldpass abc")
        assert out == "New password must be at least five characters long.\n"
        assert pc.pwd == old
    finally:
        _gone(pc)
