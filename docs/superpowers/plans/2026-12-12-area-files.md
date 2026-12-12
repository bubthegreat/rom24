# Area Files Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Area files hold named, checked fields plus one section per pack, instead of raw dumps of engine objects.

**Architecture:** One pydantic row model per thing in an area folder (`src/rom24/area_files.py`), and one registry of pack sections (`src/rom24/sections.py`) that the player files will share. The loader checks each row, then builds the same templates as today. A scratch script converts the 49 stock folders once. The code that saved and loaded live rooms, mobs and areas is dead (only players are saved) and goes.

**Tech Stack:** pydantic 2, pytest, ty, ruff, uv.

**Spec:** `docs/superpowers/specs/2026-11-28-extension-platform-design.md`, section 6 (area files)

**Execution:** native, flags and tables rules apply (one fresh reviewer, all 61 sweeps, then fast-forward local master). The owner asked to keep going without plan reviews (2026-12-12).

**Next plan:** player files (section 6, second half).

## Global Constraints

- All 61 sweeps against stock C pass with only core enabled.
- The booted world is the same: every template has the same value in every attribute the engine reads.
- Player files do not change in this plan.
- `ty check src tools --error-on-warning` and `ruff check src tools --select ANN` stay clean. The suite passes on Python 3.14 and 3.12.
- Always `--no-cov -p no:cacheprovider`. Never stash. uv only. No push, no deploy.

## Facts this plan rests on (measured 2026-12-12)

- `src/areas` is 18 MB. Of an `Npc`'s 74 saved fields, 24 differ between mobs; of an object's 41, 14 differ; of a room's 25, 12.
- `Room.save`, `Npc.save`, `Area.save`, `instance.load` and their `load` halves have no live caller: `instance.save` saves players only.
- `Exit.name` and `Reset.name` are made-up labels ("Exit  3004 to 3003") that nothing reads.

## Review Focus

1. A misspelled field in an area file: the error names the file, the row (its vnum) and the field, and no half-loaded area stays. (Task 2)
2. A room, mob or object with a section of a pack that is off: the data is kept on the template, unread, and reaches each live copy. (Task 1, 2)
3. Two live mobs from one template: changing one's pack section leaves the other and the template alone. (Task 2)
4. A flag name a pack added, or a core name a pack overrode, in an area file: both load. (Task 2)
5. An exit to a missing room, a key of -1, and an exit with no keyword: as before. (Task 2)

---

### Task 1: pack sections

**Files:**
- Create: `src/rom24/sections.py`, `tests/test_sections.py`
- Modify: `src/rom24/api.py`

**Interfaces (produces):**
- `type Kind = Literal["area", "room", "mob", "object", "player"]`
- `class Section(pydantic.BaseModel)`: base for a pack's section. `extra="forbid"`, strict, not frozen, `validate_assignment=True`, and every field must have a default (so a thing with no saved section starts with one).
- `section(kind: Kind, pack: str)`: a class decorator that registers a `Section` subclass. Two classes for one kind and pack raise `SectionError`. Exported as `api.section`, with `api.Section`.
- `read(kind: Kind, saved: dict[str, Any]) -> dict[str, Section | Any]`: each known pack's data as its model, each unknown pack's data as it is. Every registered pack that is missing gets a default section.
- `write(held: dict[str, Section | Any]) -> dict[str, Any]`: the JSON form. A section that equals its defaults is left out.

- [ ] **Step 1:** Write `tests/test_sections.py`: a registered section reads into its model; a missing one gets defaults; an unknown pack's data comes back unchanged through `read` and `write`; a default section is not written; a wrong field and a wrong type raise an error that names the pack and the field; a field without a default is refused at registration; a second class for the same kind and pack is refused; the same class registered twice is fine.
- [ ] **Step 2:** Run. Expected: import error. **Step 3:** Write it. **Step 4:** Run. Expected: pass. Commit.

### Task 2: the area file models, the loader, and the converted files

**Files:**
- Create: `src/rom24/area_files.py`, `tests/test_area_files.py`
- Modify: `src/rom24/area_loader_json.py`, `src/rom24/world_classes.py`, `handler_room.py`, `handler_npc.py`, `handler_item.py`, every `src/areas/*/*.json`, `tools/stock_audit/audit_areas.py`
- Delete: `src/rom24/area_convert.py`, `tests/test_area_convert.py`, `tests/test_area_roundtrip_spike.py`, `tools/stock_audit/fix_area_data.py`, `tools/stock_audit/fix_area_cr.py` (one-off tools for the old form, done)

