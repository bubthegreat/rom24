"""Wave 3, Task 18: function-by-function audit of stock skills.c, healer.c,
scan.c, flags.c, interp.c, lookup.c, tables.c, alias.c, and the parts of
comm.c outside the nanny.

Each test pins one divergence the audit found against the stock C in
.superpowers/ref/rom24b6/src/. The audit table is
docs/superpowers/audits/2026-10-09-skills_interp_comm-audit.md.

RNG is pinned by monkeypatching game_utils.number_range where a roll
decides the outcome.
"""

import pytest
from helpers import _room, make_pc, run, spawn_mob

from rom24 import game_utils, instance, merc
from rom24.flags import ActFlag, AffectFlag, CommFlag, ExitFlag, PlrFlag

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
CITYGUARD = 3068


def _gone(*things):
    for thing in things:
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            if thing.instance_id in instance.items:
                thing.extract()
        elif thing.instance_id in instance.characters:
            thing.fighting = None
            thing.extract(True)


# --- interp.c number_argument (663-683) and mult_argument (687-709) --------


@pytest.mark.parametrize(
    "argument, expected",
    [
        ("2.guard", (2, "guard")),
        ("-1.guard", (-1, "guard")),  # atoi("-1")
        ("all.x", (0, "x")),  # atoi("all") is 0
        (".x", (0, "x")),  # atoi("") is 0
        ("2abc.x", (2, "x")),  # atoi stops at the first non-digit
        ("+3.x", (3, "x")),
        ("1.2.x", (1, "2.x")),  # the first dot splits
        ("x", (1, "x")),  # no dot: 1 and the whole argument
        ("", (1, "")),
    ],
)
def test_number_argument_reads_the_number_with_atoi(argument, expected):
    assert game_utils.number_argument(argument) == expected


@pytest.mark.parametrize(
    "argument, expected",
    [
        ("5*torch", (5, "torch")),
        ("+5*torch", (5, "torch")),  # atoi("+5")
        ("-2*torch", (-2, "torch")),
        ("x*torch", (0, "torch")),
        ("3a*torch", (3, "torch")),
        ("torch", (1, "torch")),
        ("", (1, "")),
    ],
)
def test_mult_argument_reads_the_number_with_atoi(argument, expected):
    assert game_utils.mult_argument(argument) == expected


def test_all_dot_and_negative_numbers_find_no_character(booted_world, discord):
    """handler.c get_char_room counts matches from 1, so number 0 (all.x)
    and -1 never match. The port read both as 1 and found the first one."""
    room = _room(ROOM)
    pc = make_pc(name="Numarg", room_vnum=ROOM)
    guard = spawn_mob(CITYGUARD, room)
    try:
        assert pc.get_char_room("1.cityguard") is guard
        assert pc.get_char_room("all.cityguard") is None
        assert pc.get_char_room("-1.cityguard") is None
        assert run(pc, "look all.cityguard") == "You do not see that here.\n"
        assert discord.drain() == []
    finally:
        _gone(guard, pc)


# --- interp.c interpret (367-511) and check_social (528-635) ---------------


class _Snooper:
    """A descriptor that snoops: it keeps what interpret writes to it."""

    def __init__(self):
        self.text = []

    def send(self, text):
        self.text.append(text)


def test_check_social_takes_the_first_social_that_matches(booted_world, discord):
    """interp.c 536-543 breaks on the FIRST social whose name starts with
    the typed word. "sm" is smile (social.are order); the port kept the
    last one, smirk."""
    pc = make_pc(name="Socfirst", room_vnum=ROOM)
    try:
        assert run(pc, "sm") == "You smile happily.\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_mob_can_use_a_social(booted_world, discord):
    """Stock interpret calls check_social for every character, NPCs too
    (force, order, switch). The port's Npc.interpret said "Huh?"."""
    room = _room(ROOM)
    pc = make_pc(name="Socwatch", room_vnum=ROOM)
    guard = spawn_mob(CITYGUARD, room)
    try:
        guard.interpret("smile")
        assert "The cityguard smiles happily.\n" in pc.captured
        assert discord.drain() == []
    finally:
        _gone(guard, pc)


def test_an_unknown_command_is_logged_under_logall(booted_world, discord, monkeypatch, caplog):
    """interp.c 437-445: with fLogAll (or PLR_LOG) the line is logged
    before the social check, so a word that is no command is logged too.
    The port logged only a command it found."""
    from rom24 import settings

    pc = make_pc(name="Logall", room_vnum=ROOM)
    monkeypatch.setattr(settings, "LOGALL", True)
    try:
        with caplog.at_level("INFO"):
            run(pc, "xyzzy plugh")
        assert "Log Logall: xyzzy plugh" in caplog.text
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_log_never_command_is_logged_with_an_empty_line(booted_world, discord, caplog):
    """interp.c 434-435: a LOG_NEVER command (password) has its logline
    blanked, but a logged player still logs "Log <name>: ". The port
    skipped the log line."""
    pc = make_pc(name="Lognever", room_vnum=ROOM)
    pc.act |= PlrFlag.LOG
    try:
        # DEBUG too: the port's own trace of each line printed the password.
        with caplog.at_level("DEBUG"):
            run(pc, "password secret1 secret2")
        logs = [r.getMessage() for r in caplog.records if r.getMessage().startswith("Log ")]
        assert logs == ["Log Lognever: "]
        assert "secret1" not in caplog.text
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_snooper_does_not_see_a_password_line(booted_world, discord):
    """interp.c 447-452 writes the logline to the snooper, and a LOG_NEVER
    command's logline is blank. The port wrote the whole line, password
    and all."""
    pc = make_pc(name="Snooped", room_vnum=ROOM)
    snooper = _Snooper()
    pc.desc.snoop_by = snooper
    try:
        run(pc, "password secret1 secret2")
        assert "".join(snooper.text) == "% \n"
        snooper.text.clear()
        run(pc, "say hi")
        assert "".join(snooper.text) == "% say hi\n"
        assert discord.drain() == []
    finally:
        pc.desc.snoop_by = None
        _gone(pc)


