# Stock function inventory

| stock_file | functions | MISSING | AMBIGUOUS |
|---|---|---|---|
| act_comm.c | 40 | 0 | 0 |
| act_enter.c | 2 | 0 | 0 |
| act_info.c | 54 | 1 | 1 |
| act_move.c | 24 | 0 | 0 |
| act_obj.c | 29 | 3 | 0 |
| act_wiz.c | 69 | 2 | 0 |
| alias.c | 4 | 0 | 0 |
| ban.c | 7 | 0 | 0 |
| comm.c | 23 | 14 | 0 |
| const.c | 0 | 0 | 0 |
| db.c | 56 | 33 | 0 |
| db2.c | 3 | 0 | 0 |
| effects.c | 5 | 0 | 0 |
| fight.c | 36 | 0 | 0 |
| flags.c | 1 | 0 | 0 |
| handler.c | 87 | 45 | 2 |
| healer.c | 1 | 0 | 0 |
| interp.c | 9 | 3 | 1 |
| lookup.c | 5 | 5 | 0 |
| magic.c | 105 | 1 | 0 |
| magic2.c | 3 | 0 | 0 |
| music.c | 3 | 0 | 0 |
| note.c | 17 | 4 | 0 |
| recycle.c | 29 | 27 | 0 |
| save.c | 9 | 8 | 0 |
| scan.c | 3 | 1 | 0 |
| skills.c | 14 | 0 | 0 |
| special.c | 25 | 2 | 0 |
| tables.c | 0 | 0 | 0 |
| update.c | 12 | 2 | 0 |

## act_comm.c

MISSING (0): none
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 45 | do_delet | src/packs/core/commands/do_delete.py:66 | command |
| 50 | do_delete | src/packs/core/commands/do_delete.py:15 | command |
| 93 | do_channels | src/packs/core/commands/do_channels.py:11 | command |
| 203 | do_deaf | src/packs/core/commands/do_deaf.py:11 | command |
| 220 | do_quiet | src/packs/core/commands/do_quiet.py:11 | command |
| 236 | do_afk | src/packs/core/commands/do_afk.py:11 | command |
| 250 | do_replay | src/packs/core/commands/do_replay.py:11 | command |
| 269 | do_auction | src/packs/core/commands/do_auction.py:13 | command |
| 324 | do_gossip | src/packs/core/commands/do_gossip.py:14 | command |
| 379 | do_grats | src/packs/core/commands/do_grats.py:13 | command |
| 434 | do_quote | src/packs/core/commands/do_quote.py:14 | command |
| 490 | do_question | src/packs/core/commands/do_question.py:15 | command |
| 545 | do_answer | src/packs/core/commands/do_answer.py:14 | command |
| 600 | do_music | src/packs/core/commands/do_music.py:15 | command |
| 656 | do_clantalk | src/packs/core/commands/do_clantalk.py:14 | command |
| 707 | do_immtalk | src/packs/core/commands/do_immtalk.py:13 | command |
| 746 | do_say | src/packs/core/commands/do_say.py:10 | command |
| 761 | do_shout | src/packs/core/commands/do_shout.py:15 | command |
| 811 | do_tell | src/packs/core/commands/do_tell.py:13 | command |
| 901 | do_reply | src/packs/core/commands/do_reply.py:12 | command |
| 973 | do_yell | src/packs/core/commands/do_yell.py:13 | command |
| 1007 | do_emote | src/packs/core/commands/do_emote.py:11 | command |
| 1027 | do_pmote | src/packs/core/commands/do_pmote.py:66 | command |
| 1346 | do_pose | src/packs/core/commands/do_pose.py:173 | command |
| 1365 | do_bug | src/packs/core/commands/do_bug.py:12 | command |
| 1372 | do_typo | src/packs/core/commands/do_typo.py:12 | command |
| 1379 | do_rent | src/packs/core/commands/do_rent.py:10 | command |
| 1386 | do_qui | src/packs/core/commands/do_quit.py:53 | command |
| 1394 | do_quit | src/packs/core/commands/do_quit.py:13 | command |
| 1449 | do_save | src/packs/core/commands/do_save.py:11 | command |
| 1462 | do_follow | src/packs/core/commands/do_follow.py:14 | command |
| 1516 | add_follower | src/rom24/handler_ch.py:144 | engine |
| 1537 | stop_follower | src/rom24/handler_ch.py:184 | engine |
| 1565 | nuke_pets | src/rom24/handler_ch.py:157 | engine |
| 1583 | die_follower | src/rom24/handler_ch.py:169 | engine |
| 1609 | do_order | src/packs/core/commands/do_order.py:14 | command |
| 1696 | do_group | src/packs/core/commands/do_group.py:14 | command |
| 1787 | do_split | src/packs/core/commands/do_split.py:14 | command |
| 1907 | do_gtell | src/packs/core/commands/do_gtell.py:12 | command |
| 1941 | is_same_group | src/rom24/living.py:36 | engine |

## act_enter.c

MISSING (0): none
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 42 | get_random_room | src/rom24/handler_room.py:358 | engine |
| 64 | do_enter | src/packs/core/commands/do_enter.py:16 | command |

## act_info.c

MISSING (1): format_obj_to_char
AMBIGUOUS (1): check_blind

