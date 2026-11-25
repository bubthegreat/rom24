# Stock ROM Parity — Wave 7 Backlog

Items left open at the end of wave 6 (`docs/superpowers/plans/2026-10-14-parity-wave-6.md`), for the next wave, the strict-typing wave. The behavioral authority is stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`). Each item names the task that found it.

## Robustness

None left open.

## Typing

10. **Type gaps in wave-6 code** (wave-6 final review; for the typing wave).
    - `src/rom24/miniboa/telnet.py:279`: `wrap: int = None`. Fix: `int | None`.
    - `src/rom24/pyom.py:90`: the `keep_inactive` assignment.
    - `d.overflowed` and `d.closing` are set on the fly and never declared on TelnetClient. Fix: declare both flags in `TelnetClient.__init__`.

## Tests and harness

None left open.

## Deferred minors from wave 6

Copied from the wave-6 ledger (`.superpowers/sdd/2026-10-14-parity-wave-6/progress.md`) by script, minus the five closed or fixed in wave 6.

None left open.

## Found in wave 7

- **The command audit counts appends in any order** (Task 6 fix round 1, review finding 2b; `tools/difftest/step_lines.py:1389` `_list_name` and `:759` `_appended` scan `ast.walk(scope)`).
  - It counts an `append` made after the loop that reads the list, an `append` made before the name is bound to a new list, and an `append` to a nested function's own list of the same name. It ignores `.clear()`. Each probe counts `murder` with no run typing it. None carries the gate today.
  - Fix sketch: read appends through the flow pass. An `append` (or `extend`, `insert`, `clear`) on a name is a use of the binding that reaches it; count it only when that binding is the one that reaches the loop's read, and only when it comes before the read in statement order (or in the same loop). Skip a nested function that binds the name itself. Size: about 40 lines plus a test.
- **A callback's parameters read as their defaults** (Task 6 fix round 1, review finding 2c; `tools/difftest/step_lines.py:1273` in `_arguments`: `missing = not calls or func in self._entries`).
  - A function reached only as a callback (`keep(sweep, s)`, which calls `sweep(s, [])`) has no live callers, so the reader takes each parameter's default. With the `name is None` and `range` loop proofs, a loop the real call skips counts (`for c in (["x"] if chars is None else chars)`, `range(n)` with `n=3` but called with 0). None carries the gate today.
  - Fix sketch: treat a parameter of a function that a callback reaches (it is in `_reachable` but has no callers and is not an entry) as unknown in `_binding_values` and `_param`. The reviewer's probe found no mortal entry lost that way. Size: about 10 lines plus a test.
- **An exit through a call, and a lambda kept in a container** (Task 6 fix round 1, from the same review).
  - A helper that always raises (or `sys.exit()`) ends the run, but the reader still counts the statements after the call. Fix sketch: mark a function whose every path ends in `raise` as never returning (`_may_end` on its body), and treat a call to it like a `raise` in `_may_end`. Size: about 20 lines plus a test.
  - A lambda stored in a dict, a list or an attribute counts as passed on (`tools/difftest/step_lines.py:435` `_passed`), even when nothing calls it. Fix sketch: reach such a lambda only when the container or attribute is read and called. Size: about 25 lines plus a test.
- **A list's elements come from every live `append`, also one in a part a run can skip** (Task 6; `tools/difftest/step_lines.py` `_list_name` and `_appended`).
  - The command audit reads a list's elements from every `append` in live code, also one in a branch of an `if` whose test it cannot decide. Such an `append` also shows that a loop over the list runs (the backlog's fix sketch for the loop shape allowed it).
  - So a word from a branch-only `append` can count when no run types it. The gate passes truly today: no mortal command is typed only that way.
  - Making it strict (elements only from an `append` every run makes) makes ten skills commands untyped (backstab, bash, berserk, disarm, envenom, hide, kick, rescue, steal, trip): `skills.skill_blocks` appends under `if user is not None:` (`skills.py:152`), which the reader cannot decide.
  - Fix sketch: let the reader decide `user is not None` from `user_for`'s returns for the sweep's levels, or have `skill_blocks` build an unconditional list and filter it with a decidable test. Then read elements only from appends a run always makes. Size: about 30 lines plus a test.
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
- **Every other JSON codec class has the same unbound defaults that Bit had** (Task 8; `json.JSONEncoder.default` and `json.JSONDecoder.decode` taken unbound as the `outer_encoder` / `outer_decoder` default: `src/rom24/auth.py:181,200`, `handler_game.py:34,46,75,90,115,127`).
  - A call with no codec raises TypeError ("missing 1 required positional argument"). No caller makes one: instance.to_json and instance.from_json always pass themselves.
  - Task 8 fixed Bit (`src/rom24/bit.py` to_json and from_json): with no codec, it imports `rom24.instance` in the method and uses `instance.to_json` / `instance.from_json`. Test: `tests/test_bit_codec.py`.
  - Task 9 fixed the Row 9 classes the same way (Affects, Equipped, Npc and Pc; each module already imports instance). Test: `tests/test_character_codecs.py`.
  - Task 10 fixed the Row 10 classes the same way (Items, Room, ItemFlags, and world_classes' Area, ExtraDescrData, Exit, Reset, Shop and Gen; item_flags.py imports instance in the method, as bit.py does). Test: `tests/test_world_codecs.py`.
  - Fix sketch: the same two lines in each class, in the row that types its file (Rows 12, 13), with a test that a call with no codec gives what a call with the instance codec gives. Size: about 4 lines per class plus a test.
- **Dead code that carries ty suppressions** (Task 8). Nothing calls it (src, tools, tests and the packs). Typing it truthfully finds real faults, so each line has a reasoned `# ty: ignore` that says "dead code" or "dead loader".
  - `src/rom24/game_utils.py`: argument_parser, object_search, find_character, find_room and find_item (14 suppressions). object_search's default target_package is None, and unpacking it raises TypeError; argument_parser can give "which one" as digits in a string, which find_* then subtract from; find_item looks up `instance.items[None]` ("temp"). Also dead, with no suppression: old_read_word, old_is_name, read_equipment_flags, item_bitvector_flag_str.
  - `src/rom24/bit.py` read_bits (2 suppressions; an empty area text gives `set_bit(None)`, which raises AttributeError) and print_flags.
  - `src/rom24/uait/legacy_loads.py`: the whole module (no importer but tests/tools/test_import_all.py). Task 8 typed read_flags as giving `(None, None)` for an empty text, so its eight `mob.<flags> | race.<flags>` lines carry a suppression.
  - Fix sketch: delete the dead functions and their suppressions (and the module, after the owner agrees). This changes runtime code, so it is its own commit. Its proof is a grep for callers and the import-all test. Size: about 200 lines removed.
  - Row 9 (Task 9) adds two more. `src/rom24/handler_npc.py` Npc.save: nothing saves a mob (instance.save saves players only), and its four `self.in_area` lines carry suppressions. `src/rom24/living.py` Living.equipped: its `else: return None` is dead (Living.__init__ sets is_living True), with one suppression.
