# Registries with Sources, and Specials by Name — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Every thing that pack or area code registers goes through one registry that knows which file it came from, races and classes are one object each with data and behavior, and a mob holds the name of its special procedure.

**Architecture:** A new `rom24/registry.py` has a `Kind` for each kind of thing (command, spell, special, prog, race, class, section) around the live table that the engine already reads. While a file loads, what it registers is collected; after the last line ran, all of it goes into the live tables in one step, or none. Each entry is a layer with its source, so an override sits on top of what it replaces.

**Tech Stack:** Python 3.12+, pydantic, pytest. No new dependency.

**Spec:** `docs/superpowers/specs/2026-11-28-extension-platform-design.md` sections 1, 3 (collisions) and 4 ("The world holds names, not code"). Order-of-work step 3.

## Global Constraints

- With only the core pack, the game is exact stock: all 61 sweeps pass, RNG trace included.
- No KBK-specific code in `src/rom24/`. One mechanism for one job. Least code.
- "two sources claiming the same name, vnum trigger or decision slot is a load error that names both sources, unless the later one declares an override."
- "Pack and area code" reload live later (step 5): no live table may hold something a reload cannot find by its source.
- uv only; `ty check src tools --error-on-warning` and `ruff check src tools --select ANN` clean; suite green with `--no-cov` on 3.14 and 3.12.
- Local master only. No push, no deploy.

## Review Focus

1. A pack file that raises half way: nothing it registered before the error stays. (Task 1)
2. A pack overrides a command, then its file is taken away: the core command is back, at its place. (Task 1)
3. A mob whose special no loaded code has: the mob lives, acts as if it had none, and `mstat` still names it. (Task 3)
4. A saved player whose race or class no loaded pack has. Today: race reads as human, class as None. Same after. (Task 2)
5. `tableload` in a live game: rows of races and classes keep their classes' behavior. (Task 2)

---

### Task 1: the registry

**Files:**
- Create: `src/rom24/registry.py`, `tests/test_registry.py`
- Modify: `src/rom24/interp.py`, `src/rom24/const.py` (register_spell), `src/rom24/prog_triggers.py`, `src/rom24/sections.py`, `src/rom24/packs.py`, `src/rom24/area_loader_json.py`, `src/rom24/api.py`
- Test: `tests/test_pack_code.py`, `tests/test_area_files.py`, the prog tests

**Interfaces — Produces:**
```python
class CollisionError(ValueError)                      # names both sources
class Kind[K: Hashable, V]:
    def __init__(self, name: str, table: dict[K, V], changed: Callable[[K, V | None], None] | None = None)
    def add(self, key: K, thing: V, override: bool = False) -> None
    def source(self, key: K) -> str | None            # who the live entry is from
def load(path: str, source: str) -> None              # import a file as `source`, e.g. "core/commands/do_look.py"
def unload(source: str) -> None
def sources() -> dict[str, dict[str, int]]            # source -> {kind name: how many entries}
packs.load_code(directory: str, owner: str) -> None   # every *.py but _*.py, sorted, each in a boundary guard
interp.COMMANDS, const.SPELLS, prog_triggers.PROGS, sections.SECTIONS   # the Kinds
```

