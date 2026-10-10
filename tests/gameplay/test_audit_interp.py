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

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import game_utils, instance, merc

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
    pc.act.set_bit(merc.PLR_LOG)
    try:
        with caplog.at_level("INFO"):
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


def test_an_unknown_command_says_huh_with_detailed_invalid_commands_off(
    booted_world, discord, monkeypatch
):
    """The port's DETAILED_INVALID_COMMANDS toggle (an owner decision, wave-4
    backlog). With it off, interp.c 457 "Huh?" is printed."""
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

    stock = [n for n in interp.COMMAND_ORDER if interp.cmd_table.get(n) and predicate(interp.cmd_table[n])]
    extra = [
        n
        for n, c in interp.cmd_table.items()
        if c is not None and n not in interp.COMMAND_ORDER and predicate(c)
    ]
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
            "\nLevel  1: " + "%-18s  %3d mana  " % ("magic missile", mana("magic missile"))
            + "\nLevel  7: " + "%-18s  %3d mana  " % ("armor", mana("armor"))
            + "\nLevel 28: " + "%-18s n/a      " % "acid blast"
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
        assert out.startswith(
            "\nLevel  1: " + "%-18s %3d%%      " % ("bash", 75) + "%-18s %3d%%      " % ("parry", 40)
        )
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
def test_spells_and_skills_read_levels_with_is_number_and_atoi(
    booted_world, discord, command, argument, message
):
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
    trainer.act.set_bit(merc.ACT_GAIN)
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
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: a)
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
    healer.act.set_bit(merc.ACT_IS_HEALER)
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


@pytest.mark.parametrize("word", ["n", "north", "NORTH", "e", "east", "s", "south", "w", "west", "u", "up", "d", "down"])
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
        assert not vict.act.is_set(merc.PLR_HOLYLIGHT)
        assert run(imm, "flag char flagvict plr + holylight") == ""
        assert vict.act.is_set(merc.PLR_HOLYLIGHT)
        # holylight is not settable (tables.c plr_flags): once on, it stays.
        assert run(imm, "flag char flagvict plr - holylight") == ""
        assert vict.act.is_set(merc.PLR_HOLYLIGHT)
        # permit is settable; "-x" is the operator word, "permit" the flag.
        assert run(imm, "flag char flagvict plr + permit") == ""
        assert vict.act.is_set(merc.PLR_PERMIT)
        assert run(imm, "flag char flagvict plr -x permit") == ""
        assert not vict.act.is_set(merc.PLR_PERMIT)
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

    saved = [["a%d" % i, "say %d" % i] for i in range(7)]
    assert list(handler_pc.Pc._read_aliases(saved)) == ["a0", "a1", "a2", "a3", "a4"]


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
        assert out == (
            "zz is now aliased to 'say hi'.\n"
            "Your current aliases are:\n"
            "    zz:  say hi\n"
            "Alias removed.\n"
        )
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
