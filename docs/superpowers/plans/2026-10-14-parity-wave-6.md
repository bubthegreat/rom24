# Stock ROM Parity Wave 6 (Cleanup) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Close the wave-6 backlog: carry out the owner's three decisions, fix the robustness items, and clear the test and harness debt that waves 4 and 5 parked, so that Phase 2 (the extension-platform spec) starts from a clean base.

**Architecture:**
- Part A carries out the owner's decisions of 2026-10-14: stock's 32000-byte output close, and closing the descriptor-number reuse window. The log level stays as it is.
- Part B fixes the robustness items: POLLNVAL, a pack file that fails to import, the nanny cleanup leak, the id ceiling, and PfileView's NPC bit.
- Part C clears the test and harness debt, grouped by the area each item touches.
- Every change is test-first. The differential sweeps (tools/difftest, with the RNG trace) must still match stock at the end.

**Tech Stack:** Python 3.12, uv, pytest, ty. gcc 13 and binutils for the stock C build (tools/stock_c). Stock C reference: `.superpowers/ref/rom24b6/`.

**Spec:** There is no new spec document. The behavioral authority is stock ROM 2.4b6 C, with the owner rulings listed under Global Constraints.
- This plan carries out `docs/superpowers/plans/2026-10-13-parity-wave-6-backlog.md` (Owner decisions 1-3, Robustness 1-5, Tests and harness 1-23). Each task names the backlog items it closes; read each item's text there, which gives the file, the line and the fix.
- Owner decisions, 2026-10-14 (answers to three questions):
  - Log level: "Keep DEBUG". No code or doc change beyond closing the backlog item.
  - Output queue: "Add stock's 32000-byte close". This reverses the wave-4 ruling for item 31.
  - Reuse window: "Fix it, match stock".
- Owner directive, 2026-10-14: "cleanup first, then spec". So this wave ends at a merge into local master. Phase 2 starts after it with the brainstorming skill, and needs the owner's approval of a written spec.

## Global Constraints

Every wave-4 and wave-5 Global Constraint carries over, as amended below for the owner's 2026-10-14 decisions. They are copied here, then the wave-6 lines follow.


