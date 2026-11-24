# Wave 7 (Strict Typing) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Enforce strict typing on all of `src` and `tools` with ty plus ruff ANN. A shrink-only legacy list keeps CI green while the list burns down to empty. The wave also closes the wave-7 backlog.

**Architecture:**
- **Part A (Tasks 1-2) builds the ratchet.**
  - `pyproject.toml` turns every ty rule on at error and adds ruff ANN.
  - Each file that is not clean yet goes on one legacy list. In `pyproject.toml`, that list keeps today's rule levels for those files.
  - A test fails if the list holds a clean file or its length changes without an update.
  - A detector reports any typing commit that changes runtime code.
- **Part B (Tasks 3-7) closes the wave-7 backlog.** These are behavior fixes, so they come before the typing work on the same files.
- **Part C (Tasks 8-20) burns down the list, one module group per task, in dependency order.** It starts with the engine (`src/rom24`), because Phase 2 (the KBK extension platform) builds on its API. Then come the packs and the tools.
- **Task 21 retires the legacy list** once the list is empty.

**Tech Stack:** Python 3.12 (CI also runs 3.13), uv, pytest, ty 0.0.109, ruff 0.15.0 (ANN rules). Stock C reference: `.superpowers/ref/rom24b6/`.

**Spec:** There is no spec document. The authority is the owner's requests:
- **2026-11-23:** "Did we implement proper typing checks in python and force mypy strict? If not we should do that". Then: "ty is the same thing as mypy, that's fine - let's make sure we update ty to latest since it was early release". ty stays the checker, with no mypy. The ty update shipped in wave 6 (Task 1c).
- **2026-11-24:** the `buffer overflow past size N` error stays log-only. It never posts to Discord.
- The behavioral authority for Part B is stock ROM 2.4b6. Part B closes `docs/superpowers/plans/2026-11-24-wave-7-backlog.md`. Read each item's full text there.

**Sizing (measured 2026-11-24, at master f47e8c4):**
- ty with every rule at error: 697 diagnostics in 157 of 394 `src` files, and 114 in 13 of 85 `tools` files.
- ruff ANN: 3141 missing annotations in 384 `src` files, and 1744 in 83 `tools` files.
- Of the 107 `dynamic-function-decorator-return` diagnostics, 100 are in the packs, because the `api.command` decorator returns Unknown.

## Global Constraints

**Every Global Constraint of wave 6 carries over unchanged.** Read the "Global Constraints" section of `docs/superpowers/plans/2026-10-14-parity-wave-6.md`. It covers the hard rules for every subagent, the full-suite commands (normal order, reversed order, `-n 4`), the stock C build, harness-only features, port conventions, and the owner rulings. The wave-7 lines follow.

**The strict profile (ruled 2026-11-24):**
- ty runs at `all = "error"`. Three opt-in rules stay off:
  - `missing-direct-dependency`: it is a preview rule.
  - `redundant-condition-strict`: it flags defensive checks that match stock's NULL checks, and `redundant-condition` is already on.
  - `truthiness-test-of-none-union`: `if arg:` on `str | None` is the port's form of stock's empty-or-NULL test, and rewriting those tests risks changing behavior.
- These match `mypy --strict` closely: `missing-type-argument` (disallow-any-generics), `dynamic-function-decorator-return` (disallow-untyped-decorators), `invalid-parameter-default` (no-implicit-optional) and `unused-ignore-comment` (warn-unused-ignores).
- ruff selects `ANN`, including `ANN401` (explicit `Any`).
- Tests are exempt. `tests/` and `src/areas/*/tests/` are not type-checked or ANN-checked.

**The legacy list may only shrink:**
- Never add a file to it.
- A new file is strict from its first commit.
- A file leaves the list in the same commit that makes it clean.
- `LEGACY_CEILING` in `tests/tools/test_typing_ratchet.py` equals the list's length. Each burn-down task lowers it. Any diff that raises it is a review-blocking defect.

**Typing commits change no runtime behavior.** Runtime-neutral edits are:
- annotations;
- bare class-level declarations (`x: int`, never `x: int = 0`);
- `from __future__ import annotations`;
- imports under `if TYPE_CHECKING:`;
- `@typing.override`;
- `TypeVar`, `ParamSpec`, `Protocol`, `TypedDict` and type-alias definitions;
- `typing.cast`, which is allowed only where the value cannot be outside the target type. The report must give the reason.