| stock_line | function | port_location | kind |
|---|---|---|---|
| 87 | format_obj_to_char | MISSING | engine |
| 127 | show_list_to_char | src/rom24/handler_ch.py:218 | engine |
| 243 | show_char_to_char_0 | src/rom24/handler_ch.py:251 | engine |
| 407 | show_char_to_char_1 | src/rom24/handler_ch.py:361 | engine |
| 494 | show_char_to_char | src/rom24/handler_ch.py:423 | engine |
| 522 | check_blind | AMBIGUOUS: src/rom24/living.py:345, src/rom24/state_checks.py:161 | engine |
| 538 | do_scroll | src/packs/core/commands/do_scroll.py:13 | command |
| 586 | do_socials | src/packs/core/commands/do_socials.py:11 | command |
| 611 | do_motd | src/packs/core/commands/do_help.py:15 | command |
| 616 | do_imotd | src/packs/core/commands/do_help.py:15 | command |
| 621 | do_rules | src/packs/core/commands/do_help.py:15 | command |
| 626 | do_story | src/packs/core/commands/do_help.py:15 | command |
| 631 | do_wizlist | src/packs/core/commands/do_help.py:15 | command |
| 639 | do_autolist | src/packs/core/commands/do_autolist.py:11 | command |
| 718 | do_autoassist | src/packs/core/commands/do_autoassist.py:10 | command |
| 735 | do_autoexit | src/packs/core/commands/do_autoexit.py:10 | command |
| 752 | do_autogold | src/packs/core/commands/do_autogold.py:11 | command |
| 769 | do_autoloot | src/packs/core/commands/do_autoloot.py:10 | command |
| 786 | do_autosac | src/packs/core/commands/do_autosac.py:10 | command |
| 803 | do_autosplit | src/packs/core/commands/do_autosplit.py:10 | command |
| 820 | do_brief | src/packs/core/commands/do_brief.py:10 | command |
| 834 | do_compact | src/packs/core/commands/do_compact.py:10 | command |
| 848 | do_show | src/packs/core/commands/do_show.py:10 | command |
| 862 | do_prompt | src/packs/core/commands/do_prompt.py:11 | command |
| 901 | do_combine | src/packs/core/commands/do_combine.py:10 | command |
| 915 | do_noloot | src/packs/core/commands/do_noloot.py:10 | command |
| 932 | do_nofollow | src/packs/core/commands/do_nofollow.py:11 | command |
| 950 | do_nosummon | src/packs/core/commands/do_nosummon.py:11 | command |
| 980 | do_look | src/packs/core/commands/do_look.py:53 | command |
| 1242 | do_read | src/packs/core/commands/do_look.py:53 | command |
| 1247 | do_examine | src/packs/core/commands/do_examine.py:11 | command |
| 1317 | do_exits | src/packs/core/commands/do_exits.py:12 | command |
| 1379 | do_worth | src/packs/core/commands/do_worth.py:10 | command |
| 1402 | do_score | src/packs/core/commands/do_score.py:13 | command |
| 1623 | do_affects | src/packs/core/commands/do_affects.py:10 | command |
| 1683 | do_time | src/packs/core/commands/do_time.py:41 | command |
| 1717 | do_weather | src/packs/core/commands/do_weather.py:12 | command |
| 1745 | do_help | src/packs/core/commands/do_help.py:15 | command |
| 1811 | do_whois | src/packs/core/commands/do_whois.py:15 | command |
| 1892 | do_who | src/packs/core/commands/do_who.py:16 | command |
| 2082 | do_count | src/packs/core/commands/do_count.py:15 | command |
| 2106 | do_inventory | src/packs/core/commands/do_inventory.py:11 | command |
| 2115 | do_equipment | src/packs/core/commands/do_equipment.py:11 | command |
| 2149 | do_compare | src/packs/core/commands/do_compare.py:13 | command |
| 2249 | do_credits | src/packs/core/commands/do_help.py:15 | command |
| 2257 | do_where | src/packs/core/commands/do_where.py:16 | command |
| 2321 | do_consider | src/packs/core/commands/do_consider.py:13 | command |
| 2364 | set_title | src/rom24/game_utils.py:631 | engine |
| 2391 | do_title | src/packs/core/commands/do_title.py:11 | command |
| 2412 | do_description | src/packs/core/commands/do_description.py:10 | command |
| 2490 | do_report | src/packs/core/commands/do_report.py:11 | command |
| 2516 | do_practice | src/packs/core/commands/do_practice.py:15 | command |
| 2629 | do_wimpy | src/packs/core/commands/do_wimpy.py:11 | command |
| 2662 | do_password | src/packs/core/commands/do_password.py:14 | command |

## act_move.c

MISSING (0): none
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 65 | move_char | src/rom24/handler_ch.py:21 | engine |
| 239 | do_north | src/packs/core/commands/do_north.py:11 | command |
| 247 | do_east | src/packs/core/commands/do_east.py:11 | command |
| 255 | do_south | src/packs/core/commands/do_south.py:11 | command |
| 263 | do_west | src/packs/core/commands/do_west.py:11 | command |
| 271 | do_up | src/packs/core/commands/do_up.py:11 | command |
| 279 | do_down | src/packs/core/commands/do_down.py:11 | command |
| 287 | find_door | src/rom24/handler_room.py:393 | engine |
| 329 | do_open | src/packs/core/commands/do_open.py:15 | command |
| 423 | do_close | src/packs/core/commands/do_close.py:15 | command |
| 509 | has_key | src/rom24/environment.py:124 | engine |
| 524 | do_lock | src/packs/core/commands/do_lock.py:14 | command |
| 632 | do_unlock | src/packs/core/commands/do_unlock.py:14 | command |
| 740 | do_pick | src/packs/core/commands/do_pick.py:16 | command |
| 871 | do_stand | src/packs/core/commands/do_stand.py:12 | command |
| 975 | do_rest | src/packs/core/commands/do_rest.py:13 | command |
| 1110 | do_sit | src/packs/core/commands/do_sit.py:13 | command |
| 1230 | do_sleep | src/packs/core/commands/do_sleep.py:13 | command |
| 1307 | do_wake | src/packs/core/commands/do_wake.py:13 | command |
| 1335 | do_sneak | src/packs/core/commands/do_sneak.py:13 | command |
| 1365 | do_hide | src/packs/core/commands/do_hide.py:11 | command |
| 1388 | do_visible | src/packs/core/commands/do_visible.py:11 | command |
| 1402 | do_recall | src/packs/core/commands/do_recall.py:17 | command |
| 1471 | do_train | src/packs/core/commands/do_train.py:12 | command |

## act_obj.c

MISSING (3): get_obj, remove_obj, wear_obj
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 58 | can_loot | src/rom24/living.py:70 | engine |
| 89 | get_obj | MISSING | engine |
| 192 | do_get | src/packs/core/commands/do_get.py:24 | command |
| 344 | do_put | src/packs/core/commands/do_put.py:14 | command |
| 489 | do_drop | src/packs/core/commands/do_drop.py:14 | command |
| 653 | do_give | src/packs/core/commands/do_give.py:13 | command |
| 826 | do_envenom | src/packs/core/commands/do_envenom.py:15 | command |
| 940 | do_fill | src/packs/core/commands/do_fill.py:14 | command |
| 1008 | do_pour | src/packs/core/commands/do_pour.py:13 | command |
| 1135 | do_drink | src/packs/core/commands/do_drink.py:15 | command |
| 1258 | do_eat | src/packs/core/commands/do_eat.py:14 | command |
| 1346 | remove_obj | MISSING | engine |
| 1375 | wear_obj | MISSING | engine |
| 1672 | do_wear | src/packs/core/commands/do_wear.py:26 | command |
| 1713 | do_remove | src/packs/core/commands/do_remove.py:11 | command |
| 1738 | do_sacrifice | src/packs/core/commands/do_sacrifice.py:14 | command |
| 1839 | do_quaff | src/packs/core/commands/do_quaff.py:14 | command |
| 1883 | do_recite | src/packs/core/commands/do_recite.py:13 | command |
| 1951 | do_brandish | src/packs/core/commands/do_brandish.py:16 | command |
| 2040 | do_zap | src/packs/core/commands/do_zap.py:15 | command |
| 2133 | do_steal | src/packs/core/commands/do_steal.py:15 | command |
| 2312 | find_keeper | src/rom24/shop_utils.py:85 | engine |
| 2378 | obj_to_keeper | src/rom24/shop_utils.py:32 | engine |
| 2420 | get_obj_keeper | src/rom24/shop_utils.py:13 | engine |
| 2450 | get_cost | src/rom24/shop_utils.py:48 | engine |
| 2502 | do_buy | src/packs/core/commands/do_buy.py:18 | command |
| 2742 | do_list | src/packs/core/commands/do_list.py:16 | command |
| 2843 | do_sell | src/packs/core/commands/do_sell.py:13 | command |
| 2935 | do_value | src/packs/core/commands/do_value.py:13 | command |

## act_wiz.c

