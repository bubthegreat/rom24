"""The combat sweeps (tools/difftest/scenarios/_fights.py, fights_1.py,
fights_10.py, fights_30.py, fights_50.py, fight_events.py and
fight_specs.py; parity wave 4, Task 14). Pure Python: a recording session
stands in for the two servers. Each recorded step can carry stock text
that the test chooses, so the fight's end and its aftermath can be
driven. The area-file checks read the git-ignored stock reference tree
and skip without it."""

import pathlib
import re

import pytest

from tools.difftest.scenarios import _fights as fx
from tools.difftest.scenarios import fight_events, fight_specs, fights_1, fights_10, fights_30, fights_50

AREA = pathlib.Path(__file__).resolve().parents[2] / ".superpowers" / "ref" / "rom24b6" / "area"
needs_areas = pytest.mark.skipif(not AREA.is_dir(), reason="stock reference tree not present")


class Step:
    def __init__(self, outputs=None):
        self.outputs = outputs or {}


class Recorder:
    """Records every call. ``script`` maps the index of a call (in
    ``calls``) to {player: stock text} for the step that call returns."""

    def __init__(self, script=None):
        self.calls = []
        self.script = script or {}
        self.players = {}

    def _step(self, call):
        self.calls.append(call)
        text = self.script.get(len(self.calls) - 1, {})
        return Step({who: {"stock": t, "port": t} for who, t in text.items()})

    def make_imp(self, name):
        self.players[name] = True
        return self._step(("make_imp", name))

    def login(self, name, answers=()):
        self.players[name] = True
        return self._step(("login", name))

    def drop(self, who):
        self.players.pop(who, None)
        return self._step(("drop", who))

    def cmd(self, who, line):
        return self._step(("cmd", who, line))

    def wait_out(self, who):
        return self._step(("wait", who))

    def step(self, n=1):
        return self._step(("step", n))

    def seed(self, n):
        return self._step(("seed", n))

    def rngcheck(self):
        return self._step(("rng",))


def _index(calls, call, start=0):
    return calls.index(call, start)


def test_each_level_sweep_runs_the_whole_roster_at_its_level():
    for module in (fights_1, fights_10, fights_30, fights_50):
        s = Recorder()
        module.steps(s)
        loads = [c[2] for c in s.calls if c[0] == "cmd" and c[2].startswith("load mob")]
        assert loads == ["load mob %d" % vnum for vnum, _, _, _ in fx.ROSTER]
        if module.LEVEL > 1:
            assert ("cmd", fx.IMP, "advance %s %d" % (fx.FIGHTER, module.LEVEL)) in s.calls


def test_every_fight_is_seeded_before_its_mob_is_loaded():
    s = Recorder()
    fights_10.steps(s)
    for i, call in enumerate(s.calls):
        if call[0] == "cmd" and call[2].startswith("load mob"):
            assert s.calls[i - 1][0] == "seed", s.calls[i - 1]


def test_each_round_is_eleven_passes_and_an_rngcheck():
    s = Recorder()
    arena = fx.Arena(s, 1)
    arena.fight(fx.FIGHTER, 3702, "monster", max_rounds=5)
    kill = _index(s.calls, ("cmd", fx.FIGHTER, "kill foe"))
    assert s.calls[kill + 1 : kill + 11] == [("step", fx.ROUND - 1), ("rng",)] * 5
    assert s.calls[kill + 11] == ("cmd", fx.IMP, "peace")