Every wave-4 Global Constraint carries over unchanged. They are copied here, then the wave-5 lines follow.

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
    - no 16 KB `add_buf` cap (item 22; reversed by the owner on 2026-11-23 for BUFFER-built text: Task 1b adds stock's 16384-character BUFFER cut with a logged error). The 32000-byte output close (item 31) was reversed by the owner on 2026-10-14: see the wave-6 line "Output cap".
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


### Wave-5 constraints

- **Branch:** `parity/wave-5`, cut from local `master` at 7e1560d. Never push.
- **Reports:**
  - A re-run of a wave-4 scenario overwrites its report in place: `docs/superpowers/audits/2026-10-12-diff-<name>.md`, or `.md.gz` when it is over 1,000,000 bytes.
  - A new scenario's report is `docs/superpowers/audits/2026-10-13-diff-<name>.md`, with the same size rule.
  - Coverage rows are updated in place in `docs/superpowers/audits/2026-10-12-sweep-coverage.md`.
- **Deferred items** go to `docs/superpowers/plans/2026-10-13-parity-wave-6-backlog.md`. The first task to defer something creates that file, with the same header shape as the wave-5 backlog.
- **The RNG trace is a harness tool only.**
  - It is off unless the harness is on (`PYROM_HARNESS=1` for the port, `ROM_HARNESS` for stock) and the trace path is set (`PYROM_RNG_TRACE` for the port, `ROM_RNGTRACE` for stock).
  - When it is off, a draw costs one attribute check and one extra call (the wrapper's call to the draw's body).
  - With it on or off, the draws, their order and the game's output are the same.
- **Trace hunks are never allowed.** Each one is fixed by making the port call the same RNG function, with the same arguments, in the same order, as stock. A trace hunk may be STOCK-BUILD only when a stock-side fault causes it (the GC "obj_update use-after-free not copied" ruling is one), and that is written in `tools/stock_c/README.md`.
- **Ruling (wave 5, superseded 2026-10-14): the send queue keeps no cap.** Wave-5 Task 3 made appends cheap. The owner then chose stock's 32000-byte close for wave 6 (see "Output cap").
- **Ruling: the log level is not changed.** The code still reads `ROM24_LOGGING_LEVEL`, with DEBUG as the default. `PYROM_LOG_LEVEL` in the k8s ConfigMaps belongs to the owner. Task 6 adds rotation only.
- **Ruling: an object id held by two pfiles becomes two objects.** Stock fread_obj (save.c) makes a new object for each pfile. So the second pfile's copy gets a fresh instance id at load. A duplicate inside one pfile keeps today's rule: the first holder keeps it.
- **Ruling: bug and typo file names stay.** The port writes `bug.txt` and `typo.txt`. Stock writes `bugs.txt` and `typos.txt` (merc.h 2050-2051). This is PORT-DESIGN: the live server's files keep their names. A sweep compares the contents across the two names.
- **The extra-description scan (Task 8) is read-only.** It never writes, moves or deletes a file. Its tests hash the scanned tree before and after.


### Wave-6 constraints

- **Branch:** `parity/wave-6`, cut from local `master` at a5513ee. Never push.
- **Output cap (owner, 2026-10-14):** the port closes a descriptor with stock's "Buffer overflow. Closing." when its pending output would reach 32000 characters (stock comm.c write_to_buffer 1478-1494). This replaces the wave-4 ruling for item 31 and the wave-5 "no cap" ruling. The 16 KB `add_buf` cap (item 22) stays out. (Reversed by the owner on 2026-11-23 for BUFFER-built text: Task 1b adds stock's 16384-character BUFFER cut with a logged error.)
- **Log level (owner, 2026-10-14):** keep DEBUG. No code change. The backlog item closes with this ruling.
- **Reuse window (owner, 2026-10-14):** fix it to match stock: a lost connection's socket stays open until the game closes the descriptor, as stock holds the socket until close_socket (comm.c 1022).
- **Reports:** a re-run of an existing scenario overwrites its report in place (`docs/superpowers/audits/2026-10-12-diff-<name>.md` or `2026-10-13-diff-<name>.md`, `.md.gz` when over 1,000,000 bytes). A new scenario's report is `docs/superpowers/audits/2026-10-14-diff-<name>.md`.
- **Backlog bookkeeping:** each task removes the items it closes from the wave-6 backlog file, in the same commit as the fix. Anything a task cannot finish goes back into that file with a reason. Never drop an item silently.
- **Waits and seeds** in any scenario decide only from stock's output, and raise `scenario.ScenarioError` when they run out of tries.

## Review Focus

1. **The 32000-byte close does not cut off normal play.** A long help (paged), `who` with a full game, `score`, `inventory` with many items, a shop `list`, and an immortal's `owhere`/`mwhere` that stock also fits under 32000 must still work. Only a pass whose pending output reaches 32000 closes, exactly where stock would. Owner: Task 1, with a boundary test at 31,999 and 32,000 characters and a sweep re-run of every scenario.
2. **A stuck reader is closed, not leaked.** A client that stops reading while output arrives is closed once its queue reaches 32000, its character goes link-dead as in stock (save, "$n has lost $s link."), and its socket is released. Owner: Task 1.
3. **No socket number is reused while its descriptor is still listed.** Between the hang-up and the input pass that closes it, the OS socket stays open, so a new connection cannot get the same number. Owner: Task 2, with a real-socket test.
4. **A bad pack file is loud.** A syntax error in any file under src/packs fails a test, and at boot it is reported through the boundary (Discord), not only logged. Owner: Task 3.
5. **No test passes by seed luck.** Every test this wave adds or changes passes under at least 5 values of PYROM_TEST_SEED_SALT. Owner: every task.

---

## Part A: owner decisions

### Task 1: Stock's 32000-byte output close (owner decision 2; backlog Tests 6, 7, 8)

