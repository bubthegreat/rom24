# Stock ROM Parity Wave 3 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Close the remaining known stock divergences, then audit every stock ROM 2.4b6 C module function by function against the Python port and fix what differs, so the port is behaviorally complete for the base ROM spec.

**Architecture:**
- Part A fixes the items carried in `docs/superpowers/plans/2026-10-07-parity-wave-3-backlog.md` (items 3-19).
- Part B builds a machine-generated inventory of stock functions mapped to port symbols. Then it runs one audit-and-fix task per stock module group. Each audit writes an evidence table, and fixes each divergence test-first.
- Owner decisions (backlog items 1, 2, 20, 21) are out of scope.

**Tech Stack:** Python 3.12, uv, pytest, ty. Stock C reference: `.superpowers/ref/rom24b6/src` (git-ignored).

**Spec:** There is no new spec. The behavioral authority is stock ROM 2.4b6 C. The approved designs from earlier waves still hold: `docs/superpowers/specs/2026-10-07-wave2-new-systems-design.md` and `docs/superpowers/specs/2026-10-06-live-error-reporting-design.md`. The backlog this plan executes is `docs/superpowers/plans/2026-10-07-parity-wave-3-backlog.md`.

## Global Constraints

- **Stock C is the authority.** Every behavioral fix cites the stock file and function, or the file and line, in a comment or in the commit message.
- **TDD.** Each fix has a test that fails on the current code for the stated reason. Prove the RED in memory: monkeypatch, a `__code__` swap, or a manual edit undone right away.
- **Hard rules.** Never use `git stash` in any form, including `git stash list`. Never run checkout or reset in the main tree. Never swap files on disk. Pass `--no-cov` to every pytest call. Never touch the owner's dirty files: `bug.txt`, `mem.dmp`, `typo.txt`, `.coverage`, `src/data/players/s/Smoke164/*`. Never edit `k8s/`.
- **Full suite.** Run `uv run pytest tests src/areas -q --no-cov -p no:cacheprovider` in normal file order AND in reversed file order (build the file list, reverse it, and pass it explicitly). Run `uv run ty check src` with exit 0 and no new diagnostics.
- **Port conventions are not divergences.** Do not "fix" these:
  - Affect types are spell-name strings.
  - master/leader/pet/on hold instance ids, and they are cleared on pfile load.
  - A worn item sits in `inventory` exactly once, and counts as worn when a slot in `ch.equipped` holds its id.
  - A two-hander occupies main_hand only.
  - pfiles are JSON (`PLAYER_DIR/<i>/<Name>/{login.json,player.json,inventory/}`), and areas are JSON.
  - `game_utils.c_div` stands in for C division, and `game_utils.number_range` / `number_percent` / `getrandbits` stand in for stock RNG.
  - `act()` makes a single pass. `page_to_char` pages output.
  - Commands live in `src/packs/core/commands/do_*.py` and spells in `src/packs/core/spells/spell_*.py`, registered through `api.register` / `@api.spell`.
  - A Pc joins `instance.characters`/`players` only at CON_READ_MOTD. Before then, a connection at a password prompt holds a `nanny.CharDummy`.
  - `boundary.guard` reports swallowed errors to Discord.
- **Owner-approved deliberate differences** (spec owner decisions). Keep these:
  - `play loud` is immortal-only.
  - `note forward` is omitted.
  - A recipient's `note remove` persists.
  - Bans are by IP only.
  - The authenticator (TOTP) step is a port feature.
- **Test harness.**
  - Use `tests/gameplay/helpers.py` (make_pc, spawn_mob, spawn_item, run, _room).
  - For login, quit and reconnect tests, drive the real nanny through `comm.process_input` and real `TelnetClient`s, following tests/gameplay/test_new_character_login.py.
  - The `discord` fixture asserts `drain()==[]`. drain() returns the cumulative live list.
  - The root conftest extracts any new characters or items after each test. Clean up explicitly anyway.
