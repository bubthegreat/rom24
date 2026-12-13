# All of KBK as the reference pack, and a pack bootstrapper — design

Owner's order, 2026-12-13: "make sure we have a fully playable modular
implementation and a plugin bootstrapper that will give someone a basic
barebones mud stock they can use to build something like kbk - kbk will be a
reference implementation ... Don't stop until it's ready". Also: fix the three
KBK gaps found in the armor review.

## What "ready" means

1. **Stock is playable**: with only `core` on, the game boots, a new player can
   be made, and play works; the 61 stock sweeps pass.
2. **A bootstrapper**: one command makes a new pack that someone can grow into
   their own game: `python tools/new_pack.py <name> [--world]`. The pack loads,
   its example command, hook, race, class, spell and area work, and its own
   tests pass. With `--world` it replaces stock's areas with a barebones world
   that has every room and object the engine needs.
3. **KBK, all of it, as a pack**: all 100 areas, 24 races, 13 classes, KBK's
   skill and group tables, and the code behind KBK's commands, skills, spells,
   specials, progs, cabals and quests. "Ready" is measured by a machine-made
   list, `src/packs/kbk/tools/port_status.py`: each named thing in KBK's C and
   whether the pack has it. Its count of missing things goes to zero, or each
   one left is named with the reason (for example, OLC, which the engine does
   another way).
4. **The gaps**: a too-heavy weapon goes back into the bag in KBK and stays
   when it cannot be disarmed; KBK's experience has no floor; `score` shows
   KBK's armor and carrying.

## Order

1. Gaps (engine decisions `weapon_too_heavy`, `lowest_exp`, `score_armor`,
   `score_carrying`) and their KBK answers.
2. Bootstrapper (parallel, its own worktree).
3. KBK's tables: races, classes, skills, groups, titles, from KBK's `const.c`
   and `tables.c`, by a converter in the pack's tools, like the area converter.
4. All 100 areas into the pack.
5. `port_status.py`, then the code, in parts by KBK source file, parallel where
   the files are disjoint: spells (magic.c, moremagic.c, extra.c, necro.c,
   commune.c), skills (fight.c, morefight.c, assassin.c, ranger.c),
   commands (act_*.c, act_wiz.c), specials (special.c), progs (iprog.c,
   mprog.c, rprog.c), cabals (morecabal.c), quests and bounties.
6. A live boot of KBK and a player's play from creation to a kill, a level and
   a quit, by a script.

## Rules (unchanged)

- No KBK code in `src/rom24/`. A missing extension point is added to the
  engine generically, with stock's rule as its default.
- Stock play unchanged: the 61 sweeps pass before each merge.
- Each part: plan, build in a worktree, one fresh reviewer, one fix pass,
  sweeps, fast-forward local master. Never push, deploy or stash.
- KBK's own numbers are checked against KBK's C, compiled where it is math.