def test_a_switched_mob_line_is_snooped_and_logged(booted_world, discord, monkeypatch, caplog):
    """Stock interpret logs and snoops for an NPC as for a player: a
    switched immortal's mob has a descriptor that can be snooped. The
    port's Npc.interpret did neither."""
    from rom24 import settings

    room = _room(ROOM)
    imm = make_pc(name="Switchlog", room_vnum=ROOM, level=60)
    guard = spawn_mob(CITYGUARD, room)
    guard.name = "zzswitchmob"
    snooper = _Snooper()
    try:
        assert run(imm, "switch zzswitchmob") == "Ok.\n"
        guard.desc.snoop_by = snooper
        monkeypatch.setattr(settings, "LOGALL", True)
        with caplog.at_level("INFO"):
            guard.interpret("smile")
        assert "Log zzswitchmob: smile" in caplog.text
        assert "".join(snooper.text) == "% smile\n"
        assert discord.drain() == []
    finally:
        if guard.desc is not None:
            guard.desc.snoop_by = None
            guard.interpret("return")
        _gone(guard, imm)


def test_an_unknown_command_says_huh_with_detailed_invalid_commands_off(booted_world, discord, monkeypatch):
    """The port's DETAILED_INVALID_COMMANDS toggle (an owner decision, wave-4
    backlog). With it off, interp.c 460 "Huh?" is printed."""
    from rom24 import settings

    monkeypatch.setattr(settings, "DETAILED_INVALID_COMMANDS", False)
    pc = make_pc(name="Huhoff", room_vnum=ROOM)
    try:
        assert run(pc, "xyzzy") == "Huh?\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- interp.c do_commands (747-769) and do_wizhelp (771-795) ---------------


def _listed(text):
    return text.split()


def _columns(names):
    """do_commands' layout: "%-12s" each, a newline after every sixth."""
    text = ""
    for i, name in enumerate(names, 1):
        text += "%-12s" % name
        if i % 6 == 0:
            text += "\n"
    if len(names) % 6:
        text += "\n"
    return text


def _stock_order(predicate):
    from rom24 import interp

    stock = [n for n in interp.command_order if interp.cmd_table.get(n) and predicate(interp.cmd_table[n])]
    extra = [n for n, c in interp.cmd_table.items() if c is not None and n not in interp.command_order and predicate(c)]
    return stock + extra


def test_commands_lists_in_stock_table_order(booted_world, discord):
    """do_commands walks cmd_table in stock order (cast, auction, buy,
    channels, ...). The port walked its own table, which is in pack load
    order. Port-only commands follow the stock ones."""
    pc = make_pc(name="Cmdorder", room_vnum=ROOM)
    try:
        trust = pc.trust
        expected = _stock_order(lambda c: c.level < merc.LEVEL_HERO and c.level <= trust and c.show)
        out = run(pc, "commands")
        assert out == _columns(expected)
        assert _listed(out)[:6] == ["cast", "auction", "buy", "channels", "exits", "get"]
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_wizhelp_lists_in_stock_table_order(booted_world, discord):
    pc = make_pc(name="Wizorder", room_vnum=ROOM, level=60)
    try:
        trust = pc.trust
        expected = _stock_order(lambda c: merc.LEVEL_HERO <= c.level <= trust and c.show)
        out = run(pc, "wizhelp")
        assert out == _columns(expected)
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- skills.c do_spells (255-371) and do_skills (373-489) -----------------


def _levels(text):
    import re

    return [int(n) for n in re.findall(r"Level +(\d+):", text)]


def test_spells_lists_levels_in_order_with_stock_columns(booted_world, discord):
    """do_spells fills spell_list[level] and prints levels 0 to LEVEL_HERO in
    order. The port printed them in the order each level was first seen in
    the skill table (acid blast 28 before armor 7). Its "n/a" column also
    had two spaces; stock has "%-18s n/a      "."""
    from rom24 import const

    pc = make_pc(name="Spellord", guild="mage", room_vnum=ROOM, level=10)
    pc.learned = {"acid blast": 75, "armor": 75, "magic missile": 75}
    try:

        def mana(name):
            sk = const.skill_table[name]
            return max(sk.min_mana, 100 // (2 + pc.level - sk.skill_level["mage"]))

        expected = (
            "\nLevel  1: "
            + "%-18s  %3d mana  " % ("magic missile", mana("magic missile"))
            + "\nLevel  7: "
            + "%-18s  %3d mana  " % ("armor", mana("armor"))
            + "\nLevel 28: "
            + "%-18s n/a      " % "acid blast"
            + "\n"
        )
        assert run(pc, "spells all") == expected
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_skills_lists_levels_in_order(booted_world, discord):
    pc = make_pc(name="Skillord", guild="warrior", room_vnum=ROOM, level=20)
    pc.learned = {"bash": 75, "dodge": 60, "kick": 50, "parry": 40, "second attack": 30}
    try:
        out = run(pc, "skills")
        assert _levels(out) == [1, 5, 8, 13]
        assert out.startswith("\nLevel  1: " + "%-18s %3d%%      " % ("bash", 75) + "%-18s %3d%%      " % ("parry", 40))
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize("command", ["spells", "skills"])
@pytest.mark.parametrize(
    "argument, message",
    [
        ("-5", "Levels must be between 1 and 51.\n"),  # is_number takes a sign
        ("+", "Levels must be between 1 and 51.\n"),  # is_number("+"), atoi 0
        ("5 -3", "Levels must be between 1 and 51.\n"),
        ("²", "Arguments must be numerical or all.\n"),  # isdigit, not is_number
        ("x", "Arguments must be numerical or all.\n"),
    ],
)
def test_spells_and_skills_read_levels_with_is_number_and_atoi(booted_world, discord, command, argument, message):
    """skills.c 272-310: is_number (a sign is allowed) and atoi. The port
    used str.isdigit and int(): "-5" said "Arguments must be numerical",
    and "²" (a Unicode digit) raised ValueError."""
    pc = make_pc(name="Lvlarg", guild="mage", room_vnum=ROOM, level=10)
    try:
        assert run(pc, "%s %s" % (command, argument)) == message
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- skills.c: a skill at 0 is not known (learned[sn] == 0) ----------------


def test_a_skill_at_zero_is_not_listed_by_skills_or_spells(booted_world, discord):
    """do_skills and do_spells list a skill only when learned[sn] > 0. sset
    can store 0; the port tested only that the name was in the dict."""
    pc = make_pc(name="Zeroskill", guild="mage", room_vnum=ROOM, level=10)
    pc.learned = {"magic missile": 0, "dodge": 0}
    try:
        assert run(pc, "spells") == "No spells found.\n"
        assert run(pc, "skills") == "No skills found.\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_gain_trains_a_skill_at_zero(booted_world, discord):
    """do_gain tests !learned[sn] (skills.c 110, 216): a skill at 0 is
    listed and can be gained. The port said "You already know that skill!"."""
    room = _room(ROOM)
    pc = make_pc(name="Zerogain", guild="warrior", room_vnum=ROOM, level=10)
    trainer = spawn_mob(CITYGUARD, room)
    trainer.act |= ActFlag.GAIN
    pc.learned = {"bash": 0}
    pc.train = 10
    try:
        assert "bash " in run(pc, "gain list")
        assert run(pc, "gain bash") == "The cityguard trains you in the art of bash\n"
        assert pc.learned["bash"] == 1
        assert pc.train == 6
        assert discord.drain() == []
    finally:
        _gone(trainer, pc)


def test_group_add_learns_a_skill_at_zero(booted_world, discord):
    """skills.c group_add 1021: `if (learned[sn] == 0)` learns it and, with
    deduct, adds its cost."""
    pc = make_pc(name="Zerogroup", guild="warrior", room_vnum=ROOM, level=10)
    pc.learned = {"bash": 0}
    pc.points = 0
    try:
        pc.group_add("bash", True)
        assert pc.learned["bash"] == 1
        assert pc.points == 4
    finally:
        _gone(pc)


def test_list_group_costs_lists_a_skill_at_zero(booted_world, discord):
    from rom24 import world_classes

    pc = make_pc(name="Zerocost", guild="warrior", room_vnum=ROOM, level=1)
    pc.gen_data = world_classes.Gen()
    pc.learned = {"bash": 0}
    try:
        pc.list_group_costs()
        assert "%-18s %-5d " % ("bash", 4) in "".join(pc.captured)
    finally:
        pc.gen_data = None
        _gone(pc)


def test_check_improve_skips_a_skill_at_zero(booted_world, discord, monkeypatch):
    """skills.c check_improve 917: learned[sn] == 0 is "not known"."""
    pc = make_pc(name="Zeroimprove", guild="warrior", room_vnum=ROOM, level=10)
    pc.learned = {"bash": 0}
    # Were the guard gone, both rolls would let it improve: number_range(1,
    # 1000) (skills.c 929) and number_percent() (skills.c 937).
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: a)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)
    try:
        pc.check_improve("bash", True, 1)
        assert pc.learned["bash"] == 0
        assert pc.captured == []
    finally:
        _gone(pc)


