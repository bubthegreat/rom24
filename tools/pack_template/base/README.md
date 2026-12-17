# The __PACK__ pack

A pack is a folder that adds to the game, or takes the place of a part of it.
`tools/new_pack.py` made this one. It has one small working example of each
kind of thing. Change them into your own game. The KBK pack (`src/packs/kbk`)
is a big pack that shows each kind at full size.

What a pack may and may not do is in the engine repo's `src/packs/AGENTS.md`.
Read it, and give it to any coding agent that works on this pack.

## Turn it on

```
mkdir -p ~/__PACK__-data/players ~/__PACK__-data/system ~/__PACK__-data/world
export PYROM_PLAYER_DIR=~/__PACK__-data/players PYROM_SYSTEM_DIR=~/__PACK__-data/system PYROM_WORLD_DIR=~/__PACK__-data/world
PYROM_PACKS=core,__PACK__ uv run rom24
PYROM_PACKS=core,__PACK__ uv run pytest <this folder>/tests --no-cov
```

`core` is stock ROM 2.4: its rules, commands, spells and tables. This pack
depends on it (`pack.json`), so it comes even when you name only `__PACK__`.
With the pack off, nothing of it is in the game.

Keep the pack outside the engine's folder if you like. Then tell the game
where it is: `PYROM_EXTRA_PACKS_DIRS=<the folder that holds this one>`.
Several folders are separated by `:` (on Windows, `;`).

The three folders are the game's own: its players, its notes and bans, and
its world's saved state. The first character made in an empty player folder
becomes the implementor. The engine's own `src/data/players` holds a few test
characters, so a game started on it has no implementor to make.

## What is here

| File | The example |
| --- | --- |
| `pack.json` | The name, what it depends on, and the folders of code (`code_dirs`). |
| `commands/do_hello.py` | A command: `hello`, and `hello <name>`. |
| `hooks/marks.py` | A hook answer: `look` and `who` show "(Sprite)" before a sprite's name. |
| `hooks/deaths.py` | An event listener: each death goes to the log. |
| `races/sprite.py`, `race_table.json` | A race a new player may pick. A spell of sleep does not hold it. |
| `guild_table.json`, `group_table.json` | A class, the druid, with its skills and its two groups. |
| `spells/spell_glimmer.py` | A spell: a soft light that makes its target harder to hit. |
| `areas/glade/` | An area: two rooms, a mob, an object, two resets, and a prog. |
| `tests/` | A test of each example, in a running game. |

## How to add

Each code file imports `rom24.api` and registers what it has. A new file in a
folder that `code_dirs` names loads at the next boot, or at `reload`. A new
folder of code needs its name in `code_dirs`. `docs/building-a-mud.md` has a
short example of a skill, a special and a section.

1. **A command.** Copy `commands/do_hello.py`. `@api.command("name",
   pos=api.POS_RESTING, level=0)` registers it. `ctx.ch` is who typed it,
   `ctx.word()` takes the next word, `ctx.send()` and `ctx.to_room()` write.
   To change a command of stock, add `override=True`. KBK: `src/packs/kbk/hooks/ghosts.py`.
2. **A hook answer.** `rom24/hooks.py` is the whole list. An *event* tells you
   that something happened (`character_died`). A *decision* changes one rule
   (`exp_for_kill`): return a value for your answer, or `None` for stock's. A
   *question* lets every pack add a part (`marks`). KBK: `src/packs/kbk/hooks/`.
3. **A race.** A row in `race_table.json`. `"points"` makes it a race a player
   may have; `"new_characters": false` hides it from new players. Its behavior
   is a subclass of `api.PcRace` with `@api.race("name")`. KBK: `src/packs/kbk/races/races.py`.
4. **A class.** A row in `guild_table.json` (61 titles, one for each level 0 to
   60) and its two groups in `group_table.json`: `base_group` (given to all of
   the class) and `default_group` (taken when a new player does not choose).
   The row's `"skills"` gives `[level, cost]` for any skill or spell, of any
   pack; `"groups"` gives the cost of another pack's group. Behavior is a
   subclass of `api.Guild` with `@api.guild("name")` (see `src/packs/core/guilds/thief.py`).
   KBK: the necromancer in `src/packs/kbk/guild_table.json`.
