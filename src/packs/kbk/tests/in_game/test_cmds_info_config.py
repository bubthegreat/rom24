"""KBK's commands of help, settings, who and the bank
(commands/cmds_info_config.py, cmds_info_who.py, cmds_info_bank.py)."""

import pytest
from helpers import run, spawn_mob

from rom24 import comm, const, handler_game, merc, nanny, passwords
from rom24.flags import AffectFlag, PlrFlag, RoomFlag

BANKER = 13528


def kbk(ch):
    return ch.packs["kbk"]


@pytest.fixture
def online(monkeypatch):
    """online(*chars): they are the players `who` sees."""

    def put(*chars):
        for ch in chars:
            ch.desc.is_connected = lambda state: state is nanny.con_playing
        monkeypatch.setattr(merc, "descriptor_list", [ch.desc for ch in chars])

    return put


# --- commands and help -----------------------------------------------------------


def test_commands_hides_skills_not_learned(players, said):
    ch = players("Cmdone", level=10)
    run(ch, "commands")
    text = said(ch)
    assert text.startswith("Available commands:\n") and "Type 'socials' for a list of social commands." in text
    assert "kick" not in text.split()  # a warrior who has not learned kick
    ch.learned["kick"] = 50
    run(ch, "commands")
    assert "kick" in said(ch).split()
    assert "Type 'wizhelp'" not in text


def test_help_by_number_and_the_list_of_many(players, said):
    ch = players("Helpone")
    first = next(i for i, entry in enumerate(merc.help_list) if entry.level >= 0 and entry.level <= ch.trust)
    run(ch, "help %d" % first)
    assert said(ch).startswith(merc.help_list[first].keyword)
    run(ch, "help #%d" % first)
    assert said(ch).startswith(merc.help_list[first].keyword)
    run(ch, "help a")
    text = said(ch)
    assert text.startswith("Multiple help topics found. Did you mean:\n\n  #")
    assert "Use 'help <number>' to view a specific help file." in text
    run(ch, "help zzzqqq")
    assert said(ch) == "No help on that word.\n"


def test_motd_is_kbks_help(players, said):
    ch = players("Motdone")
    run(ch, "motd")
    assert said(ch).strip()  # KBK's help of that name


# --- settings ----------------------------------------------------------------------


def test_autolist_and_color(players, said):
    ch = players("Autoone")
    ch.act &= ~PlrFlag.NOSUMMON
    run(ch, "color")
    assert said(ch) == "You now see color.\n"
    run(ch, "autolist")
    text = said(ch)
    assert "color          ON\n" in text and "You can be summoned by anyone.\n" in text
    assert "You accept transfered objects from transfer object spell.\n" in text
    assert text.endswith("You do not page long messages.\n")
    run(ch, "color")
    assert said(ch) == "Color has been removed.\n"
    run(ch, "color blue")
    assert said(ch) == "Color Configuration is unavailable in this\nversion of color, sorry!\n"


def test_nofollow_and_nosummon(players, said):
    ch = players("Nofone")
    ch.affected_by |= AffectFlag.CHARM
    run(ch, "nofollow")
    assert said(ch) == "Now why would you want to leave your master?\n"
    ch.affected_by &= ~AffectFlag.CHARM
    ch.act &= ~PlrFlag.NOSUMMON
    run(ch, "nofollow")
    assert said(ch) == "You no longer accept followers.\n" and ch.act & PlrFlag.NOFOLLOW
    run(ch, "nosummon")
    assert said(ch) == "You may only be summoned by those in PK.\n" and ch.act & PlrFlag.NOSUMMON


