# Extension Platform (Phase 2) — Design

Date: 2026-11-28
Status: Owner said to proceed, 2026-12-11. Step 0 gets its own design first.
Builds on: `2026-08-11-content-module-system-design.md` (packs, area folders,
prog decorators, collision detection). That spec is done in its main parts:
`src/packs/core/` is a pack, 49 area folders live under `src/areas/`, and
`src/rom24/prog_triggers.py` has six vnum-keyed triggers. This spec adds what
that one left out of scope: the interfaces a large pack (KBK) needs to change
rules, races, classes and areas without editing the engine.

## Intent

The owner wants one engine with KBK layered on it as a pack, not two
codebases. KBK (Tartarus 1.0, about 127k lines of C at `~/Development/kbk/src`)
is the first big pack. The owner's own requirements:

- KBK is a pack. Each KBK area gets the same modularity in its own folder.
- Functions that exist only for a KBK race or class live in the KBK pack, not
  in the engine. The base exposes interfaces for this.
- An area that needs its own logic (functions, watchers, and so on) keeps it
  in its area folder, built on primitives the rom24 and KBK bases expose.
- Things self-register: if a file exists, it loads. A load log shows what
  loaded and what failed.
- With KBK on, KBK replaces stock rules and areas for everyone. With KBK off,
  the game is exact stock. Guardrails keep this safe and scalable.
- An event-hook system, so an operator can act on events such as a failed
  area load (for example, a Discord alert).
- Live reload for everything outside core. Core changes need a restart.
- Flags become typed enumerations.
- Claude maintains this codebase. Abstract it properly, with the least code
  and no duplication. Prefer the standard library or a well-supported outside
  library over custom code.
- KBK's live players do not move over. No importer for KBK's C player files.

## Goals

1. A pack can add or replace races, classes, commands, spells, skills,
   special procedures, progs, tables and areas without editing `src/rom24/`.
2. A pack can replace a stock rule at a named decision point, and can listen
   to named events.
3. Area folders can hold code that uses the same mechanisms as packs.
4. Every load and reload writes one report: what loaded, what failed, and why.
   Failures also fire events.
5. Pack and area code, pack tables and area data reload live. A failed reload
   leaves the old version running.
6. With only the core pack enabled, every differential sweep against stock C
   still passes, including the random-number draw-order trace.

## Non-goals

- Importing KBK's live player files.
- Live reload of engine code (`src/rom24/`).
- In-game building (OLC). It stays dropped, as the 2026-08-11 spec decided.
- Porting all of KBK. This spec ends with one KBK slice that exercises every
  mechanism. The rest of KBK is later work.
- A sandbox for pack code. Packs are trusted code under review, as before.

## Anti-goals (a failure even if it works)

- KBK-specific code in `src/rom24/`.
- Any change to stock behavior when KBK is off.
- Two mechanisms that do the same job.
- Pack state kept in module-level variables (a reload would wipe it).
- A pack silently replacing another pack's thing. Every replacement is
  declared.
- Race or class checks such as `if ch.race == "lich"` spread through hook
  handlers.

## Constraints

- Stock parity is proven by the differential harness (`tools/difftest`, 61
  sweeps against stock C in `.superpowers/stock_c`, with a per-draw RNG trace).
  Every step that moves stock code behind a new interface must pass all
  sweeps with only core enabled.
- Strict typing: `ty check --error-on-warning` and ruff `ANN` stay clean.
- Python packaging uses uv only.
- Local master only. No push, no deploy.

## Approaches considered

**A. Hooks only.** The engine calls a named `pluggy` hook at each point a pack
may change. Stock behavior is a default handler. One mechanism, and the
library handles ordering and removal. Rejected: race and class behavior would
spread across handlers as `if ch.race == ...` checks. KBK has about 100 such
checks, so this moves the pattern the owner wants gone into the pack.

