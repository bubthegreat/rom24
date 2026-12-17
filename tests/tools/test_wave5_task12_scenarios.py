"""The mortal-command sweep (tools/difftest/scenarios/mortal_more.py),
parity wave 5, Task 12.

Pure Python: a recording session stands in for the two servers."""

import pathlib
import re

import pytest

from tools.difftest.scenarios import mortal_more

M = mortal_more


class Recorder:
    def __init__(self):
        self.calls = []

    def make_imp(self, name):
        self.calls.append(("make_imp", name))

    def login(self, name, answers=(), player=None, until=None, imp=False):
        self.calls.append(("login", name))

    def cmd(self, who, line, label=None):
        self.calls.append(("cmd", who, line))

    def wait_out(self, who):
        self.calls.append(("wait", who))

    def seed(self, n):
        self.calls.append(("seed", n))

    def rngcheck(self):
        self.calls.append(("rng",))

    def files(self, *names):
        self.calls.append(("files",) + names)


def _calls():
    rec = Recorder()
    M.steps(rec)
    return rec.calls


# The lines that set a wait state in stock's transcript (fight.c do_murder
# 2711, do_kill 2645, do_backstab 2779; magic.c do_cast 537; healer.c
# do_heal 160), by (who, line, which use of that line).
LAGS = [
    (M.PILGRIM, "murder beggar", 0),
    (M.PILGRIM, "murder %s" % M.RIVAL, 1),  # the first is refused by is_safe
    (M.RIVAL, "cast summon %s" % M.PILGRIM, 0),
    (M.RIVAL, "cast summon %s" % M.PILGRIM, 1),
    (M.PILGRIM, "bs beggar", 1),  # the first finds the beggar hurt
    (M.PILGRIM, "hit beggar", 0),
    (M.PILGRIM, "heal light", 1),  # the first has no gold
    (M.PILGRIM, "heal mana", 0),
    (M.PILGRIM, "heal refresh", 0),
]


def test_every_lagging_command_is_waited_out():
    """Global Constraints, "Sweep scenarios wait out lag": the player's next
    call is a wait_out, and only the imp acts in between."""
    calls = _calls()
    for who, line, nth in LAGS:
        at = [i for i, call in enumerate(calls) if call == ("cmd", who, line)][nth]
        later = next(call for call in calls[at + 1 :] if call[0] in ("cmd", "wait") and call[1] != M.IMP)
        assert later == ("wait", who), (who, line, nth, later)


def test_each_section_seeds_first_and_checks_the_rng_last():
    calls = _calls()
    seeds = [i for i, call in enumerate(calls) if call[0] == "seed"]
    assert [calls[i][1] for i in seeds] == [M.SEED + n for n in range(13)]
    for i in seeds[1:]:
        assert calls[i - 1] == ("rng",), calls[i - 3 : i + 1]
    assert calls[-1] == ("rng",)


def test_bug_and_typo_files_are_compared_across_the_two_names():
    """Wave-5 ruling "bug and typo file names stay"."""
    calls = _calls()
    files = [call for call in calls if call[0] == "files"]
    assert files == [("files", ("bugs.txt", "bug.txt"), ("typos.txt", "typo.txt"))]
    at = calls.index(files[0])
    typed = [call[2] for call in calls[:at] if call[0] == "cmd"]
    assert any(line.startswith("bug ") for line in typed) and "bug" in typed
    assert any(line.startswith("typo ") for line in typed) and "typo" in typed


def test_the_sweep_types_every_command_the_audit_listed():
    words = {call[2].split()[0] if call[2][:1].isalnum() else call[2][:1] for call in _calls() if call[0] == "cmd"}
    listed = "hit areas bug compare consider count info read socials show typo alia brief combine compact delet"
    listed += " noloot nosummon outfit heal bs murde murder gain go qui rent '"
    assert set(listed.split()) <= words


def test_consider_checks_each_side_of_each_level_gap():
    """act_info.c do_consider 2348-2354: <= -10, -5, -2, 1, 4, 9."""
    for limit in (-10, -5, -2, 1, 4, 9):
        assert limit in M.CONSIDER_GAPS and limit + 1 in M.CONSIDER_GAPS
    calls = _calls()
    levels = [call[2] for call in calls if call[0] == "cmd" and call[2].startswith("set char beggar level ")]
    assert ["set char beggar level %d" % (M.PILGRIM_LEVEL + gap) for gap in M.CONSIDER_GAPS] == [
        line for line in levels if int(line.split()[-1]) not in (5, M.PILGRIM_LEVEL)
    ]


