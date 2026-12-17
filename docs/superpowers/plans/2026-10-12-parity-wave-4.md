# Stock ROM Parity Wave 4 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Close the wave-4 backlog. Carry out the owner's decisions. Then run stock ROM 2.4b6 C and the Python port side by side, in lockstep and with the same random numbers, and fix every difference the transcripts show. When this is done, the port gives the same expected behavior as stock.

**Architecture:**
- Part A fixes the final re-review residuals (backlog items 37-41). Its centre is a stock-shaped game-loop pass: one input pass per pulse, then the updates, then the output.
- Part B carries out the owner's decisions (the rulings below).
- Part C builds the differential harness:
  - a patched stock C build that boots locally;
  - the stock random number generator in the port (glibc `random() >> 6`);
  - a lockstep mode in both servers (one pulse per control byte, virtual clock);
  - a runner that plays one scenario on both servers and diffs the transcripts.
- Part D runs the harness over the whole game, one sweep per area of play. It fixes each divergence test-first.

**Tech Stack:** Python 3.12, uv, pytest, ty. gcc 13 for the stock C build. Stock C reference: `.superpowers/ref/rom24b6/` (git-ignored; re-clone `MUDOmnibus/Rom24b6` if missing).

**Spec:** There is no new spec document. The behavioral authority is stock ROM 2.4b6 C, with the owner rulings listed under Global Constraints.
- Backlogs this plan carries out: `docs/superpowers/plans/2026-10-09-parity-wave-4-backlog.md` (items 1-41) and the owner items 1, 2 and 20 of `docs/superpowers/plans/2026-10-07-parity-wave-3-backlog.md`.
- Owner directive, 2026-10-12: "move forward with your recommendations ... keep going until you can reproduce the same EXPECTED behavior in the python app - if you need to run them side by side with a temp imp, etc. please do ... continue iterating until you have parity in python so we can just stop iterating in the C code."
- Earlier approved designs still hold: `docs/superpowers/specs/2026-10-07-wave2-new-systems-design.md` and `docs/superpowers/specs/2026-10-06-live-error-reporting-design.md`.

## Global Constraints

- **Stock C is the authority.** Every behavioral fix cites the stock file and function, or file:line, in a comment or in the commit message.
- **TDD.** Each fix has a pure-Python test that fails on the current code for the stated reason. A harness diff is how a bug is found. The unit test is what pins it. Prove RED in memory only: monkeypatch, or a `__code__` swap.
- **Hard rules (every subagent):**
  - Never use `git stash` in any form. A project hook now blocks it.
  - Never run checkout, reset, rebase, amend, `commit-tree` or `update-ref` in the main tree.
  - Never edit a tracked file temporarily (for a RED proof, use an in-memory revert or a detached scratch worktree that you remove afterward).
  - Never swap files on disk.
  - Pass `--no-cov` to every pytest call.
  - Work in your own scratchpad subdirectory.
  - Never touch the owner's dirty files: `bug.txt`, `mem.dmp`, `typo.txt`, `.coverage`, `src/data/players/s/Smoke164/*`.
  - Never edit or commit anything under `k8s/` or `argocd/`. Deploy files belong to the owner.
  - Never write into the real `src/data/players`.
  - Never dispatch subagents.
- **Full suite:**
  - Run `uv run pytest tests src/areas -q --no-cov -p no:cacheprovider` twice: in normal file order, and in reversed file order (build the file list, reverse it, and pass it explicitly).
  - From Task 1 on, `uv run pytest tests src/areas -q --no-cov -p no:cacheprovider -n 4` must also pass.
  - `uv run ty check src` must exit 0 with no new diagnostics.
- **Stock C build.**
  - The build lives in `.superpowers/stock_c/` (git-ignored). Never commit a binary, a build copy or stock area files.
  - Commit only the patches (`tools/stock_c/patches/*.patch`) and the scripts.
  - The harness never needs the C build for the normal suite. Tests that need it carry `@pytest.mark.stock_c` and skip when the build is missing.
- **Harness-only features** exist only when the environment turns them on: `ROM_HARNESS=1` for C, `PYROM_HARNESS=1` for the port. These are the `rngseed` and `rngstat` commands, lockstep mode and the virtual clock. With those variables unset, the command table and the game loop are exactly as before.
- **Port conventions are not divergences.** Do not "fix" these:
  - Affect types are spell-name strings.
  - master/leader/pet/on hold instance ids, and they are cleared on pfile load.
  - A worn item sits in `inventory` once, and counts as worn when a slot in `ch.equipped` holds its id.
  - A two-hander occupies main_hand only.
  - pfiles and areas are JSON.
  - `game_utils.c_div` stands in for C division.
  - `act()` makes a single pass, and `page_to_char` pages output.
  - Commands live in `src/packs/core/commands/do_*.py` and spells in `src/packs/core/spells/spell_*.py`.
  - A Pc joins `instance.characters` only at CON_READ_MOTD.
  - `boundary.guard` reports swallowed errors to Discord.
- **Owner-approved deliberate differences, kept from earlier waves:**
  - `play loud` is immortal-only.
  - `note forward` is omitted.
  - A recipient's `note remove` persists.
  - Bans are by IP only.
  - The authenticator (TOTP) step is a port feature.
  - Paged text keeps even pages (backlog item 27).
