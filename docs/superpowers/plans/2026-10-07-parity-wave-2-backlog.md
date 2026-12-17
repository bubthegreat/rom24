# Stock ROM Parity — Wave 2 Backlog

Carried forward from Wave 1 (`2026-10-07-parity-wave-1.md`, merged 2026-10-07). Each item was found and verified during Wave 1's per-task or whole-branch reviews. The behavioral reference is still stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`, git-ignored; re-clone `MUDOmnibus/Rom24b6` if missing).

## Owner decision needed before deploy

- **Played-time migration.** Every existing pfile has `played: 0`, because the old code never accumulated it. With Wave 1's real `xp_compute` and live `current_time`, stock's `time_per_level` math cuts XP sharply for existing players until they log real hours: a level-25 player gets about 1/6 of normal XP for about 75 hours, and a level-10 player gets 5/12. The options are a one-time load migration (for example `played = level * 3 * 3600` when `played == 0 and level > 1`), or accepting the change and announcing it.

## High priority (players will notice)

1. **Pet persistence:** stock `fwrite_pet` / `fread_pet`. Pets can now be bought (Wave 1), but they are cleared at load and extracted at quit, so the gold is lost.
2. **`spec_nasty` murders the wrong target** (`special.py` ~185). The `do_murder` branch is unconditional instead of nested in the victim match.
3. **Note/board system** (`note`, `unread`, `idea`, `news`, `changes`, `penalty`). It is missing entirely (large).
4. **Ban system** (`ban`, `permban`, `allow`, plus `check_ban` at login). Missing (medium).
5. **Argument case.** `read_word` lowercases every argument, so `say Hello There` gives `hello there`. Stock preserves case where the command uses the raw argument.
6. **`acid_effect`:** a non-container item that fails the roll is never destroyed (`extract()` sits inside `if item.inventory:`), and the armor-etch branch sets AC slots to lists, which corrupts the wearer's armor until the next login `reset()`.
7. **Two-handed weapon + shield.** The port's equipment model puts a two-handed weapon in both main_hand and off_hand. Stock NPCs can wear both. As a result, 10 E resets leave a shield in inventory (logged at warning). `Living.reset()` also counts a two-handed weapon's affects twice at login.

## Medium

8. **Music/jukebox** (`play`, `song_update`). Missing (medium).
9. **Help paging** (`page_to_char`, so `scroll` works) and help substring matching (it prints every hit).
10. **Port-wide audit of `//` with possibly-negative operands.** C `/` truncates toward zero; use `game_utils.c_div` (added in Wave 1). Likely sites: alignment, AC, saves and damage modifiers.
11. **`do_flags`:** the `=` branch reads `old_flag.bit` off a dict key (AttributeError), and the `resist` / `immunity` field-prefix direction is reversed (stock `str_prefix(arg3, "resist")`). Immortal-only.
12. **`handler_magic.obj_cast_spell`:** the killer-flag loop never resolves its loop variable (dead code). Stock flags the attacker.
13. **`GET_AGE` / `Pc.age`** use `time.time()`, while stock uses the current_time-based formula.
14. **`raw_kill`** uses `set_bit` for race affects where stock assigns them.
15. **Stale-id guards at load:** `Living.extract` indexes `instance.global_instances[item_id]` without a guard, and a slot id with no item file makes `Items.load` raise at login.
16. **`do_clone`** of a mob copies only the first slot of a two-handed weapon.

## Low / test coverage

- Untested but code-verified: weather excludes a sleeping outdoor player; affects `paf_last` suppression; non-stock command resolution; 5 of 10 `.get`-skip loop sites; `save.fwrite_obj` (dead code).
- The dragon-breath item-burn outcome is not asserted (the crash is fixed and tested).
- Load repair of None `act` / `comm` uses default 0 instead of `living.py` defaults (affects only already-corrupted pfiles).
- `m_reset`'s `occupant` rename differs from stock's variable reuse in edge cases that are absent from shipped data.
- `g_e_reset` logs an unmapped `arg3` and an occupied slot with one message. The boot instance count is not pinned by a test.
- `mult_argument` uses `isdigit` where stock uses `atoi` prefix parsing.
- Existing pfiles keep pre-fix `condition` values (no migration).
- Test hygiene: tests share one booted world (state leaks between tests), and some older tests swap `PLAYER_DIR` by hand where the autouse fixture now covers it.

## Then: Phase 2 (extension platform for KBK)

After stock parity, see `~/.claude` memory `goal-rom-parity-then-kbk-pack`. Phase 2 needs a spec for:
- a generic event/hook bus with cancellable events (damage, death, PK check, XP/level, creation, login, tick), which is also the "event processing paradigm" evaluation noted in the live-error-reporting spec;
- rule overrides;
- a class registry with default skill levels;
- table override/merge;
- pluggable creation steps;
- a pulse registry;
- flags as data;
- a fuller prog trigger set (object progs);
- an extended affect model;
- declared pfile fields.