Every other change that `tools/typing_ast_diff.py` (Task 2) reports must be listed in the task report with its reason. Each such change must also be covered by a test.

**Imports for annotations:**
- Every file a burn-down task touches starts with `from __future__ import annotations`.
- An import needed only by an annotation goes under `if TYPE_CHECKING:`. This keeps the import graph unchanged at runtime, and this codebase has many import cycles.

**Narrowing (the wave-6 Task 1c rules, kept):**
- First, find out whether the value can really be None at that point.
- If it can, the code must do what stock does there, with a stock file:line cite. If stock would dereference NULL there, keep the port's current failure mode.
- If it cannot, narrow it in a way that keeps the current failure mode.
- Never use a bare `assert` (`python -O` strips it).
- Never `cast` away a None that can happen.

**Suppressions:**
- `# ty: ignore[<rule>]` and `# noqa: ANN401` are allowed only with a reason on the same line, after the code.
- A blanket `# ty: ignore` and `# type: ignore` are never allowed.
- `Any` is allowed only at the JSON/pfile codec and at other truly dynamic boundaries.
- List every new suppression in the task report.

**Annotations must be true:**
- An annotation that ty accepts but that is wrong is a defect.
- Prefer exact types, and `object` over `Any`.
- Write `X | None` in full.

**Verify (every task, in addition to the wave-6 full-suite runs):**
- `uv run ty check src tools` prints "All checks passed!".
- `uv run ruff check src tools --select ANN` exits 0.
- `uv run pytest tests/tools/test_typing_ratchet.py --no-cov -q` passes.
- The `smoke` sweep exits 0 with 0 RNG TRACE hunks. It boots the real server with every pack.
- Run any other sweep whose code `typing_ast_diff` reports as changed.

**Commits:**
- A behavior fix (test-first, with a stock cite) is its own commit.
- A type-only commit carries the matching shrink of the legacy list.

**Backlog:**
- Each task removes the items it closes from `docs/superpowers/plans/2026-11-24-wave-7-backlog.md`.
- A new finding goes into that file under "## Found in wave 7", with file:line and a fix sketch.

## Review Focus

1. **Import cycles.** An annotation import added outside `TYPE_CHECKING` creates an import cycle. Then the server, or one pack, fails to import. *Expected:* every module still imports in a fresh interpreter. *Test:* Task 1 `test_import_all.py`.
2. **Class-level values.** A class-level declaration given a value, or a changed default, changes saved pfile JSON or object state. *Expected:* typing never changes saved data. *Test:* Task 2 pins that `x: int = 0` added to a class is reported as a runtime change.
3. **Narrowing on a None path.** A narrowing edit on a path that can really be None changes the exception, so the Discord text changes, or it skips stock behavior. *Expected:* stock behavior, or the old failure mode. *Test:* the burn-down procedure (step 7) adds a test for each such site. The reviewer checks it against the `typing_ast_diff` output.
4. **Hidden errors.** A suppression, or `Any`, hides a real error. *Expected:* every suppression has a reason, and none are blanket. *Test:* Task 1 `test_every_suppression_has_a_reason`.
5. **Stale entries.** A clean file stays on the legacy list, so a later regression in it goes unseen. *Expected:* a clean file must leave the list. *Test:* Task 1 `test_no_clean_file_on_the_legacy_list`.

---

## Part A: The ratchet

### Task 1: Strict config, the legacy list and CI

**Files:**
- Modify: `pyproject.toml` (`[tool.ty.rules]`, new `[[tool.ty.overrides]]`, `[tool.ruff.lint]`, dev dependency `ruff>=0.15.0`), `uv.lock`, `.github/workflows/mypy.yml`
- Create: `tools/typing_ratchet.py`, `tests/tools/test_typing_ratchet.py`, `tests/tools/test_import_all.py`