**Files:**
- Modify: `src/rom24/miniboa/telnet.py` (`send()`: split out the text conversion so it can be measured before it is queued)
- Modify: `src/rom24/comm.py` (`write_to_buffer`; the `hasattr(d, "send_buffer")` join in `close_lost_socket`, backlog Tests 6)
- Modify: `DEPLOYMENT.md` (the wave-5 notes: a stuck or flooded client is now closed at 32000 characters)
- Test: `tests/gameplay/test_wave6_output_cap.py`

**Interfaces:**
- Produces: `TelnetClient.encode_for_queue(text) -> str`: the exact text `send(text)` would queue (the line-end, wrap and colour conversions), without queuing it. `send(text)` becomes `self.queue_output(self.encode_for_queue(text))` plus its `send_pending` bookkeeping.
- Produces: `comm.OUTPUT_CAP = 32000`.

- [ ] **Step 1: Write the failing tests**

```python
def test_output_that_would_reach_32000_closes_like_stock(wired_pc, discord, caplog):
    pc, d, watcher = wired_pc  # a playing pc and a watcher in the same room
    d.queue_output("x" * 31990)
    d.send("0123456789")  # 31990 + 10 == 32000: stock closes (comm.c 1478-1494)
    assert pc.desc is None
    assert "Buffer overflow. Closing." in caplog.text
    assert "0123456789" not in d.send_buffer  # the overflow text is never queued
    assert "has lost" in watcher.desc.send_buffer
    assert discord.drain() == []


def test_output_one_below_the_cap_is_kept(wired_pc, discord):
    pc, d, _ = wired_pc
    d.queue_output("x" * 31989)
    d.send("0123456789")  # 31999 < 32000
    assert pc.desc is d
    assert d.queued_output() == 31999
```

Build the `wired_pc` fixture from the `two_wired` pattern in `tests/gameplay/test_wave5_lost_link.py` (copy it; never import a fixture across files). Measure the cap on the converted text: a "\n" queues as "\r\n" (2 characters), as stock's "\n\r" counts 2. Add a test that a text whose raw length is under the gap but whose converted length reaches it also closes. Add a test that the leading "\n\r" stock adds to an empty buffer (comm.c 1471-1476) counts. Add a test that telnet commands (IAC) are never counted or blocked.

Also add the backlog Tests 7 guard (a test that `process_output_pass` with two queued messages and an unwritable socket leaves `len(d._out) > 1`, so no per-pass code joins the queue) and the Tests 8 case (a partial send that splits a "\r\n").

- [ ] **Step 2: Run them and see them fail**

Run: `uv run pytest tests/gameplay/test_wave6_output_cap.py -q --no-cov -p no:cacheprovider`
Expected: the cap tests FAIL (`pc.desc` is still `d`; nothing logged).

- [ ] **Step 3: Implement**

```python
OUTPUT_CAP = 32000  # stock comm.c write_to_buffer 1484: outsize stops at 32000


def write_to_buffer(d, txt, *args, **kwargs):
    ...  # the IAC and empty-text early return stay first
    if not _queued_output(d):
        d.snoop_text = []
        if not getattr(d, "fcommand", False):
            txt = "\n" + txt
    encode = getattr(d, "encode_for_queue", None)
    adds = len(encode(txt)) if encode else len(txt)
    if _queued_output(d) + adds >= OUTPUT_CAP:
        # Stock comm.c 1484-1489: bug("Buffer overflow. Closing.") and
        # close_socket(d). The text that overflowed is never added.
        bug("Buffer overflow. Closing.")
        close_socket(d)
        return
    d.snoop_text.append(txt)
    d.raw_send(txt, *args, **kwargs)
```

Use the port's existing equivalent of stock `bug()` (find how other stock `bug(...)` calls are written in src/rom24 and do the same; do not invent a new logger). Check that `close_socket` from inside `write_to_buffer` is safe on every path that sends text: the input pass, the update pulse, the output pass, `act` loops over a room or the whole game (the closing descriptor's character may be the one being walked), `page_to_char`, and the nanny. The close must not raise into the boundary. If a caller keeps writing to the closed descriptor in the same loop, those writes must do nothing.

