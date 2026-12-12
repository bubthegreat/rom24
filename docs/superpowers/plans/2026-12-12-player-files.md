# Player Files Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Player files hold named, checked fields plus one section per pack. A one-time tool converts the old files. The old object codec leaves the engine.

**Architecture:** `src/rom24/player_files.py` holds one pydantic model per file: the login stub, the character, and each object. `Pc` and `Items` fill a model to save and are filled from one to load. Everything that exists only to read older files (the codec, the list-order flip, the wave-4 repairs, the extra-description guesses) moves to `tools/convert_players.py`. The game refuses to boot on a folder that still holds old files.

**Tech Stack:** pydantic 2, pytest, ty, ruff, uv.

**Spec:** `docs/superpowers/specs/2026-11-28-extension-platform-design.md`, section 6 (player files)

**Execution:** native, as the area files plan.

## Global Constraints

- All 61 sweeps against stock C pass with only core enabled.
- The converter reads one folder and writes another. It never writes into the folder it reads, and refuses a target that is not empty.
- A character that went through the converter is the same in play as one the old build loads from the old file. Proven by loading each on its own build and comparing every field.
- No data is dropped silently: every key of an old file is either carried over or on a list in the tool that says why not.
- `ty`, `ruff ANN`, the suite on 3.14 and 3.12 stay clean.
- Always `--no-cov -p no:cacheprovider`. Never stash. uv only. No push, no deploy. The owner's `src/data/players` is only ever read, through a scratch copy.

## Decisions

- **Files stay as they are on disk:** `login.json`, `player.json`, `inventory/<id>-item.json`. Each starts with `"format": 2`. A file without it is an old one.
- **Unknown core keys are refused** (the error names file and field). A wrong file must not load half. An unknown *pack* section is kept.
- **Saving checks too.** A value of the wrong type stops the save before any file is written, keeps the old files, and is reported like any other error.
- **An old folder stops the boot** with the count of old files and the command to run. A file that turns up later raises the same error at login, and never counts as "no such player".
- **What is saved** is what stock's fwrite_char and the port need. Values that the load resets or works out again (carry weight, race bits, session fields, `is_*` marks, the room's instance id) are no longer written.
- Flags are lists of names, with `bit_<n>` for one nobody names.

## Review Focus

1. A player saved, loaded, saved again: the same files, byte for byte, apart from times. (Task 1)
2. A section of a pack that is off survives login, play and logout. (Task 1)
3. A container in a container, a worn object, a pet with affects, two pfiles that share an object id: as before. (Task 1)
4. The converter on a damaged file (not JSON, missing keys, an unknown vnum): it names the file, goes on with the others, and says at the end what it could not convert. (Task 2)
5. A player folder with a mix of old and new files: boot refuses and names the count. (Task 3)

---

### Task 1: the models, and saving and loading through them

**Files:**
- Create: `src/rom24/player_files.py`, `tests/test_player_files.py`
- Modify: `src/rom24/handler_pc.py`, `handler_item.py`, `pet_persist.py`, `nanny.py` (PfileView), `auth.py`, `equipment.py`, `handler_game.py`, `world_classes.py`, `src/packs/core/commands/do_delete.py`, every test that reads or writes a pfile by hand. The two tests of an inlined reply and room (`test_audit_act_comm_move.py`) go: no class registers itself from JSON any more

**Interfaces (produces):**
- `player_files.FORMAT = 2`; `class OldFileError(ValueError)`; `class PlayerFileError(ValueError)`
- `LoginFile`, `PlayerFile`, `ObjectFile`, `PetFile`, `AffectFile`, all `const.Row` models
- `read(path, cls: type[F]) -> F` and `write(path, file: Row) -> None` (through `atomic_file`)
- `Pc.file() -> PlayerFile`, `Pc.load(name)`; `Items.file(keep) -> ObjectFile`, `Items.load(...)`
- `Pc.packs`, kind "player", filled by `sections.read`. An object's file holds its `packs` part when it differs from its index's; without one, a loaded object starts with the index's.

- [ ] **Step 1:** On the old code, record for each of the six scratch characters and for a generated set (every class and race, worn gear, nested bags, affects, pets, aliases, notes, strings with odd characters) the state after one save and one load.
- [ ] **Step 2:** Write `tests/test_player_files.py`: round trip of the generated set; a save of an unchanged character gives the same files; unknown core key, wrong type and old form are refused with the file and the field; a pack section round-trips, also while its pack is off; a save with a bad value leaves the old files alone; an object equal to its index writes only its vnum, id and what stock writes. Run. Expected: import error.
- [ ] **Step 3:** Write the models and move `Pc` and `Items` onto them. Delete the codec methods and the saves without a player name. Keep the copy rules for shared ids.
- [ ] **Step 4:** Compare with the record. Run the suite, ty, ruff, and the sweeps `persist`, `login_paths`, `connections`, `creation`. Commit.

### Task 2: the converter

**Files:**
- Create: `tools/convert_players.py`, `tests/tools/test_convert_players.py`
- Delete from the engine: `instance.to_json`, `instance.from_json`, `flags.saved`, `from_saved`, `saved_item`, `item_from_saved`, `LIST_ORDER`, `REPAIRS`, `_repair_wave4`, `repair_old_pet`, the dict form of aliases, `split_index_tail` and `index_copy_unknown`, `tools/pfile_scan.py` and its test (the converter reports the same cases)

**Interfaces (produces):** `uv run python tools/convert_players.py <old folder> <new folder>`. Exit 0 when every player converted, 1 when some did not (named on stderr), 2 for a wrong argument.

- [ ] **Step 1:** Tests: the two fixture characters (`master_pfile`, `wave2_pfile`) and the old whole-table form convert, and load with the values the old build gives them (recorded as literals); each repair; a damaged file; a target that is not empty; the source folder is unchanged (hash before and after).
- [ ] **Step 2:** Write the tool: read the old JSON, undo the codec, apply the repairs, build the models, write. Convert the repository's test fixtures only where a test needs the new form.
- [ ] **Step 3:** Convert a scratch copy of the owner's folder. Compare each character with the old build's load. Commit.

### Task 3: the boot check and the operator's notes

**Files:**
- Modify: `src/rom24/db.py`, `DEPLOYMENT.md`, `README.md` if it names the old form
- Test: `tests/test_player_files.py`

- [ ] **Step 1:** Test: a folder with old files makes `boot_db` raise `OldFileError`, whose text holds the count and the command; a folder with only new files, or none, boots.
- [ ] **Step 2:** Write it into the walk that already reads every login stub. Add the upgrade steps to `DEPLOYMENT.md`: snapshot, convert a copy, swap, roll back.
- [ ] **Step 3:** Run the suite, ty and ruff. Commit.

### Task 4: final check

- [ ] Suite on 3.14 and 3.12, all 61 sweeps, one fresh reviewer, fast-forward local master.
