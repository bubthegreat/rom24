"""The Task 11 sweeps (tools/difftest/scenarios/creation.py, idle_reset.py
and login_paths.py, parity wave 4). Pure Python: the scenario tables, and
a recording session for the pass budget."""

import itertools
import types

from tools.difftest import scenario
from tools.difftest.scenarios import creation, idle_reset, login_paths

# Stock const.c: pc_race_table (its "null race" is not a choice),
# class_table and weapon_table.
RACES = ["human", "elf", "dwarf", "giant"]
CLASSES = ["mage", "cleric", "thief", "warrior"]
WEAPONS = ["sword", "mace", "dagger", "axe", "staff", "flail", "whip", "polearm"]


def test_creation_makes_every_race_and_class_pair():
    pairs = {(race, guild) for _name, race, guild, *_ in creation.CHARACTERS}
    assert pairs == set(itertools.product(RACES, CLASSES))


def test_creation_spreads_alignment_sex_and_skills():
    specs = creation.CHARACTERS
    aligns = [spec[4] for spec in specs]
    assert {a: aligns.count(a) for a in "gne"} == {"g": 6, "n": 6, "e": 6}
    assert {spec[3] for spec in specs} == {"m", "f"}
    assert sum(1 for spec in specs if spec[6]) == 8
    assert len({spec[0] for spec in specs}) == len(specs), "one name each"


def test_creation_picks_every_weapon_on_each_path():
    """Fix round 1, M3: the default skills (CON_DEFAULT_CHOICE "n") and
    the customize menu (CON_GEN_GROUPS) each reach CON_PICK_WEAPON with
    every weapon in stock's weapon_table."""
    default = {spec[5] for spec in creation.CHARACTERS if not spec[6]}
    custom = {spec[5] for spec in creation.CHARACTERS if spec[6]}
    assert default == set(WEAPONS)
    assert custom == set(WEAPONS)


class Recorder:
    """The session API, recording the lines each player sends."""

    def __init__(self):
        self.lines = []

    def _step(self, n=1):
        return types.SimpleNamespace(ends={}, passes={"stock": n, "port": n})

    def make_imp(self, name):
        pass

    def login(self, name, **kwargs):
        self.lines.append((name, "<login>"))

    def cmd(self, who, line):
        self.lines.append((who, line))
        return self._step()

    def send(self, who, line, passes=1):
        self.lines.append((who, line))
        return self._step(passes)

    def wait_out(self, who):
        return self._step(creation.SAVE_WAIT + 1)

    def seed(self, n):
        pass

    def rngcheck(self):
        pass


def test_an_alias_and_an_auto_flag_are_kept_across_the_save():
    """Fix round 1, M4: before the save, the character leaves one alias
    and one auto flag changed; after the new login it lists both and uses
    the alias, before anything changes them."""
    recorder = Recorder()
    name = creation.CHARACTERS[0][0]
    creation.character(recorder, 0, creation.CHARACTERS[0])
    mine = [line for who, line in recorder.lines if who == name]
    save = mine.index("save")
    relogin = mine.index("<login>", save)
    word, expansion = creation.KEPT_ALIAS
    before = mine[:save]
    assert before[-2:] == ["alias %s %s" % (word, expansion), creation.KEPT_TOGGLE]
    assert before.count(creation.KEPT_TOGGLE) % 2 == 1, "left changed"
    assert not any(line.startswith("unalias %s" % word) for line in before)
    assert mine[relogin + 1 : relogin + 4] == ["alias", "autolist", word]


def test_every_customized_character_ends_its_menu_with_done():
    for name, *_rest, custom, _extra in creation.CHARACTERS:
        if custom:
            assert custom[-1] == "done", name


def test_creation_answers_put_a_refused_answer_first():
    answers = creation.creation_answers("giant", "warrior", "m", "g", "polearm", None, {r"Which alignment": ["x", "g"]})
    rules = scenario.login_rules("Giantwarrior", "pw12345", answers)
    used = {}
    prompt = "Which alignment (G/N/E)? "
    assert [scenario.answer_for(prompt, rules, used) for _ in range(2)] == ["x", "g"]


def test_wait_out_sends_until_the_wait_is_over():
    """A step cut short by other output (a tick) is followed by another
    empty line until the passes pass the wait."""
    lengths = iter([24, 25])
    calls = []

    def wait_out(who):
        calls.append(who)
        n = next(lengths)
        return types.SimpleNamespace(passes={"stock": n, "port": n})

    ran = creation.wait_out(types.SimpleNamespace(wait_out=wait_out), "Mort", creation.SAVE_WAIT)
    assert calls == ["Mort", "Mort"] and ran == 49


def test_idle_reset_runs_past_the_midgaard_reset_and_the_autoquit():
    """Age 15 is 15 x PULSE_AREA (480) = 7,200 passes; autoquit comes at
    the 32nd tick (32 x PULSE_TICK 240 = 7,680 passes)."""
    assert idle_reset.IDLE_CHECKS * (idle_reset.IDLE_GAP + 1) > max(15 * 480, 32 * 240)


def test_login_paths_illegal_names_each_break_a_rule(booted_world):
    """Each name breaks a check_parse_name rule (comm.c 2141-2244): the
    clan names and the mob keywords come with the world."""
    from rom24 import nanny

    for name in login_paths.ILLEGAL:
        assert not nanny.check_parse_name(name), name
    assert nanny.check_parse_name(login_paths.MORTAL)


def test_every_creation_name_is_a_legal_new_name(booted_world):
    from rom24 import nanny

    for name, *_ in creation.CHARACTERS:
        assert nanny.check_parse_name(name), name
