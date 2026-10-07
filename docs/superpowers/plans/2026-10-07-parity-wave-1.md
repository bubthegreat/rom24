# Stock ROM Parity — Wave 1 (systemic bug fixes) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the Python port behave like stock ROM 2.4b6 for the bugs players hit most. Each fix is pinned by a regression test.

**Architecture:** Bug fixes only. Each task fixes one root cause where the port diverges from the stock C. It adds a behavior test that drives the game the way a player would (through `pc.interpret(...)` when a command is involved), and it is reviewed against the stock C function.

**Tech Stack:** Python 3.12, pytest, uv. The harness is in `tests/gameplay/helpers.py`: `make_pc`, `spawn_mob`, `spawn_item`, `run`, `_room`. The fixtures are `booted_world` (repo-root conftest.py) and `discord` (tests/conftest.py; it captures contained exceptions as posts).

**Spec:** the behavior of stock ROM 2.4b6. The source is at `.superpowers/ref/rom24b6/src/` (read-only, git-ignored). The gap list comes from the 2026-10-07 parity audit; the owner pre-approved parity bug fixes.

## Global Constraints

- The stock C is the authority. Read the cited C function completely before changing the port. Match its behavior, not its code style. Write idiomatic Python that reads like the surrounding port code.
- Every fix gets a regression test first. Watch it fail for the expected reason (RED), then fix it (GREEN). Put gameplay tests in `tests/gameplay/test_<area>.py`. Group related tests in one file per task.
- Tests must not post exceptions. When a test drives a path that the error boundaries guard, request the `discord` fixture and assert `discord.drain() == []`. Otherwise a swallowed exception would let the test pass.
- Fix only the task's root cause. If you find another bug, record it in your report under "Other bugs found". Do not fix it.
- No new dependencies. Never start the server. Never touch the network.
- Git: stage only the files you changed. Never `git add -A` / `git add .`. Never `git stash`, `git checkout`, or `git reset`. Never push. Commit subjects go on their own line; attribution trailers go as separate `-m` arguments.
- The working tree has unrelated dirty files (bug.txt, typo.txt, mem.dmp, .coverage, src/data/players/...). Never commit them.
- Test commands: focused `uv run pytest <file> -q --no-cov -p no:cacheprovider`; full suite once before committing, `uv run pytest tests src/areas -q --no-cov -p no:cacheprovider`. `uv run ty check src` must still exit 0.
- Known quirk: `uv run python -c "import rom24.update"` fails standalone (pre-existing circular import). Work inside pytest.

## Review Focus

1. Pfiles saved by the old code with bad values (for example an affect whose type is not a string, or `affected_by = None`) → loading must not crash. A fix that changes a stored type must still load old saves, or must convert them on load.
2. Commands typed with no argument, with an abbreviation, or with a target that does not exist → stock gives a message, not a traceback. Each command task tests at least one of these.
3. A target that is an object versus a character, and an id versus an object (`master`, `leader`, `on`, `pet`, `room.people`): the port mixes them, so each fix states which one the field holds and keeps it consistent.
4. Things that only happen on a tick (decay, weather, resets): test the tick function directly, with `monkeypatch` for randomness and time, and restore any globals it changes.
5. Players versus mobs: stock behavior often differs by `IS_NPC`. Test the player path for each fix, and the mob path where stock differs.

---

### Task 1: Affect types are spell names (critical)

**Bug.** Player spells store the skill object (a namedtuple) as `af.type`, while the engine everywhere else uses the spell *name* string (`skill_table[paf.type]`, `is_affected(ch, "plague")`, the progs, `special.py`, and `api` `ctx.cast`). As a result:
- player-cast affects never wear off (TypeError in `update.char_update`, swallowed per character every tick);
- a player with any spell affect cannot be saved (the json dump fails), so `save`, autosave and `quit` all fail;
- the cure, healer and berserk checks compare a string with an object and miss.

**Root cause to confirm.** `do_cast` (`src/packs/core/commands/do_cast.py`) and `handler_magic.obj_cast_spell` (scrolls, wands, staves, potions) pass the skill object as `sn` to `spell_fun`. Spells then set `af.type = ctx.sn`.

