# Stock save.c and recycle.c audit (parity wave 3, Task 17)

- **Stock reference:** `.superpowers/ref/rom24b6/src/save.c` (1664 lines) and `recycle.c` (652 lines), ROM 2.4b6.
- **Port:** the pfile save and load in `src/rom24/handler_pc.py` (`Pc.__init__`'s load path, its `_read_*` helpers, `to_json`, `save`, `save_stub`, `load`); the objects in a pfile in `src/rom24/handler_item.py` (`saved_affect`, `pfile_keeps`, `Items.save`, `Items.load`, `_read_from_pfile`); the pet in `src/rom24/pet_persist.py`; the login order in `src/rom24/nanny.py` (`con_get_name`, `_password_accepted`, `con_read_motd`); the new-character branch in `src/rom24/save.py`; the ids in `src/rom24/game_utils.py`; the constructors in `living.py`, `physical.py`, `immortal.py`, `handler_npc.py`, `handler_game.py`, `world_classes.py`, `notes.py`, `ban.py` and `comm.py`.
- **Inventory:** `uv run python tools/stock_audit/function_inventory.py --module save.c --md` lists 9 functions (8 MISSING), and `--module recycle.c` lists 29 (27 MISSING). Every row below is one of the 38.
  - The 8 save.c MISSING are the save and load themselves under other names: the port keeps a JSON pfile (Global Constraints), so `fwrite_*` is `to_json` and `fread_*` is `Pc.__init__`'s load path. Rows 2-9 compare what is saved and what a load gives back, not the file format.
  - Of the 27 recycle.c MISSING, 19 are memory pools (new_*/free_* recycling, VALIDATE, the BUFFER calls). Python manages memory, so each is PORT-DESIGN with its own reason in its row. The constructors that set defaults (new_char, new_pcdata, new_obj, new_affect, new_extra_descr, new_gen_data) are compared with the port's constructors field by field. add_buf's 16 KB cap and its get_size are a behavior, deferred (wave-4 backlog item 22).
- **Method:** for each function, the whole stock body was read beside the whole port body. For fwrite_char/fread_char, every key stock writes or reads was checked (list below), and every field the port's pfile holds was checked against what stock does with it. Port line ranges are for the code at commit aa9e852, except row 2, which is for 0a7b0ee (fix round 1).
- **Tests:** `tests/gameplay/test_audit_save.py` (52 test cases: 46 in the first round, 6 in fix round 1) and `tests/gameplay/test_audit_save_fuzz.py` (5). Each divergence has a test that failed on the code before its fix. Run against the base commit e4e6007 (in a scratch worktree), 38 of the 46 failed for the stated reason. The 8 that passed there: 7 control cases (a title that already starts with a space or with "!", a pfile with no LogO, a poisoned character, the old dict aliases, versions 4 and 5), and `test_an_index_spell_affect_copy_comes_back_once`, which guards this task's own save filter (it failed on 3299194, before aa9e852). `test_an_objects_own_extra_descriptions_reverse_and_the_index_copies_stay` also failed on 988a68a, before 3299194. Fix round 1: the 4 cases of `test_a_save_cut_short_loses_no_object` failed on 96aad36 (two lost the sword, two left it with the wrong holder); with only the new write order, the double listing raised TypeError at load. The regain-cap and castrated-corpse tests failed under an in-memory mutation (no `min` cap; `pfile_keeps` keeping everything).
- **Fix commits:**
  - 7b98e79: save_char_obj writes on every call (no 300 s throttle).
  - 5fdebaa: what fwrite_char and fwrite_obj write (castrated objects, affects, LogO, Vers, Room, coins, position, aliases, skills; stale item files removed).
  - 4c4309d: test_stale_ids corrupts the saved files (a save no longer writes dangling ids).
  - 0d34863: fread_char and load_char_obj fixups (Room by vnum, unsaved fields, title, skills, affect order, offline regain, race init, version fixups).
  - 988a68a: fread_obj (bad vnum, owner, material, Cond, list order).
  - eba668c: the pet (char_list order, affect order, fwrite_pet's `=`).
  - a50a337: new_char's trust 0 and POS_STANDING; get_pc_id on every load.
  - 69d9455: new_char's dam_type 0; an Act of 0 reads back as PLR_NOSUMMON.
  - 6453edb: the fuzz.
  - 655c886: test_audit_update's death test ignores death_cry's random body part.
  - 7f94b34: a new mob's logon and played (backlog item 9).
  - 3299194: only an object's own extra descriptions reverse.
  - aa9e852: the index spell-affect copy is made again at load.
  - 82deb59: wave-4 backlog.
  - 28bcb09 (fix round 1): player.json written after the object files; a double-listed object loads once.
  - 0a7b0ee (fix round 1): the regain-cap and castrated-corpse tests, the fuzz's object-file check, and the renamed handler test.

## Totals

| verdict | count |
|---|---|
| MATCH | 7 |
| DIVERGENCE, fixed | 9 |
| DIVERGENCE, deferred | 0 |
| PORT-DESIGN | 20 |
| MISSING, implemented | 0 |
| MISSING, deferred | 2 |

Three parts of fixed rows are deferred: the god file (row 2, backlog item 20), the index-relative object fields (row 5, item 21), and the trust 1 in old pfiles (row 24, item 23, an owner decision).

## Gameplay effect

Each change is stock behavior. Players will notice these:
- **A save is never skipped.** `password`, `steal`, the authenticator steps and the first player's promotion now reach the pfile at once. Before, a second save within 5 minutes was dropped, so a new password could be lost.
- **Keys do not survive a quit.** fwrite_obj writes no key, no map whose value[0] is 0, and nothing but a container more than two levels above the character. Those objects are gone after a quit (or a crash after an autosave), as in stock.
- **A reboot no longer sends everyone to the temple.** The saved room is found by its vnum; a room id changes at every reboot.
- **Time away heals.** At login, hit, mana and move go up by 25% of what is missing for each 2 hours since the save (at most all of it), unless the character is poisoned or plagued.
- **`delete` does not carry over a quit.** Before, a `delete` followed by a quit made the next login's first `delete` final.
- **A new character's trust is 0,** so get_trust is its level. Characters made before this keep a saved trust 1 (backlog item 23).
- **An item's immunity is lost at a relog.** The character's imm, res and vuln are its race's at load (stock saves none of them), so a worn item's TO_IMMUNE bit is back only when the item is worn again.
- The affect lists of the character, its objects and its pet come back reversed at each load, as stock's prepend gives.
- The pfile folder keeps only the objects of the last save; old item files are removed (one test pfile held 430 unused files).
- A save cut short (a crash or a full disk mid-save) loses no object: player.json is written last.

## fwrite_char and fread_char key by key

| stock key | written (save.c) | read (save.c) | port |
|---|---|---|---|
| Name | 171 | 1003 | `name` |
| Id | 172 | 985 | `id`; load_char_obj's get_pc_id() first (554) - fixed a50a337 |
| LogO | 173 | 997, used at End 920 | `logoff`, written by to_json; the regain at load - fixed 5fdebaa, 0d34863 |
| Vers | 174 (always 5) | 1103-1104 | written as 5 (5fdebaa); the fixups for 2, 3, 4 (0d34863) |
| ShD, LnD, Desc | 175-180 (if set) | 1052-1053, 998-999, 912-913 | `short_descr`, `long_descr`, `description` |
| Prom | 181-182 | 1028-1029 | `prompt` |
| Race | 183 | 1033-1034 (race_lookup; 0 is human, 635-636) | `_race`; the `race` property gives human for an unknown name |
| Clan | 184-185 (if set) | 886 (clan_lookup) | `_clan`; the `clan` property gives no clan for an unknown name |
| Sex, Cla, Levl, Tru | 186-190 | 1051, 885, 996, 1084 | `sex`, `_guild` (an unknown class is the mage), `level`, `_trust` |
| Plyd | 191-192 | 1021 | `played` + session time (the default is the owner's open decision; not changed) |
| Not | 193-195 | 1005-1014 | `last_note` ... `last_changes` |
| Scro | 196 | 1050 | `lines` |
| Room | 197-201 | 1036-1043 | `_room_vnum` (and `_environment`): read by vnum, limbo when gone (0d34863); 3001 for no room (5fdebaa) |
| HMV | 203-204 | 961-971 | `hit` ... `max_move` |
| Gold, Silv | 205-212 (0 unless positive) | 937, 1054 | clamped at save (5fdebaa) |
| Exp | 213 | 933 | `exp` |
| Act | 214-215 (if not 0) | 752 | an act of 0 reads back as PLR_NOSUMMON (69d9455) |
| AfBy | 216-217 | 754 | `affected_by` (the race's bits OR'ed at load, 647) |
| Comm, Wizn | 218-220 | 905, 1116 | `comm`, `wiznet` |
| Invi, Inco | 221-224 | 988, 987 | `invis_level`, `incog_level` |
| Pos | 225-226 (standing if fighting) | 1025 | standing when fighting, at save and at load (5fdebaa, 0d34863) |
| Prac, Trai, Save, Alig, Hit, Dam, Wimp | 227-241 | 1027, 1082, 1049, 756, 959, 911, 1115 | same fields |
| ACs, Attr, AMod | 238-254 | 797-805, 865-873, 856-863 | `armor`, `perm_stat`, `mod_stat` |
| Pass, Bin, Bout | 262-266 | 1019, 879-880 | `pwd` (also in the login stub), `bamfin`, `bamfout` |
| Titl | 267 | 1086-1098 | `_title`; leading blanks skipped, one space added unless . , ! ? (0d34863) |
| Pnts, TSex, LLev, HMVP | 268-273 | 1023, 1081, 993, 973-980 | same fields |
| Cnd | 274-278 | 896-904 | `condition` (no clamp in stock either) |
| Alias | 281-289 (in order) | 774-788 (at most MAX_ALIAS) | saved as [name, sub] pairs in order; an old dict still loads (5fdebaa) |
| Sk | 291-298 (learned > 0) | 1057-1075 (unknown bugged) | written only when > 0; read through skill_lookup (5fdebaa, 0d34863) |
| Gr | 300-306 | 938-954 (gn_add) | `load_groups` (gn_add; an unknown group is bugged) |
| Affc | 309-323 (type a skill) | 831-853 (prepend) | written when a skill; the list reversed at load (5fdebaa, 0d34863) |

Not written by stock, so a load has new_char's, new_pcdata's or load_char_obj's value: confirm_delete (FALSE, 560), prefix, the replay buffer, gen_data, timer, wait, daze, reply, was_in_room, on, master, leader, pet, fighting (0d34863 for the first seven; the rest were already cleared). Set at load from the race (631-653): size, dam_type 17, the race skills, imm, res, vuln, form and parts (0d34863). The port-only fields (`auth`, `failed_attempts`, `dampen`, `valid`, `_last_login`, `_last_logout`, the login stub) are the port's login (the authenticator is an owner-approved port feature).

## Rows

| # | stock function | stock lines | verdict | port lines read | evidence | fix |
|---|---|---|---|---|---|---|
| 1 | print_flags | save.c 50-77 | PORT-DESIGN | bit.py:336-341 | Writes a flag word as letters (A-Z, a-f) for the pfile. pfiles are JSON (Global Constraints): a Bit is saved as its int. `Bit.print_flags` in the port is a different helper (flag names for display). | - |
| 2 | save_char_obj | save.c 106-157 | DIVERGENCE | handler_pc.py:1185-1206, 1229-1283, 1048-1074, 225-262; handler_item.py:609-709, 830-874 | (a) Stock writes the whole pfile on every call. Pc.save returned at once when the last save was under SAVE_LIMITER (300 s) ago unless forced; nanny.py:628, do_steal.py:102, do_password.py:50 and do_authenticator.py:53, 86 did not force it, so their change could be lost. It now always writes, and forces its objects. (b) Stock writes the whole pfile to TEMP_FILE and renames it over the old one (138-154), so a save is all or nothing: one cut short leaves the last whole pfile. The port's pfile is many files (player.json lists the carried objects; each object's file lists what it holds), and no write order makes several files one atomic step. The port wrote player.json first, so a save cut short in the object files could leave an object moved into a container in no list at all, and lost (fix round 1 found it). Now the object files are written first, then player.json, the commit point, then the login stub, then the pruning. A cut before player.json leaves the old player.json, whose objects' files all still exist, so nothing is lost; an object both the old player.json and a container's newer file list loads once, with the first holder that loads it (the load raised TypeError on that before). So this part is not an exact match: a cut save can leave an object where the new save put it while the rest is the old save. (c) Stock's file holds only what that save wrote. The port skipped an unchanged file (md5) and never removed the file of an object no longer carried. It now writes every file and, after player.json, removes the others in inventory/. (d) The pet is written only when it stands in the owner's room (149-150): matches (pet_persist.py:57-58). (e) IS_NPC returns (111-112): only Pc saves a pfile; the `desc->original` swap (114-115) cannot apply to a player (only a mob is switched into), so nothing to copy. (f) The god file for an immortal (117-134) is missing: backlog item 20. Each single file is written atomically (atomic_file: a temp file, then replace), as 138 and 154 do for stock's one file. Tests `test_a_second_save_within_five_minutes_is_still_written`, `test_a_password_change_reaches_the_pfile_at_once`, `test_a_save_leaves_no_file_for_an_object_no_longer_carried`, `test_a_save_cut_short_loses_no_object` (4 cases). | 7b98e79, 5fdebaa, 28bcb09 |
| 3 | fwrite_char | save.c 164-327 | DIVERGENCE | handler_pc.py:1045-1142 | Key by key in the table above. Fixed: LogO (173), Vers 5 (174), Room 3001 for no room (201), Gold and Silv 0 unless positive (205-212), standing when fighting (225-226), the aliases in order (281-289), Sk only when learned (291-298), Affc only for a skill (309-312). The rest matches. Tests `test_negative_coins_are_saved_as_zero`, `test_a_fighting_position_is_saved_as_standing`, `test_the_version_written_is_always_five`, `test_a_character_in_no_room_is_saved_in_the_temple`, `test_an_affect_of_no_skill_is_not_saved`, `test_aliases_keep_their_order`, `test_only_learned_skills_are_kept`, `test_time_offline_restores_hit_mana_and_move` (LogO). | 5fdebaa |
| 4 | fwrite_pet | save.c 330-400 | DIVERGENCE | pet_persist.py:49-116 | Line 367 is `pet->position = POS_FIGHTING ? POS_STANDING : pet->position`, an assignment: every save writes standing AND stands the live pet up. The port wrote standing but left the live pet as it was; it now stands it up too. Affects use the shared rule (389): a skill type, or sn 0. Re-verified the rest field by field: Vnum, Name, LogO; ShD, LnD, Desc, Race and Levl when they differ from the index (stock compares pointers; a text compare gives the same reload); Clan when set; Sex and HMV always; Gold, Silv and Exp when above 0; Act and AfBy when they differ from the index; Comm when not 0; Save when not 0; Alig and Hit when they differ; Dam against damage[DICE_BONUS] (Task 16); ACs, Attr, AMod always. Test `test_saving_a_pet_stands_it_up`. | eba668c |
| 5 | fwrite_obj | save.c 405-532 | DIVERGENCE | handler_item.py:98-123, 609-709; handler_pc.py:1017-1043, 1086-1097 | (a) "Castrate storage characters" (420-423): no key, no map whose value[0] is 0, and nothing but a container more than two levels above the character, nor what it holds. The port saved them all. Now `pfile_keeps` decides, for the carried list, the slots (a worn one leaves its slot empty) and each container's contents. (b) An affect is written only when its type is a skill or sn 0 (507-508): `saved_affect`. (c) The contents follow their container in order (414-415, 528-529): the port's lists keep stock's order (Task 2's marker). (d) Enchanted, Timer, Cost, Wear, Spell and ExDe: the port saves the values; the wear location is the port's slot (Global Constraints). (e) Name, ShD, Desc, ExtF, WeaF, Ityp, Wt, Lev and Val are written only when they differ from the index (433-467), so on load they follow the index as it is then. The port writes every field: backlog item 21. Cond is handled at load (row 9). Tests `test_keys_maps_and_items_too_high_are_not_saved`, `test_an_index_spell_affect_copy_comes_back_once`. | 5fdebaa, aa9e852 |
| 6 | load_char_obj | save.c 539-693 | DIVERGENCE | handler_pc.py:67-311, 395-438, 1245-1286; nanny.py:84-140, 488-530; save.py:17-30 | (a) `ch->id = get_pc_id()` for every load (554), a returning character too; the port took one only for an id of 0. (b) The new-character defaults (548-569): race human, PLR_NOSUMMON, COMM_COMBINE \| COMM_PROMPT, the prompt, empty strings, stats 13, thirst/full/hunger 48: match (Pc.__init__, Living). (c) The race block (631-653): size and dam_type 17, the race's skills (group_add), and the race's imm, res, vuln, form and parts. The port only OR'ed the race's aff bits. (d) The version fixups (656-691): rom basics, the class groups and recall 50 below version 2; the immortal level and trust map below 3; gold / 100 below 4. The port had none. Every pfile the port writes says version 5, so they run only for an older one. (e) An Act of 0 is never written (214-215), so it stays PLR_NOSUMMON (556). (f) The .gz unpack (575-583) and the "#" sections are the stock file format (PORT-DESIGN: JSON pfiles). (g) The port reads the login stub at CON_GET_NAME and the pfile after the password: the authenticator and the stub are owner-approved port features. Tests `test_every_load_takes_a_fresh_pc_id`, `test_race_values_are_set_again_at_load`, `test_old_versions_are_brought_up_to_date` (5 cases), `test_version_one_gets_the_basic_skills`, `test_an_act_of_zero_reads_back_as_nosummon`. | a50a337, 0d34863, 69d9455 |
| 7 | fread_char | save.c 727-1126 | DIVERGENCE | handler_pc.py:131-235, 313-393, 604-616 | Key by key in the table above. Fixed: (a) Room (1036-1043) is a vnum; a room's id changes at every reboot, so the port sent every player to the temple (or chat) after one. Now the saved room by vnum, or limbo when that vnum is gone; a stale id that is now some other object is never used. (b) What fwrite_char never writes starts fresh: confirm_delete (a saved one made the next login's first `delete` final), prefix, the replay buffer, gen_data, timer, wait, daze. (c) Titl (1086-1098). (d) Sk (1057-1075): unknown names dropped. (e) Affc (831-853) prepends: the list comes back reversed. (f) End (916-931): hit, mana and move regain `(now - LogO) * 25 / 7200` percent of what is missing, at most 100, unless poisoned or plagued. (g) Alias at most MAX_ALIAS (776-781). Re-verified: Gr is gn_add (load_groups); reply, was_in_room, on, master, leader and pet are never read (Task 11, waves 1-3). Tests `test_a_stale_room_id_still_returns_the_player_to_the_saved_room`, `test_a_room_that_no_longer_exists_means_limbo`, `test_a_stale_room_id_that_is_now_a_mob_is_not_used`, `test_delete_confirmation_does_not_survive_a_quit`, `test_unsaved_session_fields_start_fresh`, `test_a_title_reads_back_the_stock_way` (4 cases), `test_affects_come_back_in_reverse_order`, `test_time_offline_restores_hit_mana_and_move`, `test_time_offline_restores_nothing_while_poisoned`, `test_a_pfile_with_no_logoff_restores_nothing`, `test_too_many_aliases_are_cut_at_max_alias`, `test_old_dict_aliases_still_load`. | 0d34863, 5fdebaa |
| 8 | fread_pet | save.c 1129-1340 | DIVERGENCE | pet_persist.py:119-172; nanny.py:574-675 | (a) create_mobile (1147-1150) runs inside load_char_obj, so the pet is on char_list before CON_READ_MOTD puts the owner in front of it: the pet is older. The port rebuilt it after the owner joined (newer). nanny now rebuilds it first. (b) Affc (1209-1231) puts each saved affect at the head of the new mob's list: the saved ones come back reversed, ahead of create_mobile's own. The port appended them in order. Re-verified: a bad or missing vnum gives MOB_VNUM_FIDO with stock's bug lines; every key overlays the new mob; leader, master and ch->pet at End; the regain checks the OWNER's poison and plague (1274-1275); the pet goes to the owner's room with "$n has entered the game." after the wiznet (nanny). Stock also builds the pet for a login that then fails its password and leaks it; the port builds it only at the MOTD, so it has no such leak. Tests `test_a_restored_pet_is_older_than_its_owner`, `test_a_pets_affects_come_back_reversed`; tests/gameplay/test_pet_persistence.py. | eba668c |
| 9 | fread_obj | save.c 1344-1664 | DIVERGENCE | handler_item.py:711-850; handler_pc.py:216-295 | (a) A vnum with no index is bugged ("Fread_obj: bad vnum %d.") and the object freed as incomplete (1369-1372, 1495-1500); what it held is lost. The port loaded it whole from its JSON. Now `_read_from_pfile` logs both bug lines and the object's id is dropped. (b) create_object starts the object (1375): owner and material are never written, so the owner is none and the material is the index's; Cond is written only when it differs from the index (449-450), so a condition equal to it reads back as 0 (Task 16's note); create_object's copy of each index APPLY_SPELL_AFFECT affect is made again, behind the saved ones. (c) Affc and ExDe prepend (1432-1455, 1480-1491): both lists come back reversed. Only the object's own extra descriptions reverse: the port's copy of the index's list stays as the tail (Task 13). (d) Nest, obj_to_char and obj_to_obj (1527-1530) keep the saved order: the port's contents lists (Task 2). (e) Oldstyle, make_new, Values/Vals and the old armor fix (1510-1526, 1565-1620) are for old-format objects; every port object is new format (Task 16). Tests `test_an_object_whose_vnum_is_gone_is_dropped`, `test_an_objects_owner_is_not_saved`, `test_a_condition_equal_to_the_index_reads_back_as_create_objects`, `test_an_objects_affects_and_extra_descriptions_come_back_reversed`, `test_an_objects_own_extra_descriptions_reverse_and_the_index_copies_stay`, `test_an_index_spell_affect_copy_comes_back_once`. | 988a68a, 3299194, aa9e852 |
| 10 | new_note | recycle.c 44-57 | PORT-DESIGN | notes.py:71-81 | A pooled NOTE_DATA; stock does not even clear it, because note.c sets every field. Python manages memory: `notes.Note(...)` takes every field as an argument (each default ""), which is what note.c's callers end with. | - |
| 11 | free_note | recycle.c 59-73 | PORT-DESIGN | notes.py:207-225 | Frees the strings and returns the note to the pool. Python manages memory: `note_remove` drops the note from its board list and the garbage collector frees it. | - |
| 12 | new_ban | recycle.c 79-96 | PORT-DESIGN | ban.py:53-58 | A cleared BAN_DATA with an empty name from the pool. Python manages memory: `ban.Ban(name, level, flags)` is made with every field set by ban_site. | - |
| 13 | free_ban | recycle.c 98-108 | PORT-DESIGN | ban.py:159-250 | Returns the ban to the pool. Python manages memory: the ban is removed from `ban_list`. | - |
| 14 | new_descriptor | recycle.c 113-129 | PORT-DESIGN | comm.py:253-290 | A cleared DESCRIPTOR_DATA. Python manages memory: miniboa's TelnetClient is the descriptor, and `comm.init_descriptor` sets the fields new_descriptor's callers set (the comm.c audit, Task 18, owns those). | - |
| 15 | free_descriptor | recycle.c 131-141 | PORT-DESIGN | comm.py:397-420 | Frees the host string and the output buffer. Python manages memory: close_socket drops the client. | - |
| 16 | new_gen_data | recycle.c 146-161 | MATCH | world_classes.py:430-436; nanny.py:361 | A cleared GEN_DATA: nothing chosen, points_chosen 0. `world_classes.Gen()` starts with empty skill_chosen and group_chosen and points_chosen 0; nanny makes one at the "customize" answer, as comm.c does. | - |
| 17 | free_gen_data | recycle.c 163-172 | PORT-DESIGN | nanny.py:430 | Returns it to the pool. Python manages memory: nanny sets `gen_data = None`, and a load starts with None (row 7). | - |
| 18 | new_extra_descr | recycle.c 177-193 | MATCH | world_classes.py:230-236 | keyword and description are empty strings. `ExtraDescrData()` has both "". | - |
| 19 | free_extra_descr | recycle.c 195-206 | PORT-DESIGN | - | Frees the strings. Python manages memory. Stock calls it nowhere outside recycle.c either. | - |
| 20 | new_affect | recycle.c 212-230 | MATCH | handler_game.py:56-70 | A cleared AFFECT_DATA: where, type, level, duration, location, modifier and bitvector 0, valid set. `AFFECT_DATA()` has the same zeros and `valid = True`. | - |
| 21 | free_affect | recycle.c 232-240 | PORT-DESIGN | - | Returns the affect to the pool. Python manages memory: the affect is dropped from its list. | - |
| 22 | new_obj | recycle.c 245-261 | MATCH | handler_item.py:135-154; physical.py:10-20 | A cleared OBJ_DATA. `Items()` starts with every number 0 (item_type, cost, level, condition, timer, weight, the five values), no flags, not enchanted, empty strings, empty lists. Its `new_format` and `reset_num` are copies of index fields (stock reads pIndexData), so they are not object fields to clear. | - |
| 23 | free_obj | recycle.c 263-293 | PORT-DESIGN | handler_item.py:552-580 | Frees the affects, extra descriptions and strings. Python manages memory: `Items.extract` takes the object out of the world, and the garbage collector frees it. | - |
| 24 | new_char | recycle.c 299-339 | DIVERGENCE | handler_pc.py:67-130; living.py:35-41, 137-153, 243-246, 262-285; physical.py:10-20; immortal.py:11-16; handler_npc.py:29-60 | Stock clears everything, then: empty strings, logon now, lines PAGELEN, armor 100, POS_STANDING, hit 20, mana and move 100, stats 13 and 0. (a) The port's Pc had trust 1, so get_trust stayed 1 at every level ("You are trusted at level 1."; wizinvis 2 or more hid immortals); now 0. Old pfiles keep their saved 1: backlog item 23 (owner decision). (b) Position 0 (POS_DEAD); now POS_STANDING. (c) dam_type 17; stock leaves 0 ("hit") until a pfile load sets 17 (save.c 639). (d) A mob (create_mobile calls new_char) had no logon or played; now logon is the time it was made and played 0 (backlog item 9). The rest matches. Tests `test_a_new_character_has_stock_defaults`, `test_a_new_mob_has_new_chars_logon_and_played`. | a50a337, 69d9455, 7f94b34 |
| 25 | free_char | recycle.c 342-381 | PORT-DESIGN | living.py:709-790; comm.py:363-394 | Extracts what the character carries, removes its affects, frees its strings, note and pcdata, and returns it to the pool. Python manages memory: `Living.extract` (extract_char) and, for a character that never entered the game, `comm._free_unplaced_character` take out what it carries and unregister it. | - |
| 26 | new_pcdata | recycle.c 385-412 | MATCH | handler_pc.py:72-107 | A cleared PC_DATA, no aliases, an empty buffer. Pc.__init__ sets each PC_DATA field (buffer, pwd, bamfin, bamfout, title, the five note times, perm hit/mana/move, true_sex, last_level, condition, learned, group_known, points, confirm_delete, alias) to empty or 0; condition has load_char_obj's 48s (save.c 567-569). | - |
| 27 | free_pcdata | recycle.c 415-438 | PORT-DESIGN | - | Frees the strings, buffer and aliases. Python manages memory. | - |
| 28 | get_pc_id | recycle.c 447-454 | MATCH | game_utils.py:661-674 | `current_time <= last_pc_id ? last_pc_id + 1 : current_time`, then stores it. Its caller (load_char_obj) is row 6. | - |
| 29 | get_mob_id | recycle.c 456-460 | MATCH | game_utils.py:675-682; object_creator.py:79 | `++last_mob_id`; create_mobile sets each mob's id with it. | - |
| 30 | new_mem_data | recycle.c 468-487 | PORT-DESIGN | handler_npc.py:33 | A pooled MEM_DATA (a mob's memory of a character). Nothing in stock calls it; the port's Npc keeps `memory = None` and nothing fills it either. | - |
| 31 | free_mem_data | recycle.c 489-497 | PORT-DESIGN | - | As row 30: no caller in stock. | - |
| 32 | get_size | recycle.c 509-520 | MISSING | - | The next BUFFER size: 16, 32, 64, 128, 256, 1024, 2048, 4096, 8192, 16384, else -1. Only add_buf's growth uses it, which sets the 16 KB cap. Deferred with add_buf: backlog item 22 (about 40 lines plus call sites). | - |
| 33 | new_buf | recycle.c 522-543 | PORT-DESIGN | comm.py:484 | A pooled 1024-byte BUFFER. Python manages memory: callers build a str or list, and page_to_char pages it (Global Constraints). | - |
| 34 | new_buf_size | recycle.c 545-570 | PORT-DESIGN | - | As row 33, with a size. Nothing in stock calls it. | - |
| 35 | free_buf | recycle.c 573-586 | PORT-DESIGN | - | Returns the buffer to the pool. Python manages memory. | - |
| 36 | add_buf | recycle.c 589-627 | MISSING | - | Appends to a BUFFER, growing it; past 16384 bytes it logs "buffer overflow past size %d" and refuses every later add, so long output (note list, owhere, skill lists, the replay buffer of tells) is cut at about 16 KB. The port appends to strings and lists with no cap. Deferred: backlog item 22 (an owner decision whether to copy the cap; about 40 lines for a helper and about 20 call sites in 8 modules). | - |
| 37 | clear_buf | recycle.c 630-634 | PORT-DESIGN | do_replay.py:11-21 | Empties a buffer and clears its overflow state. Its one caller is do_replay, which sets `ch.buffer = []` in the port. | - |
| 38 | buf_string | recycle.c 637-640 | PORT-DESIGN | - | Returns the buffer's string. A Python str is its own string. | - |

## Port conventions in these rows

- **JSON pfiles** (Global Constraints): `PLAYER_DIR/<i>/<Name>/` holds login.json (the stub the nanny reads before the password), player.json and inventory/ (one file per object). The pet is the "pet_save" block of player.json. A Bit is saved as its int.
- **Instance ids** of master, leader, pet and on are cleared at load (Global Constraints); a room is found by its vnum.
- **List order**: the port's lists are newest first, as stock's are (Task 2's `list_order` marker reverses a pfile written before that once).
- **Index data in objects**: an object keeps a copy of its index's extra descriptions as the tail of its own list (Task 13); readers and the reload treat that tail as the index's.

## Fuzz

`tests/gameplay/test_audit_save_fuzz.py`: `test_every_pfile_round_trips` runs once for each pfile under `src/data/players` (Bub, Smoke164, Smoke165, Ztestchar today). It copies the pfile into the test's scratch PLAYER_DIR (the real folder is only read; `test_the_real_player_folder_is_only_read` checks the path), moves every instance id above the test world's (as a live boot's tracker would), and freezes the clock. Then:
- the first load keeps every field the file holds, except the ones a load sets (the `LOAD_SETS` list, each one a row above); a Bit is compared by its bits;
- a save and a second load give back every field of the first load; the character's affects come back reversed, and so do each object's affects and own extra descriptions;
- every object fwrite_obj writes comes back with every field, and only those;
- each object at the first load keeps every field of its copied file, except the ones fread_obj sets (owner, material, Cond, affects, extra descriptions), and those follow stock's rules (fix round 1);
- an object list in the file means objects loaded; nothing reaches Discord.

The save.c functions have no commands, so the command fuzz of the protocol does not apply; the round-trip fuzz takes its place. It found no crash. Writing it found one fault in this task's own fix (the whole extra-description list was reversed, index tail too), fixed in 3299194.

## Cross-module effects

- `nanny.con_read_motd` rebuilds the pet before the owner joins char_list (T18's module; the pet is save.c's).
- `tests/gameplay/test_pet_persistence.py`: its cleanup stands a loaded character in the room the load found before extracting it.
- `tests/gameplay/test_audit_handler.py`: a reload reverses the character's and the object's affect lists (Task 14 left this to this audit); the test is renamed `test_a_reload_reverses_both_affect_lists_and_copies_no_index_affects` (fix round 1), and the handler audit and backlog item 2 name it.
- `tests/gameplay/test_stale_ids.py`: it writes its missing ids into the saved files, because a save no longer writes a dangling id.
- `tests/gameplay/test_audit_update.py`: the poison-tick death test ignores death_cry's random body part; the new tests ahead of it shifted the shared RNG onto one.
- Comments in do_save.py, do_advance.py and update.py no longer say Pc.save skips saves.