def test_prompt_and_its_codes(players, said):
    ch = players("Promptone")
    run(ch, "prompt")
    assert said(ch).startswith("Syntax: prompt toggle\n")
    run(ch, "prompt tog")
    assert said(ch) in ("Prompts disabled.\n", "Prompts enabled.\n")
    run(ch, "prompt default")
    assert said(ch) == "Your prompt is now set to %W <%h/%l%%hp %m/%j%%m %v/%k%%mv> (%Q qc) %I %T.\n"
    ch.hit, ch.max_hit, ch.mana, ch.max_mana, ch.move, ch.max_move = 50, 100, 10, 40, 30, 30
    kbk(ch).quest_credits = 7
    handler_game.time_info.hour = 13
    ch.in_room.room_flags &= ~RoomFlag.INDOORS
    comm.bust_a_prompt(ch)
    sector = (
        ("civilized",) * 2 + ("uncivilized",) * 6 + ("civilized",) + ("uncivilized",) * 2 + ("civilized", "underwater")
    )
    assert said(ch) == "%s <50/50%%hp 10/25%%m 30/100%%mv> (7 qc) outside 1pm" % sector[ch.in_room.sector_type]
    ch.prompt = "%x%Z"
    comm.bust_a_prompt(ch)
    assert said(ch) == " X"  # %x is no code of KBK's; a warrior has no swordplay counter


def test_title_and_extitle(players, said):
    god, ch = players("Titlegod", level=58), players("Titleone", level=20)
    run(ch, "extitle Titleone x")
    assert said(ch) == "Huh?\n"  # an immortal's command
    run(god, "title Titleone the brave")
    assert said(god) == "Ok.\n" and ch.title == " the brave"
    run(god, "extitle Titleone of the north")
    assert said(god) == "Ok.\n" and kbk(ch).extitle == " of the north"
    run(god, "extitle Titleone")
    assert said(god) == "Extitle cleared.\n" and kbk(god).extitle == " "  # KBK clears one's own
    run(god, "title Nobodyatall hi")
    assert said(god) == "Player isn't on.\n"


def test_description_wimpy_and_password(players, said):
    ch = players("Descone", level=20)
    run(ch, "description A tall one.")
    assert said(ch) == "Your description is:\nA tall one.\n"
    run(ch, "wimpy")
    assert said(ch) == "Wimpy set to 20% hit points.\n" and ch.wimpy == 20
    run(ch, "wimpy 60")
    assert said(ch) == "Such cowardice ill becomes you.\n"
    ch.level = 30
    run(ch, "wimpy 100")
    assert said(ch) == "Wimpy set to 100 hit points.\n"
    ch.pwd = passwords.hash_password("oldone")
    ch.save = lambda: None
    run(ch, "password oldone new~one")
    assert said(ch) == "New password not acceptable, try again.\n"
    run(ch, "password oldone newone")
    assert said(ch) == "Ok.\n" and passwords.verify("newone", ch.pwd)


# --- one's state ---------------------------------------------------------------------


def test_report_worth_time_weather(players, said):
    ch, other = players("Reportone"), players("Reporttwo")
    ch.hit, ch.max_hit, ch.mana, ch.max_mana, ch.move, ch.max_move, ch.exp = 50, 100, 1, 4, 3, 3, 1234
    run(ch, "report")
    assert said(ch) == "You say 'I have 50% hp 25% mana 100% mv 1234 xp.'\n"
    assert "Reportone says 'I have 50% hp 25% mana 100% mv 1234 xp.'" in said(other)
    ch.gold = 9
    kbk(ch).quest_credits = 3
    run(ch, "worth")
    assert said(ch).startswith("You have 9 gold, 3 quest credits, and 1234 experience (")
    run(ch, "time")
    text = said(ch)
    assert "\nKBK started up at " in text and "\nThe system time is " in text
    ch.in_room.room_flags &= ~RoomFlag.INDOORS
    handler_game.time_info.day = 14
    run(ch, "weather")
    assert said(ch).endswith("A full moon will be in the night sky.\n")


def test_practice_needs_no_teacher_and_all(players, said):
    ch = players("Pracone", level=20)
    ch.learned = {"kick": 10, "dodge": 80}
    ch.practice = 10
    ch.packs["kbk"].newbie = True
    run(ch, "practice")
    text = said(ch)
    assert "kick                 10% " in text and "You have 10 practice sessions left.\n" in text
    assert "Type 'practice all'" in text
    run(ch, "practice kick")
    assert said(ch) == "You practice kick.\n" and ch.practice == 9 and 10 < ch.learned["kick"] < 75
    run(ch, "practice all")
    assert said(ch) == "You are now learned at all your skills.\n"
    assert ch.learned["kick"] == 75 and ch.learned["dodge"] == 80 and ch.practice == 9 - 2