- **A room's carry counts call WEIGHT_MULT on a character, which raises** (Task 8, found by recording argument types over the suite; `src/rom24/handler_room.py:122-126` Room.put and `:171-175` Room.get, `src/rom24/environment.py:160-174` get_weight).
  - Room.put and Room.get add or take away `instance_object.get_weight()`. For a character that carries anything, Environment.get_weight calls `state_checks.WEIGHT_MULT(ch)`, which reads `ch.item_type`. A character has none, so it raises AttributeError. A bare `except: pass` swallows it. The line before has already changed the room's carry_number, so only its carry_weight is left as it was.
  - Nothing reads a room's carry_weight or carry_number, and stock rooms have neither (stock char_to_room and obj_to_room keep no room totals). So no player sees it. Task 8 types WEIGHT_MULT's argument as `Items`, the objects stock's WEIGHT_MULT takes (merc.h).
  - Fix sketch: in Room.put and Room.get, count only objects (`if instance_object.is_item:`), or drop the room totals; and replace the bare except. Size: about 6 lines plus a test that putting a character with an item in a room logs no error.
- **Row 9's suppressions in files still on the legacy list** (Task 9). Typing the character model made values concrete in legacy files: `instance.global_instances` (a union of the four kinds), `handler_ch.CH` (`Living | CharDummy | None`), `in_room` / `in_area` (`Room | None`, `Area | None`), `guild` (`guild_type | None`) and `pShop` (`Shop | None`). Rules the legacy block does not ignore (mostly missing-union-attribute) then fired, and each line got a reasoned `# ty: ignore`.
  - Rows and files: Row 10 `handler_item.py` (6 lines), `handler_room.py` (7), `world_classes.py` (1); Row 12 `update.py` (5), `music.py` (1), `shop_utils.py` (3), `handler_game.py` (3); Row 13 `comm.py` (5); Row 14 `db.py` (14); Row 15 `do_answer.py`, `do_auction.py`, `do_drink.py`, `do_fill.py`, `do_gossip.py`, `do_grats.py`, `do_group.py` (11 in all); Row 16 `do_music.py`, `do_owhere.py`, `do_question.py`, `do_quit.py`, `do_quote.py`, `do_shout.py`, `do_who.py` (28), `do_whois.py` (22) (60 in all); Row 17 `spell_gate.py`, `spell_locate_object.py` (2).
  - Three are redundant-condition lines that go away by themselves: `do_drink.py`, `do_fill.py` and `update.py`'s plague match. ty reads `Items.item_type` and `AFFECT_DATA.type` as int (their `0` placeholders), but they hold names. When Rows 10 and 12 declare them (`item_type: str | int`, `type: str | int`), these ignores become unused-ignore-comment errors.
  - Fix sketch: each row, when it types the file, keeps the ignore or replaces it with a narrowing that keeps the failure mode (a runtime change with its test). The `handler_ch.CH` callers read the character only for a playing descriptor; a `if victim is None: continue` there changes nothing a player sees.
- **`flag` can give a player the npc bit** (Task 9 fix round 1; `src/packs/core/commands/do_flags.py:119-134`, the same as stock do_flag, flags.c 215-232).
  - The loop keeps a non-settable bit that is already set, but a marked one that is not set yet still gets set. So `flag char <player> plr + npc` sets PLR_IS_NPC (ACT_IS_NPC) on a Pc. Then is_npc() is true, and the NPC branches read Npc-only attributes (off_flags, vnum), which raise AttributeError. Stock would read the player's NULL pIndexData. Only an L4 immortal can type it.
  - It is the one known break of the ACT_IS_NPC-is-Npc invariant that Row 9's casts cite (`Living.is_npc`'s docstring). The casts change nothing at run time, so the failure mode is as before.
  - Fix sketch (needs an owner ruling, since stock allows it): in do_flags, skip a marked entry that is not settable (`if not entry.settable: continue` before the op switch), and say "That flag can't be changed." Size: about 4 lines plus a test.