**Interfaces:**
- Produces (`tools/typing_ratchet.py`):
  - `REPO: Path`
  - `PERMANENT_EXEMPT: tuple[str, ...] = ("src/areas/*/tests/**",)`
  - `legacy_files(pyproject: Path = REPO / "pyproject.toml") -> list[str]`: the sorted union of both override include lists, as repo-relative paths.
  - `ruff_exempt_files(pyproject: Path = ...) -> list[str]`: the `per-file-ignores` keys that map to `["ANN"]`, minus `PERMANENT_EXEMPT`.
  - `strict_dirty_files(paths: list[str]) -> set[str]`: the files among `paths` that have at least one diagnostic under the strict profile with no overrides. It runs ty with a temporary `--config-file` built from `[tool.ty]` without `overrides`, and `ruff check --isolated --select ANN`.
  - CLI: `uv run python -m tools.typing_ratchet dirty <paths...>` prints the dirty files, one per line. `check` prints stale or missing entries and exits 1 if there are any.
- Produces (`pyproject.toml`), exactly two override blocks:
  - Block 1 includes the `src` legacy files. Its rules set to `"ignore"` exactly the rules today's config leaves off: the 13 in `[tool.ty.rules]` and every rule whose default level is `ignore` in ty 0.0.109 (`uv run ty explain rule`). So nothing gets weaker than today.
  - Block 2 includes the `tools` legacy files with `all = "ignore"`. CI does not check tools today.
  - Ruff: `per-file-ignores` has one `"<path>" = ["ANN"]` entry per legacy file, plus the permanent `"src/areas/*/tests/**" = ["ANN"]`.

- [ ] **Step 1: Write the failing tests** in `tests/tools/test_typing_ratchet.py`:
  - `test_lists_agree`: `legacy_files() == ruff_exempt_files()`.
  - `test_every_listed_file_exists`.
  - `test_ceiling`: `len(legacy_files()) == LEGACY_CEILING`.
  - `test_no_clean_file_on_the_legacy_list`: `strict_dirty_files(legacy_files()) == set(legacy_files())`.
  - `test_every_suppression_has_a_reason`: under `src` and `tools`, every `ty: ignore[`, `noqa: ANN` and `type: ignore` comment has non-empty text after its closing `]` or code. A bare `ty: ignore` and a bare `type: ignore` fail.
  - `test_ci_runs_strict_checks`: `mypy.yml` contains `uv run ty check src tools` and `uv run ruff check src tools --select ANN`.

  Also write `tests/tools/test_import_all.py`. An import cycle shows only when its module is imported first, so:
  - `test_every_engine_module_imports_first`: for each module under `src/rom24` (about 74), import it alone in a fresh subprocess and assert exit 0. Run the subprocesses in a pool of `os.cpu_count()` workers so the test stays under about 30 seconds.
  - `test_every_pack_module_loads`: one subprocess boots nothing, loads every pack module through the real pack loader in `rom24.packs`, and asserts exit 0.
  - `test_every_tools_module_imports`: one subprocess imports every module under `tools` (skip `tests` directories), and asserts exit 0.
- [ ] **Step 2: Run both files and confirm they fail.** `uv run pytest tests/tools/test_typing_ratchet.py tests/tools/test_import_all.py --no-cov -q`. The ratchet tests fail on the import. If the import-all test fails on today's code, that is a real finding: record it, and fix it in this task only if it is a one-line import fix.
- [ ] **Step 3: Write `tools/typing_ratchet.py`** with the signatures above.
- [ ] **Step 4: Build the strict config.**
  - Set `[tool.ty.rules]` to `all = "error"` plus the three off rules, each with a one-line reason comment.
  - Build the list with `uv run python -m tools.typing_ratchet dirty $(git ls-files 'src/*.py' 'tools/*.py' | grep -v '^src/areas/.*/tests/')`.
  - Write the two override blocks and the ruff entries from that output, sorted.
  - Add `"ANN"` to ruff `select`, and pin `ruff>=0.15.0`. Then run `uv lock --upgrade-package ruff` and `uv sync`. Only ruff may move in the lock.
  - Set `LEGACY_CEILING` to the list's length.
- [ ] **Step 5: Update CI.** In `mypy.yml`, the ty step runs `uv run ty check src tools`. A new step runs `uv run ruff check src tools --select ANN`.
- [ ] **Step 6: Verify.** Run both test files, `uv run ty check src tools` ("All checks passed!"), `uv run ruff check src tools --select ANN` (exit 0), and the full suite in three orders.
- [ ] **Step 7: Commit.** `feat(typing): strict ty profile + ruff ANN with a shrink-only legacy list`.

### Task 2: The runtime-change detector

**Files:**
- Create: `tools/typing_ast_diff.py`, `tests/tools/test_typing_ast_diff.py`

