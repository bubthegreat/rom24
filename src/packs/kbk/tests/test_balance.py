"""tools/balance.py, which measures the classes in the proving grounds."""

import importlib.util
import json
import math
import pathlib
import subprocess
import sys

import pytest

TOOL = pathlib.Path(__file__).parents[1] / "tools" / "balance.py"


@pytest.fixture(scope="module")
def tool():
    spec = importlib.util.spec_from_file_location("kbk_balance", TOOL)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    yield module
    del sys.modules[spec.name]


def _result(tool, **changes):
    good = {"lower": 1.0, "kills": 20.0, "duels": {"thief": 0.5, "druid": 0.5}}
    return tool.Result("warrior", 20, 600, 200, 30.0, "kick", 15.0, "", [], **{**good, **changes})


@pytest.mark.parametrize(
    "changes, told",
    [
        ({}, []),
        ({"lower": 0.5}, ["SURVIVE"]),
        ({"kills": 61.0}, ["LEVEL UP"]),
        ({"kills": math.inf, "lower": 0.0}, ["SURVIVE", "LEVEL UP"]),
        ({"duels": {"thief": 0.1, "druid": 0.2}}, ["COMPETE"]),
        ({"duels": {"thief": 0.9, "druid": 0.8}}, ["COMPETE"]),
        ({"draws": 0.5}, ["COMPETE"]),  # an even score of fights that nobody won is no balance
        ({"duels": {}}, []),  # under level 10 nobody duels
    ],
)
def test_what_is_under_the_least(tool, changes, told):
    assert [line.split(":")[0] for line in tool.too_little(_result(tool, **changes))] == told


def test_the_ring_before(tool):
    assert [tool.lower_ring(level) for level in (1, 5, 50)] == [1, 1, 45]


def test_it_plays_and_gives_the_same_again(tmp_path):
    """The whole way: a class made, leveled up, dressed, tried out and fought,
    twice with one seed."""
    out = []
    for name in ("one", "two"):
        path = tmp_path / name
        words = ["--levels", "10", "--classes", "warrior,paladin", "--fights", "3", "--duels", "2", "--json", str(path)]
        ran = subprocess.run([sys.executable, str(TOOL), *words], capture_output=True, text=True)
        assert ran.returncode in (0, 1), ran.stderr
        assert "Level 10" in ran.stdout
        out.append(json.loads(path.read_text()))
    assert out[0] == out[1]
    by_class = {row["guild"]: row for row in out[0]}
    assert set(by_class) == {"warrior", "paladin"}
    for row in by_class.values():
        assert row["hit"] > 100 and row["melee"] > 0 and row["lower"] > 0
    won, other = by_class["warrior"]["duels"]["paladin"], by_class["paladin"]["duels"]["warrior"]
    assert won + other == 1