**Interfaces:**
- Consumes: `sections.read`, `flags.Names`, `const.Row`.
- Produces (all subclass `const.Row`; a field equal to its default is left out of the file):
  - `AreaRow`: `name`, `credits`, `file_name`, `index`, `min_vnum`, `max_vnum`
  - `RoomRow`: `vnum`, `name`, `description`, `sector_type`, `room_flags` (RoomFlag names), `heal_rate=100`, `mana_rate=100`, `owner=""`, `clan=None`, `extra_descr=[]`, `exits={}` (keys `north east south west up down`)
  - `ExitRow`: `to` (a room vnum or None), `description=""`, `keyword=""`, `key`, `flags` (ExitFlag names)
  - `MobRow`: `vnum`, `name`, `short_descr`, `long_descr`, `description`, `race`, `sex`, `level`, `alignment`, `group=0`, `act`, `affected_by`, `off_flags`, `imm_flags`, `res_flags`, `vuln_flags`, `form`, `parts` (flag names), `hitroll`, `hit_dice`, `mana_dice`, `dam_dice`, `dam_type`, `armor`, `start_pos`, `default_pos`, `wealth`, `size`, `material`, `spec_fun=None`
  - `ObjectRow`: `vnum`, `name`, `short_descr`, `description`, `material`, `item_type`, `extra_flags`, `wear_flags` (flag names), `value`, `level`, `weight`, `cost`, `condition`, `affects=[]`, `extra_descr=[]`
  - `AffectRow`: `location`, `modifier`, `level`, `where=TO_OBJECT`, `bitvector=0`; `ExtraDescrRow`: `keyword`, `description`
  - `ResetRow`: `command`, `arg1`, `arg2`, `arg3`, `arg4`; `ShopRow`: `keeper`, `buy_type` (a list), `profit_buy`, `profit_sell`, `open_hour`, `close_hour`; `HelpRow`; `SocialRow`
  - `AreaRow`, `RoomRow`, `MobRow` and `ObjectRow` also have `packs: dict[str, Any] = {}`.
  - `load(path, row: type[R]) -> list[R]`, whose errors read `bad area file <path>: row <vnum or number>, field '<field>': <reason>`.
- `Area`, `Room`, `Npc` and `Items` gain `packs`, filled by `sections.read`.

- [ ] **Step 1:** Record every attribute of every area, room, exit, mob, object, reset and shop template after `load_areas_json` on the old code, and of helps and socials.
- [ ] **Step 2:** Write `tests/test_area_files.py`: the error text for a misspelled field, for a bad flag name, and for a missing field; a section for a known pack and one for an unknown pack on a room, a mob and an object, followed to a live copy; two live mobs do not share a section; a closed, locked exit with a keyword; a row equal to its defaults writes nothing but its required fields. Run. Expected: import error.
- [ ] **Step 3:** Write the models and the loader. Convert the files with a scratch script that loads each old file with the old reader, builds the row, and writes it with `model_dump(mode="json", exclude_defaults=True)`. Keep the order of rows. Indent 1 space, so a diff stays readable and the files stay small.
- [ ] **Step 4:** Compare with the record. Expected: the same, apart from `Exit.name` and `Reset.name` (deleted), and `packs` (new, empty).
- [ ] **Step 5:** Run `tools/stock_audit/audit_areas.py` before and after. Expected: the same report. Run the suite, ty and ruff. Commit.

### Task 3: dead world saving

**Files:**
- Modify: `src/rom24/world_classes.py`, `handler_room.py`, `handler_npc.py`, `affects.py`, `handler_game.py`, `instance.py`, and the codec tests
- Delete: from `Area`, `Room`, `Npc`, `Exit`, `Reset`, `Shop`, `Gen`, `SOCIAL_DATA`, `HELP_DATA`, `Affects`: `to_json`, `from_json`, `save` and `load`; `Room.special_inventory`; `instance.load`; the parts of `Npc.__init__` that load saved items; fields that nothing reads (`Exit.key_vnum`, `Shop.keeperTemplate`, and others found by grep)

- [ ] **Step 1:** For each name, grep src, tools and tests. Keep what player files still need: the codecs of `Pc`, `Items`, `AFFECT_DATA`, `ExtraDescrData`, `Equipped`, `TwoFactorAuth` (the next plan replaces them).
- [ ] **Step 2:** Delete. A test that only tested a deleted codec goes; a test that used one to look at an object reads the object instead.
- [ ] **Step 3:** Run the suite, ty and ruff. Commit.

### Task 4: final check

- [ ] **Step 1:** Suite on 3.14 and 3.12. Boot time no worse than before.
- [ ] **Step 2:** All 61 sweeps. Expected: exit 0 for each.
- [ ] **Step 3:** One fresh reviewer. Fix what it finds. Fast-forward local master.
