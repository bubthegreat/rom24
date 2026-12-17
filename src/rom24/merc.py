"""Stock merc.h: the constants, and the lists the game keeps its state in."""

from __future__ import annotations

import collections
import logging
import time
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from rom24.handler_game import HELP_DATA, SOCIAL_DATA
    from rom24.miniboa.telnet import TelnetClient

logger = logging.getLogger(__name__)

# Merc Setup
# Boot Time, Current Time. comm.boot_game sets boot_time from current_time
# before boot, as stock main() sets str_boot_time (`time` shows it).
boot_time: float = time.time()
current_time: int = 0

# Old Style Lists
descriptor_list: list[TelnetClient] = []
help_list: list[HELP_DATA] = []
greeting_list: list[HELP_DATA] = []
social_list: list[SOCIAL_DATA] = []

# Game Defines

# Wiznet Flags

MAX_TRADE = 5
MAX_GUILDROOMS = 2
MAX_STATS = 5
MAX_SKILL = 150
MAX_GROUP = 30
MAX_LEVEL = 60
MAX_ALIAS = 5  # stock merc.h 134
MAX_INPUT_LENGTH = 256
LEVEL_HERO = MAX_LEVEL - 9
LEVEL_IMMORTAL = MAX_LEVEL - 8

ML = MAX_LEVEL  # implementor */
L1 = MAX_LEVEL - 1  # creator */
L2 = MAX_LEVEL - 2  # supreme being */
L3 = MAX_LEVEL - 3  # deity */
L4 = MAX_LEVEL - 4  # god */
L5 = MAX_LEVEL - 5  # immortal */
L6 = MAX_LEVEL - 6  # demigod */
L7 = MAX_LEVEL - 7  # angel */
L8 = MAX_LEVEL - 8  # avatar */
IM = LEVEL_IMMORTAL  # avatar */
HE = LEVEL_HERO  # hero */

# TODO: RemoveDebug - switch to false
GDCF = True
GDF = True

# Global Constants
PULSE_PER_SECOND = 4
MILLISECONDS_PER_PULSE = float(1000.0 / PULSE_PER_SECOND)
PULSE_VIOLENCE = 3 * PULSE_PER_SECOND
PULSE_MOBILE = 4 * PULSE_PER_SECOND
PULSE_MUSIC = 6 * PULSE_PER_SECOND
PULSE_TICK = 60 * PULSE_PER_SECOND
PULSE_AREA = 120 * PULSE_PER_SECOND

# Time - Quarter of Day
SUN_DARK = 0
SUN_RISE = 1
SUN_LIGHT = 2
SUN_SET = 3

# Weather Defines
SKY_CLOUDLESS = 0
SKY_CLOUDY = 1
SKY_RAINING = 2
SKY_LIGHTNING = 3

# Dice Numbers
DICE_NUMBER = 0
DICE_TYPE = 1
DICE_BONUS = 2

# Target types
TAR_IGNORE = 0
TAR_CHAR_OFFENSIVE = 1
TAR_CHAR_DEFENSIVE = 2
TAR_CHAR_SELF = 3
TAR_OBJ_INV = 4
TAR_OBJ_CHAR_DEF = 5
TAR_OBJ_CHAR_OFF = 6

TARGET_CHAR = 0
TARGET_ITEM = 1
TARGET_ROOM = 2
TARGET_NONE = 3

# To types for act function
TO_ROOM = 0
TO_NOTVICT = 1
TO_VICT = 2
TO_CHAR = 3
TO_ALL = 4

# Log types
LOG_NORMAL = 0
LOG_ALWAYS = 1
LOG_NEVER = 2

# Damage classes
DAM_NONE = 0
DAM_BASH = 1
DAM_PIERCE = 2
DAM_SLASH = 3
DAM_FIRE = 4
DAM_COLD = 5
DAM_LIGHTNING = 6
DAM_ACID = 7
DAM_POISON = 8
DAM_NEGATIVE = 9
DAM_HOLY = 10
DAM_ENERGY = 11
DAM_MENTAL = 12
DAM_DISEASE = 13
DAM_DROWNING = 14
DAM_LIGHT = 15
DAM_OTHER = 16
DAM_HARM = 17
DAM_CHARM = 18
DAM_SOUND = 19

PAGELEN = 22

# Pc Tracking
max_on: int = 0

# Where definitions
TO_AFFECTS = 0
TO_OBJECT = 1
TO_IMMUNE = 2
TO_RESIST = 3
TO_VULN = 4
TO_WEAPON = 5

# Where an affect of a room works (handler_room.Room.affect_add; stock has
# none): its bits go to the room's affected_by, nowhere, or its room_flags.
TO_ROOM_AFFECTS = 0
TO_ROOM_CONST = 1
TO_ROOM_FLAGS = 2
# What an affect of a room changes by its modifier (its location).
APPLY_ROOM_NONE = 0
APPLY_ROOM_HEAL = 1
APPLY_ROOM_MANA = 2
APPLY_ROOM_SECT = 3