MISSING (2): obj_check, do_rset
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 49 | do_wiznet | src/packs/core/commands/do_wiznet.py:12 | command |
| 153 | wiznet | src/rom24/handler_game.py:252 | engine |
| 177 | do_guild | src/packs/core/commands/do_guild.py:13 | command |
| 232 | do_outfit | src/packs/core/commands/do_outfit.py:23 | command |
| 295 | do_nochannels | src/packs/core/commands/do_nochannels.py:14 | command |
| 343 | do_smote | src/packs/core/commands/do_smote.py:12 | command |
| 436 | do_bamfin | src/packs/core/commands/do_bamfin.py:10 | command |
| 466 | do_bamfout | src/packs/core/commands/do_bamfout.py:10 | command |
| 498 | do_deny | src/packs/core/commands/do_deny.py:14 | command |
| 542 | do_disconnect | src/packs/core/commands/do_disconnect.py:13 | command |
| 600 | do_pardon | src/packs/core/commands/do_pardon.py:11 | command |
| 655 | do_echo | src/packs/core/commands/do_echo.py:11 | command |
| 681 | do_recho | src/packs/core/commands/do_recho.py:11 | command |
| 707 | do_zecho | src/packs/core/commands/do_zecho.py:11 | command |
| 731 | do_pecho | src/packs/core/commands/do_pecho.py:11 | command |
| 761 | find_location | src/rom24/game_utils.py:442 | engine |
| 780 | do_transfer | src/packs/core/commands/do_transfer.py:14 | command |
| 863 | do_at | src/packs/core/commands/do_doat.py:12 | command |
| 918 | do_goto | src/packs/core/commands/do_goto.py:14 | command |
| 980 | do_violate | src/packs/core/commands/do_violate.py:16 | command |
| 1038 | do_stat | src/packs/core/commands/do_stat.py:11 | command |
| 1101 | do_rstat | src/packs/core/commands/do_rstat.py:12 | engine |
| 1204 | do_ostat | src/packs/core/commands/do_ostat.py:12 | engine |
| 1524 | do_mstat | src/packs/core/commands/do_mstat.py:17 | engine |
| 1726 | do_vnum | src/packs/core/commands/do_vnum.py:12 | command |
| 1765 | do_mfind | src/packs/core/commands/do_mfind.py:12 | engine |
| 1816 | do_ofind | src/packs/core/commands/do_ofind.py:12 | engine |
| 1866 | do_owhere | src/packs/core/commands/do_owhere.py:14 | command |
| 1927 | do_mwhere | src/packs/core/commands/do_mwhere.py:15 | command |
| 1997 | do_reboo | src/packs/core/commands/do_reboot.py:30 | command |
| 2005 | do_reboot | src/packs/core/commands/do_reboot.py:13 | command |
| 2031 | do_shutdow | src/packs/core/commands/do_shutdown.py:30 | command |
| 2037 | do_shutdown | src/packs/core/commands/do_shutdown.py:13 | command |
| 2064 | do_protect | src/packs/core/commands/do_protect.py:12 | command |
| 2096 | do_snoop | src/packs/core/commands/do_snoop.py:13 | command |
| 2178 | do_switch | src/packs/core/commands/do_switch.py:13 | command |
| 2249 | do_return | src/packs/core/commands/do_return.py:10 | command |
| 2281 | obj_check | MISSING | engine |
| 2294 | recursive_clone | src/rom24/handler_item.py:848 | engine |
| 2312 | do_clone | src/packs/core/commands/do_clone.py:17 | command |
| 2431 | do_load | src/packs/core/commands/do_load.py:11 | command |
| 2461 | do_mload | src/packs/core/commands/do_mload.py:14 | engine |
| 2493 | do_oload | src/packs/core/commands/do_oload.py:14 | engine |
| 2545 | do_purge | src/packs/core/commands/do_purge.py:15 | command |
| 2623 | do_advance | src/packs/core/commands/do_advance.py:12 | command |
| 2714 | do_trust | src/packs/core/commands/do_trust.py:11 | command |
| 2756 | do_restore | src/packs/core/commands/do_restore.py:15 | command |
| 2843 | do_freeze | src/packs/core/commands/do_freeze.py:13 | command |
| 2898 | do_log | src/packs/core/commands/do_log.py:16 | command |
| 2957 | do_noemote | src/packs/core/commands/do_noemote.py:13 | command |
| 3005 | do_noshout | src/packs/core/commands/do_noshout.py:13 | command |
| 3058 | do_notell | src/packs/core/commands/do_notell.py:13 | command |
| 3105 | do_peace | src/packs/core/commands/do_peace.py:13 | command |
| 3121 | do_wizlock | src/packs/core/commands/do_wizlock.py:12 | command |
| 3142 | do_newlock | src/packs/core/commands/do_newlock.py:12 | command |
| 3162 | do_slookup | src/packs/core/commands/do_slookup.py:13 | engine |
| 3204 | do_set | src/packs/core/commands/do_set.py:12 | command |
| 3248 | do_sset | src/packs/core/commands/do_sset.py:13 | engine |
| 3324 | do_mset | src/packs/core/commands/do_mset.py:14 | engine |
| 3700 | do_string | src/packs/core/commands/do_string.py:14 | command |
| 3864 | do_oset | src/packs/core/commands/do_oset.py:11 | engine |
| 3976 | do_rset | MISSING | engine |
| 4045 | do_sockets | src/packs/core/commands/do_sockets.py:42 | command |
| 4090 | do_force | src/packs/core/commands/do_force.py:15 | command |
| 4231 | do_invis | src/packs/core/commands/do_invis.py:12 | command |
| 4276 | do_incognito | src/packs/core/commands/do_incognito.py:12 | command |
| 4322 | do_holylight | src/packs/core/commands/do_holylight.py:10 | command |
| 4343 | do_prefi | src/packs/core/commands/do_prefix.py:28 | command |
| 4349 | do_prefix | src/packs/core/commands/do_prefix.py:10 | command |

## alias.c

MISSING (0): none
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 39 | substitute_alias | src/rom24/handler_game.py:275 | engine |
| 98 | do_alia | src/packs/core/commands/do_alias.py:62 | command |
| 104 | do_alias | src/packs/core/commands/do_alias.py:11 | command |
| 208 | do_unalias | src/packs/core/commands/do_unalias.py:11 | command |

## ban.c

MISSING (0): none
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 43 | save_bans | src/rom24/ban.py:101 | engine |
| 71 | load_bans | src/rom24/ban.py:90 | engine |
| 104 | check_ban | src/rom24/ban.py:115 | engine |
| 135 | ban_site | src/rom24/ban.py:159 | engine |
| 255 | do_ban | src/packs/core/commands/do_ban.py:7 | command |
| 260 | do_permban | src/packs/core/commands/do_ban.py:11 | command |
| 265 | do_allow | src/packs/core/commands/do_allow.py:7 | command |

## comm.c