**Interfaces:**
- Produces:
  - `strip(tree: ast.Module) -> ast.Module`: drops every typing-only construct.
  - `runtime_changed(old_src: str | None, new_src: str | None) -> bool`: compares `ast.dump(strip(...))`. `None` means the file is absent, and absent vs present counts as changed.
  - CLI: `uv run python -m tools.typing_ast_diff BASE [HEAD]` prints each changed `.py` file under `src` and `tools` whose runtime code changed. It reads files with `git show REV:path` only, and exits 0.
- `strip` removes:
  - argument and return annotations;
  - `AnnAssign` with no value. An `AnnAssign` with a value becomes `Assign`.
  - `from __future__ import annotations`;
  - `if TYPE_CHECKING:` or `if typing.TYPE_CHECKING:` blocks that have no `else`;
  - imports from `typing`, `typing_extensions` and `collections.abc`;
  - `@override` and `@typing.override`;
  - `cast(T, x)` and `typing.cast(T, x)`, which become `x`;
  - assignments whose value is a call to `TypeVar`, `ParamSpec`, `TypeVarTuple` or `NewType`;
  - `type X = ...` statements;
  - docstrings.

- [ ] **Step 1: Write the failing tests.** Each pair below asserts `runtime_changed(a, b) is False`:
  - added parameter and return annotations;
  - `x = []` becoming `x: list[int] = []`;
  - a bare `y: int` added in a class;
  - the future import added;
  - a `TYPE_CHECKING` import block added;
  - `@override` added;
  - `cast(int, v)` replacing `v`;
  - a docstring edit.

  Each of these asserts `is True`:
  - `y: int = 0` added in a class (Review Focus 2);
  - `if x is None: raise ValueError` added;
  - a changed default value;
  - a removed statement;
  - a new non-typing import;
  - a `TYPE_CHECKING` block that has an `else`.
- [ ] **Step 2: Run the tests and confirm they fail** (the module does not exist yet).
- [ ] **Step 3: Implement it.**
- [ ] **Step 4: Run the tests and confirm they pass.** Also run `uv run python -m tools.typing_ast_diff HEAD~1` and confirm it lists only Task 2's own files.
- [ ] **Step 5: Commit.**

---

## Part B: The wave-7 backlog

For each task here:
- Follow the wave-6 TDD rule: write a pure-Python test that fails for the stated reason, then fix the code, citing stock.
- Run the sweeps the task names. Each must exit 0 with 0 RNG TRACE hunks. If a report changes for a real reason, follow the Diff Protocol (`docs/superpowers/plans/2026-10-14-parity-wave-6.md`, Task 7 section) and commit the new report.
- These tasks run before Part C, so they do not annotate code. They may add annotations only to new functions.

### Task 3: The login handoff (backlog Robustness 7 and 8, Task 3 minor at `handler_pc.py:577`)

**Files:**
- Modify: `src/rom24/handler_pc.py` (`Pc._load_pfile_object`, `Pc.__del__`), `src/rom24/comm.py` (`_free_unplaced_character`)
- Test: `tests/gameplay/test_wave7_login_handoff.py`

**What to do:**
- **Robustness 7, both paths:**
  - When a kept live object passes to the new Pc, also take it out of the old Pc's inventory. Then make the old Pc inert: an empty inventory and `instance_id = None`.
  - `__del__` checks `instance.players.get(self.instance_id) is self`.
  - Test 1: the old Pc's second free leaves the new Pc's objects and registration alone.
  - Test 2: the old Pc's `__del__`, run after a re-login, leaves the new Pc in `players`, `characters` and `global_instances`.
- **Robustness 8:**
  - Guard each carried object's extract in `_free_unplaced_character`, so one failure does not stop the rest.
  - Report each failure through `boundary`.
  - Test: two objects, where the first one's extract raises. The second is still extracted, and the `discord` fixture holds one report.
- **Minor at `handler_pc.py:577`:**
  - Make it `self.instance_id is not None and live._environment == self.instance_id`.
  - Test: a Pc with no instance id keeps no orphan object.
- Drop the Task 3 minor "backlog Robustness 7 says live play cannot reach it". The wave-6 final fix wave already corrected that text.
- Sweeps: `connections`, `login_paths`, `persist`.

### Task 4: Boot, reporting and immortal tools (backlog Robustness 6 and 9; Task 3 minors on notify, the band warning, and flush)