# Vulnerability States
IS_NORMAL = 0
IS_IMMUNE = 1
IS_RESISTANT = 2
IS_VULNERABLE = 3

# Hit or Undefined
TYPE_UNDEFINED = -1
TYPE_HIT = 1000

# Affected by Bits


## Character Defines


# Equipment Slot Strings - for use with displaying EQ to characters

eq_slot_strings = collections.OrderedDict(
    [
        ("light", "<used as light>     "),
        ("left_finger", "<worn on finger>    "),
        ("right_finger", "<worn on finger>    "),
        ("neck", "<worn around neck>  "),
        ("collar", "<worn around neck>  "),
        ("body", "<worn on torso>     "),
        ("head", "<worn on head>      "),
        ("legs", "<worn on legs>      "),
        ("feet", "<worn on feet>      "),
        ("hands", "<worn on hands>     "),
        ("arms", "<worn on arms>      "),
        ("off_hand", "<worn as shield>    "),
        ("about_body", "<worn about body>   "),
        ("waist", "<worn about waist>  "),
        ("left_wrist", "<worn around wrist> "),
        ("right_wrist", "<worn around wrist> "),
        ("main_hand", "<wielded>           "),
        ("held", "<held>              "),
        ("float", "<floating nearby>   "),
    ]
)

# Immunity Bits

# Resist Bits

# Vulnerable Bits

# Sexes
SEX_NEUTRAL = 0
SEX_MALE = 1
SEX_FEMALE = 2

# Stats
STAT_STR = 0
STAT_INT = 1
STAT_WIS = 2
STAT_DEX = 3
STAT_CON = 4

# Sizes
SIZE_TINY = 0
SIZE_SMALL = 1
SIZE_MEDIUM = 2
SIZE_LARGE = 3
SIZE_HUGE = 4
SIZE_GIANT = 5

# AC types */
AC_PIERCE = 0
AC_BASH = 1
AC_SLASH = 2
AC_EXOTIC = 3

# Positions
POS_DEAD = 0
POS_MORTAL = 1
POS_INCAP = 2
POS_STUNNED = 3
POS_SLEEPING = 4
POS_RESTING = 5
POS_SITTING = 6
POS_FIGHTING = 7
POS_STANDING = 8

# ACT bits for players.

# RT auto flags */

# RT personal flags */

# penalty flags */

# Player Conditions
COND_DRUNK = 0
COND_FULL = 1
COND_THIRST = 2
COND_HUNGER = 3

# RT Comm Flags

# Display Flags

# Comm Penalties

# Assist Bits

# ACT Bits for NPCs

# Offensive Bits

# Body Form Bits, descriptive

# Character Form Bits

# Body Parts Bits

# Parts Combat Bits


#### Room Defines

# Room Sector Types
SECT_INSIDE = 0
SECT_CITY = 1
SECT_FIELD = 2
SECT_FOREST = 3
SECT_HILLS = 4
SECT_MOUNTAIN = 5
SECT_WATER_SWIM = 6
SECT_WATER_NOSWIM = 7
SECT_UNUSED = 8
SECT_AIR = 9
SECT_DESERT = 10
SECT_MAX = 11

# Directions
DIR_NORTH = 0
DIR_EAST = 1
DIR_SOUTH = 2
DIR_WEST = 3
DIR_UP = 4
DIR_DOWN = 5

# Movement
dir_name = ["north", "east", "south", "west", "up", "down"]
rev_dir = [2, 3, 0, 1, 5, 4]
movement_loss = [1, 2, 2, 3, 4, 6, 4, 1, 6, 10, 6]

# Static Mobile VNUMs and mob groups (gangland), used by spec_troll/ogre_member
# MOB_VNUM_FIDO is stock merc.h's value: 3090 is the Midgaard kitten, not the
# fido (3062). The name is historical. fread_pet builds it for a bad pet vnum.
MOB_VNUM_FIDO = 3090
MOB_VNUM_PATROLMAN = 2106
GROUP_VNUM_TROLLS = 2100
GROUP_VNUM_OGRES = 2101

# Static Room VNUMs
ROOM_VNUM_LIMBO = 2
ROOM_VNUM_CHAT = 1200
ROOM_VNUM_TEMPLE = 3001
ROOM_VNUM_ALTAR = 3054
ROOM_VNUM_SCHOOL = 3700
ROOM_VNUM_BALANCE = 4500
ROOM_VNUM_CIRCLE = 4400
ROOM_VNUM_DEMISE = 4201
ROOM_VNUM_HONOR = 4300

# Room Flags

# Exit Flags


# Item Defines