- **Owner rulings, 2026-10-12** ("move forward with your recommendations"). The base game is stock ROM 2.4b6. Where stock's own code plainly meant something else, the port does what was meant (the "expected behavior").
  - *Stock bugs the port fixes:*
    - `wake <victim>` wakes the victim (item 11).
    - An empty `auction` only toggles the channel (item 12).
    - `guild` tells the new member (item 13).
    - `prefix` confirms the new prefix (item 14).
    - A prompt's `%e` with no exit shows "none" (item 25).
    - `smote` resets its match count for each listener (item 15, changed in Task 2).
    - The `stroke` and `conspire` socials get corrected strings (item 19, changed in Task 2).
  - *Port extras, now off by default behind settings toggles:*
    - `SHOW_DAMAGE_NUMBERS` (item 1).
    - `DETAILED_INVALID_COMMANDS` (item 24).
    - `LOOK_CONTAINER_SHOWS_CONTENTS` (item 6).
    - `REMOVE_ALL` (item 10).
    - Each one defaults to False, which gives stock text. The owner can turn them back on for the live server.
  - *Port extras kept:*
    - The immortal tools `apickle`, `debug`, `freset`, `mfind`, `mload`, `mset`, `mstat`, `ofind`, `oload`, `omni` (with PLR_OMNI; item 7), `oset`, `ostat`, `reload`, `rstat`, `slookup`, `sset`, `tabledump` and `tableload`.
    - The mortal commands `scan` (stock ships do_scan but left it out of cmd_table), `term` and `authenticator`.
    - The connection greeting art.
    - The MOTD line "Now running in Python, ported from the original C code." (owner's order, 2026-12-17). Every other MOTD line is stock's.
  - *Area progs:* the demo progs on the stock Midgaard wizard (3000) are removed. The prog hooks stay as extension points, and they draw no random number while no prog is registered (item 4).
  - *Telnet GA:* sent as stock does it: after the prompt in process_output, only for COMM_TELNET_GA (item 26).
  - *Hosts are IP addresses:* the port shows a connection's host as the client's IP address and does no reverse DNS lookup (stock new_descriptor's blocking gethostbyaddr would stall the game loop), so sites, wiznet and users lines name the IP (ruled 2026-10-13, Task 11).
  - *Colour codes:* off by default (stock ROM 2.4b6 has none); `settings.COLOR_CODES` turns the port's codes back on, and if it is on, text a player types must never produce a line break or a cursor move (ruled 2026-10-13, Task 12).
  - *Port-only helps:* help entries the port adds for its own or stock immortal commands (for example DEBUG, SSET, OWHERE) are kept as port design; a help for a command that does not exist (DOAT) is removed (ruled 2026-10-13, Task 12).
  - *Environment numbers:* `sockets` shows each server's own OS socket descriptor numbers, and `memory`'s stock C allocator lines ("Strings" and "Perms") have no port counterpart; neither is compared, and neither are the byte sizes and free counts in `dump`'s mem.dmp. Every other `memory` count, and the mob.dmp and obj.dmp contents, must still match, except where another ruling makes the data differ (for example the port-only helps in the Helps count) (ruled 2026-10-13, Task 16).
  - *Ban safety extras:* `ban` refuses an address that matches the banning immortal's own connection and warns when several live connections share the address (port safety added in wave 2); kept as port design (ruled 2026-10-13, Task 16).
  - *Stock quirks kept as stock:* `recharge` compares the wand's spell number (value[3]) with the caster level, in both its threshold and its chance (magic.c 3984, 3998); `ventriloquate` with no argument prints "Someone makes  say ''." (magic.c 4389-4399). Also kept: `pick` works on an unlocked portal, obj_update's pit check is dead code, and a floor disc's contents say "spilling" when they are destroyed (found in Task 15); group_gain checks only the killer's worn gear for the anti-alignment zap, the area-attack and assist loops walk the global character list, and `flag` can set KILLER and THIEF but not clear them (found in Task 14). Players know these as they are; do not "fix" them (ruled 2026-10-13, Tasks 13, 14 and 15).
  - *Out-of-range sector:* stock reads `movement_loss[]` out of bounds for a room whose sector is outside the table (act_move.c 168-169; immort.are room 1221 and sewer.are room 7426 have sector -1), which is undefined behavior; the port treats a negative sector as SECT_INSIDE (move cost 1). A sector above the table keeps stock's defined UMIN clamp to the last entry (desert). Diff hunks on the sector -1 moves are STOCK-BUILD (ruled 2026-10-13, Task 15; narrowed after the Task 15 review).
  - *Ban matching:* `ban <site>` with no `*` bans that exact address, and `ban *<name>*` bans any address that contains <name>. Stock check_ban (ban.c 117-128) never matches a ban with no `*`, which makes an exact-IP ban useless on an IP-only port, and its `*<name>*` matches only an address that starts or ends with <name> or is part of <name>. A stock bug the port fixes; kept as port design (ruled 2026-10-13, Task 16).
  - *obj_update use-after-free not copied:* when a decaying object's first content is the next object in object_list, stock obj_update follows the freed object's next pointer into the free list (update.c 855-858, handler.c 1882-1886, recycle.c 290-291) and skips every older object's timer for that hour. That is undefined behavior; the port keeps walking the real list. Diff hunks it causes are STOCK-BUILD (ruled 2026-10-13, Task 14).
  - *First-player promotion:* on an empty players directory the first character created becomes an implementor (nanny.py, a port bootstrap convenience). Kept as port design; the harness turns it off with a marker file. Deploy hazard: the players volume must be mounted before the port opens (ruled 2026-10-12, Task 8; written here 2026-10-13).
  - *Line ends:* the port sends every line end as "\r\n" (miniboa); stock's occasional bare "\n" (for example act_wiz.c 1448-1499) is not copied (ruled 2026-10-12, Task 8 fix round 1).
  - *Sweep scenarios wait out lag:* after any command that sets a wait state, a scenario calls `s.wait_out(who)` (an empty line; stock answers it with a prompt once the wait ends: reference comm.c 1153-1154 turns an empty line into " ", and the wait check is game_loop_unix 753-757) before that player's next command, so no reply is filed under the wrong step and the wait length itself is compared (ruled 2026-10-12, Task 8 fix rounds 1-2).
  - *Saved data, repaired once on load* (Task 3):
    - trust 1 on a character above level 1 becomes 0 (item 23);
    - condition [48, 48, 48, 0] becomes [0, 48, 48, 48] (item 36);
    - `played == 0` with level > 1 becomes `level * 3 * 3600` (wave-3 item 20);
    - old pets get stock armor and lose a leaked ACT_CLERIC (item 35).
  - *Accepted as they are:*
    - the one-time max-hit gain from old enchanted objects (item 17);
    - aliases past the fifth are dropped (item 34);
    - `check_parse_name` applies to new names only (item 28);
    - the password-prompt input stopgap (item 33).
  - *Kept as port design:*
    - a broken holder invariant raises, so it reaches Discord (item 18);
    - no GOD_DIR file (item 20);
    - no 16 KB `add_buf` cap and no 32000-byte output close (items 22 and 31).
  - *Network:*
    - stock line ends, and spaces are kept (item 29), with a stripped-password fallback;
    - stock's input flood kick, with backpressure (item 30);
    - PROXY protocol v1 and v2, behind `PYROM_PROXY_PROTOCOL` (default off; wave-3 item 2).
- **Test harness:**
  - Use `tests/gameplay/helpers.py` (make_pc, spawn_mob, spawn_item, run, _room).
  - For login and network tests, drive the real nanny through `comm.process_input` and real `TelnetClient`s, as `tests/gameplay/test_new_character_login.py` does.
  - The `discord` fixture asserts `drain()==[]`.
  - The root conftest seeds the RNG per test and extracts new characters and items. Clean up explicitly anyway.
- **Commits.** Commit only the files you changed, with a clear subject and the stock citation. Reports go in the SDD workspace. Audit and diff reports go under `docs/superpowers/audits/`.

## Review Focus

1. **Live pfiles saved by master still load and play after Tasks 3 and 5.** The repairs must run once and be idempotent, lose no data, and fill index fields the same way at every load. Owner: Tasks 3 and 5. Each task round-trips a master-format pfile (written with master's save code, kept as a test fixture) through two loads and two saves, and asserts that every field is stable after the second save.
2. **Play still feels right with stock pacing.** Each player runs one line per pulse. Typed-ahead lines queue in order and none are dropped. Output and the prompt reach the client in the same pass. Thirty connections that each paste five lines all run within five pulses. Owner: Task 1, with a test of 30 TelnetClients through `game_pulse`.
3. **Odd ranges in the new RNG behave as in stock and never raise.** These are `number_range` with a reversed, negative or huge range, `dice(0, n)` and `dice(n, 0)`, `number_bits(0)`, and `number_fuzzy(0)`. Owner: Task 7, with a parametrized test against the libc oracle.
4. **Messy network input.** The inputs are:
   - CR only, LF only, CRLF and LFCR;
   - an IAC sequence in the middle of a line;
   - a 5 KB paste;
   - a single 2 KB line;
   - bytes outside ASCII;
   - a PROXY header when the setting is off, on, or malformed.

   None of these may crash, and each gives stock's result or the documented PROXY result. Owner: Task 4, one test per input.
5. **The harness fails loudly and cleanly.** A C or port server that crashes, hangs or never prompts mid-scenario must give a report that names the step and the server. The runner must never hang: every read and step has a timeout. The runner removes its temp dirs. It never touches the real players dir. Owner: Task 8, with tests that kill a server mid-scenario and stall the lockstep socket.

---

## Part A: final re-review residuals

### Task 1: Stock game-loop pass, and the test-infrastructure residuals (backlog items 37-41)

**Files:**
- Modify: `src/rom24/comm.py` (`process_input`, `game_loop`, new `game_pulse`)
- Modify: `src/rom24/update.py` (`update_handler` split into `pulse_once` and the time-driven wrapper; the descriptor countdown moves out)
- Modify: `conftest.py` (`BootWorldChangedWarning` import, `_seed_rng` salt)
- Modify: `tests/gameplay/helpers.py` (`BootWorldChangedWarning` class)
- Test: `tests/gameplay/test_audit_interp.py` (the lag test), `tests/gameplay/test_wave3_final_fixes.py` (omni), new `tests/gameplay/test_game_pulse.py`

**Interfaces:**
- Produces:
  - `comm.game_pulse() -> None`: one stock game-loop pass. It runs the input pass, then `update.pulse_once()`, then the output pass. The output pass flushes every descriptor's pending output to its socket, the same thing miniboa's poll does now.
  - `update.pulse_once() -> None`: the per-pulse body of today's `update_handler` loop, without the descriptor countdown.
  - `update.update_handler()`: keeps its time-driven behavior for existing tests. It calls `pulse_once()` once per due pulse.
  - Task 7 and Task 8 call `comm.game_pulse()` from lockstep mode.

Stock reference: comm.c `game_loop_unix` 659-850. One pass does the following, in order:
- `select` poll and new connections;
- for each descriptor: `fcommand = FALSE`; read input, resetting `timer` if bytes arrived; `--daze` if > 0; then `if wait > 0 { --wait; continue; }`; `read_from_buffer`; and if a line is ready, `stop_idling`, then the pager or the nanny or interpret;
- `update_handler()`;
- the output pass;
- sleep to the next quarter second.

- [ ] **Step 1: Write the failing tests** in `tests/gameplay/test_game_pulse.py`:
  - `test_lag_holds_for_wait_pulses_then_runs_the_next_pulse`:
    - Connect a real TelnetClient player, then put three lines in the queue: "bash cityguard" with `number_percent` forced to 1 so bash lands, then "kick", then "say done".
    - Call `comm.game_pulse()` repeatedly, one pass per pulse, as the real loop does.
    - Assert bash runs in pass 0 and kick in pass `skill_table["bash"].beats + 1` (25).
    - Assert say runs in pass 25 + `skill_table["kick"].beats` + 1 (38).
    - This also fixes item 38: the roll is forced with `monkeypatch.setattr(game_utils, "number_percent"...)`, or the module attribute that do_bash reads. Forcing the roll removes the luck.
  - `test_one_line_per_player_per_pulse`: two queued lines from one player run in two different passes.
  - `test_thirty_players_each_typing_five_lines_finish_in_five_pulses` (Review Focus 2). Use 30 TelnetClients and 5 lines each of `say n`. After 5 passes, every player has seen all 5 of its own lines echoed, in order.
  - `test_output_reaches_the_socket_in_the_same_pass`: after one `game_pulse()`, the TelnetClient's send buffer is empty and the bytes went to the socket stand-in. Use the existing TelnetClient test double from test_new_character_login.py.
  - `test_daze_counts_down_in_the_input_pass` (stock comm.c 748-749).
- [ ] **Step 2: Run them and see them fail.** `uv run pytest tests/gameplay/test_game_pulse.py -q --no-cov`. Expected: `AttributeError: module 'rom24.comm' has no attribute 'game_pulse'`.
- [ ] **Step 3: Implement.**
  - Split `update_handler` into `pulse_once()` (the body) and the wrapper.
  - Move the descriptor daze/wait countdown into `process_input`, before the hold check:

    ```python
    if d.character is not None and hasattr(d.character, "daze"):
        if d.character.daze > 0:
            d.character.daze -= 1
        if d.character.wait > 0:
            d.character.wait -= 1
            continue
    ```

    It must come after the timer reset and before `_process_descriptor`, which reads one line, as stock does.
  - `game_pulse()` = `process_input()`, then `update.pulse_once()` under its boundary guards, then the output flush.
  - `game_loop`:

    ```python
    tick_clock()
    server.poll()
    if update.get_precise_time() >= update.previous_pulse + merc.MILLISECONDS_PER_PULSE:
        update.previous_pulse += merc.MILLISECONDS_PER_PULSE
        game_pulse()
    ```

    Keep the `previous_pulse == -1` start-up rule. `process_input` no longer runs on every poll.
  - Update the existing tests that relied on the countdown inside `update_handler` (test_audit_interp.py around line 1299, test_wave3_small.py, test_music.py). Each one should call `game_pulse()`, or count down in the way that its stock scenario needs.
- [ ] **Step 4: Item 39.**
  - Move `class BootWorldChangedWarning(UserWarning)` to `tests/gameplay/helpers.py`, and import it into the root `conftest.py`.
  - Test: `uv run pytest --no-cov -n 2 tests/gameplay/test_smoke_all_commands.py tests/gameplay/test_shop.py` exits 0 and still shows the warning.
- [ ] **Step 5: Item 40.** Add three tests to `tests/gameplay/test_wave3_final_fixes.py`:
  - a switched mob with PLR_OMNI runs `list` at a shopkeeper and sees the vnum or instance id do_list.py:84 adds;
  - `look` in a room with a resting mob shows the omni vnum (handler_ch.py:370);
  - `exits` with an exit to nowhere shows " #dir#" (do_exits.py:31).

  For each test, revert its site in memory and confirm the test fails.
- [ ] **Step 6: Item 41.**
  - `_seed_rng` reads `os.environ.get("PYROM_TEST_SEED_SALT", "")` and hashes `salt + nodeid`.
  - Run the suite once with salts `a`, `b`, `c` and `d`.
  - Fix any test that fails under a salt by pinning the rolls it needs. `test_update_handler_survives_200_pulses_in_a_busy_room` is known to fail under one salt.
  - List each fixed test in the report.
- [ ] **Step 7: Full suite** in normal, reversed and `-n 4` order, plus ty. Update backlog items 32 and 37-41 in the wave-4 backlog to "Fixed in wave 4 Task 1 (commit …)". Commit.

---

## Part B: owner decisions

### Task 2: Stock text by default, port extras behind toggles, stock bugs fixed (items 1, 4, 6, 10, 15, 19, 24)

**Files:**
- Modify: `src/rom24/settings.py`, `src/packs/core/commands/do_look.py`, `src/packs/core/commands/do_remove.py`, `src/packs/core/commands/do_smote.py`, `src/areas/_global/socials.json`, `src/areas/midgaard/progs.py` (and its tests under `src/areas/midgaard/tests`), `src/rom24/prog_triggers.py`
- Test: new `tests/gameplay/test_wave4_owner_rulings.py`; update the tests that pin the old defaults.

- [ ] **Step 1: Write the failing tests:**
  - `test_damage_lines_have_no_number_by_default`: a hit message ends "the cityguard." with no " (N)" (fight.c dam_message 1967-2079).
  - `test_unknown_command_says_huh_by_default`: "xyzzy" gives "Huh?\n" (interp.c 457).
  - `test_bare_look_at_a_container_shows_its_description_by_default`: "look corpse" shows the corpse's long description and does not list its contents (act_info.c 1111-1198). With `LOOK_CONTAINER_SHOWS_CONTENTS = True` (monkeypatched), it lists the contents.
  - `test_remove_all_is_not_a_keyword_by_default`: "remove all" gives "You do not have that item." (act_obj.c 1713-1734). With `REMOVE_ALL = True`, everything comes off.
  - `test_smote_resets_matches_for_each_listener`: Amy runs "smote Amy hugs Cy and Bob", with Bob placed before Cy in the room list (the setup of the existing `test_smote_keeps_the_match_count_from_one_listener_to_the_next`). Assert Bob sees "Amy hugs Cy and you" and Cy sees "Amy hugs you and Bob". In stock, Cy sees the text as typed.
  - `test_stroke_and_conspire_have_corrected_strings`:
    - stroke: others_auto is "".
    - conspire: char_not_found is "", char_auto is "Even you conspire against yourself.", others_auto is "$n is paranoid enough to distrust even $mself.".
  - `test_midgaard_wizard_has_no_demo_progs`: walking into 3000's room and saying "hello" there show no prog line; and `prog_triggers` holds no handler for mob 3000.
  - `test_fire_random_draws_nothing_without_progs`: count `game_utils` RNG calls across `update.npc_update()` with the prog registry empty. Assert the count is the same as with `fire_random` patched to a no-op.
- [ ] **Step 2: Run them and see them fail** for the stated reasons.
- [ ] **Step 3: Implement:**
  - In settings: `SHOW_DAMAGE_NUMBERS = False`, `DETAILED_INVALID_COMMANDS = False`, and new `LOOK_CONTAINER_SHOWS_CONTENTS = False` and `REMOVE_ALL = False`, each with a one-line comment naming the backlog item.
  - Gate do_look's `citem` block and do_remove's `all` branch on their settings.
  - Reset `matches = 0` at the top of do_smote's per-listener loop.
  - Fix the four socials.json fields.
  - Delete the wizard's progs from `src/areas/midgaard/progs.py`. Keep the file if the area loader needs it. Delete or move the tests that pinned them. If the prog-system tests need a sample prog, register one inside the test.
  - Make `fire_random` return before any draw when no handler is registered for that vnum.
- [ ] **Step 4: Update the old tests** that pinned the old defaults:
  - `tests/gameplay/test_corpse_and_look.py`: monkeypatch the toggle on.
  - Damage-number tests: toggle on.
  - The DETAILED_INVALID_COMMANDS tests.
  - The smote quirk test: invert it to the per-listener reset.
  - The social-strings test.
- [ ] **Step 5: Full suite** (three orders) and ty.
  - Mark backlog items 1, 4, 6, 10, 15, 19 and 24 "Ruled 2026-10-12, done in wave 4 Task 2 (commit …)".
  - Mark the items that need no code with their ruling from Global Constraints:
    - kept as port design: 7, 11, 12, 13, 14, 18, 20, 22, 25, 27 and 31;
    - accepted: 17, 28, 33 and 34.
  - In the wave-3 backlog, mark item 1 (port-only commands) "Ruled 2026-10-12: kept". Mark item 21 (PYROM_ENV) "Owner applies by hand; k8s edits are blocked for agents".
  - Commit.

### Task 3: One-time pfile repairs on load (items 23, 35, 36; wave-3 item 20)

**Files:**
- Modify: `src/rom24/handler_pc.py` (the load path, near `list_order` at :171 and the save at :1186), `src/rom24/pet_persist.py`
- Test: new `tests/gameplay/test_wave4_pfile_repairs.py`, plus a fixture pfile under `tests/gameplay/fixtures/master_pfile/` written with master 6df7696's save code (Review Focus 1)

**Interfaces:**
- Produces: the pfile key `"repairs": ["wave4"]`. It is written on every save and read on load. A pfile without "wave4" in it gets the repairs once.

- [ ] **Step 1: Write the failing tests**, one per repair. Each test also checks that a second load changes nothing.
  - `test_trust_1_above_level_1_becomes_0`: a level-10 trust-1 pfile loads with trust 0, and `get_trust` returns 10. A level-1 trust-1 pfile keeps trust 1.
  - `test_old_condition_order_is_repaired`: [48, 48, 48, 0] loads as [0, 48, 48, 48]. Any other list loads as written.
  - `test_played_zero_gets_three_hours_per_level`: level 25 with played 0 loads with played 270000, and xp_compute's time_per_level is 12. Level 1 with played 0 stays 0.
  - `test_old_pet_gets_stock_armor_and_loses_leaked_act_cleric`:
    - A pet whose saved AC equals `c_div(index_ac, 10)` in all four slots, and whose saved act has ACT_CLERIC while the index lacks it: the pet loads with the index AC and without ACT_CLERIC.
    - A pet whose AC differs from that, for example because of an armor spell, keeps its AC.
  - `test_master_pfile_round_trips_twice_stably` (Review Focus 1): load the fixture, save it, load it, save it again, and compare the two saved JSON files. They must be equal apart from timestamps.
- [ ] **Step 2: Run them and see them fail.**
- [ ] **Step 3: Implement** the repairs in the Pc load path, after the existing `list_order` handling. Then add `"wave4"` to `repairs`, and write `repairs` on save. Log each repair once at info, with the character's name.
- [ ] **Step 4: Full suite** (three orders) and ty. Mark backlog items 23, 35 and 36 and wave-3 item 20 done. Commit.

### Task 4: Network input parity, telnet GA and the PROXY protocol (items 26, 29, 30; wave-3 item 2)

**Files:**
- Modify: `src/rom24/miniboa/telnet.py`, `src/rom24/miniboa/asyncio.py` (accept path), `src/rom24/comm.py` (`process_output`, `bust_a_prompt`), `src/rom24/nanny.py` (password check fallback), `src/rom24/settings.py` (`PROXY_PROTOCOL = os.environ.get("PYROM_PROXY_PROTOCOL", "") in ("1", "true", "yes")`)
- Test: new `tests/gameplay/test_wave4_network.py`

Stock reference:
- comm.c `read_from_descriptor` 1010-1060 (1024-byte inbuf; "input overflow!" and "\n\r*** PUT A LID ON IT!!! ***\n\r" when it is full);
- `read_from_buffer` 1105-1213 (a line ends at "\n" or "\r"; then every following "\n" and "\r" is skipped; spaces are kept);
- `process_output` 1229-1290 (`if (IS_SET(ch->comm, COMM_TELNET_GA)) write_to_buffer(d, go_ahead_str, 0);` after the prompt).

- [ ] **Step 1: Write the failing tests** (Review Focus 4). Each one goes through a real TelnetClient and `comm.process_input` or `comm.game_pulse`:
  - `test_cr_only_ends_a_line`
  - `test_lf_cr_and_crlf_each_end_one_line`
  - `test_two_line_ends_in_a_row_are_one_line_end`
  - `test_trailing_spaces_are_kept`: "say hi   " gives "You say 'hi   '".
  - `test_password_with_trailing_space_typed_still_logs_in`: the hash was made from the stripped password. Typing it with a trailing space still logs in, through the fallback.
  - `test_iac_in_the_middle_of_a_line_is_removed`
  - `test_a_5kb_paste_runs_every_line_without_a_kick`: backpressure (stock reads only what fits).
  - `test_a_single_2kb_line_kicks_with_put_a_lid_on_it`
  - `test_bytes_outside_ascii_are_dropped`: stock read_from_buffer `isascii && isprint`.
  - `test_ga_only_with_comm_telnet_ga`: no IAC GA by default. With `comm telnet_ga` set (via `flag char`), IAC GA follows the prompt. The prompt is sent from process_output.
  - `test_proxy_v1_header_sets_the_client_address`
  - `test_proxy_v2_header_sets_the_client_address`
  - `test_proxy_header_with_the_setting_off_is_a_normal_line`
  - `test_malformed_proxy_header_with_the_setting_on_closes_the_connection`
- [ ] **Step 2: Run them and see them fail.**
- [ ] **Step 3: Implement:**
  - In telnet.py, line ends and space handling follow stock. The ASCII filter stays in `comm.read_from_buffer`, which Task 18 of wave 3 ported.
  - A per-client input cap holds at most 1014 unread bytes. When the cap is full, stop reading the socket (backpressure). A single partial line that reaches 1014 bytes gets the stock kick.
  - GA moves from `bust_a_prompt` to `process_output`, behind COMM_TELNET_GA.
  - PROXY v1 is the text header "PROXY TCP4 a b p q\r\n". PROXY v2 is the binary signature `\r\n\r\n\x00\r\nQUIT\n`. Both are parsed at accept, before the greeting, only when `settings.PROXY_PROTOCOL` is on.
  - In nanny, the password check tries the typed line first, then the line with its spaces stripped.
- [ ] **Step 4: Full suite** (three orders) and ty. Mark items 26, 29 and 30 and wave-3 item 2 done. Add a DEPLOYMENT.md paragraph: turn on PROXY at the route first, then set `PYROM_PROXY_PROTOCOL=1`. Do not edit k8s/. Commit.

### Task 5: Item data parity (items 5 and 21)

**Files:**
- Modify: `src/rom24/handler_item.py` (`value` access for weapons; `save` and `_read_from_pfile`), `src/rom24/object_creator.py` if create_object defaults live there
- Test: new `tests/gameplay/test_wave4_item_data.py`, plus the master pfile fixture from Task 3

- [ ] **Step 1: Write the failing tests:**
  - `test_weapon_value_4_follows_item_flags`: set `item.flags.flaming = True` directly (no affect), then read `item.value[4]`. It has WEAPON_FLAMING's bit, and a pfile round trip keeps one answer.
  - `test_fields_matching_the_index_are_not_saved` (save.c fwrite_obj 433-467): a carried longsword's saved JSON has no name, short_descr, description, extra_flags, wear_flags, item_type, weight, level or value keys while they match the index. A renamed one keeps "name".
  - `test_missing_fields_are_filled_from_the_index_at_load` (save.c fread_obj 1375): change the index's short_descr after the save; the reloaded object shows the new one. A LIGHT's value[2] of 999 comes back as -1, as create_object makes it.
  - `test_an_object_saved_with_every_field_keeps_its_values`: the master fixture loads unchanged (Review Focus 1).
- [ ] **Step 2: Run them and see them fail.**
- [ ] **Step 3: Implement:**
  - Make `value[4]` for a WEAPON a view computed from `item.flags`. Keep `value` a list-like for every other index and item type.
  - Write each stock-optional field only when it differs from the index. At load, fill a missing field from `create_object`'s value for that index.
- [ ] **Step 4: Full suite** (three orders) and ty. Mark items 5 and 21 done. Commit.

---

## Part C: the differential harness

### Task 6: Stock C build kit with harness patches

**Files:**
- Create: `tools/stock_c/build.py`, `tools/stock_c/run.py`, `tools/stock_c/patches/0001-modern-gcc.patch`, `tools/stock_c/patches/0002-harness.patch`, `tools/stock_c/README.md`
- Test: `tests/tools/test_stock_c.py` (marked `stock_c`)
- Modify: `pyproject.toml` (register the `stock_c` marker)

**Interfaces:**
- Produces:
  - `uv run python tools/stock_c/build.py`: copies `.superpowers/ref/rom24b6/{src,area,player,gods,log,doc}` to `.superpowers/stock_c/`, applies the patches in order, and runs `make`. It prints the binary path. Running it twice is safe: each run makes a fresh copy.
  - `tools/stock_c/run.py`: provides `start(port, workdir, seed, epoch, lockstep_port) -> subprocess.Popen`. It copies `area/` into `workdir` and makes `workdir/player`. Then it runs `../src/rom <port>` with cwd `workdir/area` and env `ROM_HARNESS=1 ROM_SEED=<seed> ROM_EPOCH=<epoch> ROM_LOCKSTEP_PORT=<lockstep_port>`.
  - Lockstep protocol (C and port alike):
    - The server listens on 127.0.0.1:`lockstep_port` and accepts one controller before its first pass.
    - Each byte the controller sends runs exactly one game-loop pass (poll, input, update_handler, output).
    - After the output pass, the server writes one byte back.
    - Virtual clock: `current_time = ROM_EPOCH + passes / PULSE_PER_SECOND`.
  - Harness commands (level 60, LOG_NORMAL — ruled in Task 6 fix round 1 so the unmatched-word path still logs as stock does; see tools/stock_c/README.md — at the END of cmd_table so no abbreviation changes):
    - `rngseed <n>`: `srandom(n)`, and sets the call counter to 0.
    - `rngstat`: prints `RNG calls: <count>\n\r`, where count is the number of `number_mm()` calls since the last seed.
  - `ROM_SEED`, when set, replaces `init_mm`'s `srandom(time(NULL)^getpid())` with `srandom(atoi(ROM_SEED))`.

Patch 0001 holds the minimum the controller already proved boots on gcc 13:
- In `tables.h`, move the `/* game tables */` and `/* flag tables */` extern declarations below the struct definitions.
- In `comm.c`, comment out the `#if defined(linux)` libc prototypes at lines 174-180 (`close`, `gettimeofday`, `read`, `select`, `socket`, `write`).
- In the `Makefile`: `C_FLAGS = -fcommon -w $(PROF) $(NOCRYPT)`, `L_FLAGS = $(PROF) -fcommon`, and link with `-lcrypt`.

Patch 0002 adds only what the Interfaces block names. Every change sits inside `if (getenv("ROM_HARNESS"))` or a guard on the lockstep fd. The counter is a static `long rng_calls` that `number_mm` increments.

- [ ] **Step 1: Write the `stock_c`-marked tests:**
  - `test_build_produces_a_binary`
  - `test_boots_and_greets`: connect and read "By what name do you wish to be known?".
  - `test_lockstep_runs_one_pass_per_byte`: send 4 bytes and get 4 acks. Without bytes, a connected player's line never runs.
  - `test_same_seed_same_rng_count_after_boot`: two boots with seed 7, then an imp runs `rngstat` at once. Both counts are equal and above 0.
  - `test_imp_can_be_made_from_a_new_character`:
    - Create "Harnessimp" through the nanny.
    - `save`, `quit`.
    - Set `Levl 60` in `workdir/player/Harnessimp`.
    - Log back in. `wizhelp` lists `rngseed`.
  - `test_a_64bit_sanity_session`: a level-5 mortal can `look`, `kill` a Midgaard mob through 20 lockstep passes, `flee`, `recall`, `save` and `quit` without the C server dying.
- [ ] **Step 2: Run them and see them fail** (no build kit yet).
- [ ] **Step 3: Write the patches and the scripts.** Make the patches with `diff -ruN` between a pristine copy and an edited copy, both in your scratchpad. Never edit the ref tree.
- [ ] **Step 4: Run the `stock_c` tests until they pass.** If the C server crashes on 64-bit in normal play, add a third patch (`0003-64bit.patch`) that fixes only that crash. Cite the stock line, and record it in README.md as a stock-build fix, not a behavior change.
- [ ] **Step 5: Run the full suite.** The `stock_c` tests skip when the build is missing. Commit.

### Task 7: The stock RNG and lockstep mode in the port

**Files:**
- Create: `src/rom24/stock_rng.py`
- Modify: `src/rom24/game_utils.py` (number_range, dice, number_fuzzy; new number_mm, number_bits, number_percent, number_door), every direct `random.getrandbits` / `random.randint` call in `src/rom24/{handler_pc,update,environment,fight,special}.py` and `handler_room.number_door`, `src/rom24/db.py` (init at boot), `conftest.py` (`_seed_rng` seeds the stock generator), `src/rom24/comm.py` (`game_loop` lockstep branch; virtual `tick_clock`), new `src/packs/core/commands/do_rngseed.py` and `do_rngstat.py`, registered only when `PYROM_HARNESS=1`
- Test: new `tests/gameplay/test_stock_rng.py`, `tests/gameplay/test_lockstep.py`

**Interfaces:**
- Consumes: `comm.game_pulse()` from Task 1.
- Produces:
  - `stock_rng.srandom(seed: int) -> None`
  - `stock_rng.random() -> int` (glibc TYPE_3, bit-exact)
  - `stock_rng.calls: int`
  - `game_utils.number_mm() -> int` (`random() >> 6`; counts the call)
  - `game_utils.number_bits(width)`, `number_percent()`, `number_door()`
  - Task 8 relies on the lockstep protocol and on `rngseed` / `rngstat` matching Task 6's text exactly.

`src/rom24/stock_rng.py`:

```python
"""glibc random()/srandom() (TYPE_3, the default 128-byte state), bit-exact.

Stock ROM 2.4b6 db.c number_mm() returns random() >> 6 (OLD_RAND is not
defined), and init_mm() seeds with srandom(time(NULL) ^ getpid()). The port
draws every game roll from this generator, so a port and a stock server
seeded alike make the same rolls for the same calls.
"""

_DEG = 31
_SEP = 3

_state = [0] * _DEG
_f = _SEP
_r = 0
calls = 0


def _int32(x):
    x &= 0xFFFFFFFF
    return x - 0x100000000 if x & 0x80000000 else x


def srandom(seed):
    global _f, _r
    seed &= 0xFFFFFFFF
    if seed == 0:
        seed = 1
    word = _int32(seed)
    _state[0] = word
    for i in range(1, _DEG):
        # glibc: hi = word / 127773; lo = word % 127773 (C truncating)
        hi = int(word / 127773)
        lo = word - hi * 127773
        word = 16807 * lo - 2836 * hi
        if word < 0:
            word += 2147483647
        _state[i] = _int32(word)
    _f, _r = _SEP, 0
    for _ in range(_DEG * 10):
        _next()


def _next():
    global _f, _r
    val = (_state[_f] + _state[_r]) & 0xFFFFFFFF
    _state[_f] = _int32(val)
    _f = (_f + 1) % _DEG
    _r = (_r + 1) % _DEG
    return val >> 1


def random():
    return _next()


srandom(1)
```

The test oracle is the real libc. Any mismatch is a bug in `stock_rng.py`, not in the test:

```python
import ctypes
import pytest
from rom24 import stock_rng

libc = ctypes.CDLL("libc.so.6")
libc.random.restype = ctypes.c_long

@pytest.mark.parametrize("seed", [0, 1, 7, 1234, 2**31 - 1, 2**31, 2**32 - 1, 0xDEADBEEF])
def test_matches_glibc(seed):
    libc.srandom(ctypes.c_uint(seed))
    stock_rng.srandom(seed)
    assert [stock_rng.random() for _ in range(2000)] == [libc.random() for _ in range(2000)]
```

The stock helpers in `game_utils`, copied from db.c 2930-3110:

```python
def number_mm():
    stock_rng.calls += 1
    return stock_rng.random() >> 6

def number_range(a, b):
    if a == 0 and b == 0:
        return 0
    to = b - a + 1
    if to <= 1:
        return a
    power = 2
    while power < to:
        power <<= 1
    while True:
        number = number_mm() & (power - 1)
        if number < to:
            return a + number

def number_percent():
    while True:
        percent = number_mm() & 127
        if percent <= 99:
            return 1 + percent

def number_door():
    while True:
        door = number_mm() & 7
        if door <= 5:
            return door

def number_bits(width):
    return number_mm() & ((1 << width) - 1)

def number_fuzzy(number):
    bits = number_bits(2)
    if bits == 0:
        number -= 1
    elif bits == 3:
        number += 1
    return max(1, number)
```

`dice` keeps its stock shape and calls `number_range`.

- [ ] **Step 1: Write the failing tests:**
  - `test_matches_glibc` (above).
  - `test_helpers_match_a_c_oracle`: compile a ten-line C file in your scratchpad with gcc that links db.c's five helper bodies, copied verbatim. Run it for seeds 1, 7 and 99 and compare 500 calls of each helper: number_range(-5, 5), number_range(1, 100), number_range(10, 3), number_percent, number_door, number_bits(0..6), number_fuzzy(0..3), and dice(3, 6), dice(0, 6), dice(3, 0), dice(3, 1). Mark it `stock_c`-independent: it needs gcc only, and skips without it (Review Focus 3).
  - `test_no_direct_random_module_draws_in_game_code`: an AST scan of `src/rom24` and `src/packs`. It finds no call to `random.randint`, `random.getrandbits`, `random.choice` or `random.random` outside `auth.py` (TOTP secrets use SystemRandom) and `comm.py`'s greeting choice (port design).
  - `test_boot_seeds_from_time_xor_pid_or_env`: with `PYROM_RNG_SEED=7`, the boot seeds 7. Without it, `int(time.time()) ^ os.getpid()`.
  - `tests/gameplay/test_lockstep.py`:
    - `test_one_pass_per_control_byte`
    - `test_virtual_clock_advances_a_second_per_four_passes`
    - `test_rngseed_and_rngstat_exist_only_with_the_harness_env`
- [ ] **Step 2: Run them and see them fail.**
- [ ] **Step 3: Implement:**
  - Write `stock_rng.py` and the `game_utils` helpers.
  - Replace each direct `random.getrandbits(n)` with `game_utils.number_bits(n)`, and check each site's stock call. For example, update.py:345 is stock `number_bits(5)`, and fight.py:1199 is `number_bits(4)`.
  - Replace `handler_room.number_door` with `game_utils.number_door`.
  - Seed at boot in `db.boot_db`, where stock calls init_mm.
  - conftest: `_seed_rng` calls `stock_rng.srandom(<the same 64-bit digest> & 0xFFFFFFFF)`, and keeps seeding `random` for anything else. The boot fixture seeds 1234.
  - Lockstep in `game_loop`:
    - When `PYROM_HARNESS=1` and `PYROM_LOCKSTEP_PORT` is set, accept one controller.
    - For each byte: `tick_clock()` uses the virtual clock, then `server.poll()` (accept and read), then `game_pulse()`, then flush, then ack.
    - `PYROM_EPOCH` sets the virtual epoch.
  - Register `rngseed` and `rngstat` only under `PYROM_HARNESS=1`, at level 60, after every stock command.
- [ ] **Step 4: Full suite** (three orders). Many tests that pinned rolls by seed may now fail, because the stream changed. Fix each one by pinning the roll it needs (monkeypatch the helper), never by trying seeds until it passes. List them in the report.
- [ ] **Step 5: Run ty, then commit.**

### Task 8: The differential runner

**Files:**
- Create: `tools/difftest/__init__.py`, `tools/difftest/__main__.py` (CLI), `servers.py`, `client.py`, `scenario.py`, `normalize.py`, `report.py`, `allowlist.py`, `scenarios/smoke.py`
- Test: `tests/tools/test_difftest.py` (unit tests for normalize, report and scenario parsing, with no servers), plus `stock_c`-marked end-to-end tests

**Interfaces:**
- Consumes: Task 6 `tools/stock_c/run.start`; Task 7 port lockstep (`PYROM_HARNESS=1 PYROM_LOCKSTEP_PORT PYROM_RNG_SEED PYROM_EPOCH PYROM_PORT` plus temp `PYROM_PLAYER_DIR`, `PYROM_SYSTEM_DIR` and `PYROM_WORLD_DIR`).
- Produces:
  - `uv run python -m tools.difftest run <scenario> [--seed N] [--report PATH]`: exit code 0 when every diff is allowlisted, 1 when any is not, and 2 on a harness failure.
  - Scenario API (a scenario is a Python module with `def steps(s): ...`):
    - `s.login(name, password, answers)`: drives the nanny on both servers and handles creation prompts by regex → answer.
    - `s.make_imp(name)`: the Task 6 method on C. On the port, it sets `"level": 60` in the JSON.
    - `s.cmd(who, line)`: sends a line, then steps until both servers have sent the sentinel prompt. The prompt is set with `prompt <<%h>>` on login, so its text is stable across servers. Steps cap at 200.
    - `s.step(n)`, `s.seed(n)` (sends `rngseed n` as the imp on both), `s.rngcheck()` (runs `rngstat` on both and records a diff if the counts differ).
  - The report is markdown. For each step it shows the command, both outputs side by side when they differ, and the RNG counts. The first RNG divergence is marked "DRIFT START".
  - `allowlist.py`: a list of `Allow(scenario_glob, port_lines, stock_lines, reason, kind="*")`. Each side is a LIST of line regexes, one per hunk line, each matched with `re.fullmatch` (no DOTALL); `reason` must quote a Global Constraints ruling of at least 20 characters (as changed in Task 8 fix rounds 1-2; see tools/difftest/allowlist.py).
- Normalization:
  - strip IAC sequences and ANSI escapes;
  - turn "\n\r" and "\r\n" into "\n";
  - strip the greeting block up to "By what name";
  - strip trailing spaces on each line only where stock and port both send a final space. Otherwise keep them: they can be real differences.

- [ ] **Step 1: Write the unit tests** for normalize, the allowlist matcher and report rendering. Then write the `stock_c` end-to-end tests:
  - `scenarios/smoke.py` (log in a mortal and an imp; `look`, `score`, `inventory`, `rngcheck`) runs to the end, and the report exists.
  - Review Focus 5: kill the C server mid-scenario, and the runner exits 2 naming the step and "stock". Stall the port's lockstep socket, and the runner exits 2 within its timeout naming "port". Temp dirs are removed in both cases.
- [ ] **Step 2: Run them and see them fail.**
- [ ] **Step 3: Implement.**
- [ ] **Step 4: Run `scenarios/smoke.py`.**
  - Triage its diffs with the Diff Protocol below. Fix only harness bugs here. Port bugs it shows go to the sweep that owns them (the brief names the owner), unless a bug blocks the harness, such as a login crash.
  - Commit the smoke report as `docs/superpowers/audits/2026-10-12-diff-smoke.md`.
- [ ] **Step 5: Run the full suite and commit.**

---

## Part D: differential sweeps

### Diff Protocol (Tasks 9-17 each follow it exactly)

1. **Scenario.** Write `tools/difftest/scenarios/<name>.py`. Start every scenario with `s.seed(<fixed n>)` after login. Reseed at each independent section, so one drift does not hide every later difference.
2. **Run** `uv run python -m tools.difftest run <name> --report docs/superpowers/audits/2026-10-12-diff-<name>.md`.
3. **Triage every diff hunk and every DRIFT START.** Take the first drift first; later diffs often follow from it. Classify each one:
   - `DIVERGENCE`: the port is wrong. Fix it test-first (step 4). Cite the stock file:line.
   - `PORT-DESIGN`: a Global Constraints ruling covers it. Add an `Allow` that quotes that ruling.
   - `STOCK-BUILD`: a harness patch or a 64-bit C fault caused it. Document it in `tools/stock_c/README.md`.
   - `DEFERRED`: the fix is a missing system of more than about 150 lines. Add it to `docs/superpowers/plans/2026-10-12-parity-wave-5-backlog.md` with a size estimate, and add an `Allow` that names the backlog item.

   Write one row per hunk in the report's triage table. Write no templated reasons.
4. **Fix.** Each DIVERGENCE gets a pure-Python test in `tests/gameplay/test_diff_<name>.py` that fails on the old port code. Then fix the code against stock.
5. **Re-run until the report has no untriaged hunk and no unexplained drift.** Commit the final report.
6. **Verify.** Run the full suite (three orders) and ty. Commit fixes in small groups.
7. **Prove the branches you claim** (added 2026-10-13 after the Task 16 review). For every branch your report says the sweep covered, find that branch's own output text in the transcript, not an early-return message ("They aren't playing.", "You can't find them.", "Target not found.", and so on). Then, with a wrapper port process, plant one divergence in at least three of the claimed branches and show the sweep reports each one. List the planted branches in the report.

A stock behavior that the port lacks entirely, and that is under about 150 lines, is a DIVERGENCE. Implement it.

### Task 9: Boot alignment and the world census
- The RNG count right after boot must match (`rngcheck` first thing). A mismatch means boot-time resets draw differently: find it, in the order of area loading, reset_area, create_mobile and create_object.
- Then the imp visits every room vnum in stock area order: `goto <vnum>`, `look`, `exits`, `rstat`. Reseed before each area. The census covers every reset mob and object, every door state, and every description.
- Then, for every mob and object index: `rngseed`, then `mload` / `oload`, then `mstat` / `ostat`, then `purge`. Doing these in a scratch room catches create_mobile and create_object differences, one index at a time.

### Task 10: Idle lockstep, the update loops
- One imp sits in a quiet room. Step 4,000 passes, which is about 16 game hours, with `rngcheck` every 4 passes.
- The first DRIFT START points to one pulse. Find which update drew differently. The candidates are mobile_update, aggr_update, char_update, obj_update, weather_update, area_update and song_update, plus the order in which each one walks the character and object lists.
- After the drift is fixed, the census from Task 9 (a `look` in each room that still has a mob) must match after the 4,000 passes.

### Task 11: Login, character creation and the mortal information commands
- Create a new character for every race and class pair, with good, neutral and evil alignment across the set. Use both the default-skills path and the customize path, with each weapon choice.
- For each new character: `score`, `inventory`, `equipment`, `skills`, `spells`, `groups`, `affects`, `worth`, `practice`, `train` (no argument), `time`, `weather`, `who`, `where`, `exits`, `commands`, `help` (no argument), `prompt`, `alias`, and the auto* toggles.
- Then `save`, `quit` and log back in, and compare the same outputs again.

### Task 12: Help, socials and communication
- Every help keyword in stock's help.are.
- Every social, three ways: no argument, `self`, and another character in the room. Run them as a third character watching, so the others_* lines are captured.
- Every channel and communication command, with a listener: say, tell, reply, yell, shout, emote, pmote, pose, gtell, the channels and their toggles, afk, deaf, quiet, replay.

### Task 13: Spells and skills
- For every spell in stock's skill_table, at caster levels 10, 30 and 51 (set with `advance`): `rngseed`, then `cast` at the right target type. That is self, another player, a mob, an object, or nothing. Reseed between casts.
- Then every skill command in the same way (backstab, bash, kick, trip, dirt, disarm, rescue, berserk, steal, pick, hide, sneak, recall, envenom...).

### Task 14: Combat transcripts
- A mortal at levels 1, 10, 30 and 50, with stock starting gear and gear made with `oload`, fights each of ten mobs chosen across levels and types, until one dies or flees.
- Use lockstep, with `rngcheck` every round. The scenarios also cover wimpy, flee, death with a corpse and its loot, and group xp with two players.

### Task 15: Objects, shops, containers, doors, movement, followers and pets
- get / put / drop / give / wear / remove / sacrifice, including all and all.x forms; containers in containers; money.
- Every shop in the stock world: list, buy (with N*item), sell, value, haggle under a seed.
- Doors: open, close, lock, unlock, pick, pickproof.
- Movement costs by sector. recall. Followers: follow, group and split. Buying a pet, plus order.
- Drink, eat, fill, pour, quaff, recite, brandish, zap.

### Task 16: Immortal commands
- Every immortal command in stock's cmd_table at level 60, with typical arguments. Both servers start from the same state.
- Skip `shutdown`, `reboot` and `copyover`. Check that their messages match, but use a scenario-final step for them.

### Task 17: Wave-2 systems and persistence
- Notes and boards (note, idea, news, changes, penalty), ban/permban/allow, and music (play, a jukebox, song_update).
- Save, quit and reload round trips for a character with pets, containers, affects, aliases and a title. Compare `score`, `inventory`, `equipment` and `affects` before and after on each server.

---

## Final steps (controller)
- Run a whole-branch review on the most capable model. Then run one fix wave and one re-review.
- Record the rulings in the ledger, and report them to the owner.
- Fast-forward `parity/wave-4` into local `master`. Never push.
- Write the wave-5 plan from the wave-5 backlog, and keep going.
