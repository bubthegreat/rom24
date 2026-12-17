# Typed Flags Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** One `IntFlag` system replaces `bit.Bit`, `item_flags.ItemFlags` and the 10 `*_flags.json` tables, and a pack can add its own flag bits.

**Architecture:** A new module, `src/rom24/flags.py`, holds one `IntFlag` class per flag family, the name registry, the function that adds a pack's flag, and the reader and writer for today's saved form. Scratch scripts then move every caller. Files on disk keep today's form. Platform step 2 changes that form, with its converters.

**Tech Stack:** Python 3.14 `enum.IntFlag`, pytest, ty, ruff, uv. `libcst` for the scratch scripts only (`uv run --with libcst`), never a project dependency.

**Spec:** `docs/superpowers/specs/2026-11-28-extension-platform-design.md`, section 7

**Next plan:** `2026-12-12-typed-tables.md` (section 5) starts after this one is merged.

## Global Constraints

- All 61 sweeps against stock C pass with only core enabled. Stock-visible output does not change.
- Saved files do not change form: player files, item files and area files written after this plan hold the same data under the same keys as before. Older builds can still read them.
- `uv run --no-sync ty check src tools --error-on-warning` and `uv run --no-sync ruff check src tools --select ANN` stay clean.
- Always pass `--no-cov -p no:cacheprovider` to pytest. Never stash, in any form.
- uv only. No push, no deploy. Codemod scripts stay in the scratchpad and are not committed.

## Facts this plan rests on (measured 2026-12-12)