# --- skills.c list_group_chosen (561-623) and exp_per_level (625-655) -----


def test_list_group_chosen_headers_end_in_newline_carriage_return(booted_world, discord):
    """The header's last field is "%-5s" of "cp\\n\\r" (4 characters), so
    one space follows the line break. The port used "cp\\n" and printed
    two."""
    from rom24 import world_classes

    pc = make_pc(name="Chosen", guild="warrior", room_vnum=ROOM, level=1)
    pc.gen_data = world_classes.Gen()
    try:
        pc.list_group_chosen()
        header = "%-18s %-5s %-18s %-5s %-18s %-5s" % ("group", "cp", "group", "cp", "group", "cp\n\r")
        assert pc.captured[0] == header
        assert header.endswith("cp\n\r ")
    finally:
        pc.gen_data = None
        _gone(pc)


@pytest.mark.parametrize(
    "race, guild, expected",
    [
        ("human", "warrior", 1000),
        ("elf", "cleric", 1000),  # 1000 * (125 / 100), integer division
        ("dwarf", "mage", 1000),  # 150 / 100 is 1
        ("giant", "mage", 2000),  # 200 / 100 is 2
    ],
)
def test_exp_per_level_under_40_points_divides_first(booted_world, race, guild, expected):
    """skills.c 633-635: `1000 * (class_mult ? class_mult/100 : 1)`. The
    port computed 1000 * class_mult / 100 (1250 for an elf cleric)."""
    pc = make_pc(name="Expless", race=race, guild=guild, room_vnum=ROOM, level=1)
    try:
        assert pc.exp_per_level(30) == expected
    finally:
        _gone(pc)


# --- healer.c do_heal (41-196) ---------------------------------------------


def test_heal_price_list_is_stocks_text_with_its_tabs(booted_world, discord):
    """healer.c 67-78: four lines of the price list hold a tab
    ("healing spell\\t      50 gold"). The port had spaces."""
    room = _room(ROOM)
    pc = make_pc(name="Healist", room_vnum=ROOM)
    healer = spawn_mob(CITYGUARD, room)
    healer.act |= ActFlag.HEALER
    try:
        assert run(pc, "heal") == (
            "The cityguard says 'I offer the following spells:'\n"
            "  light: cure light wounds      10 gold\n"
            "  serious: cure serious wounds  15 gold\n"
            "  critic: cure critical wounds  25 gold\n"
            "  heal: healing spell\t      50 gold\n"
            "  blind: cure blindness         20 gold\n"
            "  disease: cure disease         15 gold\n"
            "  poison:  cure poison\t      25 gold\n"
            "  uncurse: remove curse\t      50 gold\n"
            "  refresh: restore movement      5 gold\n"
            "  mana:  restore mana\t      10 gold\n"
            " Type heal <type> to be healed.\n"
        )
        assert discord.drain() == []
    finally:
        _gone(healer, pc)


# --- scan.c do_scan (48-94) ------------------------------------------------


@pytest.mark.parametrize("word", ["nosuchthing", "no", "ea", "sx", "dow", "x"])
def test_scan_takes_only_a_whole_direction_word(booted_world, discord, word):
    """scan.c 70-76: str_cmp against "n"/"north" and so on; anything else
    is "Which way do you want to scan?". The port took any word that
    started with n, e, s, w, u or d."""
    pc = make_pc(name="Scanword", room_vnum=ROOM)
    try:
        assert run(pc, "scan %s" % word) == "Which way do you want to scan?\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize(
    "word", ["n", "north", "NORTH", "e", "east", "s", "south", "w", "west", "u", "up", "d", "down"]
)
def test_scan_takes_each_direction_word(booted_world, discord, word):
    pc = make_pc(name="Scandir", room_vnum=ROOM)
    try:
        out = run(pc, "scan %s" % word)
        assert out.startswith("You peer intently ")
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- flags.c do_flag (43-249) ----------------------------------------------


