# Live Reload — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** An immortal types `reload <pack>` or `reload <area>`, and its code, tables or world data are replaced in the running game, or the old version stays and the immortal reads why.

**Architecture:** `rom24/reload.py` does both, on top of `registry.change` (checked first, undoable) and the checks that the boot uses. It reads and checks everything, refuses what cannot be done, and only then swaps. The command is a thin core command.

**Spec:** `docs/superpowers/specs/2026-11-28-extension-platform-design.md` section 4. Order-of-work step 5. Builds on `2026-12-12-hooks-and-load-report.md`.

## Global Constraints

- "Validate, then swap. A reload imports and checks the new version first. If that fails, the old version stays and a reload-failed event fires."
- "Command order is kept." "Pack state lives on world objects or in a pack-owned saved store, never in module variables."
- "Mobs and objects already in the game keep their state, and the next reset uses the new templates. A reload is refused, with a reason, if it would delete a room someone is in or a template that live mobs or objects still use."
- "Restart needed: engine code, hookspecs, a pack's player-file layout and flag bit assignments."
- With only the core pack, the game is exact stock: all 61 sweeps pass. uv only; `ty`, ruff `ANN` clean; suite green on 3.14 and 3.12. Local master only.

## Review Focus

1. A pack with one bad file among many: nothing changes, not one command. (Task 1)
2. A live player with a pack section, and the pack reloads: the data is there, and it is of the new class. (Task 1)
3. A room someone stands in, with an open door: the text changes under them, the door stays open. (Task 2)
4. An area that failed at boot, fixed, then reloaded: its rooms are there, and the neighbours' exits lead in. (Task 2)
5. `reload core`, then every command still works, and a fight in progress goes on. (Task 1)

---

### Task 1: reload a pack

**Files:**
- Create: `src/rom24/reload.py`, `src/packs/core/commands/do_reload.py`, `tests/test_reload.py`
- Modify: `src/rom24/packs.py`, `src/rom24/database/read/read_tables.py`, `src/rom24/hooks.py`, `src/rom24/sections.py`, `tools/difftest/allowlist.py`
- Delete: `src/packs/core/commands/do_tableload.py` (`reload core` reads every table again)

**Interfaces — Produces:**
```python
class ReloadError(ValueError)            # why nothing was changed
reload.reload_pack(name: str) -> str     # a line of what it has now, e.g. "core: command 254, spell 97"
hooks.reload_finished(target: str) -> None
hooks.reload_failed(target: str, error: str) -> None
packs.code_files(pack: Pack) -> list[tuple[str, str]]        # (path, source), in load order; load_pack_code uses it too
read_tables.stage() -> Callable[[], None]                    # read and check all tables; the call that swaps them
sections.renew() -> Callable[[], None]                       # every live thing's sections again with the classes of now; the call that sets them
```
Rules:
- All of the pack's code files are one `registry.change`; a source of the pack that has no file now goes in the same change. Then the tables are staged (with the new classes) and the sections of all live things are read again. If any step raises, the change is undone and `ReloadError` tells why. Only then do tables and sections swap.
- A flag whose bit differs from the running one is refused (`FlagError` already says so).
- A pack that is off, or that nobody has, is refused with the names of those that are on.
- `do_reload`: ML, `LOG_ALWAYS`. No argument prints the load report. The answers are `Reloaded <line>.` and `Not reloaded; the old version stays.` with the reason under it. `tableload` goes; `wizhelp`'s allowlisted line names `reload` in its place.
- The load report's `failed`, `missing` and `overrides` for that pack are those of the reload.

- [ ] **Step 1: failing tests** in `tests/test_reload.py`, on packs in `tmp_path`: a changed command and a new one and a gone one; a bad file of three changes nothing and fires `reload_failed`; a wrong table row undoes the code; a race's class and row gain a field in one reload; a player's and a mob's section keep their data and get the new class, and a layout that cannot read the old data is refused; state on a world object survives (spec's test); `reload core` keeps the order of commands and skills, and `look`, `kill` and a spell work after it; the command's answers word for word; a mortal cannot.
- [ ] **Step 2:** fail. **Step 3:** build. **Step 4:** green. **Step 5:** commit `feat(reload): an immortal reloads a pack in the running game`.

### Task 2: reload an area

**Files:**
- Modify: `src/rom24/reload.py`, `src/rom24/area_loader_json.py`, `src/rom24/db.py` (`fix_exits` for given rooms), `do_reload.py`
- Test: `tests/test_reload_area.py`

**Interfaces — Produces:**
```python
area_loader_json.read_area(folder, owner) -> AreaRows     # code loaded, rows checked; AreaRows holds each file's rows
area_loader_json.make_area(rows: AreaRows) -> Area        # what load_area did after its checks
reload.reload_area(name: str) -> str                      # the folder's name ("midgaard", "kbk/limbo")
```
Rules:
- Refused, each with its reason and the first few names: the area's name changed; a vnum another area has; a room that is gone while a character is in it; a mob or object that is gone while one is alive or lies about.
- A room that stays keeps its id, its people and its objects. Its text, flags, sector and the rest come from the row. An exit whose row did not change keeps its door as it is; another is made new.
- A room that is gone: its objects are extracted, and exits that led to it lead nowhere. A new room: exits anywhere that name its vnum lead to it.
- Mobs and objects in the game stay as they are. Their templates, the shops and the resets are the new ones. A template keeps its `killed` count.
- An area that is not loaded (it failed at boot, or its folder is new) is loaded and reset once.

- [ ] **Step 1: failing tests**, one for each rule, on a copy of a small area. **Step 2:** fail. **Step 3:** build. **Step 4:** green; then reload all 48 areas one after the other in a booted world, and compare the world with one that was not reloaded (`recworld.py`): equal.
- [ ] **Step 5:** commit `feat(reload): an immortal reloads an area in the running game`.

### Task 3: gates

- [ ] `DEPLOYMENT.md`: a section on reload. Suite on 3.14 and 3.12, `ty`, `ruff`.
- [ ] One opus review; fix pass. All 61 sweeps; fast-forward local master; spec and memory.

The spec's file watcher (`watchfiles`) "comes after manual reload is proven": not in this plan.