# Apply Types
APPLY_NONE = 0
APPLY_STR = 1
APPLY_DEX = 2
APPLY_INT = 3
APPLY_WIS = 4
APPLY_CON = 5
APPLY_SEX = 6
APPLY_CLASS = 7
APPLY_LEVEL = 8
APPLY_AGE = 9
APPLY_HEIGHT = 10
APPLY_WEIGHT = 11
APPLY_MANA = 12
APPLY_HIT = 13
APPLY_MOVE = 14
APPLY_GOLD = 15
APPLY_EXP = 16
APPLY_AC = 17
APPLY_HITROLL = 18
APPLY_DAMROLL = 19
APPLY_SAVES = 20
APPLY_SAVING_PARA = 20
APPLY_SAVING_ROD = 21
APPLY_SAVING_PETRI = 22
APPLY_SAVING_BREATH = 23
APPLY_SAVING_SPELL = 24
APPLY_SPELL_AFFECT = 25

# Item types
ITEM_LIGHT = "light"
ITEM_SCROLL = "scroll"
ITEM_WAND = "wand"
ITEM_STAFF = "staff"
ITEM_WEAPON = "weapon"
ITEM_TREASURE = "treasure"
ITEM_ARMOR = "armor"
ITEM_POTION = "potion"
ITEM_CLOTHING = "clothing"
ITEM_FURNITURE = "furniture"
ITEM_TRASH = "trash"
ITEM_CONTAINER = "container"
ITEM_DRINK_CON = "drink"
ITEM_KEY = "key"
ITEM_FOOD = "food"
ITEM_MONEY = "money"
ITEM_BOAT = "boat"
ITEM_CORPSE_NPC = "npc_corpse"
ITEM_CORPSE_PC = "pc_corpse"
ITEM_FOUNTAIN = "fountain"
ITEM_PILL = "pill"
ITEM_PROTECT = "protect"
ITEM_MAP = "map"
ITEM_PORTAL = "portal"
ITEM_WARP_STONE = "warp_stone"
ITEM_ROOM_KEY = "room_key"
ITEM_GEM = "gem"
ITEM_JEWELRY = "jewelry"
ITEM_JUKEBOX = "jukebox"

# Legacy numeric item-type codes (as stored in shop ``buy_type`` tables and old
# .are files) mapped to the string ``item_type`` the engine uses everywhere
# else. Shops keep the numeric codes, so any code comparing an item's string
# type against a shop's buy list must translate through this table.
item_type_number = {
    1: ITEM_LIGHT,
    2: ITEM_SCROLL,
    3: ITEM_WAND,
    4: ITEM_STAFF,
    5: ITEM_WEAPON,
    8: ITEM_TREASURE,
    9: ITEM_ARMOR,
    10: ITEM_POTION,
    11: ITEM_CLOTHING,
    12: ITEM_FURNITURE,
    13: ITEM_TRASH,
    15: ITEM_CONTAINER,
    17: ITEM_DRINK_CON,
    18: ITEM_KEY,
    19: ITEM_FOOD,
    20: ITEM_MONEY,
    22: ITEM_BOAT,
    23: ITEM_CORPSE_NPC,
    24: ITEM_CORPSE_PC,
    25: ITEM_FOUNTAIN,
    26: ITEM_PILL,
    27: ITEM_PROTECT,
    28: ITEM_MAP,
    29: ITEM_PORTAL,
    30: ITEM_WARP_STONE,
    31: ITEM_ROOM_KEY,
    32: ITEM_GEM,
    33: ITEM_JEWELRY,
    34: ITEM_JUKEBOX,
}

# Weapon Types
WEAPON_EXOTIC = 0
WEAPON_SWORD = 1
WEAPON_DAGGER = 2
WEAPON_SPEAR = 3
WEAPON_MACE = 4
WEAPON_AXE = 5
WEAPON_FLAIL = 6
WEAPON_WHIP = 7
WEAPON_POLEARM = 8

