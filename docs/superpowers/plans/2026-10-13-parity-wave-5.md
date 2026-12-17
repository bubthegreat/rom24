# Stock ROM Parity Wave 5 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the differential harness check every random draw, not only the count. Then close the wave-5 backlog and sweep every stock path wave 4 left out. When this is done, every stock path a player can reach has been compared against stock C, draw by draw.

**Architecture:**
- Part A makes the harness stronger. Both servers write a trace of every random draw: the function, its arguments, its result and its caller. The runner compares the traces at each `rngcheck`. Then every wave-4 sweep runs again with the trace on, and each new difference is fixed.
- Part B fixes the robustness items: the send queue, file descriptors at 1024 and above, the lost-link line, and log rotation.
- Part C fixes the saved-data items: object ids shared by two pfiles, a huge id, and a read-only scan for stale extra descriptions.
- Part D makes player text print as typed everywhere.
- Part E sweeps the paths wave 4 did not reach, and the 17 mortal commands no sweep types.

**Tech Stack:** Python 3.12, uv, pytest, ty. gcc 13 and binutils `addr2line` for the stock C build. Stock C reference: `.superpowers/ref/rom24b6/` (git-ignored; re-clone `MUDOmnibus/Rom24b6` if missing).

**Spec:** There is no new spec document. The behavioral authority is stock ROM 2.4b6 C, with the owner rulings listed under Global Constraints.
- This plan carries out `docs/superpowers/plans/2026-10-12-parity-wave-5-backlog.md` (Robustness 1-4, Data 1-3, Text 1) and the "Not exercised yet" rows of `docs/superpowers/audits/2026-10-12-sweep-coverage.md`.
- Owner directive, 2026-10-12: "keep going until you can reproduce the same EXPECTED behavior in the python app - if you need to run them side by side with a temp imp, etc. please do ... continue iterating until you have parity in python so we can just stop iterating in the C code."
- The wave-4 plan (`docs/superpowers/plans/2026-10-12-parity-wave-4.md`) built the harness this plan uses: `tools/stock_c` (the stock C build kit) and `tools/difftest` (the runner and the 54 scenarios). Read `tools/stock_c/README.md` and the docstring at the top of `tools/difftest/scenario.py` before any harness work.

## Global Constraints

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
- **Ruling: the send queue keeps no cap** (wave-4 GC: "no 32000-byte output close", items 22 and 31). Task 3 makes appends cheap. It does not add stock's 32000-byte close.
- **Ruling: the log level is not changed.** The code still reads `ROM24_LOGGING_LEVEL`, with DEBUG as the default. `PYROM_LOG_LEVEL` in the k8s ConfigMaps belongs to the owner. Task 6 adds rotation only.
- **Ruling: an object id held by two pfiles becomes two objects.** Stock fread_obj (save.c) makes a new object for each pfile. So the second pfile's copy gets a fresh instance id at load. A duplicate inside one pfile keeps today's rule: the first holder keeps it.
- **Ruling: bug and typo file names stay.** The port writes `bug.txt` and `typo.txt`. Stock writes `bugs.txt` and `typos.txt` (merc.h 2050-2051). This is PORT-DESIGN: the live server's files keep their names. A sweep compares the contents across the two names.
- **The extra-description scan (Task 8) is read-only.** It never writes, moves or deletes a file. Its tests hash the scanned tree before and after.

## Review Focus

1. **The trace changes nothing it watches.** With the same seed, a server with the trace on and one with it off make the same draws in the same order and send the same output. Owner: Task 1, with a test that runs the same commands twice under one seed, once with each setting, and compares the output and `stock_rng.calls`.
2. **Live pfiles with a shared or huge object id load with nothing lost and nothing crashing.** Two loads and two saves must leave every field stable, and both characters keep their object. Owner: Task 7, with tests in both login orders, and with the object nested in a container and worn.
3. **A client that stops reading does not slow the game.** While game output piles up for it, other players' commands still run each pulse. One append costs time in proportion to the appended text, not the queue. Owner: Task 3, with a test that queues 16 MB in 300-byte appends inside a generous time bound, and a test that the queue's bytes leave in order.
4. **A hang-up mid-pulse.** Everyone else in the room sees "$n has lost $s link." on its own line. The idle timer resets. The descriptor is closed exactly once, with no Discord report. Owner: Task 5, with the real-time poll order: poll, poll, then `game_pulse`.
5. **File descriptors at 1024 and above.** Accept, read, write and the output pass keep working. Below 1024 nothing changes, so every test double that patches `select.select` still works. Owner: Task 4, with a real-socket test that raises the soft RLIMIT_NOFILE and opens sockets until one has a descriptor of 1024 or more.

---

## Part A: the RNG trace

### Task 1: Trace every random draw on both servers, and compare the traces at each rngcheck

**Why.** Today an `rngcheck` compares only call counts. In wave 4, 2 of 5 planted single-draw drifts were absorbed inside one pulse, and no check fired (coverage ledger, "Check strength"). A trace compares each draw's function, arguments and result, so a wrong bound or a wrong function shows at once, even when the count agrees.

**Files:**
- Create: `tools/stock_c/patches/0003-rngtrace.patch`
- Modify: `tools/stock_c/build.py` (apply 0003 after 0002; build with `-g -fno-omit-frame-pointer -no-pie` so a return address resolves with `addr2line`)
- Modify: `tools/stock_c/README.md` (the trace contract)
- Create: `src/rom24/rng_trace.py`
- Modify: `src/rom24/game_utils.py:584-680` (number_mm, number_range, number_percent, number_door, number_bits, dice, number_fuzzy)
- Modify: `src/rom24/comm.py` (open the trace at boot, under the harness)
- Modify: `tools/difftest/servers.py`, `tools/difftest/scenario.py` (`rngcheck`), `tools/difftest/report.py`, `tools/difftest/__main__.py` (`--no-trace`)
- Test: `tests/test_rng_trace.py`, `tests/tools/test_difftest_trace.py`

**Interfaces:**
- Produces:
  - The trace line format, the same on both servers. Each line is one OUTERMOST draw, the one game code made. A draw made inside another RNG function (dice's number_range calls, number_fuzzy's number_bits) is not a line of its own; it adds to the outer line's `n`.
    ```
    <op> <a> <b> <result> <n> <caller>
    ```
    - `op` is one of `mm`, `range`, `percent`, `door`, `bits`, `dice`, `fuzzy`.
    - `a` and `b` are the arguments, or `-` where the function takes fewer. `range a b`; `bits width -`; `dice number size`; `fuzzy number -`; `percent - -`; `door - -`; `mm - -`.
    - `result` is the return value, in decimal.
    - `n` is how many `number_mm()` calls the draw made.
    - `caller` is, on stock, the return address in hex (`0x...`); on the port, the calling Python function's name. Callers are never compared. The report shows them for context, and the runner resolves stock's address with `addr2line -f -e <rom binary> <addr>`.
  - `rom24.rng_trace.out`: an open text file, or `None` when the trace is off.
  - `Session.rngcheck()` also compares the two traces from the last check up to now. A mismatch adds an `RNG TRACE` hunk to the report.

