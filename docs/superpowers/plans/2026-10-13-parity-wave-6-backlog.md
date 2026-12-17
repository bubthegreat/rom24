# Stock ROM Parity — Wave 6 Backlog

Items found during wave 5 (`docs/superpowers/plans/2026-10-13-parity-wave-5.md`) and left for wave 6. The behavioral authority is stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`). Each item names the task that found it. The wave-5 whole-branch review triaged the task reviews' deferred minors; every one it marked "wave 6" is here. The last wave-5 backlog item (Robustness 4) moved here too.

## Not reachable in stock

No work. These are kept for the record.

1. **pass door at an EX_NOPASS exit** (act_move.c move_char 89). db.c load_rooms 963-969 sets EX_NOPASS only for an exit whose "locks" value is 3 or 4, and no stock area file uses either (`tests/tools/test_wave5_task10_scenarios.py`, test_no_stock_exit_has_ex_nopass).
2. **do_qui's own text and the `go` entry** (act_comm.c 1386-1390; do_enter). Stock's interpret takes the first entry in cmd_table order whose name the word starts (interp.c 421-428). "quiet" comes before "qui", and "goto" and "gossip" come before "go". So both entries are dead in stock.
3. **ACT_UPDATE_ALWAYS** (update.c mobile_update 389). No stock mob has it.
