"""The Task 14 reports reach the branches the task report claims (parity
wave 4, Task 14 fix round 1, finding I4; Diff Protocol step 7).

A sweep step that returns early matches stock just as well as one that
runs its branch, and a branch that hangs on a dice roll can stop showing
when anything before it moves the RNG. So a matching report alone does
not prove a branch ran. Each check below names a committed report, a step
label (an fnmatch glob: the combat rounds are all "step 11"), the player
whose transcript must hold the text (None: any player), and the text that
only the claimed branch prints (or, for ABSENT, an early return that must
not appear there).
"""

import fnmatch
import pathlib
import re

import pytest

from tools.difftest.scenarios import fight_specs

AUDITS = pathlib.Path(__file__).resolve().parents[2] / "docs" / "superpowers" / "audits"
STEP_RE = re.compile(r"^### Step \d+: `(?P<label>.*)`$", re.M)
PLAYER_RE = re.compile(r"^#### (?P<player>\S+)$", re.M)

# (report, step label glob, player or None, text the claimed branch prints)
PRESENT = [
    # do_flee (fight.c 2802-2859): the thief's sneak, Brawlo's wimpy flight
    # (damage 978-984) in a combat round, the wimpy mob's flight (967-976)
    ("fight_events", "Pardner: flee", "Pardner", "You snuck away safely."),
    ("fight_events", "step 11", "Brawlo", "You flee from combat!"),
    ("fight_events", "step 11", None, "The wimpy monster has fled!"),
    # the link-dead recall (damage 953-960) and check_assist (98-181)
    ("fight_events", "step 11", None, "prays for transportation!"),
    ("fight_events", "step 11", None, "screams and attacks!"),
    # char_update's trip home (update.c 633-641) and obj_update's decay
    ("fight_events", "step 23", "Harnessimp", "wanders on home."),
    ("fight_events", "step 23", None, "decays into dust."),
    # can_loot refuses another player's corpse (act_obj.c 58-86)
    ("fight_events", "Pardner: get all corpse", "Pardner", "You can't do that."),
    # a stunned fighter stops fighting while the mob still fights him
    # (fight.c damage 858-859): the stats before peace (fix round 1, minor 4)
    ("fight_events", "Harnessimp: stat char foe", "Harnessimp", "Fighting: Brawlo"),
    # spec_nasty, spec_guard and spec_executioner (special.c 323-375, 790-846, 721-754)
    ("fight_specs", "*", "Brawlo", "rips apart your coin purse"),
    ("fight_specs", "*", None, "The cityguard yells 'Brawlo is a KILLER!"),
    ("fight_specs", "*", None, "The cityguard yells 'Brawlo is a THIEF!"),
    ("fight_specs", "*", None, "Hassan yells 'Brawlo is a KILLER!"),
    ("fight_specs", "*", None, "Hassan yells 'Brawlo is a THIEF!"),
    # I1: Primus kills the level-1 and level-10 fighter during its load;
    # Hassan and the Lawyer are fought all the same
    ("fights_1", "Harnessimp: load mob 9011", "Brawlo", "You have been KILLED!!"),
    ("fights_1", "Brawlo: kill foe", "Brawlo", "Hassan"),
    ("fights_1", "Brawlo: kill foe", "Brawlo", "Lawyer from Hell"),
    ("fights_10", "Harnessimp: load mob 9011", "Brawlo", "You have been KILLED!!"),
    ("fights_10", "Brawlo: kill foe", "Brawlo", "Hassan"),
    ("fights_10", "Brawlo: kill foe", "Brawlo", "Lawyer from Hell"),
    # I3: casts by charmed characters (act_comm.c do_order 1609-1692,
    # magic.c do_cast 388-404) and the NPC kick-dirt early return
    # (fight.c 2347-2353)
    ("fight_specs", "Harnessimp: cast 'charm person' Magpie", "Harnessimp", "Magpie looks at you with adoring eyes."),
    (
        "fight_specs",
        "Harnessimp: order Magpie cast 'magic missile' foe",
        "Magpie",
        "Harnessimp orders you to 'cast 'magic missile' foe'.",
    ),
    ("fight_specs", "Harnessimp: order Magpie cast 'magic missile' foe", "Magpie", "Your magic missile"),
    (
        "fight_specs",
        "Harnessimp: order Magpie cast 'magic missile' Harnessimp",
        "Magpie",
        "Join a clan if you want to kill players.",
    ),
    ("fight_specs", "Harnessimp: cast 'charm person' foe", "Harnessimp", "The beggar looks at you with adoring eyes."),
    (
        "fight_specs",
        "Harnessimp: cast 'magic missile' Harnessimp",
        "Harnessimp",
        "You can't do that on your own follower.",
    ),
    ("fight_specs", "Harnessimp: dirt", "Harnessimp", "You get your feet dirty."),
]

