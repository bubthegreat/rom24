# Building your own MUD on rom24

rom24 is ROM 2.4 in Python. Stock ROM is one pack, `core`. Your game is a pack
too: a folder of tables, code and areas that adds to stock, or takes the place
of parts of it. Nothing in `src/rom24` changes for your game.

## 1. Make the pack

```
uv run python tools/new_pack.py mygame            # adds to stock's world
uv run python tools/new_pack.py mygame --world    # a barebones world of its own
```

The pack goes in `src/packs/mygame`. With `--into DIR` it goes in a folder of
your own; then tell the game where with `PYROM_EXTRA_PACKS_DIRS=DIR`.

The pack has one small working example of each kind of thing: a command
(`hello`), a hook answer, a race (sprite), a class (druid), a spell
(glimmer), an area with a mob, an object, resets and a prog, and tests.

With `--world` the pack replaces stock's areas. Its world has only what the
engine needs, at stock's vnums: Limbo and the objects the game makes (coins,
corpses, what spells create), the chat room, a temple and its altar, and a
school where a new player starts. The engine's numbers for these are in
`src/rom24/merc.py`. The pack's `tests/in_game/test_world.py` lists each one
and why the engine needs it.

## 2. Turn it on

```
PYROM_PACKS=core,mygame uv run rom24
PYROM_PACKS=core,mygame uv run pytest src/packs/mygame/tests --no-cov
```

A pack made with `--into <folder>` lives outside `src/packs`: name its folder
too, in both commands:

```
PYROM_EXTRA_PACKS_DIRS=<folder> PYROM_PACKS=core,mygame uv run rom24
PYROM_EXTRA_PACKS_DIRS=<folder> PYROM_PACKS=core,mygame uv run pytest <folder>/mygame/tests --no-cov
```

Connect with any telnet client to port 1337 (`PYROM_PORT` changes it). The
first character made becomes the implementor.

The log shows a load report at each boot: what each pack loaded, what one
pack put in the place of another's, what is named and missing, and what failed
to load. A file with a mistake is left out; the rest loads. In the game, the
implementor's `reload` shows the report, and `reload mygame` loads the pack's
new code without a reboot.

## 3. Grow it

The pack's `README.md` says how to add each kind of thing. In short:

| To add | Where | A bigger example in KBK (`src/packs/kbk`) |
| --- | --- | --- |
| A command | `commands/`, `@api.command` | `hooks/ghosts.py` (`ghost`, and `go` over stock's) |
| A rule of the whole game | `hooks/`, `@api.hook` (the list: `src/rom24/hooks.py`) | `hooks/experience.py`, `hooks/armor.py`, `hooks/weight.py` |
| A race | `race_table.json`, `races/`, `@api.race` | `race_table.json`, `races/races.py` |
| A class | `guild_table.json`, `group_table.json`, `@api.guild` | the necromancer in `guild_table.json` |
| A spell | `spells/`, `@api.spell` | `spells/` |
| An area | `areas/<name>/` (fields: `src/rom24/area_files.py`) | `areas/`, and `tools/convert_areas.py` for old `.are` files |
| A prog | `areas/<name>/progs.py`, `@api.on_greet` and the rest | `areas/obsidian/progs.py` |
| Data of your own on a thing | `@api.section` | `sections/` |
| Flags of your own | `api.flag` | `flags/` |
| A whole set in place of stock's | `"replaces"` in `pack.json` | `"replaces": ["areas"]` |

Code imports `rom24.api`. That is the stable surface; `ctx.engine` reaches
the rest of the engine and may change.

Keep a test for each thing you add, in `tests/in_game/`. The engine's own test
run (`uv run pytest`) runs them too, in a process with the pack on, for a pack
in `src/packs`; run a pack kept elsewhere with the command of step 2.