MISSING (14): main, init_socket, game_loop_mac_msdos, game_loop_unix, read_from_descriptor, read_from_buffer, write_to_buffer, write_to_descriptor, nanny, stop_idling, send_to_char, fix_sex, act_new, gettimeofday
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 346 | main | MISSING | engine |
| 435 | init_socket | MISSING | engine |
| 499 | game_loop_mac_msdos | MISSING | engine |
| 659 | game_loop_unix | MISSING | engine |
| 858 | init_descriptor | src/rom24/comm.py:229 | engine |
| 962 | close_socket | src/rom24/comm.py:373 | engine |
| 1032 | read_from_descriptor | MISSING | engine |
| 1105 | read_from_buffer | MISSING | engine |
| 1217 | process_output | src/rom24/comm.py:160 | engine |
| 1317 | bust_a_prompt | src/rom24/comm.py:514 | engine |
| 1460 | write_to_buffer | MISSING | engine |
| 1514 | write_to_descriptor | MISSING | engine |
| 1543 | nanny | MISSING | engine |
| 2141 | check_parse_name | src/rom24/nanny.py:53 | engine |
| 2247 | check_reconnect | src/rom24/comm.py:300 | engine |
| 2290 | check_playing | src/rom24/comm.py:280 | engine |
| 2315 | stop_idling | MISSING | engine |
| 2337 | send_to_char | MISSING | engine |
| 2347 | page_to_char | src/rom24/comm.py:460 | engine |
| 2370 | show_string | src/rom24/comm.py:480 | engine |
| 2425 | fix_sex | MISSING | engine |
| 2431 | act_new | MISSING | engine |
| 2567 | gettimeofday | MISSING | engine |

## const.c

MISSING (0): none
AMBIGUOUS (0): none

No function definitions in this file (data tables only).

## db.c

MISSING (33): load_old_mob, load_old_obj, create_object, clone_object, get_mob_index, get_obj_index, get_room_index, fread_letter, fread_number, fread_flag, flag_convert, fread_string, fread_string_eol, fread_to_eol, fread_word, alloc_mem, free_mem, alloc_perm, str_dup, free_string, number_percent, number_bits, init_mm, number_mm, smash_tilde, str_cmp, str_prefix, str_infix, str_suffix, capitalize, bug, log_string, tail_chain
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 233 | boot_db | src/rom24/db.py:23 | engine |
| 396 | load_area | src/rom24/uait/legacy_loads.py:290 | engine |
| 428 | load_helps | src/rom24/uait/legacy_loads.py:330 | engine |
| 462 | load_old_mob | MISSING | engine |
| 589 | load_old_obj | MISSING | engine |
| 739 | load_resets | src/rom24/uait/legacy_loads.py:534 | engine |
| 860 | load_rooms | src/rom24/uait/legacy_loads.py:562 | engine |
| 1020 | load_shops | src/rom24/uait/legacy_loads.py:618 | engine |
| 1060 | load_specials | src/rom24/uait/legacy_loads.py:734 | engine |
| 1100 | fix_exits | src/rom24/db.py:98 | engine |
| 1172 | area_update | src/rom24/db.py:115 | engine |
| 1213 | reset_area | src/rom24/db.py:379 | engine |
| 1516 | create_mobile | src/rom24/object_creator.py:72 | engine |
| 1744 | clone_mobile | src/rom24/object_creator.py:269 | engine |
| 1824 | create_object | MISSING | engine |
| 1969 | clone_object | MISSING | engine |
| 2018 | clear_char | src/rom24/db.py:407 | engine |
| 2052 | get_extra_descr | src/rom24/game_utils.py:665 | engine |
| 2068 | get_mob_index | MISSING | engine |
| 2095 | get_obj_index | MISSING | engine |
| 2122 | get_room_index | MISSING | engine |
| 2148 | fread_letter | MISSING | engine |
| 2166 | fread_number | MISSING | engine |
| 2214 | fread_flag | MISSING | engine |
| 2261 | flag_convert | MISSING | engine |
| 2293 | fread_string | MISSING | engine |
| 2397 | fread_string_eol | MISSING | engine |
| 2499 | fread_to_eol | MISSING | engine |
| 2524 | fread_word | MISSING | engine |
| 2568 | alloc_mem | MISSING | engine |
| 2611 | free_mem | MISSING | engine |
| 2653 | alloc_perm | MISSING | engine |
| 2690 | str_dup | MISSING | engine |
| 2712 | free_string | MISSING | engine |
| 2725 | do_areas | src/packs/core/commands/do_areas.py:11 | command |
| 2760 | do_memory | src/packs/core/commands/do_memory.py:11 | command |
| 2790 | do_dump | src/packs/core/commands/do_dump.py:11 | command |
| 2938 | number_fuzzy | src/rom24/game_utils.py:577 | engine |
| 2954 | number_range | src/rom24/game_utils.py:544 | engine |
| 2979 | number_percent | MISSING | engine |
| 2994 | number_door | src/rom24/handler_room.py:389 | engine |
| 3004 | number_bits | MISSING | engine |
| 3027 | init_mm | MISSING | engine |
| 3053 | number_mm | MISSING | engine |
| 3083 | dice | src/rom24/game_utils.py:566 | engine |
| 3105 | interpolate | src/rom24/game_utils.py:615 | engine |
| 3116 | smash_tilde | MISSING | engine |
| 3134 | str_cmp | MISSING | engine |
| 3164 | str_prefix | MISSING | engine |
| 3194 | str_infix | MISSING | engine |
| 3223 | str_suffix | MISSING | engine |
| 3241 | capitalize | MISSING | engine |
| 3257 | append_file | src/rom24/game_utils.py:459 | engine |
| 3286 | bug | MISSING | engine |
| 3343 | log_string | MISSING | engine |
| 3369 | tail_chain | MISSING | engine |

## db2.c

MISSING (0): none
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 50 | load_socials | src/rom24/uait/legacy_loads.py:639 | engine |
| 187 | load_mobiles | src/rom24/uait/legacy_loads.py:349 | engine |
| 347 | load_objects | src/rom24/uait/legacy_loads.py:428 | engine |

## effects.c

MISSING (0): none
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 40 | acid_effect | src/rom24/effects.py:58 | engine |
| 197 | cold_effect | src/rom24/effects.py:152 | engine |
| 301 | fire_effect | src/rom24/effects.py:221 | engine |
| 444 | poison_effect | src/rom24/effects.py:323 | engine |
| 534 | shock_effect | src/rom24/effects.py:384 | engine |

## fight.c

