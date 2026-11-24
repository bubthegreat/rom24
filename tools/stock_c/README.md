# Stock ROM 2.4b6 C build kit

This kit builds the stock ROM 2.4b6 C server, adds the differential-harness
hooks, and boots it locally. It is the C half of the differential harness:
stock C and the Python port run side by side, one game-loop pass at a time,
with the same random numbers.

Only the patches and the scripts live in git. The build, the stock sources
and the stock area files never get committed. The build lives in
`.superpowers/stock_c/`, which git ignores.

## Build

```sh
uv run python tools/stock_c/build.py            # prints .superpowers/stock_c/src/rom
uv run python tools/stock_c/build.py --out DIR  # build somewhere else
```

`build.py` does four things:

1. It deletes the output dir. It refuses when the dir is not empty and has
   no `.stock_c_build` marker, so it never deletes a dir it did not make.
2. It copies `.superpowers/ref/rom24b6/{src,area,player,gods,log,doc}` into
   the output dir. The reference tree is only read.
3. It applies `patches/*.patch` in name order with `patch -p1`.
4. It runs `make -j<cpus> PROF="-O -g -no-pie"` in `src/`. Stock's
   `PROF` is `-O -g`. The fixed load address (`-no-pie`) lets a return
   address in the RNG trace resolve with `addr2line -f -e src/rom
   <address>` (see "RNG trace" below). No frame pointer is needed: on
   x86-64, `__builtin_return_address(0)` works without one. Wave 5 Task 2
   checked this: a boot trace built with and without
   `-fno-omit-frame-pointer` (both `-no-pie`) has the same draws, and
   addr2line names the same function and line for every one of them.
   Without `-no-pie`, addr2line names none. Fewer flags move less of
   stock's undefined behavior.

The binary path is the only line on stdout. Patch and make output go to
stderr. Each run starts from a fresh copy, so running it twice is safe.

Needs: gcc 13, make, patch, and libcrypt (`-lcrypt`).

The patches keep stock's trailing whitespace in their context lines.
`build.py` applies them with `--ignore-whitespace`, so an editor or a hook
that strips trailing whitespace does not break them. It also passes
`--fuzz=0`: every context line must match, so a drifted reference tree
fails loudly. It never puts a hunk in the wrong place.

## Patches

### 0001-modern-gcc.patch

This is the smallest change that lets gcc 13 build stock. It changes no
game behavior.

- `tables.h`: the `/* game tables */` and `/* flag tables */` extern blocks
  move below the struct definitions. gcc 13 rejects an array of an
  incomplete struct type.
- `comm.c` 174-180, in `#if defined(linux)`: the `close`, `gettimeofday`,
  `read`, `select`, `socket` and `write` prototypes are commented out. They
  clash with the system headers.
- `Makefile`: `C_FLAGS = -fcommon -w $(PROF) $(NOCRYPT)`,
  `L_FLAGS = $(PROF) -fcommon`, and the link adds `-lcrypt`.

### 0002-harness.patch

This adds only the harness hooks below. Each one runs only when
`ROM_HARNESS` is set, or only when the lockstep socket is open (which needs
`ROM_HARNESS`). The only line that runs either way is the counter
`rng_calls++` in `number_mm()`. Nothing reads it unless the harness is on.

With `ROM_HARNESS` unset, the command table and the game loop act exactly
as stock. The two harness entries stay in `cmd_table` with empty names, so
the first one ends every table loop. One stock path reads that entry:
when no command matches a word (a social or a typo), `interpret`
(interp.c 421-441) still reads the log level of the entry where its search
stopped. In stock that entry is the terminator, which is `LOG_NORMAL`. The
harness entries are `LOG_NORMAL` too, so `log all`, `PLR_LOG` and snoop
still show the word. `test_without_rom_harness_unmatched_words_still_log`
pins this.

Files: `comm.c` (main, game_loop_unix, init_descriptor, the lockstep
socket), `db.c` (init_mm, number_mm, the two commands), `interp.c` and
`interp.h` (the two command entries).