def test_flag_operator_takes_its_whole_word(booted_world, discord):
    """flags.c 55-58: when the next word starts with + - or =, one_argument
    takes that whole word. So "+holylight" is eaten, nothing is left, and
    stock says "Which flags do you wish to change?". The port took only
    the operator character and set the flag."""
    imm = make_pc(name="Flagger", room_vnum=ROOM, level=60)
    vict = make_pc(name="Flagvict", room_vnum=ROOM, level=10)
    try:
        assert run(imm, "flag char flagvict plr +holylight") == "Which flags do you wish to change?\n"
        assert not vict.act & PlrFlag.HOLYLIGHT
        assert run(imm, "flag char flagvict plr + holylight") == ""
        assert vict.act & PlrFlag.HOLYLIGHT
        # holylight is not settable (tables.c plr_flags): once on, it stays.
        assert run(imm, "flag char flagvict plr - holylight") == ""
        assert vict.act & PlrFlag.HOLYLIGHT
        # permit is settable; "-x" is the operator word, "permit" the flag.
        assert run(imm, "flag char flagvict plr + permit") == ""
        assert vict.act & PlrFlag.PERMIT
        assert run(imm, "flag char flagvict plr -x permit") == ""
        assert not vict.act & PlrFlag.PERMIT
        assert discord.drain() == []
    finally:
        _gone(vict, imm)


# --- alias.c do_alias (104-205), do_unalias (208-271), substitute_alias -----


def test_alias_limit_is_five(booted_world, discord):
    """merc.h MAX_ALIAS is 5; the port allowed 10."""
    pc = make_pc(name="Aliasfive", room_vnum=ROOM)
    try:
        for i in range(5):
            assert run(pc, "alias a%d say %d" % (i, i)) == "a%d is now aliased to 'say %d'.\n" % (i, i)
        assert run(pc, "alias a5 say 5") == "Sorry, you have reached the alias limit.\n"
        assert list(pc.alias) == ["a0", "a1", "a2", "a3", "a4"]
        # A redefinition still works at the limit.
        assert run(pc, "alias a4 say four") == "a4 is now realiased to 'say four'.\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_pfile_keeps_at_most_five_aliases(booted_world):
    """save.c fread_char 776-781 skips an Alias line past MAX_ALIAS."""
    from rom24 import handler_pc

    pc = make_pc(name="Aliasmany", room_vnum=ROOM)
    pc.alias = {"a%d" % i: "say %d" % i for i in range(7)}
    pc.save()
    pc.extract(True)
    loaded = handler_pc.Pc.load("Aliasmany")
    _room(ROOM).put(loaded)
    try:
        assert list(loaded.alias) == ["a0", "a1", "a2", "a3", "a4"]
    finally:
        _gone(loaded)


def test_alias_smashes_tildes(booted_world, discord):
    """alias.c 111: smash_tilde(argument) before anything else."""
    pc = make_pc(name="Aliastilde", room_vnum=ROOM)
    try:
        assert run(pc, "alias x~y say a~b") == "x-y is now aliased to 'say a-b'.\n"
        assert pc.alias == {"x-y": "say a-b"}
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_alias_and_unalias_work_on_the_switched_immortals_list(booted_world, discord):
    """alias.c 113-116 and 216-219: rch is desc->original while switched,
    so a switched immortal reads and changes its own aliases. The port's
    do_alias returned for the mob, and do_unalias read the mob's list."""
    room = _room(ROOM)
    imm = make_pc(name="Aliasimm", room_vnum=ROOM, level=60)
    mob = spawn_mob(CITYGUARD, room)
    mob.name = "zzaliasmob"
    try:
        assert run(imm, "switch zzaliasmob") == "Ok.\n"
        start = len(imm.captured)
        mob.interpret("alias zz say hi")
        assert imm.alias == {"zz": "say hi"}
        mob.interpret("alias")
        mob.interpret("unalias zz")
        out = "".join(imm.captured[start:])
        assert out == ("zz is now aliased to 'say hi'.\nYour current aliases are:\n    zz:  say hi\nAlias removed.\n")
        assert imm.alias == {}
        assert discord.drain() == []
    finally:
        if mob.desc is not None:
            mob.interpret("return")
        _gone(mob, imm)


def test_substitute_alias_needs_the_alias_at_the_start_of_the_line(booted_world, discord):
    """alias.c 72-74: str_prefix(alias, argument) on the raw line first, so
    a quoted first word ("'x' there") is no alias. The port matched the
    first word as one_argument reads it, quotes stripped."""
    from rom24 import handler_game

    pc = make_pc(name="Aliasquote", room_vnum=ROOM)
    pc.desc.character = pc
    pc.alias = {"x": "say hi"}
    try:
        start = len(pc.captured)
        handler_game.substitute_alias(pc.desc, "'x' there")
        out = "".join(pc.captured[start:])
        assert out == "You say 'x' there'\n"
        start = len(pc.captured)
        handler_game.substitute_alias(pc.desc, "X there")
        assert "".join(pc.captured[start:]) == "You say 'hi there'\n"
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_blank_line_runs_the_prefix(booted_world, discord):
    """comm.c read_from_buffer makes a blank line " " (1137-1139), and
    game_loop hands it to substitute_alias, which puts the prefix in
    front: with prefix "say", a blank line is "say  " ("Say what?"). The
    port's con_playing dropped a blank line."""
    from types import SimpleNamespace

    from rom24 import nanny

    pc = make_pc(name="Prefixblank", room_vnum=ROOM)
    pc.prefix = "say"
    d = SimpleNamespace(original=None, character=pc, get_command=lambda: "")
    try:
        start = len(pc.captured)
        nanny.con_playing(d)
        assert "".join(pc.captured[start:]) == "Say what?\n"
        pc.prefix = ""
        start = len(pc.captured)
        nanny.con_playing(d)
        assert "".join(pc.captured[start:]) == ""
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- comm.c, driven through real descriptors --------------------------------


class _FakeSock:
    """Just enough of a socket for TelnetClient: keeps what gets sent."""

    def __init__(self, fileno):
        self.sent = []
        self._fileno = fileno

    def fileno(self):
        return self._fileno

    def send(self, data):
        self.sent.append(data)
        return len(data)

    def close(self):
        pass


