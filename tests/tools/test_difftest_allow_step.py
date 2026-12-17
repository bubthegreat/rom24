"""The step filter of a difftest Allow (parity wave 4, Task 12 fix round 1,
review M5). An Allow whose lines could also appear in another step (a lone
prompt, a timing line) names the step its ruling is about, so the same
lines in any other step stay NOT ALLOWED."""

import pytest

from tools.difftest import allowlist, normalize, report

REASON = 'PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel".'


def _prompt_only_hunk():
    return normalize.Hunk("stock only", [], ["<<20>> "])


def test_an_allow_with_a_step_covers_that_step_only():
    allow = allowlist.Allow("unit", [], [r"<<\d+>> "], REASON, kind="stock only", step="Hearer: auction")
    hunk = _prompt_only_hunk()
    assert allow.covers("unit", hunk, "Hearer: auction")
    assert not allow.covers("unit", hunk, "Hearer: auction Hello.")
    assert not allow.covers("unit", hunk, "Talker: say hi")
    assert not allow.covers("unit", hunk)  # no step label: not covered


def test_a_step_glob_matches_like_the_scenario_glob():
    allow = allowlist.Allow("unit", [], [r"<<\d+>> "], REASON, kind="stock only", step="Harnessimp: guild * rom")
    hunk = _prompt_only_hunk()
    assert allow.covers("unit", hunk, "Harnessimp: guild talker rom")
    assert allow.covers("unit", hunk, "Harnessimp: guild hearer rom")
    assert not allow.covers("unit", hunk, "Harnessimp: guild talker none")


def test_the_default_step_is_any_step():
    allow = allowlist.Allow("unit", [], [r"<<\d+>> "], REASON, kind="stock only")
    assert allow.step == "*"
    assert allow.covers("unit", _prompt_only_hunk(), "Talker: say hi")
    assert allow.covers("unit", _prompt_only_hunk())


def test_an_empty_step_is_refused():
    with pytest.raises(ValueError):
        allowlist.Allow("unit", [], [r"<<\d+>> "], REASON, kind="stock only", step="")


def _cmd_step(index, label, stock):
    """Both sides say "Same."; stock also sends ``stock`` on its own line."""
    step = report.StepRecord(index=index, label=label, kind="cmd", who="Hearer")
    step.outputs["Hearer"] = {"port": "Same.", "stock": "Same.\n" + stock}
    step.passes = {"stock": 1, "port": 1}
    step.total_passes = 1
    return step


def test_analyze_passes_each_hunks_step_label():
    """report.analyze gives allowlist.find the step's label, so a filtered
    Allow covers its own step and not the same lines elsewhere."""
    allow = allowlist.Allow("unit", [], [r"<<\d+>> "], REASON, kind="stock only", step="Hearer: auction")
    run = report.RunRecord(scenario="unit", seed=7, epoch=1700000000)
    run.steps.extend([_cmd_step(1, "Hearer: auction", "<<20>> "), _cmd_step(2, "Hearer: say hi", "<<20>> ")])
    analysis = report.analyze(run, allows=[allow])
    assert [(h.id, h.allow is not None) for h in analysis.hunks] == [("1.1", True), ("2.1", False)]


def _move_report(mv):
    return "You say 'I have 562/562 hp 200/200 mana %d/200 mv 51000 xp.'" % mv


@pytest.mark.parametrize("stock_mv", [202, 199 - 3, 205])
def test_the_sector_minus_one_allow_takes_any_stock_move_total(stock_mv):
    """Wave 5 Task 2: stock reads movement_loss[-1] outside the array, and
    the value depends on the build (tools/stock_c/README.md). The Allow
    covers any stock total on the four sector -1 reports, and the port's
    exact 199; it covers no other report step."""
    hunk = normalize.Hunk("changed", [_move_report(199)], [_move_report(stock_mv)])
    found = allowlist.find("doors_moves", hunk, allowlist.ALLOWS, step="Walker: report (sector -1)")
    assert found is not None and "STOCK-BUILD" in found.reason
    assert allowlist.find("doors_moves", hunk, allowlist.ALLOWS, step="Walker: report") is None
    wrong_port = normalize.Hunk("changed", [_move_report(198)], [_move_report(stock_mv)])
    assert allowlist.find("doors_moves", wrong_port, allowlist.ALLOWS, step="Walker: report (sector -1)") is None


def test_doors_moves_labels_only_its_sector_minus_one_reports():
    from tools.difftest.scenarios import doors_moves

    labels = []

    class _S:
        def cmd(self, who, line, label=None):
            labels.append(label)

        def wait_out(self, who):
            pass

    for room, direction in doors_moves.SECTOR_MINUS_ONE:
        doors_moves.move_check(_S(), room, direction, sector_minus_one=True)
    doors_moves.move_check(_S(), 3001, "north")
    reports = [label for label in labels if label]
    assert reports == ["Walker: report (sector -1)"] * 4