- **`~` drops pack bits.** With stock's `AffectFlag` (highest bit 29) and KBK's CAMOUFLAGE on bit 30, `x & ~AffectFlag.BLIND` also clears CAMOUFLAGE. Python builds `~` only as wide as the class's highest bit. An override in a shared base class does not help, because `EnumType` puts its own `__invert__` on each subclass. The fix is one extra member on every class: `ANY = (1 << 64) - 1`. It is an alias, so iteration skips it, and `~` then covers 64 bits.
- **Cost.** A flag test goes from 0.06 µs to about 0.5 µs. The stock world (2,182 mobs, no players) makes 2,631 tests per pulse on average and 17,553 at most. That adds about 1.2 ms to an average 2.9 ms pulse, and about 8 ms to the worst one. A pulse is 250 ms.
- **Item flags fit stock's bits exactly.** In all 1,265 area objects, the `light` slot matches item type `light`, the paired slots (fingers, neck, wrists) come together, and a weapon's names match its `value[4]`. So `ItemFlags` holds nothing that stock's three bit fields do not.
- **Copying gets cheaper.** A deep copy of a `Bit` also copies its whole name table (16 million row copies in one test-suite run). A flag value is not copied at all.
- **No code sets or tests a flag by a name string**, so callers can be converted by script.
- Saved files hold a Bit in three shapes: one table name (`flags_ref`), two names (`flags_refs`, for `act`), and an old one with the whole table inside (944 `form` and `parts` entries in the checkout's player files, plus two whole characters).

## Naming decisions

- Member names are stock's table names in capitals, so `member.name.lower()` is the saved and displayed name, and no second name list exists.
- The `merc.AFF_BLIND` style constants of these families are deleted. `merc.AFF_BLIND` becomes `AffectFlag.BLIND`. `RES_*`, `IMM_*` and `VULN_*` all become `ImmFlag.*` (same bits, same names). `ASSIST_ALL` becomes `OffFlag.ASSIST_ALL`.
- These differ from the stock constant: `ActFlag.NPC`, `HEALER`, `CHANGER`; `PlrFlag.NPC`, `CAN_LOOT`; `OffFlag.DIRT_KICK`; `WizFlag.NEWBIES`. `CommFlag.NOCLANGOSSIP` is stock's table name for `COMM_NOAUCTION`, and the class also has the alias `NOAUCTION`, which the auction code uses.
- `PLR_OMNI` (a port-only flag that stock's table does not list) becomes `PlrFlag.OMNI` and is marked hidden, so `flag char ... plr omni` still answers "That flag doesn't exist!". `AFF_UNUSED_FLAG` is deleted.
- `act` is an `ActFlag` on a mob and a `PlrFlag` on a player. `Living.act` is typed `ActFlag | PlrFlag`.

## Review Focus

1. A character with a pack flag loses another flag (a cure, an expired affect): the pack flag stays. (Task 1)
2. An old player file with whole flag tables inside: it loads with the right flags and saves in the short form. (Task 2)
3. A player file or item holds a flag bit no enabled pack knows: the bit survives load and save. (Task 1)
4. An affect on a weapon or object wears off (`flaming`, `bless`): only its own bits go, and `value[4]` agrees. (Task 4)
5. A mob made from a template changes its flags: the template and its other mobs keep theirs. (Task 2)

---

### Task 1: the flags module

**Files:**
- Create: `src/rom24/flags.py`, `tests/test_flags.py`
- Modify: `src/rom24/api.py`, `src/rom24/packs.py` (`load_pack_code`)

**Interfaces (produces):**
- Classes, each with `ANY = (1 << 64) - 1` as its last member: `ActFlag`, `PlrFlag`, `AffectFlag`, `OffFlag`, `ImmFlag`, `FormFlag`, `PartFlag`, `CommFlag`, `ExitFlag`, `WizFlag`, `RoomFlag`, `GateFlag`, `FurnitureFlag`, `ContainerFlag`, `ExtraFlag`, `WearFlag`, `WeaponFlag`. Values and order come from `merc.py` and the JSON tables.
- `names(family: type[F]) -> dict[str, F]`: each name to its flag, in bit order, then pack flags in the order added. No `ANY`, no hidden flag.
- `lookup(family: type[F], word: str) -> F | None`: the first name that starts with `word`, ignoring case (stock `flag_lookup`).
- `flag(family: type[F], name: str, bit: int, *, settable: bool = True, override: bool = False) -> F`: adds a pack's flag and returns `family(bit)`. Also exported as `api.flag`, with every class.
- `class FlagError(ValueError)`.
- `is_settable(flag: enum.IntFlag) -> bool`: false for the flags the JSON tables mark so today.
- `saved(value: enum.IntFlag) -> object` and `from_saved(data: dict[str, Any]) -> enum.IntFlag`: today's `"__class__/rom24.bit.Bit"` form. A `RoomFlag` is saved as a plain number, as now.

- [ ] **Step 1:** Write `tests/test_flags.py`:

```python
FAMILIES = [v for v in vars(flags).values() if isinstance(v, type) and issubclass(v, enum.IntFlag) and v is not enum.IntFlag]

@pytest.mark.parametrize("family", FAMILIES)
def test_clearing_a_flag_keeps_a_bit_above_the_class(family):
    first, high = next(iter(family)), family(1 << 62)
    assert (first | high) & ~first == high
```

Also in this file, each as its own test:
  - every entry of the 10 JSON tables and `wiznet_table` has the same name, bit, order and `settable` in `names()` (this test goes when the JSON goes, in Task 2; a literal list of the affect names and bits replaces it);
  - every `merc` flag constant equals its new member (goes in Task 3);
  - `flag(AffectFlag, "camouflage", 1 << 30)` returns an `AffectFlag`, `names()` then ends with it, and `lookup(AffectFlag, "camo")` finds it;
  - calling it again with the same name and bit returns the same flag;
  - a bit another flag uses, a name another flag uses, and a value that is not one bit each raise `FlagError`, whose text names both flags;
  - `flag(AffectFlag, "waterbreathing", 1 << 27, override=True)` replaces `swim` in `names()`;
  - `saved()` then `from_saved()` gives the same type and value for every saved family, with an unknown bit set;
  - `from_saved` reads all three shapes. `act` gives `ActFlag` when the npc bit is set, else `PlrFlag`.

  Each test that adds a flag restores the registry with a fixture.
- [ ] **Step 2:** Run it. Expected: import error.
- [ ] **Step 3:** Write the module. For an embedded table, `from_saved` picks the family whose `names()` shares the most names with it.
- [ ] **Step 4:** Run it. Expected: pass.
- [ ] **Step 5:** Test in `tests/test_pack_code.py`: a pack file that adds a clashing flag makes `load_pack_code` raise `FlagError`, while a pack file with any other error is still skipped. Run. Expected: fail.
- [ ] **Step 6:** In `load_pack_code`, let `FlagError` pass the per-file guard. The spec says a bad flag bit refuses to boot: a half-loaded flag set would write wrong bits into player files. Run. Expected: pass.
- [ ] **Step 7:** Run the suite, ty and ruff. Expected: all clean. Commit.

### Task 2: characters and exits leave `Bit`

**Files:**
- Delete: `src/rom24/bit.py`, `src/rom24/flag_registry.py`, `src/packs/core/{act,plr,affect,off,imm,vuln,form,part,comm,exit}_flags.json`, `tests/test_bit_codec.py` (its cases move to `tests/test_flags.py`)
- Modify: `src/rom24/tables.py`, `database/tracker.py`, `instance.py`, `state_checks.py`, `living.py`, `affects.py`, `handler_pc.py`, `handler_npc.py`, `nanny.py`, `pet_persist.py`, `object_creator.py`, `physical.py`, `immortal.py`, `world_classes.py`, `fight.py`, `do_flags.py`, `do_wiznet.py`, and every caller the script finds in `src`, `tools` and `tests`

**Interfaces:**
- Consumes: Task 1's classes, `saved`, `from_saved`, `names`, `lookup`, `is_settable`.
- Produces: `act`, `affected_by`, `comm`, `imm_flags`, `res_flags`, `vuln_flags`, `off_flags`, `form`, `parts`, `wiznet` and `exit_info` hold flag values. They are numbers and cannot be changed in place.

- [ ] **Step 1:** Before any change, record the parsed contents of all 49 area folders and of every player file in a scratch copy, each after one load and one save. Compare sets as sets. Keep the scripts in the scratchpad.
- [ ] **Step 2:** Run the codemod: `x.is_set(F)` and `IS_SET(x, F)` become `x & F`; `x.set_bit(F)` and `x = SET_BIT(x, F)` become `x |= F`; `x.rem_bit(F)` and `x = REMOVE_BIT(x, F)` become `x &= ~F`; `IS_AFFECTED(ch, F)` becomes `ch.affected_by & F`. Parenthesize where precedence needs it. The script stops on any call it cannot place. Fix those by hand: `pet_persist.py:164` (a local `act`) and the lambda in `test_diff_connections.py:99` are known.
- [ ] **Step 3:** Delete `IS_SET`, `SET_BIT`, `REMOVE_BIT`, `IS_AFFECTED`, `IS_WEAPON_STAT` and the `bit.Bit(...)` constructions. In `instance.to_json`, test for a flag value before the `int` test, or a flag would be saved as a bare number.
- [ ] **Step 4:** Change `do_flags` to use `names`, `lookup` and `is_settable`. It must still refuse to set the npc bit on a player.
- [ ] **Step 5:** Add tests: a mob's changed flags leave its template alone; a player file with embedded tables loads and saves in the short form; `flag char <name> plr omni` says "That flag doesn't exist!".
- [ ] **Step 6:** Compare with the record from Step 1. Expected: the same, except that embedded tables become name references.
- [ ] **Step 7:** Run the suite, ty and ruff, and the sweeps `imm_info`, `imm_switch`, `fight_specs`, `connections`. Expected: all clean, exit 0. Commit.

### Task 3: flag constants leave `merc.py`

**Files:**
- Modify: `src/rom24/merc.py`, and every file that names an `ACT_`, `PLR_`, `AFF_`, `OFF_`, `ASSIST_`, `IMM_`, `RES_`, `VULN_`, `FORM_`, `PART_`, `COMM_`, `EX_`, `WIZ_`, `ROOM_` (not `ROOM_VNUM_`), `GATE_`, `STAND_`/`SIT_`/`REST_`/`SLEEP_`/`PUT_` or `CONT_` constant
- Modify: `src/rom24/handler_room.py` (`room_flags` is a `RoomFlag`, and `from_json` makes it one), `tests/test_flag_parity.py`

**Interfaces:**
- Consumes: Task 1's classes.
- Produces: the enum member is the only name of a flag. A container's, portal's or furniture's `value[]` entry stays a plain number, tested with `value & ContainerFlag.CLOSED`.

- [ ] **Step 1:** Run the codemod over `merc.X`, `api.X` and the bare names in the two star imports (`fight.py`, `skills.py`) and `spell_identify.py`. Delete the constants. Delete the letters `A` to `zz` if nothing uses them.
- [ ] **Step 2:** Point `test_flag_parity.py` at stock's source: read the `#define` lines of `.superpowers/ref/rom24b6/src/merc.h` and compare each flag's bit with its member. Skip the test when the folder is missing.
- [ ] **Step 3:** Run the suite, ty and ruff. ty reports any name the script missed. Expected: all clean. Commit.

### Task 4: item flags

**Files:**
- Delete: `src/rom24/item_flags.py`
- Modify: `src/rom24/handler_item.py`, `game_utils.py` (delete `item_flags_from_bits`), `living.py`, `object_creator.py`, `update.py`, `do_compare.py`, `do_ostat.py`, `do_oset.py`, `spell_identify.py`, `spell_enchant_armor.py`, `spell_enchant_weapon.py`, `tools/stock_audit/audit_areas.py`, and every `item.flags.<name>` caller

**Interfaces (produces):**
- `Items.extra_flags: ExtraFlag`, `Items.wear_flags: WearFlag`, as stock has them.
- `Items.weapon_flags`: a property over `value[4]`. It gives `WeaponFlag(0)` for an item that is not a weapon.
- `Items.value` is a plain list. `ItemValue` is deleted.
- `handler_item.WEAR_SLOTS: dict[WearFlag, tuple[str, ...]]`, in stock `wear_obj`'s order. It replaces `_WEAR_FLAG_SLOTS` and `Living._WEAR_ORDER`.
- Member names are the saved names: `ExtraFlag.NO_DROP`, `ExtraFlag.MELT_DROP`, `WearFlag.TAKE`, `WearFlag.NO_SAC`, `WeaponFlag.TWO_HANDED`.

- [ ] **Step 1:** Record a load and save of all area objects and all player item files, as in Task 2.
- [ ] **Step 2:** Write tests: a `flaming` affect on a weapon sets the bit in `value[4]`, and its removal clears only that bit; a weapon flag on a non-weapon does nothing; `enchant armor` that fades the item keeps only take and no_sac; an item saved with the old `"shop_inventory"` name loads as `ExtraFlag.INVENTORY`. Run them on the old code where the API allows. Expected: the new-API ones fail.
- [ ] **Step 3:** Convert. `item.flags.bless` becomes `item.extra_flags & ExtraFlag.BLESS`, and a true or false assignment becomes `|=` or `&= ~`. `item.flags.light` becomes `item.item_type == merc.ITEM_LIGHT`, which is stock's own test. Delete the four set properties, `stock_extra_flags`, `stock_wear_flags`, `stock_weapon_flags`, their setters, `_set_bitvector_flags` and the name tables.
- [ ] **Step 4:** Keep the saved form: `Items.to_json` still writes the `"__class__/rom24.item_flags.ItemFlags"` key with its four name sets (`light` comes from the item type). `from_json` reads that key, and the `extra_flags` and `wear_flags` numbers that `_drop_index_fields` writes. `_drop_index_fields` now compares numbers.
- [ ] **Step 5:** Compare with the record. Expected: the same.
- [ ] **Step 6:** Run the suite, ty, ruff, and the sweeps `census_objs_1`, `census_objs_2`, `census_descs_objs`, `objects`, `objects_more`, `shops`, `fight_specs`. Expected: all clean, exit 0. Commit.

### Task 5: one display function

**Files:**
- Modify: `src/rom24/merc.py`, `src/rom24/flags.py`, `do_mstat.py`, `do_ostat.py`, `spell_identify.py`
- Test: `tests/test_flags.py`

**Interfaces (produces):**
- `flags.text(value: enum.IntFlag) -> str`: stock's `*_bit_name` text, or `"none"`. It replaces the 11 `*_bit_name` functions (about 400 lines). A pack's flag shows its own name.

- [ ] **Step 1:** Record the 11 functions' output for 0, for every single bit 0 to 40, and for every pair of bits. Put the single-bit results in a test as literals.
- [ ] **Step 2:** Write `text`: names in bit order, with one override table for where stock's text differs (`protect_evil` shows `prot_evil`, `weaken` shows nothing, `bash` shows `blunt`). Four stock quirks need their own line: `act` starts with `npc` or `player`; `poison` hides `edible` in a form; `iron`, `wood`, `silver` print in that order; and extra, wear, weapon and container flags use stock's spellings (`anti-good`, `torso`, `closable`).
- [ ] **Step 3:** Compare all recorded values. Expected: identical. Delete the old functions.
- [ ] **Step 4:** Test that `mstat` on a mob with a pack flag shows its name. Run the suite, ty and ruff. Expected: all clean. Commit.

### Task 6: final check

- [ ] **Step 1:** Time 1,200 pulses of the booted world. Expected: an average under 6 ms and a maximum under 75 ms (2.9 and 42.7 before). If it misses, make `is_affected` and `is_npc` read the number directly, and time again.
- [ ] **Step 2:** Run all 61 sweeps. Expected: exit 0 for each, 0 disallowed hunks.
- [ ] **Step 3:** One fresh reviewer reads the whole branch. Fix what it finds.
- [ ] **Step 4:** Fast-forward local master.