# -- the committed report: each claimed branch printed its own text -------------

AUDITS = pathlib.Path(__file__).resolve().parents[2] / "docs" / "superpowers" / "audits"
REPORT = AUDITS / "2026-10-13-diff-mortal_more.md"
STEP_RE = re.compile(r"^### Step \d+: `(?P<label>.*)`$", re.M)
FILES = "files: bugs.txt (port bug.txt) typos.txt (port typo.txt)"

# (step label, text that only the claimed branch prints)
PRESENT = [
    # outfit (act_wiz.c do_outfit 232-292)
    ("Pilgrim: equipment", "Nothing."),
    ("Pilgrim: outfit", "You have been equipped by Mota."),
    ("Pilgrim: equipment", "<wielded>           a sub issue sword"),
    ("Pilgrim: equipment", "<wielded>           a small sword"),
    ("Pilgrim: outfit", "Find it yourself!"),
    # murder (fight.c 2654-2720); murder is a level-5 entry
    ("Quester: murder beggar", "Huh?"),
    ("Pilgrim: murde beggar", "If you want to MURDER, spell it out."),
    ("Pilgrim: murder", "Murder whom?"),
    ("Pilgrim: murder nobody", "They aren't here."),
    ("Pilgrim: murder pilgrim", "Suicide is a mortal sin."),
    ("Pilgrim: murder beggar", "Your slash"),
    ("Pilgrim: murder beggar", "You do the best you can!"),
    ("Pilgrim: murder beggar", "Kill stealing is not permitted."),
    ("Pilgrim: murder Rival", "Join a clan if you want to kill players."),
    ("Pilgrim: murder Rival", "Rival yells 'Help!  I am being attacked by Pilgrim!'"),
    ("Pilgrim: murder Rival", "*** You are now a KILLER!! ***"),
    # consider (act_info.c 2321-2357, fight.c is_safe)
    ("Pilgrim: consider", "Consider killing whom?"),
    ("Pilgrim: consider nobody", "They're not here."),
    ("Pilgrim: consider self", "The perfect match!"),
    ("Pilgrim: consider beggar", "You can kill the beggar naked and weaponless."),
    ("Pilgrim: consider beggar", "The beggar is no match for you."),
    ("Pilgrim: consider beggar", "The beggar looks like an easy kill."),
    ("Pilgrim: consider beggar", "The perfect match!"),
    ("Pilgrim: consider beggar", "The beggar says 'Do you feel lucky, punk?'."),
    ("Pilgrim: consider beggar", "The beggar laughs at you mercilessly."),
    ("Pilgrim: consider beggar", "Death will thank you for your gift."),
    ("Pilgrim: consider guildmaster", "I don't think Mota would approve."),
    ("Pilgrim: consider guildmaster", "Don't even think about it."),
    ("Quester: consider Pilgrim", "Join a clan if you want to kill players."),
    ("Pilgrim: consider Quester", "They aren't in a clan, leave them alone."),
    ("Pilgrim: consider Quester", "Quester says 'Do you feel lucky, punk?'."),
    ("Quester: consider Pilgrim", "Pilgrim looks like an easy kill."),
    ("Rival: consider Pilgrim", "Pick on someone your own size."),
    # gain (skills.c 44-247)
    ("Pilgrim: gain list", "You can't do that here."),
    ("Pilgrim: gain", "The guildmaster says 'Pardon me?'"),
    ("Pilgrim: gain list", "skill              cost"),
    ("Pilgrim: gain convert", "The guildmaster tells you 'You are not yet ready.'"),
    ("Pilgrim: gain convert", "The guildmaster helps you apply your practice to training"),
    ("Pilgrim: gain points", "The guildmaster tells you 'You are not yet ready.'"),
    ("Pilgrim: gain points", "The guildmaster tells you 'There would be no point in that.'"),
    ("Rival: gain points", "The guildmaster trains you, and you feel more at ease with your skills."),
    ("Pilgrim: gain thief default", "You already know that group!"),
    ("Pilgrim: gain enchantment", "That group is beyond your powers."),
    ("Pilgrim: gain weather", "You are not yet ready for that group."),
    ("Pilgrim: gain weather", "The guildmaster trains you in the art of weather"),
    ("Pilgrim: gain fireball", "You must learn the full group."),
    ("Pilgrim: gain backstab", "You already know that skill!"),
    ("Pilgrim: gain bash", "That skill is beyond your powers."),
    ("Pilgrim: gain lore", "You are not yet ready for that skill."),
    ("Pilgrim: gain lore", "The guildmaster trains you in the art of lore"),
    ("Pilgrim: gain rom basics", "I do not understand..."),
    ("Pilgrim: gain frobnicate", "I do not understand..."),
    # combine and compact (act_info.c 834-913)
    ("Pilgrim: inventory", "( 3) a bread"),
    ("Pilgrim: look", "( 2) A loaf of bread is here."),
    ("Pilgrim: combine", "Long inventory selected."),
    ("Pilgrim: combine", "Combined inventory selected."),
    ("Pilgrim: compact", "Compact mode set."),
    ("Pilgrim: compact", "Compact mode removed."),
    # nosummon and noloot, with a summon and a corpse loot
    ("Pilgrim: nosummon", "You are no longer immune to summon."),
    ("Rival: cast summon Pilgrim", "Pilgrim arrives suddenly."),
    ("Pilgrim: nosummon", "You are now immune to summoning."),
    ("Rival: cast summon Pilgrim", "You failed."),
    ("Pilgrim: noloot", "Your corpse may now be looted."),
    ("Rival: get all corpse", "You can't do that."),
    ("Rival: get bread corpse", "You get a bread from the corpse of Pilgrim."),
    ("Pilgrim: noloot", "Your corpse is now safe from thieves."),
    ("Rival: get corpse", "Corpse looting is not permitted."),
    ("Pilgrim: get all corpse", "You get a sub issue sword from the corpse of Pilgrim."),
    # the guards; qui runs quiet and go runs gossip (interp.c 421-428)
    ("Pilgrim: rent", "There is no rent here.  Just save and quit."),
    ("Pilgrim: alia", "I'm sorry, alias must be entered in full."),
    ("Pilgrim: delet", "You must type the full command to delete yourself."),
    ("Pilgrim: qui", "From now on, you will only hear says and emotes."),
    ("Pilgrim: qui", "Quiet mode removed."),
    ("Pilgrim: go north", "You gossip 'north'"),
    ("Pilgrim: 'Hello from Limbo.", "You say 'Hello from Limbo.'"),
    ("Pilgrim: '", "Say what?"),
    # bs is do_backstab (fight.c 2727-2800); hit is do_kill
    ("Pilgrim: bs", "Backstab whom?"),
    ("Pilgrim: bs pilgrim", "How can you sneak up on yourself?"),
    ("Pilgrim: bs beggar", "The beggar is hurt and suspicious ... you can't sneak up."),
    ("Pilgrim: bs beggar", "Your backstab"),
    ("Pilgrim: bs beggar", "You're facing the wrong end."),
    ("Pilgrim: hit", "Kill whom?"),
    ("Pilgrim: hit pilgrim", "You hit yourself.  Ouch!"),
    ("Pilgrim: hit beggar", "Your slash"),
    # the information commands
    ("Pilgrim: areas", "Midgaard"),
    ("Pilgrim: areas all", "No argument is used with this command."),
    ("Pilgrim: socials", "gack        kiss"),
    ("Pilgrim: show", "Affects will now be shown in score."),
    ("Pilgrim: score", "You are not affected by any spells."),  # do_score shows do_affects
    ("Pilgrim: show", "Affects will no longer be shown in score."),
    ("Pilgrim: brief", "Short descriptions activated."),
    ("Pilgrim: look", "Rival is here."),
    ("Pilgrim: brief", "Full descriptions activated."),
    ("Pilgrim: info", "Creation points: 40"),
    ("Pilgrim: info all", "warrior default"),
    ("Pilgrim: info weather", "control weather"),
    ("Pilgrim: info frobnicate", "No group of that name exist."),
    ("Pilgrim: read", "Limbo"),
    ("Pilgrim: read cap", "A leather cap is lying on the ground."),
    ("Pilgrim: compare", "Compare what to what?"),
    ("Pilgrim: compare frobnicate", "You do not have that item."),
    ("Pilgrim: compare cap", "You aren't wearing anything comparable."),
    ("Pilgrim: compare long", "A long sword looks better than a sub issue sword."),
    ("Pilgrim: compare small", "A small sword looks worse than a sub issue sword."),
    ("Pilgrim: compare small small", "You compare a small sword to itself.  It looks about the same."),
    ("Pilgrim: compare cap long", "You can't compare a leather cap and a long sword."),
    ("Pilgrim: compare bread 2.bread", "You can't compare a bread and a bread."),
    ("Pilgrim: compare cap", "A leather cap and a leather cap look about the same."),
    ("Pilgrim: compare cap", "A leather cap looks better than a leather cap."),
    # heal (healer.c 41-190)
    ("Pilgrim: heal", "You can't do that here."),
    ("Pilgrim: heal", "The healer says 'I offer the following spells:'"),
    ("Pilgrim: heal frobnicate", "The healer says 'Type 'heal' for a list of spells.'"),
    ("Pilgrim: heal light", "The healer says 'You do not have enough gold for my services.'"),
    ("Pilgrim: heal light", "The healer utters the words 'judicandus dies'."),
    ("Pilgrim: heal mana", "A warm glow passes through you."),
    ("Pilgrim: heal refresh", "The healer utters the words 'candusima'."),
    # count (act_info.c 2082-2102)
    ("Pilgrim: count", "There are 4 characters on, the most so far today."),
    ("Pilgrim: count", "There are 3 characters on, the most on today was 4."),
    # bug and typo, and the NPC branches
    ("Pilgrim: bug The beggar in Limbo never begs.", "Bug logged."),
    ("Pilgrim: typo Teh beggar.", "Typo logged."),
    ("Pilgrim: bug", "Bug logged."),
    (FILES, "[    2] Pilgrim: The beggar in Limbo never begs."),
    (FILES, "[    1] Rival: A second line, from The Void."),
    (FILES, "[    2] Pilgrim: Teh beggar."),
    ("Harnessimp: nosummon", "You are now immune to summoning."),
    ("Harnessimp: stat mob beggar", "Immune: summon"),
    ("Harnessimp: nosummon", "You are no longer immune to summon."),
    ("Harnessimp: outfit", "Find it yourself!"),
    ("Harnessimp: bug A bug from a mob.", "Bug logged."),
]