Replace the `hasattr(d, "send_buffer")` check in `close_lost_socket` with a check that does not join the queue (backlog Tests 6).

- [ ] **Step 4: Run the tests and the network tests**

Run: `uv run pytest tests/gameplay/test_wave6_output_cap.py tests/gameplay/test_wave5_send_queue.py tests/gameplay/test_wave4_network.py tests/gameplay/test_wave5_lost_link.py -q --no-cov -p no:cacheprovider`
Expected: PASS. The wave-4 16 MB fast-reader test and any test that queues more than 32000 characters on purpose must be changed to the new rule, each with a one-line comment citing comm.c 1484.

- [ ] **Step 5: Verify and commit**

Full suite (three orders), ty, and the new test file under 5 salt values. Re-run every scenario (`uv run python -m tools.difftest run <name>` for all of them, 4 at a time, with a per-scenario timeout of at least 7200 seconds); every one must still exit 0 with 0 trace hunks. A scenario that now closes a connection where stock does not is a DIVERGENCE: fix it. Update DEPLOYMENT.md. Commit by name, and remove Owner decision 2 and Tests 6-8 from the wave-6 backlog in the same commit. Also close Owner decision 1 in the backlog with the line "Closed by owner ruling 2026-10-14: keep DEBUG." (DEPLOYMENT.md already says the code reads ROM24_LOGGING_LEVEL and that PYROM_LOG_LEVEL is unread; leave that text.)

### Task 2: The socket stays open until the game closes it (owner decision 3; backlog Robustness 1, Tests 9, 10)

**Files:**
- Modify: `src/rom24/miniboa/asyncio.py` (`TelnetServer.poll`, `wait_fds`)
- Modify: `src/rom24/pyom.py` (wire the keep hook)
- Test: `tests/gameplay/test_wave6_socket_lifetime.py`

**Interfaces:**
- Produces: `TelnetServer.keep_inactive`: a callable `(client) -> bool`, default `lambda c: False`. pyom sets it to `lambda c: c in merc.descriptor_list`. miniboa never imports merc.
- Produces: `wait_fds(rlist, wlist, timeout, invalid=None)`. When `invalid` is a list, the poll path appends each item whose descriptor came back POLLNVAL. The select path is unchanged.

- [ ] **Step 1: Write the failing tests**

- Real sockets: a playing client hangs up; `server.poll()` twice; assert its socket is still open (`client.sock.fileno() != -1`) and it is still in `server.clients`. Accept a new connection now and assert it gets a different descriptor number. Then `comm.game_pulse()` closes the descriptor (input pass); the next `server.poll()` closes the socket and removes the client; `on_disconnect` runs once and does nothing harmful.
- An inactive client that is no longer listed (for example after `quit`) is still closed and removed at the next poll, as today.
- POLLNVAL (backlog Robustness 1): close a registered client's socket behind the server's back (`os.close` on a dup is not enough; close the real fd number with care, or use a fake poll object), poll at a descriptor of 1024 or more, and assert the client is deactivated with one log line and nothing raises.
- Ready lists (backlog Tests 9): on the poll path, `wait_fds` returns items in input order and keeps duplicates, as `select.select` does.
- Snooper (backlog Tests 10): a snooper watching a client that hangs up gets "Your victim has left the game." once, and its `snoop_by` link is cleared, on the deferred close path.

- [ ] **Step 2: Run them and see them fail.**

- [ ] **Step 3: Implement.** In `poll`, before calling `on_disconnect` for an inactive client, skip it (no `on_disconnect`, no `sock.close()`, no `del`) when `self.keep_inactive(client)` is true. Never put an inactive client in the recv or send list. For POLLNVAL, deactivate the client and log at WARNING; never raise (a raise reaches the circuit breaker).

- [ ] **Step 4: Run the tests and the wave-4/5 network and lost-link tests.**

