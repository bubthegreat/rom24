"""Player text prints as typed everywhere (parity wave 5, Task 9; wave-5
backlog, Text item 1).

Stock ROM 2.4b6 has no colour codes and no escapes: send_to_char,
page_to_char, write_to_buffer and act_new (comm.c) copy text byte for
byte. The port writes its own literal brackets as "[[" and "]]", and its
colour pass reads those two escapes even with colour codes off, so every
place where player-set text joins port text must keep the player's
brackets as typed. Each path below runs with doubled brackets
("a ]]b[[ c"), single ones ("x [y] z") and a mix ("[[[ ]]]"), seen by
the player who typed it and by a watcher.

Players, in mud school's entrance (3700):

- the imp (Harnessimp, level 60), who acts;
- Seer, advanced to level 60, who listens on wiznet (secure, load,
  switches, restore, snoops, mobdeaths): a line that names the imp's
  trust as its minimum level reaches only an equal (act_wiz.c);
- Typer (a warrior) and Observa (a mage), level-1 mortals.

Everyone pages off (`scroll 0`).

The sections:

- titles in who, whois, the room look and score (act_info.c 2071,
  1873, 275, 1410);
- the prompt's own text (comm.c bust_a_prompt 1346-1350) and "Prompt
  set to" (act_info.c 896): the prompt is "<text>%c<<%h>>", so its last
  line is still the sentinel;
- the prefix (act_wiz.c do_prefix 4349-4377, and bust_a_prompt
  1450-1451 writes it after the prompt, so those steps use s.send);
- notes: show, post, list and read (note.c 601-608, 636-644, 662,
  906-912);
- descriptions: set, add, remove a line, show, and `look <player>`
  (act_info.c 2412-2486, 426-428);
- smote, plain and with a listener's name (act_wiz.c 343-434);
- the wiznet "Log" line (interp.c 442) and snoop's "% " line (449-451);
- force (act_wiz.c 4112) and order (act_comm.c 1678) put the line into
  act's format;
- aliases: set, reset, show one, list, use, a bracketed alias word,
  unalias (alias.c 104-258);
- echo, gecho, zecho and pecho (act_wiz.c 655-757);
- poofin and poofout, shown, set, and seen on goto (act_wiz.c 436-494,
  do_goto 918-978);
- `string` text (act_wiz.c do_string 3700-3860): a mob's long and short
  descriptions and description in the room look and `look <mob>`
  (act_info.c show_char_to_char_0 and _1), resting (its short in the
  position line), act's $n, $N and $p; an object's short and long
  descriptions in inventory and the room, `look <obj>`, an extra
  description, "You only see one ... here." (act_info.c 1192), a
  closed container's name in act's $d (comm.c act_new 2533-2541),
  furniture in a position line; stat obj, stat mob, stat char and stat
  room, owhere, mwhere, where; group led by the mob; the battle prompt
  (comm.c process_output 1262-1263); the clone, restore, switch,
  return, snoop and death wiznet lines; the switched body's logged line
  (interp.c 442 names the mob); a tell and replies from the switched
  mob kept for an AFK player and for one with no link, and replayed;
  mwhere while switched; the "is here, fighting" line;
- a shop's list (act_obj.c 2828), the pet shop's list (2775), the
  jukebox's list (music.c 260), identify (magic.c 3234) and locate
  object (magic.c 3614);
- ban sites: ban, the ban list, allow (ban.c 164, 250, 297).

Each section reseeds (Diff Protocol step 1) and ends with an rngcheck.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Answers, Session

SEED = 9100
IMP = "Harnessimp"
SEER = "Seer"
TYPER = "Typer"
WATCHER = "Observa"

DOUBLED = "a ]]b[[ c"
SINGLE = "x [y] z"
MIXED = "[[[ ]]]"
TEXTS = (DOUBLED, SINGLE, MIXED)

MONSTER = 3702  # school.are "the monster": sentinel, no spec_fun
SWORD = 3022  # midgaard.are "a long sword"
BAG = 3032  # midgaard.are "a bag"
BENCH = 3134  # midgaard.are "the Bench": furniture, no ITEM_TAKE
JUKEBOX = 3200  # midgaard.are "the juke"
ESME = 3150  # a shop keeper, open 0-23
PET_SHOP = 3031  # Midgaard's pet shop; its pets wait in 3032
SCHOOL = 3700
TEMPLE = 3001
SIT_ON = 16  # merc.h SIT_ON (E)

WATCHER_CLASS: Answers = {r"Select a class": "mage", r"Your choice\?": "dagger"}


def _section(s: Session, n: int) -> None:
    s.seed(SEED + n)


def section_titles(s: Session) -> None:
    """Titles with brackets, as seen in who, whois, look and score."""
    _section(s, 1)
    for text in TEXTS:
        s.cmd(TYPER, "title " + text)
        s.cmd(WATCHER, "who")
        s.cmd(WATCHER, "whois typer")
        s.cmd(WATCHER, "look")
        s.cmd(TYPER, "score")
    s.rngcheck()


def section_prompt(s: Session) -> None:
    """The prompt and the prefix with brackets."""
    _section(s, 2)
    for text in TEXTS:
        s.cmd(TYPER, "prompt %s%%c<<%%h>>" % text)
        s.cmd(TYPER, "look")
    s.cmd(TYPER, "prompt <<%h>>")
    # The prefix follows the prompt on its line, so the sentinel prompt
    # is not the last line while one is set (s.send, fixed passes).
    s.send(IMP, "prefix " + DOUBLED, passes=3)
    s.send(IMP, "prefix " + SINGLE, passes=3)
    s.send(IMP, "prefix " + MIXED, passes=3)
    s.cmd(IMP, "prefix")
    s.cmd(IMP, "prefix")
    s.rngcheck()


def section_notes(s: Session) -> None:
    """Notes: recipient, subject and body lines with brackets."""
    _section(s, 3)
    s.cmd(TYPER, "note to all " + DOUBLED)
    s.cmd(TYPER, "note subject " + DOUBLED)
    for text in TEXTS:
        s.cmd(TYPER, "note + " + text)
    s.cmd(TYPER, "note show")
    s.cmd(TYPER, "note post")
    s.cmd(TYPER, "note to all " + SINGLE)
    s.cmd(TYPER, "note subject " + MIXED)
    s.cmd(TYPER, "note + " + SINGLE)
    s.cmd(TYPER, "note show")
    s.cmd(TYPER, "note post")
    s.cmd(WATCHER, "note list")
    s.cmd(WATCHER, "note read")
    s.cmd(WATCHER, "note read")
    s.cmd(IMP, "note list")
    s.cmd(IMP, "note read 1")
    s.rngcheck()


def section_descriptions(s: Session) -> None:
    """Descriptions with brackets, added and removed."""
    _section(s, 4)
    s.cmd(TYPER, "description " + DOUBLED)
    s.cmd(TYPER, "description +" + SINGLE)
    s.cmd(TYPER, "description +" + MIXED)
    s.cmd(WATCHER, "look typer")
    s.cmd(TYPER, "description -")
    s.cmd(TYPER, "description")
    s.cmd(IMP, "look typer")
    s.rngcheck()


def section_smote(s: Session) -> None:
    """smote with brackets."""
    _section(s, 5)
    for text in TEXTS:
        s.cmd(IMP, "smote Harnessimp waves %s" % text)
        s.cmd(IMP, "smote Harnessimp pokes Typer %s" % text)
    s.rngcheck()


def section_log_and_snoop(s: Session) -> None:
    """log and snoop of a player who speaks with brackets."""
    _section(s, 6)
    s.cmd(IMP, "log typer")
    for text in TEXTS:
        s.cmd(TYPER, "say " + text)
    s.cmd(IMP, "log typer")
    s.cmd(IMP, "snoop typer")
    for text in TEXTS:
        s.cmd(TYPER, "say " + text)
    s.cmd(IMP, "snoop self")
    s.rngcheck()


def section_force_and_order(s: Session) -> None:
    """force and order a player to say text with brackets."""
    _section(s, 7)
    for text in TEXTS:
        s.cmd(IMP, "force typer say " + text)
    s.cmd(TYPER, "follow harnessimp")
    s.cmd(IMP, "flag char typer aff + charm")
    for text in TEXTS:
        s.cmd(IMP, "order typer say " + text)
        s.wait_out(IMP)  # act_comm.c do_order 1689: WAIT_STATE(ch, PULSE_VIOLENCE)
    s.cmd(IMP, "flag char typer aff - charm")
    s.cmd(TYPER, "follow self")
    s.rngcheck()


def section_aliases(s: Session) -> None:
    """Aliases whose names and text hold brackets."""
    _section(s, 8)
    s.cmd(TYPER, "alias foo say " + DOUBLED)
    s.cmd(TYPER, "alias foo say " + SINGLE)
    s.cmd(TYPER, "alias bar say " + MIXED)
    s.cmd(TYPER, "alias foo")
    s.cmd(TYPER, "alias")
    s.cmd(TYPER, "foo")
    s.cmd(TYPER, "alias ]]b[[ say")
    s.cmd(TYPER, "alias [y] say")
    s.cmd(TYPER, "alias")
    for word in ("foo", "bar", "]]b[[", "[y]"):
        s.cmd(TYPER, "unalias " + word)
    s.rngcheck()


def section_echoes(s: Session) -> None:
    """echo, gecho, zecho and pecho with brackets."""
    _section(s, 9)
    for text in TEXTS:
        s.cmd(IMP, "echo " + text)
        s.cmd(IMP, "gecho " + text)
        s.cmd(IMP, "zecho " + text)
        s.cmd(IMP, "pecho typer " + text)
    s.rngcheck()


def section_poofs(s: Session) -> None:
    """poofin and poofout with brackets, seen on goto."""
    _section(s, 10)
    s.cmd(IMP, "poofin Harnessimp arrives " + DOUBLED)
    s.cmd(IMP, "poofin")
    s.cmd(IMP, "poofout Harnessimp leaves " + SINGLE)
    s.cmd(IMP, "poofout")
    s.cmd(IMP, "goto %d" % TEMPLE)
    s.cmd(IMP, "goto %d" % SCHOOL)
    s.cmd(IMP, "poofin Harnessimp " + MIXED)
    s.cmd(IMP, "poofin")
    s.rngcheck()


def section_string_mob(s: Session) -> None:
    """string on a mob: long, short and description with brackets."""
    _section(s, 11)
    s.cmd(IMP, "load mob %d" % MONSTER)
    s.cmd(IMP, "string mob monster long " + DOUBLED)
    s.cmd(WATCHER, "look")
    s.cmd(IMP, "string mob monster short " + DOUBLED)
    s.cmd(WATCHER, "look monster")
    s.cmd(IMP, "string mob monster desc " + SINGLE)
    s.cmd(WATCHER, "look monster")
    s.cmd(IMP, "force monster rest")
    s.cmd(WATCHER, "look")
    s.cmd(IMP, "force monster stand")
    s.cmd(IMP, "force monster say hello")
    s.cmd(IMP, "string mob monster name ]]n[[ monster wiremon")
    s.cmd(IMP, "stat mob monster")
    s.cmd(IMP, "mwhere monster")
    s.cmd(WATCHER, "where monster")
    s.rngcheck()


def section_string_obj(s: Session) -> None:
    """string on an object: name, short, long and extra description with brackets."""
    _section(s, 12)
    s.cmd(IMP, "load obj %d" % SWORD)
    s.cmd(IMP, "string obj sword name sword wiresword")
    s.cmd(IMP, "string obj wiresword short " + DOUBLED)
    s.cmd(IMP, "inventory")
    s.cmd(IMP, "drop wiresword")
    s.cmd(IMP, "string obj wiresword long " + SINGLE)
    s.cmd(WATCHER, "look")
    s.cmd(WATCHER, "look wiresword")
    s.cmd(IMP, "string obj wiresword ed wirekey " + MIXED)
    s.cmd(WATCHER, "look wirekey")
    s.cmd(IMP, "string obj wiresword ed ]]e[[ " + DOUBLED)
    s.cmd(WATCHER, "look ]]e[[")
    s.cmd(IMP, "string obj wiresword name sword wiresword ]]k[[")
    s.cmd(WATCHER, "look 2.]]k[[")
    # A closed container's name in act's $d (one_argument: its first word).
    s.cmd(IMP, "load obj %d" % BAG)
    s.cmd(IMP, "string obj bag name ]]g[[ wirebag")
    s.cmd(IMP, "set obj wirebag v1 5")
    s.cmd(IMP, "put map wirebag")
    s.cmd(IMP, "drop wirebag")
    s.cmd(IMP, "stat room")
    s.cmd(IMP, "stat obj wiresword")
    s.cmd(IMP, "owhere wiresword")
    s.cmd(WATCHER, "get wiresword")
    s.cmd(IMP, "owhere wiresword")
    s.cmd(WATCHER, "give wiresword monster")
    s.cmd(IMP, "owhere wiresword")
    s.cmd(IMP, "stat obj wiresword")
    s.cmd(IMP, "load obj %d" % BENCH)
    s.cmd(IMP, "string obj bench short " + DOUBLED)
    s.cmd(IMP, "set obj bench v0 2")
    s.cmd(IMP, "set obj bench v2 %d" % SIT_ON)
    s.cmd(TYPER, "sit bench")
    s.cmd(WATCHER, "look")
    s.cmd(TYPER, "stand")
    s.rngcheck()


def section_group(s: Session) -> None:
    """A watcher follows a mob that the imp forces to group him, then stops."""
    _section(s, 13)
    s.cmd(WATCHER, "follow monster")
    s.cmd(IMP, "force monster group observa")
    s.cmd(WATCHER, "group")
    s.cmd(IMP, "stat char observa")
    s.cmd(WATCHER, "follow self")
    s.rngcheck()


def section_wiznet(s: Session) -> None:
    """Wiznet lines of switch, restore and clone, then tells and replies through a switched body, an AFK player and
    a player with no link."""
    _section(s, 14)
    # These wiznet lines skip a listener with WIZ_SECURE (the flag_skip
    # argument: act_wiz.c 2231-2232, 2271-2272, 2423-2424, 2835-2837,
    # 2169-2171), so the seer turns it off.
    s.cmd(SEER, "wiznet secure")
    s.cmd(IMP, "clone mob monster")
    s.cmd(IMP, "restore monster")
    s.send(TYPER, "afk")  # an AFK player's prompt is "<AFK> "
    s.cmd(IMP, "switch monster")
    s.cmd(SEER, "mwhere")
    s.cmd(IMP, "tell typer A tell from the body.")
    s.cmd(IMP, "return")
    s.send(TYPER, "afk")
    s.cmd(TYPER, "replay")
    # Replies from the switched body, and a tell, kept for an AFK player
    # and for a player with no link (act_comm.c do_tell 855-858, do_reply
    # 920-923 and 958).
    s.cmd(IMP, "switch monster")
    s.cmd(TYPER, "tell monster A tell to the body.")
    s.send(TYPER, "afk")
    s.cmd(IMP, "reply A reply from the body.")
    s.send(TYPER, "afk")
    s.cmd(TYPER, "replay")
    s.drop(TYPER)
    s.cmd(IMP, "tell typer A tell while you are gone.")
    s.cmd(IMP, "reply A reply while you are gone.")
    s.cmd(IMP, "return")
    s.login(TYPER)
    s.cmd(TYPER, "replay")
    s.cmd(IMP, "string char typer short " + SINGLE)
    s.cmd(IMP, "switch monster")
    s.cmd(IMP, "snoop typer")
    # Secure on again: the switched body's logged line names the mob
    # (interp.c 442: ch->name, which `string` set).
    s.cmd(SEER, "wiznet secure")
    s.cmd(IMP, "snoop self")
    s.cmd(IMP, "return")
    s.cmd(IMP, "stat char typer")
    s.rngcheck()


def section_death(s: Session) -> None:
    """The imp kills the monster; the watcher looks before and after."""
    _section(s, 15)
    s.cmd(IMP, "kill monster")
    s.cmd(WATCHER, "look")  # "is here, fighting" (show_char_to_char_0 391-392)
    for _ in range(4):
        s.wait_out(IMP)
    s.cmd(WATCHER, "look")
    s.rngcheck()


def section_shops(s: Session) -> None:
    """Shops: a shopkeeper's list and buy with an object named with brackets."""
    _section(s, 16)
    s.cmd(IMP, "load mob %d" % ESME)
    s.cmd(IMP, "load obj %d" % SWORD)
    s.cmd(IMP, "string obj sword name sword shopsword")
    s.cmd(IMP, "string obj shopsword short " + DOUBLED)
    s.cmd(IMP, "drop shopsword")
    s.cmd(IMP, "force esme get shopsword")
    s.cmd(WATCHER, "list")
    s.cmd(IMP, "load obj %d" % JUKEBOX)
    s.cmd(IMP, "string obj juke short " + SINGLE)
    s.cmd(WATCHER, "play list")
    s.cmd(IMP, "goto %d" % (PET_SHOP + 1))
    s.cmd(IMP, "string mob kitten short " + MIXED)
    s.cmd(IMP, "goto %d" % PET_SHOP)
    s.cmd(IMP, "list")
    s.cmd(IMP, "goto %d" % SCHOOL)
    s.rngcheck()