# (step label, a text that must not appear there)
ABSENT = [
    (FILES, "A bug from a mob."),  # append_file writes nothing for an NPC (db.c 3261-3262)
    (FILES, "A typo from a mob."),
]


def test_the_mortal_more_report_is_where_the_tests_look():
    """The report tests below skip when it is missing. A rename or a move
    (a .md.gz, say) must fail here, not skip them all."""
    assert REPORT.is_file(), REPORT


def _sections(label):
    if not REPORT.is_file():
        pytest.skip("no report %s" % REPORT.name)
    text = REPORT.read_text()
    starts = [(m.start(), m.group("label")) for m in STEP_RE.finditer(text)]
    found = []
    for index, (start, name) in enumerate(starts):
        end = starts[index + 1][0] if index + 1 < len(starts) else len(text)
        if name == label:
            found.append(text[text.index("\n", start) + 1 : end])
    return found


@pytest.mark.parametrize("label, text", PRESENT)
def test_the_claimed_branch_prints_its_own_text(label, text):
    sections = _sections(label)
    assert sections, "no step %r" % label
    assert any(text in section for section in sections), "%r never printed %r" % (label, text)


@pytest.mark.parametrize("label, text", ABSENT)
def test_the_step_does_not_show(label, text):
    sections = _sections(label)
    assert sections, "no step %r" % label
    assert not any(text in section for section in sections), "%r printed %r" % (label, text)