**B. Base classes only.** Core ships base classes with stock behavior. A pack
subclasses them, and each subclass registers itself by name. All of one
race's code lives in one class, and `ty` checks method signatures. Rejected:
systems that belong to no named thing (cabals, bounties, the quest store,
per-tick code, the "area load failed" alert) would need one global `Game`
subclass, and only one pack's subclass can be the active one.

**C. Both, each with its own job. Chosen (Claude's call; the owner did not
object).**

- Named things use base classes plus registries.
- Moments and rule decisions use `pluggy` hooks.
- The rule: per-race, per-class, per-item or per-area behavior is a method or
  a registered function on that thing. Everything else is a hook. Review
  enforces the rule.

**Dropped:** letting packs replace engine functions directly (monkeypatching).
It has no guardrails, breaks live reload, and is the C-style fork the owner
does not want.

## Design

### 1. Named things: base classes and registries

- Kinds: race, class (the port calls it a guild), command, spell, skill,
  special procedure, prog, and area script.
- Each kind has a base class or decorator in `rom24.api` with stock behavior
  as the default.
- A pack defines a subclass or uses a decorator, and the thing registers itself
  when its file is imported.
- Each registration records the source file and the owning pack or area. The
  boot log, the reload log and the collision errors use this record.
- `@api.command` and `@api.spell` already register by name (`api.py:304`,
  `api.py:324`). Commands, spells and progs keep their current decorators. The
  change is that each registration now records its source.
- Races and classes become one object each, holding both the table data and
  the behavior. KBK's `class Lich(api.Race)` holds the lich's table row and its
  methods. A race with no subclass uses the base `Race` with stock behavior.
- The engine calls race and class methods only where stock or KBK actually
  differs by race or class. Each new method is added with its stock default
  and passes the sweeps.
- Stock code with race or class checks moves behind methods. Two are known:
  `living.py:593` (human) and `do_flee.py:61` (thief).

### 2. Events and decisions: `pluggy` hooks

- `pluggy` becomes a runtime dependency. Today 1.6.0 is installed only
  because pytest needs it.
- Hook definitions (hookspecs) live in core, in one module. That module is the
  list of what a pack may change.
- **Event hooks** notify every listener and return nothing. The first set is
  boot finished, boot failed, pack load failed, area load failed, reload
  finished, reload failed, login, logout, a character died, and the game-tick
  pulses. `lifecycle.py` (`on_boot`, `on_boot_failure`, `on_shutdown`) becomes
  the first set of event emit points. The Discord reporter (`notify.py`)
  becomes one listener.
- **Decision hooks** return the first answer (`firstresult`). The stock rule is
  the default handler, registered to run last (`trylast`). A pack handler
  either answers or returns `None` to pass.
- A decision hook is added only when a pack needs to replace that rule. The
  KBK slice (section 8) sets the first list. Each new hook needs a sweep run.
- Cost, measured on this machine: about 1.16 µs per decision call with two
  handlers, against 0.03 µs for a plain function call. 50 calls in a fight
  round add about 0.06 ms.
- Area code may register hook handlers too. Those are tracked by source file,
  like everything else.

### 3. Pack and area loading, overrides and the load report

- Pack discovery stays manifest-based (`pack.json`, `packs.discover_packs`,
  `packs.resolve_load_order`).
- Enabled packs come from one setting. "Core only" is exact stock.
- **Whole-set replacement.** Today a pack can only add or override a key
  (`read_tables.py:62`). "KBK replaces stock" (the owner's ruling) needs more.
  A pack can declare that it replaces a whole kind: areas, classes, races,
  commands, skills, and so on. Stock entries of that kind are then not loaded.
  Example: KBK's 13 classes (warrior, thief, zealot, paladin, anti-paladin,
  ranger, druid, channeler, assassin, necromancer, elementalist, bard, healer)
  include no mage or cleric. KBK's `interp.c` also has no gossip, grats, music
  or clan commands.