**Files:**
- Modify: `src/rom24/comm.py`, `src/rom24/pyom.py`, `src/rom24/lifecycle.py`, `src/rom24/notify.py`, `src/rom24/db.py`, `src/rom24/instance.py`, `src/packs/core/commands/do_tabledump.py`, `src/packs/core/commands/do_tableload.py`, `DEPLOYMENT.md`
- Test: `tests/gameplay/test_wave7_boot_reporting.py`

**What to do:**
- **Robustness 9:**
  - Everything before the game loop's first pulse runs under one wrap that calls `lifecycle.on_boot_failure(exc)` once and then re-raises. That covers the TelnetServer bind, `init_monitoring`, `harness_init` and `lockstep_open` in `pyom()`, and `db.boot_db()` in `comm.game_loop`.
  - A failure gives exactly one report, even where the existing `boot_db` wrap and the new wrap both see it.
  - Test: a bind failure, and a `harness_init` failure. Each gives exactly one boot report, and the original exception propagates.
- **Robustness 6:**
  - Call `write_tables.write_tables(ch)` and `read_tables.read_tables(ch)`.
  - Test: a write into a temporary `DATA_DIR` (monkeypatched), and a read back. Keep both commands in the smoke DENY list.
  - Ruling: fix them. The owner kept both as port tools on 2026-10-12, and a kept tool should work. Cost if wrong: an immortal can reload the tables live.
- **The Task 3 minors:**
  - The notify fingerprint uses the path relative to `PACKS_DIR`, not the basename.
  - The band warning checks the final counter in `init_instance`.
  - Add a test where `notify.flush` fails during a boot failure.
- In `DEPLOYMENT.md`, section 3, update the boot-failure bullet so it says the wrap now covers all of setup.
- Sweeps: `boot`, `imm_server`, `smoke`.

### Task 5: Output, network and text minors (backlog deferred minors for Tasks 1, 1b, 1c, 2 and 3b)

**Files:**
- Modify: `src/rom24/comm.py`, `src/rom24/game_utils.py`, `src/rom24/miniboa/asyncio.py`, `src/rom24/miniboa/telnet.py`, `src/rom24/handler_pc.py`, `src/packs/core/commands/do_play.py`, `DEPLOYMENT.md`, `tests/gameplay/test_wave4_network.py`, `tests/gameplay/test_lockstep.py`
- Test: `tests/gameplay/test_wave7_output_minors.py`

**Close each listed minor as its backlog line says:**
- **Task 1:**
  - A stock-parity fix: stock queues "\n\r" first into an empty queue (comm.c write_to_buffer 1478-1481), so the overflow flush sends it.
  - A page that itself overflows in `page_to_char`.
  - A `queue_encoded(text)` helper to remove the duplicated queue code.
  - Fix the comm.c 1485/1487/1488 cites.
- **Task 1b:**
  - Two `DEPLOYMENT.md` wording fixes.
  - `_stock_strlen` must count a "[[" that is split across two adds the way stock does.
- **Task 1c:**
  - In `parse_gen_groups`, move the guards inside `if gn/sn is not None`.
  - Remove the repeated gen_data comment.
- **Task 2:**
  - A dead listener logs only the first time.
  - Detach the listener on POLLNVAL.
  - Give the `test_lockstep.py:443` fixture its keep hook.
  - Add a test that drives the close of a POLLNVAL'd descriptor through `comm.process_input`.
- **Task 3b:** an ASCII-only capitalize, as stock LOWER/UPPER. Use one helper; do not write a second one if one exists.
- **Drop these with no code:**
  - "hold reorders" (ruled in wave 6);
  - "report Concern 1 wrong" (a note about a report);
  - "no overflow test on a real OS socket" (the `output_caps` sweep covers it);
  - "do_tabledump TypeError" (closed by Task 4).
- Sweeps: `output_caps`, `connections`, `music`, `creation`, `communication`.

### Task 6: The command audit gate (backlog Tests 24, Task 7 minors)

**Files:**
- Modify: `tools/difftest/command_audit.py` (split `StepLines` into `tools/difftest/step_lines.py`)
- Test: `tests/tools/test_command_audit.py`

