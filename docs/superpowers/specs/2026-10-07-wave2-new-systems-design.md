# Wave 2 New Systems — Design (APPROVED 2026-10-07)

**Owner decisions (2026-10-07):** all four designs approved with the recommended answers, except one change:
- Pet persistence: the block lives in `player.json` under `"pet_save"`. A pet in another room at save time is lost (stock). An unknown vnum loads a fido (stock). Regen checks the owner's poison/plague (the stock quirk).
- Notes: stored at `SYSTEM_DIR/notes/*.json`. Keep stock expiry (14 days / 28 days / never), applied at boot. Omit `note forward` (left to the KBK pack). PERSIST a recipient-only `note remove` (a fix over stock).
- Bans: match on IP only (`d.host = d.address`). FIX stock's check_ban bugs (an exact ban with no `*` matches exactly, and `*x*` is a substring test the right way round). This is a documented divergence. `PLR_PERMIT` is stored in `login.json` as `is_permit`.
- Music: keep `src/area/music.txt` and MAX_SONGS 20. **`play loud` is GATED to immortals** (owner chose "gate it"; the controller ruled immortal-only, LEVEL_IMMORTAL. A mortal gets "Only immortals can play music to the whole realm."). This is a documented divergence from stock.

The full design text follows, as drafted.


Scope: four stock ROM 2.4b6 systems that the Python port lacks. Each design
targets stock behavior. KBK features (SQLite notes, `note forward`, and so on)
are out of scope; KBK can add them later as a pack.

Shared groundwork (used by designs 2, 3 and 4):

- Persistent data goes under `settings.SYSTEM_DIR`. That directory is already
  env-overridable (`PYROM_SYSTEM_DIR`) for container storage. Each module builds
  its path at call time (as `lifecycle.marker_path()` does), so a test
  monkeypatch of `SYSTEM_DIR` takes effect.
- Every write is atomic: write a temp file, then `os.replace` it over the real
  file. A crash mid-write cannot leave a half-written board or ban list.
- `db.boot_db()` gains three calls after the areas load, in stock order
  (`db.c` boot_db): `notes.load_notes()`, `ban.load_bans()`, `music.load_songs()`.
- Test fixtures: the repo-root `_no_repo_writes` fixture today redirects
  `PLAYER_DIR`, `BUG_FILE`, `TYPO_FILE` and `INSTANCE_NUM_FILE` only. It must
  also redirect `SYSTEM_DIR`. `booted_world` must redirect `SYSTEM_DIR` before
  `boot_db()`, so the boot load never reads the owner's real boards or bans. A
  new autouse fixture resets the module-level state (note boards, ban list,
  global song queue) between tests.
- `interp.COMMAND_ORDER` already lists every new command name (`note`, `idea`,
  `penalty`, `news`, `changes`, `unread`, `ban`, `permban`, `allow`, `play`).
  So abbreviations resolve in stock order with no change there.

---

## 1. Pet persistence (stock `fwrite_pet` / `fread_pet`)

**Size: M.** The code is small. The save/load path is delicate.

### What stock does

`save_char_obj` writes a `#PET` block after the objects. It writes the block only
when `ch->pet` exists **and** stands in the owner's room. Otherwise the pet is
not saved, and it is gone at the next login. The block holds the mob vnum, the
name, a logoff time (`LogO`), and stat fields. Some fields are written only when
they differ from the mob template: `ShD`, `LnD`, `Desc`, `Race`, `Levl`, `Act`,
`AfBy`, `Alig`, `Hit`, `Dam`. Others are written only when nonzero: `Gold`,
`Silv`, `Exp`, `Comm`, `Save`. These are always written: `Sex`, `HMV`
(hit/mana/move and their maximums), `Pos`, `ACs`, `Attr` (perm stats), `AMod`
(mod stats), and one `Affc` line per affect. `Pos` is always standing, because
of a stock `=`/`==` typo.

