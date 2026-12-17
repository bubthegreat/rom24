# Hooks, Pack Setting, Replacement and Load Report — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A pack can listen to what happens and replace a stock rule, one setting says which packs are on, a pack can replace a whole set of things, a broken area or file never stops the boot, and one report tells what loaded.

**Architecture:** `rom24/hooks.py` is the list of what a pack may change: one typed function for each event and each decision. The engine calls it; `pluggy` calls the handlers. Handlers are one more `registry.Kind`, so they swap with their file. `rom24/loading.py` keeps the load report. Order lists become pack data.

**Tech Stack:** adds `pluggy>=1.6` to the runtime dependencies (spec section 2).

**Spec:** `docs/superpowers/specs/2026-11-28-extension-platform-design.md` sections 2 and 3. Order-of-work step 4. Builds on `2026-12-12-registries.md`.

## Global Constraints

- With only the core pack, the game is exact stock: all 61 sweeps pass, RNG trace included.
- "Decision hooks return the first answer. The stock rule is the default handler, registered to run last. A pack handler either answers or returns `None` to pass."
- "A decision hook is added only when a pack needs to replace that rule."
- "two sources claiming the same name, vnum trigger or decision slot is a load error that names both sources, unless the later one declares an override."
- No KBK-specific code in `src/rom24/`. Least code, one mechanism.
- uv only; `ty` and ruff `ANN` clean; suite green on 3.14 and 3.12. Local master only.

## Review Focus

1. A handler that raises: the other handlers still run, the engine goes on, a decision falls back to the stock rule. (Task 1)
2. `PYROM_PACKS` names a pack that does not exist, or one whose dependency is missing: the boot stops and says so. (Task 2)
3. An area that fails: its rooms are not half there, exits into it lead nowhere, its code is gone too, and the other areas play. (Task 3)
4. The area with the temple fails: the boot stops, because no one could log in. (Task 3)
5. A pack replaces the commands: engine code that calls `ch.do_look()` still works. (Task 2)

---

### Task 1: events and decisions

**Files:**
- Create: `src/rom24/hooks.py`, `tests/test_hooks.py`
- Modify: `pyproject.toml`, `uv.lock`, `src/rom24/api.py`, `src/rom24/lifecycle.py`, `src/rom24/notify.py`, `src/rom24/fight.py`, `src/rom24/update.py`, `src/rom24/nanny.py`, `do_quit.py`, `src/rom24/registry.py` (`current()`: the source being loaded, or `ENGINE`)

**Interfaces — Produces:**
```python
hooks.HOOKS: registry.Kind                       # key (hook,) for a decision; (hook, source, function name) for an event
# events: call them to tell everyone; they return nothing
def boot_finished(port: int, areas: int, seconds: float) -> None
def boot_failed(error: BaseException) -> None
def recovered(started: str) -> None              # the last run did not end cleanly
def shutting_down(reason: str) -> None
def load_failed(source: str, error: str) -> None # a pack file or an area
def logged_in(ch: Pc) -> None
def logged_out(ch: Pc) -> None                   # before the last save
def character_died(victim: Living, killer: Living) -> None   # after the experience, before the corpse
def pulse(kind: Literal["area", "mobile", "violence", "tick"]) -> None   # after the engine's own work of that pulse
# decisions: the body is the stock rule
def exp_for_kill(ch: Pc, victim: Living, group_levels: int, members: int) -> int    # fight.xp_compute
def exp_lost_at_death(victim: Pc) -> int                                           # fight.c 874-886
@api.hook(api.hooks.character_died)              # on a function with the same parameters; override=True for a decision another pack took
```
`reload_finished` and `reload_failed` come with step 5.

Rules: each handler runs in `boundary.guard("hook <name> (<source>)", trips=False)`; a decision handler that raises counts as `None`. A handler whose parameters are not the hook's is refused when its file loads (a scratch `pluggy` manager checks it). `notify` listens to `boot_finished`, `boot_failed`, `recovered` and `shutting_down`, and posts what it posts today, word for word.

- [ ] **Step 1: failing tests** `tests/test_hooks.py`: each event reaches two listeners though the first raises (one report); a decision takes the pack's answer, `None` gives stock's, a raise gives stock's; two packs for one decision collide, `override=True` wins, unload gives back; wrong parameters and an unknown hook are refused by name; `exp_for_kill` equals `fight.xp_compute` over a table of levels with the same draws; a kill, a death, a login, a quit and each pulse fire once with the right arguments; the Discord posts for boot, failure, recovery and shutdown are unchanged (existing lifecycle tests).
- [ ] **Step 2:** fail. **Step 3:** build; move `group_gain`'s and the death's lines onto the two decisions. **Step 4:** green; time a fight round before and after.
- [ ] **Step 5:** commit `feat(hooks): packs listen to events and may answer for a stock rule`.