def test_ability(players, said):
    ch = players("Abilone")
    ch.learned = {"kick": 60}
    run(ch, "ability kick")
    assert said(ch) == "Your ability in the skill or spell 'kick' is 60%.\n"
    run(ch, "ability dodge")
    assert said(ch) == "You are not learned in the skill or spell 'dodge'.\n"
    run(ch, "ability zzzz")
    assert said(ch) == "No such skill or spell.\n"


# --- who --------------------------------------------------------------------------------


def test_who_shows_pk_newbies_and_ghosts(players, said, online):
    ch, other, ghost = (
        players("Whoone", level=20),
        players("Whotwo", level=20),
        players("Whoghost", level=20, ghost=True),
    )
    kbk(ch).newbie = kbk(ghost).newbie = False  # a new character is one (sections.py): these are not
    kbk(other).extitle = " the new"
    kbk(ch).bounty = 500
    online(ch, other, ghost)
    run(ch, "who")
    text = said(ch)
    race = const.pc_race_table["human"].who_name
    guild = const.guild_table["warrior"].who_name
    assert "[[20 %5s %s]] (PK) (500 gp) Whoone%s\n" % (race, guild, ch.title) in text  # the port writes "[" as "[["
    assert "(NEWBIE) Whotwo" in text and " the new\n" in text and "(PK) (NEWBIE)" not in text
    assert "(Ghost) Whoghost" in text and text.endswith("Players found: 3\n")
    run(ch, "who pk")
    assert said(ch).endswith("Players found: 1\n")
    run(ch, "who knight")
    assert said(ch) == "You're not a member of that cabal.\n"  # KBK act_info.c 3004
    run(ch, "who xyzzy")
    assert said(ch) == "That's not a valid race or cabal.\n"


def test_whois_and_ratings(players, said, online):
    ch, other = players("Whoisone", level=20), players("Whoistwo", level=20)
    kbk(ch).newbie = kbk(other).newbie = False
    kbk(other).kills[0], kbk(other).quest_credits = 4, 12
    online(ch, other)
    run(ch, "whois")
    assert said(ch) == "Whois who?\n"
    run(ch, "whois whoist")
    assert "(PK) Whoistwo" in said(ch)
    run(ch, "whois nobody")
    assert said(ch) == "No one of that name is playing.\n"
    run(ch, "ratings")
    text = said(ch)
    assert text.startswith("Name            PK Wins         PK Deaths       Hours Played Quest\n")
    assert "Whoistwo            4                0              " in text and text.rstrip().endswith("12")


# --- the bank ---------------------------------------------------------------------------


def test_the_bank(players, said):
    ch = players("Bankone")
    run(ch, "balance")
    assert said(ch) == "You can't do that here.\n"
    banker = spawn_mob(BANKER, ch.in_room)
    try:
        run(ch, "balance")
        assert said(ch) == "You have no account here!\n"
        ch.gold = 100
        run(ch, "deposit 90")
        assert said(ch) == "You deposit 90 gold.\nYour new balance is 90 gold.\n" and ch.gold == 10
        run(ch, "deposit 900")  # KBK's mobs may tell (hooks/sys_world.py mobs_talk)
        assert said(ch) == "The banker tells you 'Sorry, we don't offer loans.'\n" and ch.gold == 10
        run(ch, "withdraw 30")
        assert said(ch) == "You withdraw 30 gold.\nYou are charged a fee of 10 gold.\n"
        assert (ch.gold, kbk(ch).gold_bank) == (30, 60)
        run(ch, "balance")
        assert said(ch) == "You have 60 gold coins in your account.\n"
    finally:
        banker.extract(True)