### 0003-rngtrace.patch

This adds the RNG draw trace (parity wave 5 Task 1). It changes no draw
and no result. Only `db.c` changes:

- The seven RNG functions keep their stock bodies under static names
  (`rng_number_fuzzy`, `rng_number_range`, `rng_number_percent`,
  `rng_number_door`, `rng_number_bits`, `rng_number_mm`, `rng_dice`).
  The bodies still call the public `number_mm`, `number_range` and
  `number_bits`, as stock's do.
- The public `number_mm`, `number_range`, `number_percent`,
  `number_door`, `number_bits`, `dice` and `number_fuzzy` follow `dice`.
  Each one runs its body. While the trace file is open, it also counts
  the depth of RNG calls and writes the outer draw's line (below). They
  are `noinline`, so `__builtin_return_address(0)` is the address in the
  game function that called them.
- `init_mm` opens the trace before it seeds, under `ROM_HARNESS`, when
  `ROM_RNGTRACE` is set and not empty. It opens the file with
  `fopen(..., "w")` and makes it line-buffered (`setvbuf(..., _IOLBF,
  0)`), so every line of a pass is in the file before the pass is acked.
  A file that cannot be opened stops the server (`exit(1)`).

With `ROM_RNGTRACE` unset, each public function checks one pointer and
runs its stock body.

The seven public functions are written out one by one, not made with a C
macro. The port wraps its seven bodies with one Python decorator
(`_traced` in `src/rom24/game_utils.py`), but C stays as it is: a macro
would hide the stock bodies, and this patch's diff against stock db.c is
meant to be read as plain stock code.

### No 64-bit patch

The 64-bit sanity session (`test_a_64bit_sanity_session`) found no crash.
A level-5 mortal can `look`, `kill` a Midgaard mob through 20 lockstep
passes, `flee`, `recall`, `save` and `quit`, and the server stays up. So
there is no 64-bit patch. If a later session finds a real 64-bit crash in
normal play, fix only that crash in `0004-64bit.patch`, cite the stock
line, and list it here as a stock-build fix, not a behavior change.

### Build-dependent behavior (not patched)

These stock paths read memory outside an array. What they do depends on
how this build lays out its data, so a sweep hunk on them is
`STOCK-BUILD`. No patch changes them: the harness compares stock as it is.

- **Sector -1 moves** (wave 4 Task 15, `doors_moves`). Two stock rooms
  have sector -1: immort.are 1221 and sewer.are 7426. `move_char`
  (act_move.c 168-169) adds `movement_loss[UMIN(SECT_MAX-1, sector)]`
  for both rooms. UMIN does not stop a negative index, so stock reads
  `movement_loss[-1]`. In this build that is the two bytes just before
  the array in `.rodata` (`objdump -s -j .rodata` at `movement_loss - 2`).
  The value depends on how the build lays out `.rodata`:
  - Wave 4 built with patches 0001 and 0002 only. There the two bytes
    were the top half of a switch jump-table entry, `0xfffa`, so -6. A
    move between a city or field room (loss 2) and a sector -1 room then
    cost (2 - 6) / 2 = -2: the player gained 2 move points. The four
    `doors_moves` hunks (202 against 199 move points) were STOCK-BUILD.
  - Wave 5 Task 1 added `0003-rngtrace.patch`. Its new db.c code moves
    the array (from 0x78390 to 0x78400 at `-O -g`), and the two bytes
    are now alignment padding, `0x0000`, so 0. A move between a loss-2
    room and a sector -1 room now costs (2 + 0) / 2 = 1.
  - It is the patch, not the flags, that moved the padding. Task 1's
    report blamed `-fno-omit-frame-pointer -no-pie`; Task 2 built all
    four mixes of those two flags. With 0001 and 0002 only, each of
    `-O -g`, `-O -g -no-pie` and `-O -g -fno-omit-frame-pointer -no-pie`
    reads `0xfffa`. With 0003 as well, all four mixes read `0x0000`.

  The Allow for these hunks (tools/difftest/allowlist.py, doors_moves)
  matches any stock move total, with the port's exact 199, on the four
  sector -1 report steps only (doors_moves labels them `Walker: report
  (sector -1)`). So it does not depend on the value a build reads. In
  the current build stock also says 199, and the Allow matches no hunk.

  The port follows the Global Constraints ruling "Out-of-range sector": a
  negative sector counts as SECT_INSIDE (loss 1), so the move from a
  loss-2 room costs (2 + 1) / 2 = 1 (handler_ch.py `_sector_loss`). A
  sector above the table keeps stock's UMIN clamp to desert in both. Any
  diff hunk on these moves is STOCK-BUILD. Check the value in the current
  build before you write an Allow for one.