@pytest.fixture
def descriptors(monkeypatch):
    """An empty descriptor list for one test, and a way to connect a pc to
    a real TelnetClient in CON_PLAYING, wired the way login wires it."""
    from rom24 import comm, nanny
    from rom24.miniboa.telnet import TelnetClient

    monkeypatch.setattr(merc, "descriptor_list", [])

    def _connect(pc, fileno):
        d = TelnetClient(_FakeSock(fileno), ("127.0.0.1", 4000 + fileno))
        comm.init_descriptor(d)
        d.send_buffer = ""  # drop the greeting
        d.character = pc
        pc.desc = d
        pc.send = d.send
        d.set_connected(nanny.con_playing)
        return d

    return _connect


def _wire(d):
    """What reached d's socket since the last call, "\\r\\n" as "\\n"."""
    text = b"".join(d.sock.sent).decode("cp1252").replace("\r\n", "\n")
    d.sock.sent.clear()
    return text


def _pass(line_for=None):
    """One game-loop pass: an input pass (one queued line per descriptor)
    and an output pass over every descriptor."""
    from rom24 import comm

    for d, line in (line_for or {}).items():
        d.command_list.append(line)
        d.cmd_ready = True
    comm.process_input()
    for d in list(merc.descriptor_list):
        d.socket_send()


def _plain_prompt(*pcs):
    for pc in pcs:
        pc.prompt = "<P> "
        pc.comm |= CommFlag.PROMPT
        pc.comm &= ~CommFlag.COMPACT


def test_output_to_an_idle_player_starts_on_a_new_line(booted_world, discord, descriptors):
    """comm.c write_to_buffer 1471-1476: the first text into an empty
    buffer of a descriptor that read no line this pass gets "\\n\\r" first,
    so it does not run on after the prompt. The port had no such line."""
    alpha = make_pc(name="Idlea", room_vnum=ROOM)
    bravo = make_pc(name="Idleb", room_vnum=ROOM)
    da, db_ = descriptors(alpha, 1), descriptors(bravo, 2)
    _plain_prompt(alpha, bravo)
    try:
        _pass({da: "say hello"})
        assert _wire(da) == "You say 'hello'\n\n<P> "
        assert _wire(db_) == "\nIdlea says 'hello'\n\n<P> "
        assert discord.drain() == []
    finally:
        _gone(alpha, bravo)


def test_a_snooper_sees_the_victims_output(booted_world, discord, descriptors):
    """comm.c process_output 1290-1296: the snooper gets the victim's name,
    "> ", then everything in the victim's buffer. The port showed only the
    victim's input lines."""
    alpha = make_pc(name="Snoopa", room_vnum=ROOM)
    bravo = make_pc(name="Snoopb", room_vnum=ROOM)
    imm = make_pc(name="Snoopimm", room_vnum=3001, level=60)
    da, db_, di = descriptors(alpha, 1), descriptors(bravo, 2), descriptors(imm, 3)
    _plain_prompt(alpha, bravo, imm)
    db_.snoop_by = di
    try:
        _pass({da: "say hello"})
        _pass()
        assert _wire(di) == "\nSnoopb> \nSnoopa says 'hello'\n\n<P> \n<P> "
        assert discord.drain() == []
    finally:
        db_.snoop_by = None
        _gone(alpha, bravo, imm)


def test_bang_repeats_the_last_line(booted_world, discord, descriptors):
    """comm.c read_from_buffer 1189-1196: a line starting with "!" is the
    last line again, and any other line becomes the last line."""
    pc = make_pc(name="Banger", room_vnum=ROOM)
    d = descriptors(pc, 1)
    _plain_prompt(pc)
    try:
        _pass({d: "say hello"})
        _wire(d)
        _pass({d: "!"})
        assert _wire(d) == "You say 'hello'\n\n<P> "
        _pass({d: "!look"})
        assert _wire(d) == "You say 'hello'\n\n<P> "
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize(
    "line, said",
    [
        ("say ca\x01t\x1b", "cat"),  # control characters are dropped
        ("say caf\xe9", "caf"),  # so is anything outside ASCII
        ("say dogx\bs", "dogs"),  # a backspace takes the last character back
        ("\x01say ok", "ok"),
    ],
)
def test_input_keeps_printable_ascii_only(booted_world, discord, descriptors, line, said):
    """comm.c read_from_buffer 1133-1136: a backspace removes the last
    character; only isascii && isprint characters are kept."""
    pc = make_pc(name="Filterer", room_vnum=ROOM)
    d = descriptors(pc, 1)
    _plain_prompt(pc)
    try:
        _pass({d: line})
        assert _wire(d).startswith("You say '%s'\n" % said)
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_line_too_long_is_cut(booted_world, discord, descriptors):
    """comm.c read_from_buffer 1118-1131: past MAX_INPUT_LENGTH - 2 (254)
    characters, "Line too long." goes straight to the socket and the rest
    of the line is dropped."""
    pc = make_pc(name="Longliner", room_vnum=ROOM)
    d = descriptors(pc, 1)
    _plain_prompt(pc)
    line = "say " + "a" * 300
    try:
        _pass({d: line})
        out = _wire(d)
        assert out.startswith("Line too long.\nYou say '%s'\n" % ("a" * 250))
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_twenty_five_repeats_are_logged_as_spam(booted_world, discord, descriptors, caplog):
    """comm.c read_from_buffer 1150-1180: the 25th repeat of a line (more
    than one character, or "!") logs "<host> input spamming!" and resets
    the count."""
    pc = make_pc(name="Spammer", room_vnum=ROOM)
    d = descriptors(pc, 1)
    try:
        with caplog.at_level("INFO"):
            for _ in range(25):
                _pass({d: "say x"})
            assert "input spamming!" not in caplog.text
            _pass({d: "say x"})
            assert caplog.text.count("127.0.0.1 input spamming!") == 1
            for _ in range(30):
                _pass({d: "n"})  # one character: never counted
            assert caplog.text.count("input spamming!") == 1
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_the_login_screen_and_the_motd_say_the_game_runs_in_python(booted_world):
    """Owner's order, 2026-12-17: a player sees that this is the Python
    version, before the name question and again after login. The credits that
    the Diku, Merc and ROM licenses ask for stay on the login screen."""
    line = "Now running in Python, ported from the original C code"
    greeting = merc.greeting_list[0].text
    assert line in greeting
    assert greeting.endswith("By what name do you wish to be known? ")
    for credit in ("Hans Staerfeldt", "Hatchet, Furey, and Kahn", "Russ Taylor"):
        assert credit in greeting
    (motd,) = [row.text for row in merc.help_list if row.keyword.lower() == "motd"]
    assert "* %s.\n" % line in motd


