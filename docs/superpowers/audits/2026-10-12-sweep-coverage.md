# Wave 4 differential sweeps — coverage ledger

This file tracks which stock code paths the lockstep sweeps have actually run, so that a later wave does not assume a path was checked when it was not. Each row that a sweep has not yet exercised names the sweep that owns it. Update a row when a sweep exercises it, and add the report's evidence.

Evidence for Task 10 comes from its opus review: independent call-site traces, plus planted drifts that each showed DRIFT START at the exact step whenever they changed the RNG count or the world.

## Exercised so far

| Area | Path | Sweep | Evidence |
|---|---|---|---|
| boot | area load, every reset, create_mobile/object RNG (incl. the UMIN/UMAX double roll) | Task 9 | boot rngcheck 52369/52369 |
| world | every room (look, exits, rstat), mob (load, mstat), object (load, ostat), every room/object extra description and mob description | Task 9 | census_* reports |
| mobile_update | empty-area skip, spec_fun dispatch (adept, mayor), shop gold, scavenge roll, wander and doors | Task 10 | idle traces, 1421-room census after idle |
| aggr_update | immortal skip; aggressor tests + number_bits(1) | Task 10 | idle_mortal traces |
| char_update | PC regen, light burn-down, idle timer / void / return, conditions, affect tick and wear-off | Task 10 | idle_mortal report |
| obj_update | object affects, timer decay (food) | Task 10 | idle_mortal |
| weather_update | pressure change; "rain stopped", "lightning has stopped", "clouds disappear"; hour 5 and 6 messages | Task 10 | idle |
| area_update | school reset every 2 area pulses; reset after the player leaves (nplayer 0, age >= 3) | Task 10 | idle census |
| help | every help stock loads (help.are, group.are, rom.are; 248 entries): `help <word>` for each of the 405 distinct keyword words as the imp, and the first keyword of each of 247 entries as a level-1 mortal (level filter, keyword line); `help` alone; motd, imotd, rules, story, wizlist, credits; the port-only DEBUG, OWHERE and SSET helps, and `help doat` (its help was removed by ruling); a word with no help. Paging off (`scroll 0`) | Task 12 | help_keywords report |
| socials | all 244 socials three ways (no argument, `self`, another player) with a watcher and the imp seeing the others_* lines; not found; six prefixes; actor asleep (snore), victim asleep, resting; noemote; twenty socials at an awake NPC, seeded, so number_bits(4) gives echo, slap and nothing | Task 12 | socials report, rngcheck per 20 socials |
| communication | say, `'`, emote, `,`, pmote (name, name's, names); tell and reply (far, nobody, sleeper, imp to sleeper, deaf, quiet, AFK kept tells, link-dead kept tell then reconnect and replay); yell (same area only) and shout (level 3, wait 12, shouts off, quiet, noshout); gossip, `.`, auction, music, question, answer, quote, grats with toggles and nochannels; clan before and after `guild`; immtalk and `:`; gtell and `;` (group, sleeper, notell, alone); deaf, quiet, afk, replay; `channels` in each state; pose for all four classes and the imp; bracket and brace codes in player text | Task 12 | communication report |

## Not exercised yet (owner)

| Area | Path | Owner |
|---|---|---|
| mobile_update | spec_fun action branches other than adept and mayor (guard, janitor, fido, thief, executioner, nasty, cast_mage/cleric/undead, dragon breaths) | Task 14 (fights, criminals, corpses) and Task 15 (thief near a mortal, janitor/fido) |
| mobile_update | charmed skip; ACT_UPDATE_ALWAYS (no stock mob has it) | Task 15 (pets / charm) |
| aggr_update | victim pick `number_range(0, count)` and the attack | Task 14 |
| char_update | NPC out of zone "wanders on home"; POS_STUNNED update_pos; incap/mortal damage | Task 14 |
| char_update | autoquit (timer > 30) | Task 11 |
| char_update | plague and poison ticks | Task 13 |
| obj_update | item types other than food: fountain, corpses (NPC and PC), potion, portal, container contents spill, pit, shopkeeper-carried silver | Task 15 (Task 14 for corpses) |
| weather_update | "sky is getting cloudy", "starts to rain", "Lightning flashes in the sky"; hour 19 and 20 messages | Task 17 (a long idle run with an epoch that covers 19:00-21:00) |
| area_update | reset with a player present (age >= 15); empty area at age >= 31 | Task 11 (player present) and Task 17 (age 31) |
| song_update | songs and the jukebox | Task 17 |
| violence_update | everything | Task 14 |
| help | the pager on long helps (the help sweep pages off; paged text keeps even pages by ruling); help during creation (race help, group help) | Task 11 (creation) |
| communication | channels and tells from a switched immortal (d->original) and to an NPC with a link | Task 16 |
| communication | doubled brackets in player text outside act's $t/$T (titles, prompt, notes, descriptions, echo) | wave-5 backlog, Text item 1 |

## Check strength

An rngcheck compares RNG call counts. A single extra draw in mobile_update can be absorbed within the same pulse (in 2 of 5 planted drifts, no mob moved differently and no check fired). A systematic bug fires on every pulse and is caught. For an exact check, a call-site trace comparison (shim plus port wrapper; see the Task 10 review tools) pairs every stock call site with exactly one port call site.