### Task 2: which packs, and whole sets

**Files:**
- Modify: `src/rom24/settings.py`, `src/rom24/packs.py`, `src/rom24/database/read/read_tables.py`, `src/rom24/interp.py`, `src/rom24/const.py`, `src/rom24/area_loader_json.py`, `DEPLOYMENT.md`
- Create: `src/packs/core/command_order.json`, `src/packs/core/skill_order.json` (from `interp.COMMAND_ORDER`, `const.SKILL_ORDER`)
- Test: `tests/test_pack_setting.py`, `tests/test_packs.py` (or where manifests are tested), `tests/gameplay/test_stock_tables.py`

**Interfaces — Produces:**
```python
settings.PACKS: list[str]                        # PYROM_PACKS="core,kbk"; default ["core"]
packs.active() -> list[Pack]                     # PACKS and what they depend on, in load order; ValueError for a name nobody has
Pack.replaces: set[str]                          # pack.json "replaces": table names, "areas", "commands", "skills"
Pack.areas: str | None                           # its area folders: "<pack>/areas"; settings.AREAS_DIR for core
interp.command_order, const.skill_order          # lists; the last active pack that ships the file sets them
```
Rules:
- A missing dependency stops the load (today: a warning).
- A pack that replaces a table starts it empty: no earlier pack's row stays. A pack that replaces `areas`: no earlier pack's area loads. An unknown word in `replaces` is an error.
- A pack that replaces `commands` (or `skills`) must ship `command_order.json` (`skill_order.json`). Only the names in it can be typed (or learned); a core command that is not in it keeps its function as a method, for engine code. A name in it that no code has goes into the load report.
- Without `replaces`, a name the list lacks ranks after it, in load order, as port-only commands do today.
- A pack's `skill_table.json` row for a name that code registered as a spell is an error naming both. Every named row's `name` must equal its key.
- Area sources are `areas/<name>` for core and `<pack>/areas/<name>` for a pack.

- [ ] **Step 1: failing tests** for each rule, on packs written into `tmp_path`. **Step 2:** fail. **Step 3:** build. **Step 4:** command order, abbreviations and skill order equal to the base (the script of the registries plan). **Step 5:** commit `feat(packs): one setting turns packs on, and a pack may replace a whole set`.

### Task 3: contained failures and the load report

**Files:**
- Create: `src/rom24/loading.py`, `tests/test_loading.py`
- Modify: `src/rom24/packs.py`, `src/rom24/area_loader_json.py`, `src/rom24/db.py`, `src/rom24/database/read/read_tables.py`, `DEPLOYMENT.md`

**Interfaces — Produces:**
```python
@dataclass
class Report:
    failed: dict[str, str]     # source -> what is wrong, the first line
    missing: list[str]         # things named but not there: a special, a race's row, an ordered command
    def text(self) -> str      # counts for each pack and the areas, overrides, missing, failed
loading.report: Report         # the last boot's or reload's
loading.failed(source, error)  # record it and call hooks.load_failed
registry.overrides() -> list[str]   # "command 'look': kbk/commands/do_look.py over core/commands/do_look.py"
```
Rules:
- Each area loads in `boundary.guard("load_area <source>", trips=False)`. When its rows are wrong, its code is unloaded and nothing of it is in the tables (they are checked before the first thing is made).
- A room, mob or object vnum that an earlier area has is an error naming both areas (stock db.c: "vnum %d duplicated").
- After the areas, the rooms the engine names (limbo 2, temple 3001, school 3700) must be there, or the boot stops.
- A wrong table still stops the boot: a game with half its tables is worse than none.
- The report is logged once at boot: INFO, and each failure and missing thing at ERROR as it happens.

- [ ] **Step 1: failing tests**: a broken area is skipped and the next one loads, with its post and event; its code file's command is gone; a duplicate vnum names both; no temple stops the boot; the report's text for a small made-up pack, word for word; exits into a skipped area lead nowhere. **Step 2:** fail. **Step 3:** build. **Step 4:** green. **Step 5:** commit `feat(loading): a broken area is skipped, and one report tells what loaded`.

### Task 4: gates

- [ ] Suite on 3.14 and 3.12, `ty`, `ruff`. Boot time and pulse time against the base: no slower than 5 %.
- [ ] One opus review; fix pass. All 61 sweeps; fast-forward local master; spec and memory.
