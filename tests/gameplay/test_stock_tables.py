"""Task 19: the port's tables against stock ROM 2.4b6's.

Stock references: const.c (skill_table, group_table), interp.c (cmd_table),
special.c (spec_table); magic.c (spell_ventriloquate, skill_lookup,
find_spell); skills.c (group_add, group_remove, group_lookup); act_info.c
(do_credits and the other one-line do_help / do_look wrappers).

The STOCK_* rows below were generated from the stock C source by the Task 19
audit script (see the Task 19 report, appendix). They keep the stock C names
for constants (POS_DEAD, L4, TAR_IGNORE, ...), so each row reads like its
line in the C table; the tests resolve those names through rom24.merc.
A stock NULL string is written as "" (act() prints nothing for either).
The port stores spell_null as a None spell_fun, so a stock spell_null row
says None; stock's one NULL spell_fun ("reserved") says "NULL".
pgsn is not compared: the port names skills by string, not by gsn pointer.
"""

import random

import pytest
from helpers import make_pc, run

from rom24 import const, handler_magic, interp, merc, skills, special

CLASSES = ("mage", "cleric", "thief", "warrior")  # const.c class_table order

# fmt: off
STOCK_SKILLS = (
    ('reserved', (99, 99, 99, 99), (99, 99, 99, 99), 'NULL', 'TAR_IGNORE', 'POS_STANDING', 0, 0, 0, '', '', ''),
    ('acid blast', (28, 53, 35, 32), (1, 1, 2, 2), 'spell_acid_blast', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 70, 20, 12, 'acid blast', '!Acid Blast!', ''),
    ('armor', (7, 2, 10, 5), (1, 1, 2, 2), 'spell_armor', 'TAR_CHAR_DEFENSIVE', 'POS_STANDING', 1, 5, 12, '', 'You feel less armored.', ''),
    ('bless', (53, 7, 53, 8), (1, 1, 2, 2), 'spell_bless', 'TAR_OBJ_CHAR_DEF', 'POS_STANDING', 3, 5, 12, '', 'You feel less righteous.', "$p's holy aura fades."),
    ('blindness', (12, 8, 17, 15), (1, 1, 2, 2), 'spell_blindness', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 4, 5, 12, '', 'You can see again.', ''),
    ('burning hands', (7, 53, 10, 9), (1, 1, 2, 2), 'spell_burning_hands', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 5, 15, 12, 'burning hands', '!Burning Hands!', ''),
    ('call lightning', (26, 18, 31, 22), (1, 1, 2, 2), 'spell_call_lightning', 'TAR_IGNORE', 'POS_FIGHTING', 6, 15, 12, 'lightning bolt', '!Call Lightning!', ''),
    ('calm', (48, 16, 50, 20), (1, 1, 2, 2), 'spell_calm', 'TAR_IGNORE', 'POS_FIGHTING', 509, 30, 12, '', 'You have lost your peace of mind.', ''),
    ('cancellation', (18, 26, 34, 34), (1, 1, 2, 2), 'spell_cancellation', 'TAR_CHAR_DEFENSIVE', 'POS_FIGHTING', 507, 20, 12, '!cancellation!', '', ''),
    ('cause critical', (53, 13, 53, 19), (1, 1, 2, 2), 'spell_cause_critical', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 63, 20, 12, 'spell', '!Cause Critical!', ''),
    ('cause light', (53, 1, 53, 3), (1, 1, 2, 2), 'spell_cause_light', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 62, 15, 12, 'spell', '!Cause Light!', ''),
    ('cause serious', (53, 7, 53, 10), (1, 1, 2, 2), 'spell_cause_serious', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 64, 17, 12, 'spell', '!Cause Serious!', ''),
    ('chain lightning', (33, 53, 39, 36), (1, 1, 2, 2), 'spell_chain_lightning', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 500, 25, 12, 'lightning', '!Chain Lightning!', ''),
    ('change sex', (53, 53, 53, 53), (1, 1, 2, 2), 'spell_change_sex', 'TAR_CHAR_DEFENSIVE', 'POS_FIGHTING', 82, 15, 12, '', 'Your body feels familiar again.', ''),
    ('charm person', (20, 53, 25, 53), (1, 1, 2, 2), 'spell_charm_person', 'TAR_CHAR_OFFENSIVE', 'POS_STANDING', 7, 5, 12, '', 'You feel more self-confident.', ''),
    ('chill touch', (4, 53, 6, 6), (1, 1, 2, 2), 'spell_chill_touch', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 8, 15, 12, 'chilling touch', 'You feel less cold.', ''),
    ('colour spray', (16, 53, 22, 20), (1, 1, 2, 2), 'spell_colour_spray', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 10, 15, 12, 'colour spray', '!Colour Spray!', ''),
    ('continual light', (6, 4, 6, 9), (1, 1, 2, 2), 'spell_continual_light', 'TAR_IGNORE', 'POS_STANDING', 57, 7, 12, '', '!Continual Light!', ''),
    ('control weather', (15, 19, 28, 22), (1, 1, 2, 2), 'spell_control_weather', 'TAR_IGNORE', 'POS_STANDING', 11, 25, 12, '', '!Control Weather!', ''),
    ('create food', (10, 5, 11, 12), (1, 1, 2, 2), 'spell_create_food', 'TAR_IGNORE', 'POS_STANDING', 12, 5, 12, '', '!Create Food!', ''),
    ('create rose', (16, 11, 10, 24), (1, 1, 2, 2), 'spell_create_rose', 'TAR_IGNORE', 'POS_STANDING', 511, 30, 12, '', '!Create Rose!', ''),
    ('create spring', (14, 17, 23, 20), (1, 1, 2, 2), 'spell_create_spring', 'TAR_IGNORE', 'POS_STANDING', 80, 20, 12, '', '!Create Spring!', ''),
    ('create water', (8, 3, 12, 11), (1, 1, 2, 2), 'spell_create_water', 'TAR_OBJ_INV', 'POS_STANDING', 13, 5, 12, '', '!Create Water!', ''),
    ('cure blindness', (53, 6, 53, 8), (1, 1, 2, 2), 'spell_cure_blindness', 'TAR_CHAR_DEFENSIVE', 'POS_FIGHTING', 14, 5, 12, '', '!Cure Blindness!', ''),
    ('cure critical', (53, 13, 53, 19), (1, 1, 2, 2), 'spell_cure_critical', 'TAR_CHAR_DEFENSIVE', 'POS_FIGHTING', 15, 20, 12, '', '!Cure Critical!', ''),
    ('cure disease', (53, 13, 53, 14), (1, 1, 2, 2), 'spell_cure_disease', 'TAR_CHAR_DEFENSIVE', 'POS_STANDING', 501, 20, 12, '', '!Cure Disease!', ''),
    ('cure light', (53, 1, 53, 3), (1, 1, 2, 2), 'spell_cure_light', 'TAR_CHAR_DEFENSIVE', 'POS_FIGHTING', 16, 10, 12, '', '!Cure Light!', ''),
    ('cure poison', (53, 14, 53, 16), (1, 1, 2, 2), 'spell_cure_poison', 'TAR_CHAR_DEFENSIVE', 'POS_STANDING', 43, 5, 12, '', '!Cure Poison!', ''),
    ('cure serious', (53, 7, 53, 10), (1, 1, 2, 2), 'spell_cure_serious', 'TAR_CHAR_DEFENSIVE', 'POS_FIGHTING', 61, 15, 12, '', '!Cure Serious!', ''),
    ('curse', (18, 18, 26, 22), (1, 1, 2, 2), 'spell_curse', 'TAR_OBJ_CHAR_OFF', 'POS_FIGHTING', 17, 20, 12, 'curse', 'The curse wears off.', '$p is no longer impure.'),
    ('demonfire', (53, 34, 53, 45), (1, 1, 2, 2), 'spell_demonfire', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 505, 20, 12, 'torments', '!Demonfire!', ''),
    ('detect evil', (11, 4, 12, 53), (1, 1, 2, 2), 'spell_detect_evil', 'TAR_CHAR_SELF', 'POS_STANDING', 18, 5, 12, '', 'The red in your vision disappears.', ''),
    ('detect good', (11, 4, 12, 53), (1, 1, 2, 2), 'spell_detect_good', 'TAR_CHAR_SELF', 'POS_STANDING', 513, 5, 12, '', 'The gold in your vision disappears.', ''),
    ('detect hidden', (15, 11, 12, 53), (1, 1, 2, 2), 'spell_detect_hidden', 'TAR_CHAR_SELF', 'POS_STANDING', 44, 5, 12, '', 'You feel less aware of your surroundings.', ''),
    ('detect invis', (3, 8, 6, 53), (1, 1, 2, 2), 'spell_detect_invis', 'TAR_CHAR_SELF', 'POS_STANDING', 19, 5, 12, '', 'You no longer see invisible objects.', ''),
    ('detect magic', (2, 6, 5, 53), (1, 1, 2, 2), 'spell_detect_magic', 'TAR_CHAR_SELF', 'POS_STANDING', 20, 5, 12, '', 'The detect magic wears off.', ''),
    ('detect poison', (15, 7, 9, 53), (1, 1, 2, 2), 'spell_detect_poison', 'TAR_OBJ_INV', 'POS_STANDING', 21, 5, 12, '', '!Detect Poison!', ''),
    ('dispel evil', (53, 15, 53, 21), (1, 1, 2, 2), 'spell_dispel_evil', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 22, 15, 12, 'dispel evil', '!Dispel Evil!', ''),
    ('dispel good', (53, 15, 53, 21), (1, 1, 2, 2), 'spell_dispel_good', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 512, 15, 12, 'dispel good', '!Dispel Good!', ''),
    ('dispel magic', (16, 24, 30, 30), (1, 1, 2, 2), 'spell_dispel_magic', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 59, 15, 12, '', '!Dispel Magic!', ''),
    ('earthquake', (53, 10, 53, 14), (1, 1, 2, 2), 'spell_earthquake', 'TAR_IGNORE', 'POS_FIGHTING', 23, 15, 12, 'earthquake', '!Earthquake!', ''),
    ('enchant armor', (16, 53, 53, 53), (2, 2, 4, 4), 'spell_enchant_armor', 'TAR_OBJ_INV', 'POS_STANDING', 510, 100, 24, '', '!Enchant Armor!', ''),
    ('enchant weapon', (17, 53, 53, 53), (2, 2, 4, 4), 'spell_enchant_weapon', 'TAR_OBJ_INV', 'POS_STANDING', 24, 100, 24, '', '!Enchant Weapon!', ''),
    ('energy drain', (19, 22, 26, 23), (1, 1, 2, 2), 'spell_energy_drain', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 25, 35, 12, 'energy drain', '!Energy Drain!', ''),
    ('faerie fire', (6, 3, 5, 8), (1, 1, 2, 2), 'spell_faerie_fire', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 72, 5, 12, 'faerie fire', 'The pink aura around you fades away.', ''),
    ('faerie fog', (14, 21, 16, 24), (1, 1, 2, 2), 'spell_faerie_fog', 'TAR_IGNORE', 'POS_STANDING', 73, 12, 12, 'faerie fog', '!Faerie Fog!', ''),
    ('farsight', (14, 16, 16, 53), (1, 1, 2, 2), 'spell_farsight', 'TAR_IGNORE', 'POS_STANDING', 521, 36, 20, 'farsight', '!Farsight!', ''),
    ('fireball', (22, 53, 30, 26), (1, 1, 2, 2), 'spell_fireball', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 26, 15, 12, 'fireball', '!Fireball!', ''),
    ('fireproof', (13, 12, 19, 18), (1, 1, 2, 2), 'spell_fireproof', 'TAR_OBJ_INV', 'POS_STANDING', 523, 10, 12, '', '', "$p's protective aura fades."),
    ('flamestrike', (53, 20, 53, 27), (1, 1, 2, 2), 'spell_flamestrike', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 65, 20, 12, 'flamestrike', '!Flamestrike!', ''),
    ('fly', (10, 18, 20, 22), (1, 1, 2, 2), 'spell_fly', 'TAR_CHAR_DEFENSIVE', 'POS_STANDING', 56, 10, 18, '', 'You slowly float to the ground.', ''),
    ('floating disc', (4, 10, 7, 16), (1, 1, 2, 2), 'spell_floating_disc', 'TAR_IGNORE', 'POS_STANDING', 522, 40, 24, '', '!Floating disc!', ''),
    ('frenzy', (53, 24, 53, 26), (1, 1, 2, 2), 'spell_frenzy', 'TAR_CHAR_DEFENSIVE', 'POS_STANDING', 504, 30, 24, '', 'Your rage ebbs.', ''),
    ('gate', (27, 17, 32, 28), (1, 1, 2, 2), 'spell_gate', 'TAR_IGNORE', 'POS_FIGHTING', 83, 80, 12, '', '!Gate!', ''),
    ('giant strength', (11, 53, 22, 20), (1, 1, 2, 2), 'spell_giant_strength', 'TAR_CHAR_DEFENSIVE', 'POS_STANDING', 39, 20, 12, '', 'You feel weaker.', ''),
    ('harm', (53, 23, 53, 28), (1, 1, 2, 2), 'spell_harm', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 27, 35, 12, 'harm spell', '!Harm!,\t\t', ''),
    ('haste', (21, 53, 26, 29), (1, 1, 2, 2), 'spell_haste', 'TAR_CHAR_DEFENSIVE', 'POS_FIGHTING', 502, 30, 12, '', 'You feel yourself slow down.', ''),
    ('heal', (53, 21, 33, 30), (1, 1, 2, 2), 'spell_heal', 'TAR_CHAR_DEFENSIVE', 'POS_FIGHTING', 28, 50, 12, '', '!Heal!', ''),
    ('heat metal', (53, 16, 53, 23), (1, 1, 2, 2), 'spell_heat_metal', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 516, 25, 18, 'spell', '!Heat Metal!', ''),
    ('holy word', (53, 36, 53, 42), (2, 2, 4, 4), 'spell_holy_word', 'TAR_IGNORE', 'POS_FIGHTING', 506, 200, 24, 'divine wrath', '!Holy Word!', ''),
    ('identify', (15, 16, 18, 53), (1, 1, 2, 2), 'spell_identify', 'TAR_OBJ_INV', 'POS_STANDING', 53, 12, 24, '', '!Identify!', ''),
    ('infravision', (9, 13, 10, 16), (1, 1, 2, 2), 'spell_infravision', 'TAR_CHAR_DEFENSIVE', 'POS_STANDING', 77, 5, 18, '', 'You no longer see in the dark.', ''),
    ('invisibility', (5, 53, 9, 53), (1, 1, 2, 2), 'spell_invis', 'TAR_OBJ_CHAR_DEF', 'POS_STANDING', 29, 5, 12, '', 'You are no longer invisible.', '$p fades into view.'),
    ('know alignment', (12, 9, 20, 53), (1, 1, 2, 2), 'spell_know_alignment', 'TAR_CHAR_DEFENSIVE', 'POS_FIGHTING', 58, 9, 12, '', '!Know Alignment!', ''),
    ('lightning bolt', (13, 23, 18, 16), (1, 1, 2, 2), 'spell_lightning_bolt', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 30, 15, 12, 'lightning bolt', '!Lightning Bolt!', ''),
    ('locate object', (9, 15, 11, 53), (1, 1, 2, 2), 'spell_locate_object', 'TAR_IGNORE', 'POS_STANDING', 31, 20, 18, '', '!Locate Object!', ''),
    ('magic missile', (1, 53, 2, 2), (1, 1, 2, 2), 'spell_magic_missile', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 32, 15, 12, 'magic missile', '!Magic Missile!', ''),
    ('mass healing', (53, 38, 53, 46), (2, 2, 4, 4), 'spell_mass_healing', 'TAR_IGNORE', 'POS_STANDING', 508, 100, 36, '', '!Mass Healing!', ''),
    ('mass invis', (22, 25, 31, 53), (1, 1, 2, 2), 'spell_mass_invis', 'TAR_IGNORE', 'POS_STANDING', 69, 20, 24, '', 'You are no longer invisible.', ''),
    ('nexus', (40, 35, 50, 45), (2, 2, 4, 4), 'spell_nexus', 'TAR_IGNORE', 'POS_STANDING', 520, 150, 36, '', '!Nexus!', ''),
    ('pass door', (24, 32, 25, 37), (1, 1, 2, 2), 'spell_pass_door', 'TAR_CHAR_SELF', 'POS_STANDING', 74, 20, 12, '', 'You feel solid again.', ''),
    ('plague', (23, 17, 36, 26), (1, 1, 2, 2), 'spell_plague', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 503, 20, 12, 'sickness', 'Your sores vanish.', ''),
    ('poison', (17, 12, 15, 21), (1, 1, 2, 2), 'spell_poison', 'TAR_OBJ_CHAR_OFF', 'POS_FIGHTING', 33, 10, 12, 'poison', 'You feel less sick.', 'The poison on $p dries up.'),
    ('portal', (35, 30, 45, 40), (2, 2, 4, 4), 'spell_portal', 'TAR_IGNORE', 'POS_STANDING', 519, 100, 24, '', '!Portal!', ''),
    ('protection evil', (12, 9, 17, 11), (1, 1, 2, 2), 'spell_protection_evil', 'TAR_CHAR_SELF', 'POS_STANDING', 34, 5, 12, '', 'You feel less protected.', ''),
    ('protection good', (12, 9, 17, 11), (1, 1, 2, 2), 'spell_protection_good', 'TAR_CHAR_SELF', 'POS_STANDING', 514, 5, 12, '', 'You feel less protected.', ''),
    ('ray of truth', (53, 35, 53, 47), (1, 1, 2, 2), 'spell_ray_of_truth', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 518, 20, 12, 'ray of truth', '!Ray of Truth!', ''),
    ('recharge', (9, 53, 53, 53), (1, 1, 2, 2), 'spell_recharge', 'TAR_OBJ_INV', 'POS_STANDING', 517, 60, 24, '', '!Recharge!', ''),
    ('refresh', (8, 5, 12, 9), (1, 1, 2, 2), 'spell_refresh', 'TAR_CHAR_DEFENSIVE', 'POS_STANDING', 81, 12, 18, 'refresh', '!Refresh!', ''),
    ('remove curse', (53, 18, 53, 22), (1, 1, 2, 2), 'spell_remove_curse', 'TAR_OBJ_CHAR_DEF', 'POS_STANDING', 35, 5, 12, '', '!Remove Curse!', ''),
    ('sanctuary', (36, 20, 42, 30), (1, 1, 2, 2), 'spell_sanctuary', 'TAR_CHAR_DEFENSIVE', 'POS_STANDING', 36, 75, 12, '', 'The white aura around your body fades.', ''),
    ('shield', (20, 35, 35, 40), (1, 1, 2, 2), 'spell_shield', 'TAR_CHAR_DEFENSIVE', 'POS_STANDING', 67, 12, 18, '', 'Your force shield shimmers then fades away.', ''),
    ('shocking grasp', (10, 53, 14, 13), (1, 1, 2, 2), 'spell_shocking_grasp', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 53, 15, 12, 'shocking grasp', '!Shocking Grasp!', ''),
    ('sleep', (10, 53, 11, 53), (1, 1, 2, 2), 'spell_sleep', 'TAR_CHAR_OFFENSIVE', 'POS_STANDING', 38, 15, 12, '', 'You feel less tired.', ''),
    ('slow', (23, 30, 29, 32), (1, 1, 2, 2), 'spell_slow', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 515, 30, 12, '', 'You feel yourself speed up.', ''),
    ('stone skin', (25, 40, 40, 45), (1, 1, 2, 2), 'spell_stone_skin', 'TAR_CHAR_SELF', 'POS_STANDING', 66, 12, 18, '', 'Your skin feels soft again.', ''),
    ('summon', (24, 12, 29, 22), (1, 1, 2, 2), 'spell_summon', 'TAR_IGNORE', 'POS_STANDING', 40, 50, 12, '', '!Summon!', ''),
    ('teleport', (13, 22, 25, 36), (1, 1, 2, 2), 'spell_teleport', 'TAR_CHAR_SELF', 'POS_FIGHTING', 2, 35, 12, '', '!Teleport!', ''),
    ('ventriloquate', (1, 53, 2, 53), (1, 1, 2, 2), 'spell_ventriloquate', 'TAR_IGNORE', 'POS_STANDING', 41, 5, 12, '', '!Ventriloquate!', ''),
    ('weaken', (11, 14, 16, 17), (1, 1, 2, 2), 'spell_weaken', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 68, 20, 12, 'spell', 'You feel stronger.', ''),
    ('word of recall', (32, 28, 40, 30), (1, 1, 2, 2), 'spell_word_of_recall', 'TAR_CHAR_SELF', 'POS_RESTING', 42, 5, 12, '', '!Word of Recall!', ''),
    ('acid breath', (31, 32, 33, 34), (1, 1, 2, 2), 'spell_acid_breath', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 200, 100, 24, 'blast of acid', '!Acid Breath!', ''),
    ('fire breath', (40, 45, 50, 51), (1, 1, 2, 2), 'spell_fire_breath', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 201, 200, 24, 'blast of flame', 'The smoke leaves your eyes.', ''),
    ('frost breath', (34, 36, 38, 40), (1, 1, 2, 2), 'spell_frost_breath', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 202, 125, 24, 'blast of frost', '!Frost Breath!', ''),
    ('gas breath', (39, 43, 47, 50), (1, 1, 2, 2), 'spell_gas_breath', 'TAR_IGNORE', 'POS_FIGHTING', 203, 175, 24, 'blast of gas', '!Gas Breath!', ''),
    ('lightning breath', (37, 40, 43, 46), (1, 1, 2, 2), 'spell_lightning_breath', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 204, 150, 24, 'blast of lightning', '!Lightning Breath!', ''),
    ('general purpose', (53, 53, 53, 53), (0, 0, 0, 0), 'spell_general_purpose', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 401, 0, 12, 'general purpose ammo', '!General Purpose Ammo!', ''),
    ('high explosive', (53, 53, 53, 53), (0, 0, 0, 0), 'spell_high_explosive', 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 402, 0, 12, 'high explosive ammo', '!High Explosive Ammo!', ''),
    ('axe', (1, 1, 1, 1), (6, 6, 5, 4), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Axe!', ''),
    ('dagger', (1, 1, 1, 1), (2, 3, 2, 2), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Dagger!', ''),
    ('flail', (1, 1, 1, 1), (6, 3, 6, 4), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Flail!', ''),
    ('mace', (1, 1, 1, 1), (5, 2, 3, 3), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Mace!', ''),
    ('polearm', (1, 1, 1, 1), (6, 6, 6, 4), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Polearm!', ''),
    ('shield block', (1, 1, 1, 1), (6, 4, 6, 2), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Shield!', ''),
    ('spear', (1, 1, 1, 1), (4, 4, 4, 3), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Spear!', ''),
    ('sword', (1, 1, 1, 1), (5, 6, 3, 2), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!sword!', ''),
    ('whip', (1, 1, 1, 1), (6, 5, 5, 4), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Whip!', ''),
    ('backstab', (53, 53, 1, 53), (0, 0, 5, 0), None, 'TAR_IGNORE', 'POS_STANDING', 0, 0, 24, 'backstab', '!Backstab!', ''),
    ('bash', (53, 53, 53, 1), (0, 0, 0, 4), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 24, 'bash', '!Bash!', ''),
    ('berserk', (53, 53, 53, 18), (0, 0, 0, 5), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 24, '', 'You feel your pulse slow down.', ''),
    ('dirt kicking', (53, 53, 3, 3), (0, 0, 4, 4), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 24, 'kicked dirt', 'You rub the dirt out of your eyes.', ''),
    ('disarm', (53, 53, 12, 11), (0, 0, 6, 4), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 24, '', '!Disarm!', ''),
    ('dodge', (20, 22, 1, 13), (8, 8, 4, 6), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Dodge!', ''),
    ('enhanced damage', (45, 30, 25, 1), (10, 9, 5, 3), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Enhanced Damage!', ''),
    ('envenom', (53, 53, 10, 53), (0, 0, 4, 0), None, 'TAR_IGNORE', 'POS_RESTING', 0, 0, 36, '', '!Envenom!', ''),
    ('hand to hand', (25, 10, 15, 6), (8, 5, 6, 4), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Hand to Hand!', ''),
    ('kick', (53, 12, 14, 8), (0, 4, 6, 3), None, 'TAR_CHAR_OFFENSIVE', 'POS_FIGHTING', 0, 0, 12, 'kick', '!Kick!', ''),
    ('parry', (22, 20, 13, 1), (8, 8, 6, 4), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Parry!', ''),
    ('rescue', (53, 53, 53, 1), (0, 0, 0, 4), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 12, '', '!Rescue!', ''),
    ('trip', (53, 53, 1, 15), (0, 0, 4, 8), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 24, 'trip', '!Trip!', ''),
    ('second attack', (30, 24, 12, 5), (10, 8, 5, 3), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Second Attack!', ''),
    ('third attack', (53, 53, 24, 12), (0, 0, 10, 4), None, 'TAR_IGNORE', 'POS_FIGHTING', 0, 0, 0, '', '!Third Attack!', ''),
    ('fast healing', (15, 9, 16, 6), (8, 5, 6, 4), None, 'TAR_IGNORE', 'POS_SLEEPING', 0, 0, 0, '', '!Fast Healing!', ''),
    ('haggle', (7, 18, 1, 14), (5, 8, 3, 6), None, 'TAR_IGNORE', 'POS_RESTING', 0, 0, 0, '', '!Haggle!', ''),
    ('hide', (53, 53, 1, 12), (0, 0, 4, 6), None, 'TAR_IGNORE', 'POS_RESTING', 0, 0, 12, '', '!Hide!', ''),
    ('lore', (10, 10, 6, 20), (6, 6, 4, 8), None, 'TAR_IGNORE', 'POS_RESTING', 0, 0, 36, '', '!Lore!', ''),
    ('meditation', (6, 6, 15, 15), (5, 5, 8, 8), None, 'TAR_IGNORE', 'POS_SLEEPING', 0, 0, 0, '', 'Meditation', ''),
    ('peek', (8, 21, 1, 14), (5, 7, 3, 6), None, 'TAR_IGNORE', 'POS_STANDING', 0, 0, 0, '', '!Peek!', ''),
    ('pick lock', (25, 25, 7, 25), (8, 8, 4, 8), None, 'TAR_IGNORE', 'POS_STANDING', 0, 0, 12, '', '!Pick!', ''),
    ('sneak', (53, 53, 4, 10), (0, 0, 4, 6), None, 'TAR_IGNORE', 'POS_STANDING', 0, 0, 12, '', 'You no longer feel stealthy.', ''),
    ('steal', (53, 53, 5, 53), (0, 0, 4, 0), None, 'TAR_IGNORE', 'POS_STANDING', 0, 0, 24, '', '!Steal!', ''),
    ('scrolls', (1, 1, 1, 1), (2, 3, 5, 8), None, 'TAR_IGNORE', 'POS_STANDING', 0, 0, 24, '', '!Scrolls!', ''),
    ('staves', (1, 1, 1, 1), (2, 3, 5, 8), None, 'TAR_IGNORE', 'POS_STANDING', 0, 0, 12, '', '!Staves!', ''),
    ('wands', (1, 1, 1, 1), (2, 3, 5, 8), None, 'TAR_IGNORE', 'POS_STANDING', 0, 0, 12, '', '!Wands!', ''),
    ('recall', (1, 1, 1, 1), (2, 2, 2, 2), None, 'TAR_IGNORE', 'POS_STANDING', 0, 0, 12, '', '!Recall!', ''),
)

STOCK_GROUPS = (
    ('rom basics', (0, 0, 0, 0), ('scrolls', 'staves', 'wands', 'recall')),
    ('mage basics', (0, -1, -1, -1), ('dagger',)),
    ('cleric basics', (-1, 0, -1, -1), ('mace',)),
    ('thief basics', (-1, -1, 0, -1), ('dagger', 'steal')),
    ('warrior basics', (-1, -1, -1, 0), ('sword', 'second attack')),
    ('mage default', (40, -1, -1, -1), ('lore', 'beguiling', 'combat', 'detection', 'enhancement', 'illusion', 'maladictions', 'protective', 'transportation', 'weather')),
    ('cleric default', (-1, 40, -1, -1), ('flail', 'attack', 'creation', 'curative', 'benedictions', 'detection', 'healing', 'maladictions', 'protective', 'shield block', 'transportation', 'weather')),
    ('thief default', (-1, -1, 40, -1), ('mace', 'sword', 'backstab', 'disarm', 'dodge', 'second attack', 'trip', 'hide', 'peek', 'pick lock', 'sneak')),
    ('warrior default', (-1, -1, -1, 40), ('weaponsmaster', 'shield block', 'bash', 'disarm', 'enhanced damage', 'parry', 'rescue', 'third attack')),
    ('weaponsmaster', (40, 40, 40, 20), ('axe', 'dagger', 'flail', 'mace', 'polearm', 'spear', 'sword', 'whip')),
    ('attack', (-1, 5, -1, 8), ('demonfire', 'dispel evil', 'dispel good', 'earthquake', 'flamestrike', 'heat metal', 'ray of truth')),
    ('beguiling', (4, -1, 6, -1), ('calm', 'charm person', 'sleep')),
    ('benedictions', (-1, 4, -1, 8), ('bless', 'calm', 'frenzy', 'holy word', 'remove curse')),
    ('combat', (6, -1, 10, 9), ('acid blast', 'burning hands', 'chain lightning', 'chill touch', 'colour spray', 'fireball', 'lightning bolt', 'magic missile', 'shocking grasp')),
    ('creation', (4, 4, 8, 8), ('continual light', 'create food', 'create spring', 'create water', 'create rose', 'floating disc')),
    ('curative', (-1, 4, -1, 8), ('cure blindness', 'cure disease', 'cure poison')),
    ('detection', (4, 3, 6, -1), ('detect evil', 'detect good', 'detect hidden', 'detect invis', 'detect magic', 'detect poison', 'farsight', 'identify', 'know alignment', 'locate object')),
    ('draconian', (8, -1, -1, -1), ('acid breath', 'fire breath', 'frost breath', 'gas breath', 'lightning breath')),
    ('enchantment', (6, -1, -1, -1), ('enchant armor', 'enchant weapon', 'fireproof', 'recharge')),
    ('enhancement', (5, -1, 9, 9), ('giant strength', 'haste', 'infravision', 'refresh')),
    ('harmful', (-1, 3, -1, 6), ('cause critical', 'cause light', 'cause serious', 'harm')),
    ('healing', (-1, 3, -1, 6), ('cure critical', 'cure light', 'cure serious', 'heal', 'mass healing', 'refresh')),
    ('illusion', (4, -1, 7, -1), ('invis', 'mass invis', 'ventriloquate')),
    ('maladictions', (5, 5, 9, 9), ('blindness', 'change sex', 'curse', 'energy drain', 'plague', 'poison', 'slow', 'weaken')),
    ('protective', (4, 4, 7, 8), ('armor', 'cancellation', 'dispel magic', 'fireproof', 'protection evil', 'protection good', 'sanctuary', 'shield', 'stone skin')),
    ('transportation', (4, 4, 8, 9), ('fly', 'gate', 'nexus', 'pass door', 'portal', 'summon', 'teleport', 'word of recall')),
    ('weather', (4, 4, 8, 8), ('call lightning', 'control weather', 'faerie fire', 'faerie fog', 'lightning bolt')),
)

STOCK_COMMANDS = (
    ('north', 'do_north', 'POS_STANDING', 0, 'LOG_NEVER', 0),
    ('east', 'do_east', 'POS_STANDING', 0, 'LOG_NEVER', 0),
    ('south', 'do_south', 'POS_STANDING', 0, 'LOG_NEVER', 0),
    ('west', 'do_west', 'POS_STANDING', 0, 'LOG_NEVER', 0),
    ('up', 'do_up', 'POS_STANDING', 0, 'LOG_NEVER', 0),
    ('down', 'do_down', 'POS_STANDING', 0, 'LOG_NEVER', 0),
    ('at', 'do_at', 'POS_DEAD', 'L6', 'LOG_NORMAL', 1),
    ('cast', 'do_cast', 'POS_FIGHTING', 0, 'LOG_NORMAL', 1),
    ('auction', 'do_auction', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('buy', 'do_buy', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('channels', 'do_channels', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('exits', 'do_exits', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('get', 'do_get', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('goto', 'do_goto', 'POS_DEAD', 'L8', 'LOG_NORMAL', 1),
    ('group', 'do_group', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('guild', 'do_guild', 'POS_DEAD', 'L4', 'LOG_ALWAYS', 1),
    ('hit', 'do_kill', 'POS_FIGHTING', 0, 'LOG_NORMAL', 0),
    ('inventory', 'do_inventory', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('kill', 'do_kill', 'POS_FIGHTING', 0, 'LOG_NORMAL', 1),
    ('look', 'do_look', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('clan', 'do_clantalk', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('music', 'do_music', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('order', 'do_order', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('practice', 'do_practice', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('rest', 'do_rest', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('sit', 'do_sit', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('sockets', 'do_sockets', 'POS_DEAD', 'L4', 'LOG_NORMAL', 1),
    ('stand', 'do_stand', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('tell', 'do_tell', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('unlock', 'do_unlock', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('wield', 'do_wear', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('wizhelp', 'do_wizhelp', 'POS_DEAD', 'IM', 'LOG_NORMAL', 1),
    ('affects', 'do_affects', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('areas', 'do_areas', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('bug', 'do_bug', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('changes', 'do_changes', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('commands', 'do_commands', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('compare', 'do_compare', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('consider', 'do_consider', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('count', 'do_count', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('credits', 'do_credits', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('equipment', 'do_equipment', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('examine', 'do_examine', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('help', 'do_help', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('idea', 'do_idea', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('info', 'do_groups', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('motd', 'do_motd', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('news', 'do_news', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('read', 'do_read', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('report', 'do_report', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('rules', 'do_rules', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('score', 'do_score', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('skills', 'do_skills', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('socials', 'do_socials', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('show', 'do_show', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('spells', 'do_spells', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('story', 'do_story', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('time', 'do_time', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('typo', 'do_typo', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('weather', 'do_weather', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('who', 'do_who', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('whois', 'do_whois', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('wizlist', 'do_wizlist', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('worth', 'do_worth', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('alia', 'do_alia', 'POS_DEAD', 0, 'LOG_NORMAL', 0),
    ('alias', 'do_alias', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('autolist', 'do_autolist', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('autoassist', 'do_autoassist', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('autoexit', 'do_autoexit', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('autogold', 'do_autogold', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('autoloot', 'do_autoloot', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('autosac', 'do_autosac', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('autosplit', 'do_autosplit', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('brief', 'do_brief', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('combine', 'do_combine', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('compact', 'do_compact', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('description', 'do_description', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('delet', 'do_delet', 'POS_DEAD', 0, 'LOG_ALWAYS', 0),
    ('delete', 'do_delete', 'POS_STANDING', 0, 'LOG_ALWAYS', 1),
    ('nofollow', 'do_nofollow', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('noloot', 'do_noloot', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('nosummon', 'do_nosummon', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('outfit', 'do_outfit', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('password', 'do_password', 'POS_DEAD', 0, 'LOG_NEVER', 1),
    ('prompt', 'do_prompt', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('scroll', 'do_scroll', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('title', 'do_title', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('unalias', 'do_unalias', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('wimpy', 'do_wimpy', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('afk', 'do_afk', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('answer', 'do_answer', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('deaf', 'do_deaf', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('emote', 'do_emote', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('pmote', 'do_pmote', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('.', 'do_gossip', 'POS_SLEEPING', 0, 'LOG_NORMAL', 0),
    ('gossip', 'do_gossip', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    (',', 'do_emote', 'POS_RESTING', 0, 'LOG_NORMAL', 0),
    ('grats', 'do_grats', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('gtell', 'do_gtell', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    (';', 'do_gtell', 'POS_DEAD', 0, 'LOG_NORMAL', 0),
    ('note', 'do_note', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('pose', 'do_pose', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('question', 'do_question', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('quote', 'do_quote', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('quiet', 'do_quiet', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('reply', 'do_reply', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('replay', 'do_replay', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('say', 'do_say', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ("'", 'do_say', 'POS_RESTING', 0, 'LOG_NORMAL', 0),
    ('shout', 'do_shout', 'POS_RESTING', 3, 'LOG_NORMAL', 1),
    ('unread', 'do_unread', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('yell', 'do_yell', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('brandish', 'do_brandish', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('close', 'do_close', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('drink', 'do_drink', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('drop', 'do_drop', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('eat', 'do_eat', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('envenom', 'do_envenom', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('fill', 'do_fill', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('give', 'do_give', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('heal', 'do_heal', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('hold', 'do_wear', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('list', 'do_list', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('lock', 'do_lock', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('open', 'do_open', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('pick', 'do_pick', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('pour', 'do_pour', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('put', 'do_put', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('quaff', 'do_quaff', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('recite', 'do_recite', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('remove', 'do_remove', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('sell', 'do_sell', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('take', 'do_get', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('sacrifice', 'do_sacrifice', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('junk', 'do_sacrifice', 'POS_RESTING', 0, 'LOG_NORMAL', 0),
    ('tap', 'do_sacrifice', 'POS_RESTING', 0, 'LOG_NORMAL', 0),
    ('value', 'do_value', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('wear', 'do_wear', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('zap', 'do_zap', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('backstab', 'do_backstab', 'POS_FIGHTING', 0, 'LOG_NORMAL', 1),
    ('bash', 'do_bash', 'POS_FIGHTING', 0, 'LOG_NORMAL', 1),
    ('bs', 'do_backstab', 'POS_FIGHTING', 0, 'LOG_NORMAL', 0),
    ('berserk', 'do_berserk', 'POS_FIGHTING', 0, 'LOG_NORMAL', 1),
    ('dirt', 'do_dirt', 'POS_FIGHTING', 0, 'LOG_NORMAL', 1),
    ('disarm', 'do_disarm', 'POS_FIGHTING', 0, 'LOG_NORMAL', 1),
    ('flee', 'do_flee', 'POS_FIGHTING', 0, 'LOG_NORMAL', 1),
    ('kick', 'do_kick', 'POS_FIGHTING', 0, 'LOG_NORMAL', 1),
    ('murde', 'do_murde', 'POS_FIGHTING', 0, 'LOG_NORMAL', 0),
    ('murder', 'do_murder', 'POS_FIGHTING', 5, 'LOG_ALWAYS', 1),
    ('rescue', 'do_rescue', 'POS_FIGHTING', 0, 'LOG_NORMAL', 0),
    ('trip', 'do_trip', 'POS_FIGHTING', 0, 'LOG_NORMAL', 1),
    ('enter', 'do_enter', 'POS_STANDING', 0, 'LOG_NORMAL', 1),
    ('follow', 'do_follow', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('gain', 'do_gain', 'POS_STANDING', 0, 'LOG_NORMAL', 1),
    ('go', 'do_enter', 'POS_STANDING', 0, 'LOG_NORMAL', 0),
    ('groups', 'do_groups', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('hide', 'do_hide', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('play', 'do_play', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('qui', 'do_qui', 'POS_DEAD', 0, 'LOG_NORMAL', 0),
    ('quit', 'do_quit', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('recall', 'do_recall', 'POS_FIGHTING', 0, 'LOG_NORMAL', 1),
    ('/', 'do_recall', 'POS_FIGHTING', 0, 'LOG_NORMAL', 0),
    ('rent', 'do_rent', 'POS_DEAD', 0, 'LOG_NORMAL', 0),
    ('save', 'do_save', 'POS_DEAD', 0, 'LOG_NORMAL', 1),
    ('sleep', 'do_sleep', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('sneak', 'do_sneak', 'POS_STANDING', 0, 'LOG_NORMAL', 1),
    ('split', 'do_split', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('steal', 'do_steal', 'POS_STANDING', 0, 'LOG_NORMAL', 1),
    ('train', 'do_train', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('visible', 'do_visible', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('wake', 'do_wake', 'POS_SLEEPING', 0, 'LOG_NORMAL', 1),
    ('where', 'do_where', 'POS_RESTING', 0, 'LOG_NORMAL', 1),
    ('advance', 'do_advance', 'POS_DEAD', 'ML', 'LOG_ALWAYS', 1),
    ('dump', 'do_dump', 'POS_DEAD', 'ML', 'LOG_ALWAYS', 0),
    ('trust', 'do_trust', 'POS_DEAD', 'ML', 'LOG_ALWAYS', 1),
    ('violate', 'do_violate', 'POS_DEAD', 'ML', 'LOG_ALWAYS', 1),
    ('allow', 'do_allow', 'POS_DEAD', 'L2', 'LOG_ALWAYS', 1),
    ('ban', 'do_ban', 'POS_DEAD', 'L2', 'LOG_ALWAYS', 1),
    ('deny', 'do_deny', 'POS_DEAD', 'L1', 'LOG_ALWAYS', 1),
    ('disconnect', 'do_disconnect', 'POS_DEAD', 'L3', 'LOG_ALWAYS', 1),
    ('flag', 'do_flag', 'POS_DEAD', 'L4', 'LOG_ALWAYS', 1),
    ('freeze', 'do_freeze', 'POS_DEAD', 'L4', 'LOG_ALWAYS', 1),
    ('permban', 'do_permban', 'POS_DEAD', 'L1', 'LOG_ALWAYS', 1),
    ('protect', 'do_protect', 'POS_DEAD', 'L1', 'LOG_ALWAYS', 1),
    ('reboo', 'do_reboo', 'POS_DEAD', 'L1', 'LOG_NORMAL', 0),
    ('reboot', 'do_reboot', 'POS_DEAD', 'L1', 'LOG_ALWAYS', 1),
    ('set', 'do_set', 'POS_DEAD', 'L2', 'LOG_ALWAYS', 1),
    ('shutdow', 'do_shutdow', 'POS_DEAD', 'L1', 'LOG_NORMAL', 0),
    ('shutdown', 'do_shutdown', 'POS_DEAD', 'L1', 'LOG_ALWAYS', 1),
    ('wizlock', 'do_wizlock', 'POS_DEAD', 'L2', 'LOG_ALWAYS', 1),
    ('force', 'do_force', 'POS_DEAD', 'L7', 'LOG_ALWAYS', 1),
    ('load', 'do_load', 'POS_DEAD', 'L4', 'LOG_ALWAYS', 1),
    ('newlock', 'do_newlock', 'POS_DEAD', 'L4', 'LOG_ALWAYS', 1),
    ('nochannels', 'do_nochannels', 'POS_DEAD', 'L5', 'LOG_ALWAYS', 1),
    ('noemote', 'do_noemote', 'POS_DEAD', 'L5', 'LOG_ALWAYS', 1),
    ('noshout', 'do_noshout', 'POS_DEAD', 'L5', 'LOG_ALWAYS', 1),
    ('notell', 'do_notell', 'POS_DEAD', 'L5', 'LOG_ALWAYS', 1),
    ('pecho', 'do_pecho', 'POS_DEAD', 'L4', 'LOG_ALWAYS', 1),
    ('pardon', 'do_pardon', 'POS_DEAD', 'L3', 'LOG_ALWAYS', 1),
    ('purge', 'do_purge', 'POS_DEAD', 'L4', 'LOG_ALWAYS', 1),
    ('restore', 'do_restore', 'POS_DEAD', 'L4', 'LOG_ALWAYS', 1),
    ('sla', 'do_sla', 'POS_DEAD', 'L3', 'LOG_NORMAL', 0),
    ('slay', 'do_slay', 'POS_DEAD', 'L3', 'LOG_ALWAYS', 1),
    ('teleport', 'do_transfer', 'POS_DEAD', 'L5', 'LOG_ALWAYS', 1),
    ('transfer', 'do_transfer', 'POS_DEAD', 'L5', 'LOG_ALWAYS', 1),
    ('poofin', 'do_bamfin', 'POS_DEAD', 'L8', 'LOG_NORMAL', 1),
    ('poofout', 'do_bamfout', 'POS_DEAD', 'L8', 'LOG_NORMAL', 1),
    ('gecho', 'do_echo', 'POS_DEAD', 'L4', 'LOG_ALWAYS', 1),
    ('holylight', 'do_holylight', 'POS_DEAD', 'IM', 'LOG_NORMAL', 1),
    ('incognito', 'do_incognito', 'POS_DEAD', 'IM', 'LOG_NORMAL', 1),
    ('invis', 'do_invis', 'POS_DEAD', 'IM', 'LOG_NORMAL', 0),
    ('log', 'do_log', 'POS_DEAD', 'L1', 'LOG_ALWAYS', 1),
    ('memory', 'do_memory', 'POS_DEAD', 'IM', 'LOG_NORMAL', 1),
    ('mwhere', 'do_mwhere', 'POS_DEAD', 'IM', 'LOG_NORMAL', 1),
    ('owhere', 'do_owhere', 'POS_DEAD', 'IM', 'LOG_NORMAL', 1),
    ('peace', 'do_peace', 'POS_DEAD', 'L5', 'LOG_NORMAL', 1),
    ('penalty', 'do_penalty', 'POS_DEAD', 'L7', 'LOG_NORMAL', 1),
    ('echo', 'do_recho', 'POS_DEAD', 'L6', 'LOG_ALWAYS', 1),
    ('return', 'do_return', 'POS_DEAD', 'L6', 'LOG_NORMAL', 1),
    ('snoop', 'do_snoop', 'POS_DEAD', 'L5', 'LOG_ALWAYS', 1),
    ('stat', 'do_stat', 'POS_DEAD', 'IM', 'LOG_NORMAL', 1),
    ('string', 'do_string', 'POS_DEAD', 'L5', 'LOG_ALWAYS', 1),
    ('switch', 'do_switch', 'POS_DEAD', 'L6', 'LOG_ALWAYS', 1),
    ('wizinvis', 'do_invis', 'POS_DEAD', 'IM', 'LOG_NORMAL', 1),
    ('vnum', 'do_vnum', 'POS_DEAD', 'L4', 'LOG_NORMAL', 1),
    ('zecho', 'do_zecho', 'POS_DEAD', 'L4', 'LOG_ALWAYS', 1),
    ('clone', 'do_clone', 'POS_DEAD', 'L5', 'LOG_ALWAYS', 1),
    ('wiznet', 'do_wiznet', 'POS_DEAD', 'IM', 'LOG_NORMAL', 1),
    ('immtalk', 'do_immtalk', 'POS_DEAD', 'IM', 'LOG_NORMAL', 1),
    ('imotd', 'do_imotd', 'POS_DEAD', 'IM', 'LOG_NORMAL', 1),
    (':', 'do_immtalk', 'POS_DEAD', 'IM', 'LOG_NORMAL', 0),
    ('smote', 'do_smote', 'POS_DEAD', 'IM', 'LOG_NORMAL', 1),
    ('prefi', 'do_prefi', 'POS_DEAD', 'IM', 'LOG_NORMAL', 0),
    ('prefix', 'do_prefix', 'POS_DEAD', 'IM', 'LOG_NORMAL', 1),
)

STOCK_SPECS = (
    'spec_breath_any',
    'spec_breath_acid',
    'spec_breath_fire',
    'spec_breath_frost',
    'spec_breath_gas',
    'spec_breath_lightning',
    'spec_cast_adept',
    'spec_cast_cleric',
    'spec_cast_judge',
    'spec_cast_mage',
    'spec_cast_undead',
    'spec_executioner',
    'spec_fido',
    'spec_guard',
    'spec_janitor',
    'spec_mayor',
    'spec_poison',
    'spec_thief',
    'spec_nasty',
    'spec_troll_member',
    'spec_ogre_member',
    'spec_patrolman',
)
# fmt: on


# Stock cmd_table rows whose do_fun is a one-line wrapper,
# `do_function(ch, &do_Y, ARG)`. The port registers do_Y directly with ARG
# as the command's default_arg (None when the wrapper passes `argument`).
STOCK_WRAPPERS = {
    "do_motd": ("do_help", "motd"),
    "do_imotd": ("do_help", "imotd"),
    "do_rules": ("do_help", "rules"),
    "do_story": ("do_help", "story"),
    "do_wizlist": ("do_help", "wizlist"),
    "do_credits": ("do_help", "diku"),
    "do_read": ("do_look", None),
}
# Same function, different Python name (do_flags.py implements flags.c:do_flag).
PORT_FUN_NAMES = {"do_flag": "do_flags"}


def _const(value):
    return value if isinstance(value, int) else getattr(merc, value)


# --- const.c skill_table -----------------------------------------------------


# Divergences the Task 19 audit found and left for wave 3
# (docs/superpowers/plans/2026-10-07-parity-wave-3-backlog.md).
KNOWN_SKILL_DIVERGENCES = {
    "reserved": (
        "wave-3 backlog: stock's NULL spell_fun keeps 'reserved' out of "
        "`gain list` and the creation skill list; the port has no NULL "
        "spell_fun (None means spell_null), so it lists 'reserved 99'"
    ),
}


def _skill_params():
    for row in STOCK_SKILLS:
        reason = KNOWN_SKILL_DIVERGENCES.get(row[0])
        marks = [pytest.mark.xfail(strict=True, reason=reason)] if reason else []
        yield pytest.param(row, id=row[0], marks=marks)


@pytest.mark.parametrize("row", list(_skill_params()))
def test_skill_table_entry_matches_stock(booted_world, row):
    name, levels, ratings, fun, target, pos, slot, mana, beats, noun, off, obj = row
    sk = const.skill_table.get(name)
    assert sk is not None, "stock skill %r is missing from skill_table" % name
    stock = dict(
        skill_level=levels,
        rating=ratings,
        spell_fun=fun,
        target=_const(target),
        minimum_position=_const(pos),
        slot=slot,
        min_mana=mana,
        beats=beats,
        noun_damage=noun,
        msg_off=off,
        msg_obj=obj,
    )
    port = dict(
        skill_level=tuple(sk.skill_level[c] for c in CLASSES),
        rating=tuple(sk.rating[c] for c in CLASSES),
        spell_fun=getattr(sk.spell_fun, "__name__", None),
        target=sk.target,
        minimum_position=sk.minimum_position,
        slot=sk.slot,
        min_mana=sk.min_mana,
        beats=sk.beats,
        noun_damage=sk.noun_damage or "",
        msg_off=sk.msg_off or "",
        msg_obj=sk.msg_obj or "",
    )
    diff = {k: (stock[k], port[k]) for k in stock if stock[k] != port[k]}
    assert not diff, "%s (stock, port): %r" % (name, diff)


def test_skill_table_is_in_stock_order(booted_world):
    """Stock skill_lookup and find_spell take the first prefix match in
    const.c order. Spells register at import and table skills load from
    JSON, so the port must put the merged table back into stock order."""
    stock = [row[0] for row in STOCK_SKILLS]
    port = [name for name in const.skill_table if name in set(stock)]
    assert port == stock


def test_prefix_lookups_pick_the_stock_first_match(booted_world):
    """`fire` is fireball in stock (fireball comes before the dragon breaths
    in const.c); the port's load order made it fire breath. A mage who knows
    both and types `cast fire` casts fireball in stock."""
    assert handler_magic.skill_lookup("fire") == "fireball"
    assert handler_magic.skill_lookup("ga") == "gate"
    pc = make_pc(name="Prefixmage", guild="mage", level=45)
    pc.learned["fireball"] = 75
    pc.learned["fire breath"] = 75
    assert handler_magic.find_spell(pc, "fire").name == "fireball"


# --- spell_ventriloquate, now registered -------------------------------------


def test_cast_ventriloquate_end_to_end(booted_world, monkeypatch, discord):
    """A level-5 mage (stock level 1) casts it through `cast`. Each awake
    listener gets stock's believing line, or the skeptical one when
    saves_spell succeeds. The listener whose name is exactly the speaker
    word hears nothing (stock is_exact_name); a name that only starts with
    it still hears. The caster does not utter the spell's words."""
    monkeypatch.setattr(random, "randint", lambda a, b: 1)  # win the concentration roll
    caster = make_pc(name="Ventcaster", guild="mage", level=5, room_vnum=3001)
    believer = make_pc(name="Ventbeliever", room_vnum=3001)
    skeptic = make_pc(name="Ventskeptic", room_vnum=3001)
    speaker = make_pc(name="Ventdummy", room_vnum=3001)
    longer = make_pc(name="Ventdummyx", room_vnum=3001)
    sleeper = make_pc(name="Ventsleeper", room_vnum=3001)
    sleeper.position = merc.POS_SLEEPING
    monkeypatch.setattr(handler_magic, "saves_spell", lambda level, vch, dam_type: vch is skeptic)
    caster.learned["ventriloquate"] = 100
    caster.mana = 100
    listeners = (believer, skeptic, speaker, longer, sleeper)
    marks = {pc.name: len(pc.captured) for pc in listeners}

    out = run(caster, "cast ventriloquate Ventdummy The gate is open")

    heard = {pc.name: "".join(pc.captured[marks[pc.name] :]) for pc in listeners}
    believed = "Ventdummy says 'The gate is open'.\n"
    doubted = "Someone makes ventdummy say 'The gate is open'.\n"
    assert out == believed, out
    assert heard["Ventbeliever"] == believed, heard
    assert heard["Ventskeptic"] == doubted, heard
    assert heard["Ventdummy"] == "", heard
    assert heard["Ventdummyx"] == believed, heard
    assert heard["Ventsleeper"] == "", heard
    # mana_cost: max(min_mana 5, 100 / (2 + 5 - 1)) = 16
    assert caster.mana == 100 - 16
    assert discord.drain() == []


# --- const.c group_table -----------------------------------------------------


@pytest.mark.parametrize("row", STOCK_GROUPS, ids=lambda row: row[0])
def test_group_table_entry_matches_stock(booted_world, row):
    name, ratings, members = row
    group = const.group_table.get(name)
    assert group is not None, "stock group %r is missing from group_table" % name
    assert tuple(group.rating[c] for c in CLASSES) == ratings
    assert tuple(group.spells) == members


def test_group_table_is_in_stock_order(booted_world):
    stock = [row[0] for row in STOCK_GROUPS]
    assert [name for name in const.group_table if name in set(stock)] == stock


def _pc_group_add(pc, name):
    pc.group_add(name, False)


def _skills_group_add(pc, name):
    skills.group_add(pc, name, False)


def _pc_group_remove(pc, name):
    pc.group_remove(name)


def _skills_group_remove(pc, name):
    skills.group_remove(pc, name)


@pytest.mark.parametrize(
    "pc_name, add, remove",
    [
        ("Illusionpc", _pc_group_add, _pc_group_remove),
        ("Illusionsk", _skills_group_add, _skills_group_remove),
    ],
    ids=["Pc.group_add", "skills.group_add"],
)
def test_illusion_group_teaches_and_removes_invisibility(booted_world, pc_name, add, remove):
    """Stock group "illusion" lists "invis"; stock group_add resolves it
    with skill_lookup (a prefix match), so it teaches "invisibility". The
    port matched the name exactly and taught nothing."""
    pc = make_pc(name=pc_name, guild="mage")
    add(pc, "illusion")
    assert {"invisibility", "mass invis", "ventriloquate"} <= set(pc.learned), pc.learned
    remove(pc, "illusion")
    assert not {"invisibility", "mass invis", "ventriloquate"} & set(pc.learned), pc.learned


# --- interp.c cmd_table ------------------------------------------------------


@pytest.mark.parametrize("row", STOCK_COMMANDS, ids=lambda row: row[0])
def test_command_table_entry_matches_stock(booted_world, row):
    name, do_fun, pos, level, log, show = row
    cmd = interp.cmd_table.get(name)
    assert cmd is not None, "stock command %r is missing from cmd_table" % name
    fun, default_arg = STOCK_WRAPPERS.get(do_fun, (PORT_FUN_NAMES.get(do_fun, do_fun), None))
    stock = dict(
        do_fun=fun,
        default_arg=default_arg,
        position=_const(pos),
        level=_const(level),
        log=_const(log),
        show=show,
    )
    port = dict(
        do_fun=cmd.do_fun.__name__,
        default_arg=cmd.default_arg,
        position=cmd.position,
        level=cmd.level,
        log=cmd.log,
        show=cmd.show,
    )
    diff = {k: (stock[k], port[k]) for k in stock if stock[k] != port[k]}
    assert not diff, "%s (stock, port): %r" % (name, diff)


def test_command_order_is_stock_order(booted_world):
    assert interp.COMMAND_ORDER == tuple(row[0] for row in STOCK_COMMANDS)


def test_credits_shows_the_diku_help(booted_world, discord):
    """Stock do_credits is do_help(ch, "diku"): the original DikuMUD team.
    The port showed the CREDITS help, which only describes the command."""
    pc = make_pc(name="Creditreader")
    out = run(pc, "credits")
    assert "Original game idea, concept, and design" in out, out
    assert discord.drain() == []


# --- special.c spec_table ----------------------------------------------------


def test_spec_table_matches_stock(booted_world):
    assert list(special.spec_table) == list(STOCK_SPECS)
    for name in STOCK_SPECS:
        assert special.spec_table[name].__name__ == name