- [ ] **Step 5: Verify and commit.** Full suite (three orders), ty, 5 salts on the new file, and re-run the `smoke`, `login_paths` and `connections` sweeps (exit 0, 0 trace). Update DEPLOYMENT.md's note on the reuse window. Remove Owner decision 3, Robustness 1 and Tests 9-10 from the backlog in the same commit.

---

## Part B: robustness

### Task 3: Pack import failures, the nanny leak, the id ceiling, PfileView's NPC bit (backlog Robustness 2-5)

Read each item's text in the backlog; it gives the file, the line and the fix. Requirements:

- **Robustness 2 (a pack file that fails to import):**
  - Add a test that compiles every `.py` file under `src/packs` with `py_compile` (or `compile()`), so a syntax error fails the suite.
  - At boot, a pack file that raises on import is still skipped, but it is reported through `boundary` (the same path other contained failures use, which reaches Discord), once per file. Find how boundary reports a contained failure and use that; do not invent a new channel.
- **Robustness 3 (the nanny cleanup leak):** in `Pc.__init__`'s copy path, a live object whose holder id is this character's own id is kept as the character's object, not copied. Test it by making `_free_unplaced_character` fail partway (monkeypatch an `extract` to raise once) and logging in again: the character holds each object once, and no object is left pointing at the character without being held.
- **Robustness 4 (the id ceiling):** close the edge for good:
  - the boot walk raises the counter only from ids at or below `MAX_PFILE_ID - 10**12` (log the others, as today);
  - `instancer()` refuses to hand out an id above `MAX_PFILE_ID`, with a clear error that the boundary reports.
  - So a hand-made id inside the accepted range leaves 10**12 ids of room before any refusal, and a new id is never ignored by the next boot. Test both edges.