def test_the_greeting_drops_its_leading_dot(booted_world, discord, monkeypatch):
    """comm.c init_descriptor 950-953: a greeting that starts with "." is
    written from its second character (the dot keeps the help loader from
    stripping its leading spaces). The port showed the dot."""
    from rom24 import comm
    from rom24.miniboa.telnet import TelnetClient

    monkeypatch.setattr(merc, "descriptor_list", [])
    greeting = merc.greeting_list[0]
    assert greeting.text.startswith(".")
    d = TelnetClient(_FakeSock(1), ("127.0.0.1", 4001))
    comm.init_descriptor(d)
    try:
        sent = d.send_buffer.replace("\r\n", "\n")
        assert "." + greeting.text[1:20] not in sent
        assert sent.startswith("\n" + greeting.text[1:20])
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


# --- comm.c bust_a_prompt (1317-1453) ---------------------------------------


def _prompt(pc, prompt):
    from rom24 import comm

    pc.prompt = prompt
    start = len(pc.captured)
    comm.bust_a_prompt(pc)
    return "".join(pc.captured[start:])


@pytest.mark.parametrize(
    "prompt, shown",
    [
        ("%h%%%q|", "20% |"),  # "%%" is "%"; an unknown code is " "
        ("%%h", "%h"),  # one pass: "%%" then a plain "h"
        ("a%", "a "),  # a "%" at the end is an unknown code
        ("<%c>", "<\n>"),
    ],
)
def test_prompt_codes_are_read_in_one_pass(booted_world, discord, prompt, shown):
    """bust_a_prompt walks the prompt once; "%%" is "%" and any other code
    is " ". The port replaced known codes one after another, so "%%" stayed
    "%%", an unknown code stayed, and "%%h" became "%" and the hit points."""
    pc = make_pc(name="Prompter", room_vnum=ROOM)
    pc.hit = 20
    try:
        assert _prompt(pc, prompt) == shown
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_prompt_exits_with_no_exit_show_none(booted_world, discord):
    """comm.c 1372-1373 writes "none" with strcat(buf, ...) past the end of
    what is printed, so stock "%e" with no exit shows nothing. The port
    keeps "none" (wave-4 backlog: an owner decision); this pins it."""
    pc = make_pc(name="Promptvoid", room_vnum=1)  # The Void: no exits
    try:
        assert _prompt(pc, "<%e>") == "<none>"
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_prompt_exits_need_a_room_behind_them_even_with_infravision(booted_world, discord, monkeypatch):
    """comm.c 1363-1368: `to_room != NULL && (can_see_room || infrared)`.
    The port's `to_room and can_see_room or infrared` counted an exit to
    nowhere for a character with infravision."""
    from types import SimpleNamespace

    pc = make_pc(name="Promptinfra", room_vnum=1)
    pc.affected_by |= AffectFlag.INFRARED
    nowhere = SimpleNamespace(to_room=None, exit_info=ExitFlag(0))
    monkeypatch.setattr(pc.in_room, "exit", [nowhere, None, None, None, None, None])
    try:
        assert _prompt(pc, "<%e>") == "<none>"
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_prompt_for_a_switched_mob_with_no_prompt_of_its_own(booted_world, discord):
    """Every stock CHAR_DATA has prompt and prefix; a mob's are empty, so
    bust_a_prompt shows the default "<%dhp %dm %dmv> ". The port's Npc has
    no prefix attribute, and the default prompt raised AttributeError."""
    from rom24 import comm

    room = _room(ROOM)
    pc = make_pc(name="Promptmob", room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, room)
    mob.desc = pc.desc
    out = []
    mob.send = out.append
    try:
        assert not getattr(mob, "prompt", None)
        assert not hasattr(mob, "prefix")
        comm.bust_a_prompt(mob)
        assert "".join(out) == "<%dhp %dm %dmv> " % (mob.hit, mob.mana, mob.move)
        assert discord.drain() == []
    finally:
        mob.desc = None
        _gone(mob, pc)


# --- comm.c show_string (2370-2422) -----------------------------------------


@pytest.mark.parametrize(
    "lines, page, pages",
    [
        (7, 3, [(1, 3), (4, 6), (7, 7)]),
        (10, 3, [(1, 3), (4, 6), (7, 9), (10, 10)]),
        (5, 3, [(1, 3), (4, 5)]),
        (3, 3, [(1, 3)]),
    ],
)
def test_every_page_has_the_same_number_of_lines(booted_world, discord, descriptors, lines, page, pages):
    """A port difference (wave 2 ruling, Task 18 fix round 1; wave-4
    backlog item 27): stock show_string's "\n\r" toggle makes every second
    page one line short. The port's text ends lines in "\n", and every
    page has ch.lines lines."""
    from rom24 import comm

    pc = make_pc(name="Pageeven", room_vnum=ROOM)
    d = descriptors(pc, 1)
    pc.lines = page
    text = "".join("Line %02d\n" % i for i in range(1, lines + 1))
    try:
        comm.page_to_char(text, pc)
        shown = []
        while True:
            out = d.send_buffer.replace("\r\n", "\n")
            d.send_buffer = ""
            shown.append(out)
            if d.showstr_point is None:
                break
            comm.show_string(d, "")
        got = []
        for chunk in shown:
            nums = [int(x[5:7]) for x in chunk.split("\n") if x.startswith("Line ")]
            got.append((nums[0], nums[-1]))
        assert got == pages
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- comm.c check_parse_name (2141-2244) ------------------------------------


@pytest.mark.parametrize(
    "name, ok",
    [
        ("Alander", True),  # the one name the Alan rule lets through
        ("Alana", False),  # !str_prefix("Alan", name)
        ("Bobalander", False),  # !str_suffix("Alander", name)
        ("self", False),  # is_exact_name ignores case
        ("ALL", False),
        ("Rom", False),  # a clan name
        ("Loner", False),
        ("Bób", False),  # isalpha is ASCII in stock's C locale
        ("MAry", False),  # two capitals in a row
        ("Hassan", False),  # a mob's name
        ("Cityguard", False),
        ("Ill", False),
        ("Bub", True),
        ("Zeta", True),
    ],
)
def test_check_parse_name_follows_stock(booted_world, name, ok):
    from rom24 import nanny

    assert nanny.check_parse_name(name) is ok