- **Order lists belong to the pack that owns the set.** Prefix matching uses
  `interp.COMMAND_ORDER` (`interp.py:92`), and skills follow
  `const.sort_skill_table`. Both hard-code stock's order today. They become
  pack data. Core ships stock's lists, and KBK ships lists taken from KBK's
  `interp.c` and `const.c`.
- **While KBK is being ported** (Claude's call), the KBK pack layers over
  stock for any kind it has not fully ported. It switches a kind to whole-set
  replacement once that kind is complete. A half-ported KBK is a development
  setup only, never a live one.
- Each pack file and area loads inside `boundary.guard(..., trips=False)`, as
  `packs.load_pack_code` already does (`packs.py:183`). A broken one is skipped
  and reported, and boot continues.
- **Collisions:** two sources claiming the same name, vnum trigger or decision
  slot is a load error that names both sources, unless the later one declares
  an override. Tables already work this way (`__override__`,
  `read_tables.py:62`). The same rule now covers code registrations.
- **Load report:** one structured summary per boot or reload. It lists each
  pack and area with counts per kind, what failed and why, and every declared
  override. It is logged, and a failure fires the matching event.

### 4. Live reload

Approved by the owner on 2026-11-26.

- **Reloadable:** pack code, area code, pack tables and area world data.
  **Restart needed:** engine code, hookspecs, a pack's player-file layout and
  flag bit assignments.
- **The world holds names, not code.** Race and class are stored as names
  (`living.py:332-333`, looked up at `living.py:444-462`). Affects store spell
  names (`update.py:609`). Commands are looked up on each call
  (`interp.py:146`). The one exception is a mob's special procedure, which holds
  the function itself (`object_creator.py:105`). It changes to store the name
  and look it up when called (`update.py:313-314`). Its readers and writers
  change with it: `object_creator.py:350`, `do_mstat.py:195`, `do_string.py:72`.
  New pack behavior follows the same rule.
- **Validate, then swap.** A reload imports and checks the new version first.
  If that fails, the old version stays and a reload-failed event fires. If it
  works, all registrations from that source file are swapped in one step,
  between pulses. `tableload` already reads first and then swaps (`_stage`
  with `live=True`). `pluggy` can unregister a plugin, so hook handlers swap
  the same way.
- **Command order is kept.** Stock prefix matching uses table order
  (`interp.py:146`), so a reloaded command replaces its entry in place.
- **Pack state lives on world objects or in a pack-owned saved store**, never
  in module variables. A test reloads a sample pack and checks that its state
  survives.
- **Area data reload** updates templates (mob and object templates, room text
  and exits, resets, shops). Mobs and objects already in the game keep their
  state, and the next reset uses the new templates. A reload is refused, with
  a reason, if it would delete a room someone is in or a template that live
  mobs or objects still use.
- **Tools:** an immortal `reload <pack|area>` command, and the load report
  above. A file watcher (`watchfiles`) comes after manual reload is proven.
  `hotfix.py` (an mtime poll, plus a `reload_files` that does not work) is
  replaced by this. Its parts no longer used are deleted.

### 5. Typed tables

- Rows today are positional lists, for example `"elf": ["elf", true, 0, 512,
  ...]` in `race_table.json`, built into namedtuples by position
  (`read_tables.py:81`). A pack that adds or reorders a column shifts every
  later value silently.
- **New:** rows with named fields, checked by pydantic models. A failed check
  names the file, the row and the field, and the failure goes into the load
  report.
- Models keep the current field names, so attribute reads in the engine still
  work. Code that indexes or unpacks rows as tuples must be found and changed.
- A pack can add fields for its own kind through a subclass, such as KBK race
  fields on `Lich`.
- The core JSON files are converted once, by a script, from positional to
  named form.

### 6. Saved files: player files and area files

Both use one mechanism: a typed core layout, plus one section per pack.

**Area files** (Claude's call). Area JSON today is a raw dump of engine
objects, tagged with Python import paths. For example,
`src/areas/midgaard/mobiles.json` starts with
`"__class__/rom24.handler_npc.Npc"`. KBK templates carry data stock lacks:
`#IMPROGS`, object restriction flags, cabal items, and more. If area files
stayed engine dumps, that data would have to become attributes on engine
classes, which is KBK code in `src/rom24/`. So area files get the same
typed-core-plus-pack-sections layout as player files. A one-time converter
rewrites the 49 stock area folders, and the world counts must match before and
after.

**Player files.**

- Saving today writes every attribute the player object has
  (`handler_pc.py:1376`), and loading sets every saved key back
  (`handler_pc.py:252`). Nothing checks what is saved.
- Each file also names the Python module and class to rebuild it with
  (`instance.py:213-227`), so renaming a class breaks older saves.
- **New:** a typed core section, plus one section per pack:
  `"packs": {"kbk": {...}}`. Each pack declares a pydantic model for its
  section. If a pack is disabled, its section is kept unread and written back
  unchanged.
- Saved type tags stop naming Python import paths.
- A one-time converter moves the existing 478 player files (about 19 MB) to
  the new format. `tools/pfile_scan.py` lists every key in use, so the core
  model covers all of them. The old reader is deleted after conversion.
- The converter runs on a copy, never on the live `src/data/players`.
  Deployment notes cover snapshotting the players volume first.

### 7. Typed flags

- One `IntFlag` system replaces both `bit.Bit` (int plus name tables, 10
  `*_flags.json` files, about 453 `is_set`/`set_bit`/`rem_bit` calls) and
  `item_flags.ItemFlags` (sets of names).
- Core declares one `IntFlag` class per flag family, holding stock's names and
  bits.
- **A pack mints its bits as values of the core class.** Example:
  `CAMOUFLAGE = api.flag(AffectFlag, "camouflage", 1 << 30)`. It does not
  define a second class. Checked in a scratch test (Python 3.14.2, `ty`
  0.0.109): a minted value types as the core class, and `|`, `&` and `in` all
  work. `~` needs help (found 2026-12-12): Python builds it only as wide as the
  class's highest bit, so `x & ~AffectFlag.BLIND` would also clear CAMOUFLAGE
  (bit 30; stock's highest is 29). Each core class therefore ends with the
  alias `ANY = (1 << 64) - 1`, which makes `~` cover 64 bits. Mixing two separate `IntFlag` classes also types cleanly, but `in`
  then raises `TypeError` at runtime, and `ty` does not catch it. That is why
  packs do not define their own classes.
- A minted value has no enum name (`.name` is `None`). So display, area files
  and stat output use one name registry, holding core names plus pack names,
  merged at boot.
- **Bit rule, checked at boot:** a pack may use a free bit, a bit stock marks
  unused, or a bit it declares it is overriding. Anything else refuses to boot.
  KBK's changes fit this rule:
  - bit L is `AFF_UNUSED_FLAG` in stock (`merc.h:786`) and becomes
    LOOKING_GLASS;
  - bit bb is stock `AFF_SWIM`, set only on the water fowl race row
    (`const.c:358`) and read by no stock code. It becomes WATERBREATHING, as a
    declared override;
  - bit ee is new (CAMOUFLAGE).
  KBK's separate room-affect flags (13 of them) are a new flag family of their
  own.
- Saved flags (player files, item files, area files) move to the new form
  through the same one-time converters as sections 5 and 6.

### 8. The KBK slice

This is the first KBK content. It proves every mechanism above, and the
choice of content is Claude's call:

- A KBK pack skeleton (`src/packs/kbk/`) with its own areas folder, enabled by
  the setting in section 3.
- A KBK `.are` → JSON converter for KBK areas, kept in the KBK pack's tools.
  KBK has 100 `.are` files in `~/Development/kbk/area`. The KBK area editor
  already has an `.are` parser
  (`~/Development/kbk/area-editor/src/area_editor/parsers/are_parser.py`),
  which is a candidate to reuse.
- **The slice's world** (Claude's call). The converter parses all 100 KBK
  areas, and its counts are checked against the `.are` source. The slice
  enables only KBK's base areas (`limbo.are`, `midgaard.are`, `school.are`,
  which hold KBK's key vnums: corpse object 10, limbo room 2, temple 3001,
  school 3700, all in KBK's `merc.h`) plus one area
  with item progs. 97 KBK areas name special procedures (73 distinct ones),
  and most are not ported yet. The load report lists every missing one, which
  also tests the report.
- One KBK-only race (lich) and one KBK-only class (necromancer), each a
  subclass with its behavior in the pack.
- One KBK area that uses item progs, including at least one trigger that can
  veto an action. KBK item progs use 13 triggers, and some veto.
- The decision hooks and events that slice needs, each with a stock default
  and a sweep run.

## Order of work

0. **First, as its own project with its own short design:** the cleanup wave.
   This covers scrypt password hashing with rehash on login, checking dead code
   against stock (a bug gets fixed, faithful code is kept, leftovers are
   deleted), cutting the unused color input maps, trimming `hotfix`, and the
   throwaway `telnetlib3` trial. The aim is that the platform starts from the
   least code.
1. Typed flags (section 7) and typed tables (section 5). Plans:
   `2026-12-12-typed-flags.md` (done 2026-12-12), then `2026-12-12-typed-tables.md` (done
   2026-12-12). Saved files keep their form until step 2.
2. Player-file and area-file layouts and their converters (section 6). Done
   2026-12-12: `2026-12-12-area-files.md`, `2026-12-12-player-files.md`.
3. Registries with source tracking, and special procedures stored by name
   (sections 1 and 4). Done 2026-12-12: `2026-12-12-registries.md`.
4. Hooks, events, the load report and collision checks (sections 2 and 3).
   Two checks the tables review left for this step: a pack's
   `skill_table.json` row must not replace a spell that code registered, and a
   row's `name` must match its key. Done 2026-12-12:
   `2026-12-12-hooks-and-load-report.md`.
5. Live reload and the `reload` command (section 4). Done 2026-12-12:
   `2026-12-12-live-reload.md`.
6. The KBK slice (section 8). Done 2026-12-12: `2026-12-12-kbk-slice.md`; how
   to go on is in `src/packs/kbk/README.md`.

Each step ends with every sweep passing (core only), the full test suite green
(`--no-cov`), and `ty` and ruff clean.

## Verification

- **Stock unchanged:** all 61 sweeps pass with core only, after every step.
- **Mechanism tests:**
  - pack load order and collisions (both sources named);
  - a declared override is allowed and an undeclared one is refused;
  - a broken pack or area is skipped, reported and fires its event;
  - flag bit-rule refusals;
  - a typed-table error names the file, row and field;
  - a player file round-trips, and a disabled pack's section survives
    unchanged.
- **Reload tests:**
  - a good reload swaps everything from its source file;
  - a bad reload keeps the old version and fires the event;
  - command order is unchanged after a reload;
  - pack state survives a reload;
  - a reload that would delete an occupied room is refused;
  - a mob keeps working after its special procedure's file reloads.
- **KBK slice tests:** the lich and necromancer behavior, the veto trigger,
  and the KBK area loading from converted JSON with counts that match the
  `.are` source.

## Left to the builder

- Exact hookspec names and signatures, and the first decision-hook list
  (driven by the KBK slice).
- The pydantic model field names beyond the current namedtuple fields.
- The name and API shape of the flag-name registry and of `api.flag`.
- The setting name and format for enabled packs.
- The `reload` command's output format.
- Whether the KBK area converter reuses the KBK editor's parser or ports
  parts of it.