**Fix.** Pass the spell name everywhere a `spell_fun` is called, matching `api.py` and `prog_context.py`. Audit every `spell_fun(` call site and every `af.type =` / `affect_find` / `is_affected` use, so that the affect type is always the name string. Old pfiles can't contain object types (saving them failed), but add a defensive conversion on load: if an affect `type` is not a str, use its `.name`.

**Tests** (`tests/gameplay/test_affect_types.py`):
- `cast armor` on yourself stores the affect type `"armor"`.
- After the duration's ticks of `update.char_update()` (isolate `instance.characters` to the player; set `update.save_number` so there is no autosave), the affect is gone and the wear-off message was sent.
- A player with an active `armor` affect can be serialized: `pc.save(...)` with `PYROM_PLAYER_DIR` pointed at `tmp_path`, or the serializer it uses, does not raise.
- Quaffing a potion or reciting a scroll (`obj_cast_spell`) also stores the name.
- `cure poison` removes a poison affect that the poison spell put on.

---

### Task 2: Object decay (`obj_update`)

**Bug.** `update.item_update` skips every timed object with `if timer <= 0 or timer > 0: continue`. Corpses, food, potions, portals and floating discs never decay, and the donation pit grows forever. The decay code after that line is also reported broken.

**Stock reference.** `update.c: obj_update`.

**Fix.** Port the stock logic: decrement timers; on expiry pick the message by item type; spill the contents (to the room, the carrier, or the containing object, as stock does); extract the object.