# --- comm.c fix_sex (2425-2429) ---------------------------------------------


def test_fix_sex_puts_a_bad_sex_back(booted_world, discord):
    room = _room(ROOM)
    pc = make_pc(name="Fixsex", room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, room)
    try:
        pc.true_sex = merc.SEX_FEMALE
        pc.sex = 7
        pc.fix_sex()
        assert pc.sex == merc.SEX_FEMALE
        mob.sex = -1
        mob.fix_sex()
        assert mob.sex == 0
        pc.sex = merc.SEX_MALE
        pc.fix_sex()
        assert pc.sex == merc.SEX_MALE
    finally:
        _gone(mob, pc)


def test_battle_prompt_capitalizes_only_its_first_letter(booted_world, discord, descriptors):
    """comm.c process_output 1258-1260: buf[0] = UPPER(buf[0]). The port
    used str.capitalize(), which also lowercased the rest ("The captain of
    midgaard")."""
    room = _room(ROOM)
    pc = make_pc(name="Battleprompt", room_vnum=ROOM)
    mob = spawn_mob(CITYGUARD, room)
    mob.short_descr = "the Captain of Midgaard"
    d = descriptors(pc, 1)
    _plain_prompt(pc)
    try:
        pc.fighting = mob
        pc.position = merc.POS_FIGHTING
        d.fcommand = True
        d.socket_send()
        out = _wire(d)
        assert out.startswith("The Captain of Midgaard is in excellent condition. \n")
        assert discord.drain() == []
    finally:
        pc.fighting = None
        pc.position = merc.POS_STANDING
        _gone(mob, pc)


# --- Task 18 fix round 1 -----------------------------------------------------


@pytest.mark.parametrize(
    "argument, expected",
    [
        ("٣", 0),  # an Arabic-Indic three: not a C digit
        (" ٣", 0),
        (" 3", 0),  # an em space: not C isspace
        (" \t\n\r\f\v3x", 3),
        ("-12", -12),
    ],
)
def test_atoi_reads_only_c_spaces_and_digits(argument, expected):
    """C atoi skips isspace and reads isdigit, both ASCII in the C locale.
    Python's \\s and \\d match Unicode, so atoi("٣") was 3."""
    assert game_utils.atoi(argument) == expected
    assert game_utils.number_argument(argument + ".x") == (expected, "x")


def test_a_read_from_buffer_failure_drops_the_line(booted_world, discord, descriptors, monkeypatch):
    """read_from_buffer runs inside boundary.guard("command"): a raise is
    posted once, and the line is dropped, not run again every pass."""
    from rom24 import comm

    pc = make_pc(name="Readraise", room_vnum=ROOM)
    d = descriptors(pc, 1)

    def _boom(d, line):
        raise RuntimeError("read_from_buffer broke")

    monkeypatch.setattr(comm, "read_from_buffer", _boom)
    try:
        d.command_list.append("say hello")
        d.cmd_ready = True
        comm.process_input()
        comm.process_input()
        posts = discord.drain()
        assert len(posts) == 1 and "read_from_buffer broke" in posts[0]
        assert d.command_list == []
        assert not d.cmd_ready
    finally:
        _gone(pc)


class _LoginSock(_FakeSock):
    def __init__(self):
        super().__init__(1)


@pytest.fixture
def logins(booted_world, monkeypatch):
    """Connections at the "Name:" prompt, wired the way the game loop
    wires them, each closed (and its character extracted) afterwards."""
    import os

    from rom24 import comm, nanny, settings
    from rom24.miniboa.telnet import TelnetClient

    monkeypatch.setattr(merc, "descriptor_list", [])
    # Not the first player ever, so no promotion to implementor.
    open(os.path.join(settings.PLAYER_DIR, "someone"), "w").close()
    made = []

    def connect():
        d = TelnetClient(_LoginSock(), ("127.0.0.1", 4000))
        comm.init_descriptor(d)
        d.send_buffer = ""
        made.append(d)
        return d

    yield connect
    for d in made:
        ch = d.character
        if d.is_connected(nanny.con_playing) and ch is not None and ch.instance_id in instance.characters:
            ch.extract(True)
        comm.close_socket(d)


def _type_line(d, line):
    from rom24 import comm

    d.sock.sent.clear()
    d.command_list.append(line)
    d.cmd_ready = True
    comm.process_input()
    d.socket_send()
    return b"".join(d.sock.sent).decode("cp1252").replace("\r\n", "\n")


def _settle(d):
    from rom24 import comm

    while d.cmd_ready:
        comm.process_input()
    while d.showstr_point is not None:
        _type_line(d, "")


def _create_and_quit(logins, name, password):
    """Character creation through the real nanny, then quit (a pfile)."""
    from rom24 import nanny

    d = logins()
    for line in [name, "y", password, password, "human", "m", "warrior", "n", "n", "sword", ""]:
        _type_line(d, line)
    assert d.is_connected(nanny.con_playing), name
    _settle(d)
    _type_line(d, "quit")
    assert not d.active


def _log_in(logins, name, password):
    from rom24 import nanny

    d = logins()
    _type_line(d, name)
    assert d.is_connected(nanny.con_get_old_password), name
    _type_line(d, password)
    assert d.is_connected(nanny.con_read_motd), password
    _type_line(d, "")
    assert d.is_connected(nanny.con_playing)
    _settle(d)
    return d


@pytest.mark.parametrize("password", ["!secret1", "pässword"])
def test_a_password_with_a_bang_or_a_letter_outside_ascii_still_logs_in(logins, discord, monkeypatch, password):
    """Fix round 1 stopgap (wave-4 backlog item 33): read_from_buffer passes
    a line at a password prompt untouched. Before, "!secret1" became the
    last line (the name), and "pässword" lost its "ä", so such a password
    made before Task 18 could not be typed any more. The character is made
    with the input path as it was before Task 18 (no read_from_buffer)."""
    from rom24 import comm

    name = "Pwbang" if password.startswith("!") else "Pwumlaut"
    with monkeypatch.context() as m:
        m.setattr(comm, "read_from_buffer", lambda d, line: line)
        _create_and_quit(logins, name, password)
    d = _log_in(logins, name, password)
    assert d.character.name == name
    _type_line(d, "quit")
    assert discord.drain() == []