## Run

```python
run.start(port, workdir, seed, epoch, lockstep_port, rng_trace=None) -> subprocess.Popen
```

`start()` lays out `workdir` and starts the server. The caller owns the
process: kill it and wait for it when done.

```
workdir/area/      a copy of the build's area/ (the server's cwd)
workdir/player/    pfiles (stock PLAYER_DIR "../player/")
workdir/gods/      immortal logs (stock GOD_DIR "../gods/")
workdir/log/
workdir/src/rom    a copy of the binary, run as ../src/rom <port>
workdir/rom.log    the server's stdout and stderr
```

`workdir/gods/` must exist. Stock `save_char_obj` (save.c 119-133) writes
`../gods/<Name>` for an immortal and calls `fprintf` on the result without
a NULL check, so an imp's `save` crashes without that dir.

The environment is:

```
ROM_HARNESS=1 ROM_SEED=<seed> ROM_EPOCH=<epoch> ROM_LOCKSTEP_PORT=<lockstep_port> TZ=UTC
```

- A `None` argument leaves that one variable out. With no
  `lockstep_port`, the server runs in real time (four passes a second).
- `TZ=UTC` fixes what `ctime()` prints (the boot time and the log lines).
- `start(..., rng_trace=<path>)` adds `ROM_RNGTRACE=<path>` (made
  absolute: the server's cwd is `workdir/area`).
- `start(..., harness=False)` sets none of the `ROM_*` variables. That is
  plain stock.
- Inherited `ROM_*` variables are always dropped first.

As a script:

```sh
uv run python tools/stock_c/run.py --port 4100 --workdir /tmp/stock \
    [--seed 7] [--epoch 1700000000] [--lockstep-port 4101] [--no-harness] \
    [--rng-trace /tmp/stock/rngtrace.txt]
```

## Harness switches

| Variable | Effect when `ROM_HARNESS` is set |
|---|---|
| `ROM_HARNESS` | Any value turns the harness on. Unset means stock. |
| `ROM_SEED` | `init_mm` (start of `boot_db`) calls `srandom(atoi(ROM_SEED))` in place of `srandom(time(NULL)^getpid())`, and sets the RNG call counter to 0. |
| `ROM_EPOCH` | Turns on the virtual clock (below). |
| `ROM_LOCKSTEP_PORT` | Turns on lockstep mode (below). |
| `ROM_RNGTRACE` | `init_mm` opens this file and writes the RNG draw trace there (below). Unset or empty: no trace. |

Without `ROM_HARNESS`, the other four variables do nothing.

## RNG trace

`rngstat` counts draws. The trace shows each one, so a wrong bound or a
wrong RNG function shows even when the count agrees. Stock writes it under
`ROM_HARNESS` with `ROM_RNGTRACE=<file>` (0003-rngtrace.patch). The port
writes the same lines under `PYROM_HARNESS=1` with
`PYROM_RNG_TRACE=<file>` (`rom24.rng_trace`, opened in
`comm.harness_init` before `boot_db`). Both files are open before the
boot's first draw, so a trace holds every draw since `ROM_SEED`.

Each line is one OUTERMOST draw, the one game code made:

```
<op> <a> <b> <result> <n> <caller>
```

- `op` is one of `mm`, `range`, `percent`, `door`, `bits`, `dice`,
  `fuzzy` (`number_mm`, `number_range`, `number_percent`, `number_door`,
  `number_bits`, `dice`, `number_fuzzy`).
- `a` and `b` are the arguments as the caller passed them, in decimal, or
  `-` where the function takes fewer: `range from to`, `dice number
  size`, `bits width -`, `fuzzy number -`, `percent - -`, `door - -`,
  `mm - -`.
- `result` is the return value, in decimal.
- `n` is how many `number_mm()` calls the draw made. A draw that needs no
  number_mm (`number_range(5, 5)`, `dice(n, 1)`) still writes a line,
  with `n` 0. A draw made inside another RNG function (dice's
  `number_range` calls, number_fuzzy's `number_bits`, and every
  `number_mm` inside them) writes no line of its own. It adds to the
  outer line's `n`. So the sum of `n` over a trace is the `rngstat`
  count for the same draws.
- `caller` is, on stock, the return address in hex (`0x...`); on the
  port, the calling Python function's name. Callers are never compared.
  `addr2line -f -e src/rom <address>` names stock's caller (the build is
  `-no-pie`, so the address is the address in the file).

