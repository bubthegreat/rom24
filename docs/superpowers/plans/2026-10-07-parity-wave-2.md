# Stock ROM Parity — Wave 2 (bug fixes) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Fix the remaining stock-ROM divergences carried over from Wave 1 (see `2026-10-07-parity-wave-2-backlog.md`). Each fix is pinned by a regression test.

**Architecture:** Bug fixes only. Each task fixes one root cause where the port diverges from stock C, adds a behavior test (through `pc.interpret(...)` where a command is involved), and is reviewed against the stock function. New systems (pet saving, notes/boards, bans, jukebox) are NOT in this plan; they get their own owner-approved designs.

**Tech Stack:** Python 3.12, pytest, uv. Harness: `tests/gameplay/helpers.py`. Fixtures: `booted_world`, `discord`, plus autouse redirects of PLAYER_DIR / bug / typo / INSTANCE_NUM_FILE to tmp.

**Spec:** stock ROM 2.4b6 behavior; the source is at `.superpowers/ref/rom24b6/src/` (read-only, git-ignored). The owner pre-approved parity bug fixes (TDD + stock match + reviewer).

## Global Constraints

- Stock C is the authority. Read the cited C function completely before changing the port. Match its behavior, and keep the code idiomatic Python that reads like the surrounding port.
- Every fix gets a regression test written first (RED for the expected reason, then GREEN), in `tests/gameplay/test_<area>.py`.
- Tests driving guarded tick/command code assert `discord.drain() == []`. (`run(pc, ...)` calls `pc.interpret` unguarded, so a crash there fails the test directly.)
- Fix only the task's root cause. List other bugs under "Other bugs found" in the report.
- Established port conventions, which must be kept:
  - Affect types are spell-name strings.
  - `master` / `leader` / `pet` / `on` are instance ids, cleared on pfile load.
  - A worn item is in `inventory` exactly once, and is worn when a slot in `ch.equipped` holds its id.
  - `interp.find_command` resolves commands in stock order.
  - `game_utils.c_div` does C-style truncating division.
  - `db.npc_count` / `db.item_count` give live counts.
- No new dependencies. Never start the server. Never touch the network.
- Git: stage only your files. Never `git add -A` / `.`. Never `git stash`, `checkout` or `reset` in any form. Never push. The subject line goes on its own line; trailers go as separate `-m` arguments.
- The working tree has the owner's unrelated dirty files (bug.txt, typo.txt, mem.dmp, .coverage, src/data/players/s/Smoke164/...). Never commit them.
- Commands: focused `uv run pytest <file> -q --no-cov -p no:cacheprovider`; full suite once before committing `uv run pytest tests src/areas -q --no-cov -p no:cacheprovider`; `uv run ty check src` must exit 0.

## Review Focus

1. Argument handling: commands typed with mixed case, quoted multi-word names, or extra spaces behave as in stock.
2. Old pfiles and live world state must not crash after the fix (missing ids, missing files, old field values).
3. Player versus NPC branches: stock often differs by IS_NPC (for example two-handed weapon plus shield).
4. Integer arithmetic matches C (truncation toward zero, UMAX/UMIN clamps).
5. Tick paths: test them directly, with monkeypatched randomness and time, and restore globals.

---

### Task 1: Argument case (`read_word` lowercases the whole remainder)

**Bug.** `game_utils.read_word` lowercases the entire input string before splitting, so the returned *remainder* is lowercased too. Stock `one_argument` lowercases only the extracted word and returns the rest of the argument untouched. So in the port, `say Hello There` says "hello there", and `tell bob Hi`, `emote Waves`, `title the Great`, `description ...`, `note ...`, and similar commands lose their case.

**Stock reference.** `interp.c: one_argument` (and `interpret`, which uses `one_argument` for the command word and passes the raw remainder), plus `act_comm.c: do_say, do_tell, do_emote, do_yell, do_shout`, `act_info.c: do_title, do_description`.

**Fix.** Make read_word lowercase only the word it returns (keep a quoted word's case rule the same as stock's: LOWER on every copied character). Return the remainder unchanged. Then audit every read_word caller for code that compared the *remainder* against lowercase literals and relied on the old lowercasing. Fix each one to lowercase what it compares (stock uses case-insensitive `str_cmp` / `str_prefix` / `is_name`). Check `Pc.interpret` and `Npc.interpret` command parsing, alias substitution, and the nanny name/password prompts. A password must keep its case. Check what stock's nanny does with the password line (it reads the raw argument).

