# Guide for AI coding agents

Read all of this before you change anything. It is short on purpose.

rom24 is ROM 2.4 in Python. It has two parts:

- **The engine** is `src/rom24`. It runs stock ROM 2.4 ("stock" means the
  original C game, unchanged). It also offers extension points.
- **Packs** are folders under `src/packs`. A pack is one game's own rules,
  content, commands, spells, data and tests. `src/packs/core` is stock's own
  pack: stock's tables, commands, spells, races and classes. `src/packs/kbk`
  is a large game (KBK) built as a pack. It is the reference pack.

An **extension point** is a place where the engine lets a pack change what
happens. There are three kinds:

- A **hook**: a function in `src/rom24/hooks.py`. Its body is stock's rule. A
  pack answers it with `@api.hook(...)`. That file is the full list and the
  source of truth; read its top docstring for the kinds of hook.
- A **registry**: a named list a pack adds to, such as `@api.command`,
  `@api.spell`, `api.channel`, `api.wear_slot`, `api.flag` or `@api.section`
  (`src/rom24/api.py` has them all).
- A **table**: a JSON file of rows, such as `race_table.json`. A pack adds rows
  or, with `"replaces"` in its `pack.json`, takes the place of stock's table.

## Where does this change go?

Answer these in order. Stop at the first step that gives an answer.

1. **Is it stock ROM 2.4 behavior** (a bug where the port differs from the C)?
   Fix it where stock's version lives: the engine, or `src/packs/core`.
2. **Is it a rule of one race or one class?** It is a method of that race or
   class in the pack (a subclass of `api.PcRace` or `api.Guild`). It is not a
   hook, and a hook handler must not test `if ch.race == ...`.
3. **Is it one game's rule, content, command, spell or data?** It goes in that
   game's pack, `src/packs/<name>`. If an extension point already fits, use
   it, and you are done. If none fits, go on to step 4.
4. **The pack needs the engine to act differently.** Ask: *"Would a second,
   unrelated game built on this engine want to change this?"*
   - Yes: split the change in two. The **mechanism** (the way to change the
     behavior) goes in the engine as a **generic** extension point. Its
     default is stock's rule. The **game's rule** goes in the pack, as its
     answer to that point.
   - No: the change is one game's content. Keep it all in the pack. Use the
     points that exist, for example take the place of a stock command with
     `override=True`.

Never do these:

- Put a pack's name, or code for one pack, in `src/rom24` or `src/packs/core`.
  `tests/test_engine_pack_line.py` fails if you do.
- Write `if <some pack> is on:` in the engine.
- Copy engine code into a pack and change the copy. Answer an extension point.
- Add a field for one game to an engine class. Use `@api.section` (data a pack
  keeps on a player, mob, object, room or area).
- Change stock play when no pack is on.

## The rules

1. `src/rom24` is the engine. It holds stock behavior and generic extension
   points only. It never names a pack. (The pack loader may name `core`,
   because core is stock.)
2. When a pack needs the engine to behave differently, add a generic extension
   point. Its default is stock's rule, so with no pack, stock play does not
   change. The 61 differential sweeps prove this (see "Proving it" below).
3. A pack holds one game's rules, content, commands, spells, data and tests.
   It changes engine behavior only through extension points.
4. Pack files cannot import each other. Shared pack code lives in the pack's
   `lib/` and is reached with `api.pack_module("<pack>/lib/<file>.py")`,
   inside the function that uses it, each time. Pack state lives on the world
   (`thing.packs["<pack>"]`), never in a module variable: a reload would lose it.
5. Prefer the standard library or a maintained library over new code. Keep one
   mechanism for one job. Do not duplicate.

## Worked examples from this repo

In each row, the engine got a generic point with stock's rule as its default,
and the pack got the game's rule. The commits show both halves. Hook names may
change: check `src/rom24/hooks.py`.

