# Armor, weight and level costs a pack may change — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Six new engine decisions for armor, misses, carry limits and level costs, and the KBK pack's answers from KBK's C.

**Architecture:** Each decision is an `@_point(int)` (or `bool`) function in `src/rom24/hooks.py` whose body is the stock rule, moved from where it is now. Callers ask the hook. The KBK pack answers in `src/packs/kbk/hooks/`.

**Tech Stack:** Python 3.12+, pluggy, pytest; gcc for the C comparisons (scratch only).

**Spec:** `docs/superpowers/specs/2026-12-12-armor-and-levels-hooks-design.md`

## Global Constraints

- Stock play unchanged: the 61 stock sweeps pass with only core on; RNG calls stay in the same order.
- No KBK code in `src/rom24/`.
- `uv run --no-sync ty check src tools --error-on-warning` and `ruff check src tools --select ANN` clean.
- pytest always with `--no-cov -p no:cacheprovider`.

## Review Focus

- Positive armor (cursed gear) in KBK: the cut goes negative and damage rises, as in KBK's C.
- Armor at or below -5625 in KBK: the asymptotic branch, integer division toward zero.
- A level-1 or hero KBK player: `exp_for_level(ch, 1) == 0`, the prompt and `score` at hero.
- A stock character whose race has a `class_mult` below 100 (the c_div rule in `exp_per_level`): unchanged.
- A wielded weapon over the KBK limit is dropped when strength falls (affects.py's check uses the hook too).

---

### Task 1: Engine decisions

**Files:**
- Modify: `src/rom24/hooks.py` (decisions section), `src/rom24/fight.py` (one_hit's roll, damage's top), `src/rom24/handler_item.py` (`apply_ac`), `src/rom24/inventory.py` (`can_carry_n`, `can_carry_w`), `src/rom24/living.py` (two wield checks), `src/rom24/affects.py` (wield check), `src/rom24/update.py` (`gain_exp`), `src/rom24/comm.py` (prompt), `src/rom24/nanny.py:769,799`, `src/packs/core/commands/{do_score,do_worth,do_gain,do_advance}.py`
- Test: `tests/test_rule_hooks.py`

**Interfaces:**
- Produces (all in `rom24.hooks`):
  - `armor_cut(victim: Living, dam: int, dam_type: int) -> int` — stock returns `dam`.
  - `swing_missed(ch: Living, victim: Living, dt: int | str, dam_type: int, skill: int) -> bool` — stock: one_hit's thac0 code through the diceroll test, as it is.
  - `armor_times(slot: str) -> int` — stock: apply_ac's table, 0 for others.
  - `exp_for_level(ch: Pc, level: int) -> int` — stock: `ch.exp_per_level(ch.points) * level`.
  - `carry_count(ch: Living) -> int`, `carry_weight(ch: Living) -> int`, `wield_weight(ch: Living) -> int` — stock: the current ordinary formulas (`wield_weight` returns `str_app[...].wield * 10`).

- [ ] **Step 1: Write failing tests** in `tests/test_rule_hooks.py`, using test_hook_questions.py's `pack` fixture style: for each decision, (a) the stock answer equals the old formula for a made pc (e.g. `hooks.exp_for_level(ch, 5) == ch.exp_per_level(ch.points) * 5`, `hooks.armor_times("body") == 3`, `hooks.armor_times("left_finger") == 0`, `hooks.armor_cut(ch, 40, DAM_SLASH) == 40`); (b) a pack's answer reaches the caller: a pack halving damage makes `fight.damage` take half; a pack answering `swing_missed` True makes every `one_hit` miss; a pack's `exp_for_level` changes the prompt's `%X` and levels a player in `gain_exp`; a pack's `carry_weight` changes `can_carry_w()` for a mortal but not an immortal; a pack's `wield_weight` of 0 refuses `wield`.
- [ ] **Step 2: Run** `uv run --no-sync pytest tests/test_rule_hooks.py --no-cov -p no:cacheprovider -q` — Expected: FAIL, `AttributeError: module 'rom24.hooks' has no attribute ...`.
- [ ] **Step 3: Implement** the decisions and point every caller in Files at them.
- [ ] **Step 4: Run** the new tests, then the whole suite and ty — Expected: all pass.
- [ ] **Step 5: Commit** `feat(hooks): a pack may change armor, misses, carry limits and level costs`.

### Task 2: KBK's answers

**Files:**
- Create: `src/packs/kbk/hooks/armor.py` (armor_cut, swing_missed, armor_times), `src/packs/kbk/hooks/weight.py` (carry_count, carry_weight, wield_weight with KBK's str_app carry/wield and dex_app carry columns)
- Modify: `src/packs/kbk/hooks/experience.py` (exp_for_level, KBK's race and class xpadd tables), `src/packs/kbk/README.md`
- Test: `src/packs/kbk/tests/in_game/test_rules.py`

**Interfaces:**
- Consumes: Task 1's decisions.
- Produces: `armor.redux(ac: int) -> float` (KBK calculate_ac_redux, in float32), `experience.per_level(race: str, guild: str, level: int) -> int` (KBK exp_per_level).

- [ ] **Step 1: Write failing tests**: `redux` and the cut equal values taken from KBK's compiled C at ac in {200, 0, -75, -750, -5624, -5625, -5626, -9000, -20000} and dam in {1, 7, 100, 999, 3000} (fill the table from the scratch C build); `per_level("dwarf", "necromancer", 1) == 1850`, `per_level("human", "warrior", 51) == 7500`; `exp_for_level(ch, 1) == 0` and `exp_for_level(ch, L) == per_level(..., L-1) * (L-1)`; `swing_missed` is False; `armor_times("left_finger") == 1`; carry limits at str/dex 18, level 10: `can_carry_n() == 21 + 1 + 3`, `can_carry_w() == 21 + 80 + 300`, wield limit 54.
- [ ] **Step 2: Run** `PYROM_PACKS=kbk uv run --no-sync pytest src/packs/kbk/tests/in_game/test_rules.py --no-cov -p no:cacheprovider -q` — Expected: FAIL (no module / stock answers).
- [ ] **Step 3: Implement**; float32 by `struct` round-trip after each float op; level cost in double as C.
- [ ] **Step 4: Compare** with KBK's C over ac −20000..2000 × dam 0..3000 (step 7) and every race × class × level 1..51 in scratch — Expected: 0 differences. Run KBK tests, suite, ty — Expected: pass.
- [ ] **Step 5: Commit** `feat(kbk): KBK's armor, weight limits and level costs`; README: move these out of "does not yet do".

### Task 3: Review and merge

- [ ] One fresh reviewer (opus) over the branch; one fix pass; 61 sweeps (`$S/all.sh`) exit 0; fast-forward local master; owner's files unchanged.