**Tests** (`tests/gameplay/test_argument_case.py`):
- `say Hello There` gives "You say 'Hello There'".
- `tell <pc> Hi Bob` keeps the case.
- `emote Waves Happily` keeps the case.
- `title The Great` keeps the case.
- `get SWORD` still finds "sword" (case-insensitive matching).
- `cast 'Magic Missile' <target>` still resolves the spell.
- A command typed as `LOOK` still resolves to look.
- An alias whose expansion has mixed case keeps it.

---

### Task 2: `spec_nasty` target and `obj_cast_spell` killer flag

**Bug.**
1. `special.py` (~185) `spec_nasty`: the `do_murder` branch is unconditional instead of nested in the victim match, so the mob attacks the wrong room occupant.
2. `handler_magic.obj_cast_spell`: the killer-flag loop never resolves its loop variable (it compares a Living to an int, which is always False), so the stock behavior of flagging the user of an offensive item on a PC is dead.

**Stock reference.** `special.c: spec_nasty`; `magic.c: obj_cast_spell` (the `TAR_CHAR_OFFENSIVE` / `TAR_OBJ_CHAR_OFF` part that loops `vch` and calls `multi_hit` on an NPC that isn't fighting); compare with the port's do_cast loop, which works.

**Tests** (`tests/gameplay/test_specials_wave2.py`):
- spec_nasty attacks only the matched victim (a high-level PC stays untouched while another PC is the target), with randomness pinned.
- Zapping a wand of an offensive spell at an NPC makes the NPC attack back (stock `multi_hit`).

---

### Task 3: `acid_effect` (and sibling effects) parity

**Bug.** `effects.py` acid_effect:
1. A non-container item that fails the roll is never destroyed, because `extract()` sits inside `if item.inventory:`. Stock always calls `extract_obj` after dumping the contents.
2. The armor-etch branch sets each AC slot to a list, which corrupts the wearer's armor until the next login `reset()`. It also returns only when the armor is worn, while stock always returns after etching.

Audit `cold_effect`, `fire_effect`, `poison_effect` and `shock_effect` for the same two patterns, and fix any that match.

**Stock reference.** `effects.c: acid_effect, cold_effect, fire_effect, poison_effect, shock_effect`.

**Tests** (`tests/gameplay/test_effects.py`):
- A scroll on the floor destroyed by acid (pin the roll) is gone from `instance.items`.
- Worn armor etched by acid lowers its AC by stock's amount, and the wearer's `armor` stays a list of four ints.
- A container destroyed by fire spills its contents as in stock.

---

### Task 4: Two-handed weapons and shields

**Bug.** The port models a two-handed weapon as occupying both `main_hand` and `off_hand`. Stock has `WEAR_WIELD` plus `WEAR_SHIELD`. A two-handed weapon blocks a shield only for PCs below SIZE_LARGE (stock `wear_obj`). NPCs can wear both. Consequences:
- 10 E resets put a shield on a mob with a two-handed weapon; the shield stays in inventory (logged at warning).
- `Living.reset()` sees the weapon in both slots and applies its affects twice at login.
- `do_clone` copies only the first slot.

**Stock reference.** `act_obj.c: wear_obj` (two-hands checks for PC size and an existing shield); `handler.c: equip_char, get_eq_char, reset_char`; `act_wiz.c: recursive_clone`.

**Fix.** Make a two-handed weapon occupy only the wield slot in the port's model. Enforce stock's restriction only where stock does: a PC below SIZE_LARGE can't wield a two-hander while wearing a shield, nor wear a shield while wielding one. Then:
- E resets can equip the shield;
- `reset()` counts the weapon once;
- clone copies it once.

Grep every reader of `off_hand` that assumes a two-hander lives there (dual-wield doesn't exist in stock; check `get_eq("off_hand")` uses for shield logic, parry, shield block). Old pfiles that have a two-hander in both slots must load cleanly (clear the duplicate slot on load).

**Tests** (`tests/gameplay/test_two_handed.py`):
- An NPC E reset with a two-hander plus a shield wears both.
- A medium-size PC wielding a two-hander can't wear a shield (stock message), and the reverse.
- A large-size PC can.
- Login `reset()` applies the weapon's affects once.
- Clone of a mob with a two-hander gives a clone with one wielded copy.
- An old pfile with the weapon id in both slots loads with only the wield slot set.

---

### Task 5: `flag` command completeness

**Bug.** `do_flags.py`:
- the `=` branch reads `old_flag.bit` off a dict key (AttributeError);
- the `resist` / `immunity` (and other) field matching uses `arg3.startswith("resist")`, but stock uses `str_prefix(arg3, "resist")` (the typed word is a prefix of the field name), so the abbreviations `res` / `imm` fail.

**Stock reference.** `flags.c: do_flag`.

**Tests** (`tests/gameplay/test_flag_command.py`):
- `flag char <pc> plr = holylight` sets exactly that flag set.
- `flag mob <mob> res + fire` (the abbreviated field) works.
- `flag mob <mob> imm - poison` works.

---

### Task 6: Age and death affects

**Bug.**
1. `state_checks.GET_AGE` / `Pc.age` use `time.time()`. Stock: `17 + (ch->played + (int)(current_time - ch->logon)) / 72000`.
2. `fight.raw_kill` uses `set_bit` for the race affects where stock assigns them (`victim->affected_by = race_table[victim->race].aff`), so affects that should be cleared at death stay.

**Stock reference.** `merc.h: GET_AGE`; `fight.c: raw_kill`.

**Tests:**
- With pinned played/logon/current_time, the age is stock's value.
- After a PC death, `affected_by` equals the race's base affects exactly (an extra non-race bit set before death is gone).

---

### Task 7: Load robustness for stale ids

**Bug.**
- `Living.extract` indexes `instance.global_instances[item_id]` with no guard for a stale id.
- A worn-slot id with no item file makes `Items.load` raise at login.

**Fix.** Skip ids that are missing (log a warning) in extract. At load, drop slot ids whose item can't be loaded (log a warning), so the player still logs in.

**Tests:**
- A PC whose inventory holds a stale id extracts cleanly.
- A pfile with a slot id and no item file loads; the slot is empty, and a warning is logged.

---

### Task 8: Port-wide C-division audit

**Bug.** Python `//` floors, while C `/` truncates toward zero. Wave 1 fixed xp_compute with `game_utils.c_div`. Other divisions with possibly-negative operands still differ from stock: alignment, AC, saves, damage modifiers, hitroll/damroll formulas, and stat bonuses.

**Fix.** Grep `//` in `src/rom24` and `src/packs`. For each division whose dividend or divisor can be negative in stock semantics, switch to `c_div`. Leave provably non-negative ones alone. In the report, list every site, with the decision and a one-line reason.

**Tests:** for 3–5 representative fixed sites (for example AC display, alignment shift, negative hitroll/damroll math in `one_hit`), with negative inputs, the port matches the C-truncated value.

---

### Task 9: Help system parity

**Bug.**
- `do_help` uses substring matching and prints every hit. Stock matches with `is_name` on the keyword list, and shows each matching help with a separator.
- There is no `page_to_char`, so long output isn't paged and the `scroll` setting does nothing.

**Stock reference.** `act_info.c: do_help`; `comm.c: page_to_char, show_string` (the `showstr_head` / `showstr_point` paging, with `[Hit Return to continue]` and any input continuing or aborting); `act_info.c: do_scroll`.

**Fix.** Port is_name-based help matching and stock paging:
- the descriptor buffers paged text;
- the next input line continues or quits paging, as stock show_string does;
- `scroll N` sets the lines per page (0 means no paging).

Use page_to_char where stock does (help, and long lists such as `who`, `areas`, `commands` and `socials` where stock pages).

**Tests** (`tests/gameplay/test_help_paging.py`):
- `help mud` (or a known keyword) shows only is_name matches.
- With `scroll 10`, a 30-line help shows 10 lines plus the continue prompt.
- Sending a blank line shows the next page.
- Sending `q` (stock: any non-empty input) aborts.
- `scroll 0` shows everything at once.

---

### Task 10: Coverage gaps from Wave 1

Add the regression tests Wave 1 left untested, with code changes only if a test exposes a bug:
- weather excludes a sleeping outdoor player;
- the `affects` `paf_last` suppression of same-type affects (level ≥ 20 shows 22 spaces; below 20, skipped);
- a non-stock (pack-only) command resolves by full name and by an abbreviation that doesn't collide;
- the five untested `.get`-skip loop sites (holy word, chain lightning, fire/frost/gas breath) survive a mid-loop extraction;
- a dragon breath item-burn outcome;
- load repair of a None `act`/`comm` uses living.py's defaults (PLR_NOSUMMON; COMM_COMBINE | COMM_PROMPT).

Fix the last item (the defaults) in code as well.

---

## New systems (owner-approved designs, `docs/superpowers/specs/2026-10-07-wave2-new-systems-design.md`)

Each of Tasks 11–14 implements one design section EXACTLY as approved (including the owner decisions at the top of the spec), with that section's test plan. The shared groundwork in the spec applies to all of them: SYSTEM_DIR resolved at call time, atomic writes, boot-time loads in stock order, and conftest redirects/resets for SYSTEM_DIR plus module state. Whichever of these tasks runs first adds the SYSTEM_DIR conftest redirect.

### Task 11: Pet persistence (spec §1)
### Task 12: Notes and boards (spec §2). Depends on Task 1.
### Task 13: Ban system (spec §3). Depends on Task 15.
### Task 14: Jukebox and music (spec §4), with `play loud` immortal-only.

---

### Task 15: Reconnect crash and disconnect output flush

**Bug.**
1. `comm.check_reconnect` logs `d.host`, but no descriptor has `host`. So a link-dead player reconnecting raises AttributeError, and reconnect is broken.
2. The miniboa deactivate path drops pending output. So messages sent right before a disconnect, such as "You have been denied access.", never reach the client.

**Stock reference.** `comm.c: init_descriptor` (host), `check_reconnect`, `close_socket` (stock flushes `outbuf` with `write_to_descriptor` before closing).

**Fix.** Set `d.host = d.address` in `init_descriptor` (the ban design relies on it). Flush pending output on close/deactivate, as stock does. Check every closing path: quit, deny, wizlock, newlock, password failure, ban.

**Tests:**
- A link-dead PC reconnects (drive con_get_old_password / check_reconnect with a fake descriptor) without raising, and receives "Reconnecting.".
- A denied character's descriptor receives the deny message before it closes (the fake socket records the sent bytes).

---

### Task 16: Command-argument bugs (found during Task 1)

Fix each against stock, with a test each (`tests/gameplay/test_command_args.py`):
1. The title gets two leading spaces (`game_utils.set_title` adds one, and the `Pc.title` setter adds another). Stock stores one.
2. `do_alias` stores only the second word, not the whole remainder (stock). Listing aliases calls `ch.alias.iteritems()` (Python 2), which crashes.
3. `substitute_alias` checks `"alias".startswith(argument)` (reversed). Stock is `!str_prefix("alias", argument)`, and stock checks "una", not "unalias".
4. `do_cast` sets `handler_magic.target_name` to one word. Stock uses the whole remainder. `spell_ventriloquate` reads `ctx.target_type` (an int) instead of the target text.
5. `do_ofind` with a numeric argument indexes `instances_by_item[arg][argument]`, which is broken.
6. `do_outfit` with no argument picks the last weapon. Stock picks the weapon skill the character knows best.
7. `do_mwhere` uses a substring test. Stock uses `is_name`.

---

### Task 17: Wear/wield and shield-block follow-ups (found during Task 4)

Fix each against stock, with a test each (`tests/gameplay/test_wear.py`):
1. `fight.py` (~956) `check_shield_block` checks the attacker's shield instead of the victim's. Stock fight.c check_shield_block uses `get_eq_char(victim, WEAR_SHIELD)`.
2. `do_wear` / `do_wield` have no level check. Stock wear_obj: `if (ch->level < obj->level) { "You must be level %d to use this object." ; act "$n tries to use $p, but is too inexperienced." }`.
3. When `wear` / `wield` replaces a worn item, refusal messages are never shown (both branches pass verbose=False). `wear all` refusals are also silent. Match stock wear_obj and do_wear (fReplace / "wear all" semantics: stock's wear all passes fReplace FALSE and stays silent where stock is silent; check exactly).
4. The weight message ("It is too heavy for you to wield.") text differs from stock. Match it.
5. (found in Task 4 review) `fight.check_parry` (~929-934): `if IS_AWAKE(victim): return False` is inverted (stock: `if (!IS_AWAKE(victim)) return FALSE;`), so an awake defender NEVER parries, and it checks the attacker's weapon (stock: `get_eq_char(victim, WEAR_WIELD)`). Audit `check_dodge` and `check_shield_block` against stock fight.c line by line in the same pass.
6. `Living.can_equip` zaps (anti-alignment) before the wear_obj checks. Stock zaps inside equip_char, after every check passes, so a refused wear never zaps.
7. `handler_ch.py` (~392) prints "$N is using:" every time. Stock prints a blank line and the header only when at least one worn item is visible.
8. Tests: removing a two-hander while a large PC also wears a shield keeps the shield worn with its AC and affects counted once; update the stale docstring in tests/gameplay/test_loop_robustness.py (~266-279), which still describes the old two-hand check.

---

### Task 18: `act()` per-recipient formatting (found during Task 14)

**Bug.** `handler_game.act()` reassigns its own `format` parameter inside the per-recipient loop. In multi-recipient TO_ROOM / TO_NOTVICT / TO_ALL messages, every recipient after the first gets the first recipient's substituted text ($n / $N / $p / $e / $m / $s, which depend on whether each viewer can see the actor or object). Players see "someone" / "something" or the wrong names in room messages whenever the first viewer can't see the actor.

**Stock reference.** `comm.c: act_new` (it builds `buf` per recipient from the untouched `format`, substituting per viewer with PERS / can_see_obj).

**Fix.** Build each recipient's text from the original format string. Keep every existing act() behavior otherwise (POS filtering, TO_* targeting, capitalization of the first letter, the trailing newline).

**Tests** (`tests/gameplay/test_act.py`): a room with an invisible actor, one viewer who can see invisible and one who can't; `act("$n smiles.", actor, None, None, TO_ROOM)`; the seeing viewer gets the actor's name, the other gets "Someone smiles.", regardless of recipient order. Do the same for `$p` with an invisible object.

---

### Task 19: Stock table completeness audit (found during Task 16)

**Why.** Task 16 found that `ventriloquate` is a stock spell (const.c: levels {1, 53, 2, 53}, ratings {1, 1, 2, 2}, TAR_IGNORE, POS_STANDING, SLOT(41), min_mana 5, beats 12, msg_off "!Ventriloquate!") that the port has implemented but never registered. It is missing from `skill_table.json` and has no `@api.spell`, so `cast ventriloquate` cannot work. Other stock entries may be missing the same way.

**Audit** (stock reference: `.superpowers/ref/rom24b6/src`):
1. `const.c` skill_table: every stock skill and spell exists in the port with the same levels, ratings, target, minimum position, slot, min_mana, beats, damage noun and messages, and with its spell function registered. Also check the group_table (`const.c`) entries.
2. `interp.c` cmd_table: every stock command exists, with the same position, level, log and show values.
3. `special.c` spec_table: every stock spec_fun exists and is registered under its stock name.

**Fix.** For a missing **registration** of an existing implementation (like ventriloquate), or a wrong table value, fix it with a test: `cast ventriloquate` works end to end for a mage at a level that has it. For a stock entry with **no implementation** at all, do not implement it here. List it in a new `docs/superpowers/plans/2026-10-07-parity-wave-3-backlog.md` with its stock file:function and a size estimate.

**Report.** One table per audited source, listing every divergence and its decision.

---

### Task 20: Character-creation flow parity (found during Task 9)

**Bugs.**
1. **Half-created characters get saved.** A new character is registered (and has a descriptor) as soon as its name is entered. Autosave and char_update therefore save a half-created level-0 character. If the player then abandons creation, the name stays taken by a level-0 pfile. Stock adds the character to `char_list` only in CON_READ_MOTD (comm.c ~2074). Before that, nothing walks over the character or saves it.
2. **Characters being created share their picks.** `nanny.ch_selections` is one module-level dict, so two connections creating characters at the same time share race, class and weapon choices. Stock keeps all creation state on the character/pcdata.
3. **The legacy-format pfile login path fails.** `ch_dummy.stub` is missing on that path. Either fix it, or prove the path is unreachable and say so in the report. Do not delete loaders.

**Fix.** Match stock. A character in nanny states other than playing must not be walked by char_update, autosave, autoquit, weather, or any other update loop, and must not be saved by them. Choose the smallest of these two:
- register the character at CON_READ_MOTD, as stock does; or
- keep the registration and gate every update and save loop on `desc.is_connected(con_playing)`.

Explain the choice in the report. Creation state lives per character or per descriptor.

**Tests** (all through the real nanny path): an autosave tick during creation writes no pfile, and abandoning creation leaves no pfile and no registered Pc. Two concurrent creations keep separate picks. A character that finishes creation is saved normally, with its chosen race and class.

---

### Task 21: Unique player ids (P0, found during the Task 20 review)

**Bug (severe, live, pre-existing).** No Pc ever gets a unique `id`. `Living.id = 0` (living.py:216). The modern `Pc.load` path never assigns one, and existing pfiles store `id: 0`.

`do_quit` has stock's "toast evil cheating bastards" loop (src/packs/core/commands/do_quit.py:33-44). It extracts and disconnects EVERY descriptor whose `CH(d).id == ch.id`. So when any one player quits (or autoquits), every other connected player is extracted and disconnected WITHOUT a save. That includes connections still in character creation.

Also, a connection at the password prompt holds a `nanny.CharDummy`, which has no `id`. That makes the loop raise AttributeError.

**Stock.**
- save.c load_char_obj sets `ch->id = get_pc_id()` (save.c:554). Then fread_char overwrites it from the pfile's `Id` key (save.c:985), so a saved character keeps its id.
- get_pc_id (db.c or handler.c; grep for it) returns a value that increases strictly, based on current_time.
- do_quit (act_comm.c ~1424-1440) only toasts characters that really share the quitter's id. That means a duplicate of the same character, never other players.

**Fix.**
- Port get_pc_id exactly.
- Assign it to every Pc at load and creation, as stock does.
- Persist it in the pfile.
- When a pfile loads with `id` 0 or missing, which is every existing pfile, assign a fresh get_pc_id(). This must be idempotent: once saved, the id stays.
- In the do_quit loop, skip descriptors whose character has no `id` (CharDummy), or match stock's exact structure if stock avoids the case.
- Grep every other `.id ==` comparison on characters (for example group, follower and mob-prog code) and confirm none relies on PCs sharing id 0.

**Tests**, all on real paths:
- Two playing PCs, plus one connection in creation and one at the password prompt. PC 1 quits. PC 2 stays connected and registered, the creating and password-prompt connections are untouched, and discord is empty.
- Autoquit (timer) of one PC does not touch the others.
- A duplicate of the SAME character (same id) is still toasted, as in stock.
- Ids are unique across two new characters created in the same second.
- An id survives save and load.
- An existing id-0 pfile gets a nonzero id on load, and keeps it after it is saved again.

---

### Task 22: Authenticator login lockout (P1, found during the Task 20 fix round)

**Bug.** `auth.TwoFactorAuth.time_code` (src/rom24/auth.py ~96) runs `moment // 30` on a float, which leaves a float. Then it calls `struct.pack(">q", moment)`, which raises `struct.error` every time. Result: every login with the authenticator turned on fails, the error goes to Discord, and the player is locked out.

This is a port feature with no stock equivalent. The correct behavior is RFC 6238 TOTP: 30-second steps, an 8-byte big-endian integer counter, HMAC-SHA1, dynamic truncation, and 6 digits.

**Fix.** Turn the counter into an int (`int(moment // 30)`). Check that the rest of time_code and verify match RFC 6238, including any accepted window of nearby time steps.

**Tests:**
- The RFC 6238 Appendix B SHA1 test vectors. Use the secret `12345678901234567890`. For each time, check the last 6 digits: 59 → 287082, 1111111109 → 081804, 1111111111 → 050471, 1234567890 → 005924, 2000000000 → 279052.
- A real login through the nanny with the authenticator turned on. The `con_get_timecode` step accepts the right code and refuses a wrong one. Do NOT pin `verify`, and assert discord is empty.
- Remove the `verify` pins that Task 20's tests use to dodge this bug.