# do_consider (act_info.c 2348-2354), by CONSIDER_GAPS: the one text each gap
# prints. The twelve steps share one label, so they are read in order.
CONSIDER_TEXT = {
    -10: "You can kill the beggar naked and weaponless.",
    -9: "The beggar is no match for you.",
    -5: "The beggar is no match for you.",
    -4: "The beggar looks like an easy kill.",
    -2: "The beggar looks like an easy kill.",
    -1: "The perfect match!",
    1: "The perfect match!",
    2: "The beggar says 'Do you feel lucky, punk?'.",
    4: "The beggar says 'Do you feel lucky, punk?'.",
    5: "The beggar laughs at you mercilessly.",
    9: "The beggar laughs at you mercilessly.",
    10: "Death will thank you for your gift.",
}


def test_each_consider_gap_prints_its_own_text():
    """The level-gap steps all read "Pilgrim: consider beggar", so a PRESENT
    row cannot say which gap printed which text. Take the steps in order,
    one per CONSIDER_GAPS entry, and each shows its own text and no other."""
    sections = _sections("Pilgrim: consider beggar")
    assert len(sections) == len(M.CONSIDER_GAPS)
    assert set(CONSIDER_TEXT) == set(M.CONSIDER_GAPS)
    every = set(CONSIDER_TEXT.values())
    for gap, section in zip(M.CONSIDER_GAPS, sections):
        shown = {text for text in every if text in section}
        assert shown == {CONSIDER_TEXT[gap]}, (gap, shown)