`fread_pet` builds the mob from its vnum. If the vnum is missing, it builds
`MOB_VNUM_FIDO` (3062). It then overlays the saved fields and links each affect
directly. It does not re-apply the affect modifiers, because the saved stats
already include them. It sets `pet->master = pet->leader = ch` and `ch->pet = pet`.
No "now follows you" message is shown. It restores hit, mana and move by
`percent = (now - LogO) * 25 / 7200`, capped at 100. It skips this regen when
the **owner** (not the pet) is poisoned or plagued. Charm survives because
`AFF_CHARM` (set at purchase) is part of the saved `AfBy` bits, and `ACT_PET` is
part of `Act`. Later, nanny's `CON_READ_MOTD` puts the pet in the owner's room
and shows "$n has entered the game."

### Port design

- New module `src/rom24/pet_persist.py` with two functions:
  - `pet_block(ch)` returns a dict, or None when there is no pet or the pet is in
    another room. It mirrors stock's delta rule against `instance.npc_templates[vnum]`.
    `act`, `affected_by` and `comm` are stored as `bit.Bit` objects. Affects are
    stored as `AFFECT_DATA` objects whose `type` is the spell-name string. Both
    types already round-trip through `instance.to_json` and `instance.from_json`.
    An affect whose type is not a known skill is skipped (stock does the same).
  - `restore_pet(ch)` turns `ch._pet_save` into a live `Npc` through
    `object_creator.create_mobile`. It overlays the fields, appends the affects
    without calling `affect_modify`, sets master, leader and `ch.pet` to
    instance ids, applies the regen, and then clears `ch._pet_save`.
- **Where the block lives:** a `"pet_save"` key in `player.json`. `Pc.to_json`
  adds it, so it is written in the same atomic file as the character, as in stock.
  `Pc.__init__(**kwargs)` pops `pet_save` into `self._pet_save` **before** the
  setattr loop. `to_json` skips `_pet_save` when it copies `__dict__`. The
  existing stale-id rule stays as it is: `self.pet = None` on load. No saved id
  is ever trusted.
- **When the pet is rebuilt:** in `nanny.con_read_motd`, just before the existing
  `if ch.pet:` placement block. It is not rebuilt in `Pc.load`. If the player gives
  a wrong password or disconnects before the MOTD, no orphan pet is created.
  (Stock leaks the pet mob in that case.) A link-dead reconnect skips the MOTD,
  so the live pet is never duplicated.
- **nuke_pets:** `do_quit` already saves (with force) before
  `extract(True)` → `nuke_pets`. So the block is written while the pet stands in
  the room, and then the pet fades away. On death, `extract(False)` runs
  `nuke_pets` first, so later saves write no block, and the pet is gone (stock).
  If the pet dies, `die_follower` clears `ch.pet`, with the same result.

### Files

- Create `src/rom24/pet_persist.py`.
- Modify `src/rom24/handler_pc.py` (`__init__` pop, `to_json` add and skip).
- Modify `src/rom24/nanny.py` (`con_read_motd` calls `restore_pet`).
- Modify `src/rom24/merc.py` (add `MOB_VNUM_FIDO = 3062`).
- Create `tests/gameplay/test_pet_persistence.py`.
- Edit `tests/gameplay/test_pet_shop.py`: change its docstring, which says pet
  persistence is not yet ported.

### Test plan

1. Buy a pet, save, quit, and log back in through `con_read_motd`. The pet is in
   the owner's room. It keeps its custom name and neck tag. `AFF_CHARM` and
   `ACT_PET` are set. `pet.master`, `pet.leader` and `ch.pet` hold the new
   instance ids.
2. The pet is in a different room at save time. After reload, `ch.pet is None`.
3. The owner dies (`nuke_pets`) and then saves. After reload there is no pet.
4. Regen: a block with `LogO` two hours old and the pet at half hp loads with
   25% of the missing hp restored. With the owner poisoned, nothing is restored.
5. A block with an unknown vnum loads a fido and logs a bug. The login does not
   crash.
6. Quit with a pet does not leave a pet in `instance.characters`, and the saved
   block survives in `player.json`.

### Open questions

- **Block location.** Put it in `player.json` (recommended: one atomic file, like
  stock), or in a separate `pet.json` next to `inventory/`?
- Keep stock's rule that a pet in another room at save time is lost?
- Keep the stock quirk that regen checks the owner's poison/plague, not the pet's?
- Unknown vnum: give a fido (stock), or drop the pet with a warning?

