# wave2_pfile fixture

A real pfile tree, written by the older wave-2 save code (commit `2c246ae`,
the plan commit right at the start of the wave-3 backlog, closer to what the
live server actually runs than current `master`). Same character, built the
same way as `tests/gameplay/fixtures/master_pfile/` — see that folder's
README for the full recipe and env-var setup. Only the commit checked out
into the scratch worktree differs (`2c246ae` instead of `6df7696`).

This fixture carries no `list_order` marker and saves `alias` as a dict, not
a list — exactly what a pfile written before Task 2's newest-first-list
fix looks like. Use it for a load that must repair/migrate an older-format
pfile, not just the current format.

Round 1 review (finding I5): this fixture's own saved ids (7526-7531)
already collide with the booted test world's own ids; a plain copy once
crashed `extract` with "Item to be removed from Item, not in inventory
7530". Copy it in with `helpers.copy_pfile_with_fresh_ids(FIXTURE_DIR,
"Wave4Fixture")`, never a plain `shutil.copytree` — see
`tests/gameplay/fixtures/master_pfile/README.md` for what that does.
`tests/gameplay/test_wave4_pfile_repairs.py::test_fixture_pfile_round_trips_twice_stably`
is parametrized over both fixtures.