def section_spells(s: Session) -> None:
    """Spells that name an object or mob with brackets: identify and others."""
    _section(s, 17)
    s.cmd(IMP, "set skill self all 100")
    s.cmd(IMP, "load obj %d" % SWORD)
    s.cmd(IMP, "string obj sword name sword idsword " + DOUBLED)
    s.cmd(IMP, "cast identify idsword")
    s.wait_out(IMP)
    s.cmd(IMP, "load mob %d" % MONSTER)
    s.cmd(IMP, "string mob monster short " + SINGLE)
    s.cmd(IMP, "give idsword monster")
    # A warrior casts at 3 * level / 4 (magic.c do_cast 548-552), so each
    # object is skipped when number_percent() > 90 (spell_locate_object
    # 3602): cast twice, so one of them finds it.
    for _ in range(2):
        s.cmd(IMP, "cast 'locate object' idsword")
        s.wait_out(IMP)
    s.rngcheck()


def section_bans(s: Session) -> None:
    """ban and allow with brackets in the site."""
    _section(s, 18)
    s.cmd(IMP, "ban x]]y[[z all")
    s.cmd(IMP, "ban [a]b newbies")
    s.cmd(IMP, "ban")
    s.cmd(IMP, "allow x]]y[[z")
    s.cmd(IMP, "allow [a]b")
    s.cmd(IMP, "ban")
    s.rngcheck()


def steps(s: Session) -> None:
    """Make the imp, the seer and the players, then run each section."""
    s.make_imp(IMP)
    s.seed(SEED)
    s.rngcheck()
    s.login(SEER)
    s.login(TYPER)
    s.login(WATCHER, answers=WATCHER_CLASS)
    s.cmd(IMP, "advance seer 60")
    for who in (IMP, SEER, TYPER, WATCHER):
        s.cmd(who, "scroll 0")
    s.cmd(SEER, "wiznet on")
    for flag in ("secure", "load", "switches", "restore", "snoops", "mobdeaths"):
        s.cmd(SEER, "wiznet " + flag)
    s.rngcheck()

    section_titles(s)
    section_prompt(s)
    section_notes(s)
    section_descriptions(s)
    section_smote(s)
    section_log_and_snoop(s)
    section_force_and_order(s)
    section_aliases(s)
    section_echoes(s)
    section_poofs(s)
    section_string_mob(s)
    section_string_obj(s)
    section_group(s)
    section_wiznet(s)
    section_death(s)
    section_shops(s)
    section_spells(s)
    section_bans(s)
