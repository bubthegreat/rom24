# Stock ROM Parity — Wave 3 Backlog

Items found during Wave 2 and left for Wave 3. The behavioral reference is stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`, git-ignored; re-clone `MUDOmnibus/Rom24b6` if missing).

## From the Task 19 stock-table audit

Task 19 compared every stock table entry with the port by a machine diff: `const.c` skill_table (135 entries) and group_table (27), `interp.c` cmd_table (234) and `special.c` spec_table (22). The script is in the appendix of `.superpowers/sdd/2026-10-07-parity-wave-2/task-19-report.md`.

**Stock entries with no port implementation: none.** Every stock skill, spell, group, command and spec_fun has an implementation in the port. Task 19 fixed the wrong values and the missing registration it found (ventriloquate).

Left for Wave 3:

1. **`reserved` has no NULL spell_fun** (`const.c` skill_table row 0, `{ "reserved", ... 0, TAR_IGNORE, ... }`). Size: small.
   - Stock: "reserved" is the sn-0 placeholder. Its spell_fun is NULL, which is neither a spell nor `spell_null`. So `skills.c: do_gain` leaves it out of `gain list` and answers `gain reserved` with "You must learn the full group." `skills.c: list_group_costs` and `parse_gen_groups` also leave it out of character creation.
   - Port: a table skill's spell_fun is None, and None means `spell_null`. So `gain list` shows "reserved 99" (first in the list, now that skill_table is in stock order), `gain reserved` treats it as a skill that costs 99 trains, and creation lists it and accepts it.
   - Fix idea: give the port a way to mark a NULL spell_fun (for example a sentinel the gain, creation and cast paths all check), or skip the row by name in those paths.
   - Pinned by a strict xfail: `tests/gameplay/test_stock_tables.py::test_skill_table_entry_matches_stock[reserved]`. `tests/test_gain.py` skips the row by name until then.

## Other bugs found during Task 19 (not table entries)

2. **Exact-name lookups where stock uses prefix lookups.** Stock `skills.c: do_gain`, `do_groups` and `parse_gen_groups` (creation `add` / `drop`) find a group with `group_lookup` and a skill with `skill_lookup`, which both match a prefix. The port's `do_gain.py`, `do_groups.py` and `Pc.parse_gen_groups` (`handler_pc.py`) need the exact name. So `gain comb` or creation `add invis` fails in the port. Task 19 added `skills.group_lookup`; `handler_magic.skill_lookup` already exists. Size: small.
3. **`group_add` adds points for a skill or group already known.** Stock `skills.c: group_add` adds `rating` to `points` only when it first marks the skill learned or the group known. Both port copies (`skills.group_add`, `Pc.group_add`) add it every time `deduct` is set. The only `deduct=True` caller (`nanny`, the default group at creation) adds a group that is not yet known, so no live path shows this yet. Size: tiny.
4. **Dead duplicates in `skills.py`.** `skills.list_group_costs` and `skills.parse_gen_groups` have no callers (creation uses the `Pc` methods). They compare `spell_fun == magic.spell_null`, which no table skill matches (the port stores None), so they would hide every skill. Delete them or make them match the `Pc` methods. Size: tiny.

## Owner decision

5. **Port-only commands.** The port registers 21 commands that stock's cmd_table does not have. Three are open to mortals (level 0): `scan` (stock has `scan.c: do_scan` and declares it in `interp.h`, but leaves it out of cmd_table, so stock players cannot use it), `term` and `authenticator`. The other 18 are immortal tools: `apickle`, `debug`, `freset`, `mfind`, `mload`, `mset`, `mstat`, `ofind`, `oload`, `omni`, `oset`, `ostat`, `reload`, `rstat`, `slookup`, `sset`, `tabledump`, `tableload`. None of them changes how a stock abbreviation resolves, because `interp.find_command` ranks them after every stock command. Decide whether each stays.
