# Stock ROM Parity — Wave 3 Backlog

Items found during Wave 2 and left for Wave 3. The behavioral reference is stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`, git-ignored; re-clone `MUDOmnibus/Rom24b6` if missing).

## From the Task 19 stock-table audit

Task 19 compared every stock table entry with the port by a machine diff: `const.c` skill_table (135 entries) and group_table (27), `interp.c` cmd_table (234) and `special.c` spec_table (22). The audit, with its before and after tables, is `docs/superpowers/audits/2026-10-08-stock-table-audit.md`. The script that generates them is `tools/stock_audit/audit_tables.py`.

**Stock entries with no port implementation: none.** Every stock skill, spell, group, command and spec_fun has an implementation in the port. Task 19 and its fix round 1 fixed every divergence the audit found, except the owner decision below.

## Owner decision

1. **Port-only commands.** The port registers 21 commands that stock's cmd_table does not have.
   - Three are open to mortals (level 0):
     - `scan`: stock has `scan.c: do_scan` and declares it in `interp.h`, but leaves it out of cmd_table, so stock players cannot use it.
     - `term`
     - `authenticator`
   - The other 18 are immortal tools: `apickle`, `debug`, `freset`, `mfind`, `mload`, `mset`, `mstat`, `ofind`, `oload`, `omni`, `oset`, `ostat`, `reload`, `rstat`, `slookup`, `sset`, `tabledump`, `tableload`.
   - None of them changes how a stock abbreviation resolves, because `interp.find_command` ranks them after every stock command.
   - Decide whether each one stays.
   - **Ruled 2026-10-12: kept.**

## From the wave 2 whole-branch review

### Owner / infra decision

2. **Real client addresses behind the proxy (PROXY protocol).** The k8s TCP route does not send the PROXY protocol header. So the port likely sees the proxy's address in `d.address` / `d.host` for every player.
   - Effect: `ban <ip>` and `permban` match on that address. One ban of the proxy address could refuse every connection, and a `permban` keeps doing it after a reboot.
   - What the code does now (final fix wave): `ban_site` refuses a ban that matches the banning immortal's own connection ("That would ban your own connection."). A ban that matches an address two or more live connections share still goes through, with "Warning: N connections share that address (proxy?).".
   - What is still needed: turn on the PROXY protocol at the load balancer / route, and teach the miniboa accept path to read the header, so `d.host` is the real client address. This is infra the owner controls, so the owner decides it.
   - **Done in wave 4 Task 4 (commit 3f0c72b), owner ruling 2026-10-12:** the miniboa accept path reads a PROXY v1 or v2 header before the greeting when `PYROM_PROXY_PROTOCOL` is on (default off), so `d.host` is the real client. A bad header, or none within 5 seconds, closes the connection. DEPLOYMENT.md says how to turn it on: PROXY at the route first, then the setting. The route itself (k8s) is still the owner's step.

### Parity items deferred by wave 2 rulings

3. **(High priority) Defense in depth for `pfile_dir` and `do_delete`.** `handler_pc.pfile_dir("../evil")` resolves outside PLAYER_DIR, and `do_delete` calls `shutil.rmtree` on it. Today nothing can reach this, because every pfile name passes `check_parse_name` (isalpha only). Add a containment check so the resolved path must stay under PLAYER_DIR, and refuse otherwise.
4. **Order of room and inventory lists.**
   - The port's `Room.put` and the inventory puts append. Stock `char_to_room`, `obj_to_room` and `obj_to_char` prepend.
   - So "first match" lookups (`get_char_room`, `get_obj_list`, `kill guard` with two guards) pick the oldest arrival in the port, but the newest in stock. `look` and `inventory` list in reverse of stock.
   - This is port-wide and touches many tests. It needs its own task.
   - Wave 2 already changed `descriptor_list` to prepend (Task 20).
5. **`do_train` and `do_practice`** keep the last trainer in the room. Stock uses the first. `do_gain` was fixed in wave 2.
6. **`say_spell`** compares `ch.guild == rch.guild`. In stock an NPC's class is 0 (mage). So a mage who watches a switched NPC cast sees the real spell name in stock, but garbled words in the port.
7. **`sockets`** skips a connection that holds a CharDummy (at the password prompt). Stock lists it by name, because stock loads the real character at the name prompt.
8. **`check_reconnect`** walks `instance.players` oldest-first. Stock's `char_list` is newest-first. This matters only when two Pcs share a name, which is a stock race too.
9. **The per-pulse `daze` and `wait` countdown** walks `instance.characters`. Stock walks `descriptor_list`, which includes characters still in the login screens. The port never blocks input on `wait`, so players cannot see the difference.
10. **`_process_descriptor`** resets `timer` on `CH(d)`, which is the original body. Stock resets `d->character`, which is the switched mob. Immortals are exempt from the void timer, so this is harmless.
11. **`do_prompt all`** (deferred from wave 2 Task 1 review).
12. **The `merc_down` reboot-spam guard**, and `char_update`'s ch_quit keeping every player where stock keeps only the last (deferred minors).
13. **Duplicate auto-affects from stock `fread_pet`.** No sellable pet triggers this today.
14. **`Pc.instance_destructor`** raises KeyError if a live player's name changes. Stock has no rename path.

### Robustness and polish (from the final fix wave review)

15. **Item files** (`handler_item` save) are still written in place. Pfiles, boards and bans now go through `atomic_file`.
16. **`atomic_file`:**
    - A 0-byte board or ban file is now renamed `.corrupt-<epoch>` and logged at ERROR. It used to be treated as silently empty. No data is lost.
    - `os.replace` resets a pfile's mode to the umask default.
    - A failed `os.replace` leaves the `.tmp` file behind.
17. **`test_cast`** cannot tell which `skill_level` column the switched-NPC mana cost uses. A level 5 mob would pin it: mage costs 50, and the other columns cost 16 or 25.
18. **`game_utils`** has an unused `import time`.
19. **Legacy `save.fread_char` / `fwrite_char`** cannot be reached, and `fwrite_char` raises IndexError. Either delete them, or fix the group reload and the id-0 handling to match the modern path.

### Owner decisions carried from wave 1

20. **Migrating played time.** Every existing pfile has `played: 0`, so stock's `time_per_level` sharply cuts XP for existing players. Choose a one-time load migration or an announcement before deploy.
    - **Ruled 2026-10-12: one-time load migration** (parity wave 4 Task 3, `Pc._repair_wave4`): a character above level 1 with `played` 0 gets `level * 3 * 3600` the next time it loads, keyed by the new `"repairs": ["wave4"]` pfile marker.
21. **The k8s PYROM_ENV lines.** Add `PYROM_ENV: "staging"` and `"local"` under `data:` in `k8s/overlays/{staging,local}/pyrom-configmap.yaml`. That edit was blocked for agents.
    - **Ruled 2026-10-12: owner applies by hand; k8s edits are blocked for agents.**