Rules:
- Inside `load`, `add` only collects. After the import, every key is checked, then applied: first the source's old layers that are gone, then the new ones. A check that fails applies nothing.
- A key that has a layer from another source needs `override=True`. `override=True` on a key nobody has is an error too (as `__override__` in a table).
- One file may not add two different things under one key. The same thing twice is fine.
- Outside `load` (a test, the engine) `add` applies at once, as source `"the engine"`, over anything.
- A table entry without a layer counts as from `"the engine"`.
- Replacing keeps the key's place in the table. `changed(key, thing or None)` runs for each key whose live thing changed.
- `load` puts the module in `sys.modules` under `rom24_pack.<source with / as . , no .py>` before it runs (pydantic looks there for a class's annotations), and puts the old one back when it fails.
- A command's function also becomes `Living.<its __name__>` as today; that is a second Kind, `"command function"`, so a pack's `do_look` under another command name is a collision, not a silent replacement.
- Progs: one table `{(trigger, vnum): [(keyword or None, func), ...]}`. One file may add several under one key.
- `prog_triggers.clear()` goes: `load_areas_json` unloads every source that starts with `areas/` first.
- An area folder's every `*.py` loads (not only `progs.py`), before its rows.
- Gone: `cmd_table`'s `None` placeholders (`COMMAND_ORDER` ranks), `const.spell_lookup_dict` (nothing reads it), `packs._import_file`, `area_loader_json._load_progs`.

- [ ] **Step 1: failing tests** in `tests/test_registry.py`: each rule above, by name:
  `test_a_file_registers_all_or_nothing`, `test_two_sources_for_one_name_is_an_error_naming_both`, `test_an_override_is_declared_and_has_something_to_override`, `test_unloading_an_override_brings_the_old_one_back_in_place`, `test_loading_again_replaces_and_drops_what_is_gone`, `test_a_reload_of_the_overridden_file_stays_under_the_override`, `test_a_file_that_fails_again_keeps_its_old_version`, `test_sources_counts_each_kind`, `test_a_commands_function_name_cannot_be_taken_silently`, `test_two_files_cannot_both_claim_a_mobs_trigger`, `test_every_code_file_of_an_area_loads`.
- [ ] **Step 2:** run them, see them fail on the missing module.
- [ ] **Step 3:** build it and move the five registrations onto it. `api.register`, `api.command`, `api.spell`, the `on_*` decorators and `api.section` take `override: bool = False`.
- [ ] **Step 4:** the new tests, `tests/test_pack_code.py`, `tests/test_sections.py`, prog tests green. Compare before and after: the order of `interp.cmd_table`, `ordered_commands()`, `skill_table` (a script on the base export and on the tree, equal output).
- [ ] **Step 5:** commit `feat(registry): everything code registers knows its source and goes in whole`.

### Task 2: races and classes are one object each

**Files:**
- Modify: `src/rom24/const.py`, `src/rom24/database/tracker.py`, `src/rom24/database/read/read_tables.py`, `src/rom24/living.py`, `src/rom24/handler_pc.py`, `src/rom24/nanny.py`, `src/rom24/update.py`, `src/rom24/api.py`, `do_flee.py`, `do_pose.py`, `do_mset.py`, `do_who.py`, `do_whois.py`
- Modify data: `race_table.json` (+ the fields of `pc_race_table.json`), `guild_table.json` (+ `titles` from `title_table.json`, `poses` from `do_pose.py`); delete `pc_race_table.json`, `title_table.json`
- Create: `src/packs/core/races/human.py`, `src/packs/core/guilds/thief.py`; `pack.json` `code_dirs` gains both
- Test: `tests/test_race_and_guild.py`, `tests/test_pack_adds_race.py`, `tests/test_table_rows.py`

**Interfaces — Produces:**
```python
class Race(Row):      # was race_type; pc_race is gone
class PcRace(Race):   # who_name, points, class_mult, skills, stats, max_stats, size
    def stat_cap(self, stat: int, prime: bool) -> int    # stock get_curr_stat: max_stats + 4, + 2 when prime
    def train_cap(self, stat: int, prime: bool) -> int   # stock get_max_train: max_stats, + 2 when prime
class Guild(Row):     # was guild_type; + titles: list[[man, woman]] (MAX_LEVEL + 1), poses: list[[to char, to room]]
    def flees_unseen(self, ch: Living) -> bool           # False; draws no number
const.pc_race_table   # the PcRace objects of race_table, the same ones
api.race(name, override=False), api.guild(name, override=False)   # decorators for a subclass of PcRace/Race, Guild
api.Race, api.PcRace, api.Guild
```
Rules: the table row is the data; the class only adds behavior (and fields: its row must have them). `read_tables` builds a row with the class registered for its key, else with `PcRace` when the row has `points`, else `Race`; `Guild`. `Human.stat_cap` is one more always, `Human.train_cap` one more when prime (handler.c get_curr_stat, get_max_train). `Thief.flees_unseen` is `number_percent() < 3 * (level / 2)` (fight.c do_flee). When a class file loads after the tables are filled, its row is built again with it.

- [ ] **Step 1: failing tests**: human and elf caps for a prime and a plain stat; a thief's flee draw, and no draw for a warrior; `test_a_pack_race_brings_its_own_class` (a pack's row + subclass with an extra field, its override method used by `ch.stat`); `test_a_class_without_a_row_is_told` (logged at table load); `test_tableload_keeps_the_behavior`; `test_an_unknown_race_or_class_reads_as_before`; a title table one short is refused and names the field.
- [ ] **Step 2:** see them fail. **Step 3:** build. Move the data with a script; check that every old value is in its new place.
- [ ] **Step 4:** `tools/stock_audit` table report equal before and after; suite green.
- [ ] **Step 5:** commit `feat(races): a race and a class are one object, with data and behavior`.

### Task 3: specials by name

**Files:**
- Modify: `src/rom24/special.py`, `src/rom24/handler_npc.py`, `src/rom24/object_creator.py`, `src/rom24/update.py`, `do_mstat.py`, `do_string.py`, `src/rom24/api.py`, `src/rom24/area_loader_json.py`
- Test: `tests/gameplay/test_mob_specials.py` and the tests that set `spec_fun` to a function

**Interfaces — Produces:** `special.SPECIALS` (Kind over `spec_table`), `special.run(ch: Npc) -> bool | None`, `@api.special(name, override=False)`; `Npc.spec_fun: str | None`.

- [ ] **Step 1: failing tests**: `test_a_mob_holds_the_name_of_its_special`; `test_a_reloaded_special_is_used_by_a_living_mob`; `test_a_mob_with_an_unknown_special_acts_without_one` (no error, `mstat` shows the name, the area load logs it once per name with the area's); `string mob spec` sets the first match's name, clears on no match.
- [ ] **Step 2:** fail. **Step 3:** build. **Step 4:** green.
- [ ] **Step 5:** commit `feat(specials): a mob holds its special's name, looked up at each tick`.

### Task 4: gates

- [ ] Suite on 3.14 and 3.12, `ty`, `ruff`. Boot time and one pulse timed against the base: no slower than 5 %.
- [ ] One opus review of the branch; fix pass.
- [ ] All 61 sweeps on a frozen copy; fast-forward local master; update spec ("Order of work") and memory.
