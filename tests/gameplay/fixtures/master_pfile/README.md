# master_pfile fixture

A real pfile tree, written by master's own save code (commit `6df7696`), not
hand-built. Task 3 uses it for the Review Focus 1 round-trip test
(`test_fixture_pfile_round_trips_twice_stably` in
`tests/gameplay/test_wave4_pfile_repairs.py`, parametrized over this fixture
and `wave2_pfile`). Task 5 reuses it; keep this name stable for that.

## What the character has

A level-20 character named `Wave4Fixture`, with:

- a pet (a kitten, `MOB_VNUM_FIDO` = vnum 3090) standing in the same room;
- a container (a bag) holding two items (a dagger and a small sword);
- worn gear (the school sword in `main_hand`, the school vest in `body`);
- an affect (`armor`, -20 AC, 24 hours);
- two aliases (`k` -> `kill`, `l` -> `look`);
- a title (" the Fixture Maker").

## How it was made

1. A detached scratch worktree of this repo at `6df7696` (`git worktree add
   --detach <dir> 6df7696`), removed afterward with `git worktree remove`.
2. Three fresh temp directories, for `PYROM_WORLD_DIR`, `PYROM_SYSTEM_DIR`
   and `PYROM_PLAYER_DIR` — never the real `src/data/*`.
3. A small script (kept outside the repo, in the implementer's scratchpad)
   that: boots the world (`db.boot_db()`), builds the character above with
   that commit's own `tests/gameplay/helpers.py` (`make_pc`, `spawn_item`)
   plus direct field assignment for the pet, affect, alias and title, then
   calls `pc.save(force=True)`.
4. The resulting tree under `PYROM_PLAYER_DIR/w/Wave4fixture/` (`player.json`,
   `login.json`, `inventory/*-item.json`) was copied here as-is.

The in-game instance ids inside `player.json` (`_environment`, `pet`, item
ids) are from that one boot and are not meaningful on their own; a load
re-resolves the room by `_room_vnum` and never trusts a saved pet/master/
leader id (see `handler_pc.Pc.__init__`). A test that loads this fixture
should work from a *copy* in `tmp_path`, never this file in place.

Round 1 review (finding I5): this fixture's own saved ids (7546-7551) can
collide with ids the booted test world has already handed out by the time
a test runs -- a plain copy once crashed `extract` on a collision. Copy it
in with `helpers.copy_pfile_with_fresh_ids(FIXTURE_DIR, "Wave4Fixture")`,
not a plain `shutil.copytree`: it remaps every instance id in `player.json`
and every `inventory/*.json` file to a fresh one above anything already
live, the same way a real reboot's instance tracker would.
