# Stock ROM Parity — Wave 5 Backlog

Items found during wave 4 (`docs/superpowers/plans/2026-10-12-parity-wave-4.md`) and left for wave 5. The behavioral authority is stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`). Each item names the task that found it. The wave-4 differential sweeps (Tasks 9-17) add their DEFERRED items here.

## Robustness

1. **`select()` fails once a file descriptor reaches 1024** (wave 4 Task 4 re-review; `src/rom24/miniboa/asyncio.py:329-333`).
   - `select.select` raises ValueError for any fd of 1024 or above. ValueError is not an OSError, so `except select.error` does not catch it. Every poll would then raise, and the boundary breaker would halt the server.
   - MAX_CONNECTIONS is 1000. That leaves about 23 fds for everything else: log files, pfile writes and the listener.
   - Stock ROM uses select too, but its FD_SETSIZE has the same 1024 limit, and it has no 1000-connection setting.
   - Fix: switch miniboa's poll to `selectors.DefaultSelector` (epoll on Linux). Or lower MAX_CONNECTIONS to leave headroom.
   - Size: about 40 lines in asyncio.py, plus a test that opens a socket on an fd above 1024 (raise RLIMIT_NOFILE in the test).

2. **Appending to a large send queue copies the whole queue** (wave 4 Task 4 round-2 re-review; `src/rom24/miniboa/telnet.py:225` `send()`).
   - `self.send_buffer += text` copies the whole pending string on every append. At 16 MB queued, one 300-byte message costs about 5 ms; building 16 MB from 300-byte messages costs about 127 s of CPU in total.
   - The queue grows that large only for a client that stops reading while game output (channels, other players) keeps arriving. Wave-4 backlog item 31 ruled "no output cap", so nothing bounds it.
   - Fix options: a list-of-chunks send buffer (changes the `send_buffer` str contract that `process_output` and tests use), or adopt stock's bound — write_to_buffer closes the socket with "Buffer overflow. Closing." once one pass's output reaches 32000 bytes (comm.c 1483-1495) — which would also revisit item 31.
   - Size: about 30 lines plus tests either way.

3. **In real time, a lost link closes between passes** (wave 4 whole-branch review, Minor 2; `src/rom24/pyom.py` `on_disconnect`, called from miniboa's `TelnetServer.poll`).
   - What happens. miniboa polls several times a pulse. When a client hangs up, the next poll calls `on_disconnect`, and that closes the link at once, between two passes. `fcommand` is still set from the last pass, so write_to_buffer adds no leading line break. So anyone who typed a command in the last pulse sees the line on the prompt line: "<20hp 100m 100mv> Revb has lost his link."
   - Repro (the review's, on a real-time server with real sockets): two players in one room. One types a command, then the other hangs up within the same pulse. The first player sees "Revb has lost his link." after the prompt, on the same line. The review saw it 6 times out of 6.
   - Stock. Stock closes a failed read inside the input pass, in descriptor-list order (comm.c 739-746). The input pass resets each descriptor's `fcommand` as it reaches it (comm.c 733), and write_to_buffer adds the leading line break only when `fcommand` is false (comm.c 1471). So only a listener that comes after the closing descriptor in the list (its `fcommand` is not reset yet) and that typed a command in the last pass sees the line without a break.
   - Suggested fix. Let `on_disconnect` leave a descriptor that is still in `merc.descriptor_list` to the next `process_input` pass, which already closes an inactive descriptor in list order (comm.py:62-72). `on_disconnect` would then close only a descriptor that is no longer listed.
   - Size: about 10 lines, plus a real-socket test of the prompt line. The I2 timer-reset tests (tests/gameplay/test_diff_fight_events.py) cover both close paths and must still pass.

4. **The prod log level is never applied, and the log files never rotate** (wave 4 final fix wave and its re-review; `src/rom24/__init__.py` 17 and 59-80).
   - The k8s ConfigMaps set `PYROM_LOG_LEVEL` (prod: WARNING). No code reads it. The code reads `ROM24_LOGGING_LEVEL`, and with that unset it logs at DEBUG. So every environment logs at DEBUG today.
   - The `info` and `error` handlers are `RotatingFileHandler`s with no `maxBytes`, so `~/.rom24/info.log` and the error log never rotate. At DEBUG, in a container, the file grows until the pod restarts.
   - Fix options: read `PYROM_LOG_LEVEL` as a fallback for `ROM24_LOGGING_LEVEL` (this changes prod to WARNING and hides the wave-4 INFO repair lines, so the owner decides when), and give both file handlers a `maxBytes` and a `backupCount`. The k8s side is the owner's.
   - Not a parity item: stock writes its log to stderr only. Size: about 6 lines plus a test.

## Data

1. **An area change to an object's extra-description keywords can leave a stale copy on carried objects** (wave 4 Task 5 fix rounds 2 and 3; `handler_item.split_index_tail` and `Items._read_from_pfile`).
   - **Background.** Every port version before wave 4 saved, with each object in a pfile, a copy of its index's extra descriptions at the end of the object's list. These are "old" (unmarked) object files. Wave 4 saves only the object's own entries and marks the file with `"ed_own_only": true`. A load of a marked file always adds the index's current list, so marked files are never affected. The hazard is only for unmarked files: those not yet saved by wave-4 code, and those the load could not split (below), which stay unmarked.
   - **How a load splits an unmarked list.** The last N entries (N = the index's count) are the index's copy when their keywords equal the index's, in order. When other entries come before them, the copy's text must also equal the index's current text, ignoring trailing whitespace. A split list loads as its own entries (reversed, as stock does) plus a fresh copy of the index's list, and its next save is marked. A list that cannot be split is kept whole, in the file's order, gets no copy, logs a warning, and is saved whole and unmarked; so it warns on every load.
   - **What each area change does to an unmarked object** (checked with in-memory index changes on vnum 3702):
     - *Renamed keyword* (index `[sword]` becomes `[blade]`): no split. Warning on each load. The stale "sword" copy stays, shown as if it were the object's own; "blade" never shows.
     - *Added keyword* (`[sword]` becomes `[sword, hilt]`): no split. Warning on each load. "hilt" never shows.
     - *Reordered keywords* (`[sword, blade]` becomes `[blade, sword]`): no split. Warning on each load.
     - *Removed keyword, not the last* (`[blade, sword]` becomes `[sword]`): the copy "sword" still splits off when its text is unchanged. NO warning. The stale "blade" is kept as the object's own and saved in a marked file, so it stays for good. (If the "sword" text changed too, there is no split and a warning.)
     - *Removed last keyword* (`[sword, blade]` becomes `[sword]`): no split. Warning on each load.
     - *Every keyword removed* (`[sword]` becomes `[]`): NO warning. The stale copy is kept as the object's own and saved in a marked file, for good.
     - *Text changed, keyword kept*: an object with no own entries is refreshed with the new text (no warning; this is the common case). An object with own entries before the copy cannot be split: warning on each load, and the old text stays.
   - **Which objects warn.** Only those whose list cannot be split. The log line is "Fread_obj: object <id> (vnum <vnum>) has extra descriptions [...] that do not end in a copy of its index's [...] ...; keeping them and adding no index copy." Objects hit by a removed keyword (not the last) or by removing every keyword do NOT warn, so searching the log does not find them all.
   - **Hand fix**, for one object:
     - Edit only while the character is offline. A saving character overwrites the file.
     - The file is `<PLAYER_DIR>/<first letter>/<Name>/inventory/<id>-item.json`.
     - Inside the `"__class__/rom24.handler_item.Items"` object, next to `extra_descr`, keep only the object's own entries in `extra_descr` and add `"ed_own_only": true`. The next load then adds the index's current list.
     - Put the marker inside that object. A marker at the top level of the JSON is ignored. The file then reads as unmarked, and an own entry that carries the index's keyword is taken for the copy and its text replaced.
   - **What was checked.** "No current pfile triggers this" was checked only against the repo's pfiles (`src/data/players`: all 10 objects with extra descriptions split cleanly, and `test_audit_save_fuzz.py` asserts no warning). The live server's pfiles were not checked.
   - **Recommendation.** Before deploying wave 4, and again after any area change to extra-description keywords that ships before every pfile has been saved by wave-4 code, scan the live pfiles (read only) against the current areas:
     - unmarked object files (no `"ed_own_only"` inside the Items object) whose index has extra descriptions and that have entries before a tail whose keywords match the index. These are objects with own entries, and also how a stale entry left by a removed keyword looks. They warn only when the copy's text differs from the index's current text; otherwise they load silently. Check each by hand.
     - unmarked object files whose list does not end in the index's keywords at all. These warn on each load and keep the stale copy.
     - unmarked object files whose index has NO extra descriptions but whose list is not empty. This is how "every keyword removed" looks; it does not warn.
   - **Residual risk the scan cannot find.** A list made only of own entries that carry the index's keywords, in order, with no index copy (an object created before its index gained those entries) is taken for the copy on its first load, and its own text is replaced. Copies can also differ from today's index by more than whitespace (the 3162 map in Bub and Ztestchar does): an object with only the copy still refreshes, but one with own entries before such a copy warns and keeps the old text.

2. **Two pfiles that hold the same object id both keep it** (wave 4 Task 17 review; `src/rom24/handler_pc.py` 260-300, `src/rom24/handler_item.py` `Items.load` 949-951).
   - **How it happens.** The port saves each carried object under its instance id (`<PLAYER_DIR>/<x>/<Name>/inventory/<id>-item.json`). Two pfiles can hold the same id: a crash between two saves (a "crash dupe": the object moved from A to B, B saved, A did not), or data the instance-id bug fixed in Task 17 (2ad67ae) left behind.
   - **What the port does.** A logs in first, and its object loads. When B logs in, `Items.load` finds the id already live, logs "Instance <id> of item already loaded!" and returns None. `Pc.__init__` keeps the id in B's inventory list anyway (it drops an id only when the load raises ValueError). So both characters list the one live object. The reviewer's repro shows `A inv [849490] B inv [849490]`. Moving it from one leaves a stale id in the other, and the next save of the other writes it back.
   - **Stock.** No ids: fread_obj makes a new object for each pfile, so each character has its own copy (a dupe, but no shared object).
   - **Fix options.** On load, give a pfile object whose id is already live a fresh id (as stock makes a new object), or drop it from the second inventory with a log line for an immortal to look at. Either way, test both login orders and an object nested in a container.
   - **Size.** About 30 lines in `Pc.__init__` and `Items.load_inventory`, plus tests.

3. **A huge object id in a pfile name can push the id counter past the filename limit** (wave 4 Task 17 round-1 re-review; `src/rom24/db.py` 116-137, `src/rom24/handler_item.py` `save` near line 885).
   - The boot raises the instance-id counter above every id in a pfile's `<id>-item.json` names. A hand-made or corrupted name of 245 nines is accepted, and the next id needs a 256-byte file name, so the next `open()` of an item file raises `OSError: [Errno 36] File name too long`. `save` has no guard around that `open()`, so any later carried-object save can crash.
   - Players cannot make such a name; only a hand edit or disk corruption can. The boot itself does not crash.
   - Fix: ignore (and log) item-file ids above a sane bound at boot, for example ids with more than 18 digits, and keep the counter within that bound.
   - Size: about 10 lines plus a test.

## Text

1. **Doubled brackets in player text outside act's $t / $T still print as one** (wave 4 Task 12; `src/rom24/miniboa/terminal.py` `as_typed`, `src/rom24/miniboa/colors.py` `stock_text`).
   - **Background.** The port's own strings write a literal "[" or "]" as "[[" or "]]", and the colour pass reads those escapes as one bracket. Colour codes are off by default (`settings.COLOR_CODES`; Global Constraints "Colour codes", ruled 2026-10-13), so the pass now reads only those two escapes. Stock has no escapes: "]]" and "[[" that a player types print as two brackets.
   - **Fixed in Task 12.** Player text that goes into act as $t or $T (say, emote, pmote, tell, reply, yell, shout, gtell, immtalk, the channels' listener lines, poofin and poofout), the channels' "You <verb> '...'" lines, and the kept tells that `replay` shows all pass through `terminal.as_typed`, so they print as typed.
   - **Still open.** Other places where player-set text joins port text, and is sent with `send` or `page_to_char` or used as an act format, still lose a doubled bracket:
     - titles: `who`, `whois`, `score`, and the room look (`handler_ch.py` show_char_to_char_0, `buf += victim.title`, about line 305);
     - the prompt string (`comm.bust_a_prompt`);
     - note subjects and text (`note read`, `note list`);
     - a player's description (`look <player>`);
     - `smote` (`do_smote.py` lines 26, 39 and 70: the text goes out with `send`);
     - the wiznet "Log %s: %s" line (`handler_pc.py` about line 1090: the logged line is the act format) and snoop's "% <line>" (`handler_pc.py` 1094-1096);
     - `force` (`do_force.py` 36: "$n forces you to '%s'." puts the forced line into the act format);
     - the alias lines "<word> is now aliased to '...'" and "is now realiased to" (`do_alias.py` 59 and 65) and the alias list;
     - `echo` / `recho` / `zecho` / `gecho` / `pecho`, and `prefix`.
     - the "Your poofin is now ..." and "Your poofout is now ..." confirmations (`do_bamfin.py` 18 and 24, `do_bamfout.py` 18 and 24; only the act lines that show poofin/poofout to others are fixed);
     - `string` text an immortal sets on a mob or object (`do_string.py` 48 and 51 for mobs, 80 on for objects), shown in the room look.
   - No stock area text or help holds a doubled bracket (a scan of `src/areas` found none), so only player text is affected.
   - **Fix.** Wrap each such piece of player text in `terminal.as_typed` where it is formatted into port text. Each later sweep that shows a hunk for one of these paths fixes it as a DIVERGENCE. If the owner turns colour codes on, `as_typed` leaves text as it is, so nothing changes there.
   - Size: about 20 call sites, 1 line each, plus a test each. With colour codes on, none of these can send a line break or a cursor move: those codes are out of the active map (`colors.PLAYER_UNSAFE_CODES`, Task 12 fix round 1).