---

## 2. Notes and boards (stock `note.c`)

**Size: L.**

### What stock does

There are five spools (boards): `note` (expires after 14 days), `idea` (28 days),
`penalty`, `news` and `changes` (these three never expire). Expired notes are
dropped only when the boards load at boot. Each note has a sender, a date string
(`ctime`), a `date_stamp` (epoch seconds), a `to_list`, a subject and a text. A
note is visible to a player ("is_note_to") when one of these holds:

- the player is the sender;
- `to_list` names `all`;
- the player is immortal and `to_list` names `immortal`;
- `to_list` names the player's clan;
- `to_list` names the player.

Each PC keeps one last-read stamp per board. A note counts as unread when its
stamp is newer than that last-read stamp, the reader is not the sender, and the
note is addressed to the reader.

Subcommands (shared by all five commands):

- `read [next|N|all]` (an empty argument means "read next"). Reading moves the
  last-read stamp forward.
- `list` marks unread notes with `N`.
- `remove N`. A recipient who is not the sender only strips their own name from
  `to_list`. Otherwise the whole note is deleted.
- `delete N` needs trust of at least MAX_LEVEL-1.
- `catchup` sets the board's last-read stamp to now.
- `+ text` appends a line. The text limit is 4096 characters.
- `-` removes the last line, with no reply.
- `subject`, `to`, `clear`, `show`.
- `post` (or `send`) needs both a recipient and a subject.

Below `catchup`, writing `news` needs ANGEL trust (L7). Writing `changes` needs
CREATOR trust (L1). The `penalty` command is L7. In `unread`, penalties are
counted only for ANGEL and above. Only one note can be in progress per character
(`ch->pnote`), and it carries its type. `CON_READ_MOTD` ends with `do_unread`.

### Port design

- New engine module `src/rom24/notes.py`:
  - A `Note` class: sender, date, date_stamp, to_list, subject, text, type.
  - A `BOARDS` table keyed by type, holding the file name, the expiry in seconds,
    the list name, and the minimum write trust.
  - In-memory lists, plus these functions: `load_notes`, `save_board`,
    `append_note`, `is_note_to`, `hide_note`, `update_read`, `count_spool`,
    `note_remove`.
  - Keep the storage behind `load_board` / `save_board` only, so a later KBK pack
    can swap in another backend without touching the commands.
- **Storage:** `SYSTEM_DIR/notes/{notes,ideas,penalties,news,changes}.json`. Each
  file is a JSON list of note dicts. The whole file is rewritten atomically on
  post and on remove. Boards are small, so this costs little.
- **Per-player stamps:** `Pc` already has `last_note`, `last_idea`,
  `last_penalty`, `last_news` and `last_changes`. The `__dict__` dump already
  persists them. No pfile change is needed.
- **In-progress note:** `ch.pnote` (a `Note` or None). Stock never saves it, so
  `Pc.to_json` skips it. It is lost at quit, as in stock.
- **Time:** `merc.current_time` for stamps, and `time.ctime(current_time)` for the
  date string.
- **Clan match:** `ch.is_clan()` and `ch.clan.name`. Add a small `is_exact_name`
  helper (whole-word, case-insensitive) to `game_utils`. The port has none.
- **Login:** at the end of `nanny.con_read_motd` (after the pet block), call
  `ch.do_unread("")`.
- **Commands** (`api.register`, matching stock):
  - `note`: POS_SLEEPING, level 0.
  - `idea`, `news`, `changes`: POS_DEAD, level 0.
  - `penalty`: POS_DEAD, level L7.
  - `unread`: POS_SLEEPING, level 0.