# (report, step label glob, player or None, an early return that must not appear there)
ABSENT = [
    # I1: a fighter left resting after a death answers every `kill` so
    ("fights_1", "*", None, "Nah... You feel too relaxed..."),
    ("fights_10", "*", None, "Nah... You feel too relaxed..."),
    ("fights_30", "*", None, "Nah... You feel too relaxed..."),
    ("fights_50", "*", None, "Nah... You feel too relaxed..."),
    ("fight_events", "*", None, "Nah... You feel too relaxed..."),
    ("fight_specs", "*", None, "Nah... You feel too relaxed..."),
]


def _steps(report):
    """[(label, body, {player: their part of the body})] for a report.
    The body leaves out the "### Step N: `<label>`" line: a label that
    holds the text would pass every check."""
    path = AUDITS / ("2026-10-12-diff-%s.md" % report)
    if not path.is_file():
        pytest.skip("no report %s" % path.name)
    text = path.read_text()
    # The steps end where the report's next section starts ("## Triage"):
    # the triage notes quote texts that must not count as a step's output.
    triage = text.find("\n## ", text.find("\n## Steps") + 1)
    if triage >= 0:
        text = text[:triage]
    starts = [(m.start(), m.group("label")) for m in STEP_RE.finditer(text)]
    steps = []
    for index, (start, name) in enumerate(starts):
        end = starts[index + 1][0] if index + 1 < len(starts) else len(text)
        body = text[text.index("\n", start) + 1 : end]
        parts = [(m.start(), m.group("player")) for m in PLAYER_RE.finditer(body)]
        players = {}
        for i, (part_start, who) in enumerate(parts):
            part_end = parts[i + 1][0] if i + 1 < len(parts) else len(body)
            players[who] = players.get(who, "") + body[part_start:part_end]
        steps.append((name, body, players))
    return steps


def _blocks(report, label, player):
    """The text of each matching step (or of the player's part of it)."""
    found = []
    for name, body, players in _steps(report):
        if not fnmatch.fnmatchcase(name, label):
            continue
        if player is None:
            found.append(body)
        elif player in players:
            found.append(players[player])
    return found


@pytest.mark.parametrize("report, label, player, text", PRESENT)
def test_the_claimed_branch_prints_its_own_text(report, label, player, text):
    blocks = _blocks(report, label, player)
    assert blocks, "no step %r (player %s) in %s" % (label, player, report)
    assert any(text in block for block in blocks), "%s %r (%s) never printed %r" % (report, label, player, text)


@pytest.mark.parametrize("report, label, player, text", ABSENT)
def test_the_step_did_not_return_early(report, label, player, text):
    blocks = _blocks(report, label, player)
    assert blocks, "no step %r in %s" % (label, report)
    assert not any(text in block for block in blocks), "%s %r printed %r" % (report, label, text)


@pytest.mark.parametrize("vnum, keyword", fight_specs.CASTERS)
def test_every_spec_caster_casts(vnum, keyword):
    """Fix round 1, minor 2: each spec_fun fight shows the warrior a cast
    (fight_specs.CAST_MARKS), between the mob's load and the `peace`
    that ends its fight. Counting the mob as a proven caster needs it."""
    steps = _steps("fight_specs")
    loads = [i for i, (name, _, _) in enumerate(steps) if name == "Harnessimp: load mob %d" % vnum]
    assert loads, "fight_specs never loads %d" % vnum
    start = loads[0]
    end = next(i for i in range(start, len(steps)) if steps[i][0] == "Harnessimp: peace")
    text = "".join(players.get(fight_specs.BRAWLO, "") for _, _, players in steps[start:end])
    assert any(mark in text for mark in fight_specs.CAST_MARKS), "%s (%d) showed Brawlo no cast" % (keyword, vnum)


def test_the_stunned_fighter_stopped_while_the_mob_still_fights_him():
    """Fix round 1, minor 4 (wave 4 parked minor 5): fight.c damage
    858-859 stops a stunned victim's fight, and the mob still fights him.
    PRESENT proves only the beggar's half ("Fighting: Brawlo" at `stat
    char foe`). This ties Brawlo's half to the same moment: the step just
    before that `stat char foe` is `stat char Brawlo`, and it shows him
    stunned and fighting no one."""
    steps = _steps("fight_events")
    foes = [
        i
        for i, (name, _, players) in enumerate(steps)
        if name == "Harnessimp: stat char foe" and "Fighting: Brawlo" in players.get("Harnessimp", "")
    ]
    assert foes, "no `stat char foe` step shows Fighting: Brawlo"
    tied = []
    for i in foes:
        name, _, players = steps[i - 1]
        text = players.get("Harnessimp", "")
        if (
            name == "Harnessimp: stat char Brawlo"
            and "Name: Brawlo\n" in text
            and "Position: stunned" in text
            and "\nFighting: (none)\n" in text
        ):
            tied.append(i)
    assert tied, "no `stat char foe` with Fighting: Brawlo follows Brawlo's own Fighting: (none)"