MISSING (0): none
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 67 | violence_update | src/rom24/fight.py:25 | engine |
| 98 | check_assist | src/rom24/fight.py:50 | engine |
| 187 | multi_hit | src/rom24/fight.py:124 | engine |
| 250 | mob_hit | src/rom24/fight.py:182 | engine |
| 385 | one_hit | src/rom24/fight.py:274 | engine |
| 675 | damage | src/rom24/fight.py:515 | engine |
| 990 | is_safe | src/rom24/fight.py:755 | engine |
| 1095 | is_safe_spell | src/rom24/fight.py:828 | engine |
| 1192 | check_killer | src/rom24/fight.py:904 | engine |
| 1263 | check_parry | src/rom24/fight.py:955 | engine |
| 1295 | check_shield_block | src/rom24/fight.py:979 | engine |
| 1324 | check_dodge | src/rom24/fight.py:997 | engine |
| 1350 | update_pos | src/rom24/fight.py:1013 | engine |
| 1383 | set_fighting | src/rom24/fight.py:1034 | engine |
| 1405 | stop_fighting | src/rom24/fight.py:1047 | engine |
| 1427 | make_corpse | src/rom24/fight.py:1058 | engine |
| 1542 | death_cry | src/rom24/fight.py:1137 | engine |
| 1660 | raw_kill | src/rom24/fight.py:1206 | engine |
| 1692 | group_gain | src/rom24/fight.py:1234 | engine |
| 1784 | xp_compute | src/rom24/fight.py:1291 | engine |
| 1967 | dam_message | src/rom24/fight.py:1433 | engine |
| 2087 | disarm | src/rom24/fight.py:1537 | engine |
| 2121 | do_berserk | src/packs/core/commands/do_berserk.py:14 | command |
| 2208 | do_bash | src/packs/core/commands/do_bash.py:12 | command |
| 2339 | do_dirt | src/packs/core/commands/do_dirt.py:15 | command |
| 2472 | do_trip | src/packs/core/commands/do_trip.py:15 | command |
| 2588 | do_kill | src/packs/core/commands/do_kill.py:14 | command |
| 2654 | do_murde | src/packs/core/commands/do_murder.py:55 | command |
| 2662 | do_murder | src/packs/core/commands/do_murder.py:14 | command |
| 2727 | do_backstab | src/packs/core/commands/do_backstab.py:15 | command |
| 2802 | do_flee | src/packs/core/commands/do_flee.py:18 | command |
| 2863 | do_rescue | src/packs/core/commands/do_rescue.py:15 | command |
| 2936 | do_kick | src/packs/core/commands/do_kick.py:6 | command |
| 2975 | do_disarm | src/packs/core/commands/do_disarm.py:15 | command |
| 3052 | do_sla | src/packs/core/commands/do_slay.py:37 | command |
| 3060 | do_slay | src/packs/core/commands/do_slay.py:13 | command |

## flags.c

MISSING (0): none
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 43 | do_flag | src/packs/core/commands/do_flags.py:30 | command |

## handler.c

MISSING (45): is_friend, material_lookup, race_lookup, liq_lookup, weapon_lookup, weapon_type, item_lookup, item_name, weapon_name, attack_lookup, wiznet_lookup, class_lookup, is_old_mob, reset_char, get_trust, get_curr_stat, affect_to_char, affect_to_obj, affect_remove_obj, char_from_room, char_to_room, obj_to_char, obj_from_char, get_eq_char, equip_char, unequip_char, obj_from_room, obj_to_room, obj_to_obj, obj_from_obj, extract_obj, extract_char, get_obj_type, get_obj_list, get_obj_carry, get_obj_wear, get_obj_here, get_obj_world, get_obj_number, get_obj_weight, get_true_weight, room_is_dark, room_is_private, can_see_obj, can_drop_obj
AMBIGUOUS (2): affect_remove, is_affected

| stock_line | function | port_location | kind |
|---|---|---|---|
| 50 | is_friend | MISSING | engine |
| 94 | count_users | src/rom24/handler_item.py:496 | engine |
| 110 | material_lookup | MISSING | engine |
| 116 | race_lookup | MISSING | engine |
| 130 | liq_lookup | MISSING | engine |
| 144 | weapon_lookup | MISSING | engine |
| 158 | weapon_type | MISSING | engine |
| 173 | item_lookup | MISSING | engine |
| 187 | item_name | MISSING | engine |
| 197 | weapon_name | MISSING | engine |
| 207 | attack_lookup | MISSING | engine |
| 222 | wiznet_lookup | MISSING | engine |
| 237 | class_lookup | MISSING | engine |
| 255 | check_immune | src/rom24/living.py:128 | engine |
| 328 | is_clan | src/rom24/living.py:61 | engine |
| 333 | is_same_clan | src/rom24/living.py:64 | engine |
| 342 | is_old_mob | MISSING | engine |
| 352 | get_skill | src/rom24/living.py:867 | engine |
| 458 | get_weapon_sn | src/rom24/living.py:944 | engine |
| 481 | get_weapon_skill | src/rom24/living.py:952 | engine |
| 509 | reset_char | MISSING | engine |
| 705 | get_trust | MISSING | engine |
| 723 | get_age | src/rom24/handler_pc.py:373 | engine |
| 729 | get_curr_stat | MISSING | engine |
| 753 | get_max_train | src/rom24/handler_pc.py:380 | engine |
| 774 | can_carry_n | src/rom24/inventory.py:27 | engine |
| 790 | can_carry_w | src/rom24/inventory.py:35 | engine |
| 807 | is_name | src/rom24/game_utils.py:483 | engine |
| 846 | is_exact_name | src/rom24/game_utils.py:511 | engine |
| 864 | affect_enchant | src/rom24/handler_item.py:398 | engine |
| 895 | affect_modify | src/rom24/affects.py:142 | engine |
| 1002 | affect_find | src/rom24/state_checks.py:172 | engine |
| 1016 | affect_check | src/rom24/affects.py:96 | engine |
| 1100 | affect_to_char | MISSING | engine |
| 1117 | affect_to_obj | MISSING | engine |
| 1151 | affect_remove | AMBIGUOUS: src/rom24/affects.py:79, src/rom24/handler_item.py:445 | engine |
| 1196 | affect_remove_obj | MISSING | engine |
| 1260 | affect_strip | src/rom24/affects.py:241 | engine |
| 1280 | is_affected | AMBIGUOUS: src/rom24/affects.py:49, src/rom24/state_checks.py:79 | engine |
| 1298 | affect_join | src/rom24/affects.py:66 | engine |
| 1325 | char_from_room | MISSING | engine |
| 1376 | char_to_room | MISSING | engine |
| 1461 | obj_to_char | MISSING | engine |
| 1477 | obj_from_char | MISSING | engine |
| 1523 | apply_ac | src/rom24/handler_item.py:373 | engine |
| 1554 | get_eq_char | MISSING | engine |
| 1575 | equip_char | MISSING | engine |
| 1627 | unequip_char | MISSING | engine |
| 1704 | count_obj_list | src/rom24/handler_item.py:838 | engine |
| 1724 | obj_from_room | MISSING | engine |
| 1773 | obj_to_room | MISSING | engine |
| 1788 | obj_to_obj | MISSING | engine |
| 1816 | obj_from_obj | MISSING | engine |
| 1871 | extract_obj | MISSING | engine |
| 1923 | extract_char | MISSING | engine |
| 2012 | get_char_room | src/rom24/living.py:716 | engine |
| 2040 | get_char_world | src/rom24/living.py:739 | engine |
| 2070 | get_obj_type | MISSING | engine |
| 2087 | get_obj_list | MISSING | engine |
| 2113 | get_obj_carry | MISSING | engine |
| 2141 | get_obj_wear | MISSING | engine |
| 2169 | get_obj_here | MISSING | engine |
| 2191 | get_obj_world | MISSING | engine |
| 2217 | deduct_cost | src/rom24/living.py:970 | engine |
| 2246 | create_money | src/rom24/object_creator.py:445 | engine |
| 2308 | get_obj_number | MISSING | engine |
| 2328 | get_obj_weight | MISSING | engine |
| 2340 | get_true_weight | MISSING | engine |
| 2354 | room_is_dark | MISSING | engine |
| 2374 | is_room_owner | src/rom24/environment.py:111 | engine |
| 2385 | room_is_private | MISSING | engine |
| 2411 | can_see_room | src/rom24/living.py:618 | engine |
| 2440 | can_see | src/rom24/living.py:552 | engine |
| 2495 | can_see_obj | MISSING | engine |
| 2527 | can_drop_obj | MISSING | engine |
| 2542 | affect_loc_name | src/rom24/merc.py:984 | engine |
| 2581 | affect_bit_name | src/rom24/merc.py:1019 | engine |
| 2620 | extra_bit_name | src/rom24/merc.py:1079 | engine |
| 2650 | act_bit_name | src/rom24/merc.py:1127 | engine |
| 2699 | comm_bit_name | src/rom24/merc.py:1203 | engine |
| 2726 | imm_bit_name | src/rom24/merc.py:1240 | engine |
| 2758 | wear_bit_name | src/rom24/merc.py:1289 | engine |
| 2784 | form_bit_name | src/rom24/merc.py:1328 | engine |
| 2819 | part_bit_name | src/rom24/merc.py:1385 | engine |
| 2849 | weapon_bit_name | src/rom24/merc.py:1432 | engine |
| 2866 | cont_bit_name | src/rom24/merc.py:1453 | engine |
| 2881 | off_bit_name | src/rom24/merc.py:1466 | engine |

