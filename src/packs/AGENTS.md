# Working inside a pack

This is for an agent that changes a pack under `src/packs`. Read the
repo's `AGENTS.md` first. It has the rules for the whole repo.

A pack is one game: its rules, content, commands, spells, data and tests. It
changes what the engine (`src/rom24`) does only through extension points: hooks
(`src/rom24/hooks.py`, the full list), registries (`src/rom24/api.py`) and
tables (JSON files of rows).

`core` is special. It is stock ROM 2.4. Change it only to match stock's C.
It must never name another pack (`tests/test_engine_pack_line.py` checks).

## You may

- Add or change the pack's own commands, spells, skills, races, classes,
  specials, progs, areas, tables, flags and sections.
- Answer a hook with `@api.hook(api.hooks.<name>)`. Return `None` from a
  decision to keep stock's rule for that case.
- Take the place of a stock command or spell with `override=True`, of one
  stock room, mob, object or table row with `"__override__": true` in its row,
  or of a whole set with `"replaces"` in `pack.json`.
- Change one detail of a stock spell with the hooks `spell_affects`,
  `spell_damage` and `spell_stopped`, or a row of numbers in
  `skill_table.json` with `"__override__": true`. Copy a spell only when it
  does something else.
- Change how long any command makes one wait with the hook `wait_pulses`. Do
  not replace a stock command only to change its lag.
- Change how a thing, a person or a room is shown, what one says and who hears
  it with the hooks under "what one sees" and "talk", and add a channel with
  `api.channel`. Do not replace `look`, `say` or a channel only for that.
- Keep data of your own on a player, mob, object, room or area with
  `@api.section`. It is saved under the pack's name.
- Put code that several files share in `lib/`. Reach it with
  `api.pack_module("<pack>/lib/<file>.py")` inside the function that uses it.
  Before you write a helper, search `lib/` for the C function's name: the rule
  may be there already. Never write one rule twice.

## You may not

- Import another file of a pack with `import`. Use `api.pack_module`.
- Keep a module from `api.pack_module`, or any game state, in a module
  variable. A reload replaces the module. State lives on the world
  (`thing.packs["<pack>"]`).
- Copy engine code into the pack to change it. Answer an extension point.
- Test a race or class inside a hook handler (`if ch.race == "lich"`). A rule
  of one race or class is a method of that race or class.
- Edit `src/rom24` to make the pack work, unless the change is a generic
  extension point that a second, unrelated game would want. Its default must
  be stock's rule. See "Where does this change go?" in `AGENTS.md`.
- Add a new code folder without naming it in `"code_dirs"` in `pack.json`.
  Code loads only from those folders.

## Tests and proof

- Each thing you add gets a test in `tests/in_game/`. It runs in a game with
  the pack on. Write the test first.
- Run them: `PYROM_PACKS=<pack> uv run --no-sync pytest
  src/packs/<pack>/tests/in_game --no-cov -p no:cacheprovider`.
- `make check` must pass: ruff (the format, and a docstring on each public
  function) and ty read every pack in this folder. Run `make format` first.
- Then play it: `uv run --no-sync python tools/play_check.py <pack>` for
  `kbk`; for other packs see `AGENTS.md`, "Proving it".

## Read more

- `docs/building-a-mud.md`: each kind of thing, with examples.
- `src/packs/kbk/README.md`: the reference pack and its `lib/` helpers.