def test_a_death_ends_the_fight_and_the_fighter_takes_back_his_gear():
    # The first round's step brings stock's "You have been KILLED!!".
    probe = Recorder()
    arena = fx.Arena(probe, 1)
    arena.weapon, arena.wield = "ice", fx.wield_lines("ice", True)
    arena.fight(fx.FIGHTER, 3011, "hassan")
    first_round = _index(probe.calls, ("step", fx.ROUND - 1))
    s = Recorder({first_round: {fx.FIGHTER: "Hassan's crush DISMEMBERS you!\nYou have been KILLED!!\n"}})
    arena = fx.Arena(s, 1)
    arena.weapon, arena.wield = "ice", fx.wield_lines("ice", True)
    arena.fight(fx.FIGHTER, 3011, "hassan")
    assert s.calls.count(("step", fx.ROUND - 1)) == 1
    after = s.calls[_index(s.calls, ("cmd", fx.IMP, "peace")) :]
    expected = [
        ("cmd", fx.IMP, "transfer %s" % fx.FIGHTER),
        ("cmd", fx.IMP, "restore %s" % fx.FIGHTER),
        ("wait", fx.FIGHTER),
        ("cmd", fx.FIGHTER, "stand"),
        ("cmd", fx.FIGHTER, "look in corpse"),
        ("cmd", fx.FIGHTER, "get all corpse"),
        ("cmd", fx.FIGHTER, "sacrifice corpse"),
        ("cmd", fx.FIGHTER, "wear all"),
        ("cmd", fx.FIGHTER, "remove shield"),
        ("cmd", fx.FIGHTER, "wield ice"),
    ]
    positions = [after.index(call) for call in expected]
    assert positions == sorted(positions)
    assert ("cmd", fx.IMP, "stat char %s" % fx.FIGHTER) in after


def test_a_disarm_picks_the_weapon_up_and_a_kill_loots_the_corpse():
    probe = Recorder()
    fx.Arena(probe, 1).fight(fx.FIGHTER, 3060, "cityguard", fx.wields(3024, "mace"), loot=("mace",))
    first_round = _index(probe.calls, ("step", fx.ROUND - 1))
    text = "The cityguard DISARMS you and sends your weapon flying!\nThe cityguard is DEAD!!\n"
    s = Recorder({first_round: {fx.FIGHTER: text}})
    arena = fx.Arena(s, 1)
    arena.weapon, arena.wield = "long", fx.wield_lines("long", False)
    arena.fight(fx.FIGHTER, 3060, "cityguard", fx.wields(3024, "mace"), loot=("mace",))
    after = s.calls[_index(s.calls, ("cmd", fx.IMP, "peace")) :]
    for call in (
        ("wait", fx.FIGHTER),
        ("cmd", fx.FIGHTER, "get long"),
        ("cmd", fx.FIGHTER, "wield long"),
        ("cmd", fx.FIGHTER, "look in corpse"),
        ("cmd", fx.FIGHTER, "get all corpse"),
        ("cmd", fx.FIGHTER, "drop mace"),
    ):
        assert call in after
    assert ("cmd", fx.IMP, "transfer %s" % fx.FIGHTER) not in after


def test_a_death_during_the_load_skips_the_kill_and_is_handled():
    """Task 14 fix round 1, I1: an aggressive mob can kill the fighter in
    the load's own steps (aggr_update); the block must see that death."""
    probe = Recorder()
    fx.Arena(probe, 1).fight(fx.FIGHTER, 9011, "primus")
    load = _index(probe.calls, ("cmd", fx.IMP, "load mob 9011"))
    s = Recorder({load: {fx.FIGHTER: "Primus's wrath DISEMBOWELS you!\nYou have been KILLED!!\n"}})
    fx.Arena(s, 1).fight(fx.FIGHTER, 9011, "primus")
    assert ("cmd", fx.FIGHTER, "kill foe") not in s.calls
    assert ("step", fx.ROUND - 1) not in s.calls
    for call in (
        ("cmd", fx.IMP, "transfer %s" % fx.FIGHTER),
        ("cmd", fx.FIGHTER, "stand"),
        ("cmd", fx.FIGHTER, "get all corpse"),
    ):
        assert call in s.calls


def test_the_casters_fight_until_a_cast_shows():
    probe = Recorder()
    fight_specs.fight(probe, fx.Arena(probe, 1), 7201, "senior", rounds=10, marks=fight_specs.CAST_MARKS)
    rounds = [i for i, c in enumerate(probe.calls) if c == ("step", fx.ROUND - 1)]
    assert len(rounds) == 10
    s = Recorder({rounds[2]: {fx.FIGHTER: "The senior mindflayer's chilling touch grazes you.\n"}})
    fight_specs.fight(s, fx.Arena(s, 1), 7201, "senior", rounds=10, marks=fight_specs.CAST_MARKS)
    assert s.calls.count(("step", fx.ROUND - 1)) == 3