## healer.c

MISSING (0): none
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 41 | do_heal | src/packs/core/commands/do_heal.py:16 | command |

## interp.c

MISSING (3): do_function, is_number, one_argument
AMBIGUOUS (1): interpret

| stock_line | function | port_location | kind |
|---|---|---|---|
| 367 | interpret | AMBIGUOUS: src/rom24/handler_npc.py:103, src/rom24/handler_pc.py:785 | engine |
| 514 | do_function | MISSING | engine |
| 528 | check_social | src/rom24/handler_pc.py:719 | engine |
| 640 | is_number | MISSING | engine |
| 663 | number_argument | src/rom24/game_utils.py:587 | engine |
| 687 | mult_argument | src/rom24/game_utils.py:601 | engine |
| 714 | one_argument | MISSING | engine |
| 747 | do_commands | src/packs/core/commands/do_commands.py:10 | command |
| 772 | do_wizhelp | src/packs/core/commands/do_wizhelp.py:10 | command |

## lookup.c

MISSING (5): flag_lookup, clan_lookup, position_lookup, sex_lookup, size_lookup
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 38 | flag_lookup | MISSING | engine |
| 52 | clan_lookup | MISSING | engine |
| 66 | position_lookup | MISSING | engine |
| 80 | sex_lookup | MISSING | engine |
| 94 | size_lookup | MISSING | engine |

## magic.c