def _all_steps():
    """Every step of the report in order: (label, number, body)."""
    if not REPORT.is_file():
        pytest.skip("no report %s" % REPORT.name)
    text = REPORT.read_text()
    found = list(re.finditer(r"^### Step (?P<n>\d+): `(?P<label>.*)`$", text, re.M))
    return [
        (
            m.group("label"),
            int(m.group("n")),
            text[m.end() : found[i + 1].start() if i + 1 < len(found) else len(text)],
        )
        for i, m in enumerate(found)
    ]


def _shown(body):
    """The lines of a step's output block, with the blank ones kept."""
    return re.search(r"```text\n(.*?)```", body, re.S).group(1).split("\n")[:-1]


def test_compact_drops_the_blank_line_before_the_prompt_and_only_then():
    """act_info.c do_compact 834-846, comm.c bust_a_prompt: with compact off
    each reply ends with a blank line before the prompt; with it on, the
    blank line is gone. The steps share their labels with others, so they
    are found by position: the two `compact` steps and their neighbours."""
    steps = _all_steps()
    labels = [label for label, _n, _body in steps]
    first = labels.index("Pilgrim: compact")
    assert labels[first - 1 : first + 3] == [
        "Pilgrim: inventory",
        "Pilgrim: compact",
        "Pilgrim: inventory",
        "Pilgrim: look",
    ]
    assert labels[first + 3 : first + 5] == ["Pilgrim: compact", "Pilgrim: look"]
    before, on, inv_on, look_on, off, look_off = (steps[first - 1 + i][2] for i in range(6))
    assert "Compact mode set." in on and "Compact mode removed." in off
    assert "( 3) a bread" in before and "( 3) a bread" in inv_on

    def prompt(body):
        return _shown(body)[-1]

    def blank_before(body):
        return _shown(body)[-2] == ""

    for body in (before, look_off):  # compact off: a blank line, then the prompt
        assert prompt(body).startswith("<<") and blank_before(body)
    for body in (inv_on, look_on):  # compact on: none
        assert prompt(body).startswith("<<") and not blank_before(body)
    # The same replies, one line shorter: 4 -> 3 and 11 -> 10.
    assert "(4 lines)" in before and "(3 lines)" in inv_on
    assert "(10 lines)" in look_on and "(11 lines)" in look_off


def test_the_report_has_no_hunk_left_and_no_lag():
    if not REPORT.is_file():
        pytest.skip("no report %s" % REPORT.name)
    head = REPORT.read_text()[:3000]
    assert "| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace)" in head
    assert "| Lagged steps | none |" in head


def test_each_file_holds_one_line_for_each_bug_or_typo_with_text():
    """An empty bug or typo writes no line (db.c append_file 3261-3262):
    each file holds Pilgrim's line and Rival's, in that order."""
    (section,) = _sections(FILES)
    for name, pilgrim, rival in (
        ("bugs.txt (port bug.txt)", "The beggar in Limbo never begs.", "A second line, from The Void."),
        ("typos.txt (port typo.txt)", "Teh beggar.", "A second typo."),
    ):
        part = section.split("#### %s\n" % name, 1)[1]
        block = re.search(r"```text\n(.*?)```", part, re.S).group(1)
        lines = [line for line in block.splitlines() if line.strip()]
        assert lines == ["[    2] Pilgrim: %s" % pilgrim, "[    1] Rival: %s" % rival]
