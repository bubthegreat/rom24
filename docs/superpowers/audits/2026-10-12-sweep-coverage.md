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
| spells | every spell in stock's skill_table that a mage or cleric knows at levels 10, 30 and 51 (34, 83 and 94 of its 97 spells), in stock order, cast by a level-L mage or cleric with the skill at 100: TAR_CHAR_OFFENSIVE at a mob, at another player (is_safe refusal), at self and at nobody; TAR_CHAR_DEFENSIVE at self, another player and a mob; TAR_CHAR_SELF at self and at another (refusal); TAR_OBJ_INV at objects of the right and wrong type and at nothing; TAR_OBJ_CHAR_* at characters and an object; TAR_IGNORE with its argument. The mob is Midgaard's beggar (a plain human) at the caster's level, so saves go both ways. Set-ups: cures after the matching affliction; cancellation and dispel magic after four buffs; dispel evil/good and ray of truth at an evil, good and neutral mob, and dispel evil/good and harm at a 100-hit-point mob (the UMAX double roll, magic.c 1970-1973, 2001-2004, 2965); demonfire by an evil and a neutral caster; heat metal at a mob wielding metal; calm in a fight; gate, summon, portal and nexus at a kitten in another room (portal and nexus with and without a warp stone); teleport and word of recall. Mud school's monster for IMM_CHARM, IMM_SUMMON and VULN_MAGIC. Casts in a fight the mob started (no target; a standing-only spell). Failed casts at 40% (lost concentration, check_improve). The three spells only an immortal knows (change sex, general purpose, high explosive) by a level-53 caster. Each cast reseeded, waited out and rngchecked, then `stat char` (caster, target player, mob) and `stat obj` (the object) compare the state it left | Task 13 | spells_10, spells_30, spells_51 reports |
| char_update | plague and poison ticks: damage, "writhes in agony", "shivers and suffers", the plague's spread, on a mob and on the caster, six ticks with an rngcheck every 20 passes | Task 13 | spells_30 and spells_51 reports |
| skills | backstab, bash, berserk (out of and in a fight), dirt, disarm (armed and unarmed mob), envenom (food, weapon, wrong type), kick, rescue (grouped), trip, hide, sneak, steal (gold and an item, awake and asleep, by a clan thief, and at a player), pick (a locked box), peek (`look <player>`), haggle (buy, buy N*item, sell and value in the grocer's shop), recall (out of and in a fight), zap, brandish, recite, at levels 10, 30 and 51 by a thief and a warrior with every skill at 100, each seeded, waited out, rngchecked and followed by `stat char`; fast healing and meditation in hit_gain and mana_gain for two ticks | Task 13 | skills report |
| immortal commands | every cmd_table entry above LEVEL_HERO in stock interp.c (67 names) with its usual argument forms (none, a player, a mob, an object, a room, `all`, a higher trust, bad input): wizhelp, imotd; stat, vnum, owhere, mwhere, memory, sockets; wiznet (options, events, secure log lines); holylight, incognito and wizinvis seen by a mortal in the room and the next room; poofin, poofout, goto (seen and wizinvis), violate and at with a private room; return, prefix, prefi, smote (a name cut short at the end); advance up and down, trust, restore, freeze, log, noemote, noshout, notell, nochannels, pardon after `flag`; snoop (snooper lines, Busy already, No snoop loops), protect; force (all, players, gods, a player, a mob, delete); transfer and teleport (all, a room, out of a fight); peace (a fight, an aggressive mob); sla, slay (mob, mortal, god); deny, disconnect, and commands on a link-dead player; load, clone (recursive, and obj_check at trust 55), purge; set with every mset, oset, rset and sset field and range; string; flag (every field and operator); echo, gecho, zecho, pecho with trust prefixes; dump, guild, penalty; wizlock, newlock; ban, permban, allow; reboo, shutdow; shutdown and reboot as scenario-final steps (s.final), reboot while an imp is switched | Task 16 | imm_info, imm_punish, imm_world, imm_switch, imm_server, imm_reboot reports |
| communication | channels, tells, yell, shout, immtalk and casts from a switched immortal (d->original: the listener test reads the player's own flags); tells to an NPC with a link from its room and from afar; a tell kept for the linkless body, replayed after `return` | Task 16 | imm_switch report |

## Not exercised yet (owner)

| Area | Path | Owner |
|---|---|---|
| mobile_update | spec_fun action branches other than adept and mayor (guard, janitor, fido, thief, executioner, nasty, cast_mage/cleric/undead, dragon breaths) | Task 14 (fights, criminals, corpses) and Task 15 (thief near a mortal, janitor/fido) |
| mobile_update | charmed skip; ACT_UPDATE_ALWAYS (no stock mob has it) | Task 15 (pets / charm) |
| aggr_update | victim pick `number_range(0, count)` and the attack | Task 14 |
| char_update | NPC out of zone "wanders on home"; POS_STUNNED update_pos; incap/mortal damage | Task 14 |
| char_update | autoquit (timer > 30) | Task 11 |
| obj_update | item types other than food: fountain, corpses (NPC and PC), potion, portal, container contents spill, pit, shopkeeper-carried silver | Task 15 (Task 14 for corpses) |
| weather_update | "sky is getting cloudy", "starts to rain", "Lightning flashes in the sky"; hour 19 and 20 messages | Task 17 (a long idle run with an epoch that covers 19:00-21:00) |
| area_update | reset with a player present (age >= 15); empty area at age >= 31 | Task 11 (player present) and Task 17 (age 31) |
| song_update | songs and the jukebox | Task 17 |
| violence_update | everything | Task 14 |
| help | the pager on long helps (the help sweep pages off; paged text keeps even pages by ruling); help during creation (race help, group help) | Task 11 (creation) |
| immortal commands | the port's ban extras ("That would ban your own connection.", the shared-address warning, ban.py's check_ban matching fixes) and a login refused by a ban (stock's host is "localhost", the port's the IP) | owner ruling (Task 16 report, concern 4) |
| immortal commands | `sockets` while a connection is at the name or password prompt (the port's CharDummy path); `at <room> quit` | none yet |
| communication | doubled brackets in player text outside act's $t/$T (titles, prompt, notes, descriptions, echo) | wave-5 backlog, Text item 1 |
| spells | call lightning's damage path: it needs an outdoor room in bad weather, and every sweep's sky stayed clear ("You need bad weather.") | Task 17 (a long idle run that reaches rain) |
| spells | casts by NPCs (spec_cast_mage, spec_cast_cleric, spec_cast_undead, dragon breaths) and by charmed characters | Task 14 (spec_fun casters in fights) |
| skills | pick on a door, pickproof doors; haggle in every shop | Task 15 |
| skills | the passive combat skills (dodge, parry, shield block, enhanced damage, second and third attack, hand to hand, weapon skills) beyond the rounds the sweeps' fights reach before `peace` | Task 14 |

## Check strength

An rngcheck compares RNG call counts. A single extra draw in mobile_update can be absorbed within the same pulse (in 2 of 5 planted drifts, no mob moved differently and no check fired). A systematic bug fires on every pulse and is caught. For an exact check, a call-site trace comparison (shim plus port wrapper; see the Task 10 review tools) pairs every stock call site with exactly one port call site.
