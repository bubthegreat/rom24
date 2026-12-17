# Stock ROM Parity — Wave 4 Backlog

Items found during the wave 3 audits (Tasks 6-18) and left for wave 4. The behavioral reference is stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`). Each item names the audit that found it.

## Owner decisions

1. **Damage numbers in combat messages** (Task 6, fight.c `dam_message`).
   - `settings.SHOW_DAMAGE_NUMBERS` (settings.py:77) is True. So every damage line ends with ` (N)`, for example "Your slash hits the cityguard. (11)".
   - Stock `dam_message` (fight.c:1967-2079) never shows a number.
   - The toggle came from the original 2014 port (commit 0f6b0e2, "Added a toggle-feature to show damage numbers"). It is not one of the Global Constraints, so it is a divergence, but turning it off changes what every player sees.
   - Decide: keep the numbers, or set the default to False for stock text.
   - Size: one line in settings.py, plus any test that matches a damage line with its number.
   - **Ruled 2026-10-12, done in wave 4 Task 2 (commit f8b1cdd):** `SHOW_DAMAGE_NUMBERS` defaults False. Stock text is the default; the owner can turn it back on.

4. **The Midgaard wizard's death prog** (Task 6 fix round 1, fight.c `damage`; numbered by arrival, so it sits after Task 7's items 2-3 in number only).
   - Stock `damage` (fight.c:675-988) has no hook between the death wiznet and raw_kill. The port fires the victim's area death prog there (`prog_triggers.fire_death`, fight.py:728-732), the owner's area-prog feature (commit 2bb49fe).
   - The stock world shows it: `src/areas/midgaard/progs.py:27-30` registers `@on_death(mob=3000)` on the Midgaard wizard, which acts "$n whispers, 'The magic... fades...' as $e falls." Stock never prints that line.
   - Decide: keep the prog on a stock mob, move it to a port-only mob, or drop it. The hook itself only matters while some prog uses it.
   - Size: a few lines in progs.py (and its area test), or none.
   - Task 10 (act_obj.c `do_give`) found the same feature's give hook: after an object is given to a mob, do_give.py calls `prog_triggers.fire_give`. Stock `do_give` (act_obj.c 653-820) has no hook. The only give prog is the wizard's (`progs.py:21-24`, "Ah, a gift! You have my thanks."), and the wizard is a shopkeeper, so do_give refuses him first ("Sorry, you'll have to sell that."). Today it never fires. Decide it with the death prog.
   - Task 11 (act_comm.c `do_say`, act_move.c `move_char`) found the same feature's speech, entry and greet hooks. do_say.py calls `prog_triggers.fire_speech` for each mob that heard the line, and handler_ch.move_char calls `fire_entry` and `fire_greet` after "$n has arrived." and before do_look. Stock `do_say` (act_comm.c 746-757) and `move_char` (act_move.c 65-235) have no hooks. These two do fire today: "say hello" beside the Midgaard wizard (3000) makes him answer "Greetings, traveller. ...", and walking into his room shows "The wizard eyes you with arcane curiosity." before the room description. Decide them with the death prog.
   - Task 15 (update.c `mobile_update`) found the same feature's random hook. `update.npc_update` calls `prog_triggers.fire_random` for every mob that is not charmed, before the empty-area check and before the spec_fun (update.py:296). Stock `mobile_update` (update.c 374-460) has no hook. It fires today: every mobile pulse (4 seconds), the Midgaard wizard (3000) rolls `ctx.rand(1, 100) <= 5` and says "Mumble mumble... where did I put that spellbook..." (progs.py:33-37), even when no player is in Midgaard. Each roll also draws from the shared RNG, which stock does not. Decide it with the death prog.
   - **Ruled 2026-10-12, done in wave 4 Task 2 (commit 8c9532b):** all five demo progs (death, give, speech, greet, random) removed from `src/areas/midgaard/progs.py`. The prog hooks stay as extension points; `fire_random` returns before any draw for a vnum with no registered handler.

6. **A bare "look <container>" shows what is inside** (Task 9, act_info.c `do_look`; numbered by arrival).
   - Stock `do_look` (act_info.c 1111-1198) checks for a character, then walks the carried and room objects for an extra description or a name match, and prints that text or the object's long description. Only "look in <x>" (1056-1109) lists contents.
   - The port added an up-front container check (do_look.py, `citem` block before the object loop; commit 179337f, "Default bare 'look <container>' to look-in behavior"). So "look pit" or "look corpse" lists the contents, and the pit's or corpse's own text never shows. `tests/gameplay/test_corpse_and_look.py` pins the port behavior.
   - It came from an owner bug report (a player looked at Hassan's corpse and thought nothing dropped). It is not one of the Global Constraints, so it is a divergence, but it was a deliberate change.
   - Decide: keep it, or remove the block and its test for stock text.
   - Size: delete about 10 lines in do_look.py and the two look tests in test_corpse_and_look.py.
   - **Ruled 2026-10-12, done in wave 4 Task 2 (commit f8b1cdd):** new `LOOK_CONTAINER_SHOWS_CONTENTS` defaults False, so a bare "look <container>" shows the item's own description, like stock. `test_corpse_and_look.py`'s two tests now monkeypatch the toggle on to keep pinning the port behavior.
7. **The port-only `omni` immortal mode** (Task 9, act_info.c display code; `omni` itself has no stock counterpart).
   - `do_omni.py` (level IM) toggles `PLR_OMNI` (merc.py `bb`, not a stock flag). While it is on: `look` adds the room's instance id, `exits` lists closed exits and exits that lead nowhere (" #dir#") and adds each target vnum, every object line adds its instance id (`format_item_to_char`), and every mob line adds its vnum (`show_char_to_char_0`). `do_list` also reads it.
   - It is opt-in and immortal-only, so with it off every output is stock. Task 9 kept it, and moved the holylight room tag back to stock's " [Room %d]" (the omni tag is printed after it).
   - Decide: keep it as a port tool (and list it in the Global Constraints), or remove it.
   - Size: a few lines in each of 6 files, plus do_omni.py.
   - Task 14 (handler.c `act_bit_name`) found one more reader: `merc.act_bit_name` adds " omni" for `PLR_OMNI`, so `mstat` on an immortal with omni on shows it in the "Act:" line. Stock has no such flag. Decide it with the rest of omni.
   - **Ruled 2026-10-12:** kept as port design (Global Constraints, "Port extras kept").
10. **"remove all" takes off everything** (Task 10, act_obj.c `do_remove`; numbered by arrival).
   - Stock `do_remove` (act_obj.c 1713-1734) has no all form. "remove all" looks for a worn object named "all" (`get_obj_wear`), and without one it prints "You do not have that item.".
   - The port's do_remove.py removes every worn object for "remove all" (each through `unequip`, so a NOREMOVE object still says "You can't remove $p."). It came from the original 2014 port (commit 5e08e84, "Added do_remove all"). It is not one of the Global Constraints, so it is a divergence, but it was a deliberate addition.
   - Decide: keep it, or delete the branch for stock behavior.
   - Size: delete 5 lines in do_remove.py, plus a test.
   - **Ruled 2026-10-12, done in wave 4 Task 2 (commit f8b1cdd):** new `REMOVE_ALL` defaults False, so "remove all" has no special case, same as stock.
11. **"wake <victim>" stands the victim up** (Task 11, act_move.c `do_wake`; numbered by arrival).
   - Stock `do_wake` (act_move.c 1307-1331) sends "$n wakes you." to the victim and then runs `do_function(ch, &do_stand, "")`: the waker stands, not the victim. So in stock the victim sees "X wakes you." and stays asleep, and the waker (already awake) gets "You are already standing." or stands up from a rest. It is a stock bug.
   - The port's do_wake.py calls `victim.do_stand("")`, so the victim really wakes. It has done so since the original port. It is not one of the Global Constraints, so it is a divergence, but copying stock would make "wake <name>" useless in live play.
   - Decide: keep the port's fix (and list it in the Global Constraints), or call `ch.do_stand("")` for stock behavior.
   - Size: one line in do_wake.py, plus a test.
   - **Ruled 2026-10-12:** kept as port design (Global Constraints, "Stock bugs the port fixes").
12. **"auction" with no argument broadcasts an empty auction** (Task 11, act_comm.c `do_auction`; numbered by arrival).
   - Stock `do_auction` (act_comm.c 269-321) toggles COMM_NOAUCTION when the argument is empty, and then has no return: it falls through to "You auction ''" and sends "$n auctions ''" to every player with the channel on. Every other channel returns after the toggle. It is a stock bug.
   - The port's do_auction.py stops after the toggle message, as the other channels do.
   - Decide: keep the port's behavior (and list it in the Global Constraints), or fall through for stock behavior.
   - Size: dedent about 15 lines in do_auction.py, plus a test.
   - **Ruled 2026-10-12:** kept as port design (Global Constraints, "Stock bugs the port fixes").

13. **"guild <char> <clan>" tells the victim about a clan that is not independent** (Task 12, act_wiz.c `do_guild`; numbered by arrival).
   - Stock `do_guild` (act_wiz.c 177-229) builds "You are now a member of clan %s." for a clan that is not independent (224-225) and never sends it. Only the independent branch tells the victim. It is a stock bug.
   - The port's do_guild.py sends the line to the victim. It is not one of the Global Constraints, so it is a divergence, but copying stock would leave the new member untold.
   - Decide: keep the port's line (and list it in the Global Constraints), or drop it for stock behavior.
   - Size: one line in do_guild.py, plus a test.
   - **Ruled 2026-10-12:** kept as port design (Global Constraints, "Stock bugs the port fixes").

14. **"prefix <text>" says "Prefix set to ..."** (Task 13, act_wiz.c `do_prefix`; numbered by arrival).
   - Stock `do_prefix` (act_wiz.c 4349-4378) builds "Prefix changed to %s." or "Prefix set to %s." into `buf` (4369, 4374) and never sends it. Only clearing the prefix gives a message. It is a stock bug.
   - The port's do_prefix.py sends the line. It is not one of the Global Constraints, so it is a divergence, but copying stock would leave the immortal untold.
   - Decide: keep the port's line (and list it in the Global Constraints), or drop both sends for stock behavior.
   - Size: two lines in do_prefix.py, plus a test.
   - **Ruled 2026-10-12:** kept as port design (Global Constraints, "Stock bugs the port fixes").
15. **"smote" keeps its match count from one listener to the next** (Task 13, act_wiz.c `do_smote`; numbered by arrival).
   - Stock `do_smote` (act_wiz.c 343-434) sets `matches = 0` once, before the listener loop (348), and only the letter loop resets it. When the text ends with one listener's name, the next listener's pass starts with that count. If the next name has another length, it is never turned into "you". Example: "smote Amy hugs Cy and Bob" with Bob before Cy in the room: Bob sees "... and you", and Cy sees the text as typed. It is a stock bug.
   - Task 13 ported the function letter for letter, this quirk included (the port's old version crashed on any listener named in the text). Test: `test_smote_keeps_the_match_count_from_one_listener_to_the_next`.
   - Decide: keep stock's behavior, or reset `matches` for each listener (and list that in the Global Constraints).
   - Size: one line in do_smote.py, plus that test.
   - **Ruled 2026-10-12, done in wave 4 Task 2 (commit f8b1cdd):** stock plainly meant each listener's pass to start fresh, so `matches` resets at the top of the per-listener loop. `test_smote_keeps_the_match_count_from_one_listener_to_the_next` is inverted (renamed `test_smote_resets_the_match_count_for_each_listener`) to pin the fix.

## Found by the magic.c Part 1 audit (Task 7)

2. **Affect lists are oldest first; stock's are newest first** (Task 7, magic.c enchant spells and identify; the list code is handler.c).
   - Stock `affect_to_char` and `affect_to_obj` (handler.c 1109-1110, 1126-1127) put a new affect at the head of the list. spell_enchant_armor and spell_enchant_weapon (magic.c 2329, 2387, 2522, 2582) also prepend their new affects by hand.
   - The port's `Affects.affect_add` and `Items.affect_add` append, and the enchant spells append to match the port's lists.
   - Where it shows: the order of "Affects ..." lines in identify (and `affects`, `ostat`, `mstat`), and the order check_dispel meets two affects of one spell.
   - Why not fixed in Task 7: changing only the spells would leave each list in mixed order. The fix belongs in handler.c affect_to_char / affect_to_obj (Task 14), and it must keep saved pfile affect order loading the same way.
   - Size: about 20 lines in handler code, plus tests; check the pfile round trip.
   - **Fixed by Task 14** (commit f69d033): `Affects.affect_add`, `Items.affect_add`, `Items.affect_enchant`, the two enchant spells and acid etching (effects.c 160-161) now prepend. A pfile kept its saved order then (test `test_a_pfile_keeps_newest_first_affect_lists`, since renamed). Still open for the save.c audit (Task 17): stock `fread_char` (save.c 825-826, 850-851) and `fread_obj` (1427-1428, 1451-1452) prepend each `AffD` and `Affc` as they read it, so a stock reload reverses each list. A pfile written before f69d033 holds its lists oldest first, which is the order stock has after a reload.
   - **The reload part, fixed by Task 17** (commits 0d34863, 988a68a, eba668c): a pfile load reverses the character's, each object's and the pet's affect list, as stock's prepend does. Test renamed `test_a_reload_reverses_both_affect_lists_and_copies_no_index_affects`.
   - Cloning (final fix wave, checked): stock db.c clone_object (1998-2010) puts each of the parent's affects (affect_to_obj) and each extra description at the head of the clone's list, so the clone holds both lists reversed. The port's `object_creator.clone_item` matches: `Items.affect_add` prepends, and the parent's own extra descriptions are copied in reverse. The act_wiz1 clone tests used one of each, so nothing pinned the order; test `test_clone_object_reverses_the_affects_and_extra_descriptions` now does.
3. **Index affects load in file order; stock loads them in reverse** (Task 7, seen in identify; the loader is db2.c / db.c).
   - Stock load_objects (db2.c 474-475 and 509-510; the old format in db.c 672-673) puts each `A` and `F` affect at the head of `pObjIndex->affected`, so an index's affects run in reverse file order. identify (magic.c 3359) and enchant (2244, 2423) walk that list.
   - The port's item templates keep file order, so identify prints an item's index affects in the opposite order from stock.
   - Size: one line in the JSON area loader (reverse the list), plus a test; owner: the db.c audit (Task 16).
   - **Fixed by Task 16** (commit 73d9397): the area data now holds each index's affects in stock list order (newest first), with the object's level (the old converter gave every one level 20) and the three 'F' affects it had dropped (1105, 904, 9101). tools/stock_audit/fix_area_data.py wrote them from the stock files; test `test_index_affects_have_the_object_level_in_stock_list_order`.

## Found by the magic.c Part 2 audit (Task 8)

5. **A weapon's flags live in two places, and `IS_WEAPON_STAT` reads the stale one** (Task 8, magic.c spell_poison; the helper is merc.h `IS_WEAPON_STAT`, and the affect code is handler.c).
   - Stock keeps one set of weapon flags: the bits in `value[4]`. `affect_to_obj` and `affect_remove_obj` (handler.c) set and clear those bits for a `TO_WEAPON` affect, and `IS_WEAPON_STAT` reads them.
   - The port loads both `value[4]` (the area file's bits) and `item.flags` (the same flags as names; they agree at load for all 262 area weapons). At run time, `Items.affect_add` and `affect_remove` change only `item.flags`, and fight.py reads only `item.flags`. So `value[4]` goes stale as soon as a weapon is poisoned or enchanted by an affect.
   - `state_checks.IS_WEAPON_STAT` still reads `value[4]`. Task 8 moved spell_poison to `item.flags` (9a8af67). The one reader left is `do_envenom.py:74` (`WEAPON_POISON`), so a weapon can be envenomed twice. That command belongs to the act_obj.c audit (Task 10); if Task 10 has not fixed it, it is open here.
   - Fix: make `IS_WEAPON_STAT` read `item.flags` (map the bit to its flag name), or keep `value[4]` in step inside `Items.affect_add` / `affect_remove`. Check that pfile save and load keep one answer.
   - Size: about 15 lines plus a test (envenom twice; a flaming affect blocks envenom).
   - Task 10 moved do_envenom to `item.flags.poison` (commit 53b55f6; test `test_envenom_refuses_a_weapon_poisoned_by_an_affect`). No caller of `state_checks.IS_WEAPON_STAT` is left, so nothing reads the stale bits today. Keeping one copy of the flags is still open.
   - Task 14 (commit 6bc985e): `Items.affect_add` and `affect_remove` now also set and clear the bits in `value[4]` (handler.c 1137-1140, 1218-1221), so the two copies agree after any affect (test `test_a_weapon_affect_sets_and_clears_value_4`). What is left: code that writes `item.flags.<weapon flag>` directly (not through an affect) still skips `value[4]`. Every reader uses `item.flags` (fight.py, `handler_item.stock_value`, ostat, identify), so nothing shows it. Size to finish: make `value[4]` a property computed from `item.flags`, about 20 lines plus a pfile check.
   - **Done in wave 4 Task 5 (commit 595ccbe):** `Items.value` is a list-like view (`handler_item.ItemValue`). A weapon's `value[4]` reads `item.flags` as stock's bits, and a write to it sets the flags; every other index is a plain list entry. A pfile saves the computed `value[4]`. An old pfile whose `value[4]` disagrees with its flags keeps the flags (what fight.py read). Tests `test_weapon_value_4_follows_item_flags` and `test_an_old_weapon_file_keeps_its_flags_over_a_stale_value_4` (tests/gameplay/test_wave4_item_data.py).

## Found by the act_info.c audit (Task 9)

8. **Area text has lost stock's final newline** (Task 9; the loader is db.c, Task 16).
   - In a stock area file, a room, exit, extra and mob description, and a mob's long description, each end with a newline before the `~`, and fread_string keeps it. act_info.c sends that text as it is.
   - The JSON areas store the text without it. Task 9 adds it back at display time where act_info shows such text: `show_char_to_char_0` (long description), `show_char_to_char_1` (description), `do_look` (extra and exit descriptions, `_with_newline`), and `do_description` (a switched mob's own text). Other files add "\n" by hand (for example do_look's room description).
   - The one case this gets wrong: stock `do_string ... desc` (act_wiz.c 3750-3755) stores the text with no newline, so in stock the condition line runs on after it. The port cannot tell that text from area text, so it prints a newline.
   - Task 12 (act_wiz.c `do_mstat`) adds it back the same way for "Long  description:", so the "Mobile has special procedure" line no longer runs on after it.
   - Task 13 (act_wiz.c `do_rstat`) adds it back the same way for the room description and each exit description, so "Extra description keywords" and the next "Door:" line start on their own lines.
   - Fix: keep the newline in the area JSON (or add it in the loader), keep `string` as stock does, and drop the display add-backs. Check every reader of these fields.
   - Size: medium. A loader change plus about 10 display sites, and tests.
   - **Fixed by Task 16** (commit 73d9397): the area JSON holds each text as fread_string reads it, the final newline and each line's trailing blanks included (help text too). The add-backs are gone from do_look (room, extra and exit descriptions), do_rstat, do_mstat, show_char_to_char_0/1, do_description and do_help, so `string ... desc` text runs on as in stock. do_description's "-" now finds the last line end as stock does when the text has no final one. Test `test_area_text_is_as_fread_string_reads_it`, `test_look_shows_the_room_description_as_stock_does`.
9. **An Npc keeps no `logon` or `played`** (Task 9, act_info.c `do_score`; the mob code is db.c / recycle.c).
   - Stock `new_char` (recycle.c) sets `logon = current_time` for every character, so `score` in a switched mob shows the hours since the mob was made, and `get_age` grows past 17 after 20 hours.
   - The port's `Npc` has neither field, and `do_score` crashed on it. Task 9 made `do_score` read them with defaults (played 0, logon now), so a switched mob shows 17 years and 0 hours.
   - Fix: set `logon` (and `played = 0`) on a mob when it is created, without saving them with a pet.
   - Size: about 5 lines plus a test.
   - **Fixed by Task 17** (commit 7f94b34): `Npc.__init__` stamps `logon` with current_time and sets `played` 0 when a mob is made from its index (recycle.c new_char 321). pet_persist saves neither. Test `test_a_new_mob_has_new_chars_logon_and_played`.

## Found by the act_wiz.c Part 2 audit (Task 13)

16. **Extra descriptions load in file order; stock loads them in reverse** (Task 13, seen in `rstat` and `ostat`; the loader is db.c, Task 16).
   - Stock load_rooms (db.c 983-984) and load_objects (db2.c 521-522; the old format in db.c 684-685) put each extra description at the head of the list, so a room's or an object index's list runs in reverse file order.
   - The port's JSON areas keep file order. So `rstat` and `ostat` list the keywords in the opposite order from stock, and when two descriptions share a keyword, `look` finds the other one first.
   - `string obj <x> ed` now puts the new description at the head, as stock does (Task 13), so the order matters only for the area's own descriptions.
   - Size: reverse the lists in the JSON area loader (rooms and objects), plus a test; check every get_extra_descr caller. Do it with item 3.
   - **Fixed by Task 16** (commit 73d9397): the area data holds each room's and object index's extra descriptions in stock list order (156 rooms, 10 objects). clone_object now puts the parent's own descriptions at the head of the clone's list one by one, as stock does (commit 25afda3). Test `test_extra_descriptions_are_in_stock_list_order`.

## Found by the handler.c audit (Task 14)

17. **Old enchanted objects had doubled index bonuses until their first save** (Task 14, handler.c `affect_enchant` and the enchant spells; an owner decision about saved data).
   - Before Task 14, every new object held a copy of its index's affects (type -1), and spell_enchant_armor / spell_enchant_weapon then copied the index's affects into the object again (type 0) before raising one of them. An object enchanted that way kept two copies of each index bonus, and wearing it gave both.
   - Task 14 (commit fc22ccf) stopped the copy at creation (stock db.c create_object) and drops the type -1 copies from an unenchanted saved object when it loads. The load cannot tell which copies of an ENCHANTED saved object are doubles, because stock's own acid etching also leaves a type -1 affect on an enchanted object, so the load keeps that object's list.
   - Corrected in the final fix wave: the first save after Task 17 drops the doubled copies anyway. `handler_item.saved_affect` skips an affect whose type is not a skill, so a type -1 copy is never written, as stock fwrite_obj (save.c 505-508) does. After one save and load, such an object gives each index bonus once.
   - The one side effect: a character with under an hour played (so `last_level` is 0, and reset_char does its full reset at each load) who wore such an object when it was saved gets a one-time, permanent max-hit gain. The saved max hit holds both copies of the bonus, the full reset takes off only the copy left, and the difference stays in the permanent max hit (+5 in the review's probe).
   - Decide: accept that one-time gain, or lower those few characters' max hit by hand.
   - Size: nothing, or a hand fix per character.
   - **Ruled 2026-10-12:** accepted as is (Global Constraints, "Accepted as they are").

18. **Taking a character or object out of a holder that does not list it** (Task 14 fix round 1, handler.c `char_from_room`, `obj_from_char`, `obj_from_room`, `obj_from_obj`).
   - Stock logs a bug when the thing is not where it should be. `char_from_room` (1331, 1362) and `obj_from_char` (1483, 1508) then carry on: the pointers are cleared, and obj_from_char still takes the object's number and weight off the carrier. `obj_from_room` (1731, 1758) and `obj_from_obj` (1822, 1845) return at once.
   - The port's holders differ on this invalid state. `Room.get` (both branches) and `Items.get` raise KeyError, and nothing changes. `Living.get` for an object it does not carry returns None quietly, with no bug line and no change to the carry totals. Normal play never reaches these paths: every caller takes a thing out of its own holder.
   - Why it was not fixed: the raise is how a broken invariant reaches `boundary.guard` and Discord. Turning it into a quiet log line could hide a real bug in live play. Matching stock is the owner's call.
   - Decide: keep the raises (and list them in the Global Constraints), or log stock's bug line and do what stock does next.
   - Size: about 25 lines in handler_room.py, handler_item.py and living.py, plus 4 tests.
   - **Ruled 2026-10-12:** kept as port design (Global Constraints, "Kept as port design": a broken holder invariant raises, so it reaches Discord).

## Found by the db.c audit (Task 16)

19. **The "stroke" and "conspire" socials read "# " as a line** (Task 16, db2.c `load_socials`; an owner decision about stock data).
   - In stock social.are, the stroke social's eighth line is "# " (with a trailing blank). load_socials ends a social on a line that is exactly "#", so stock reads "# " as others_auto: when a character strokes itself, the others in the room see "# ".
   - The conspire social (social.are 2067-2075, found in the final fix wave) has the same "# " at 2075, and it also has no "char not found" line, so its lines are shifted by one. Stock reads "Even you conspire against yourself." as char_not_found (so "conspire nobody" shows it), "$n is paranoid enough to distrust even $mself." as char_auto (so the actor sees that line about itself), and "# " as others_auto.
   - So there are 2 classes of glitch: "# " read as others_auto (stroke and conspire), and lines shifted by one (conspire).
   - The old converter stripped the blank, so the port read "#" and left others_auto empty. Task 16 wrote the stock strings back (commit 73d9397), so the port now reads both socials as stock does. Test `test_social_strings_are_as_fread_string_eol_reads_them`.
   - Decide: keep stock's data, or blank others_auto for both and move conspire's two self lines to char_auto and others_auto (and list it in the Global Constraints).
   - Size: four fields in src/areas/_global/socials.json, plus that test.
   - **Ruled 2026-10-12, done in wave 4 Task 2 (commit f8b1cdd):** others_auto blanked for both; conspire's two self-target lines moved to char_auto and others_auto, the fields `check_social` (interp.c 595-596) actually reads, leaving char_not_found (a dead field) blank. Inverts Task 16's pin; the test is renamed `test_social_strings_are_as_the_owner_ruled`.

## Found by the save.c and recycle.c audit (Task 17)

20. **The god file an immortal's save writes** (Task 17, save.c `save_char_obj` 117-134).
   - Stock writes `GOD_DIR/<Name>` on each save of an immortal: one line, `Lev %2d Trust %2d  %s%s` (level, trust, name, title). Nothing in stock reads it; it is for tools outside the game.
   - The port has no GOD_DIR and writes no such file.
   - Decide: add it (a new data folder on the live server, and a test redirect like PLAYER_DIR's), or leave it out and list it in the Global Constraints.
   - Size: about 10 lines in handler_pc.py, a settings entry, a conftest redirect and a test.
   - **Ruled 2026-10-12:** kept as port design (Global Constraints, "Kept as port design": no GOD_DIR file).

21. **An object's field that matches its index is not saved** (Task 17, save.c `fwrite_obj` 433-467 and `fread_obj` 1375).
   - Stock writes Name, ShD, Desc, ExtF, WeaF, Ityp, Wt, Lev and Val only when they differ from the object's index. fread_obj starts from create_object, so every field that was not written comes from the index as it is at load time. A fix to an area's object (like Task 16's data fixes) reaches every carried copy whose field still matched the old index.
   - The port writes every field and reads it back, so a carried object keeps the values it was made with. Task 17 matched the fields stock never writes (owner, material) and Cond (a condition equal to the index's reads back as 0).
   - The same holds for the copy of the index's extra descriptions that the port keeps at the tail of each object's list (Task 13): a pfile keeps the copy it saved.
   - Fix: in a pfile, write those fields only when they differ from the index, and fill the missing ones from the index at load (create_object's values: a LIGHT's 999 is -1). An object saved before the change holds every field, so it keeps its values.
   - Size: about 80 lines in handler_item.py (`save` and `_read_from_pfile`), plus tests.
   - **Done in wave 4 Task 5 (commit 595ccbe):** `handler_item._drop_index_fields` leaves out `name`, `short_descr`, `description`, `item_type`, `weight`, `level` and `value` when each equals `object_creator.index_fields(index)` (create_object(index, -1)). ExtF and WeaF are written as stock bits (`extra_flags`, `wear_flags`) when they differ; the port's `flags` key is written only when those bits cannot rebuild the object's flag names. `_read_from_pfile` fills each missing field from the index at load. A key in the file always wins, so every pfile written before this keeps its values (tested on both Task 3 fixtures with every index field changed). Rolling back to a build older than 595ccbe would load the left-out fields as blanks, so pfiles saved by this code need this code or newer.
   - **Extra descriptions, done in wave 4 Task 5 fix round 1 (commit 2c6fe5a):** fwrite_obj writes only obj->extra_descr (save.c 520-524), and look reads the index's list live (act_info.c 1121 and 1130, 1153 and 1161). A pfile now saves only the object's own head, with an `"ed_own_only"` marker, and a load adds fresh copies of the index's list as it is then, so an area text fix reaches every carried copy. An old file (no marker) whose tail keywords match the index's has its saved copy replaced once. When they do not match (an area renamed a keyword), the copy cannot be told from own entries: the load keeps them all in the file's order, adds no copy, and logs a warning, and the save writes the whole list unmarked, so each load decides the same way. (Fix round 2, commit 91c03f0: round 1 reversed that list, and an own entry whose keyword is the index's could then land last and be dropped by the next save as if it were the copy.) (Fix round 3, commit cce59b3, controller ruling: when entries come before the candidate tail, the tail is the copy only if its text also matches the index's current text after rstrip; a list that is only the tail keeps the keyword-only rule. This keeps an own entry with the index's keyword that master 6df7696's loader left last, after a stale entry. `clone_item` copies a list that cannot be split in its own order. Cost, accepted: an old file with own entries and an out-of-date copy warns instead of being refreshed. Operator note: wave-5 backlog, "Data" item 1.) One shared helper, `handler_item.split_index_tail`, finds the tail for the save, the load, `clone_item` and `do_ostat`.

22. **The 16 KB cap on built-up output** (Task 17, recycle.c `add_buf` 589-627 and `get_size` 509-520).
   - Stock builds long output in a BUFFER that grows through 16, 32, ... 16384 bytes. Past 16384, add_buf logs "buffer overflow past size %d", keeps what it has, and refuses every later add. The callers include the note list, owhere and mwhere, the skill and spell lists, the ban list, the play list, and the replay buffer of tells received while away.
   - The port builds the same output in Python strings and lists with no cap. A very long list prints whole, and the replay buffer keeps every tell.
   - Decide: copy the cap (a small Buffer helper, used at each add_buf site in 8 modules), or keep the port's whole output and list it in the Global Constraints.
   - Size: about 40 lines for the helper, about 20 call sites, plus tests.
   - **Ruled 2026-10-12:** kept as port design (Global Constraints, "Kept as port design": no 16 KB add_buf cap).

23. **Pfiles saved before Task 17 hold trust 1** (Task 17, recycle.c `new_char`; an owner decision about saved data).
   - The port's Pc constructor set trust 1 (stock new_char leaves 0, so get_trust is the level). Every character made through the nanny before commit a50a337 saved trust 1, and get_trust returns it at every level. `score` shows "You are trusted at level 1.", and an immortal's wizinvis or incog level of 2 or more hides the immortal from these characters even when they are above that level.
   - New characters now start at 0. A saved trust is kept as it is (stock reads Tru back as written).
   - Decide: repair them once (on load, a saved trust of 1 on a character above level 1 becomes 0), or leave them.
   - Size: 3 lines in `Pc.__init__`'s load path plus a test, or a one-off script over the pfiles.
   - **Ruled 2026-10-12: repaired once on load** (Task 3, `Pc._repair_wave4`, keyed by the new `"repairs": ["wave4"]` pfile marker).

## Found by the skills.c, healer.c, scan.c, flags.c, interp.c, lookup.c, tables.c, alias.c and comm.c audit (Task 18)

24. **"Huh? 'x' is not a valid command."** (Task 18, interp.c `interpret`; an owner decision).
   - Stock prints "Huh?" for a word that is no command and no social (interp.c 457).
   - The port's `settings.DETAILED_INVALID_COMMANDS` (settings.py:79) is True, so a player sees "Huh? 'x' is not a valid command." instead. That text has no newline, so the prompt's blank line follows it directly. The code carries a TODO for a closest-command hint.
   - Task 18 kept the toggle. It applies to players only; a mob always gets "Huh?". With the toggle off, a player gets stock's "Huh?" (test `test_an_unknown_command_says_huh_with_detailed_invalid_commands_off`).
   - Decide: keep the detailed text (and add the missing newline), or set the default to False for stock text.
   - Size: one line in settings.py (or one "\n" in handler_pc.py), plus any test that matches the detailed text.
   - **Ruled 2026-10-12, done in wave 4 Task 2 (commit f8b1cdd):** `DETAILED_INVALID_COMMANDS` defaults False. Stock's "Huh?" is the default; the owner can turn the detailed text back on.

25. **A prompt's "%e" in a room with no exit shows "none"** (Task 18, comm.c `bust_a_prompt`; an owner decision).
   - Stock (comm.c 1372-1373) does `strcat(buf, "none")`. buf is the prompt being built, and its end is past `point`, the end of what is printed. So stock shows nothing for "%e" when no exit is open. It is a stock bug: the intent was `strcat(doors, "none")`.
   - The port shows "none", as it always has. Task 18 kept it, as items 11-14 kept the port's fix of a stock bug. Test `test_prompt_exits_with_no_exit_show_none`.
   - Decide: keep "none" (and list it in the Global Constraints), or show nothing for stock behavior.
   - Size: one line in comm.py (`_prompt_exits`), plus that test.
   - **Ruled 2026-10-12:** kept as port design (Global Constraints, "Stock bugs the port fixes").

26. **An IAC GA after every custom prompt** (Task 18, comm.c `process_output`; an owner decision).
   - Stock writes go_ahead_str (IAC GA) after the prompt only when the player has COMM_TELNET_GA (comm.c 1277-1278). No stock command sets that flag; only `flag char <name> comm telnet_ga` does. So stock sends no GA.
   - The port sends IAC GA after every custom prompt (bust_a_prompt), for every player, and never after the default prompt or the AFK prompt. It comes from the original port. MUD clients use GA to find the prompt, so turning it off may change what players' clients show.
   - Decide: keep it (and list it in the Global Constraints, perhaps after the default and AFK prompts too), or send it only for COMM_TELNET_GA, from process_output, as stock does.
   - Size: about 5 lines in comm.py, plus a test.
   - **Ruled 2026-10-12, done in wave 4 Task 4 (commit 3f0c72b):** process_output sends IAC GA after the prompt (or the blank line where it would be) only for COMM_TELNET_GA, as stock does; bust_a_prompt sends none. Test `test_ga_only_with_comm_telnet_ga` (tests/gameplay/test_wave4_network.py).

27. **Every second page of paged text is one line short in stock** (Task 18, comm.c `show_string`; a port difference, ruled in Task 18 fix round 1).
   - Stock show_string counts "\n\r" pairs with a toggle. A page that ends on its line limit stops between the "\n" and the "\r", and the next page starts with that "\r", which counts as a line. So stock pages are N, N-1, N, N-1, ... lines (with `scroll 10`: 8, 7, 8, 7).
   - The quirk comes from "\n\r", and wave 2 made even pages a deliberate port difference. Task 18 first copied the quirk (972b72c); fix round 1 put even pages back. Every port page is ch.lines lines. Tests `test_every_page_has_the_same_number_of_lines` and test_help_paging.py.
   - Nothing to decide unless the owner wants stock's pages; then about 20 lines in comm.py (`show_string`). List it in the Global Constraints with the other paging rules.
   - **Ruled 2026-10-12:** kept as port design (Global Constraints, "Owner-approved deliberate differences, kept from earlier waves": paged text keeps even pages).

28. **Should an old character whose name stock refuses still log in?** (Task 18, comm.c `check_parse_name`; an owner decision about saved characters.)
   - Task 18 ported stock check_parse_name (972b72c). It refuses a name any mob answers to (is_name on every mob's keywords, so "Guard", and short names like "Al" that start a mob keyword), "Rom" (a clan), any name that starts "Alan" or ends "alander" (but not "Alander" itself), letters outside ASCII, and two capitals in a row. The port refused none of these.
   - Stock checks the name at every login, before it reads the pfile. Fix round 1 applies it to NEW names only: a name whose pfile exists still logs in when it passes the rules the port used before Task 18 (2-12 letters, str.isalpha, not only i and l, not one of ten reserved names), so no player is locked out. The local pfiles are not affected (Bub, Ztestchar; Smoke164 and Smoke165 hold digits, which both rule sets refuse); the live server's pfiles were not checked. Tests `test_a_new_name_stock_refuses_is_refused`, `test_an_existing_pfile_with_a_name_stock_refuses_still_logs_in`.
   - Decide: keep it for new names only (and list that in the Global Constraints), or enforce stock at every login (after renaming any such character by hand).
   - Size: about 5 lines in nanny.py `con_get_name`, plus those tests.
   - **Ruled 2026-10-12:** accepted as is (Global Constraints, "Accepted as they are": check_parse_name applies to new names only).

33. **Login input is not filtered** (Task 18 fix round 1, comm.c `read_from_buffer`; an owner decision, a stopgap now; numbered by arrival).
   - Stock read_from_buffer runs the same way in every connection state: it drops letters outside ASCII and control characters, and a line that starts with "!" becomes the last line typed. At the password prompt that last line is the name.
   - Before Task 18 the port did none of this. So a password made before then that starts with "!" or holds a letter outside ASCII ("pässword") could not be typed after 972b72c, and neither could an old name outside ASCII (item 28 lets such a name log in).
   - The stopgap: at the name prompt and the three password prompts (old, new, confirm), read_from_buffer skips the ASCII filter, backspace and "!", and the line does not become the last line (so a later "!" never replays a password). It still cuts a line past 254 characters (MAX_INPUT_LENGTH - 2) and writes "Line too long.", as stock does in every state (final fix wave). Tests `test_a_password_with_a_bang_or_a_letter_outside_ascii_still_logs_in`, `test_a_line_too_long_is_cut_at_the_name_prompt`, `test_a_line_too_long_is_cut_at_the_password_prompts`.
   - Decide: keep the stopgap (and list it in the Global Constraints), or run stock's filter there too once no pfile holds such a password or name. A password cannot be read back from its hash, so finding those players needs a forced password change or a login-time notice.
   - Size: remove about 3 lines in comm.py (`_at_login_prompt`'s use), plus those tests.
   - **Ruled 2026-10-12:** accepted as is (Global Constraints, "Accepted as they are": the password-prompt input stopgap).

34. **Aliases past the fifth are dropped for good** (Task 18 fix round 1, merc.h MAX_ALIAS; an owner decision about saved data; numbered by arrival).
   - Stock MAX_ALIAS is 5; the port's was 10. Task 18 set 5 (c237b62). The pfile reader keeps the first five, as stock fread_char does, and the next save writes only those, so a live player's sixth to tenth aliases are gone after one login and save.
   - Decide: keep 5 (and tell the players), keep 10 for every player (and list it in the Global Constraints), or keep a pfile's extra aliases unused until the player removes some.
   - Size: one line in merc.py, or about 10 lines in handler_pc.py and do_alias.py, plus tests.
   - **Ruled 2026-10-12:** accepted as is (Global Constraints, "Accepted as they are": aliases past the fifth are dropped).

29. **Line endings and spaces in player input** (Task 18, comm.c `read_from_buffer`; an owner decision about the network layer).
   - miniboa (telnet.py `socket_recv`) ends a line only at "\n", and strips spaces from both ends of every line.
   - Stock ends a line at "\n" or "\r", so a client that sends only CR works; it skips every newline character in a row, so "\r\n\r\n" sent together is one line; and it keeps the spaces (nanny strips leading spaces, interpret strips them before the command word, but "say hi   " keeps its trailing spaces).
   - Task 18 ported the rest of read_from_buffer (commit 972b72c): printable ASCII only, backspace, "Line too long.", the spam count and "!".
   - Decide: copy stock's line ends and spaces, or keep miniboa's. Stripping changes what a password must be typed as, so a change could lock out a player whose password ends in a space.
   - Size: about 15 lines in telnet.py, plus tests.
   - **Ruled 2026-10-12, done in wave 4 Task 4 (commit 3f0c72b):** telnet.py ends a line at CR or LF, skips the line ends right after it while the line waits to run (a NUL after a line end too: telnet's CR NUL), and keeps the spaces. Nanny skips leading spaces (comm.c 1554-1555). The old-password check tries the typed line, then the line stripped, so a password made while miniboa stripped every line still works. Tests in tests/gameplay/test_wave4_network.py.

30. **No "PUT A LID ON IT" for a flood of input** (Task 18, comm.c `read_from_descriptor` 1038-1047).
   - Stock reads input into a 1024-byte buffer. When it is full (1014 bytes not yet run) and more input arrives, stock logs "<host> input overflow!", writes "\n\r*** PUT A LID ON IT!!! ***\n\r" and closes the connection. Stock reads only as much as fits, so a long paste waits in the socket and is safe; a single line over 1014 bytes, or a flood while lagged, is not.
   - miniboa reads 2048 bytes at a time and queues every line with no limit.
   - Fix: cap the bytes miniboa holds (the partial line plus the queued lines) and copy stock's kick. Copy stock's backpressure too (stop reading while the queue is full), or a long paste is kicked where stock would not kick it.
   - Size: about 30 lines in telnet.py and comm.py, plus tests.
   - **Ruled 2026-10-12, done in wave 4 Task 4 (commit 3f0c72b; fix round 1):** a client holds at most 1014 unread bytes and reads only what fits, so the rest of a paste waits in the socket (backpressure). As in stock, the cap is checked as each input pass leaves it: if it is still full (a line over 1014 bytes, or a flood while lagged) and more input comes, the client gets the stock kick: "<host> input overflow!", "*** PUT A LID ON IT!!! ***", then the close, which saves a playing character first (comm.c 742-743). The polls between pulses never kick on their own, so an unlagged paste runs every line. Tests `test_a_5kb_paste_runs_every_line_without_a_kick`, `test_a_single_2kb_line_kicks_with_put_a_lid_on_it`, `test_a_lagged_player_with_a_full_inbuf_is_kicked_when_more_comes`, `test_a_full_inbuf_with_no_more_input_waits_out_the_lag`.
   - Stock bug the port fixes: once the inbuf is full, stock's read loop asks read() for 0 bytes, gets 0, and closes the socket as end of file, with no "PUT A LID" text (comm.c 1073-1084). So literal stock drops a fast 5 KB paste whenever byte 1014 is not a line end. The port does not copy it.

31. **No 32000-byte limit on one pass's output** (Task 18, comm.c `write_to_buffer` 1483-1495).
   - Stock doubles a descriptor's output buffer as needed, up to 32000 bytes. Past that it logs "Buffer overflow. Closing." and closes the connection.
   - The port's send buffer has no limit.
   - Decide it with item 22 (the 16 KB add_buf cap): copy the limit, or keep the port's unlimited output (and list it in the Global Constraints).
   - Size: about 10 lines in comm.py `write_to_buffer`, plus a test.
   - **Ruled 2026-10-12:** kept as port design (Global Constraints, "Kept as port design": no 32000-byte output close).

32. **A lagged player's next command is not held back** (Task 18, found in comm.c `game_loop_unix` 750-754; outside Task 18's rows, so not fixed). PRIORITY.
   - Stock skips a descriptor's input while `d->character->wait > 0` (and counts the wait down). So after bash, kick, a spell or any WAIT_STATE, the next command waits for the lag.
   - The port counts wait down in update_handler (update.py:965-972), but `comm.process_input` never checks it. A lagged player's next line runs at once, so skill and spell lag does nothing. Probe: with `ch.wait = 12`, "say lagged" ran at once and wait stayed 12.
   - Fix: in `process_input`, leave the line queued while `d.character.wait > 0`.
   - Size: about 3 lines in comm.py, plus a test through process_input.
   - **Partly fixed in the final fix wave** (commit 62a2c06): process_input leaves the line queued while `d.character.wait > 0` (the pager's input too, as in stock), and runs it once wait reaches 0. Test `test_a_lagged_players_next_line_waits_for_the_lag` (bash, then kick, through a real TelnetClient).
   - The held line still runs 1 to 2 pulses early. See item 37.
   - **Fixed in wave 4 Task 1 (commit e13eafa).** The input pass runs once per pulse and counts wait down before the hold check, as stock does. See item 37.

## From the wave 3 final fix wave

35. **Pets saved before Task 16 keep their old, weak stats** (Task 16 data fixes, save.c `fwrite_pet` / `fread_pet`; an owner decision about saved data).
   - Task 16 fixed two old-loader data bugs in every mob index: armor was a tenth of stock (db2.c 263-266 multiply by 10), and 893 mobs carried ACT_CLERIC (bit Q, left over from the Pc default PLR_NOSUMMON).
   - A pet saved in a pfile before that keeps both. pet_persist saves the pet's armor every time, and its act whenever it differs from the index (as stock fwrite_pet does), so restore_pet puts the old armor (1/10 of stock) and the leaked ACT_CLERIC back on the rebuilt pet.
   - Decide: accept it (the pet keeps those stats until it dies or is replaced), or run an optional one-time pfile pass that, for each saved pet, multiplies a pre-Task-16 armor by 10 and clears ACT_CLERIC when the index does not have it.
   - Size: nothing, or a one-off script over the pfiles, about 30 lines, plus a test.
   - **Ruled 2026-10-12: repaired once on load** (Task 3, `pet_persist.repair_old_pet`, called from `Pc._repair_wave4`).

36. **Pfiles saved before 57f8219 keep the [48, 48, 48, 0] condition order** (Task 17, save.c `fread_char` "Cnd"; an owner decision about saved data).
   - Stock's condition indexes are DRUNK 0, FULL 1, THIRST 2, HUNGER 3, and a new character starts with [0, 48, 48, 48]. The port once made new characters with [48, 48, 48, 0]: drunk 48 and hunger 0.
   - New characters now start right, but a pfile saved before 57f8219 still holds the old order, and the load reads it as written (as stock reads "Cnd"). Such a character logs in drunk and starving; both wear off with play. The local pfiles Bub, Smoke165 and Ztestchar are such; the live server's pfiles were not checked.
   - Decide: leave them (it wears off), or repair them once (a pfile whose condition is exactly [48, 48, 48, 0] becomes [0, 48, 48, 48], on load or by a one-off script).
   - Size: 3 lines in the Pc load path plus a test, or a one-off script; or nothing.
   - **Ruled 2026-10-12: repaired once on load** (Task 3, `Pc._repair_wave4`). The real pfiles Bub, Smoke165 and Ztestchar get the fix the next time they load.

## From the wave 3 final re-review (PRIORITY: do these first)

The final re-review found these after the one allowed fix wave. They are small. None of them blocks the local merge.

37. **A lagged command runs 1 to 2 pulses early** (comm.py `process_input`, update.py 965-972; stock comm.c `game_loop_unix` 735-770). PRIORITY.
   - Stock runs one input pass per pulse. In that pass it counts wait down and then skips the line. So WAIT_STATE(n) holds the next line for n pulses, and the line runs in pulse n+1.
   - The port counts wait down in `update_handler`, after `process_input` in the same pass. The port also runs `process_input` on every loop pass, about 5 times per pulse (the poll timeout is 0.05 s). So a held line runs at the first pass after the pulse that took wait to 0.
   - Probe in real loop order: bash in pass 0, kick in pass 24 (stock: 25), say in pass 36 (stock: 38). Each lagged command comes 0.25 to 0.5 s early. A 12-beat skill runs about 8 to 15% faster than in stock.
   - The same loop shape lets an unlagged player run about 20 lines a second. Stock runs at most 4 (one line per descriptor per pulse). Speedwalking and command spam are 5 times faster than stock.
   - Fix: run the descriptor input pass once per pulse, and move the descriptor wait and daze countdown from `update_handler` into it, before the hold check, as stock does. Keep `server.poll()` on every pass so sockets stay responsive.
   - Test: alternate `process_input` and one pulse, as the real loop does. Expect the kick in pass 25. Also test that two queued lines from one player run in two different pulses.
   - **Fixed in wave 4 Task 1 (commit e13eafa).** `comm.game_pulse()` is one stock pass: the input pass (with the daze and wait countdown), `update.pulse_once()`, then the output pass. `game_loop` polls on every pass and runs one `game_pulse()` per due pulse. Tests in `tests/gameplay/test_game_pulse.py`: bash in pass 0, kick in pass 25, say in pass 38; one line per player per pulse; 30 players with 5 lines each finish in 5 pulses.
38. **The lag test passes only by luck** (tests/gameplay/test_audit_interp.py 1327-1330).
   - Its comment says the bash chance is above 100. It is not: over 300 seeds, bash landed only 79% of the time. It passes because of the per-test nodeid seed.
   - Under 2 of 4 salted seeds it failed with "You fall flat on your face!".
   - Fix: force the roll (monkeypatch `number_percent`), or make the chance really go above 100.
   - **Fixed in wave 4 Task 1 (commit e13eafa).** The test forces the bash roll (`game_utils.number_range(1, 100)`, which do_bash reads) and runs `comm.game_pulse()`.
39. **Parallel test runs (`pytest -n`) crash** (conftest.py 256).
   - `BootWorldChangedWarning` lives in the root conftest. The xdist controller rebuilds the warning with `import conftest`, finds tests/conftest.py instead, and raises AttributeError (INTERNALERROR).
   - The smoke test raises this warning on every run, so every full `-n` run crashes. CI does not use `-n`.
   - Reproduce: `uv run pytest --no-cov -n 2 tests/gameplay/test_smoke_all_commands.py tests/gameplay/test_shop.py`.
   - Fix (checked by the reviewer): define the class in tests/gameplay/helpers.py and import it into the root conftest.
   - **Fixed in wave 4 Task 1 (commit 01db0a1).** The reproduce command exits 0 and still shows the warning.
40. **Three PLR_OMNI checks have no test** (do_list.py 84, handler_ch.py 370, do_exits.py 31).
   - The code is correct at all three sites. Reverting any of them leaves the suite green.
   - Fix: a switched mob runs `list` at a shopkeeper, `look` with a resting mob in the room, and `exits` with an exit that leads nowhere.
   - **Fixed in wave 4 Task 1 (commit 913c35a).** Three tests in `tests/gameplay/test_wave3_final_fixes.py`. Each fails when its site's `not ch.is_npc()` gate, or the site, is reverted in memory.
41. **The per-test seed hides lucky tests** (conftest.py `_seed_rng`; a note).
   - `test_audit_update_fuzz.py::test_update_handler_survives_200_pulses_in_a_busy_room` failed under 1 of 4 salts, because `fire_effect` never fired.
   - Fix: add an environment variable that adds a salt to the seed, and run the suite with a few salts now and then.
   - **Fixed in wave 4 Task 1 (commit 01db0a1).** `PYROM_TEST_SEED_SALT` salts the seed (`helpers.seed_digest`). The suite passes under salts a, b, c and d. The fuzz test now pins dragon()'s breath roll; unpinned, 4 of 16 other seeds left an effect unrun.