- [ ] **Step 1: Write the failing port tests** (`tests/test_rng_trace.py`)

```python
import io

from rom24 import game_utils, rng_trace, stock_rng


def _traced(monkeypatch):
    buf = io.StringIO()
    monkeypatch.setattr(rng_trace, "out", buf)
    return buf


def _ops(buf):
    return [line.split()[:5] for line in buf.getvalue().splitlines()]


def test_each_outer_draw_writes_one_line(monkeypatch):
    buf = _traced(monkeypatch)
    stock_rng.srandom(7)
    r = game_utils.number_range(3, 9)
    p = game_utils.number_percent()
    assert _ops(buf)[0][:3] == ["range", "3", "9"]
    assert _ops(buf)[0][3] == str(r)
    assert _ops(buf)[1][:3] == ["percent", "-", "-"]
    assert _ops(buf)[1][3] == str(p)


def test_dice_is_one_line_counting_its_inner_draws(monkeypatch):
    buf = _traced(monkeypatch)
    stock_rng.srandom(7)
    before = stock_rng.calls
    total = game_utils.dice(3, 6)
    ops = _ops(buf)
    assert len(ops) == 1
    assert ops[0][:4] == ["dice", "3", "6", str(total)]
    assert ops[0][4] == str(stock_rng.calls - before)


def test_the_caller_is_the_game_function(monkeypatch):
    buf = _traced(monkeypatch)

    def one_hit():
        return game_utils.number_bits(2)

    one_hit()
    assert buf.getvalue().split()[-1] == "one_hit"


def test_the_trace_changes_no_draw(monkeypatch):
    def run():
        stock_rng.srandom(11)
        start = stock_rng.calls
        rolls = [game_utils.number_range(1, 100), game_utils.dice(2, 8),
                 game_utils.number_fuzzy(10), game_utils.number_door()]
        return rolls, stock_rng.calls - start

    monkeypatch.setattr(rng_trace, "out", None)
    off = run()
    _traced(monkeypatch)
    on = run()
    assert on == off


def test_off_writes_nothing(monkeypatch):
    monkeypatch.setattr(rng_trace, "out", None)
    game_utils.number_range(1, 6)  # must not raise
```

- [ ] **Step 2: Run them and see them fail**

Run: `uv run pytest tests/test_rng_trace.py -q --no-cov -p no:cacheprovider`
Expected: FAIL with `ModuleNotFoundError: No module named 'rom24.rng_trace'`.

- [ ] **Step 3: Write the port side**

`src/rom24/rng_trace.py`:

```python
"""Differential harness only: a trace of every random draw.

Each line is one outermost draw (the one game code made):
``<op> <a> <b> <result> <n> <caller>``. tools/stock_c's 0003-rngtrace.patch
writes the same lines from stock C. tools/difftest compares the two traces
at each rngcheck. Off (``out is None``) unless PYROM_HARNESS and
PYROM_RNG_TRACE are both set at boot."""

import sys

from rom24 import stock_rng

out = None  # an open text file while the trace is on
_depth = 0
_start = 0


def enter():
    """Called first by each RNG function; returns True for an outer draw."""
    global _depth, _start
    _depth += 1
    if _depth == 1:
        _start = stock_rng.calls
        return True
    return False


def leave(outer, op, a, b, result):
    """Called last by each RNG function, with enter()'s value."""
    global _depth
    _depth -= 1
    if outer and out is not None and result is not None:
        caller = sys._getframe(2).f_code.co_name
        out.write(f"{op} {a} {b} {result} {stock_rng.calls - _start} {caller}\n")
    return result
```

In `game_utils.py`, wrap each RNG function only when the trace is on, so the off path costs one check. Example for `number_range` (do the same for the other six; keep each body exactly as it is today):

```python
def number_range(a, b):
    if rng_trace.out is None:
        return _number_range(a, b)
    outer = rng_trace.enter()
    result = None
    try:
        result = _number_range(a, b)
    finally:
        rng_trace.leave(outer, "range", a, b, result)
    return result
```

`rng_trace.leave` writes nothing when `result is None` (no RNG function returns None, so None means the body raised), but it always drops the depth. Rename today's body to `_number_range`, and so on for the other six. `dice` and `number_fuzzy` must call the PUBLIC `number_range` and `number_bits`, as stock does (db.c 3083-3098, number_fuzzy), so the inner draws count into the outer `n`. Add a test: `number_range("1", 2)` raises TypeError, and the next outer draw is still written.

In `comm.py`, where the harness settings are read at boot (near the PYROM_RNG_SEED handling), open the trace:

```python
trace_path = os.environ.get("PYROM_RNG_TRACE")
if settings.HARNESS and trace_path:
    rng_trace.out = open(trace_path, "w", buffering=1)  # line-buffered
```

Use the real name of the harness flag in settings.py; check it, do not guess.

- [ ] **Step 4: Run the port tests and see them pass**

Run: `uv run pytest tests/test_rng_trace.py -q --no-cov -p no:cacheprovider`
Expected: PASS.

- [ ] **Step 5: Write the stock side** (`0003-rngtrace.patch`, applied after 0002)

In `db.c`:
- add `static FILE *rng_trace; static int rng_depth; static long rng_start;`, and open `getenv("ROM_RNGTRACE")` with `fopen(..., "w")` and `setvbuf(..., _IOLBF, 0)` in the same place 0002 reads ROM_SEED, only under ROM_HARNESS;
- in each of number_mm, number_range, number_percent, number_door, number_bits, dice and number_fuzzy: on entry `void *caller = __builtin_return_address(0); int outer = (rng_depth++ == 0); if (outer) rng_start = rng_calls;`, and before each return `rng_depth--; if (outer && rng_trace) fprintf(rng_trace, "<op> %d %d %d %ld %p\n", ...)` with `-` for unused arguments (print `-` with a separate format string, not a number).
- Keep each function's draws and return values exactly as stock. `rng_calls` is 0002's counter.