5. **A spell.** Copy `spells/spell_glimmer.py`. `skill_level` and `rating`
   name the classes that learn it, and at which level and cost. KBK:
   `src/packs/kbk/spells/`.
6. **An area.** A folder in `areas/`: `area.json` (its name and its range of
   vnums), `rooms.json`, `mobiles.json`, `objects.json`, `resets.json`,
   `shops.json`. `src/rom24/area_files.py` lists every field. Keep its vnums
   apart from those of every other area that is on. KBK: `src/packs/kbk/areas/`.
   A pack that adds to stock cannot change stock's rooms, so no exit leads in:
   an immortal types `goto 60000`, or a reset puts a portal in a stock room
   (`docs/building-a-mud.md`, "Getting into a new area").
7. **A prog.** In the area's `progs.py`: a function with the decorator of its
   trigger and a vnum, as `@api.on_greet(60000)`. The triggers are in
   `rom24/prog_triggers.py`: greet, speech, give, death, random, entry, and
   for objects wear, remove, get, fight and sacrifice. KBK: `src/packs/kbk/areas/obsidian/progs.py`.
8. **A pack's own data** on a player, a mob or an object: `@api.section`. KBK:
   `src/packs/kbk/sections/`.
9. **A skill** that is not a spell: a row in this pack's `skill_table.json`
   (the fields of `src/packs/core/skill_table.json`, `"spell_fun": null`), a
   class or group that gives it, and a command that uses `ctx.skill(name)`.
10. **A special**, what a mob does on its own: `@api.special("spec_name")` in a
   code folder, and `"spec_fun": "spec_name"` on the mob in `mobiles.json`.
   KBK: `src/packs/kbk/specials/`.
11. **A whole set in place of stock's:** `"replaces"` in `pack.json`. It may
   name `"areas"` (a world of your own), a table (`"race_table"`), or
   `"commands"` and `"skills"` (with `command_order.json` or `skill_order.json`).

## A world of its own (`--world`)

A pack made with `--world` has `"replaces": ["areas"]`: stock's areas, helps
and socials are gone, and its `areas/` folder is the whole world. It starts
with what the engine needs, at stock's vnums, so the engine's numbers work:

- `limbo`: room 2 (Limbo), and the objects the game makes: coins (1-5), corpses
  (10, 11), the parts a death cry leaves (12-17), and what spells make
  (mushroom 20, light 21, spring 22, disc 23, portal 25, rose 1001).
- `chat`: room 1200, where an immortal with no room logs in.
- `town`: the temple (3001, where `recall` goes), the altar (3054, where the
  dead wake), the donation pit, a square, a baker, a map (3162), and fido
  (mob 3090, which takes the place of a saved pet whose mob is gone).
- `school`: room 3700, where a new player starts, the school's armor and
  weapons (3700-3704, 3716, 3718-3722) that `outfit` gives, and two teachers.
- `_global`: the helps (yours first, then a copy of stock's) and the socials.
  `GREETING` is what a new connection sees.

Keep these vnums: the engine names them (`rom24/merc.py`, and the clan
halls of `clan_table.json`). Change their names and words as you like.
`tests/in_game/test_world.py` lists each one and why the engine needs it.

## Read the load report

At each boot the log has a report. In the game, an implementor's `reload`
shows it:

```
Loaded:
  core: race 1, spell 97, class 1, command 255, ...
  __PACK__: hook 2, race 1, spell 1, command 1, table row 4, area 1
  __PACK__/areas/glade: prog 1
Overrides:   what one pack put in the place of another's
Missing:     what something names and nobody has (a mob's race, a special)
Failed:      a file that did not load, and why
```

A file with a mistake is left out, and the rest loads. The line under
"Failed" names the file. Fix it and type `reload __PACK__` (its code and
tables) or `reload __PACK__/glade` (an area: its rows and `progs.py`).

## Tests

`tests/in_game/` runs in a game with the pack on. `tests/test_in_game.py`
starts that game in a process of its own, so the engine's own test run checks
the pack too, with the pack off. Keep a test for each thing you add.