**What to do:**
- Fix the five false-pass shapes, as the backlog item sketches them, with one test per shape.
- The Task 7 minors:
  - a test for the `+=` rule;
  - a punctuation head becomes a one-char word (stock interp.c 400-413);
  - the docstring names `%i`;
  - memoize the path search;
  - split out `StepLines`.
- Verify: the gate passes on every scenario (`uv run python -m tools.difftest audit-commands`, or the command the module docstring names).

### Task 7: Harness and test minors (backlog deferred minors for Tasks 1d, 3b, 4, 5 and 6)

**Files:**
- The tests and tools that each backlog line names.

**What to do:**
- Close each line as written. This covers:
  - the Task 3b redundant assert at `test_wave6_divergences.py:158`;
  - the Task 4 test lines (the private `_traced` call, and the import order);
  - every Task 1d, 5 and 6 line except the dropped ones below.
- `pfile_scan` sets `sys.dont_write_bytecode` only under `__main__`.
- The no-`__pycache__` test pins each safeguard alone.
- Measure Tests 16 with `--durations` in a full run, and put the number in the report.
- **Drop these:**
  - "Task 6: plant wrapper only in scratchpad": the wrapper is gone, and plants are redone under the Diff Protocol when needed.
  - "Task 7: backlog numbering": moot in the new file.
- Sweeps: `output_caps` (for the Task 1d test-only changes, run once).

---

## Part C: The burn-down

### The burn-down procedure (Tasks 8-20)

Each burn-down task owns one row of the table below. Its implementer follows these steps:

- [ ] **Step 1: Take the files off the list.** Remove the row's files from the legacy list (the ty override include and the ruff per-file-ignores), and lower `LEGACY_CEILING` to match. Then run `uv run ty check src tools --output-format concise` and `uv run ruff check src tools --select ANN --output-format concise`. Save both outputs in your scratchpad. Build the site list from them with a script.
- [ ] **Step 2: Prepare each file.** Add `from __future__ import annotations`. Put annotation-only imports under `if TYPE_CHECKING:`.
- [ ] **Step 3: Annotate.**
  - Annotate every parameter and return in the row's files.
  - Declare instance attributes at class level as bare declarations.
  - Annotate module globals that infer as Unknown (for example, an empty `[]` or `{}`).
- [ ] **Step 4: Fix every ty diagnostic** in the row's files under the Narrowing and Suppression rules.
  - New diagnostics may appear in files that are already strict. Fix them in this task, because CI must stay green.
  - Diagnostics in files still on the list stay hidden. Leave them.
- [ ] **Step 5: Fix real bugs separately.** A real bug gets a failing test first, then a separate commit that fixes it with a stock cite. If it is bigger than about 30 lines, record it in the backlog and keep the current behavior.
- [ ] **Step 6: Run the detector.** Run `uv run python -m tools.typing_ast_diff <BASE>`. List each reported file in the report, with each runtime change and its reason.
- [ ] **Step 7: Test runtime changes.** Each runtime change on a path that can really be None gets a test that pins the stock behavior or the old failure mode (Review Focus 3).
- [ ] **Step 8: Verify.** Run the wave-7 Verify list and the wave-6 full suite (three orders). Run `smoke`, plus the sweeps for any code the detector reported.
- [ ] **Step 9: Commit.** Bug fixes come first, then `refactor(typing): <row> strict (N files off the legacy list)`.

**The rows.** Each count is the 2026-11-24 count of ANN sites and ty diagnostics under strict rules. Paths are under `src/rom24/` unless shown.

