# Stock ROM Parity — Wave 6 Backlog

Items found during wave 5 (`docs/superpowers/plans/2026-10-13-parity-wave-5.md`) and left for wave 6. The behavioral authority is stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`). Each item names the task that found it. The wave-5 whole-branch review triaged the task reviews' deferred minors; every one it marked "wave 6" is here. The last wave-5 backlog item (Robustness 4) moved here too.

## Owner decisions

1. **The prod log level is never applied** (wave-5 backlog Robustness 4; wave 4 final fix wave and its re-review; `src/rom24/__init__.py` 17).
   - Closed by owner ruling 2026-10-14: keep DEBUG.
   - The k8s ConfigMaps set `PYROM_LOG_LEVEL` (prod: WARNING). No code reads it. The code reads `ROM24_LOGGING_LEVEL`, and with that unset it logs at DEBUG. So every environment logs at DEBUG today.
   - At DEBUG every typed line is logged, so the rotated logs (6 x 10 MB) may hold only hours of play (DEPLOYMENT.md section 3).
   - Fix: read `PYROM_LOG_LEVEL` as a fallback for `ROM24_LOGGING_LEVEL`. This changes prod to WARNING and hides the INFO repair and copy lines, so the owner decides when. The k8s side is the owner's.
   - Not a parity item: stock writes its log to stderr only. Size: about 5 lines plus a test.

## Robustness

6. **`tabledump` and `tableload` always raise** (Task 1c; `src/packs/core/commands/do_tabledump.py` 17, `do_tableload.py` 17).
   - Each one calls a module, not a function: `database.write.write_tables(ch)` and `database.read.read_tables(ch)` name the modules write_tables.py and read_tables.py. The functions inside have the same names.
   - On the live server, tableload raises TypeError ("'module' object is not callable"). tabledump raised AttributeError before Task 1c (nothing loaded `rom24.database.write`). Task 1c added the submodule import ty asked for, so it now raises the same TypeError. The boundary guard reports each one.
   - Both are port-only immortal tools (owner rulings 2026-10-12). Stock ROM 2.4b6 has neither. tests/gameplay/test_smoke_all_commands.py keeps both in its DENY list, so no test runs them.
   - Task 1c did not make them work: that would change a reachable path. tabledump would write every table under `settings.DATA_DIR`, and tableload would reload the live tables.
   - Fix, if the owner wants them: call `write_tables.write_tables(ch)` and `read_tables.read_tables(ch)`, with a test that writes into a temporary directory.
7. **A second free of a dropped login's Pc can undo the next login** (wave-6 Task 3, found while fixing the nanny cleanup leak; `src/rom24/comm.py` _free_unplaced_character and close_socket, `src/rom24/handler_pc.py` Pc._load_pfile_object and Pc.instance_destructor).
   - Fault 1: a login drops at the MOTD, and `_free_unplaced_character` raises partway. The old Pc stays in `instance.global_instances` under its instance id. The closed descriptor still holds it (`d.character`), because close_socket clears that only after the free returns. Its inventory still lists the objects the free did not reach.
   - The same character logs in again. The new Pc takes the same instance id, and Pc._load_pfile_object keeps those live objects as its own (wave-6 Task 3).
   - Fault 2: the old Pc's free runs again after that login. It would extract the objects the new Pc now holds, because the old inventory still lists their ids. Then `instance_destructor()` would take the new Pc off the char list and out of `global_instances`, because both Pcs use one id.
   - Live play cannot reach it today. After the failed close, the next miniboa poll calls `on_disconnect`, which runs close_socket once more and then drops the client. That retry runs at the next poll, before any new login can finish. Nothing else keeps the old Pc.
   - Fix sketch: when Pc._load_pfile_object keeps a live object from an earlier login, also take it out of the old Pc's inventory. The old Pc is `global_instances[instance_id]` at that point, before `instance_setup` replaces it. Then make the old Pc inert: an empty inventory and no instance id, so a later free, or its `__del__`, finds nothing to free. Size: about 15 lines plus a test.
8. **An object whose extract raised after it left its holder still leaks** (wave-6 Task 3; `src/rom24/handler_item.py` Items.extract, `src/rom24/handler_pc.py` Pc._load_pfile_object).
   - Items.extract first leaves its holder (`environment = None`), then extracts its contents, then unregisters itself. If a content's extract raises, the object stays live with no holder.
   - The Task 3 fix keeps only a live object whose holder id is the character's own id. This one names no holder, so the next login loads a copy, and the old object stays live, held by no one.
   - It needs the same two faults as item 7, and the result is a leak, not a loss.
   - Fix sketch: in _free_unplaced_character, guard each carried object's extract, so one failure does not stop the rest, and report each failure (boundary). Size: about 10 lines plus a test.

## Tests and harness

24. **The command audit gate can still pass falsely in five shapes** (wave-6 Task 7 review; `tools/difftest/command_audit.py`, the module docstring's "What the reader still does not see").
    - Each shape can count a word that no run types. The gate passes truly on HEAD: the Task 7 review checked that no mortal cmd_table entry is typed only through one of these shapes.
    - A name bound more than once gives every value bound to it, in any order (`_local` and `_module_name` read all bindings). Fix: read only the bindings that reach the step line in statement order. Size: about 80-120 lines plus tests.
    - An `if` statement whose test the reader cannot decide counts both branches. Fix: count a word only when every branch types it, or name each branch-only line as unresolved. Size: about 60 lines plus tests.
    - A loop that runs no times still counts its body. Fix: count a `for` body only when the reader can see that its iterable is not empty (a non-empty literal, or a list with a live append). Size: about 20 lines plus a test.
    - A lambda that is never called counts its body (`cb = lambda: s.cmd("Bob", "murder")` gives `murder`): `_live` stops only at a def. Fix: treat a lambda as its own unit, reached only when it is called or passed on. Size: about 30 lines plus a test.
    - A statement after an `if`/`else` whose branches both end (`return`, `raise`, `break`, `continue`) counts: `_mark_dead` kills only the statements after an ending statement in its own block. Fix: a "this block always ends" check that recurses into `if`/`else`. Size: about 25 lines plus a test.

## Divergences found, not fixed yet

## Not reachable in stock

No work. These are kept for the record.

1. **pass door at an EX_NOPASS exit** (act_move.c move_char 89). db.c load_rooms 963-969 sets EX_NOPASS only for an exit whose "locks" value is 3 or 4, and no stock area file uses either (`tests/tools/test_wave5_task10_scenarios.py`, test_no_stock_exit_has_ex_nopass).
2. **do_qui's own text and the `go` entry** (act_comm.c 1386-1390; do_enter). Stock's interpret takes the first entry in cmd_table order whose name the word starts (interp.c 421-428). "quiet" comes before "qui", and "goto" and "gossip" come before "go". So both entries are dead in stock.
3. **ACT_UPDATE_ALWAYS** (update.c mobile_update 389). No stock mob has it.