def test_a_new_name_stock_refuses_is_refused(logins, discord):
    """check_parse_name applies to a new name: "Guard" (a mob keyword) is
    "Illegal name, try another."."""
    from rom24 import nanny

    d = logins()
    assert _type_line(d, "Guard") == "Illegal name, try another.\nName: "
    assert d.is_connected(nanny.con_get_name)
    assert discord.drain() == []


@pytest.mark.parametrize("name", ["Guard", "Rom", "Alana", "Bób"])
def test_an_existing_pfile_with_a_name_stock_refuses_still_logs_in(logins, discord, monkeypatch, name):
    """Ruling (Task 18 fix round 1; wave-4 backlog item 28): a character
    made under the port's older name rules still logs in, though stock
    refuses its name at every login. The character is made with
    check_parse_name let through, as before Task 18."""
    from rom24 import nanny

    with monkeypatch.context() as m:
        m.setattr(nanny, "check_parse_name", lambda n: True)
        _create_and_quit(logins, name, "secret1")
    assert not nanny.check_parse_name(name)
    d = _log_in(logins, name, "secret1")
    assert d.character.name == name
    _type_line(d, "quit")
    assert discord.drain() == []


def test_a_name_the_old_rules_also_refused_is_still_refused(logins, discord):
    """A name that fails both stock's rules and the port's older ones
    (digits) is refused even with a pfile."""
    import os

    from rom24 import nanny, settings

    path = os.path.join(settings.PLAYER_DIR, "s", "Smoke9")
    os.makedirs(path)
    with open(os.path.join(path, "login.json"), "w") as fp:
        fp.write('{"pwd": "x", "auth": null, "is_banned": false}')
    d = logins()
    assert _type_line(d, "Smoke9") == "Illegal name, try another.\nName: "
    assert d.is_connected(nanny.con_get_name)
    assert discord.drain() == []


# --- comm.c game_loop_unix 750-757: a lagged character's input waits -------


def _quiet_pulses(monkeypatch):
    """Pin every pulse counter, so comm.game_pulse() runs only the input
    pass (with comm.c game_loop's --daze and --wait) and the output pass:
    update.pulse_once fires no area, mob, violence or tick update."""
    from rom24 import update

    for counter in ("pulse_area", "pulse_npc", "pulse_violence", "pulse_point", "pulse_music"):
        monkeypatch.setattr(update, counter, 10**6)
    monkeypatch.setattr(update, "aggr_update", lambda: None)


def test_a_lagged_players_next_line_waits_for_the_lag(booted_world, discord, descriptors, monkeypatch):
    """comm.c game_loop_unix 753-757: `if (d->character != NULL &&
    d->character->wait > 0) { --d->character->wait; continue; }` comes
    before read_from_buffer. So while a character is lagged, the line it
    typed stays in the input buffer, unread. Each pass counts the wait
    down, and the line runs on the pass after the one that took wait to 0
    (wave-4 backlog items 32 and 37). Each pass is one comm.game_pulse(),
    as the game loop runs it.

    The bash roll is forced: do_bash reads game_utils.number_percent()
    (stock fight.c 2306). Unforced, bash landed only 79% of the time
    here (wave-4 backlog item 38)."""
    from rom24 import comm

    _quiet_pulses(monkeypatch)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)
    room = _room(ROOM)
    pc = make_pc(name="Lagger", room_vnum=ROOM, level=10)
    pc.learned["bash"] = 100
    pc.learned["kick"] = 100
    mob = spawn_mob(CITYGUARD, room, level=1)
    mob.hit = mob.max_hit = 10_000
    d = descriptors(pc, 1)
    _plain_prompt(pc)
    try:
        d.command_list.append("bash guard")
        d.cmd_ready = True
        comm.game_pulse()
        out = _wire(d)
        assert "You slam into" in out
        lag = pc.wait
        assert lag == 24  # skill_table bash beats
        assert pc.fighting is mob

        d.command_list.append("kick")
        d.cmd_ready = True
        for left in range(lag - 1, -1, -1):
            comm.game_pulse()
            assert pc.wait == left
            assert d.command_list == ["kick"]  # held, not dropped
            assert _wire(d) == ""

        comm.game_pulse()  # the pass after the one that took wait to 0
        assert d.command_list == []
        out = _wire(d)
        assert "kick" in out.lower()
        assert pc.wait == 12  # the kick's own lag: it ran on this pass
        assert discord.drain() == []
    finally:
        pc.fighting = None
        _gone(mob, pc)


def test_a_line_too_long_is_cut_at_the_name_prompt(logins, discord):
    """comm.c read_from_buffer 1118-1131 cuts every line past
    MAX_INPUT_LENGTH - 2 (254) characters, in every connection state, and
    writes "Line too long." first. The login stopgap (wave-4 backlog item
    33) skips only the ASCII filter, backspace and "!"; it passed an
    oversized line whole."""
    from rom24 import nanny

    d = logins()
    out = _type_line(d, "A" * 300)
    assert out == "Line too long.\nIllegal name, try another.\nName: "
    assert d.is_connected(nanny.con_get_name)
    assert discord.drain() == []


def test_a_line_too_long_is_cut_at_the_password_prompts(logins, discord):
    """The same cut at the new, confirm and old password prompts: a
    300-character password is its first 254 characters, so those log in,
    and so do they with more text after them."""
    from rom24 import nanny

    password = "p" * (merc.MAX_INPUT_LENGTH - 2)
    d = logins()
    assert _type_line(d, "Pwlong").startswith("Did I get that right")
    _type_line(d, "y")
    assert _type_line(d, password + "x" * 46).startswith("Line too long.\n")
    assert d.is_connected(nanny.con_confirm_new_password)
    assert _type_line(d, password + "y" * 46).startswith("Line too long.\n")
    assert not d.is_connected(nanny.con_get_new_password)  # they matched
    for line in ["human", "m", "warrior", "n", "n", "sword", ""]:
        _type_line(d, line)
    assert d.is_connected(nanny.con_playing)
    _settle(d)
    _type_line(d, "quit")

    d = logins()
    _type_line(d, "Pwlong")
    assert _type_line(d, password + "z" * 10).startswith("Line too long.\n")
    assert d.is_connected(nanny.con_read_motd)
    _type_line(d, "")
    _settle(d)
    _type_line(d, "quit")
    assert discord.drain() == []