| Change | Engine part (generic) | Pack part (KBK) |
| --- | --- | --- |
| Armor, carry limits, level costs (`23ca1aac`, `aa6df20e`) | Decisions such as `armor_cut`, `exp_for_level`, `carry_weight`. Each body is stock's C rule. | `src/packs/kbk/hooks/armor.py`, `experience.py`, `weight.py` |
| Coins have weight (`253ec7dd`) | `money_weight`, asked by `object_creator.create_money`. Default: stock's `gold / 5 + silver / 20`. | `src/packs/kbk/hooks/liveplay_weight.py`: a pound per 300 gold |
| A lost link (`a6f1b28b`) | `tell_link_lost`. Stock's words moved into `comm.stock_tell_link_lost`, which the default calls. | `src/packs/kbk/hooks/creation.py`: only immortals are told |
| Commands an affect blocks (`70c7fff5`) | `command_refusal`, a question. Default: `""`, stock refuses nothing. | `src/packs/kbk/hooks/sys_handler.py`: timestop, stun, snare |
| Dual wield (`d637d7b3`, `4c74f158`) | `api.wear_slot`, a registry of places to wear things; a reset row may name such a place. | `src/packs/kbk/flags/progs2_wear_slots.py` adds `dual_wield`; the `dual` command is KBK's |
| A spell's affects, damage and refusals; good and evil | `spell_affects`, `spell_damage`, `spell_stopped`, `alignment_side`. Every core spell asks them through `ctx.put_affect` and `ctx.roll_damage`. Default: stock's. | `src/packs/kbk/hooks/spells.py`: 29 spells with no copy of their code |
| Lag | `wait_pulses` and `daze_pulses`, asked by `state_checks.WAIT_STATE` and `DAZE_STATE` with the name of the skill or command. Default: stock's number. | `src/packs/kbk/hooks/sys_handler.py`: the highest trust waits for nothing |
| Permanent ghosts (`49691405`, `8ca2a268`) | Generic points: a pack may refuse a deed, stop a death, say one's age, and add `marks` before a name. None of them says "ghost". | `src/packs/kbk/hooks/ghosts.py`, `aging.py`: who is a ghost, what a ghost may do, and "(Ghost) " |

The pack template (`tools/pack_template`) uses `marks` too, for "(Sprite)".
That is the test of a good extension point: a second, unrelated game uses it.

## Adding an extension point

1. Write the failing test first, in `tests/` (see `tests/test_hooks.py`). It
   checks that the default gives stock's answer, and that a pack's answer
   changes the result.
2. Add the point. Its body is stock's rule; its docstring names stock's C file
   and function. If stock's code is long, move it into a `stock_<name>`
   function and call that.
3. Call the point where the thing happens in the engine.
4. In the pack, answer it, with a test in `src/packs/<name>/tests/in_game/`.
5. Run the sweeps with only `core` on.

## Workflow

- Use **uv** only: `uv sync --all-extras`, `uv run`, `uv add`. Never pip,
  poetry or pipenv.
- **TDD** (test-driven development): write the failing test first, watch it
  fail, then write the code.
- Tests: `uv run --no-sync pytest <path> --no-cov -p no:cacheprovider`.
  A pack's game tests: `PYROM_PACKS=kbk uv run --no-sync pytest
  src/packs/kbk/tests/in_game --no-cov -p no:cacheprovider`.
- The build's gate is `make check`: `ruff format --check .` (layout),
  `ruff check .` (lint, sorted imports, annotations, docstrings) and
  `ty check src tools` (types). `make format` lays every file out as the gate
  wants it: run it before you commit. A `# ty: ignore[...]` must stay on the
  line that needs it: if the formatter splits that line, move the note. CI, `make build`
  and the package all stop when it fails. New code is strictly typed, and has
  its docstrings, from its first commit. Only tests go without.
- A docstring says what a reader cannot see from the name: the rule, the edge
  case, what None means. A port of a C function names its file and function
  ("Stock act_comm.c do_shout: ..."). Never only repeat the name.
- Never use `git stash`, in any form. Commit work in progress instead.
- Never push, deploy or build images unless the owner asks.

## Proving it

Tests passing is not enough. Before you say work is done, show it plays:

- `tools/play_check.py`: boots each game, plays it over telnet. Run it
  (`uv run --no-sync python tools/play_check.py`) for stock, KBK and a new pack.
- `tools/exercise.py`: every command, spell, room, mob and object, as immortals.
- `src/packs/kbk/tools/balance.py`: KBK's classes against its mobs and each
  other, by level. Run it when you change a class, a level or a fight rule.
- `tools/soak.py`: many random players for a long time, with fast ticks.
- `tests/test_new_pack_play.py`: a newcomer's pack, made and played as
  `docs/building-a-mud.md` says.
- `tools/convert_players.py`: if you change the player file format
  (`player_files.FORMAT`), old files must still convert.
- **The differential sweeps** (`tools/difftest`): 61 scenarios, one per file in
  `tools/difftest/scenarios` (not the `_` files). Each runs stock C and the
  port side by side, with the same random numbers, and must exit 0:
  `uv run --no-sync python -m tools.difftest run <scenario>`. They need the
  stock C build in `.superpowers/stock_c` (`tools/stock_c/README.md`). Run them
  after any engine change.

## Read more

- `docs/building-a-mud.md`: how to build a game as a pack.
- `src/packs/AGENTS.md`: what you may do inside a pack.
- `src/packs/kbk/README.md`: the reference pack, and how KBK code is laid out.
- `src/rom24/hooks.py`: every hook. `src/rom24/api.py`: the pack's surface.
- `docs/superpowers/specs/2026-11-28-extension-platform-design.md`: why the
  engine and packs are split this way.
