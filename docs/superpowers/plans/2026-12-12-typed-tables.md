# Typed Tables Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Table rows in pack JSON have named fields that are checked when read, so a pack cannot shift or misspell a column silently.

**Architecture:** Each row type in `const.py` and `tables.py` becomes a frozen pydantic model with the same class name and field names. `read_tables` checks each row and names the file, row and field of any mistake. A scratch script converts the core JSON once.

**Tech Stack:** pydantic 2 (new runtime dependency), pytest, ty, ruff, uv.

**Spec:** `docs/superpowers/specs/2026-11-28-extension-platform-design.md`, section 5

**Depends on:** `2026-12-12-typed-flags.md`, merged. Race rows use its flag classes.

## Global Constraints

- All 61 sweeps against stock C pass with only core enabled. Stock-visible output does not change.
- Row class names and field names stay (`const.race_type`, `.fMana`), so code that reads a field does not change.
- Saved player and area files do not change.
- `uv run --no-sync ty check src tools --error-on-warning` and `uv run --no-sync ruff check src tools --select ANN` stay clean.
- Always pass `--no-cov -p no:cacheprovider` to pytest. Never stash, in any form.
- uv only. No push, no deploy. The conversion script stays in the scratchpad.

## Facts this plan rests on (checked 2026-12-12)

- pydantic 2.14.4 installs on Python 3.14 with a ready-built wheel. ty 0.0.109 checks its models: it flags a wrong argument type and a wrong field name.
- No code reads a table row by position. Three places build or copy a row: `api.py:347` (a spell), `test_command_args.py:194` and `test_audit_magic1.py:181`.
- A pack cannot override a row today. `__override__` is read only from a row that is a JSON object, and these rows are lists. Named rows fix that.
- No saved file holds a row of these tables, apart from the flag rows the flags plan already handles.
- Four tables have no row type and stay as they are: `sex_table`, `size_table`, `title_table` and the spell lookup.

## Review Focus

1. A pack row with a misspelled field: the error names the file, the row and the field. (Task 2)
2. `tableload` with one bad row while players are on: the old tables stay, and the immortal sees the error. (Task 2)
3. A pack overrides one core row with `__override__`: the new row is used, and it keeps the old row's place in the order. (Task 2)
4. A number typed as text (`"3"`) or `1` for `true`: refused, not converted. (Task 1)
5. `tabledump`, then `tableload` of those files: the same tables. (Task 3)

---

### Task 1: row models

**Files:**
- Create: `tests/test_table_rows.py`
- Modify: `pyproject.toml`, `uv.lock` (`uv add pydantic`), `src/rom24/const.py`, `src/rom24/tables.py`, `src/rom24/api.py` (`spell`), `tests/gameplay/test_command_args.py`, `tests/gameplay/test_audit_magic1.py`
- Delete: `tests/test_table_entry_types.py` (its pin on namedtuples ends; `test_each_table_is_a_collections_ordered_dict` moves to the new file)

**Interfaces (produces):**
- `const.Row(pydantic.BaseModel)` with `ConfigDict(frozen=True, extra="forbid", strict=True)`.
- `clan_type`, `position_type`, `race_type`, `pc_race_type`, `skill_type`, `group_type`, `guild_type`, `weapon_type`, `str_app_type`, `int_app_type`, `wis_app_type`, `dex_app_type`, `con_app_type`, `attack_type`, `wiznet_type` and `liq_type` subclass it, with today's fields and types. Each pair of a `TYPE_CHECKING` class and a `namedtuple` call becomes this one class.
- `race_type.act: ActFlag`, `aff: AffectFlag`, `off: OffFlag`, `imm`, `res` and `vuln: ImmFlag`, `form: FormFlag`, `parts: PartFlag`, and `wiznet_type.bit: WizFlag`. In JSON each is a list of flag names, or one name for `wiznet_type.bit`.
- `flags.Names`: the pydantic annotation that reads a list of names into a flag value and writes it back, used as `Annotated[ActFlag, flags.Names(ActFlag)]`.

- [ ] **Step 1:** Write `tests/test_table_rows.py`: a race row from names gives the right flag values and dumps back to the same JSON; `"nope"` as a flag name fails and the message holds `nope`; a missing field, an extra field, `"3"` for a number and `1` for `true` each fail and name the field; a row cannot be changed; `skill_type` takes `null`, `"NULL"` (which gives `SPELL_FUN_NULL`) or a function as `spell_fun`, and dumps the first two back.
- [ ] **Step 2:** Run it. Expected: fail, because the rows are namedtuples.
- [ ] **Step 3:** Write the models. Build rows with keywords at the three places that use positions or `_replace` (`model_copy(update=...)`).
- [ ] **Step 4:** Run it. Expected: pass. The game does not boot until Task 2, so do not commit yet.

### Task 2: named rows on disk

**Files:**
- Modify: `src/packs/core/*.json` (every table with a row type), `src/rom24/database/read/read_tables.py`, `src/rom24/database/tracker.py`, `tests/test_read_tables_layered.py`, `tests/test_pack_adds_race.py`, `tests/gameplay/test_wave7_skill_null_read.py`, `tests/gameplay/test_wave7_boot_reporting.py`

**Interfaces:**
- Consumes: Task 1's models.
- Produces: a row in JSON is an object with the model's field names, plus an optional `"__override__": true`. `SaveToken.tupletype` becomes `SaveToken.row: type[Row] | None`.
- A bad row raises `ValueError("bad table file <path>: row '<key>', field '<field>': <reason>")`, with one line for each mistake in the file.

- [ ] **Step 1:** On the old code, record every table after boot, as field name to value.
- [ ] **Step 2:** Write tests: the error text above for a misspelled field in a pack's race; `tableload` with that file keeps the old table and sends the immortal the text; an addon pack overrides `human` with `__override__`, its values are used and `human` keeps its place; the same without `__override__` is still refused. Run. Expected: fail.
- [ ] **Step 3:** Convert the JSON with a scratch script that zips each list with the old field names and turns race and wiznet flag numbers into names. Keep the row order and the 4-space indent.
- [ ] **Step 4:** Make `_stage` check rows with `row.model_validate`. Delete the `"NULL"` special case and `_SPELL_FUN`.
- [ ] **Step 5:** Compare with the record. Expected: the same tables, values and order.
- [ ] **Step 6:** Run the suite, ty and ruff. Expected: all clean. Commit Tasks 1 and 2 together.

### Task 3: `tabledump`

**Files:**
- Modify: `src/rom24/database/write/write_tables.py`, `tests/gameplay/test_skill_groups.py`

- [ ] **Step 1:** Test: `tabledump` to a temporary folder, then `read_tables` from it, gives equal tables, and the dumped `race_table.json` holds the same data as the core pack's file. Run. Expected: fail.
- [ ] **Step 2:** Write rows with `model_dump(mode="json")`. Delete `_encode`. Run. Expected: pass.
- [ ] **Step 3:** Run the suite, ty and ruff. Expected: all clean. Commit.

### Task 4: final check

- [ ] **Step 1:** Time boot and 1,200 pulses. Expected: boot within 1 second of before, and pulses within 10%.
- [ ] **Step 2:** Run all 61 sweeps. Expected: exit 0 for each, 0 disallowed hunks.
- [ ] **Step 3:** One fresh reviewer reads the whole branch. Fix what it finds.
- [ ] **Step 4:** Fast-forward local master. Mark step 1 done in the platform spec.