MISSING (1): slot_lookup
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 56 | skill_lookup | src/rom24/handler_magic.py:146 | engine |
| 72 | find_spell | src/rom24/handler_magic.py:160 | engine |
| 103 | slot_lookup | MISSING | engine |
| 131 | say_spell | src/rom24/handler_magic.py:15 | engine |
| 216 | saves_spell | src/rom24/handler_magic.py:85 | engine |
| 239 | saves_dispel | src/rom24/handler_magic.py:110 | engine |
| 254 | check_dispel | src/rom24/handler_magic.py:120 | engine |
| 283 | mana_cost | src/rom24/handler_magic.py:140 | engine |
| 297 | do_cast | src/packs/core/commands/do_cast.py:15 | command |
| 583 | obj_cast_spell | src/rom24/handler_magic.py:177 | engine |
| 724 | spell_acid_blast | src/packs/core/spells/spell_acid_blast.py:22 | spell |
| 738 | spell_armor | src/packs/core/spells/spell_armor.py:16 | spell |
| 767 | spell_bless | src/packs/core/spells/spell_bless.py:23 | spell |
| 853 | spell_blindness | src/packs/core/spells/spell_blindness.py:21 | spell |
| 877 | spell_burning_hands | src/packs/core/spells/spell_burning_hands.py:22 | spell |
| 902 | spell_call_lightning | src/packs/core/spells/spell_call_lightning.py:25 | spell |
| 950 | spell_calm | src/packs/core/spells/spell_calm.py:25 | spell |
| 1015 | spell_cancellation | src/packs/core/spells/spell_cancellation.py:24 | spell |
| 1182 | spell_cause_light | src/packs/core/spells/spell_cause_light.py:21 | spell |
| 1190 | spell_cause_critical | src/packs/core/spells/spell_cause_critical.py:21 | spell |
| 1198 | spell_cause_serious | src/packs/core/spells/spell_cause_serious.py:21 | spell |
| 1204 | spell_chain_lightning | src/packs/core/spells/spell_chain_lightning.py:24 | spell |
| 1279 | spell_change_sex | src/packs/core/spells/spell_change_sex.py:23 | spell |
| 1313 | spell_charm_person | src/packs/core/spells/spell_charm_person.py:25 | spell |
| 1361 | spell_chill_touch | src/packs/core/spells/spell_chill_touch.py:23 | spell |
| 1402 | spell_colour_spray | src/packs/core/spells/spell_colour_spray.py:22 | spell |
| 1431 | spell_continual_light | src/packs/core/spells/spell_continual_light.py:23 | spell |
| 1465 | spell_control_weather | src/packs/core/spells/spell_control_weather.py:21 | spell |
| 1480 | spell_create_food | src/packs/core/spells/spell_create_food.py:23 | spell |
| 1493 | spell_create_rose | src/packs/core/spells/spell_create_rose.py:22 | spell |
| 1503 | spell_create_spring | src/packs/core/spells/spell_create_spring.py:22 | spell |
| 1517 | spell_create_water | src/packs/core/spells/spell_create_water.py:20 | spell |
| 1559 | spell_cure_blindness | src/packs/core/spells/spell_cure_blindness.py:22 | spell |
| 1583 | spell_cure_critical | src/packs/core/spells/spell_cure_critical.py:21 | spell |
| 1598 | spell_cure_disease | src/packs/core/spells/spell_cure_disease.py:22 | spell |
| 1622 | spell_cure_light | src/packs/core/spells/spell_cure_light.py:21 | spell |
| 1638 | spell_cure_poison | src/packs/core/spells/spell_cure_poison.py:22 | spell |
| 1660 | spell_cure_serious | src/packs/core/spells/spell_cure_serious.py:21 | spell |
| 1676 | spell_curse | src/packs/core/spells/spell_curse.py:23 | spell |
| 1755 | spell_demonfire | src/packs/core/spells/spell_demonfire.py:23 | spell |
| 1783 | spell_detect_evil | src/packs/core/spells/spell_detect_evil.py:20 | spell |
| 1811 | spell_detect_good | src/packs/core/spells/spell_detect_good.py:20 | spell |
| 1840 | spell_detect_hidden | src/packs/core/spells/spell_detect_hidden.py:20 | spell |
| 1869 | spell_detect_invis | src/packs/core/spells/spell_detect_invis.py:20 | spell |
| 1899 | spell_detect_magic | src/packs/core/spells/spell_detect_magic.py:20 | spell |
| 1929 | spell_detect_poison | src/packs/core/spells/spell_detect_poison.py:19 | spell |
| 1950 | spell_dispel_evil | src/packs/core/spells/spell_dispel_evil.py:24 | spell |
| 1981 | spell_dispel_good | src/packs/core/spells/spell_dispel_good.py:24 | spell |
| 2014 | spell_dispel_magic | src/packs/core/spells/spell_dispel_magic.py:22 | spell |
| 2188 | spell_earthquake | src/packs/core/spells/spell_earthquake.py:24 | spell |
| 2218 | spell_enchant_armor | src/packs/core/spells/spell_enchant_armor.py:22 | spell |
| 2396 | spell_enchant_weapon | src/packs/core/spells/spell_enchant_weapon.py:22 | spell |
| 2622 | spell_energy_drain | src/packs/core/spells/spell_energy_drain.py:23 | spell |
| 2659 | spell_fireball | src/packs/core/spells/spell_fireball.py:24 | spell |
| 2683 | spell_fireproof | src/packs/core/spells/spell_fireproof.py:22 | spell |
| 2710 | spell_flamestrike | src/packs/core/spells/spell_flamestrike.py:22 | spell |
| 2724 | spell_faerie_fire | src/packs/core/spells/spell_faerie_fire.py:20 | spell |
| 2746 | spell_faerie_fog | src/packs/core/spells/spell_faerie_fog.py:23 | spell |
| 2774 | spell_floating_disc | src/packs/core/spells/spell_floating_disc.py:24 | spell |
| 2798 | spell_fly | src/packs/core/spells/spell_fly.py:20 | spell |
| 2826 | spell_frenzy | src/packs/core/spells/spell_frenzy.py:22 | spell |
| 2882 | spell_gate | src/packs/core/spells/spell_gate.py:23 | spell |
| 2931 | spell_giant_strength | src/packs/core/spells/spell_giant_strength.py:21 | spell |
| 2960 | spell_harm | src/packs/core/spells/spell_harm.py:24 | spell |
| 2975 | spell_haste | src/packs/core/spells/spell_haste.py:23 | spell |
| 3024 | spell_heal | src/packs/core/spells/spell_heal.py:20 | spell |
| 3035 | spell_heat_metal | src/packs/core/spells/spell_heat_metal.py:25 | spell |
| 3172 | spell_holy_word | src/packs/core/spells/spell_holy_word.py:24 | spell |
| 3228 | spell_identify | src/packs/core/spells/spell_identify.py:28 | spell |
| 3456 | spell_infravision | src/packs/core/spells/spell_infravision.py:20 | spell |
| 3485 | spell_invis | src/packs/core/spells/spell_invis.py:21 | spell |
| 3537 | spell_know_alignment | src/packs/core/spells/spell_know_alignment.py:20 | spell |
| 3559 | spell_lightning_bolt | src/packs/core/spells/spell_lightning_bolt.py:22 | spell |
| 3584 | spell_locate_object | src/packs/core/spells/spell_locate_object.py:24 | spell |
| 3647 | spell_magic_missile | src/packs/core/spells/spell_magic_missile.py:22 | spell |
| 3670 | spell_mass_healing | src/packs/core/spells/spell_mass_healing.py:21 | spell |
| 3690 | spell_mass_invis | src/packs/core/spells/spell_mass_invis.py:23 | spell |
| 3718 | spell_null | src/rom24/magic.py:1 | engine |
| 3726 | spell_pass_door | src/packs/core/spells/spell_pass_door.py:21 | spell |
| 3755 | spell_plague | src/packs/core/spells/spell_plague.py:22 | spell |
| 3785 | spell_poison | src/packs/core/spells/spell_poison.py:23 | spell |
| 3869 | spell_protection_evil | src/packs/core/spells/spell_protection_evil.py:20 | spell |
| 3898 | spell_protection_good | src/packs/core/spells/spell_protection_good.py:20 | spell |
| 3928 | spell_ray_of_truth | src/packs/core/spells/spell_ray_of_truth.py:24 | spell |
| 3973 | spell_recharge | src/packs/core/spells/spell_recharge.py:22 | spell |
| 4050 | spell_refresh | src/packs/core/spells/spell_refresh.py:19 | spell |
| 4063 | spell_remove_curse | src/packs/core/spells/spell_remove_curse.py:22 | spell |
| 4118 | spell_sanctuary | src/packs/core/spells/spell_sanctuary.py:21 | spell |
| 4147 | spell_shield | src/packs/core/spells/spell_shield.py:21 | spell |
| 4176 | spell_shocking_grasp | src/packs/core/spells/spell_shocking_grasp.py:22 | spell |
| 4201 | spell_sleep | src/packs/core/spells/spell_sleep.py:22 | spell |
| 4230 | spell_slow | src/packs/core/spells/spell_slow.py:23 | spell |
| 4285 | spell_stone_skin | src/packs/core/spells/spell_stone_skin.py:21 | spell |
| 4314 | spell_summon | src/packs/core/spells/spell_summon.py:22 | spell |
| 4351 | spell_teleport | src/packs/core/spells/spell_teleport.py:23 | spell |
| 4382 | spell_ventriloquate | src/packs/core/spells/spell_ventriloquate.py:23 | spell |
| 4406 | spell_weaken | src/packs/core/spells/spell_weaken.py:23 | spell |
| 4431 | spell_word_of_recall | src/packs/core/spells/spell_word_of_recall.py:24 | spell |
| 4466 | spell_acid_breath | src/packs/core/spells/spell_acid_breath.py:24 | spell |
| 4495 | spell_fire_breath | src/packs/core/spells/spell_fire_breath.py:25 | spell |
| 4551 | spell_frost_breath | src/packs/core/spells/spell_frost_breath.py:25 | spell |
| 4608 | spell_gas_breath | src/packs/core/spells/spell_gas_breath.py:25 | spell |
| 4646 | spell_lightning_breath | src/packs/core/spells/spell_lightning_breath.py:24 | spell |
| 4676 | spell_general_purpose | src/packs/core/spells/spell_general_purpose.py:22 | spell |
| 4688 | spell_high_explosive | src/packs/core/spells/spell_high_explosive.py:22 | spell |

## magic2.c

MISSING (0): none
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 44 | spell_farsight | src/packs/core/spells/spell_farsight.py:20 | spell |
| 56 | spell_portal | src/packs/core/spells/spell_portal.py:25 | spell |
| 105 | spell_nexus | src/packs/core/spells/spell_nexus.py:25 | spell |

## music.c

MISSING (0): none
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 45 | song_update | src/rom24/music.py:203 | engine |
| 158 | load_songs | src/rom24/music.py:59 | engine |
| 218 | do_play | src/packs/core/commands/do_play.py:50 | command |

## note.c

MISSING (4): save_notes, load_thread, note_attach, parse_note
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 61 | count_spool | src/rom24/notes.py:202 | engine |
| 73 | do_unread | src/packs/core/commands/do_unread.py:11 | command |
| 122 | do_note | src/packs/core/commands/do_note.py:252 | command |
| 127 | do_idea | src/packs/core/commands/do_note.py:256 | command |
| 132 | do_penalty | src/packs/core/commands/do_note.py:260 | command |
| 137 | do_news | src/packs/core/commands/do_note.py:264 | command |
| 142 | do_changes | src/packs/core/commands/do_note.py:268 | command |
| 147 | save_notes | MISSING | engine |
| 200 | load_notes | src/rom24/notes.py:140 | engine |
| 209 | load_thread | MISSING | engine |
| 284 | append_note | src/rom24/notes.py:150 | engine |
| 343 | is_note_to | src/rom24/notes.py:155 | engine |
| 365 | note_attach | MISSING | engine |
| 387 | note_remove | src/rom24/notes.py:207 | engine |
| 469 | hide_note | src/rom24/notes.py:170 | engine |
| 509 | update_read | src/rom24/notes.py:189 | engine |
| 540 | parse_note | MISSING | engine |

