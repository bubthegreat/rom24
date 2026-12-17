"""The Task 16 reports reach the branches the task report claims (parity
wave 4, Task 16 fix round 1, finding M10; Diff Protocol step 7).

A sweep step that returns early ("They aren't playing.", "You can't find
them.", "Target not found.") matches stock just as well as one that runs
its branch, so a matching report alone does not prove a branch ran. Each
check below names a step of a committed report and the text that only
the claimed branch prints (or, for `absent`, an early-return text that
must not appear there).
"""

import pathlib
import re

import pytest

AUDITS = pathlib.Path(__file__).resolve().parents[2] / "docs" / "superpowers" / "audits"
STEP_RE = re.compile(r"^### Step \d+: `(?P<label>.*)`$", re.M)

# (report, step label, text the claimed branch prints)
PRESENT = [
    # imm_world: guild's branches (act_wiz.c do_guild 177-230) and the clan they leave
    ("imm_world", "Harnessimp: guild viewer bogusclan", "No such clan exists."),
    ("imm_world", "Harnessimp: guild viewer loner", "They are now a loner."),
    ("imm_world", "Harnessimp: guild viewer none", "They are now clanless."),
    ("imm_world", "Harnessimp: guild viewer n", "They are now clanless."),
    ("imm_world", "Harnessimp: whois viewer", "[ Loner ] Viewer the Renamed"),
    # the echoes reach a mortal (do_pecho 731-776)
    ("imm_world", "Harnessimp: pecho viewer A personal echo.", "personal> A personal echo."),
    ("imm_world", "Lowgod: pecho viewer A lower echo to a mortal.", "personal> A lower echo to a mortal."),
    # clone: recursive_clone with obj_check (2294-2309), a mob's equipment (2409-2419)
    ("imm_world", "Lowgod: look in bag", "a small sword"),
    ("imm_world", "Lowgod: look in 2.bag", "a long sword"),
    ("imm_world", "Lowgod: clone obj scimitar", "Your powers are not great enough for such a task."),
    ("imm_world", "Lowgod: clone mob acolyte", "Your powers are not great enough for such a task."),
    ("imm_world", "Harnessimp: look wimpy", "<worn on head>      a sub issue helmet"),
    # set skill shown before it is overwritten; memory's live count; dump's files
    ("imm_world", "Viewer: practice", "dagger              75%"),
    ("imm_world", "Harnessimp: memory", "(in use)"),
    ("imm_world", "files: mem.dmp mob.dmp obj.dmp", "Mobile Analysis"),
    ("imm_world", "files: mem.dmp mob.dmp obj.dmp", "Object Analysis"),
    # imm_punish: trust, log, the private room, snoop loops, link-dead, peace
    ("imm_punish", "Victim: score", "You are trusted at level 10."),
    ("imm_punish", "Victim: say A logged line.", "Log Victim: say A logged line."),
    ("imm_punish", "Bystander: say Everyone is logged.", "Log Bystander: say Everyone is logged."),
    ("imm_punish", "Lowgod: snoop victim", "That character is in a private room."),
    ("imm_punish", "Lowgod: force victim look", "That character is in a private room."),
    ("imm_punish", "Bystander: snoop lowgod", "No snoop loops."),
    ("imm_punish", "Harnessimp: snoop bystander", "No descriptor to snoop."),
    ("imm_punish", "Victim: kill monster", "the monster"),
    ("imm_punish", "Harnessimp: slay monster", "You slay"),
    ("imm_punish", "Harnessimp: pardon victim killer", "Killer flag removed."),
    ("imm_punish", "Harnessimp: pardon victim thief", "Thief flag removed."),
    ("imm_punish", "Victim: say I am frozen.", "You're totally frozen!"),
    # imm_info: an object in a room, a private room, smote, wiznet
    ("imm_info", "Harnessimp: at 3.pit look", "By the Temple Altar"),
    ("imm_info", "Harnessimp: violate 3161", "Melancholy's Room"),
    ("imm_info", "Harnessimp: goto 3161", "That room is private right now."),
    ("imm_info", "Harnessimp: smote Harnessimp waves at Viewer.", "Harnessimp waves at you."),
    ("imm_info", "Harnessimp: wiznet logins", "You will now see logins on wiznet."),
    # imm_switch: through the body and to a linked NPC
    ("imm_switch", "Harnessimp: switch 2.monster", "Ok."),
    (
        "imm_switch",
        "Hearer: tell 2.monster A tell to a linked monster.",
        "Hearer tells you 'A tell to a linked monster.'",
    ),
    ("imm_switch", "Farer: tell harnessimp Are you there?", "seems to have misplaced his link"),
    ("imm_switch", "Harnessimp: replay", "Farer tells you 'Are you there?'"),
    ("imm_switch", "Harnessimp: mwhere", "Harnessimp (in the body of the monster)"),
    # imm_server and imm_reboot: the final steps and the bans
    ("imm_server", "Harnessimp: shutdown", "Shutdown by Harnessimp."),
    ("imm_server", "Harnessimp: shutdown", "Your victim has left the game."),
    ("imm_server", "Lowgod: allow forever.com", "You are not powerful enough to lift that ban."),
    ("imm_server", "Lowgod: ban badsite.com", "That ban was set by a higher power."),
    ("imm_server", "Mortal: say Logged.", "Log Mortal: say Logged."),
    ("imm_reboot", "Rebooter: reboot", "Reboot by Rebooter."),
]

# (report, step label, an early return that must not appear there)
ABSENT = [
    ("imm_world", "Harnessimp: flag char viewer aff - invisible", "You can't find them."),
    ("imm_world", "Harnessimp: flag char viewer plr holylight", "You can't find them."),
    ("imm_world", "Harnessimp: guild viewer none", "They aren't playing."),
    ("imm_world", "Harnessimp: pecho viewer A personal echo.", "Target not found."),
    ("imm_world", "Lowgod: pecho viewer A lower echo to a mortal.", "Target not found."),
    ("imm_world", "Lowgod: look in bag", "a long sword"),
]


def _sections(report, label):
    path = AUDITS / ("2026-10-12-diff-%s.md" % report)
    if not path.is_file():
        pytest.skip("no report %s" % path.name)
    text = path.read_text()
    starts = [(m.start(), m.group("label")) for m in STEP_RE.finditer(text)]
    found = []
    for index, (start, name) in enumerate(starts):
        end = starts[index + 1][0] if index + 1 < len(starts) else len(text)
        if name == label:
            # Leave out the "### Step N: `<label>`" line: a label that holds
            # the text (a pecho's own words) would pass every check.
            body = text.index("\n", start) + 1
            found.append(text[body:end])
    return found


@pytest.mark.parametrize("report, label, text", PRESENT)
def test_the_claimed_branch_prints_its_own_text(report, label, text):
    sections = _sections(report, label)
    assert sections, "no step %r in %s" % (label, report)
    assert any(text in section for section in sections), "%s %r never printed %r" % (report, label, text)


@pytest.mark.parametrize("report, label, text", ABSENT)
def test_the_step_did_not_return_early(report, label, text):
    sections = _sections(report, label)
    assert sections, "no step %r in %s" % (label, report)
    assert not any(text in section for section in sections), "%s %r printed %r" % (report, label, text)
