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