Build with `uv run python -m tools.stock_c.build`, and check `nm .superpowers/stock_c/rom | grep number_range` resolves, and `addr2line -f -e .superpowers/stock_c/rom <an address from the trace>` prints a stock function name.

- [ ] **Step 6: Write the failing runner tests** (`tests/tools/test_difftest_trace.py`)

Use the comparison function you add to `tools/difftest/scenario.py`. Name it `compare_traces(stock_lines, port_lines)`. It returns `None` when the two lists agree on the first five fields of every line and have the same length, else a dict `{"index": i, "stock": [...], "port": [...]}` holding up to 5 lines before and after the first difference.

```python
from tools.difftest.scenario import compare_traces

S = ["range 1 6 4 1 0x401a2b", "percent - - 37 1 0x401c00"]


def test_equal_traces_give_no_hunk():
    port = ["range 1 6 4 1 one_hit", "percent - - 37 1 damage"]
    assert compare_traces(S, port) is None


def test_a_different_bound_is_found_even_when_counts_agree():
    port = ["range 0 5 4 1 one_hit", "percent - - 37 1 damage"]
    found = compare_traces(S, port)
    assert found["index"] == 0


def test_a_missing_draw_is_found():
    port = ["range 1 6 4 1 one_hit"]
    assert compare_traces(S, port)["index"] == 1
```

- [ ] **Step 7: Run them, see them fail, then write the runner side**

Run: `uv run pytest tests/tools/test_difftest_trace.py -q --no-cov -p no:cacheprovider`
Expected: FAIL with `ImportError: cannot import name 'compare_traces'`.

Then:
- `servers.py`: give each server a trace file in its workdir (`ROM_RNGTRACE` for stock, `PYROM_RNG_TRACE` for the port), unless `--no-trace`.
- `scenario.py` `rngcheck()`: after the counts, read each trace from the offset of the last check, call `compare_traces`, and record an `RNG TRACE` hunk on a mismatch. Resolve the stock callers in that hunk only, with one `addr2line -f -e` call for all of its addresses.
- `report.py`: render the hunk with the two sides next to each other, and the step and pass it came from. Count trace hunks in the summary. A trace hunk makes the run exit 1, the same as an unallowed hunk. `allowlist.py` must never match it.

Run the tests again. Expected: PASS.

- [ ] **Step 8: Prove it end to end**
- Run `uv run python -m tools.difftest run boot --report <your scratchpad>/boot-trace.md`. The boot is 52369 draws on both sides, so the sum of the `n` field over each boot trace must be 52369. Both traces must be open before the boot's first draw: on the port, where PYROM_RNG_SEED is applied; on stock, where 0002 reads ROM_SEED. Read the report. Any trace hunk here is a real divergence: record it for Task 2; do not fix it here.
- Plant: with a wrapper port process (as in Diff Protocol step 7), change one `number_range(1, 100)` in the port to `number_range(0, 99)` where its result only feeds a comparison, so the count still agrees. Run a sweep that reaches it, and show the `RNG TRACE` hunk names that draw. Put the plant and its hunk in your report.

- [ ] **Step 9: Verify and commit**

Run the full suite (three orders, as the GC says) and `uv run ty check src`. Commit in three groups, each file by name: the port trace, the stock patch and build kit, and the runner.

### Task 2: Re-run every sweep with the trace on, and fix each trace hunk

- Run all 54 wave-4 scenarios with the trace on. Follow the Diff Protocol, with these changes:
  - Each `RNG TRACE` hunk is triaged and fixed like any hunk. The rule in Wave-5 constraints holds: make the port call the same function, with the same arguments, in the same order, as stock. Each fix gets its pure-Python test first. A good test patches `rng_trace.out` with a `StringIO` and asserts the exact trace lines a command makes.
  - Take the first trace hunk of a report first. A fix often clears the hunks after it.
  - Re-commit each report whose content changed, in place.
- Start with `boot`, then `idle` and `idle_mortal`, then the census scenarios, then the rest in any order. Boot and the update loops run under every other sweep.
- A divergence whose fix is a missing system of more than about 150 lines is DEFERRED to the wave-6 backlog. It gets no Allow: write the scenario step that reaches it into the backlog item, and leave that report's exit 1 recorded in the coverage ledger.
- Group the fixes by subsystem, one commit per group, each citing stock file:line.
- When every report exits 0, update the "Check strength" section of the coverage ledger: the trace now pairs every draw, so a single extra draw no longer hides.

---

## Part B: robustness

### Task 3: An append to the send queue costs only the appended text (backlog Robustness 2)

**Files:**
- Modify: `src/rom24/miniboa/telnet.py` (174 `send_buffer = ""`, 239 `send()`, 334-351 `socket_send`, 369-371 `wants_input`, 488-498 `_echo_byte`)
- Modify: `src/rom24/comm.py` (153, 316, 471, 543, 557-562, 765-766, 793: the `send_buffer` reads)
- Test: `tests/gameplay/test_wave5_send_queue.py`

**Interfaces:**
- Produces, on `TelnetClient`:
  - `queue_output(text: str) -> None`: append without copying the queue.
  - `queued_output() -> int`: the number of characters waiting.
  - `send_buffer` stays as a read-write property, for the 100 test reads. Reading it joins the chunks into one and keeps that one. Setting it replaces the whole queue.

- [ ] **Step 1: Write the failing tests**

```python
import time

from rom24.miniboa.telnet import TelnetClient


class _Sock:
    def __init__(self, take=None):
        self.sent = bytearray()
        self.take = take

    def fileno(self):
        return 7

    def send(self, data):
        n = len(data) if self.take is None else min(self.take, len(data))
        self.sent += data[:n]
        return n

    def close(self):
        pass


def _client(take=None):
    d = TelnetClient(_Sock(take), ("127.0.0.1", 4000))
    d.send_buffer = ""
    return d


def test_a_big_queue_takes_appends_in_constant_time():
    d = _client()
    line = "x" * 299 + "\n"
    start = time.perf_counter()
    for _ in range(16 * 1024 * 1024 // 300):
        d.queue_output(line)
    assert time.perf_counter() - start < 5.0  # today: about 127 s
    assert d.queued_output() == (16 * 1024 * 1024 // 300) * 300


def test_bytes_leave_in_order_across_partial_sends():
    d = _client(take=7)
    for part in ("hello ", "brave ", "new ", "world"):
        d.queue_output(part)
    while d.queued_output():
        d.socket_send()
    assert bytes(d.sock.sent) == b"hello brave new world"


def test_the_send_buffer_property_still_reads_and_resets():
    d = _client()
    d.queue_output("ab")
    d.queue_output("cd")
    assert d.send_buffer == "abcd"
    d.send_buffer = ""
    assert d.queued_output() == 0
```