def test_the_charmed_casts_order_and_switch():
    probe = Recorder()
    fight_specs.charm_section(probe, fx.Arena(probe, 1))
    charms = [i for i, c in enumerate(probe.calls) if c[0] == "cmd" and c[2].startswith("cast 'charm person'")]
    adoring = "Magpie looks at you with adoring eyes.\n"
    # The targets sleep first, so a failed charm angers no one.
    assert ("cmd", fight_specs.MAGE, "sleep") in probe.calls
    assert ("cmd", fx.IMP, "force foe sleep") in probe.calls
    s = Recorder({charms[0]: {fx.IMP: adoring}})
    fight_specs.charm_section(s, fx.Arena(s, 1))
    lines = [c for c in s.calls if c[0] in ("cmd", "wait")]
    order = lines.index(("cmd", fx.IMP, "order Magpie cast 'magic missile' foe"))
    assert lines[order + 1 : order + 3] == [("wait", fx.IMP), ("wait", fight_specs.MAGE)]
    assert ("cmd", fx.IMP, "order Magpie cast 'magic missile' Harnessimp") in lines
    switch = lines.index(("cmd", fx.IMP, "switch foe"))
    assert lines[switch + 1 : switch + 7] == [
        ("wait", fx.IMP),
        ("cmd", fx.IMP, "wake"),
        ("cmd", fx.IMP, "cast 'magic missile' Harnessimp"),
        ("wait", fx.IMP),
        ("cmd", fx.IMP, "return"),
        ("wait", fx.IMP),
    ]
    assert lines[-1] == ("cmd", fight_specs.MAGE, "quit")


def test_the_mob_is_renamed_foe_before_its_setup():
    s = Recorder()
    fx.Arena(s, 1).load_foe(3063, "vagabond", fx.wields(3020, "dagger"))
    assert [c[2] for c in s.calls] == [
        "load mob 3063",
        "string char vagabond name foe vagabond",
        "load obj 3020",
        "give dagger foe",
        "force foe wield dagger",
    ]


def _stock_mobs():
    """vnum -> (level, spec_fun or "") for every mob in the stock areas."""
    mobs = {}
    for path in AREA.glob("*.are"):
        text = path.read_text(encoding="latin-1")
        specials = {}
        found = re.search(r"^#SPECIALS(.*?)^S\s*$", text, re.M | re.S)
        if found:
            for line in found.group(1).splitlines():
                parts = line.split()
                if parts and parts[0] == "M":
                    specials[int(parts[1])] = parts[2]
        found = re.search(r"^#MOBILES(.*?)^#0\s*$", text, re.M | re.S)
        if not found:
            continue
        for entry in re.finditer(r"^#(\d+)\s*\n(.*?)(?=^#\d+\s*$|\Z)", found.group(1), re.M | re.S):
            vnum = int(entry.group(1))
            rest = entry.group(2).split("~")[5].split()
            mobs[vnum] = (int(rest[4]), specials.get(vnum, ""))
    return mobs


def _stock_weapons():
    """vnum -> (weight, weapon flag letters) for every stock weapon."""
    weapons = {}
    for path in AREA.glob("*.are"):
        text = path.read_text(encoding="latin-1")
        found = re.search(r"^#OBJECTS(.*?)^#0\s*$", text, re.M | re.S)
        if not found:
            continue
        for entry in re.finditer(r"^#(\d+)\s*\n(.*?)(?=^#\d+\s*$|\Z)", found.group(1), re.M | re.S):
            lines = entry.group(2).split("~")[4].strip().splitlines()
            if lines[0].split()[0] != "weapon":
                continue
            weapons[int(entry.group(1))] = (int(lines[2].split()[1]), lines[1].split()[-1])
    return weapons


@needs_areas
def test_the_roster_levels_are_stocks():
    mobs = _stock_mobs()
    levels = {3702: 1, 3066: 0, 3063: 5, 3093: 7, 3060: 15, 3161: 15, 3027: 30, 9011: 40, 3011: 45, 10449: 52}
    assert {vnum: mobs[vnum][0] for vnum, _, _, _ in fx.ROSTER} == levels


