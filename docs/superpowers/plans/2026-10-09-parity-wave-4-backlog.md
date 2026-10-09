# Stock ROM Parity — Wave 4 Backlog

Items found during the wave 3 audits (Tasks 6-18) and left for wave 4. The behavioral reference is stock ROM 2.4b6 (`.superpowers/ref/rom24b6/src/`). Each item names the audit that found it.

## Owner decisions

1. **Damage numbers in combat messages** (Task 6, fight.c `dam_message`).
   - `settings.SHOW_DAMAGE_NUMBERS` (settings.py:77) is True. So every damage line ends with ` (N)`, for example "Your slash hits the cityguard. (11)".
   - Stock `dam_message` (fight.c:1967-2079) never shows a number.
   - The toggle came from the original 2014 port (commit 0f6b0e2, "Added a toggle-feature to show damage numbers"). It is not one of the Global Constraints, so it is a divergence, but turning it off changes what every player sees.
   - Decide: keep the numbers, or set the default to False for stock text.
   - Size: one line in settings.py, plus any test that matches a damage line with its number.

4. **The Midgaard wizard's death prog** (Task 6 fix round 1, fight.c `damage`; numbered by arrival, so it sits after Task 7's items 2-3 in number only).
   - Stock `damage` (fight.c:675-988) has no hook between the death wiznet and raw_kill. The port fires the victim's area death prog there (`prog_triggers.fire_death`, fight.py:728-732), the owner's area-prog feature (commit 2bb49fe).
   - The stock world shows it: `src/areas/midgaard/progs.py:27-30` registers `@on_death(mob=3000)` on the Midgaard wizard, which acts "$n whispers, 'The magic... fades...' as $e falls." Stock never prints that line.
   - Decide: keep the prog on a stock mob, move it to a port-only mob, or drop it. The hook itself only matters while some prog uses it.
   - Size: a few lines in progs.py (and its area test), or none.

## Found by the magic.c Part 1 audit (Task 7)

2. **Affect lists are oldest first; stock's are newest first** (Task 7, magic.c enchant spells and identify; the list code is handler.c).
   - Stock `affect_to_char` and `affect_to_obj` (handler.c 1109-1110, 1126-1127) put a new affect at the head of the list. spell_enchant_armor and spell_enchant_weapon (magic.c 2329, 2387, 2522, 2582) also prepend their new affects by hand.
   - The port's `Affects.affect_add` and `Items.affect_add` append, and the enchant spells append to match the port's lists.
   - Where it shows: the order of "Affects ..." lines in identify (and `affects`, `ostat`, `mstat`), and the order check_dispel meets two affects of one spell.
   - Why not fixed in Task 7: changing only the spells would leave each list in mixed order. The fix belongs in handler.c affect_to_char / affect_to_obj (Task 14), and it must keep saved pfile affect order loading the same way.
   - Size: about 20 lines in handler code, plus tests; check the pfile round trip.
3. **Index affects load in file order; stock loads them in reverse** (Task 7, seen in identify; the loader is db2.c / db.c).
   - Stock load_objects (db2.c 474-475 and 509-510; the old format in db.c 672-673) puts each `A` and `F` affect at the head of `pObjIndex->affected`, so an index's affects run in reverse file order. identify (magic.c 3359) and enchant (2244, 2423) walk that list.
   - The port's item templates keep file order, so identify prints an item's index affects in the opposite order from stock.
   - Size: one line in the JSON area loader (reverse the list), plus a test; owner: the db.c audit (Task 16).

## Found by the magic.c Part 2 audit (Task 8)

5. **A weapon's flags live in two places, and `IS_WEAPON_STAT` reads the stale one** (Task 8, magic.c spell_poison; the helper is merc.h `IS_WEAPON_STAT`, and the affect code is handler.c).
   - Stock keeps one set of weapon flags: the bits in `value[4]`. `affect_to_obj` and `affect_remove_obj` (handler.c) set and clear those bits for a `TO_WEAPON` affect, and `IS_WEAPON_STAT` reads them.
   - The port loads both `value[4]` (the area file's bits) and `item.flags` (the same flags as names; they agree at load for all 262 area weapons). At run time, `Items.affect_add` and `affect_remove` change only `item.flags`, and fight.py reads only `item.flags`. So `value[4]` goes stale as soon as a weapon is poisoned or enchanted by an affect.
   - `state_checks.IS_WEAPON_STAT` still reads `value[4]`. Task 8 moved spell_poison to `item.flags` (9a8af67). The one reader left is `do_envenom.py:74` (`WEAPON_POISON`), so a weapon can be envenomed twice. That command belongs to the act_obj.c audit (Task 10); if Task 10 has not fixed it, it is open here.
   - Fix: make `IS_WEAPON_STAT` read `item.flags` (map the bit to its flag name), or keep `value[4]` in step inside `Items.affect_add` / `affect_remove`. Check that pfile save and load keep one answer.
   - Size: about 15 lines plus a test (envenom twice; a flaming affect blocks envenom).