- **Robustness 5 (PfileView's NPC bit):** a pfile whose `act` holds ACT_IS_NPC makes `PfileView` raise ValueError, so `read` returns None. Test it.
- Verify: full suite (three orders), ty, 5 salts on every new test file; re-run the `persist` and `connections` sweeps (exit 0, 0 trace). Remove Robustness 2-5 from the backlog.

---

## Part C: test and harness debt

### Task 4: RNG trace and RNG pins (backlog Tests 1-5)

- **Tests 1:** fix the wave-5 plan's Global Constraints wording on the off-path cost (it says "one extra attribute check and nothing else"; say what it really costs: one attribute check and one call).
- **Tests 2:** replace the seven near-copy Python wrappers in game_utils.py with one decorator. The off path must stay one check before the body (measure it: no more than 5% slower than today on 10^6 calls of `number_range`). Keep the C wrappers as they are; note why in tools/stock_c/README.md (a C macro would hide the stock bodies).
- **Tests 3:** `resolve_callers` says why when `addr2line` fails ("callers not resolved: <reason>") in the hunk.
- **Tests 4:** give the spec_thief UMIN test its own proof that the `number_bits(5)` roll happens (a trace assertion).
- **Tests 5:** every `number_bits` pin that selects by width or call order selects by caller instead (inspect the caller frame), or asserts the order it relies on, like test_fight_division_parity.py's `assert widths[0] == 5`.
- Verify: full suite (three orders), ty, 5 salts on every changed test file; re-run `boot` and `idle` (exit 0, 0 trace). Remove Tests 1-5 from the backlog.

### Task 5: pfile_scan (backlog Tests 13-17)

- **Tests 13:** build at least one fixture file with the real save code (`Items.save` through a real character), so a change to the save format's class key fails the tests.
- **Tests 14:** the child writes its JSON answer to a file in its temp directory instead of stdout; the parent reads that file.
- **Tests 15:** the clone tests copy the working tree's tracked files (`git ls-files` plus a plain copy of each file) instead of cloning HEAD, so they test the code in the tree. Never use git stash, checkout or reset to do this.
- **Tests 16:** share one scan run across the tests that read the same tree (a module-scoped fixture), so the file's tests take well under half their current time. Report the before and after times.
- **Tests 17:** running the scan must write nothing into the checkout without any environment variable. Make `python tools/pfile_scan.py <dir>` (a plain script run, not `-m`) the documented command, set `sys.dont_write_bytecode = True` before any other import, and make the child inherit `PYTHONDONTWRITEBYTECODE=1`. Test from a fresh copy with the variable unset: no `__pycache__` appears. Update DEPLOYMENT.md section 11.
- Verify as usual. Remove Tests 13-17 from the backlog.

### Task 6: Test hygiene (backlog Tests 11, 12, 18, 19, 20, 22)

- **Tests 11:** the rotation test also checks the live handlers (`logging.getHandlerByName` or the library logger's handlers) have `maxBytes` and `backupCount` set.
- **Tests 12:** the worn-only split case is checked across a save and a reload.
- **Tests 18:** the wave-5 tests that spawn a bag, a keeper, a pet, a jukebox and a clone extract them explicitly.
- **Tests 19:** the moves_more tests assert that each section still sends its key command (`quaff misty`, `sneak`, `force bull follow`, `sit saddle`) before the step that depends on it.
- **Tests 20:** a plant on moves_more step 111 (the aggressive NPC at a law gate, do_enter 122-127) shows the sweep tells it from the curse branch. Record the plant in the report; no code change needed beyond the proof.
- **Tests 22:** the PRESENT checks for repeated labels pin which step prints which text (for example each consider gap), and the compact blank-line difference is pinned.
- Verify as usual. Remove the items from the backlog.

### Task 7: Harden the command audit gate, and sweep the snoop-o-rama line (backlog Tests 21, 23)

- **Tests 21:** the gate counts a word only when it ends inside the piece it came from (the next text starts with a space, or the string ends), counts only calls on the session receiver (`s` or `self.s`), counts only code reachable from the scenario's `steps(s)` entry, and does not count the never-taken branch of an if-expression it cannot decide (count neither branch then). Test each of the four shapes the wave-5 review found. Fix the docstring.
- **Tests 23:** sweep the snoop-o-rama line that names a switched immortal's body (comm.c process_output 1293-1294), under the Diff Protocol below. Add it to an existing scenario that already switches (imm_switch) or a new `snoop_switch` scenario. Close the coverage-ledger row.
- Verify as usual; the audit gate must still pass on every scenario. Remove Tests 21 and 23 from the backlog.

---

## Diff Protocol (Task 7 and any sweep fix in Tasks 1-3)

1. **Scenario.** Start every scenario with `s.seed(<fixed n>)` after login. Reseed at each independent section.
2. **Run** `uv run python -m tools.difftest run <name> --report <path>` with the trace on (never `--no-trace` in a committed run).
3. **Triage every diff hunk, every RNG TRACE hunk and every DRIFT START**, first one first: DIVERGENCE (fix test-first, cite stock file:line), PORT-DESIGN (an Allow quoting a GC ruling; never for a trace hunk), STOCK-BUILD (document in tools/stock_c/README.md), DEFERRED (a missing system over ~150 lines; add it to the wave-6 backlog file with a size estimate; never an Allow for a trace hunk).
4. **Fix** each DIVERGENCE with a pure-Python test that fails on the old code first.
5. **Re-run until clean.** Commit the final report.
6. **Verify.** Full suite (three orders) and ty.
7. **Prove the branches you claim** by their own output text, and plant one divergence in at least three of them (for one new line, plant in it and in two neighbours).

---

## Final steps (controller)
- Re-run every scenario on HEAD with the trace on (per-scenario timeout at least 7200 seconds). Every report must exit 0.
- Run a whole-branch review on the most capable model. Then run one fix wave and one re-review.
- Record the rulings in the ledger, and report them to the owner.
- Fast-forward `parity/wave-6` into local `master`. Never push.
- The wave-6 backlog file must then be empty apart from "Not reachable in stock". Then start Phase 2 with the brainstorming skill: the extension-platform spec, for the owner's approval.