@needs_areas
def test_every_weapon_is_light_enough_and_has_its_flag():
    weapons = _stock_weapons()
    flags = {3022: "0", 9203: "A", 9207: "H", 3124: "D", 10415: "C", 8016: "G", 10419: "BF"}
    for level, schedule in fx.WEAPONS.items():
        for _, vnum, _, two_handed in schedule:
            if vnum is None:
                continue
            weight, letters = weapons[vnum]
            assert weight <= 160, vnum  # str 16: str_app wield 16 * 10 (act_obj.c 1598-1602)
            assert letters == flags[vnum], vnum
            assert two_handed == ("F" in letters), vnum


@needs_areas
def test_the_spec_mobs_have_their_spec_funs():
    mobs = _stock_mobs()
    expected = {
        3024: "spec_cast_mage",
        2203: "spec_cast_mage",
        7201: "spec_cast_mage",
        9202: "spec_cast_cleric",
        3405: "spec_cast_cleric",
        7042: "spec_cast_cleric",
        3404: "spec_cast_undead",
        2014: "spec_cast_undead",
        7041: "spec_cast_undead",
        8006: "spec_cast_judge",
        7040: "spec_breath_fire",
        4150: "spec_breath_lightning",
        4152: "spec_breath_gas",
        4153: "spec_breath_frost",
        4154: "spec_breath_acid",
        7043: "spec_breath_any",
        9235: "spec_breath_any",
        7006: "spec_poison",
    }
    assert {vnum: mobs[vnum][1] for vnum, _ in fight_specs.CASTERS} == expected
    assert mobs[fight_specs.NASTY[0]][1] == "spec_nasty"
    assert mobs[fight_specs.GUARD[0]][1] == "spec_guard"
    assert mobs[fight_specs.HASSAN[0]][1] == "spec_executioner"
    assert mobs[fight_specs.NASTY[0]][0] == 30  # spec_nasty picks a victim of level 31 to 39


def test_a_crime_flag_is_set_with_flag_and_cleared_with_pardon():
    s = Recorder()
    fight_specs.guard_section(s, fx.Arena(s, 1))
    lines = [c[2] for c in s.calls if c[0] == "cmd" and c[1] == fx.IMP]
    for crime in ("killer", "thief"):
        set_at = lines.index("flag char %s plr %s" % (fx.FIGHTER, crime))
        assert lines.index("pardon %s %s" % (fx.FIGHTER, crime)) > set_at


def test_the_spec_fights_are_started_by_the_mob():
    s = Recorder()
    fight_specs.steps(s)
    # The warrior starts only the two fights a guard walks in on.
    assert s.calls.count(("cmd", fx.FIGHTER, "kill foe")) == 2
    starts = [c for c in s.calls if c[0] == "cmd" and c[2] == "force foe kill %s" % fx.FIGHTER]
    assert len(starts) == len(fight_specs.CASTERS) + 2  # and the teleport and dirt fights
    assert ("cmd", fx.IMP, "holylight") in s.calls


def test_the_switched_sorcerer_teleports_and_the_imp_returns():
    s = Recorder()
    fight_specs.elsewhere_section(s, fx.Arena(s, 1))
    lines = [c for c in s.calls if c[0] in ("cmd", "wait")]
    switch = lines.index(("cmd", fx.IMP, "switch foe"))
    assert lines[switch + 1 : switch + 6] == [
        ("wait", fx.IMP),
        ("cmd", fx.IMP, "cast teleport"),
        ("wait", fx.IMP),
        ("cmd", fx.IMP, "return"),
        ("wait", fx.IMP),
    ]


def test_idle_hours_keep_both_mortals_typing():
    s = Recorder()
    s.players = {fight_events.BRAWLO: True, fight_events.PARDNER: True}
    fight_events.idle(s, 2)
    assert s.calls.count(("step", 23)) == 20
    assert s.calls.count(("rng",)) == 20
    assert s.calls.count(("wait", fight_events.BRAWLO)) == 2
    assert s.calls.count(("wait", fight_events.PARDNER)) == 2


def test_the_event_sweep_reconnects_the_dropped_mortal():
    s = Recorder()
    fight_events.steps(s)
    drop = _index(s.calls, ("drop", fight_events.PARDNER))
    assert _index(s.calls, ("login", fight_events.PARDNER), drop) > drop
    assert ("cmd", fx.IMP, "set obj corpse timer 1") in s.calls
    assert ("cmd", fight_events.BRAWLO, "autosac") in s.calls
