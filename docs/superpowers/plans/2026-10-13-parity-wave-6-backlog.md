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

4. **An id equal to MAX_PFILE_ID is still accepted** (Task 7; `src/rom24/db.py` 119, `src/rom24/instance.py` 262 instancer).
   - The next id is then above the bound, and the next boot's id walk ignores it.
   - Only a hand edit makes such an id.
   - Fix: cap the counter in instancer().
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

1. **The off-path cost wording** (Task 1; `docs/superpowers/plans/2026-10-13-parity-wave-5.md` 134, the Global Constraints; `src/rom24/game_utils.py` 683-690).
   - They say a draw with the trace off costs "one extra attribute check". The wrapper also adds one Python call per draw. The review measured no difference (500 to 600 ns a draw either way).
   - Fix: correct the wording.
2. **Seven near-copy RNG wrappers** (Task 1; `src/rom24/game_utils.py` 683 on, `tools/stock_c/patches/0003-rngtrace.patch`).
   - The plan required them, and they are harmless.
   - Fix (or never): one shared wrapper.
3. **resolve_callers gives no reason when addr2line fails** (Task 1; `tools/difftest/servers.py` 283-300).
   - It returns an empty map. It is harness-only.
   - Fix: report the error in the trace hunk.
4. **The spec_thief UMIN test lost its own proof of the number_bits(5) roll** (Task 2; `tests/gameplay/test_audit_update.py` 721).
   - `tests/gameplay/test_diff_trace_specials.py` covers the roll today.
   - Fix: pin the roll in the unit test again.
5. **number_bits pins that select by width or call order** (Task 2).
   - `tests/gameplay/test_task8_round1.py` 220-229 is unguarded. `tests/gameplay/test_audit_fight.py` 303 and `tests/gameplay/test_fight_division_parity.py` 48-56 are guarded.
   - A change in draw order can make a pin hit the wrong draw.
   - Fix: assert the pinned draw's width and place, as the guarded ones do.
11. **The rotation test checks only the config dict** (Task 6; `tests/test_logging_rotation.py` 4).
    - Fix: check the live handlers' class, size and count.
12. **The worn-only case is not checked across save and reload** (Task 7; `tests/gameplay/test_wave5_pfile_ids.py` 489).
    - Stability round 1 runs the A-first order only. After the first load it becomes the "worn" case, which is tested in both orders.
    - Fix: add the reload and the B-first order.
13. **The pfile_scan fixtures share key constants with the tool** (Task 8; `tests/tools/test_pfile_scan.py` 49-50, `_ED_KEY` and `_ITEMS_KEY`).
    - The fixtures are hand-built JSON. None comes from the real save code.
    - Fix: build one fixture with the real save.
14. **pfile_scan's child answers over stdout** (Task 8; `tools/pfile_scan.py` scan, `json.loads(proc.stdout)`).
    - Anything in the import chain that prints breaks it. It then fails loudly, never as a false all-clear.
    - Fix: pass the result through a temporary file.
15. **The clone tests use committed HEAD, not the working tree** (Task 8; `tests/tools/test_pfile_scan.py` _git_clone_of_head).
    - Fix: copy the working tree, or say so in the test.
16. **The pfile_scan tests are slow** (whole-branch review Minor 4; `tests/tools/test_pfile_scan.py`).
    - Each test starts its own worker process: about 3.5 s each, about 28 s in all when run serially.
    - Fix: share one scan result per module.
17. **pfile_scan writes tools/__pycache__/ without PYTHONDONTWRITEBYTECODE** (found in the wave-5 final fix wave; `tools/pfile_scan.py`, `tests/tools/test_pfile_scan.py` _run_scan_from).
    - Python caches the tool's own bytecode in the checkout. `_run_scan_from` sets `PYTHONDONTWRITEBYTECODE=1` itself, so the clone test cannot see it. DEPLOYMENT.md section 11 now tells the operator to set it.
    - Fix: a clone test without the variable, and a tool that leaves no cache either way (for example, by running the scan with `python -B`).
18. **Wave-5 tests leave spawned objects to the root conftest** (Task 9; `tests/gameplay/test_wave5_player_text.py`: the bag, the keeper, the pet, the jukebox and the clone).
    - The Global Constraints say to clean up explicitly.
    - Fix: extract each one in a finally.