**Tests** (`tests/gameplay/test_decay.py`):
- An NPC corpse with timer 1 in a room, holding an item: after one `item_update()` the corpse is gone, the item is on the floor, and the room got the decay message.
- Food with timer 1 in a player's inventory decays with the carrier message.
- An item with timer 0 (no timer) is never extracted.
- Item affects with a string type (for example an object `bless`, or envenom's `"poison"`) tick down and wear off in `item_update` without a TypeError. Today `paf.type > 0` raises for string types. Also fix the inverted `multi` check: stock sends `msg_obj` only when no other affect of the same type remains.

---

### Task 3: Game clock and weather

**Bug.** `weather_update` is commented out in `update_handler`, so the game hour never advances. Day and night are frozen, and shop opening hours stay at whatever the boot hour was. The weather broadcast loop is broken as well.

**Stock reference.** `update.c: weather_update` and the `update_handler` call site (called on `pulse_point`).

**Fix.** Port `weather_update` faithfully (time advance, sunrise/sunset messages to awake outdoor characters, sky changes), and call it as stock does. The `random.getrandbits(2)` replacement for `number_bits(2)` is already in place.

**Tests** (`tests/gameplay/test_time_weather.py`):
- From hour 4, one `weather_update()` advances the hour to 5 and sends the dawn message to an awake player who is outdoors (not to one who is indoors).
- Hour 23 rolls over to 0, and the day advances.
- A shopkeeper with stock open/close hours refuses `list` outside them and accepts it inside them (with `handler_game.time_info.hour` monkeypatched).

---

### Task 4: Punctuation command shortcuts

**Bug.** `'hello` (say), `.hello` (gossip), `;hello` (gtell), `,hello` (emote) and `:hello` (immtalk) pass the punctuation mark as the argument instead of the text. The code takes `argument[:1]` where it should take `argument[1:]` (`handler_pc.py` interpret, and the same in `handler_npc.py`).

**Stock reference.** `interp.c: interpret` (the `!isalpha` / `isdigit` branch).

**Tests** (`tests/gameplay/test_dispatch.py`, append): `run(pc, "'hello there")` gives `You say 'hello there'`. One more shortcut: `,smiles` emotes.

---

### Task 5: Groups, followers and `order` (id vs object)

**Bug.** `do_group` compares an id with an object, so `group <name>` always says the target isn't following you. It also sets `leader` to an object where the rest of the code expects something else. `do_order` has the same comparison bug. There is no group XP split, and `gtell` and `split` don't work for groups.

**Stock reference.** `act_comm.c: do_follow, add_follower, stop_follower, do_group, is_same_group, do_order, do_gtell, do_split`; `fight.c: group_gain`.

**Fix.** Decide which the port stores in `master` and `leader` (object or instance id). Check the save/load and the existing users. Make every reader and writer consistent with that choice. Write the decision in the report.

**Tests** (`tests/gameplay/test_group.py`):
- `follow` then `group <name>` puts both players in a group; `group` lists both.
- `gtell` reaches the other member.
- Killing a mob splits the XP between members (`group_gain`).
- `order <charmed mob> say hi` makes the charmed mob speak.
- `group nobody` gives the stock "They aren't here." message.

---

### Task 6: Furniture (`sit`/`rest`/`sleep`/`stand` on objects)

**Bug.** `sit`/`rest <furniture>` overwrite the found object with `ch.on` (an `else` on the wrong `if`). `sleep` and `stand` on furniture store an object in `ch.on`, where `look` expects an id. `look` then raises KeyError for everyone in the room, and the sleeper gets no furniture regen bonus.

**Stock reference.** `act_move.c: do_stand, do_rest, do_sit, do_sleep, do_wake`; `act_info.c: show_char_to_char_0` (the "is sleeping on" text); `update.c: hit_gain/mana_gain/move_gain` (the furniture bonus).

**Fix.** Make `ch.on` hold one consistent type (match the save format) in every reader and writer.

**Tests** (`tests/gameplay/test_furniture.py`):
- `sleep bed` (spawn a furniture object that allows sleeping) sets the position to sleeping on it.
- Another player's `look` in the room works and shows "is sleeping on".
- `hit_gain` includes the furniture heal bonus.
- `sit chair` / `rest chair` use the named object.
- `stand` clears it.

---

### Task 7: `x = x.rem_bit(...)` corrupts state

**Bug.** `rem_bit` returns None. `do_steal.py:62` assigns its result back to `ch.affected_by`, so a failed steal permanently corrupts the character, and the corruption is saved. `do_pardon.py:28,34` and `do_log.py:41` do the same.

**Fix.** Call `rem_bit` for its side effect only. Grep the whole codebase for `= .*\.rem_bit(` and `= .*\.set_bit(` and fix every one. Also add a defensive repair on pfile load: an `affected_by`/`act`/`comm` value of None becomes an empty bit field.

**Tests** (`tests/gameplay/test_steal.py`, plus imm tests where useful):
- A failed `steal` (force failure by monkeypatching the random roll) leaves `ch.affected_by` a working bit field without AFF_SNEAK.
- `pardon <pc> killer` clears the flag and leaves `act` intact.
- `log <pc>` toggles.

---

### Task 8: `cast` targeting and skill improvement

**Bug.** In `do_cast`, the `TAR_OBJ_CHAR_DEF` branch is inverted. `cast bless <player>`, `cast invis <player>` and `cast 'remove curse' <player>` give the spell None, and the mana is spent anyway. Also, a successful cast never calls `check_improve` for mana classes (the call is inside the wrong `else`).

**Stock reference.** `magic.c: do_cast`.

**Tests** (`tests/gameplay/test_cast.py`):
- `cast bless <other player>` blesses the target.
- `cast invis <item in inventory>` makes the item invisible (`TAR_OBJ_CHAR_DEF` object path).
- With the improve roll forced, a successful cast calls `check_improve(..., True, ...)`.
- `cast bless nobody` gives the stock message and spends no mana.

---

### Task 9: Object spells and dragon breath

**Bug.** These spells crash:
- `enchant weapon` / `enchant armor` (`obj.wear_loc`, `pIndexData`, `extra_flags`);
- `remove curse` cannot uncurse items (`obj.extra_flags`, `victim.contents`);
- `bless` / `curse` on objects;
- `fire breath` / `frost breath` (they loop over ids as objects).

**Stock reference.** `magic.c: spell_enchant_weapon, spell_enchant_armor, spell_remove_curse, spell_bless (object branch), spell_curse (object branch), spell_fire_breath, spell_frost_breath` (and their helpers in effects.c).

**Fix.** Port each to the port's item API (`item.flags`, `item.extra_flags`/`item_flags` as the codebase uses them, `instance.items[...]`, `ch.inventory`). Use `discord` assertions so that a contained crash fails the test.

**Tests** (`tests/gameplay/test_object_spells.py`):
- Enchanting a weapon raises its hit/dam affects (force success via the roll).
- Enchanting armor lowers its AC.
- `remove curse` removes NODROP/NOREMOVE from an inventory item.
- Blessing an object sets BLESS.
- A dragon breathing fire on a player damages them and has a chance to burn items, with no exception.

---

### Task 10: `affects` command

**Bug.** `do_affects` reads `paf.type.name`. That crashes for string-typed affects (sneak, berserk, dirt kicking, food poison), and after Task 1 every type is a string.

**Stock reference.** `act_info.c: do_affects`.

**Tests** (`tests/gameplay/test_info_affects.py`): `affects` with armor plus sneak lists both with their durations (the stock format at the player's level).

---

### Task 11: Sacrifice silver exploit

**Bug.** `sacrifice` with autosplit on raises after paying out the silver (it loops over room people ids as objects), and the item stays. Repeating it gives infinite silver.

**Stock reference.** `act_obj.c: do_sacrifice`.

**Tests** (`tests/gameplay/test_sacrifice.py`): with autosplit on and a group member present, `sacrifice <item>` pays once, splits, and removes the item. A second `sacrifice <item>` finds nothing.

---

### Task 12: Command levels and abbreviation order

**Bug.**
- `flag` is registered at level 0 (stock L4).
- `freset` (not in stock) is level 0, so mortals can reset areas.
- Abbreviations resolve to commands the player can't use: `g` resolves to goto, `o` to ofind, `p` to poofin, `pu` to purge, `sl` to slay. Mortals get "Huh?". Stock skips commands above the player's trust and keeps searching.
- `at` is registered as `doat`.
- `Pc.interpret` lacks stock's empty-argument return (`interp.c` ~378: `if (argument[0] == '\0') return;`). A whitespace-only line (reachable through `force`/`order`/`at`) raises IndexError. `Npc.interpret` already has the guard.

**Stock reference.** `interp.c: interpret` (the command search loop with the trust check) and the `cmd_table` order and levels.

**Fix.**
- Make the prefix search skip commands whose level is above the character's trust.
- Make the order of the first matches follow stock `cmd_table` order (stock lists common commands first: north… look, get…).
- Set `flag` to L4, and `freset` to the same level as stock `reset`-like immortal commands (L4 is acceptable; write the choice in the report).
- Register `at`.

**Tests** (`tests/gameplay/test_dispatch.py`, append):
- A level 10 player typing `g sword` gets `get`.
- `l` is look.
- `pu` for a mortal is not purge (it resolves to the next allowed match, or "Huh?" as stock would).
- A mortal typing `flag` / `freset` gets "Huh?".
- An immortal `at <room> look` works.
- `pc.interpret("   ")` is a silent no-op, and `force <pc>   ` (whitespace only) does not raise.

---

### Task 13: Area resets and mob movement

**Bug.**
- `db.area_update` reset cadence is wrong. The age reset is outdented, and it uses `area.character` (always 0) instead of the player count. Occupied areas reset about every 6 minutes; empty areas never reset.
- In `reset_room`, G/E resets have the `if not last` check commented out, and `m_reset` overwrites `npc`. Existing mobs and shopkeepers gain duplicate items on every reset.
- R resets shuffle only one exit.
- `mob.zone` is never set, so mobs never wander home.
- The wander and scavenge odds are about 10x stock.

**Stock reference.** `db.c: area_update, reset_area/reset_room` (the M/O/P/G/E/D/R handling); `update.c: mobile_update` (the wander/scavenge odds); `db.c: create_mobile` / `reset_room` (where `zone` is set).

**Tests** (`tests/gameplay/test_resets.py`):
- An occupied area resets at stock age.
- An empty area resets at stock age.
- Resetting twice does not give a shopkeeper duplicate G items.
- A reset mob has `zone` set.
- With randomness pinned, wander and scavenge happen at the stock odds (`number_bits(3)` / `number_bits(6)` equivalents).

---

### Task 14: Small crashers

Fix each against stock, with one test each (`tests/gameplay/test_misc_parity.py`):
- `nanny.py:486`: `ch_dummy` is used after `del` on the 2FA login path (UnboundLocalError). Test the state function with a stand-in descriptor.
- `compare <one item>` crashes (stock compares against the worn item of the same type).
- `recall` makes `move` a float (stock uses integer division).
- Shopkeeper gold becomes a float after a sale (integer arithmetic as in stock).
- `practice <multi word skill>` needs quotes (stock does not).
- `buy N*item` (stock `buy 3*bread`) is unsupported.
- `description <text>` does not replace the description (stock: `description <text>` sets it; `+`/`-` add or remove lines).
- `get` is blocked for everyone in a room whenever anyone sits on any furniture there: the handler_item `get` guard (~line 687) checks `on_item.instance_id in item.in_room.items` instead of whether *this* item is the furniture someone is on. Stock `act_obj.c: get_obj` refuses only when a character is on the object being taken. Test: a PC sits on a chair, and another PC can `get` a different item in the room, but not the occupied chair.
- `flag` (do_flags.py) is registered with POS_RESTING / LOG_NORMAL; stock is POS_DEAD / LOG_ALWAYS. Its `plr` branch has a double-negative flag check, and `argument.strip("+")` / `"-"` / `"="` calls whose results are discarded (no-ops). Match stock act_wiz.c do_flag. Test: `flag char <pc> plr +holylight` sets and `-` removes.
- New players start drunk and starving: `handler_pc.py` sets `condition = [48, 48, 48, 0]`, but the indexes are DRUNK=0 and HUNGER=3. Stock (`save.c` new char) sets THIRST, FULL and HUNGER to 48 and DRUNK to 0. Test: a fresh `Pc` is not drunk and not hungry.

---

### Task 15: Pet shops

**Bug.** Pet-shop `list` and `buy` crash: `merc.read_word`, `handler_game.act_PET`, `pIndexData`, and ids used as objects.

**Stock reference.** `act_obj.c: do_buy` (the pet-shop branch) and `do_list` (the pet-shop branch).

**Scope.** Buying and listing pets only. Saving pets (`fwrite_pet`) is a separate Wave 2 feature.

**Tests** (`tests/gameplay/test_pet_shop.py`): in the Midgaard pet shop, `list` shows the pets; `buy <pet>` charges gold, creates a charmed follower with ACT_PET that follows the buyer, and sets `ch.pet`. Buying a second pet is refused as in stock.

---

### Task 16: Spell-name consistency (found during Task 1)

After Task 1 every affect type and spell `dt` is a name string. These places still disagree with that, or with stock:
- `spell_dispel_magic.py` and `fight.py` (~line 529) strip `"invis"`, but the spell is named `"invisibility"`. Stock uses `skill_lookup("invis")`, a prefix match. `spell_faerie_fog.py` strips `"mass_invis"` (underscore), which never matches `"mass invis"`. Resolve these names the way stock does: a prefix lookup in `const.skill_table` gives the canonical name.
- `fight.py` (~line 493): `dam > 1200 and dt >= TYPE_HIT` raises TypeError when `dt` is a spell or skill name. Match stock `damage()`: the over-1200 check applies only to weapon hits (`dt >= TYPE_HIT` for integer dt).
- `handler_magic.py` (~line 159): `"bad sn %d." % sn` raises TypeError for a string sn. Log with `%s`.
- `special.py` `spec_cast_adept`: `random.randint(1, 15)` means case 0 (armor) never fires. Stock uses `number_bits(4)`, which gives 0–15.
- `do_recite.py`: the "You recite $p." / "$n recites $p." messages appear only when a target argument is given. Stock always shows them.

Also (found during Task 15):
- `do_flee.py` sets `ch.in_environment = ...`, but that attribute has no setter (a no-op). Stock do_flee temporarily moves `ch->in_room` to test the exit, then restores it. Check whether fleeing actually works today. Fix it to match stock act_move.c do_flee: the random exit attempts, the XP loss for PCs, and the "You flee from combat!" message. Test: a fighting PC types `flee` with a valid exit, ends up in another room, is no longer fighting, and loses the stock XP.
- `do_buy.py` pet branch: `pet.comm = <int OR>` overwrites the Bit field with a plain int. Use set_bit, as stock `SET_BIT(pet->comm, ...)`.
- `do_list.py`: the `if item.inventory:` branch tests the wrong property (stock checks ITEM_INVENTORY: `item.flags.shop_inventory` or the port's equivalent). Fix it so shop-inventory items list as stock does.

**Stock reference.** `magic.c: spell_dispel_magic, spell_faerie_fog, skill_lookup`; `fight.c: damage, one_hit` (the invis strip on attack); `magic.c: obj_cast_spell`; `special.c: spec_cast_adept`; `act_obj.c: do_recite`.

**Tests** (`tests/gameplay/test_spell_names.py`):
- `dispel magic` removes invisibility from a target.
- Attacking while invisible strips invisibility (stock fight.c).
- `faerie fog` strips mass invis.
- `damage(..., dt="fireball")` with dam > 1200 does not raise.
- An item that names an unknown spell logs instead of raising.
- With pinned randomness, `spec_cast_adept` can cast armor.
- `recite <scroll>` with no target shows the recite messages.

---

### Task 17: XP gain parity (found during Task 5)

**Bug.**
- `fight.xp_compute` begins with `return 5000`, a leftover stub, so every kill grants 5,000 XP and players level absurdly fast. The real port below the stub is unverified.
- `fight.group_gain` enforces the "You are too high/low for this group." level filter, which stock has commented out ("Taken out, add it back if you want it", fight.c ~1737).

**Stock reference.** `fight.c: xp_compute` (base XP by level range, kill bonus, the alignment adjustments by victim alignment, the time-played adjustment for low levels, and the final scaling by group levels) and `fight.c: group_gain`.

**Fix.** Remove the stub. Make `xp_compute` match stock exactly, including the integer arithmetic. Disable the group level filter as stock does.

**Tests** (`tests/gameplay/test_xp.py`):
- XP for killing a mob 3 levels below versus equal to versus above the killer follows stock's table (pin the randomness `number_range`).
- The alignment adjustment for a good killer slaying a good victim reduces XP.
- A two-person group splits XP by level share.
- A member 6 levels above the leader still gets XP (no filter).
- A player gains a level only after earning the stock `exp_per_level` amount.

---

### Task 18: Reset counts, world limits, and reset-loop parity (found during Task 13)

**Bug.**
1. Per-template `count` (`pMobIndex->count` / `pObjIndex->count` in stock) is never maintained, so it stays 0. As a result:
   - M resets never enforce the world limit (`arg2`). A mob that wanders out of its reset room is duplicated on the next reset.
   - The G/E `count < limit` and P `count >= limit` checks are always "under limit".

   Stock increments the count in create_mobile/create_object and decrements it in extract_char/extract_obj. The port keeps `instance.instances_by_npc[vnum]` / `instances_by_item[vnum]`. Either maintain `count` the way stock does, or derive it from those lists. Pick one source of truth and use it in every reset check.
2. `db.p_reset`: the fill loop adds one item even when the container already holds `arg4` items. Stock uses `while (count < arg4)`.
3. `db.d_reset` never sets `last = True` (stock does).
4. `db.g_e_reset`: E resets ignore `arg3`, the stock wear location (`equip_char(mob, obj, pReset->arg3)`), and `replace=True` can unequip an existing item.
5. `db.g_e_reset`: the shop olevel loop for pills, potions and scrolls uses values as indexes. It is unreachable today because every template is new_format; make it correct, or remove it with a comment citing new_format.
6. Port-wide: `number_percent()` is `random.randint(1, 99)`. Stock returns 1..100.

**Stock reference.** `db.c: reset_room` (all branches), `create_mobile`, `create_object`; `handler.c: extract_char`, `extract_obj`; `db.c: number_percent`.

**Tests** (`tests/gameplay/test_resets.py`, append):
- After one reset of a room with an M reset of world limit 1, moving the mob out and resetting again does NOT create a second one.
- Extracting the mob and resetting creates exactly one.
- A P reset into a container already holding `arg4` items adds none.
- An E reset equips into the `arg3` wear location.
- `number_percent()` can return 100 (pin `random.randint`, or check the call bounds).

---

### Task 19: Live game time (`current_time`) (found during Task 17)

**Bug.** `merc.current_time` starts at 0 and is never updated. Stock sets `current_time` from the system clock on every game-loop pass (comm.c game_loop: `gettimeofday(&now_time); current_time = (time_t) now_time.tv_sec;`). Every played-time calculation therefore runs against 0: xp_compute's `time_per_level`, `advance_level`'s `last_level`, save's `Plyd` (played time), logon-based idle timers, and anything else that reads current_time. Some modules also import it with `from rom24.merc import *`, which takes a stale one-time copy, so updating `merc.current_time` alone would not reach them.

**Fix.** Update `merc.current_time` once per game-loop iteration (comm.game_loop, where stock does it). Make every reader use the live value (`merc.current_time` through the module, or a small accessor), not a star-imported copy. Grep every use of `current_time`.

**Tests** (`tests/gameplay/test_game_time.py`):
- After one game-loop step (call the function that updates it, or a small extracted helper), `merc.current_time` is close to `time.time()`.
- A PC's played time saved by `save` grows with real time elapsed since logon (monkeypatch time).
- xp_compute's time adjustment uses real played time (with played time below the stock threshold, a low-level character's XP is reduced as stock does).

---

### Task 20: Equipment/extract integrity (CRITICAL — found during Task 18)

**Bug.**
1. `raw_equip` leaves a worn item in `inventory`, and `raw_unequip` then appends it again. So `Living.extract`'s inventory loop extracts the worn item twice, and the second extraction raises KeyError (probe: `make_pc` + `wield sword` + `pc.extract(True)` raises KeyError). Effects:
   - `quit` for any player wearing gear;
   - char_update's wander-home extract for E-reset mobs (swallowed by the guard; the mob stays);
   - `remove` leaves a duplicate inventory entry.

   Stock keeps the worn item in `ch->carrying` with `wear_loc != WEAR_NONE`: one list, no duplicates. extract_char extracts each carried object once.
2. `Living.extract` has `nuke_pets` commented out (living.py ~675). A quitting player's pet stays in the world (stock extract_char → nuke_pets extracts it). nuke_pets itself passes a raw pet id to stop_follower; fix it to resolve the id.
3. `Items.extract` (handler_item.py ~457-472) extracts contents only when the item has an environment. A container with no environment leaks its contents, and they remain in instances_by_item, counting toward limits.
4. `do_mstat` "Count:" shows the dead per-instance `count` (always 0). Use `db.npc_count(victim.vnum)`, matching stock's `pIndexData->count`.
5. `db.p_reset` puts items into `instances_by_item[vnum][0]` (the oldest). Stock `get_obj_type` returns the newest (create_object prepends to object_list).
6. `game_utils.number_fuzzy` is a uniform `randint(n-1, n+1)`. Stock: `number_bits(2)` gives 0 → n-1, 3 → n+1, otherwise n; then `UMAX(1, n)`.

**Stock reference.** `handler.c: equip_char, unequip_char, extract_char, extract_obj, obj_to_char, obj_from_char`; `act_comm.c: nuke_pets`; `act_wiz.c: do_mstat`; `db.c: get_obj_type` (handler.c), `number_fuzzy`.

**Fix.** Pick one consistent inventory model for worn items, matching stock's single carrying list. A worn item is in `inventory` exactly once and is marked worn; unequip only clears the worn mark. Fix every reader and writer (equip, unequip, remove, wear, wield, hold, extract, save/load of equipped items, `inventory`/`equipment` displays, `get_eq`). Old pfiles that saved a duplicate must load without duplicates. Then fix items 2–6.

**Tests** (`tests/gameplay/test_equipment_integrity.py`):
- A PC wears 3 items; `pc.extract(True)` raises nothing, and all items are gone from `instance.items`.
- `quit` for a geared PC succeeds (PLAYER_DIR redirected to tmp_path) and saves the gear.
- `remove` leaves exactly one inventory entry.
- wear → remove → wear cycles leave no duplicates.
- A quitting player with a pet: the pet is extracted.
- Extracting a container with no environment extracts its contents.
- mstat shows the live count.
- p_reset targets the newest container instance.
- number_fuzzy's distribution follows stock's (pin getrandbits).

---

### Task 21: Combat/equipment follow-ups (found during Task 20)

Fix each against stock, with a test each (`tests/gameplay/test_combat_equipment.py`):
1. `fight.py` disarm (~1524): the weapon ends up both in the room and in the victim's inventory, and the NODROP condition is inverted. Stock fight.c disarm: unequip; if NODROP or INVENTORY, `obj_to_char(victim)`, otherwise `obj_to_room` (and an NPC may re-get it later). This is an item-duplication exploit. Test: after a disarm the weapon exists exactly once.
2. `Items.apply_ac` loops over the `equipped_to` string one character at a time, and uses the key "about" where the slot is "about_body". So the stock 3x body and 2x head/legs/about AC multipliers never apply, and it raises on unequipped armor. Match stock handler.c apply_ac. Test: armor worn on the body applies 3x its AC value to the wearer.
3. `do_mstat` "Killed:" shows the per-instance `victim.killed`; fight.py increments `npc_templates[vnum].killed`. Show the template value, as stock does.
4. `make_corpse` unequips with `forced=True` and sends "You can't remove $p." to a dying player wearing no-remove items. It also treats `item.flags.float` as worn-floating. Match stock fight.c make_corpse: a silent move into the corpse; floating means `wear_loc == WEAR_FLOAT`.
5. `do_clone`: `new_obj.put(clone)` has its arguments reversed, and cloned gear is not re-equipped. Match stock act_wiz.c do_clone / recursive_clone.
7. `do_steal.py` (~138) calls `item.get()` with no argument, which raises TypeError on every successful item steal. Stock calls obj_from_char(obj) then obj_to_char(obj, ch). Test: a successful item steal (roll pinned) moves the item to the thief.
8. `spell_heat_metal.py` (~39) adds None (an empty equipment slot) to its item list, so `instance.items[None]` raises KeyError unless every slot is filled. Match stock spell_heat_metal (iterate carried objects).
6. `Pc.load` loads every item twice (once in `Pc.__init__` and again in `load`), logging "already loaded" per item per login. Load once.

---

### Task 22: Smoke test must not write into the repo

`tests/gameplay/test_smoke_all_commands.py` runs every command for `Smoke<idx>` PCs without redirecting `settings.PLAYER_DIR`, so it writes `src/data/players/s/Smoke*`. The `bug` / `typo` commands also append to the real `bug.txt` / `typo.txt`. Fix: in the smoke test (or a shared gameplay fixture), redirect PLAYER_DIR and the bug/typo/idea file paths (find their settings) to tmp_path. Test: running the smoke test leaves `git status` for src/data/players, bug.txt and typo.txt unchanged (assert the files' mtimes or contents before and after inside the test, or assert the redirected paths were used).

---

### Task 23: Loop and attribute robustness (found during Tasks 20–21)

1. Loops over a snapshot of a room's people that resolve `instance.characters[id]` can now meet a character extracted earlier in the same loop (pets are extracted with their owner; Task 20). Known sites: `fight.check_assist` (~52-53), area-damage loops such as `do_brandish` (~43), the `do_purge` room branch (~20-21), plus any similar `for x_id in room.people[:]` loop that can kill or extract (spells: earthquake, area breaths, holy word, demonfire, and others; grep the pattern). Fix: resolve with `.get` and skip a missing id. Stock frees and skips. Test: an NPC assister kills a PC whose pet comes later in the room snapshot, and check_assist raises nothing (`discord.drain() == []` through violence_update).
2. `living.py` (~1024) tests `item.equipped_to` with a substring check where a membership/equality check is meant. Fix it to match the Task 20 equipment model.
3. `.contents` doesn't exist on Living/Pc/Npc, but `spell_remove_curse.py` (~55, the character-target branch) and `save.py` (~83, legacy) read it. Stock remove curse on a character iterates `victim->carrying` for NODROP/NOREMOVE items and uncurses one. Fix remove curse to iterate the victim's inventory (and worn items) as stock does; fix or delete the dead save.py reference. Test: `cast 'remove curse' <player>` uncurses a cursed item the player carries.
