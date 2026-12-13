# The KBK pack

KBK (Tartarus 1.0, a ROM 2.4 descendant) on this engine, one piece at a time.
It is a first slice: enough to prove that a game can be added as a pack. It is
a development setup, not yet a game to open to players.

```
PYROM_PACKS=kbk uv run rom24      # stock's commands and rules under KBK's areas, with what is below
PYROM_PACKS=kbk uv run pytest src/packs/kbk/tests/in_game
```

It depends on `core` and takes the place of stock's areas (`pack.json`). With
the pack off, nothing of it is in the game. A character of a race or class of
this pack then plays as a human and a mage. Its file keeps the race, the class,
the skills, the groups, the pack's own data and the objects. They are back when
the pack is. An object comes back carried, not worn.

## What is here

| Part | From KBK |
| --- | --- |
| `areas/` | limbo, midgaard, school, obsidian and skills, with KBK's helps and socials. Made by the converter: do not edit by hand while KBK's `.are` file is the source. |
| `flags/`, `sections/` | The flags only KBK has, and what KBK keeps on a thing that stock does not (`thing.packs["kbk"]`). |
| `races/lich.py`, `race_table.json` | The lich. Three more races that its mobs have. |
| `guild_table.json`, `group_table.json` | The necromancer, with the skills of KBK's table that exist here. |
| `spells/` | Animate dead and vampiric touch. |
| `hooks/experience.py` | What a kill gives, and what a level costs: 1500 and the race's and the class's more, 8% more each level. A death takes no experience. |
| `hooks/armor.py` | Armor cuts damage, 1% for each 75 points and toward 100% past 75%; as in KBK's C, only the armor against magic counts. A blow does not miss by a roll; a ring counts once. |
| `hooks/weight.py` | What one may carry and the heaviest weapon one may wield, by KBK's tables. |
| `hooks/ghosts.py`, `hooks/aging.py` | Each fourth death takes constitution. One who runs out of it, or of years, is a permanent ghost: it hunts and talks, and has no part in what the living do. `go to the light` ends it; after 1000 hours of play it must go. `ghost <name> yes\|no` for immortals. The last deaths are in `permanent_deaths.txt` (the system folder), the files in `dead/` (the players folder). Design: `docs/superpowers/specs/2026-12-12-kbk-ghosts-design.md`. |
| `hooks/limits.py` | Ghostly things, and how many of a limited thing there may be. |
| `areas/obsidian/progs.py` | The holy sword Infinity. |
| `hooks/progs_named.py` | Tells the load report which progs KBK names and nobody has written here. |

## How to bring the next thing over

1. **An area:** run the converter for it, and look at the load report.

   ```
   python src/packs/kbk/tools/convert_areas.py <KBK's area folder> src/packs/kbk/areas <area> [area ...]
   ```

   Name every area that is in the pack, with `help` and `social`: those two
   make `areas/_global`. `--check <KBK's area folder>` converts all of them in
   memory and compares the counts. An exit to an area that is not here leads
   nowhere, and the log says so.
2. **A prog:** the load report (`reload` in the game shows it) has a line for
   each one that waits. Write it in the area's `progs.py` with the decorator of
   its trigger (`api.on_wear(28025)`). The line then goes away.
3. **A special procedure:** the report lists these too. Write it with
   `@api.special("spec_flurry")` in a folder that `code_dirs` names.
4. **A skill, spell, race or class:** its row in the table's `.json` file here,
   and its code in its folder. A class lists what it learns in its own row
   (`skills`), so stock's spells need no change.
5. **A rule of one race or class** is a method of that race or class. **A rule
   of the whole game** is a hook (`rom24.hooks` is the whole list). When KBK
   needs one that is not there, add it to the engine in a general form. Nothing
   in `src/rom24` may name KBK.

Write KBK's file and line in the docstring, and compare with KBK's own C where
a sum is involved.

## What KBK does that this does not yet do

- The fields of `sections/sections.py` are kept, and most have no effect: a
  mob's extra attacks, its regeneration and its share of damage, an object's
  list of who may use it, the cabals (but a ghost keeps out of them).
- `score` shows armor and the weight one may carry as stock does (a tenth of
  the limit); KBK shows armor as a share of damage. A coin weighs as in stock.
- A mob's second weapon (and a brand, and what is strapped on) is only carried.
- A weapon that gets too heavy (strength lost) falls to the floor, as in stock;
  KBK puts it back in the bag, and keeps one that cannot be disarmed.
- KBK has quest credits, a group's limit of 8 levels, and alignments that a
  race or a class must have.
- Damage goes through stock's `fight.damage`.
- A flag that only KBK has is stored and shown, and has no effect of its own.