| Task | Row | Files | ANN | ty |
|---|---|---|---|---|
| 8 | Foundation | `merc`, `settings`, `const`, `tables`, `bit`, `flag_registry`, `game_utils`, `stock_rng`, `rng_trace`, `physical`, `type_bypass`, `sys_utils`, `atomic_file`, `shell`, `skills`, `magic`, `state_checks`, `mem_report`, `immortal`, `__init__` | 447 | 74 |
| 9 | Characters | `living`, `handler_ch`, `handler_pc`, `handler_npc`, `inventory`, `equipment`, `environment`, `instance`, `affects` | 337 | 214 |
| 10 | Objects and rooms | `handler_item`, `item_flags`, `object_creator`, `handler_room`, `world_classes`, `effects` | 468 | 164 |
| 11 | Extension API | `api`, `packs`, `interp`, `prog_context`, `prog_triggers`, `hotfix` | 244 | 8 |
| 12 | Game systems | `fight`, `handler_magic`, `handler_game`, `update`, `special`, `music`, `notes`, `ban`, `shop_utils`, `save`, `pet_persist` | 357 | 39 |
| 13 | Network and login | `comm`, `nanny`, `miniboa/*`, `pyom`, `auth`, `boundary`, `notify`, `lifecycle` | 433 | 33 |
| 14 | Loading | `db`, `area_convert`, `area_loader_json`, `database/**`, `uait/legacy_loads` | 133 | 27 |
| 15 | Commands A-L | `src/packs/core/commands/do_[a-l]*.py`, `src/packs/core/commands/__init__.py` | ~230 | ~70 |
| 16 | Commands M-Z | `src/packs/core/commands/do_[m-z]*.py` | ~320 | ~45 |
| 17 | Spells | `src/packs/core/spells/*.py` | 204 | 55 |
| 18 | Harness core | `tools/difftest/*.py` (not `scenarios/`) | 534 | ~80 |
| 19 | Scenarios | `tools/difftest/scenarios/*.py` | 932 | ~20 |
| 20 | Other tools | `tools/stock_audit/*`, `tools/stock_c/*`, `tools/pfile_scan.py`, `src/areas/midgaard/progs.py` | 278 | ~14 |

**Notes for each row:**
- **Row 8:**
  - Includes backlog Typing 10 for `game_utils.py:706` (`update_wrapper` on a union).
  - Includes the Task 4 minor: name the wrapper params as stock names them, so `number_bits(width=)` and `dice(number=, size=)` work.
- **Row 9:** `Living`'s JSON codec is the main `Any` boundary.
  - Declare each attribute the codec sets as a bare class-level declaration.
  - `to_json` and `from_json` may use `Any` (with `noqa: ANN401` and a reason).
- **Row 11:**
  - Type `api.command` with `ParamSpec`/`Callable`, so the 100 pack decorator diagnostics clear when Rows 15-17 run.
  - The ctx API (`BaseCtx`, `CommandCtx`, `SpellCtx`) is the Phase 2 surface. Make its types exact: no `Any`, and no `object` where a real class exists.
- **Row 13:** includes the rest of backlog Typing 10:
  - `telnet.py:279` `wrap: int | None`;
  - the `pyom.py:81` `keep_inactive` type;
  - `overflowed` and `closing` declared in `TelnetClient.__init__`.
- **Rows 15-17:**
  - Command files take `ctx: api.CommandCtx` and spell files take `ctx: api.SpellCtx`. Each returns `None`, unless the file returns a value today.
  - Run the sweeps that reach the commands the detector reports.
- **Rows 18-20:** tools need no stock cites, but they still follow the no-runtime-change rule.

---

### Task 21: Retire the legacy list

**Files:**
- Modify: `pyproject.toml`, `tests/tools/test_typing_ratchet.py`, `tools/typing_ratchet.py`, `README.md` (the development section; create one if there is none), `docs/superpowers/plans/2026-11-24-wave-7-backlog.md`

- [ ] **Step 1:** Confirm that `legacy_files()` is empty and `LEGACY_CEILING == 0`. If a row was parked, stop: this task waits until the row is done.
- [ ] **Step 2:** Remove both override blocks and every ANN per-file-ignore, except the permanent one. Change `test_ceiling` to assert that `pyproject.toml` has no `[[tool.ty.overrides]]`.
- [ ] **Step 3:** In `README.md`, write three lines on how to run the checks: `uv run ty check src tools`, `uv run ruff check src tools --select ANN`, and the rule that new code is strict.
- [ ] **Step 4:** Move any "## Found in wave 7" items that are still open into a new `docs/superpowers/plans/<date>-wave-8-backlog.md`. Delete the wave-7 backlog file once it is empty.
- [ ] **Step 5:** Run the full Verify list. Commit.

## Final steps (controller)

- Re-run every sweep scenario on HEAD with the trace on, with a per-scenario timeout of at least 7200 seconds. Every report must exit 0 and match its committed copy, except the Port line.
- Run a whole-branch review on the most capable model, then one fix wave and one re-review.
- Record the rulings in the ledger, and report them to the owner.
- Fast-forward `parity/wave-7` into local `master`. Never push.
- Then start Phase 2 with the brainstorming skill: the extension-platform spec, for the owner's approval.