## recycle.c

MISSING (27): new_note, free_note, new_ban, free_ban, new_descriptor, free_descriptor, new_gen_data, free_gen_data, new_extra_descr, free_extra_descr, new_affect, free_affect, new_obj, free_obj, new_char, free_char, new_pcdata, free_pcdata, new_mem_data, free_mem_data, get_size, new_buf, new_buf_size, free_buf, add_buf, clear_buf, buf_string
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 44 | new_note | MISSING | engine |
| 59 | free_note | MISSING | engine |
| 79 | new_ban | MISSING | engine |
| 98 | free_ban | MISSING | engine |
| 113 | new_descriptor | MISSING | engine |
| 131 | free_descriptor | MISSING | engine |
| 146 | new_gen_data | MISSING | engine |
| 163 | free_gen_data | MISSING | engine |
| 177 | new_extra_descr | MISSING | engine |
| 195 | free_extra_descr | MISSING | engine |
| 212 | new_affect | MISSING | engine |
| 232 | free_affect | MISSING | engine |
| 245 | new_obj | MISSING | engine |
| 263 | free_obj | MISSING | engine |
| 299 | new_char | MISSING | engine |
| 342 | free_char | MISSING | engine |
| 385 | new_pcdata | MISSING | engine |
| 415 | free_pcdata | MISSING | engine |
| 447 | get_pc_id | src/rom24/game_utils.py:644 | engine |
| 456 | get_mob_id | src/rom24/game_utils.py:657 | engine |
| 468 | new_mem_data | MISSING | engine |
| 489 | free_mem_data | MISSING | engine |
| 509 | get_size | MISSING | engine |
| 522 | new_buf | MISSING | engine |
| 545 | new_buf_size | MISSING | engine |
| 573 | free_buf | MISSING | engine |
| 589 | add_buf | MISSING | engine |
| 630 | clear_buf | MISSING | engine |
| 637 | buf_string | MISSING | engine |

## save.c

MISSING (8): save_char_obj, fwrite_char, fwrite_pet, fwrite_obj, load_char_obj, fread_char, fread_pet, fread_obj
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 50 | print_flags | src/rom24/bit.py:336 | engine |
| 106 | save_char_obj | MISSING | engine |
| 164 | fwrite_char | MISSING | engine |
| 330 | fwrite_pet | MISSING | engine |
| 405 | fwrite_obj | MISSING | engine |
| 539 | load_char_obj | MISSING | engine |
| 727 | fread_char | MISSING | engine |
| 1129 | fread_pet | MISSING | engine |
| 1344 | fread_obj | MISSING | engine |

## scan.c

MISSING (1): scan_char
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 48 | do_scan | src/packs/core/commands/do_scan.py:22 | engine |
| 96 | scan_list | src/packs/core/commands/do_scan.py:72 | engine |
| 111 | scan_char | MISSING | engine |

## skills.c

MISSING (0): none
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 44 | do_gain | src/packs/core/commands/do_gain.py:16 | command |
| 255 | do_spells | src/packs/core/commands/do_spells.py:13 | command |
| 375 | do_skills | src/packs/core/commands/do_skills.py:14 | command |
| 493 | list_group_costs | src/rom24/handler_pc.py:462 | engine |
| 561 | list_group_chosen | src/rom24/handler_pc.py:516 | engine |
| 625 | exp_per_level | src/rom24/living.py:369 | engine |
| 660 | parse_gen_groups | src/rom24/handler_pc.py:560 | engine |
| 835 | do_groups | src/packs/core/commands/do_groups.py:12 | command |
| 908 | check_improve | src/rom24/handler_pc.py:678 | engine |
| 964 | group_lookup | src/rom24/skills.py:11 | engine |
| 981 | gn_add | src/rom24/handler_pc.py:390 | engine |
| 995 | gn_remove | src/rom24/handler_pc.py:398 | engine |
| 1010 | group_add | src/rom24/handler_pc.py:408 | engine |
| 1048 | group_remove | src/rom24/handler_pc.py:435 | engine |

## special.c

MISSING (2): spec_lookup, spec_name
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 99 | spec_lookup | MISSING | engine |
| 113 | spec_name | MISSING | engine |
| 126 | spec_troll_member | src/rom24/special.py:16 | spec |
| 185 | spec_ogre_member | src/rom24/special.py:67 | spec |
| 244 | spec_patrolman | src/rom24/special.py:114 | spec |
| 323 | spec_nasty | src/rom24/special.py:176 | spec |
| 380 | dragon | src/rom24/special.py:243 | engine |
| 410 | spec_breath_any | src/rom24/special.py:265 | spec |
| 432 | spec_breath_acid | src/rom24/special.py:285 | spec |
| 439 | spec_breath_fire | src/rom24/special.py:289 | spec |
| 446 | spec_breath_frost | src/rom24/special.py:293 | spec |
| 453 | spec_breath_gas | src/rom24/special.py:297 | spec |
| 468 | spec_breath_lightning | src/rom24/special.py:307 | spec |
| 475 | spec_cast_adept | src/rom24/special.py:311 | spec |
| 540 | spec_cast_cleric | src/rom24/special.py:385 | spec |
| 591 | spec_cast_judge | src/rom24/special.py:444 | spec |
| 620 | spec_cast_mage | src/rom24/special.py:465 | spec |
| 672 | spec_cast_undead | src/rom24/special.py:522 | spec |
| 721 | spec_executioner | src/rom24/special.py:577 | spec |
| 758 | spec_fido | src/rom24/special.py:610 | spec |
| 790 | spec_guard | src/rom24/special.py:629 | spec |
| 850 | spec_janitor | src/rom24/special.py:669 | spec |
| 879 | spec_mayor | src/rom24/special.py:694 | spec |
| 981 | spec_poison | src/rom24/special.py:773 | spec |
| 999 | spec_thief | src/rom24/special.py:790 | spec |

## tables.c

MISSING (0): none
AMBIGUOUS (0): none

No function definitions in this file (data tables only).

## update.c

MISSING (2): mobile_update, obj_update
AMBIGUOUS (0): none

| stock_line | function | port_location | kind |
|---|---|---|---|
| 61 | advance_level | src/rom24/update.py:25 | engine |
| 118 | gain_exp | src/rom24/update.py:84 | engine |
| 147 | hit_gain | src/rom24/update.py:103 | engine |
| 218 | mana_gain | src/rom24/update.py:163 | engine |
| 286 | move_gain | src/rom24/update.py:221 | engine |
| 333 | gain_condition | src/rom24/update.py:259 | engine |
| 374 | mobile_update | MISSING | engine |
| 467 | weather_update | src/rom24/update.py:368 | engine |
| 607 | char_update | src/rom24/update.py:462 | engine |
| 849 | obj_update | MISSING | engine |
| 1003 | aggr_update | src/rom24/update.py:817 | engine |
| 1081 | update_handler | src/rom24/update.py:898 | engine |