Also add a test that `send()` still turns "\n" into "\r\n" and that `wants_input()` still holds input back once more than OUTPUT_HOLD characters wait.

- [ ] **Step 2: Run them and see them fail**

Run: `uv run pytest tests/gameplay/test_wave5_send_queue.py -q --no-cov -p no:cacheprovider`
Expected: FAIL with `AttributeError: 'TelnetClient' object has no attribute 'queue_output'`.

- [ ] **Step 3: Implement**

```python
from collections import deque

# in __init__, replacing `self.send_buffer = ""`:
self._out = deque()
self._out_len = 0

def queue_output(self, text):
    if text:
        self._out.append(text)
        self._out_len += len(text)

def queued_output(self):
    return self._out_len

@property
def send_buffer(self):
    if len(self._out) > 1:
        joined = "".join(self._out)
        self._out.clear()
        self._out.append(joined)
    return self._out[0] if self._out else ""

@send_buffer.setter
def send_buffer(self, text):
    self._out.clear()
    self._out_len = 0
    self.queue_output(text)

def _take_front(self, limit):
    """Up to `limit` characters from the front of the queue, unremoved."""
    parts, size = [], 0
    for chunk in self._out:
        if size >= limit:
            break
        parts.append(chunk[: limit - size])
        size += len(parts[-1])
    return "".join(parts)

def _drop_front(self, count):
    self._out_len -= count
    while count:
        head = self._out[0]
        if len(head) <= count:
            self._out.popleft()
            count -= len(head)
        else:
            self._out[0] = head[count:]
            count = 0
```

- `send()` and `_echo_byte` call `queue_output` instead of `+=`.
- `socket_send` encodes `self._take_front(SEND_SLICE)` and calls `self._drop_front(sent)`. cp1252 is one byte per character, so `sent` still counts characters.
- `wants_input` uses `self.queued_output() > OUTPUT_HOLD`.
- In comm.py, each truthiness or length read of `d.send_buffer` uses `d.queued_output()`. Keep `getattr` defaults for descriptors without a socket (a `nanny.CharDummy` or a test double): `getattr(d, "queued_output", lambda: 0)()`. The clear at 765-766 stays `d.send_buffer = ""`.

- [ ] **Step 4: Run the new tests and the network tests**

Run: `uv run pytest tests/gameplay/test_wave5_send_queue.py tests/gameplay/test_wave4_network.py tests/test_telnet.py -q --no-cov -p no:cacheprovider`
Expected: PASS.

- [ ] **Step 5: Verify and commit**

Run the full suite (three orders) and ty. Then re-run the `smoke` and `login_paths` sweeps; both must still exit 0. Commit telnet.py, comm.py and the test by name. Remove backlog Robustness 2 from the wave-5 backlog file (it is done), in the same commit.

### Task 4: Polling keeps working once a file descriptor reaches 1024 (backlog Robustness 1)

