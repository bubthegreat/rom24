# Stock ROM Parity — Wave 7 Backlog

Items left open at the end of wave 6 (`docs/superpowers/plans/2026-10-14-parity-wave-6.md`), for the next wave, the strict-typing wave. The behavioral authority is stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`). Each item names the task that found it.

## Robustness

None left open.

## Typing

10. **Type gaps in wave-6 code** (wave-6 final review; for the typing wave).
    - `src/rom24/game_utils.py:706`: `update_wrapper` is called on a union of wrapper types.
    - `src/rom24/miniboa/telnet.py:279`: `wrap: int = None`. Fix: `int | None`.
    - `src/rom24/pyom.py:90`: the `keep_inactive` assignment.
    - `d.overflowed` and `d.closing` are set on the fly and never declared on TelnetClient. Fix: declare both flags in `TelnetClient.__init__`.

## Tests and harness

24. **The command audit gate can still pass falsely in five shapes** (wave-6 Task 7 review; `tools/difftest/command_audit.py`, the module docstring's "What the reader still does not see").
    - Each shape can count a word that no run types. The gate passes truly on HEAD: the Task 7 review checked that no mortal cmd_table entry is typed only through one of these shapes.
    - A name bound more than once gives every value bound to it, in any order (`_local` and `_module_name` read all bindings). Fix: read only the bindings that reach the step line in statement order. Size: about 80-120 lines plus tests.
    - An `if` statement whose test the reader cannot decide counts both branches. Fix: count a word only when every branch types it, or name each branch-only line as unresolved. Size: about 60 lines plus tests.
    - A loop that runs no times still counts its body. Fix: count a `for` body only when the reader can see that its iterable is not empty (a non-empty literal, or a list with a live append). Size: about 20 lines plus a test.
    - A lambda that is never called counts its body (`cb = lambda: s.cmd("Bob", "murder")` gives `murder`): `_live` stops only at a def. Fix: treat a lambda as its own unit, reached only when it is called or passed on. Size: about 30 lines plus a test.
    - A statement after an `if`/`else` whose branches both end (`return`, `raise`, `break`, `continue`) counts: `_mark_dead` kills only the statements after an ending statement in its own block. Fix: a "this block always ends" check that recurses into `if`/`else`. Size: about 25 lines plus a test.

## Deferred minors from wave 6

Copied from the wave-6 ledger (`.superpowers/sdd/2026-10-14-parity-wave-6/progress.md`) by script, minus the five closed or fixed in wave 6.

- Task 1d: test_wave6_output_caps_scenario.py:198 cites do_tell 900-911 (AFK branch is act_comm.c 876-890); :225 cites do_replay 264 clear_buf (it is 265).
- Task 1d: output_caps.py:80 cites interp.c 305-344; `set` is at 298.
- Task 1d: scenario.py:44 + report say unstall read is capped at STALL_READ_CAP in all; deadline is per connection (~2x60 s).
- Task 1d: scenario.py:41 "a close is not seen" while stalled; send_line can mark closed on OSError in a divergent run.
- Task 1d: test_both_closes_give_the_same_outcome (test :381) closes sockets only on pass; use try/finally.
- Task 1d: PRESENT check for `look in bag` only checks "A bag holds:"; pin 128 bread lines then prompt with no empty line.
- Task 1d: allowlist._replay_line duplicates scenario text builder (guarded by a test).
- Task 4: game_utils.py:188,201 wrapper params named a/b; number_bits(width=)/dice(number=,size=) keyword calls would now fail (none today). Fix in the typing wave or name params.
- Task 4: test_diff_trace_percent.py calls private game_utils._traced.
- Task 4: import ordering in test_audit_fight.py / test_fight_division_parity.py (ruff format; pre-existing).
- Task 5: pfile_scan sets sys.dont_write_bytecode on import (affects pytest pyc writes after collection); set it only under __main__.
- Task 5: no-__pycache__ test does not pin either safeguard alone.
- Task 5: Tests 16 in-suite time not measured (use --durations in a full run).
- Task 6: Tests 19 missing-command failure is a bare ValueError (list.index); a helper with a message would help.
- Task 6: compact test lambdas carry noqa: E731; use nested defs.
- Task 6: Tests 20 plant wrapper lives only in scratchpad; consider committing under tools/.
- Task 6: test_logging_rotation.py `len(live) == 2` assumes no other FileHandler on the library logger.
- Task 6: a rename or .md.gz move of the mortal_more report would skip report checks silently; add an exists assertion.
- Task 7: `+=` rule (command_audit.py:785, :860) has no test.
- Task 7: a punctuation head glued to an unknown piece gives no word (stock interp.c 400-413 makes it a one-char word); false fail only.
- Task 7: docstring says %s and %d; _percent also takes %i.
- Task 7: _instances/heads path search has no memo (exponential in principle; 0.9 s today).
- Task 7: command_audit.py grew 550 → 1039 lines; StepLines could be its own module.
- Task 7: backlog item numbered 24 while Robustness shows 1-8 (numbering is per-section, continuing wave-5 numbers).

## Found in wave 7

- **Four engine import cycles break when a module in them is imported first** (Task 1, found by `tests/tools/test_import_all.py`; it lists each failing module with its reason).
  - The server never hits them: pyom imports `rom24.comm` first, and comm pulls in the whole engine in a working order.
  - `living` cycle: `src/rom24/living.py:10` imports handler_game, which reaches `src/rom24/handler_npc.py:21` `class Npc(living.Living)` before Living exists. Hits `rom24.living`, `rom24.interp`, `rom24.api`, `rom24.uait.legacy_loads`, and the pack files `do_affects`, `do_afk`, `do_alias`, `do_allow` when they load first.
  - `environment` cycle: `src/rom24/environment.py:6` imports handler_game, which reaches `src/rom24/handler_room.py:23` (subclasses `environment.Environment`). Hits `rom24.environment`, `rom24.handler_item`, `rom24.world_classes`, `rom24.area_loader_json`, `rom24.update`, and the pack file `do_advance`.
  - `affects` cycle: `src/rom24/affects.py:9` imports handler_game, which reaches `src/rom24/living.py:255` (subclasses `affects.Affects`). Hits `rom24.affects`.
  - `prog_context` cycle: `src/rom24/prog_context.py:9` imports handler_game, which reaches `src/rom24/prog_triggers.py:15` `from rom24.prog_context import Ctx`. Hits `rom24.prog_context`.
  - Fix sketch: in each base module, move the import that starts the cycle (handler_game) below the class definition, or into the functions that use it. Then remove the module's entries from `EXPECTED_ENGINE_FAILURES` and `EXPECTED_PACK_FAILURES`. This changes runtime import order, so it is its own commit with the import-all test as its proof.
- **ty warns on every run that the block-1 include list is too large** (Task 1; `pyproject.toml` first `[[tool.ty.overrides]]`). ty 0.0.109 prints "WARN Glob expressions regex is larger than 1000000 bytes, falling back to full directory traversal!" when an include list holds more than about 300 paths. Block 1 holds 386. Task 1 checked in a scratch worktree that the overrides still apply to exactly the listed files. The warning goes away once block 1 shrinks below about 300. No fix needed.
- **Every `__del__` stops at its first line: `logging.Logger` has no `trace`** (Task 3; `src/rom24/handler_pc.py` Pc.__del__, `src/rom24/handler_npc.py:77`, `src/rom24/handler_item.py:400`, `src/rom24/handler_room.py:82`, `src/rom24/world_classes.py:63`).
  - Each one starts with `logger.trace("Freeing %s" % str(self))`. The standard logger has no `trace` method, so that line raises AttributeError, and the bare `except:` swallows it.
  - So no `__del__` body runs. The instance and template counters never go down (nothing reads them today), and no `__del__` ever unregisters anything.
  - This is why the `__del__` path of wave-7 Robustness 7 could not happen on the live server. Task 3 still changed Pc.__del__'s check to `is self`. Its test gives the logger a `trace` method, so the check runs.
  - Npc.__del__ and Items.__del__ have the same shape as the old Pc check: `instance.characters.get(id)` and `instance.items.get(id)` are truthy for another live object with the same id.
  - Fix sketch: make the line `logger.debug("Freeing %r", self)`, or drop it. First make `Pc.__repr__` safe for a None id (it uses `%d`): a template Pc and the inert Pc that Robustness 7 leaves have none. Give Npc.__del__ and Items.__del__ the same `is self` check. Size: about 15 lines plus a test.
- **An earlier login's fresh-id copy can be stranded** (Task 3; `src/rom24/handler_pc.py:616-641` Pc._take_from_earlier_login, `src/rom24/comm.py:846` _free_unplaced_character).
  - The earlier login loaded object X as a copy X' with a fresh id, because another holder had X (wave-5 ruling). Its free then raised before it reached X'.
  - The pfile still lists X, not X'. So the next login loads its own copy of X and does not keep X'.
  - X' stays live. Its holder id is the character's id, but no Pc lists it. The handoff clears the old Pc's inventory, and a second free of the old Pc now returns at once (it is not the Pc filed under that id). So nothing frees X'. It is a leak, not a loss. It needs two faults and a duplicate id.
  - Fix sketch: in `_take_from_earlier_login`, before clearing the old Pc's inventory, extract (each in its own `boundary.guard`) every object it still lists that the new Pc did not keep. The keep path runs per object, so do it once, after the new Pc's inventory loop in `Pc.__init__`. Size: about 15 lines plus a test.
- **An object whose own extract raised in the nanny free stays live** (Task 3; `src/rom24/comm.py:883` the `free_char` guard, `src/rom24/handler_item.py:770` Items.extract).
  - Since Robustness 8, the free reports the failure (Discord names the object and the character) and frees the rest. The failed object is left live.
  - If it raised before it left its holder, its holder id is still the character's id. The next login of that character keeps it (the wave-6 keep path). If the character never logs in again, it stays live until a reboot.
  - If it raised after it left its holder (Items.extract sets `environment = None` first, then extracts the contents), its holder id is None. No login keeps it: the next login loads a copy, and the old object stays live, held by no one.
  - Fix sketch: after a failed extract, unregister the object and its contents anyway (`instance_destructor`, each guarded), so a failed extract cannot leave a live object. Or report live objects held by no one in a periodic check. Size: about 15 lines plus a test.
- **A table dump loses each table's order** (Task 4; `src/rom24/database/write/write_tables.py:44` and `:46`, `json.dumps(..., sort_keys=True)`).
  - tabledump writes every dict table with its keys sorted. A flag table read back from a dump is then in name order, not in the order the packs give it.
  - Order matters for a lookup by prefix: stock flag_lookup (lookup.c 38-50) returns the first match in table order.
  - Nothing reads a dump today: tableload reads the packs' data folders (read_tables._default_locs), not `settings.DATA_DIR`. So it matters only if someone copies a dump into a pack.
  - Fix sketch: drop `sort_keys=True` in write_table (json keeps a dict's order). Then extend Task 4's dump-and-read-back test (tests/gameplay/test_wave7_boot_reporting.py) to compare the order too. Size: 2 lines plus the test change.
- **An import error before `pyom()` runs is not reported** (Task 4; `src/rom24/pyom.py:8-16`, the module-level imports; `pyproject.toml:28`, the `rom24 = "rom24.pyom:pyom"` entry point).
  - Robustness 9's wrap starts inside `pyom()`. Python imports the whole engine first (pyom imports comm, and comm imports the rest). An error there (a bad engine file, or an import cycle) crashes before the wrap exists, with no Discord report. On k8s that is a silent crash loop. DEPLOYMENT.md section 3 says so.
  - A bad pack file is not in this group: `packs.load_pack_code` loads pack code inside `init_monitoring`, under the wrap, and reports each bad file itself.
  - Fix sketch: a small entry function in its own module that imports only `lifecycle` (it needs `notify` and `settings`, no engine) and then imports `rom24.pyom` inside a try that calls `lifecycle.on_boot_failure` and re-raises. Point the console script and `python -m` at it. Size: about 15 lines plus a test that a raising import is reported once.
- **An overflow close of a paging descriptor drops stock's pager line** (Task 5; `src/rom24/comm.py` write_to_buffer's first check, `if getattr(d, "overflowed", False): return`, and close_socket's flush, `d.send("[[Hit Return to continue]]\n")`; tests `tests/gameplay/test_wave7_output_minors.py` test_a_page_that_overflows_with_room_for_the_pager_line, a strict xfail that asserts stock's bytes, and test_a_page_that_overflows_closes_the_link_when_the_line_ends, which pins the drop past the cap).
  - Stock close_socket flushes with process_output(d, FALSE) (comm.c 966-967). While d->showstr_point is set, that writes "[Hit Return to continue]\n\r" (1224-1225) before the buffer goes out. On an overflow close, it is set whenever the text that overflowed was a page (show_string clears it only after its write_to_buffer returns, 2403-2414), or whenever paged text was waiting.
  - The port marks the descriptor overflowed first, so its flush's pager line goes to write_to_buffer and is dropped. Also, the port's close waits for the end of the line (the hold), and by then show_string has set showstr_point to None after the last page, so the port would not write it even without the drop.
  - Only a client that is still reading sees the difference: one more line before the connection ends. No sweep covers it (output_caps closes at scroll 0).
  - Stock writes the pager line only while it fits. Past the cap its close_socket calls itself without end (the pager write overflows, and write_to_buffer calls close_socket again, comm.c 1485-1488); the port's `closing` check must keep dropping it there.
  - Fix sketch: in `_overflow`, note `d.overflow_paged = _paging(d)` (the pager state at stock's close). In close_socket's flush, write the pager line when `_paging(d)` or that flag is set, measured as write_to_buffer measures text but past its `overflowed` check (a small `_queue_measured(d, text)` that both use). Size: about 15 lines. The strict xfail test then passes, so the fix fails the suite until it removes that test's xfail mark.
- **Three more stock capitalize() sites use str.capitalize** (Task 5; `src/packs/core/commands/do_group.py:35`, `src/packs/core/commands/do_guild.py:44` and `:47`, `src/packs/core/commands/do_exits.py:57`).
  - Stock: act_comm.c 1721 `capitalize( PERS(gch, ch) )`, act_wiz.c 222 and 225 (the clan name), act_info.c 1355 (the direction name). Stock capitalize changes ASCII letters only; str.capitalize changes every letter, and makes "ß" into "Ss".
  - Only do_group can differ: PERS gives a mob's short description, which `string` can set to any text, or an old pfile's name. Clan names and direction names are ASCII tables.
  - Leave `src/rom24/handler_pc.py:62` (the pfile path, stock save.c 137) as it is: a new capitalize there would move an existing non-ASCII name's pfile.
  - Fix sketch: use `game_utils.capitalize` at the three sites, with a do_group test whose member has a non-ASCII short description. Size: 4 lines plus a test.