- **Commits.** Commit only the files you changed, with a clear subject. Keep reports in the SDD workspace, or under `docs/` when asked.

## Review Focus

1. **Existing pfiles saved by Wave 2 code must still load and play.** This covers inventory and container order, equipment, pets, groups and ids, and it matters most after Task 2 changes list order. Owner: Task 2. Its test round-trips a Wave-2-format pfile with three carried items, a container holding two items, and worn gear, then checks stock order on `inventory` and `look in`.
2. **Targeting with duplicate names picks stock's choice.** `get sword`, `kill guard` and `look 2.guard` with two matches pick the NEWEST arrival, as stock does. Owner: Task 2.
3. **No crash on odd input in any audited command.** Each audit task runs a command fuzz over its module's commands: empty, a missing target, numbers, `all`, `all.x`, `2.x`, long text, and quotes. The fuzz must leave discord empty. Owner: every audit task (6-18).
4. **Audit verdicts must be real.** Any MATCH row whose stock and port lines a reviewer can show differ in behavior is an Important finding. Owner: every audit task, which records the port line range it read on each MATCH row.
5. **Order independence holds.** Both suite orders pass after every task. Owner: every task.

---

## Part A: carried backlog items

### Task 1: pfile path containment (backlog item 3)

**Why.** `handler_pc.pfile_dir(name)` (src/rom24/handler_pc.py:31) joins `name` into `settings.PLAYER_DIR` without checking it. `do_delete` (src/packs/core/commands/do_delete.py) calls `shutil.rmtree` on the result. Today every name passes `nanny.check_parse_name` (isalpha), so this cannot be reached. A future caller with an unchecked name could delete outside PLAYER_DIR.

**Files:**
- Modify: `src/rom24/handler_pc.py` (pfile_dir)
- Modify: `src/packs/core/commands/do_delete.py`
- Test: `tests/gameplay/test_pfile_paths.py` (new)

**Interfaces:**
- Produces: `handler_pc.pfile_dir(player_name) -> str`. It raises `ValueError` when the resolved path is not strictly inside `os.path.realpath(settings.PLAYER_DIR)`.

- [ ] **Step 1: Write the failing tests**

```python
import os, pytest
from rom24 import handler_pc, settings

@pytest.mark.parametrize("bad", ["../evil", "a/../../x", "/abs", "..", "b/Bub"])
def test_pfile_dir_refuses_names_that_escape_player_dir(bad):
    with pytest.raises(ValueError):
        handler_pc.pfile_dir(bad)

def test_pfile_dir_accepts_a_normal_name():
    path = handler_pc.pfile_dir("Bub")
    assert os.path.realpath(path).startswith(os.path.realpath(settings.PLAYER_DIR) + os.sep)
```

Also write a do_delete test. Monkeypatch `pfile_dir` to raise, run the delete confirm flow for a real character through `run(pc, "delete")` twice, and assert both of these:
- `shutil.rmtree` was never called (spy on it);
- the player still gets stock's quit output, and discord is empty.

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/gameplay/test_pfile_paths.py -q --no-cov -p no:cacheprovider`
Expected: the escape cases FAIL with "DID NOT RAISE".

- [ ] **Step 3: Implement**

```python
def pfile_dir(player_name):
    """... (keep the existing docstring) ..."""
    root = os.path.realpath(settings.PLAYER_DIR)
    path = os.path.realpath(
        os.path.join(settings.PLAYER_DIR, player_name[0].lower(), player_name.capitalize())
    )
    if not path.startswith(root + os.sep):
        raise ValueError("pfile path escapes PLAYER_DIR: %r" % player_name)
    return path
