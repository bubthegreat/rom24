"""Character creation and the mortal information commands (parity wave 4,
Task 11).

One new character for every race and class pair a player can choose:
stock const.c pc_race_table (human, elf, dwarf, giant; "null race" is
not a choice) and class_table (mage, cleric, thief, warrior), and two
more default warriors. The 18 characters spread good, neutral and evil
alignment and both sexes; 10 take the default skills (CON_DEFAULT_CHOICE
"n") and 8 customize (CON_GEN_GROUPS). Each path picks each of the eight
weapons in stock's weapon_table (const.c: sword, mace, dagger, axe,
staff, flail, whip, polearm) at CON_PICK_WEAPON. Some of them also give the nanny a wrong answer first:
"n" at the name check, a short password, a password that does not match,
race help, a race, sex, class, alignment, customize answer and weapon
that do not exist, and the customize menu's list, learned, premise,
info, help, add, drop and an early "done" (stock comm.c nanny
1560-2110 and skills.c parse_gen_groups). Help at the creation prompts
(wave 5, Task 11): at the race prompt, the races' help, one race's and
an unknown word (nanny 1809-1821; do_help shows only the first match
there, act_info.c 1795-1798); at the customize menu, the menu's own
help, a group's, a word two helps match (both are shown there), a help
longer than a page and an unknown word (parse_gen_groups' "help").

For each character, after its creation: the information commands of the
brief (`score`, `inventory`, `equipment`, `skills`, `spells`, `groups`,
`affects`, `worth`, `practice`, `train`, `time`, `weather`, `who`,
`where`, `exits`, `commands`, `help`, `prompt`, `alias` and the auto*
toggles). Paged text is paged through with empty lines (stock
show_string). Then the imp moves the character outdoors (Midgaard's Park
Entrance, 3105), it saves (a 48-pass wait: Global Constraints, "Sweep
scenarios wait out lag"), quits and logs in again, and the same commands
run once more, now with the pfile's state. Before the save it leaves one
alias and one auto flag changed, and after the new login it lists both
and uses the alias (save.c fwrite_char "Alias" and "Act").

Each character starts with its own seed, so one drift does not hide the
others, and each section ends with an rngcheck. The imp waits in
Midgaard's temple (3001). Giantwarrior is snooped by the imp from
its first command to its quit (stock comm.c close_socket and
process_output's snoop), so the snoop text and "Your victim has left the
game." are compared too.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.report import StepRecord
    from tools.difftest.scenario import Answer, Session

    # name, race, class, sex, alignment, weapon, customize answers, extra nanny answers
    type Spec = tuple[str, str, str, str, str, str, list[str] | None, dict[str, Answer]]

IMP = "Harnessimp"
IMP_ROOM = 3001  # Midgaard's temple
OUTDOORS = 3105  # Midgaard's Park Entrance: outdoors, so `weather` shows the sky
SEED_BASE = 1100

AUTO_TOGGLES = ["autoassist", "autoexit", "autogold", "autoloot", "autosac", "autosplit"]

# A prompt that uses every stock bust_a_prompt code (comm.c 1306-1460).
CODES_PROMPT = "prompt <%h/%Hhp %m/%Mm %v/%Vmv %xxp %Xtnl %gg %ssilver %aalign %e> %r %R %z %c%%"

# name, race, class, sex, alignment, weapon, customize answers (None: the
# default skills), and extra nanny answers ({regex: line or [lines]}).
CHARACTERS: list[Spec] = [
    ("Humage", "human", "mage", "m", "g", "dagger", None, {}),
    ("Elfmage", "elf", "mage", "f", "n", "sword", ["add combat", "add weaponsmaster", "done"], {}),
    ("Dwarfmage", "dwarf", "mage", "m", "e", "dagger", None, {}),
    ("Giantmage", "giant", "mage", "f", "g", "staff", ["add mage default", "add spear", "done"], {}),
    ("Humcleric", "human", "cleric", "f", "e", "mace", None, {}),
    ("Elfcleric", "elf", "cleric", "m", "g", "flail", None, {}),
    ("Dwarfcleric", "dwarf", "cleric", "f", "n", "flail", ["add weaponsmaster", "add benedictions", "done"], {}),
    ("Giantcleric", "giant", "cleric", "m", "e", "polearm", ["add cleric default", "add polearm", "done"], {}),
    ("Humthief", "human", "thief", "m", "n", "dagger", None, {}),
    ("Elfthief", "elf", "thief", "f", "e", "dagger", ["add thief default", "add whip", "done"], {}),
    ("Dwarfthief", "dwarf", "thief", "m", "g", "sword", None, {}),
    ("Giantthief", "giant", "thief", "f", "n", "axe", ["add axe", "add thief default", "done"], {}),
    ("Humwarrior", "human", "warrior", "f", "g", "axe", None, {}),
    ("Elfwarrior", "elf", "warrior", "m", "n", "mace", ["add axe", "add warrior default", "done"], {}),
    (
        "Dwarfwarrior",
        "dwarf",
        "warrior",
        "f",
        "e",
        "whip",
        [
            "done",
            "premise",
            "info weaponsmaster",
            "help bash",
            # Help at the customize menu (Task 11, wave 5): every help that
            # matches (act_info.c do_help 1795-1798 stops at the first only
            # outside CON_PLAYING and CON_GEN_GROUPS), a group's help, the
            # menu's own help, a help longer than a page (page_to_char,
            # then "menu choice" replaces the rest: comm.c nanny 2053) and
            # a word with no help.
            "help",
            "help combat",
            "help giant",
            "help prompt",
            "help frobnicate",
            "frobnicate",
            "add weaponsmaster",
            "add lore",
            "drop lore",
            "drop shield block",
            "add nosuchskill",
            "add weaponsmaster",
            "done",
            "add enhanced damage",
            "add third attack",
            "add trip",
            "add hide",
            "add dodge",
            "done",
        ],
        {r"You didn't pick anything": "list", r"You must take at least \d+ points": "learned"},
    ),
    (
        "Giantwarrior",
        "giant",
        "warrior",
        "m",
        "g",
        "polearm",
        None,
        {
            r"Did I get that right": ["n", "y"],
            r"what IS it, then\?": "Giantwarrior",
            r"Give me a password for": ["abc", "harnesspw"],
            r"Please retype password": ["wrongpw", "harnesspw"],
            r"Retype password: *$": "harnesspw",
            # Help at the race prompt: the races' help, a race's (only the
            # first match: GIANT, not 'GIANT STRENGTH'), and a word with no
            # help (Task 11, wave 5).
            r"What is your race": ["help", "help giant", "help frobnicate", "frog", "giant"],
            r"What IS your sex": "m",
            r"What is your sex": ["x", "m"],
            r"What IS your class": "warrior",
            r"Select a class": ["x", "warrior"],
            r"Which alignment": ["x", "g"],
            r"Customize \(Y/N\)\?": "x",
            r"Please answer \(Y/N\)": "n",
            r"Your choice\?": ["frobnicate", "polearm"],
        },
    ),
]

# Two more default warriors (weaponsmaster), so the default path picks
# every weapon too.
CHARACTERS += [
    ("Humstaff", "human", "warrior", "f", "e", "staff", None, {}),
    ("Dwarfwhip", "dwarf", "warrior", "m", "n", "whip", None, {}),
]

SNOOPED = "Giantwarrior"
KEPT_ALIAS = ("ii", "inventory")  # kept across the save (save.c fwrite_char "Alias")
KEPT_TOGGLE = "autoexit"  # off for a new character (comm.c CON_READ_MOTD); left on


def creation_answers(
    race: str,
    guild: str,
    sex: str,
    align: str,
    weapon: str,
    custom: list[str] | None,
    extra: dict[str, Answer],
) -> dict[str, Answer]:
    """The nanny answers for one character. ``extra`` comes first, so a
    list there (a refused answer first) wins over the plain answer."""
    answers = dict(extra)
    answers.setdefault(r"What is your race", race)
    answers.setdefault(r"What is your sex", sex)
    answers.setdefault(r"Select a class", guild)
    answers.setdefault(r"What IS your class", guild)
    answers.setdefault(r"What IS your sex", sex)
    answers.setdefault(r"Which alignment", align)
    answers.setdefault(r"Customize \(Y/N\)\?", "y" if custom else "n")
    answers.setdefault(r"Your choice\?", weapon)
    if custom:
        answers.setdefault(r"Choice \(add,drop,list,help\)\?", custom)
    return answers


SAVE_WAIT = 48  # do_save: WAIT_STATE(ch, 4 * PULSE_VIOLENCE) (act_comm.c 1456)


def wait_out(s: Session, who: str, wait: int) -> int:
    """``s.wait_out`` until the wait is over. Other output (a weather
    line at a tick, a mob) can bring a prompt before the empty line has
    run, and that ends the step early. Another empty line while the first
    still waits joins it, as one line on both servers (stock comm.c
    1203-1206; the port's TelnetClient._recv_byte), so it is sent until
    the passes add up to the wait and the pass that runs the line."""
    ran = 0
    while ran <= wait:
        step = s.wait_out(who)
        ran += max(passes or 0 for passes in step.passes.values()) or 1
    return ran


def cmd_paged(s: Session, who: str, line: str) -> StepRecord:
    """A command whose text may be paged: empty lines page through it
    (stock comm.c show_string: an empty line shows the next page)."""
    step = s.cmd(who, line)
    pages = 0
    while "pager" in step.ends.values() and pages < 40:
        step = s.cmd(who, "")
        pages += 1
    return step


def info_commands(s: Session, who: str) -> None:
    """The brief's information commands, in order."""
    for line in ("score", "inventory", "equipment"):
        s.cmd(who, line)
    for line in ("skills", "spells", "groups"):
        cmd_paged(s, who, line)
    for line in ("affects", "worth"):
        s.cmd(who, line)
    cmd_paged(s, who, "practice")
    for line in ("train", "time", "weather"):
        s.cmd(who, line)
    cmd_paged(s, who, "who")
    for line in ("where", "exits"):
        s.cmd(who, line)
    cmd_paged(s, who, "commands")
    cmd_paged(s, who, "help")
    # `prompt` alone turns the prompt off, so no sentinel follows it.
    s.send(who, "prompt", passes=2)
    s.cmd(who, "prompt")
    s.send(who, "prompt all", passes=2)
    s.send(who, "look", passes=2)
    s.send(who, CODES_PROMPT, passes=2)
    s.send(who, "look", passes=2)
    s.cmd(who, "prompt <<%h>>")
    s.cmd(who, "alias")
    s.cmd(who, "alias sc score")
    s.cmd(who, "alias")
    s.cmd(who, "sc")
    s.cmd(who, "unalias sc")
    s.cmd(who, "autolist")
    for toggle in AUTO_TOGGLES:
        s.cmd(who, toggle)
    s.cmd(who, "autolist")
    for toggle in AUTO_TOGGLES:
        s.cmd(who, toggle)
    s.cmd(who, "autolist")


def character(s: Session, index: int, spec: Spec) -> None:
    """Create one character from the spec on both servers, run the information commands on it, save it, quit and
    log it back in.
    """
    name, race, guild, sex, align, weapon, custom, extra = spec
    s.seed(SEED_BASE + index)
    s.login(name, answers=creation_answers(race, guild, sex, align, weapon, custom, extra))
    s.rngcheck()
    if name == SNOOPED:
        s.cmd(IMP, "snoop %s" % name)
    info_commands(s, name)
    s.cmd(name, "alias %s %s" % KEPT_ALIAS)
    s.cmd(name, KEPT_TOGGLE)
    s.rngcheck()
    s.cmd(IMP, "transfer %s %d" % (name, OUTDOORS))
    s.cmd(name, "save")
    wait_out(s, name, SAVE_WAIT)
    s.cmd(name, "quit")
    s.rngcheck()
    s.login(name)
    s.cmd(name, "alias")
    s.cmd(name, "autolist")
    s.cmd(name, KEPT_ALIAS[0])
    s.rngcheck()
    info_commands(s, name)
    s.cmd(name, "quit")
    s.rngcheck()


def steps(s: Session, characters: list[Spec] | None = None) -> None:
    """The scenario's steps: make the imp, then create each character (all of them unless a list is given)."""
    s.make_imp(IMP)
    s.cmd(IMP, "goto %d" % IMP_ROOM)
    for index, spec in enumerate(CHARACTERS if characters is None else characters):
        character(s, index, spec)