# Item constants
OBJ_VNUM_SILVER_ONE = 1
OBJ_VNUM_GOLD_ONE = 2
OBJ_VNUM_GOLD_SOME = 3
OBJ_VNUM_SILVER_SOME = 4
OBJ_VNUM_COINS = 5
OBJ_VNUM_CORPSE_NPC = 10
OBJ_VNUM_CORPSE_PC = 11
OBJ_VNUM_SEVERED_HEAD = 12
OBJ_VNUM_TORN_HEART = 13
OBJ_VNUM_SLICED_ARM = 14
OBJ_VNUM_SLICED_LEG = 15
OBJ_VNUM_GUTS = 16
OBJ_VNUM_BRAINS = 17
OBJ_VNUM_MUSHROOM = 20
OBJ_VNUM_LIGHT_BALL = 21
OBJ_VNUM_SPRING = 22
OBJ_VNUM_DISC = 23
OBJ_VNUM_PORTAL = 25
OBJ_VNUM_ROSE = 1001
OBJ_VNUM_PIT = 3010
OBJ_VNUM_SCHOOL_MACE = 3700
OBJ_VNUM_SCHOOL_DAGGER = 3701
OBJ_VNUM_SCHOOL_SWORD = 3702
OBJ_VNUM_SCHOOL_SPEAR = 3717
OBJ_VNUM_SCHOOL_STAFF = 3718
OBJ_VNUM_SCHOOL_AXE = 3719
OBJ_VNUM_SCHOOL_FLAIL = 3720
OBJ_VNUM_SCHOOL_WHIP = 3721
OBJ_VNUM_SCHOOL_POLEARM = 3722
OBJ_VNUM_SCHOOL_VEST = 3703
OBJ_VNUM_SCHOOL_SHIELD = 3704
OBJ_VNUM_SCHOOL_BANNER = 3716
OBJ_VNUM_MAP = 3162
OBJ_VNUM_WHISTLE = 2116

# Gate Flags

# Furniture Flags

# Container Values (EG, Bags, etc)


# Item Bits
rom_wear_loc_map = {
    -1: None,
    0: "Light",
    1: "Left Finger",
    2: "Right Finger",
    3: "Neck",
    4: "Collar",
    5: "Body",
    6: "Head",
    7: "Legs",
    8: "Feet",
    9: "Hands",
    10: "Arms",
    11: "Off Hand",
    12: "About",
    13: "Waist",
    14: "Left Wrist",
    15: "Right Wrist",
    16: "Main Hand",
    17: "Held",
    18: "Float",
}

# * Equpiment wear locations.
# * Used in #RESETS: stock WEAR_* number (arg3 of an 'E' reset) -> port slot.

wear_num_to_str = collections.OrderedDict(
    [
        (-1, "none"),
        (0, "light"),
        (1, "left_finger"),
        (2, "right_finger"),
        (3, "neck"),
        (4, "collar"),
        (5, "body"),
        (6, "head"),
        (7, "legs"),
        (8, "feet"),
        (9, "hands"),
        (10, "arms"),
        (11, "off_hand"),  # WEAR_SHIELD
        (12, "about_body"),
        (13, "waist"),
        (14, "left_wrist"),
        (15, "right_wrist"),
        (16, "main_hand"),
        (17, "held"),
        (18, "float"),
    ]
)


# Legacy Bits n Bobs


# legacy WEAR locations
WEAR_NONE = -1
WEAR_LIGHT = 0
WEAR_FINGER_L = 1
WEAR_FINGER_R = 2
WEAR_NECK_1 = 3
WEAR_NECK_2 = 4
WEAR_BODY = 5
WEAR_HEAD = 6
WEAR_LEGS = 7
WEAR_FEET = 8
WEAR_HANDS = 9
WEAR_ARMS = 10
WEAR_SHIELD = 11
WEAR_ABOUT = 12
WEAR_WAIST = 13
WEAR_WRIST_L = 14
WEAR_WRIST_R = 15
WEAR_WIELD = 16
WEAR_HOLD = 17
WEAR_FLOAT = 18
MAX_WEAR = 19

# Extra flags - Legacy

# Wear flags - Legacy

# Weapon Types - Legacy


# Return ascii name of an affect location.
def affect_loc_name(location: int) -> str:
    """Stock handler.c affect_loc_name: the word for an affect's APPLY_* location, such as "hit roll".
    Logs an error and gives "(unknown)" for a location it does not know.
    """
    affect_loc = {
        APPLY_NONE: "none",
        APPLY_STR: "strength",
        APPLY_DEX: "dexterity",
        APPLY_INT: "intelligence",
        APPLY_WIS: "wisdom",
        APPLY_CON: "constitution",
        APPLY_SEX: "sex",
        APPLY_CLASS: "class",
        APPLY_LEVEL: "level",
        APPLY_AGE: "age",
        APPLY_MANA: "mana",
        APPLY_HIT: "hp",
        APPLY_MOVE: "moves",
        APPLY_GOLD: "gold",
        APPLY_EXP: "experience",
        APPLY_AC: "armor class",
        APPLY_HITROLL: "hit roll",
        APPLY_DAMROLL: "damage roll",
        APPLY_SAVES: "saves",
        APPLY_SAVING_ROD: "save vs rod",
        APPLY_SAVING_PETRI: "save vs petrification",
        APPLY_SAVING_BREATH: "save vs breath",
        APPLY_SAVING_SPELL: "save vs spell",
        APPLY_SPELL_AFFECT: "none",
    }
    name = affect_loc.get(location, None)
    if not name:
        logger.error("Affect_location_name: unknown location %d.", location)
        return "(unknown)"
    return name