```

In `do_delete`, wrap the removal so that a `ValueError` is logged and skips the rmtree. The quit has already happened, as in stock. Stock ignores a failed unlink.

- [ ] **Step 4: Run the tests and the full suite in both orders, plus ty.**
- [ ] **Step 5: Commit** with the message "fix: pfile_dir refuses paths outside PLAYER_DIR (defense for do_delete rmtree)".

### Task 2: Stock list order for rooms, carried items and containers (backlog items 4 and 5)

**Why.** Stock `char_to_room`, `obj_to_room`, `obj_to_char` and `obj_to_obj` (handler.c) PREPEND to the list. The port appends:
- `Room.put` (handler_room.py:101)
- `Living.put` (living.py:298)
- the container put (handler_item.py:343)

Because of this:
- "first match" lookups (`get_char_room`, `get_obj_list`, `get_obj_carry`, and so on) pick the OLDEST arrival, where stock picks the newest;
- `look`, `inventory` and `look in` list in the reverse of stock order;
- `do_train` and `do_practice` keep the LAST trainer they find. Stock takes the first trainer in the room's list (act_info.c do_practice, act_move.c do_train). `do_gain` was fixed in Wave 2 to take the first in the port's list, so it will follow this flip automatically.

**Files:**
- Modify: `src/rom24/handler_room.py` (Room.put)
- Modify: `src/rom24/living.py` (Living.put)
- Modify: `src/rom24/handler_item.py` (container put)
- Modify: `src/packs/core/commands/do_train.py`
- Modify: `src/packs/core/commands/do_practice.py`
- Check the pfile save and load order: `src/rom24/handler_pc.py:258` (load appends in saved order) and the inventory save in handler_pc / handler_item. A saved list must reload in the same order.
- Test: `tests/gameplay/test_list_order.py` (new)

**Interfaces:**
- Produces: the room `inventory`, a character's `inventory`, and a container's `inventory` are all newest-first. `people` and `items` derived from them keep that order. Later audit tasks rely on this.

- [ ] **Step 1: Write the failing tests**

```python
from helpers import make_pc, spawn_mob, spawn_item, run, _room

def test_get_char_room_picks_the_newest_of_two_same_name_mobs(discord):
    pc = make_pc("Orderone")
    first = spawn_mob(3011, pc.in_room)   # any mob vnum with a shared keyword; use the same vnum twice
    second = spawn_mob(3011, pc.in_room)
    assert pc.get_char_room(first.name.split()[0]) is second

def test_inventory_lists_newest_first(discord):
    pc = make_pc("Ordertwo")
    a = spawn_item(3010, pc); b = spawn_item(3011, pc)   # two distinct carried items
    out = run(pc, "inventory")
    assert out.index(b.short_descr) < out.index(a.short_descr)