- **Output:** `ch.send`. The port has no `page_to_char` yet (help paging is
  backlog #9).

### Files

- Create `src/rom24/notes.py`.
- Create `src/packs/core/commands/do_note.py` (registers `note`, `idea`,
  `penalty`, `news`, `changes`).
- Create `src/packs/core/commands/do_unread.py`.
- Modify `src/rom24/db.py` (`load_notes` at boot).
- Modify `src/rom24/nanny.py` (unread at login).
- Modify `src/rom24/handler_pc.py` (`pnote` init and skip).
- Modify `src/rom24/game_utils.py` (`is_exact_name`).
- Modify `conftest.py` (SYSTEM_DIR redirect and board reset).
- Create `tests/gameplay/test_notes.py`.

### Test plan

1. Run `note to all`, `note subject Hi`, `note + Line One`, `note post`. The board
   file under the redirected SYSTEM_DIR holds the note, with its case kept, and
   `ch.pnote` is None.
2. A second PC's `unread` says "You have 1 new note waiting.". `note` (read next)
   shows it. `unread` then says "You have no unread notes.".
3. Addressing: a note to `Bob` is not in Carol's `note list`. A note to
   `immortal` is seen only by immortals. A note to a clan is seen by its members.
4. Editing: `note -` drops the last line. Text over 4096 characters gives "Note
   too long.". A `note +` while an idea is in progress gives "You already have a
   different note in progress.". `post` with no subject is refused.
5. Expiry at load: a 15-day-old note is dropped. A 27-day-old idea is kept. A
   year-old news item is kept.
6. Rights: a level-10 player's `news +` is refused. A recipient's `note remove`
   strips only their own name. The sender's `note remove` deletes the note.
   `note catchup` clears the unread count.

### Open questions

- **Storage location:** `SYSTEM_DIR/notes/*.json` (recommended), or `DATA_DIR`?
- Keep stock expiry (14 days, 28 days, never), applied only at boot?
- `note forward` is **not** in stock 2.4b6. The brief listed it. Omit it now and
  leave it to the KBK pack? (Recommended: omit.)
- Stock forgets to save a recipient-only `remove`, so the name comes back after a
  reboot. Persist it (recommended), or match stock?
- **Dependency:** wave-2 Task 1 (`read_word` keeps the case of the remainder) must
  land first. Otherwise all note text is lowercased.

---

## 3. Ban system (stock `ban.c`, `comm.c`)

**Size: M.**

### What stock does

A ban has a name, the trust level of whoever set it, and flags. A leading `*`
sets `PREFIX`, and a trailing `*` sets `SUFFIX`. There is exactly one type:
`ALL` (the default), `NEWBIES` or `PERMIT`. `PERMANENT` is added by `permban`.

- `ban` with no arguments lists every ban.
- `ban <site> [all|newbies|permit]` replaces any same-name ban, unless that ban
  was set at a higher level ("That ban was set by a higher power.").
- `allow <site>` lifts a ban, with the same level check.
- Only permanent bans are written to `ban.txt`. The file is deleted when none are
  left. Temporary bans are lost at reboot.

`check_ban(site, type)` lowercases the site. It then tests every ban that has
the given type:

- `PREFIX` + `SUFFIX`: `strstr(ban, host)`.
- `PREFIX` alone: the ban is a suffix of the host.
- `SUFFIX` alone: the ban is a prefix of the host.

Two stock bugs follow from this. First, a ban with no `*` never matches anything.
Second, `*x*` tests the reversed substring (whether the host is inside the ban
name).

Hooks:

- **At accept:** `BAN_ALL` gives "Your site has been banned from this mud." and
  closes the connection before the greeting.
- **At the name prompt, for an existing character:** `BAN_PERMIT` rejects the
  connection unless the character has `PLR_PERMIT`.
- **For a new name, after the newlock check:** `BAN_NEWBIES` gives "New players
  are not allowed from your site.".

### Port design

- New module `src/rom24/ban.py`:
  - A `Ban` class (name, level, flags as a set of strings).
  - A `ban_list`.
  - `load_bans`, `save_bans`, `check_ban(site, ban_type)`, `ban_site(ch, arg, perm)`,
    `allow`.
- **Persistence:** `SYSTEM_DIR/bans.json`, a list of
  `{"name": "evil.com", "level": 58, "flags": ["prefix", "all", "permanent"]}`.
  Only permanent bans are written (stock). The file is removed when the list is
  empty.
- **Site string:** the port has no reverse DNS. `init_descriptor` sets
  `d.host = d.address` (the IP), and `check_ban` matches against `d.host`. This
  also fixes a latent crash: `comm.check_reconnect` logs `d.host`, which no
  descriptor has today.
- **Hook 1:** `comm.init_descriptor`, before the greeting. On `BAN_ALL`, send the
  message, flush it at once (miniboa closes an inactive client without flushing
  its pending output), deactivate the client, and do not add it to
  `descriptor_list`.
- **Hook 2:** `nanny.con_get_name`, existing stub. Do this after the `is_banned`
  (PLR_DENY) check and before the wizlock check. Use `BAN_PERMIT` unless the stub
  says the character is permitted. `save_stub` gains `"is_permit"`. An old stub
  without this key reads as False.
- **Hook 3:** `nanny.con_get_name`, new name. Do this after the `NEWLOCK` check.
  Use `BAN_NEWBIES`.
- **Commands:** `ban` and `allow` at L2, `permban` at L1. All three are POS_DEAD
  and LOG_ALWAYS.

### Files

- Create `src/rom24/ban.py`.
- Create `src/packs/core/commands/do_ban.py` (registers `ban` and `permban`).
- Create `src/packs/core/commands/do_allow.py`.
- Modify `src/rom24/comm.py` (`init_descriptor`).
- Modify `src/rom24/nanny.py` (`con_get_name`).
- Modify `src/rom24/handler_pc.py` (`save_stub` adds `is_permit`).
- Modify `src/rom24/db.py` (`load_bans` at boot).
- Modify `conftest.py` (reset `ban_list`).
- Create `tests/gameplay/test_ban.py`.

### Test plan

1. Matching: after `ban *.evil.com`, `check_ban("dial.evil.com", ALL)` is True.
   After `ban 10.0.*`, `10.0.3.4` matches and `11.0.3.4` does not. A
   `newbies` ban does not trip an `ALL` check.
2. Accept: a fake descriptor from a banned address gets the ban message, is
   deactivated, and never enters `descriptor_list`.
3. Newbies: a new name from a newbie-banned site is refused. An existing
   character from the same site gets the password prompt.
4. Permit: an existing character without `PLR_PERMIT` is refused. With
   `PLR_PERMIT`, the character is allowed.
5. Persistence: `permban` writes `bans.json`. A plain `ban` does not. `allow`
   rewrites the file. `load_bans` round-trips. A lower-trust `ban` or `allow` of
   a higher-level ban is refused.

### Open questions

- **Parity or fix for the `check_ban` bugs?** Stock exact bans (no `*`) never
  match, and `*x*` tests the reversed substring. Keeping stock makes `ban 1.2.3.4`
  do nothing. Recommended: fix both, and record the change as a documented
  divergence.
- Match on IP only (recommended), or add reverse DNS? A reverse lookup blocks the
  single-threaded loop. Stock matches hostnames.
- The permit check needs `PLR_PERMIT` before the password prompt. Add it to
  `login.json` (recommended), or check after the full pfile loads (after the
  password, which is a small change from stock's order)?

---

## 4. Jukebox and music (stock `music.c`)

**Size: M.**

### What stock does

`load_songs` reads `music.txt`. A song is a `group~` line, a `name~` line, and
then lyric lines up to a line that starts with `~`. Blank lines and leading
spaces are skipped. A `#` ends the file. The limits are MAX_SONGS 20 and
MAX_LINES 100.

`song_update` runs every PULSE_MUSIC (6 seconds). In `update_handler` it sits
after area_update and before mobile_update.

- **Global channel:** `channel_songs[0]` is the current line, and slots 1–10 are
  the queue. The first update sends "Music: <group>, <name>". Each later update
  sends "Music: '<line>'". At the end of the song the queue shifts. Lines go
  through `act_new(..., POS_SLEEPING)` to every playing descriptor whose original
  character has neither COMM_NOMUSIC nor COMM_QUIET.
- **Each jukebox** (ITEM_JUKEBOX): `value[0]` is the current line, and `value[1..4]`
  are the queue. A jukebox plays in its room, or in its carrier's room. It sends
  "$p starts playing <group>, <name>." and then one "$p bops: '<line>'" per update,
  to the room via `act(TO_ALL)`, which uses the default POS_RESTING. When the song
  ends, the queue shifts.

`play` (POS_RESTING) needs a visible jukebox in the room.

- `play list [artist] [prefix]` lists the songs. `examine` on a jukebox calls it.
- `play <prefix>` queues a song on the jukebox.
- `play loud <prefix>` queues a song on the global channel. Stock has no level
  check for this.
- A full queue gives "The jukebox is full up right now.".

### Port design

- New module `src/rom24/music.py`:
  - `song_table` (a list of `Song(group, name, lyrics)`).
  - `channel_songs` (11 ints, all -1).
  - `load_songs()`, `song_update()`, and constants MAX_SONGS, MAX_LINES and
    MAX_GLOBAL.
- **Loading:** parse `settings.LEGACY_AREA_DIR/music.txt`. That is the existing
  `src/area/music.txt`, which holds 16 songs and matches stock except for two
  trailing spaces. The parser follows stock's `fread_letter` rules: skip blank
  lines, strip leading whitespace, end the song on `~`, end the file on `#`. A
  missing file logs a bug and leaves the table empty.
- **Pulse:** add a `pulse_music` global to `update.update_handler`. Decrement it
  each pulse. When it reaches zero, reset it to `merc.PULSE_MUSIC` and run
  `with boundary.guard("song_update"): music.song_update()`. Put this between the
  area block and the npc block, in stock order.
- **Jukebox scan:** loop over `instance.items` and keep items with `item_type ==
  ITEM_JUKEBOX` and `value[1] >= 0`. Choose the room from the item's direct room,
  or its carrier's room. Skip a jukebox inside a container (stock).
  `object_creator` already sets all five values to -1 on create.
- **Global broadcast:** reuse the `do_music` descriptor loop pattern
  (`handler_ch.CH(d)` for the flag check, and send to `d.character`).
- **Command:** `src/packs/core/commands/do_play.py`, registered as `play`
  (POS_RESTING, level 0, LOG_NORMAL). This also fixes a current crash: `examine`
  on the Midgaard jukebox (vnum 3200) calls `ch.do_play("list")`, which does not
  exist today.

### Files

- Create `src/rom24/music.py`.
- Create `src/packs/core/commands/do_play.py`.
- Modify `src/rom24/update.py` (pulse).
- Modify `src/rom24/db.py` (`load_songs` at boot).
- Modify `conftest.py` (reset `channel_songs`).
- Create `tests/gameplay/test_music.py`.

### Test plan

1. `load_songs` reads 16 songs. Song 0 is `U2` / `Bullet the Blue Sky`. No lyric
   is blank, and no lyric has leading spaces.
2. `play list` beside the jukebox lists the song names in two columns. With no
   jukebox, `play x` gives "You see nothing to play.". `play` alone gives "Play
   what?".
3. `play bullet` gives "Coming right up.". The first `song_update` sends "The juke
   starts playing U2, Bullet the Blue Sky." to the room. The next one sends "The
   juke bops: '<first line>'". After the last line the queue shifts.
4. Queue limits: a fifth local song, or an eleventh global song, gives "The jukebox
   is full up right now.".
5. `play loud`: a listener receives the "Music: ..." lines. A listener with
   COMM_NOMUSIC or COMM_QUIET does not.
6. Driving `update_handler` for 24 pulses calls `song_update` once, and
   `discord.drain() == []`. `examine juke` no longer crashes.

### Open questions

- **`play loud`:** keep stock's open global broadcast (any player at a jukebox can
  play to the whole MUD), or gate it?
- Keep songs in `src/area/music.txt` (stock; recommended for now), or convert them
  to a pack table (for example `packs/core/songs.json`), so packs can add songs?
- Keep the MAX_SONGS cap of 20, or allow any number of songs?

---

## Other bugs found while reading (not fixed here)

- `comm.check_reconnect` logs `d.host`. No descriptor has that attribute, so a
  link-dead reconnect raises AttributeError. Design 3 sets `d.host`.
- `do_examine` on a jukebox calls the missing `ch.do_play`. Design 4 adds it.
- The miniboa deactivate path drops pending output. So the existing "You have been
  denied access." message (PLR_DENY) probably never reaches the client.
- `login.json` uses the key `is_banned` for PLR_DENY, not for a site ban. Consider
  a rename (`is_denied`) when design 3 lands, to avoid confusion.