19. **The moves_more key commands are not pinned** (Task 10; `tests/tools/test_wave5_task10_scenarios.py`).
    - No test checks that each section still sends its key command: quaff misty, sneak, force bull follow, sit saddle.
    - Fix: one assertion per section.
20. **No plant on moves_more step 111** (Task 10; `tools/difftest/scenarios/moves_more.py` 218).
    - The step is an aggressive NPC at a gate into a law room (act_enter.c do_enter 122-127). Its text is shared with the curse branch.
    - Fix: a planted drift that changes only that branch.
21. **Harden the command audit gate** (Task 12; `tools/difftest/command_audit.py` step_lines 173, _words 200).
    - It can pass falsely: a glued line ("murde" + "r" counts `murde`), dead code, a step method on any receiver, and both branches of an if-expression. No scenario uses these shapes today. The docstring now says so (wave-5 final fix wave).
    - Fix: count only a Session's step calls, read a whole `+` chain, and treat an if-expression whose branches give different words as unresolved.
22. **The PRESENT checks for repeated labels** (Task 12; `tests/tools/test_wave5_task12_scenarios.py` 120).
    - Twelve consider steps share labels, so the checks do not pin which level gap prints which text. The compact blank-line difference is not pinned either.
    - Fix: give each step its own label, or check by position.
23. **The snoop-o-rama naming a switched immortal's body is not swept** (`docs/superpowers/audits/2026-10-12-sweep-coverage.md`, the "player text" row; comm.c process_output 1293-1294).
    - The snooper needs more trust than the switched immortal, and the sweep's two immortals are both level 60. It is unit-tested in `tests/gameplay/test_wave5_player_text.py`.
    - Fix: a sweep step with a switched immortal of a lower level.

## Divergences found, not fixed yet

1. **The `play list` header skips stock's capitalize()** (Task 1b review; `src/packs/core/commands/do_play.py` 34).
   - Stock adds the header as `capitalize(buf)` (music.c 261-262). capitalize lowers every letter, then raises the first one (db.c 3241-3251).
   - The port raises only the first letter. So a jukebox whose short description has a capital letter after the first shows that capital on the port and not on stock.
   - Stock's own jukebox is "the juke" (midgaard.are 3200), so the stock world never shows the difference. Only a `string obj` on a jukebox can.
   - capitalize keeps the length. So the header's add to the BUFFER, and the 16384-character cut after it, are the same on both.
   - Fix: lower the rest of the header, as capitalize does. Size: one line and a test.
2. **The real-time poll can write to a client whose read just failed** (Task 2; `src/rom24/miniboa/asyncio.py` TelnetServer.poll, the send loop at its end).
   - Stock clears a failed read from out_set (`FD_CLR`, comm.c 741) and drops its output (`outtop = 0`, 744). So nothing more goes to that socket.
   - The port's real-time poll reads first, then sends. A client whose read fails in that poll is still in the poll's ready send list, so its waiting output still goes out. The input pass then drops the rest and closes it.
   - Only a peer that closed its sending side but still reads (a half close) could see this. Output waits in the queue only after a partial send. Lockstep sends nothing in the poll, so the sweeps never see it.
   - Left out of Task 2: Task 2 covers the lists the poll builds, and this is the list select returns.
   - Fix: skip an inactive client in that send loop. Size: one line and a real-socket test with a half-closed peer.

## Not reachable in stock

No work. These are kept for the record.

1. **pass door at an EX_NOPASS exit** (act_move.c move_char 89). db.c load_rooms 963-969 sets EX_NOPASS only for an exit whose "locks" value is 3 or 4, and no stock area file uses either (`tests/tools/test_wave5_task10_scenarios.py`, test_no_stock_exit_has_ex_nopass).
2. **do_qui's own text and the `go` entry** (act_comm.c 1386-1390; do_enter). Stock's interpret takes the first entry in cmd_table order whose name the word starts (interp.c 421-428). "quiet" comes before "qui", and "goto" and "gossip" come before "go". So both entries are dead in stock.
3. **ACT_UPDATE_ALWAYS** (update.c mobile_update 389). No stock mob has it.