```

Add tests for each of these:
- a container: `look in bag` lists the newest first;
- a room: `look` lists the newest object first;
- `get <keyword>` with two matching objects on the floor takes the newest;
- `train` and `practice` with two trainers in the room use the trainer stock picks;
- **a pfile round trip (Review Focus 1).** Build a Wave-2-format pfile with three carried items, a bag holding two items, and worn gear. Save it, then load it again through `Pc.load`. The `inventory` order, the bag order and every worn slot come back exactly the same, and `run(pc, "inventory")` shows stock order.

- [ ] **Step 2: Run the tests to verify they fail.** Expected: the order assertions fail, because the port appends.
- [ ] **Step 3: Implement.**
  - Change each `inventory += [id]` to `inventory.insert(0, id)` at the three put sites. Keep their other logic as it is.
  - If save writes in list order and load appends, round trips already keep the order. Verify this, and fix load if it does not.
  - Change the do_train and do_practice trainer loops to take the first trainer (break on the first match), as stock does.
  - Then run the full suite and update every test that pinned the old oldest-first order. For each changed expectation, check it against stock and list it in the report.
- [ ] **Step 4: Full suite in both orders, plus ty.**
- [ ] **Step 5: Commit** with the message "fix: rooms, carried items and containers list newest-first (stock char_to_room/obj_to_*)".

### Task 3: Small stock divergences (backlog items 6-14)

Fix each item against stock, test-first. Tests go in `tests/gameplay/test_wave3_small.py`, unless a better-fitting existing file is obvious.

1. **say_spell** (src/rom24/handler_magic.py ~72). It compares `ch.guild == rch.guild`. Stock (magic.c say_spell) compares `ch->class == rch->class`, and an NPC's class is 0 (mage). Treat an NPC caster or listener as class mage for this comparison. Test: a mage PC watching a switched NPC cast hears the real spell name.
2. **sockets** (src/packs/core/commands/do_sockets.py). It skips a connection that holds a CharDummy. Stock lists every descriptor that has a character, by name, at any connected state (act_wiz.c do_sockets). List a CharDummy connection by its name, with the `[%3d %2d]` state number. Skip only the `can_see` test for it, since it has no visibility fields. Test that a connection at the password prompt shows up in `sockets` with its name.
3. **check_reconnect** walks `instance.players` oldest-first. Stock walks `char_list` newest-first. Iterate newest-first. Test: two Pcs with the same name, both link-dead; the reconnect binds to the newer one.
4. **The daze/wait countdown.** Stock comm.c game_loop decrements `daze` and `wait` for every `descriptor_list` character, which includes characters in the nanny. Find the port's countdown, and walk descriptors with a character the same way. Test: a character at the MOTD with wait > 0 has it decremented.
5. **`_process_descriptor` timer reset.** It resets `timer` on `CH(d)` (the original). Stock resets `d->character` (the switched mob). Match stock. Test: a switched immortal typing resets the mob's timer.
6. **`do_prompt all`.** Match stock act_info.c do_prompt: `prompt all` sets the default prompt `"<%hhp %mm %vmv> "`. Test the exact string.
7. **The merc_down reboot-spam guard**, and **char_update's ch_quit**. Stock update.c char_update keeps only the LAST idle-out character in `ch_quit` and quits that one after the loop. The port keeps every one. Match stock. Also find the merc_down handling the backlog refers to (grep `merc_down`), compare it with stock comm.c, and match stock. Test both.
8. **fread_pet duplicate auto-affects.** Stock save.c fread_pet adds race affects on load, and the saved affect list can then double them. Reproduce stock's net result in the port's pet_persist load. That means no duplicate affect entries, if stock's dedupe (affect_join / IS_AFFECTED checks) prevents them. Read stock first, and test the net affects after a pet round trip.
9. **Pc.instance_destructor** raises KeyError when a live Pc's name changed after registration. Make the destructor remove by the id that was registered, not by the current name. Test: rename a live Pc, extract it, and check that no error occurs and no registry entry is left.

Run the full suite in both orders, plus ty. Commit per item, or in small groups.

### Task 4: Robustness polish (backlog items 15-19)

1. **Item files are written non-atomically.** In handler_item save, write item JSON files through `rom24.atomic_file`, the same helper pfiles use. Test: a simulated write failure leaves the old item file intact and no temp file behind.
2. **atomic_file.**
   - (a) A 0-byte board or ban file is empty, not corrupt. Load it as empty, with no rename and no ERROR log. A non-empty unparseable file is still renamed aside.
   - (b) Keep an existing file's permission mode across `os.replace`. Copy the old file's mode to the temp file before replacing.
   - (c) If `os.replace` fails, remove the temp file.
   - Test each one.
3. **test_cast precision.** Pin the switched-NPC mana column with a level 5 mob. Stock: mage column = 50 mana; the other columns cost 16 or 25 (check stock const.c for the spell used). The test must fail if the code uses a non-mage column.
4. **game_utils.** Remove the unused `import time`, but only if nothing uses it. Grep first.
5. **Legacy save.fread_char / fwrite_char.**
   - Grep for every caller. `nanny.con_get_name` still calls `save.legacy_load_char_obj` for new characters.
   - Remove the legacy functions that are unreachable (fwrite_char, fread_char, fread_obj, legacy_save_char_obj, and the LEGACY_PLAYER_DIR path), and keep `legacy_load_char_obj`'s new-character branch.
   - If removing them is not clean, fix their group reload and their id-0 handling to match the modern path instead.
   - Whichever you choose, the full suite must still pass, and new-character creation must still work through the real nanny.
   - Explain the choice in the report.

Run the full suite in both orders, plus ty. Commit per item.

---

## Part B: systematic module audits

### Task 5: Stock function inventory tool

**Why.** Audits need a complete, machine-made list of every stock function and where the port implements it. Hand lists miss functions.

**Files:**
- Create: `tools/stock_audit/function_inventory.py`
- Create, generated: `docs/superpowers/audits/2026-10-09-function-inventory.md`
- Test: `tests/test_function_inventory.py`

**Interfaces:**
- Produces: `function_inventory.py`, which can be run as `uv run python tools/stock_audit/function_inventory.py [--md] [--module act_obj.c]`. It prints one row per stock function definition:
  - `stock_file`
  - `stock_line`
  - `function`
  - `port_location` (`path:line`, or `MISSING`)
  - `kind` (`command` / `spell` / `spec` / `engine`)

**Method:**
- Parse the stock `.c` files under `.superpowers/ref/rom24b6/src` for function definitions. Strip comments first. A definition is a return type and a name at column 0, followed by `(`, with the opening `{` at column 0 on a later line. Skip prototypes.
- Map each stock name to the port:
  - A `do_X` command maps to the function `interp.cmd_table` registers for it. Read `cmd_table` at runtime after `init_monitoring()`, as tools/stock_audit/audit_tables.py does.
  - A `spell_X` maps to `const.skill_table[...].spell_fun`.
  - A `spec_X` maps to `special.spec_table`.
  - Everything else maps to a `def X` found by AST scan of `src/rom24` and `src/packs`, matched on the exact name.
- Report `MISSING` honestly. Some stock helpers live inside other port functions under other names. The audit tasks resolve those MISSING rows by reading the code.

- [ ] **Step 1: Write the test.** It runs the script on `act_enter.c` and asserts that the output contains `get_random_room` mapped to `src/rom24/handler_room.py`, and `do_enter` mapped to `src/packs/core/commands/do_enter.py`.
- [ ] **Step 2: Watch it fail** because the script is missing.
- [ ] **Step 3: Write the script.**
- [ ] **Step 4: Generate the markdown inventory into `docs/superpowers/audits/2026-10-09-function-inventory.md`.** Give a count per stock file and the MISSING list.
- [ ] **Step 5: Run the full suite in both orders, plus ty. Commit.**

### Audit Protocol (Tasks 6-18 each follow it exactly)

1. **Inventory.** Take your module's rows from `uv run python tools/stock_audit/function_inventory.py --module <file>.c`.
2. **Read every pair.** For EVERY stock function in your module, read the whole stock body and the whole port body. For each function, write one row in `docs/superpowers/audits/2026-10-09-<module>-audit.md`:
   - `MATCH`: give the stock line range AND the port file:line range you read.
   - `DIVERGENCE`: give a one-line description, the stock line, the port line, and the fix commit.
   - `PORT-DESIGN`: name which Global Constraints convention makes the difference deliberate.
   - `MISSING`: say whether you implemented it (and the commit), or deferred it to `docs/superpowers/plans/2026-10-09-parity-wave-4-backlog.md` with a size estimate.
   - Every row needs its stock line. Write no row from memory, and no templated reason.
3. **Fix.** Fix every DIVERGENCE test-first, against stock. Put tests in `tests/gameplay/test_audit_<module>.py`, one test or one parametrized case per divergence. Small MISSING helpers get implemented the same way. A missing system larger than about 150 lines goes to the wave-4 backlog.
4. **Fuzz** (Review Focus 3). Write `tests/gameplay/test_audit_<module>_fuzz.py`. It runs every command your module owns at levels 1 and 60 with these arguments: `""`, `"x"`, `"nosuchthing"`, `"0"`, `"-1"`, `"99999"`, `"all"`, `"all.x"`, `"2.x"`, `"'a b'"`, and 300 characters of `"a"`. Assert `discord.drain() == []`. A crash it finds is a DIVERGENCE: fix it.
5. **Out of scope.** Do not change behavior outside your module, except where a fix needs a shared helper. In that case, note the cross-module effect in the report.
6. **Verify.** Run the full suite in both orders, plus ty. Commit fixes in small groups. Commit the audit doc last, with every row filled in.

### Task 6: Audit fight.c
Module file: `fight.c` (3095 lines): violence_update, multi_hit, one_hit, damage, check_parry/dodge/shield_block, update_pos, set_fighting, stop_fighting, make_corpse, death_cry, raw_kill, group_gain, xp_compute, dam_message, disarm, and the combat commands (do_berserk, do_bash, do_dirt, do_trip, do_kill, do_murder, do_backstab, do_flee, do_rescue, do_kick, do_disarm, do_sla, do_slay). Follow the Audit Protocol. Wave 1 and Wave 2 already fixed parts of this module. Re-verify those parts against stock anyway; do not assume they are right.

### Task 7: Audit magic.c core and spells A-L
Module file: `magic.c`, lines up to and including spell_locate_object, plus `magic2.c`. The core is skill_lookup, find_spell, slot_lookup, say_spell, saves_spell, saves_dispel, check_dispel, mana_cost, do_cast and obj_cast_spell, plus every `spell_*` alphabetically from acid_blast through locate_object, and magic2.c's spells (farsight, portal, nexus). Follow the Audit Protocol. The fuzz covers `cast` with each spell name in this range: no target, a missing target, a self target, and an object target.

### Task 8: Audit magic.c spells M-Z
Module file: `magic.c`, from spell_magic_missile to the end. Follow the Audit Protocol. The fuzz covers `cast` for each spell in this range, the same as Task 7.

### Task 9: Audit act_info.c
Module file: `act_info.c` (2755 lines): show_list_to_char, show_char_to_char_0/1, check_blind, do_scroll, do_socials, do_motd, do_rules, do_story, do_wizlist, do_autolist and the auto* toggles, do_brief, do_compact, do_show, do_prompt, do_combine, do_noloot, do_nofollow, do_nosummon, do_look, do_read, do_examine, do_exits, do_worth, do_score, do_affects, do_time, do_weather, do_help, do_whois, do_who, do_count, do_inventory, do_equipment, do_compare, do_credits, do_where, do_consider, set_title, do_title, do_description, do_report, do_practice, do_wimpy, do_password. Follow the Audit Protocol.

### Task 10: Audit act_obj.c
Module file: `act_obj.c` (2987 lines): can_loot, get_obj, do_get, do_put, do_drop, do_give, do_envenom, do_fill, do_pour, do_drink, do_eat, remove_obj, wear_obj, do_wear, do_remove, do_sacrifice, do_quaff, do_recite, do_brandish, do_zap, do_steal, the shop functions (find_keeper, obj_to_keeper, get_obj_keeper, get_cost, do_buy, do_list, do_sell, do_value). Follow the Audit Protocol.

### Task 11: Audit act_comm.c, act_move.c and act_enter.c
Module files: `act_comm.c` (1949 lines), `act_move.c` (1640 lines) and `act_enter.c` (214 lines). Coverage:
- the channels;
- do_say, do_tell, do_reply, do_yell, do_emote, do_pmote, do_pose, do_bug, do_typo, do_rent, do_qui, do_quit, do_save, do_follow, add_follower, stop_follower, nuke_pets, die_follower, do_order, do_group, do_split, do_gtell, is_same_group, do_colour (if present), do_delete;
- move_char, the direction commands, find_door, do_open/close/lock/unlock/pick, do_stand/rest/sit/sleep/wake, do_sneak, do_hide, do_visible, do_recall, do_train;
- get_random_room, do_enter.

Follow the Audit Protocol.

### Task 12: Audit act_wiz.c commands A-M
Module file: `act_wiz.c`: wiznet and every command from do_wiznet through do_mwhere, alphabetically by stock function name. Follow the Audit Protocol. The fuzz runs at level 60.

### Task 13: Audit act_wiz.c commands N-Z
Module file: `act_wiz.c`: every command from do_newlock through the end, alphabetically by stock function name. Follow the Audit Protocol. The fuzz runs at level 60.

### Task 14: Audit handler.c
Module file: `handler.c` (2910 lines). This covers every helper: count_users, material_lookup, check_immune, is_clan/is_same_clan, the skill and level helpers, get_skill, get_weapon_sn, get_weapon_skill, reset_char, get_trust, get_age, get_max_train, can_carry_n/w, is_name, is_exact_name, affect_*, char_from/to_room, obj_to/from_*, apply_ac, get_eq_char, equip_char, unequip_char, count_obj_list, extract_obj, extract_char, get_char_room/world, get_obj_*, create_money, get_obj_number/weight, room_is_dark, is_room_owner, room_is_private, can_see_room, can_see, can_see_obj, can_drop_obj, and the name and flag string helpers. Follow the Audit Protocol. There are no commands, so skip the fuzz step. Instead, write unit tests for the edge cases each helper's stock code handles.

### Task 15: Audit update.c, effects.c and special.c
Module files: `update.c` (1127 lines), `effects.c` (621 lines) and `special.c` (1042 lines). This covers advance_level, gain_exp, hit/mana/move_gain, gain_condition, mobile_update, weather_update, char_update, obj_update, aggr_update and update_handler; every *_effect; and every spec_fun. Follow the Audit Protocol. There are no commands, so the "fuzz" step is a different test: tick update_handler 200 pulses in a populated room with aggressive and special mobs, and assert discord is empty.

### Task 16: Audit db.c and db2.c
Module files: `db.c` (3372 lines) and `db2.c` (541 lines). This covers boot_db's order, area_update, reset_room, reset_area, create_mobile, clone_mobile, create_object, clone_object, clear_char, get_extra_descr, the get_*_index functions, number_fuzzy, the RNG helpers, dice, interpolate, smash_tilde, the str_* helpers, and the db2.c loaders, which map to the JSON area loaders: check that the semantics match, not the file format. Follow the Audit Protocol. For the fuzz step, run reset_area over every area 3 times, and assert no crash and stock population counts.

### Task 17: Audit save.c and recycle.c
Module files: `save.c` (1664 lines) and `recycle.c` (652 lines). Audit the semantics of save and load, not the file format. JSON pfiles are PORT-DESIGN. Check that every stock field fwrite_char writes, and that fread_char reads back, round-trips in the port, with stock's defaults and fixups on load: the race affects, the version upgrades, the conditions, the group reload, and the pet. Check recycle.c's new_char, new_pcdata and new_obj defaults, and get_pc_id / get_mob_id. Follow the Audit Protocol. For the fuzz step, round-trip every pfile under `src/data/players`. Work on a scratch copy of PLAYER_DIR, never the real one. Assert that every field survives.

### Task 18: Audit skills.c, healer.c, scan.c, flags.c, interp.c, lookup.c, tables.c, and comm.c outside the nanny
Module files:
- skills.c: do_gain, do_spells, do_skills, list_group_costs, list_group_chosen, exp_per_level, parse_gen_groups, check_improve, group_lookup, gn_add/remove, group_add/remove;
- healer.c: do_heal;
- scan.c: do_scan (the port registers it, though stock leaves it out of cmd_table);
- flags.c;
- interp.c: interpret, check_social, number_argument, mult_argument, one_argument, do_commands, do_wizhelp;
- lookup.c and tables.c;
- comm.c outside the nanny: read_from_descriptor, read_from_buffer, process_output, bust_a_prompt, write_to_buffer, page_to_char, show_string, act_new, fix_sex, check_parse_name.

Follow the Audit Protocol.

---

## Final steps (controller)
- Run a whole-branch review on the most capable model. Then run one fix wave, and one re-review.
- Record the rulings in the ledger, then report them to the owner.
- Fast-forward `parity/wave-3` into local `master`. Never push.