`tools/difftest` gives each server a trace file in its workdir
(`rngtrace.txt`; a restart writes `rngtrace.2.txt`). Each `rngcheck`
compares the two traces from the last check up to now: op, `a`, `b`,
`result` and `n`, line by line, and the line count. The first line that
differs is an `RNG TRACE` hunk, with up to five lines on each side of it,
the step and pass that wrote it, and stock's callers resolved with one
`addr2line` call. `--no-trace` turns the traces off.

No Allow covers a trace hunk (wave-5 Global Constraints, "Trace hunks
are never allowed"). Each one is fixed by making the port call the same
RNG function, with the same arguments, in the same order, as stock. A
trace hunk is STOCK-BUILD only when a stock-side fault causes it, and
then it is written here, under "Build-dependent behavior".

## Lockstep protocol

The Python port (`PYROM_HARNESS=1`) must speak this same protocol.

1. **Listen.** The server listens on `127.0.0.1:<ROM_LOCKSTEP_PORT>`. C opens
   this socket right after the game port, before `boot_db`. A controller
   can connect as soon as it gets in, and the game port is open by then.
2. **Accept.** After boot, before its first pass, the server accepts
   exactly one controller connection. It blocks until the controller
   connects. It accepts no second controller.
3. **One byte, one pass.** Each byte the controller sends runs exactly one
   game-loop pass. The server reads one byte, then runs the pass:
   - poll every socket (`select` with a zero timeout);
   - accept one new connection, if one is waiting;
   - drop sockets with an error;
   - input: each descriptor runs at most one line (stock `wait` and
     `daze` rules apply);
   - `update_handler()`;
   - output: each descriptor with output gets it, then its prompt.
4. **Ack.** After the output pass, the server writes back the same byte it
   read. There is no sleep in lockstep mode.
5. **Pipelining.** The controller may send N bytes at once. The server runs
   N passes and writes N acks, in order, one per pass.
6. **Shutdown.** When the controller closes its socket, the server stops at
   the top of the next pass and exits with status 0. In C, `rom.log` then
   says `Lockstep: controller closed; shutting down.`
7. **Output before the ack.** In lockstep mode each player socket gets
   `TCP_NODELAY`, so all output from a pass is sent before that pass's ack.
   A controller should still read player output with a short timeout.

### Virtual clock

```
current_time = ROM_EPOCH + passes / PULSE_PER_SECOND
```

- `passes` counts completed passes. `PULSE_PER_SECOND` is 4. The division
  is integer division.
- At boot (`boot_db`, which sets `time_info` and the weather),
  `current_time = ROM_EPOCH`.
- During the pass that the k-th control byte runs (k = 1, 2, 3, ...),
  `current_time = ROM_EPOCH + (k - 1) / 4`.
- C sets it in `main()` before `boot_db`, at the start of `game_loop_unix`,
  and at the end of each pass, where stock calls `gettimeofday`.
- The clock works without lockstep too. Then the passes come in real time.

### Stock timing to expect

These are stock behaviors. The port must match them, and a controller
must allow for them.

- **A new connection takes two passes to greet.** The pass that accepts a
  socket polls before the accept, so the socket is not yet in `out_set`.
  The greeting goes out in the next pass (comm.c `game_loop_unix`
  659-850).
- **A line runs in the first pass after it arrives**, unless the character
  is in a wait state.
- **`save` sets a wait state of 48 passes** (`4 * PULSE_VIOLENCE`,
  act_comm.c 1456), so the next command waits that long.
- **A combat round is 12 passes** (`PULSE_VIOLENCE`).
- **Blank lines that arrive together count as one.** `read_from_buffer`
  (comm.c 1203-1206) skips every newline after a line. Send the second
  empty line only after the reply to the first one.

## Harness commands

Both commands are level 60 (`ML`), `POS_DEAD` and `LOG_NORMAL`, with
`show = 1`, so `wizhelp` lists them. They sit at the end of `cmd_table`,
just before the terminating empty entry, so no stock abbreviation changes.
With `ROM_HARNESS` unset, their names are empty strings. The first one
then reads as the end of the table, and the commands do not exist.

The log level is part of the contract. The brief said `LOG_NEVER`; the
controller ruled `LOG_NORMAL` (fix round 1), because with the harness off
the empty `rngseed` entry is where `interpret` stops for an unmatched
word, and stock reads `LOG_NORMAL` there. So with the harness on,
`rngseed` and `rngstat` are logged and snooped like any normal command.
The port's harness commands must log the same way. The port's
`interpret` must also log an unmatched word under `log all`, as stock's
terminator does.

The exact bytes, from stock `interpret`:

- `logline` is the whole line `interpret` gets (after alias expansion),
  with its leading spaces cut (interp.c 378-402), for example
  `rngseed 5`. A `LOG_NEVER` command
  empties it (interp.c 435-436). A frozen character's line returns
  before this point, so it is neither logged nor snooped.
- Under `log all`, `PLR_LOG` or a `LOG_ALWAYS` command, the server logs
  `Log <name>: <logline>` (interp.c 442). In C, rom.log gets
  `<ctime> :: Log Harnessimp: rngstat`.
- A snooper receives exactly `"% "` + logline + `"\n\r"`
  (interp.c 447-452), for example `% rngstat\n\r`. This happens for every
  line, matched or not, before the command or social runs.

| Command | Effect | Output |
|---|---|---|
| `rngseed <n>` | `srandom(n)`, with `n` parsed by C `atoi`. The call counter is set to 0. | None. Only the prompt follows. |
| `rngstat` | Reports the counter. | `RNG calls: <count>\n\r` |

`<count>` is a decimal number. It is the number of `number_mm()` calls
since the last seed: `ROM_SEED` at boot, or the last `rngseed`. Every stock
RNG helper draws through `number_mm()`: `number_fuzzy`, `number_range`,
`number_percent`, `number_door`, `number_bits` and `dice` (db.c 2938-3098).
The harness always sends a plain non-negative decimal `n` below 2^31.

## Making an imp

Stock pfiles are text. To make an immortal implementor:

1. Create a character through the nanny, then `quit`. That saves
   `workdir/player/<Name>`.
2. Change its `Levl <n>` line to `Levl 60`.
3. Log back in. An immortal reads the `imotd`, then the `motd`.

ROM 2.4b6 has no security field. `fread_char` (save.c 727) reads no `Sec`
key. Trust (`Tru`) is optional: with no `Tru` line, trust is 0 and
`get_trust` uses the level. So `Levl 60` alone is enough.

## Tests

`tests/tools/test_stock_c.py` boots the real server. Each test carries
`@pytest.mark.stock_c` and skips when the build is missing, so the normal
suite and CI stay green with no C build. Each server runs in a pytest tmp
dir and is killed at teardown.