**Files:**
- Modify: `src/rom24/miniboa/asyncio.py:348` (poll), `:428` (`_out_set`)
- Modify: `src/rom24/comm.py:180` (the output pass's select), `:1121` (the lockstep socket)
- Test: `tests/gameplay/test_wave5_high_fds.py`

**Interfaces:**
- Produces: `rom24.miniboa.asyncio.wait_fds(rlist, wlist, timeout) -> tuple[list, list]`. It takes file descriptor numbers or objects with `fileno()`, as `select.select` does. It returns the ready read and write lists in the same form.

- [ ] **Step 1: Write the failing test**

```python
import resource
import socket

import pytest

from rom24.miniboa import asyncio as mb


@pytest.fixture
def high_fd_pair():
    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    if hard < 1100:
        pytest.skip("the hard RLIMIT_NOFILE is below 1100")
    resource.setrlimit(resource.RLIMIT_NOFILE, (min(hard, 4096), hard))
    held = []
    try:
        while True:
            a, b = socket.socketpair()
            held += [a, b]
            if b.fileno() >= 1024:
                break
        yield a, b
    finally:
        for s in held:
            s.close()
        resource.setrlimit(resource.RLIMIT_NOFILE, (soft, hard))


def test_a_socket_at_or_above_1024_is_polled(high_fd_pair):
    a, b = high_fd_pair
    a.sendall(b"look\r\n")
    readable, writable = mb.wait_fds([b], [b], 0.5)
    assert b in readable
    assert b in writable


def test_below_1024_it_is_plain_select(monkeypatch):
    seen = []

    def fake_select(r, w, x, t):
        seen.append((list(r), list(w), t))
        return list(r), list(w), []

    monkeypatch.setattr(mb.select, "select", fake_select)
    assert mb.wait_fds([7], [8], 0.25) == ([7], [8])
    assert seen == [([7], [8], 0.25)]
```

- [ ] **Step 2: Run them and see them fail**

Run: `uv run pytest tests/gameplay/test_wave5_high_fds.py -q --no-cov -p no:cacheprovider`
Expected: FAIL with `AttributeError: module 'rom24.miniboa.asyncio' has no attribute 'wait_fds'`.

- [ ] **Step 3: Implement**

```python
_SELECT_LIMIT = 1024  # FD_SETSIZE: select.select raises ValueError at or above it


def _fd(item):
    return item if isinstance(item, int) else item.fileno()


def wait_fds(rlist, wlist, timeout):
    """select.select for the read and write lists, or select.poll once any
    descriptor reaches FD_SETSIZE (1024). Stock comm.c uses select, with
    the same 1024 limit, but has no 1000-connection setting; the port
    can reach it (MAX_CONNECTIONS)."""
    if all(_fd(i) < _SELECT_LIMIT for i in (*rlist, *wlist)):
        readable, writable, _ = select.select(rlist, wlist, [], timeout)
        return readable, writable
    poller = select.poll()
    rmap = {_fd(item): item for item in rlist}
    wmap = {_fd(item): item for item in wlist}
    for fd in rmap.keys() | wmap.keys():
        mask = (select.POLLIN if fd in rmap else 0) | (select.POLLOUT if fd in wmap else 0)
        poller.register(fd, mask)
    readable, writable = [], []
    for fd, event in poller.poll(None if timeout is None else timeout * 1000):
        if fd in rmap and event & (select.POLLIN | select.POLLHUP | select.POLLERR):
            readable.append(rmap[fd])
        if fd in wmap and event & (select.POLLOUT | select.POLLERR):
            writable.append(wmap[fd])
    return readable, writable
```

Route the four call sites through `wait_fds`. The `except select.error` at poll stays.

- [ ] **Step 4: Run the tests and see them pass**

Run: `uv run pytest tests/gameplay/test_wave5_high_fds.py tests/gameplay -q --no-cov -p no:cacheprovider -n 4`
Expected: PASS.

- [ ] **Step 5: Verify and commit**

Full suite (three orders) and ty. Re-run the `smoke` sweep (exit 0). Commit by name, and remove backlog Robustness 1 from the wave-5 backlog file in the same commit.

### Task 5: A lost link closes in the input pass, in real time too (backlog Robustness 3)

**Files:**
- Modify: `src/rom24/pyom.py:28-36` (`on_disconnect`)
- Modify: `tests/gameplay/test_diff_fight_events.py:113-125` (the real-time hang-up test asserts the close happens in the poll; it now happens in the pulse)
- Test: `tests/gameplay/test_wave5_lost_link.py`

**Interfaces:**
- Consumes: `comm.process_input` already closes an inactive descriptor that is still in `merc.descriptor_list`, in list order (comm.py:62-72).
- Produces: `pyom.on_disconnect(d)` closes `d` only when it is no longer in `merc.descriptor_list`. A listed descriptor waits for the next input pass.

- [ ] **Step 1: Write the failing tests**

Build on the `wired` fixture pattern in `tests/gameplay/test_diff_fight_events.py:64-97` (copy it into the new file; do not import a fixture across test files). Name the new fixture `two_wired`. It makes two playing characters, "Watcher" and "Revb", in one room, on two TelnetClients served by ONE TelnetServer, with Watcher's descriptor FIRST in `merc.descriptor_list` and Revb's `_Sock` able to switch to end of file (`sock.read = "eof"`). Watcher first matters: stock resets a descriptor's fcommand when the input pass reaches it (comm.c 733), so a listener BEFORE the closing descriptor gets the leading line break and one AFTER it does not. Add a second test with Watcher after Revb, which must show no leading break, as stock.

```python
def test_the_lost_link_line_starts_on_its_own_line(two_wired, discord):
    watcher, revb, server = two_wired()
    comm.game_pulse()  # pass 1: Watcher typed "look" this pulse
    watcher.desc.send_buffer = ""
    watcher.desc.fcommand = True  # a command ran in the last pass
    revb.desc.sock.read = "eof"
    server.poll()  # end of file: Revb's client goes inactive
    server.poll()  # on_disconnect: must NOT close Revb yet
    assert revb.desc is not None
    comm.game_pulse()  # the input pass closes Revb, in list order
    assert revb.desc is None
    out = watcher.desc.send_buffer
    assert "\n\rRevb has lost his link." in out or out.startswith("Revb has lost his link.")
    assert discord.drain() == []


def test_the_descriptor_closes_once(two_wired, discord, monkeypatch):
    watcher, revb, server = two_wired()
    closes = []
    real = comm.close_lost_socket
    monkeypatch.setattr(comm, "close_lost_socket", lambda d: (closes.append(d), real(d)))
    revb.desc.sock.read = "eof"
    server.poll()
    server.poll()
    comm.game_pulse()
    server.poll()
    assert len(closes) == 1
```

Fix the exact text against stock act "$n has lost $s link." (comm.c 1022 close_socket, through act) and the leading line break rule of write_to_buffer (comm.c 1471); adjust the asserts to the exact stock bytes, not the loose form above.

Also: a descriptor that miniboa has already removed from `merc.descriptor_list` some other way (for example a quit in the same pass) is still closed by `on_disconnect` at once, so nothing leaks.

- [ ] **Step 2: Run them and see them fail**

Run: `uv run pytest tests/gameplay/test_wave5_lost_link.py -q --no-cov -p no:cacheprovider`
Expected: FAIL at `assert revb.desc is not None`.

- [ ] **Step 3: Implement**

```python
def on_disconnect(d):
    """miniboa's disconnect callback. Stock closes a failed read inside
    the input pass, in descriptor-list order (comm.c 739-746), so a
    listener's fcommand is reset before "$n has lost $s link." reaches
    it (comm.c 733, 1471). A descriptor still listed is left to the next
    comm.process_input, which closes it there. One already gone from the
    list is closed now. A failure is reported (Discord) and contained to
    this one connection; miniboa's own try/except in poll() stays as the
    last resort."""
    if d in merc.descriptor_list:
        return
    with boundary.guard("close_socket", ch=getattr(d, "character", None), trips=False):
        comm.close_lost_socket(d)
```

Check what miniboa does after `on_disconnect` returns: today it deletes the client from `self.clients` and closes the socket (asyncio.py 316-330). The deferred close must still find what it needs (the character, its output, the snoop links), and `close_lost_socket` must not fail on an already closed socket. Read `close_lost_socket` and test it on a closed socket. If it cannot work after miniboa closes the socket, keep the client in `self.clients` until the game closes it: make poll skip a client whose descriptor is still listed instead.

Update `test_a_hang_up_resets_the_idle_timer_in_real_time`: after the two polls the link is still there; after `comm.game_pulse()` it is gone and `pc.timer == 0`. Keep `test_every_failed_read_resets_the_idle_timer` passing unchanged.

- [ ] **Step 4: Run the tests and see them pass**

Run: `uv run pytest tests/gameplay/test_wave5_lost_link.py tests/gameplay/test_diff_fight_events.py tests/gameplay/test_reconnect_disconnect.py -q --no-cov -p no:cacheprovider`
Expected: PASS.

- [ ] **Step 5: Verify and commit**

Full suite (three orders) and ty. Then on a real-time server (not lockstep; start `uv run pyom` in a scratch dir with `PYROM_PORT` and the data dirs pointed at your scratchpad, never at `src/data/players`), log two players in with raw sockets, have one type `look`, hang the other up, and show the watcher's bytes. Put them in the report. Kill the server. Commit by name, and remove backlog Robustness 3 in the same commit.

### Task 6: The log files rotate (backlog Robustness 4, rotation only)

**Files:**
- Modify: `src/rom24/__init__.py:59-80` (the `info` and `error` handlers)
- Test: `tests/test_logging_rotation.py`

- [ ] **Step 1: Write the failing test**

```python
import rom24


def test_both_log_files_rotate():
    handlers = rom24.LOGGING_CONFIG["handlers"]
    for name in ("info", "error"):
        assert handlers[name]["maxBytes"] == 10 * 1024 * 1024
        assert handlers[name]["backupCount"] == 5
```

- [ ] **Step 2: Run it and see it fail**

Run: `uv run pytest tests/test_logging_rotation.py -q --no-cov -p no:cacheprovider`
Expected: FAIL with `KeyError: 'maxBytes'`.

- [ ] **Step 3: Implement**

Add `"maxBytes": 10 * 1024 * 1024, "backupCount": 5` to both handler dicts. Leave the level logic as it is (Wave-5 constraints: "the log level is not changed").

- [ ] **Step 4: Run it and see it pass**

Run: `uv run pytest tests/test_logging_rotation.py -q --no-cov -p no:cacheprovider`
Expected: PASS.

- [ ] **Step 5: Document and commit**

In DEPLOYMENT.md "Wave 4 upgrade" part 3, add one line: the log files now rotate at 10 MB and keep 5 old files. Commit `__init__.py`, the test and DEPLOYMENT.md by name. In the wave-5 backlog, cut Robustness 4 down to the log-level half and mark it "owner".

---

## Part C: saved data

### Task 7: Object ids in pfiles: a shared id becomes two objects, and a huge id is ignored (backlog Data 2 and Data 3)

**Files:**
- Modify: `src/rom24/handler_pc.py:255-300` (`Pc.__init__` inventory load)
- Modify: `src/rom24/handler_item.py:933-951` (`Items.load`), `:1112-1135` (`load_inventory`)
- Modify: `src/rom24/db.py:116-137` (`_max_pfile_instance_id`)
- Test: `tests/gameplay/test_wave5_pfile_ids.py`

**Interfaces:**
- Produces: `Items.load(..., fresh_id: bool = False)`. With `fresh_id=True` and an id that is already live, the file is read into a new object with a new instance id (`instancer()`), its contents load the same way, and the new object is returned. With `fresh_id=False`, today's behavior stays.
- `Pc.__init__` passes `fresh_id=True` only for an id in `live_before` (live before this pfile began to load: another character's object, or a world object). An id this same pfile already loaded keeps today's "first holder keeps it" rule.
- `_max_pfile_instance_id` ignores an item file name with more than 18 digits, and logs a WARNING naming the file.

- [ ] **Step 1: Write the failing tests**

Make the pfiles with the real login and save code. Copy these helpers from `tests/gameplay/test_unique_player_ids.py` into the new file (copy; never import across test files): `_FakeSock`, `_type`, `_creation`, `_settle`, `_play`, `_enter_game`, `_saved`, `_write_saved`, `_make_saved_player`, `_log_in`, and the `logins` fixture. `booted_world` already points `settings.PLAYER_DIR` at a tmp dir (wave-4 Task 17); assert that in the fixture, so nothing is written into `src/data/players`. Use `handler_pc.pfile_dir(name)` for each pfile folder.

```python
SWORD = 3022  # midgaard.are "a long sword" (check the vnum in src/areas)


def _held_ids(ch):
    """Every object id ch holds: carried, worn, and inside carried containers."""
    ids = set(ch.inventory) | {i for i in ch.equipped.values() if i}
    for item_id in list(ids):
        ids |= set(getattr(instance.items[item_id], "inventory", []) or [])
    return ids


@pytest.fixture
def two_pfiles_at(logins):
    """A with a sword (carried, worn or in a bag), saved and logged out;
    B, saved and logged out, whose pfile lists A's sword id at the same
    place, with a copy of A's item file."""

    def make(where):
        _make_saved_player(logins, "Holda")
        _make_saved_player(logins, "Holdb")
        d = _log_in(logins, "Holda")
        if where == "in a bag":
            _play(d, "load obj 3032")  # a bag: check the vnum in src/areas
        _play(d, f"load obj {SWORD}")
        if where == "worn":
            _play(d, "wield sword")
        if where == "in a bag":
            _play(d, "put sword bag")
        _play(d, "save")
        _play(d, "quit")
        a = _saved("Holda")
        b = _saved("Holdb")
        for key in ("inventory", "equipped"):
            b[key] = a[key]
        _write_saved("Holdb", b)
        for folder in ("inventory", "equipment"):
            src = os.path.join(handler_pc.pfile_dir("Holda"), folder)
            dst = os.path.join(handler_pc.pfile_dir("Holdb"), folder)
            if os.path.isdir(src):
                shutil.copytree(src, dst, dirs_exist_ok=True)
        return "Holda", "Holdb"

    return make
```

The imp commands above need trust: either make Holda an immortal for setup, or put the objects on her with `spawn_item` from `tests/gameplay/helpers.py` before the save. Pick one and say which in the report. Check the real keys in the saved player.json (`_saved` returns the Pc dict) before you copy them: the names above (`inventory`, `equipped`) must match what `Pc.save` writes.

```python
@pytest.mark.parametrize("where", ["carried", "worn", "in a bag"])
def test_a_shared_id_gives_each_character_its_own_object(two_pfiles_at, logins, where, discord):
    a_name, b_name = two_pfiles_at(where)
    da = _log_in(logins, a_name)
    db_ = _log_in(logins, b_name)
    a_ids = _held_ids(da.character)
    b_ids = _held_ids(db_.character)
    assert a_ids.isdisjoint(b_ids)
    assert len(a_ids) == len(b_ids)
    assert sorted(instance.items[i].vnum for i in a_ids) == sorted(
        instance.items[i].vnum for i in b_ids
    )
    if where == "worn":
        assert any(db_.character.equipped.values())
    assert discord.drain() == []


def test_the_split_is_stable_over_two_saves_and_loads(two_pfiles_at, logins, discord):
    a_name, b_name = two_pfiles_at("in a bag")
    da = _log_in(logins, a_name)
    db_ = _log_in(logins, b_name)
    a_first, b_first = _held_ids(da.character), _held_ids(db_.character)
    _play(da, "quit")
    _play(db_, "quit")
    db_ = _log_in(logins, b_name)  # the other order this time
    da = _log_in(logins, a_name)
    assert _held_ids(db_.character) == b_first
    assert _held_ids(da.character) == a_first
    stale = os.path.join(handler_pc.pfile_dir(b_name), "inventory")
    assert not (set(os.listdir(stale)) & {f"{i}-item.json" for i in a_first})
    assert discord.drain() == []


def test_a_huge_item_id_is_ignored_at_boot(tmp_path, caplog):
    inv = tmp_path / "z" / "Zed" / "inventory"
    inv.mkdir(parents=True)
    (inv / ("9" * 245 + "-item.json")).write_text("{}")
    (inv / "1234-item.json").write_text("{}")
    assert db._max_pfile_instance_id(str(tmp_path)) == 1234
    assert "more than 18 digits" in caplog.text
```

- [ ] **Step 2: Run them and see them fail**

Run: `uv run pytest tests/gameplay/test_wave5_pfile_ids.py -q --no-cov -p no:cacheprovider`
Expected: the shared-id tests FAIL (B's held ids include A's; the log says "Instance ... already loaded!"), the stability test FAILS the same way, and the huge-id test FAILS (the 245-digit id is returned).

- [ ] **Step 3: Implement**

- `Items.load`: when `fresh_id` is set and the id is live, read the file as today, then give the object a new id before it is registered, so the live object is never replaced. Check how `instance.from_json` registers an object: if it registers under the saved id at decode time, decode into a fresh object without registering, then call `instancer()` and register. A nested content gets the same treatment through `load_inventory(..., fresh_id=True)`.
- `Pc.__init__`: for an id in `live_before`, call `Items.load(..., fresh_id=True)`, replace the id in `self.inventory`, and replace it in `self.equipped` too.
- The next save writes the new id's file. Check what happens to B's old `<shared>-item.json`: the save must not leave it behind to load again. If the save keeps stale files, delete only that one file, inside B's own pfile folder, through `handler_pc.pfile_dir`.
- Log one INFO line per split: `Pc.__init__: <name>'s item <old> is also <holder>'s; loaded as <new>.`
- `_max_pfile_instance_id`: skip a name with more than 18 digits, with `logger.warning("Ignoring item file %s: its id has more than 18 digits.", path)`.

- [ ] **Step 4: Run them and see them pass**

Run: `uv run pytest tests/gameplay/test_wave5_pfile_ids.py tests/gameplay/test_unique_player_ids.py -q --no-cov -p no:cacheprovider`
Expected: PASS.

- [ ] **Step 5: Verify and commit**

Full suite (three orders) and ty. Re-run the `persist` sweep (exit 0). Commit by name. Remove backlog Data 2 and Data 3 in the same commit, and add one line to DEPLOYMENT.md "Wave 4 upgrade" part 3 for the new INFO line.

### Task 8: A read-only scan for stale extra descriptions in pfiles (backlog Data 1)

**Files:**
- Create: `tools/pfile_scan.py`
- Test: `tests/tools/test_pfile_scan.py`

**Interfaces:**
- Produces: `uv run python -m tools.pfile_scan <player_dir>`. It prints three sections, each a list of `<pfile item path>  vnum <v>  <reason>` lines, then a count line. It exits 0. It writes nothing.
  - `OWN ENTRIES BEFORE A COPY`: an unmarked object file (no `"ed_own_only"` inside the Items object) whose index has extra descriptions, and whose list has entries before a tail whose keywords match the index's.
  - `NO INDEX COPY AT THE END`: an unmarked object file whose list does not end in the index's keywords.
  - `INDEX HAS NONE`: an unmarked object file whose index has no extra descriptions but whose list is not empty.
- It reads the object indexes the way the game does (the same parser the boot uses), without booting the world and without writing anything.

- [ ] **Step 1: Write the failing tests**

Build a tmp player dir with one object file per case (build each file with the real save code where you can, then edit its JSON in the tmp copy to make the case), plus one marked file and one clean unmarked file that must not be listed. Hash every file under the tmp dir before the scan.

```python
import hashlib
from pathlib import Path

from tools import pfile_scan


def tree_hash(root):
    h = hashlib.sha256()
    for path in sorted(Path(root).rglob("*")):
        h.update(str(path.relative_to(root)).encode())
        if path.is_file():
            h.update(path.read_bytes())
    return h.hexdigest()


def section_lines(out, title):
    """The lines under one section title, up to the next blank line."""
    lines = out.splitlines()
    start = lines.index(title) + 1
    end = lines.index("", start) if "" in lines[start:] else len(lines)
    return "\n".join(lines[start:end])


# scan_tree: a fixture that writes the five object files described above
# into tmp_path/<x>/<Name>/inventory/, and returns (tmp_path, expected),
# where expected is [(section title, file name), ...] for the three listed
# cases. Use real index vnums with and without extra descriptions (find
# them with a grep of src/areas for "E" entries), so the scan's index
# lookup is the real one.


def test_each_case_is_listed_once_and_nothing_else(scan_tree, capsys):
    root, expected = scan_tree
    before = tree_hash(root)
    pfile_scan.main([str(root)])
    out = capsys.readouterr().out
    for section, path in expected:
        assert path in section_lines(out, section)
    assert "clean-item.json" not in out
    assert "marked-item.json" not in out
    assert tree_hash(root) == before
```

- [ ] **Step 2: Run it and see it fail**

Run: `uv run pytest tests/tools/test_pfile_scan.py -q --no-cov -p no:cacheprovider`
Expected: FAIL with `ModuleNotFoundError: No module named 'tools.pfile_scan'`.

- [ ] **Step 3: Implement** the scan. Use `handler_item.split_index_tail`'s keyword rule for "a tail whose keywords match", so the scan and the load agree. Open every file read-only.

- [ ] **Step 4: Run it and see it pass**, then run it on a COPY of `src/data/players` in your scratchpad and put the output in your report.

- [ ] **Step 5: Document and commit.** Add to DEPLOYMENT.md "Wave 4 upgrade": run the scan read-only against the live players volume (a copy of it) before the rollout, and fix listed objects by hand as backlog Data 1 says. Move that hand-fix text from the backlog into DEPLOYMENT.md, and remove backlog Data 1. Commit by name.

---

## Part D: player text

### Task 9: Player text prints as typed everywhere (backlog Text 1)

**Files:**
- Modify: each call site the backlog lists (`handler_ch.py` show_char_to_char_0 near 305; `comm.bust_a_prompt`; the note read and list paths; `look <player>`; `do_smote.py` 26, 39, 70; `handler_pc.py` the wiznet log line near 1090 and snoop's line 1094-1096; `do_force.py` 36; `do_alias.py` 59, 65 and the alias list; echo, recho, zecho, gecho, pecho, prefix; `do_bamfin.py` and `do_bamfout.py` 18 and 24; `do_string.py` 48, 51 and 80 on; who, whois and score titles). Find each one by reading; the line numbers are from wave 4 and may have moved.
- Create: `tools/difftest/scenarios/player_text.py`
- Test: `tests/gameplay/test_wave5_player_text.py`

- [ ] **Step 1: Write the failing tests.** One parametrized test per path. Each sets the player text to `"a ]]b[[ c"`, runs the command that shows it, and asserts the output holds `"a ]]b[[ c"` exactly with `settings.COLOR_CODES` False. A second parameter set with COLOR_CODES True asserts the text is passed through unchanged (`terminal.as_typed` returns it as is).

- [ ] **Step 2: Run them and see them fail** (`uv run pytest tests/gameplay/test_wave5_player_text.py -q --no-cov -p no:cacheprovider`): each shows `"a ]b[ c"`.

- [ ] **Step 3: Implement.** Wrap each piece of player text in `terminal.as_typed(...)` where it is put into port text. Do not wrap port text or area text.

- [ ] **Step 4: Run them and see them pass.**

- [ ] **Step 5: Sweep.** Write `player_text.py` under the Diff Protocol: the same paths, with doubled and single brackets in each, seen by the actor and by a watcher. Run it, triage, fix, and commit the report. Remove backlog Text 1 and update the coverage ledger's "doubled brackets" row.

---

## Part E: the paths not yet swept

Tasks 10-12 each follow the Diff Protocol exactly, with the trace on. Each adds its rows to the coverage ledger and closes the "Not exercised yet" rows it covers.

### Task 10: Movement and object paths left over from wave 4
- New scenario `tools/difftest/scenarios/moves_more.py`:
  - pass door through a closed door (a mortal with the affect, and one without);
  - sneaking followers following their leader (the leader sneaking, and a follower sneaking);
  - an aggressive follower kept out of a ROOM_LAW room (move_char and do_enter);
  - GATE_BUGGY: seed until stock takes the 5% branch, and show its own text;
  - a portal to a private room (one occupant and two);
  - a cursed player at a portal.
- New scenario `tools/difftest/scenarios/objects_more.py`:
  - get with the carry-number limit ("you can't carry that many items");
  - give to a character with full hands, and to one carrying too much weight;
  - furniture in use ("appears to be using").
- Choose rooms, mobs and objects from the stock areas; cite the vnums in the scenario docstring.

### Task 11: Connection and help paths
- New scenario `tools/difftest/scenarios/connections.py`:
  - `sockets` while one connection sits at the name prompt and another at the password prompt (the port's `nanny.CharDummy` path);
  - `at <room> quit` by the imp, with a mortal in that room;
  - autoquit: a mortal idles with no input until the timer passes 30 (the void at 12, then the quit). Use `s.step(n)` in lockstep with an `rngcheck` every 60 passes;
  - the pager: `scroll` set low, a long help, then each pager answer stock reads (an empty line, `c`, and any other text).
- Extend `tools/difftest/scenarios/creation.py` with help at the creation prompts: help at the race prompt (a race name, and an unknown word), and `help <group>` while customizing.

### Task 12: The mortal commands no sweep types yet
- A machine audit of stock interp.c cmd_table against the scenarios found 17 mortal entries never typed: `bug`, `typo`, `consider`, `combine`, `compact`, `noloot`, `nosummon`, `outfit`, `murder`, `murde`, `gain`, `rent`, `alia`, `delet`, `qui`, `bs` and `'`. Re-run that audit first, as a test in `tests/tools/test_sweep_command_audit.py`: it parses cmd_table and fails while any entry below LEVEL_IMMORTAL is never typed as a scenario step. The test is the gate: it must pass at the end of this task.
- New scenario `tools/difftest/scenarios/mortal_more.py`:
  - `consider` against mobs at every level gap the stock function tests (act_info.c do_consider), and a player;
  - `gain` at a trainer and away from one: `list`, `convert`, `points`, a group, a skill, too few trains, already known;
  - `combine` and `compact` on, with an inventory and a room that show the difference, and off again;
  - `noloot` and `nosummon` on and off, with a summon attempt and a corpse loot attempt by a second player;
  - `outfit` at level 1 (nothing worn, then all worn) and at a level above stock's limit;
  - `murder` on a mob, on a player, and the `murde` guard;
  - `rent`, `alia`, `delet`, `qui`: each stock refusal text;
  - `bs` (it must run do_backstab);
  - `'` as say;
  - `bug` and `typo`: the reply text, and the line each writes. Compare stock's `bugs.txt` and `typos.txt` with the port's `bug.txt` and `typo.txt` (Wave-5 constraints ruling), reading them from each server's own working directory (`s.files`).

---

## Diff Protocol (Tasks 2 and 9-12 follow it exactly)

1. **Scenario.** Write `tools/difftest/scenarios/<name>.py`. Start every scenario with `s.seed(<fixed n>)` after login. Reseed at each independent section, so one drift does not hide every later difference.
2. **Run** `uv run python -m tools.difftest run <name> --report docs/superpowers/audits/<report name>` (Wave-5 constraints give the name). The trace is on unless you pass `--no-trace`; never pass it in a committed run.
3. **Triage every diff hunk, every RNG TRACE hunk and every DRIFT START.** Take the first one first; later hunks often follow from it. Classify each one:
   - `DIVERGENCE`: the port is wrong. Fix it test-first (step 4). Cite the stock file:line.
   - `PORT-DESIGN`: a Global Constraints ruling covers it. Add an `Allow` that quotes that ruling. Never for a trace hunk.
   - `STOCK-BUILD`: a harness patch or a 64-bit C fault caused it. Document it in `tools/stock_c/README.md`.
   - `DEFERRED`: the fix is a missing system of more than about 150 lines. Add it to `docs/superpowers/plans/2026-10-13-parity-wave-6-backlog.md` with a size estimate, and add an `Allow` that names the backlog item (never for a trace hunk).

   Write one row per hunk in the report's triage table. Write no templated reasons.
4. **Fix.** Each DIVERGENCE gets a pure-Python test in `tests/gameplay/test_diff_<name>.py` that fails on the old port code. Then fix the code against stock.
5. **Re-run until the report has no untriaged hunk and no unexplained drift.** Commit the final report.
6. **Verify.** Run the full suite (three orders) and ty. Commit fixes in small groups.
7. **Prove the branches you claim.** For every branch your report says the sweep covered, find that branch's own output text in the transcript, not an early-return message ("They aren't playing.", "You can't find them.", "Target not found.", and so on). Then, with a wrapper port process, plant one divergence in at least three of the claimed branches and show the sweep reports each one. List the planted branches in the report.

A stock behavior that the port lacks entirely, and that is under about 150 lines, is a DIVERGENCE. Implement it.

---

## Final steps (controller)
- Re-run all scenarios on HEAD with the trace on. Every report must exit 0 or be a recorded DEFERRED exit 1.
- Run a whole-branch review on the most capable model. Then run one fix wave and one re-review.
- Record the rulings in the ledger, and report them to the owner, with any new deploy notes.
- Fast-forward `parity/wave-5` into local `master`. Never push.
- Write the wave-6 plan from the wave-6 backlog if it has items. If it has none, report that stock parity is complete, and propose the Phase 2 extension-platform spec to the owner for approval.
