"""Objects: get, put, drop, give, wear, remove, sacrifice, money,
containers, the pit, and the drink, eat, fill, pour, quaff, recite,
brandish and zap commands (parity wave 4, Task 15).

Players: the imp (Harnessimp), Holder (a level-10 warrior) and Taker (a
level-30 thief, who picks the locks). They
work in Limbo (room 2: quiet, no mob lives in its area), and at the
donation pit by the temple altar (3054) for the pit section.

Each section reseeds (Diff Protocol step 1) and ends with an rngcheck. The
imp loads the objects (act_wiz.c do_load: a takeable object goes to the
imp, another to the room) and gives them. After a section, the imp's
`stat char` (carry number and weight, armor, hit and damage roll, money)
and the players' `inventory` and `equipment` compare the state it left.

The stock functions (act_obj.c unless named): do_get and get_obj (89-342,
with the pit rules), do_put (344-487, the pit timer), do_drop (489-651,
coins), do_give (653-824, coins and a money changer), do_fill (940-1006),
do_pour (1008-1133), do_drink (1135-1256), do_eat (1258-1344), wear_obj
and remove_obj (1346-1670), do_wear and do_remove (1672-1736),
do_sacrifice (1738-1837, with autosplit), do_quaff, do_recite,
do_brandish and do_zap (1839-2131); open, close, lock, unlock and pick on
a container (act_move.c 329-869).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tools.difftest.scenario import Answers, Session

IMP = "Harnessimp"
HOLDER = "Holder"
TAKER = "Taker"
SEED = 152000
LIMBO = 2
TAKER_ANSWERS: Answers = {r"Select a class": "thief", r"Your choice\?": "dagger"}  # Taker picks locks (thief, level 30)
ALTAR = 3054  # midgaard.are "By the Temple Altar": the donation pit (3010) by its O reset

# Commands that set a wait state: the scenario waits it out (Global
# Constraints, "Sweep scenarios wait out lag"). act_move.c move_char 188,
# do_pick 755; act_obj.c do_brandish 1978, do_zap 2089; act_comm.c
# do_order 1686.
LAGS = ("north", "south", "east", "west", "up", "down", "pick", "brandish", "zap", "order", "cast")


def run(s: Session, who: str, line: str) -> None:
    """Run the command as the player, and wait out the lag if it lags."""
    s.cmd(who, line)
    if line.split(" ", 1)[0] in LAGS:
        s.wait_out(who)


def give(s: Session, vnum: int, keyword: str, to: str = HOLDER, count: int = 1) -> None:
    """Have the imp load the object and give it to the player, `count` times."""
    for _ in range(count):
        s.cmd(IMP, "load obj %d" % vnum)
        s.cmd(IMP, "give %s %s" % (keyword, to))


def room_obj(s: Session, vnum: int, keyword: str | None = None) -> None:
    """An object on the floor: the imp loads it and drops it (one that
    cannot be taken goes to the room at once)."""
    s.cmd(IMP, "load obj %d" % vnum)
    if keyword:
        s.cmd(IMP, "drop %s" % keyword)


def state(s: Session, *players: str) -> None:
    """Compare the RNG count, then stat each player and show their inventory and equipment."""
    s.rngcheck()
    for who in players:
        s.cmd(IMP, "stat char %s" % who)
        s.cmd(who, "inventory")
        s.cmd(who, "equipment")


def clean(s: Session) -> None:
    """Have both players drop all, and purge the room."""
    for who in (HOLDER, TAKER):
        s.cmd(who, "drop all")
    s.cmd(IMP, "purge")


def section_get_drop(s: Session) -> None:
    """Get and drop with no argument, a missing object, `all`, `all.<name>` and the other forms."""
    s.seed(SEED + 1)
    for line in (
        "get",
        "get nothing",
        "get all",
        "get all.bread",
        "drop",
        "drop nothing",
        "drop all",
        "drop all.bread",
    ):
        run(s, HOLDER, line)
    for _ in range(3):
        room_obj(s, 3011, "bread")  # midgaard "a bread"
    room_obj(s, 3030, "torch")
    room_obj(s, 3032, "bag")
    room_obj(s, 3135)  # midgaard "a fountain": no ITEM_TAKE
    room_obj(s, 3134)  # midgaard "the Bench": furniture, no ITEM_TAKE
    for line in (
        "look",
        "get bread",
        "get 2.bread",
        "get all.bread",
        "get fountain",
        "get all",
        "inventory",
        "drop bread",
        "drop all.bread",
        "drop all",
        "get all.nothing",
        "drop all.nothing",
        "take all.bread",
        "get bench",
        "sit bench",
    ):
        run(s, HOLDER, line)
    run(s, TAKER, "get bench")
    run(s, TAKER, "get all")
    run(s, HOLDER, "stand")
    # Weight: three rafts (750 each) are more than a level-10 warrior with
    # strength 16 carries (can_carry_w: str_app carry * 10 + level * 25).
    for _ in range(3):
        room_obj(s, 3050, "raft")
    run(s, HOLDER, "get all.raft")
    state(s, HOLDER, TAKER)
    clean(s)


def section_money(s: Session) -> None:
    """Money: drop, get and give of gold and silver, in each form."""
    s.seed(SEED + 2)
    s.cmd(IMP, "set char %s gold 100" % HOLDER)
    s.cmd(IMP, "set char %s silver 50" % HOLDER)
    for line in (
        "drop 10 gold",
        "drop 5 silver",
        "look",
        "drop 3 gold",
        "drop 1 coin",
        "drop 1 gold",
        "look",
        "drop 2000 gold",
        "drop 2000 silver",
        "drop 0 silver",
        "drop -5 silver",
        "drop 5 bananas",
        "drop 5",
        "get gold",
        "look",
        "get all",
        "worth",
        "give 5 gold %s" % TAKER,
        "give 3 silver %s" % TAKER,
        "give 1 coin %s" % TAKER,
        "give 1000 gold %s" % TAKER,
        "give 5 coins",
        "give 5 gold",
        "give 5 gold nobody",
        "give 0 gold %s" % TAKER,
        "give 5 bananas %s" % TAKER,
    ):
        run(s, HOLDER, line)
    run(s, TAKER, "worth")
    room_obj(s, 3136, "coins")  # midgaard "a small pile of coins" (money, 20)
    run(s, HOLDER, "get coins")
    # Money picked up in a group with autosplit on (get_obj 164-187).
    run(s, TAKER, "follow %s" % HOLDER)
    run(s, HOLDER, "group %s" % TAKER)
    run(s, HOLDER, "autosplit")
    room_obj(s, 3136, "coins")
    run(s, HOLDER, "get coins")
    s.cmd(HOLDER, "drop 7 gold")
    run(s, HOLDER, "get gold")
    run(s, HOLDER, "autosplit")
    run(s, TAKER, "follow self")
    room_obj(s, 3132, "coins")  # midgaard "the silver coins" (money, 1000)
    run(s, HOLDER, "get all")
    run(s, HOLDER, "worth")
    # A money changer (ACT_IS_CHANGER; no stock mob has it, so the imp
    # flags the beggar): give 762-806.
    s.cmd(IMP, "load mob 3065")
    s.cmd(IMP, "flag mob beggar act + changer")
    for line in ("give 5 gold beggar", "give 150 silver beggar", "give 50 silver beggar", "worth"):
        run(s, HOLDER, line)
    s.cmd(IMP, "stat mob beggar")
    state(s, HOLDER, TAKER)
    clean(s)


def section_containers(s: Session) -> None:
    """Containers: put and get with bags and boxes, by weight, number and content type."""
    s.seed(SEED + 3)
    give(s, 3032, "bag")  # 50 0 0 5 100
    give(s, 3033, "box")  # 10 0 0 5 100
    give(s, 3011, "bread", count=2)
    give(s, 3030, "torch")
    give(s, 3083, "potion")
    give(s, 3026, "axe")  # "a battle axe": weight 90, more than a box's 50 per item
    for line in (
        "put",
        "put bread",
        "put bread nothing",
        "put bread torch",
        "put bag bag",
        "put axe box",
        "put bread bag",
        "put all.bread bag",
        "put box bag",
        "put bag box",
        "look in bag",
        "examine bag",
        "look in box",
        "get box bag",
        "put potion box",
        "put box bag",
        "look in bag",
        "get all bag",
        "get all.bread bag",
        "get bread bag",
        "get all nothing",
        "get bread torch",
        "get bread nothing",
        "put all bag",
        "put all.nothing bag",
        "look in bag",
        "drop bag",
        "get all bag",
        "get bag",
        "open bag",
        "close bag",
        "lock bag",
        "unlock bag",
        "pick bag",
    ):
        run(s, HOLDER, line)
    s.cmd(IMP, "stat char %s" % HOLDER)
    # Weight multipliers (value[4], handler.c get_obj_weight 2328-2338):
    # a leather pouch (1364: 20%) and a girdle of many pouches (2319: 25%)
    # with a small sword each. A container with a multiplier cannot go into
    # another ("You have a feeling that would be a bad idea.", do_put
    # 409-413), so the nested case is a plain bag (100%) holding a sword,
    # inside the girdle: get_obj_weight recurses through both. The pouch is
    # "leather": "pouch" also names the girdle, the newer and so the first
    # found.
    give(s, 1364, "pouch")
    give(s, 2319, "girdle")
    give(s, 3032, "bag")
    give(s, 3021, "small", count=3)  # "a small sword", weight 30
    for line in (
        "put small leather",
        "put small girdle",
        "put leather girdle",
        "put small bag",
        "put bag girdle",
        "look in girdle",
        "look in leather",
    ):
        run(s, HOLDER, line)
    s.cmd(IMP, "stat char %s" % HOLDER)
    run(s, HOLDER, "get bag girdle")
    s.cmd(IMP, "stat char %s" % HOLDER)
    run(s, HOLDER, "look in bag")
    # A closed, locked container in the room: "the desk" (3130: 34 ABCD
    # 3122, closeable, pickproof, closed, locked) with its key (3122).
    room_obj(s, 3130)
    for line in (
        "look in desk",
        "get all desk",
        "put bread desk",
        "open desk",
        "unlock desk",
        "pick desk",
    ):
        run(s, HOLDER, line)
    give(s, 3122, "key")
    for line in (
        "unlock desk",
        "unlock desk",
        "open desk",
        "open desk",
        "put bread desk",
        "look in desk",
        "close desk",
        "close desk",
        "lock desk",
        "lock desk",
        "open desk",
        "unlock desk",
        "open desk",
        "get bread desk",
        "close desk",
        "lock desk",
    ):
        run(s, HOLDER, line)
    # Taker (a thief, pick lock at 100%): the bag (not closed), the
    # pickproof desk, then "the safe" (3131) without its pickproof bit.
    s.cmd(IMP, "set skill %s 'pick lock' 100" % TAKER)
    run(s, TAKER, "pick")
    run(s, TAKER, "pick nothing")
    s.cmd(HOLDER, "drop bag")
    run(s, TAKER, "pick bag")
    run(s, TAKER, "pick desk")
    run(s, TAKER, "pick torch")
    room_obj(s, 3131)
    s.cmd(IMP, "set obj safe v1 13")  # CONT_CLOSEABLE | CONT_CLOSED | CONT_LOCKED
    run(s, TAKER, "pick safe")
    run(s, TAKER, "pick safe")
    run(s, TAKER, "open safe")
    run(s, TAKER, "look in safe")
    s.cmd(IMP, "set obj safe v2 -1")
    run(s, TAKER, "close safe")
    run(s, TAKER, "pick safe")
    s.cmd(IMP, "load mob 3060")  # midgaard "the cityguard", level 10 < 30 + 5
    s.cmd(IMP, "set char cityguard level 40")
    run(s, TAKER, "pick safe")
    s.cmd(IMP, "purge cityguard")
    state(s, HOLDER)
    clean(s)


WEAR_KIT = [
    (3061, "cap"),
    (3063, "boots"),
    (3064, "gloves"),
    (3065, "sleeves"),
    (3062, "pants"),
    (3060, "jerkin"),
    (3053, "belt"),
    (3052, "bracer"),
    (3052, "bracer"),
    (3052, "bracer"),
    (3043, "ring"),
    (3043, "ring"),
    (3043, "ring"),
    (1509, "necklace"),
    (1509, "necklace"),
    (1509, "necklace"),
    (3361, "cape"),
    (3044, "wand"),
    (3026, "axe"),
    (3124, "long"),  # "a long sword", level 26
]


def section_wear(s: Session) -> None:
    """Wear and remove each kind of item, with `all`."""
    s.seed(SEED + 4)
    for vnum, keyword in WEAR_KIT:
        give(s, vnum, keyword)
    for line in (
        "remove all",
        "wear",
        "wear nothing",
        "remove",
        "remove nothing",
        "equipment",
        "wear all",
        "equipment",
        "inventory",
        "wear ring",
        "wear necklace",
        "wear bracer",
        "wield axe",
        "remove shield",
        "wield axe",
        "wear shield",
        "hold wand",
        "wear long",
        "wield long",
        "remove cap",
        "remove cap",
        "wear cap",
        "remove axe",
        "wield sword",
        "wear shield",
        "equipment",
    ):
        run(s, HOLDER, line)
    # Too heavy to wield (wear_obj 1598-1604: str_app wield * 10).
    s.cmd(IMP, "load obj 3025")  # "a hand axe"
    s.cmd(IMP, "set obj hand weight 500")
    s.cmd(IMP, "give hand %s" % HOLDER)
    run(s, HOLDER, "wield hand")
    # NOREMOVE (ITEM_NOREMOVE, M = 4096) and ANTI_NEUTRAL (L = 2048), set
    # with do_oset on the imp's own copy before it gives it.
    s.cmd(IMP, "load obj 3054")  # "a leather girdle"
    s.cmd(IMP, "set obj girdle extra 4096")
    s.cmd(IMP, "give girdle %s" % HOLDER)
    run(s, HOLDER, "wear girdle")
    run(s, HOLDER, "remove girdle")
    s.cmd(IMP, "load obj 3067")  # "a hard leather cap"
    s.cmd(IMP, "set obj cap extra 2048")
    s.cmd(IMP, "give cap %s" % HOLDER)
    run(s, HOLDER, "wear cap")
    run(s, HOLDER, "look")
    state(s, HOLDER)
    s.cmd(HOLDER, "drop all")
    s.cmd(IMP, "purge")


def section_give(s: Session) -> None:
    """Give objects and money to a player and to a mob, including a NODROP object."""
    s.seed(SEED + 5)
    give(s, 3011, "bread", count=3)
    give(s, 7704, "amulet")  # astral "a small demon's amulet": EVIL and NODROP
    s.cmd(IMP, "load mob 3065")
    for line in (
        "give",
        "give bread",
        "give bread nobody",
        "give nothing %s" % TAKER,
        "give bread %s" % TAKER,
        "give amulet %s" % TAKER,
        "give bread self",
        "give bread beggar",
        "give all %s" % TAKER,
    ):
        run(s, HOLDER, line)
    # The imp sees an invisible box; Taker does not ("$N can't see it.").
    s.cmd(IMP, "set skill %s all 100" % IMP)
    s.cmd(IMP, "set char %s mana 30000" % IMP)
    s.cmd(IMP, "restore %s" % IMP)
    s.cmd(IMP, "load obj 3033")
    s.cmd(IMP, "cast invisibility box")
    s.wait_out(IMP)
    s.cmd(IMP, "give box %s" % TAKER)
    s.cmd(IMP, "drop box")
    state(s, HOLDER, TAKER)
    s.cmd(IMP, "stat mob beggar")
    clean(s)


def section_sacrifice(s: Session) -> None:
    """Sacrifice objects of different kinds and see the silver paid."""
    s.seed(SEED + 6)
    room_obj(s, 3011, "bread")
    room_obj(s, 3135)
    room_obj(s, 3030, "torch")
    room_obj(s, 3043, "ring")  # level 8: 24 silver
    room_obj(s, 3349, "long")  # "a glowing long sword", level 29, cost 3100
    for line in (
        "sacrifice",
        "sacrifice %s" % HOLDER,
        "sacrifice nothing",
        "sacrifice fountain",
        "sacrifice bread",
        "junk torch",
        "worth",
    ):
        run(s, HOLDER, line)
    # Autosplit (do_sacrifice 1813-1834): Taker follows and is grouped.
    run(s, TAKER, "follow %s" % HOLDER)
    run(s, HOLDER, "group %s" % TAKER)
    run(s, HOLDER, "autosplit")
    run(s, HOLDER, "tap ring")
    run(s, HOLDER, "sacrifice long")
    run(s, HOLDER, "worth")
    run(s, TAKER, "worth")
    run(s, HOLDER, "autosplit")
    run(s, TAKER, "follow self")
    state(s, HOLDER, TAKER)
    clean(s)


def section_drink_eat(s: Session) -> None:
    """Drink, eat, fill and pour with fountains, skins and food, with the player's conditions set to zero."""
    s.seed(SEED + 7)
    for cond in ("full", "thirst", "hunger", "drunk"):
        s.cmd(IMP, "set char %s %s 0" % (HOLDER, cond))
    room_obj(s, 3135)  # a fountain of water
    give(s, 3138, "skin")  # water, 64/64
    give(s, 3602, "brandy")  # grave "a brandy bottle", empty
    give(s, 3100, "tea")  # 6/6 tea
    give(s, 3003, "firebreather")  # 12/12 firebreather
    give(s, 3011, "bread", count=4)
    give(s, 9225, "dust")  # canyon "magic dust": a pill of detect invis
    give(s, 7723, "mint")  # astral "a tasty-looking chocolate mint": refresh, heal
    for line in ("eat", "eat nothing", "eat skin", "eat bread", "eat dust", "eat mint"):
        run(s, HOLDER, line)
    s.cmd(IMP, "set char %s full 30" % HOLDER)
    for line in ("eat bread", "eat bread", "eat bread"):
        run(s, HOLDER, line)
    s.cmd(IMP, "set char %s full 0" % HOLDER)
    for line in (
        "drink",
        "drink fountain",
        "drink skin",
        "drink brandy",
        "drink tea",
        "drink nothing",
        "drink bread",
        "drink firebreather",
        "drink firebreather",
        "drink firebreather",
    ):
        run(s, HOLDER, line)
    s.cmd(IMP, "set char %s drunk 0" % HOLDER)
    s.cmd(IMP, "set char %s full 46" % HOLDER)
    run(s, HOLDER, "drink skin")
    s.cmd(IMP, "set char %s full 0" % HOLDER)
    s.cmd(IMP, "set char %s thirst 47" % HOLDER)
    run(s, HOLDER, "drink skin")
    s.cmd(IMP, "set char %s thirst 0" % HOLDER)
    for line in (
        "fill",
        "fill nothing",
        "fill bread",
        "fill skin",
        "fill skin",
        "fill tea",
        "pour",
        "pour nothing",
        "pour bread out",
        "pour tea out",
        "pour tea out",
        "fill tea",
        "pour skin brandy",
        "pour brandy skin",
        "pour skin skin",
        "pour skin %s" % TAKER,
        "drink brandy",
    ):
        run(s, HOLDER, line)
    # do_pour into a person reads the container it holds (WEAR_HOLD); no
    # stock drink container can be held, so the imp adds ITEM_HOLD (O) to
    # its copy with do_oset before it gives it.
    s.cmd(IMP, "load obj 3102")  # "a cup of water"
    s.cmd(IMP, "set obj cup wear 16385")
    s.cmd(IMP, "give cup %s" % TAKER)
    run(s, TAKER, "hold cup")
    run(s, HOLDER, "pour skin %s" % TAKER)
    run(s, TAKER, "remove cup")
    run(s, TAKER, "drop cup")
    s.cmd(IMP, "load obj 3100")  # "a cup of tea"
    s.cmd(IMP, "set obj tea wear 16385")
    s.cmd(IMP, "give tea %s" % TAKER)
    run(s, TAKER, "hold tea")
    run(s, HOLDER, "pour skin %s" % TAKER)
    run(s, TAKER, "drink tea")
    run(s, TAKER, "remove tea")
    s.cmd(IMP, "load obj 3602")  # "a brandy bottle", empty
    s.cmd(IMP, "set obj brandy wear 16385")
    s.cmd(IMP, "give brandy %s" % TAKER)
    run(s, TAKER, "hold brandy")
    run(s, HOLDER, "pour skin %s" % TAKER)
    run(s, TAKER, "drink brandy")
    # Poisoned food and drink (value[3]): number_fuzzy for the level.
    for cond in ("full", "thirst", "drunk"):
        s.cmd(IMP, "set char %s %s 0" % (HOLDER, cond))
    s.cmd(IMP, "load obj 3011")
    s.cmd(IMP, "set obj bread v3 1")
    s.cmd(IMP, "give bread %s" % HOLDER)
    run(s, HOLDER, "eat bread")
    s.cmd(IMP, "load obj 3001")  # "a bottle of beer"
    s.cmd(IMP, "set obj bottle v3 1")
    s.cmd(IMP, "give bottle %s" % HOLDER)
    run(s, HOLDER, "drink bottle")
    run(s, HOLDER, "affects")
    s.cmd(IMP, "stat char %s" % HOLDER)
    state(s, HOLDER, TAKER)
    s.cmd(IMP, "restore %s" % HOLDER)
    clean(s)


def section_magic_items(s: Session) -> None:
    """Quaff, recite, brandish and zap potions, scrolls, wands and staves."""
    s.seed(SEED + 8)
    give(s, 3083, "potion")  # cure light, level 0 (keyword "light" below)
    give(s, 3082, "divine")  # potion of divine protection, level 16
    give(s, 3040, "scroll", count=3)  # identify, level 7
    give(s, 3042, "scroll")  # word of recall, level 17
    give(s, 3044, "wand")  # magic missile, 10 charges
    give(s, 1373, "figurine")  # hitower "a small figurine": staff, cure serious
    give(s, 3138, "skin")
    s.cmd(IMP, "load mob 3065")
    s.cmd(IMP, "set char beggar hp 30000")
    s.cmd(IMP, "restore beggar")
    for line in (
        "quaff",
        "quaff nothing",
        "quaff skin",
        "quaff divine",
        "quaff light",
        "recite",
        "recite nothing",
        "recite skin",
        "recite recall",
        "recite identify",
        "recite identify skin",
        "zap",
        "brandish",
        "hold wand",
        "zap",
        "zap nothing",
        "brandish",
        "zap beggar",
    ):
        run(s, HOLDER, line)
    s.cmd(IMP, "peace")
    s.wait_out(HOLDER)
    # The same at 100% in each skill (do_recite 1931, do_brandish 1985,
    # do_zap 2106: number_percent against 20 + skill * 4/5).
    for skill in ("scrolls", "staves", "wands"):
        s.cmd(IMP, "set skill %s %s 100" % (HOLDER, skill))
    for line in ("recite identify", "recite identify skin", "zap beggar"):
        run(s, HOLDER, line)
    s.cmd(IMP, "peace")
    s.wait_out(HOLDER)
    # A wand and a staff with one charge left: each is used up.
    s.cmd(IMP, "load obj 3044")
    s.cmd(IMP, "set obj wand v2 1")
    s.cmd(IMP, "give wand %s" % HOLDER)
    run(s, HOLDER, "remove wand")
    run(s, HOLDER, "hold wand")
    run(s, HOLDER, "zap beggar")
    s.cmd(IMP, "peace")
    s.wait_out(HOLDER)
    run(s, HOLDER, "hold figurine")
    run(s, HOLDER, "brandish")
    s.cmd(IMP, "load obj 1373")
    s.cmd(IMP, "set obj figurine v2 1")
    s.cmd(IMP, "give figurine %s" % HOLDER)
    run(s, HOLDER, "remove figurine")
    run(s, HOLDER, "hold figurine")
    run(s, HOLDER, "brandish")
    s.cmd(IMP, "peace")
    state(s, HOLDER)
    s.cmd(IMP, "stat char beggar")
    s.cmd(HOLDER, "remove figurine")
    clean(s)


def section_pit(s: Session) -> None:
    """The donation pit by the altar: put objects in it, get them out, and the other player's view."""
    s.seed(SEED + 9)
    for who in (HOLDER, TAKER):
        s.cmd(IMP, "transfer %s %d" % (who, ALTAR))
    s.cmd(IMP, "goto %d" % ALTAR)
    give(s, 3011, "bread", count=2)
    give(s, 3083, "potion")
    give(s, 3124, "long", to=TAKER)  # level 26
    give(s, 3030, "torch")  # the newest torch in the world: `stat obj torch` finds it
    for line in (
        "look in pit",
        "put bread pit",
        "put all.bread pit",
        "put torch pit",
        "look in pit",
        "get all pit",
        "get all.bread pit",
        "get bread pit",
    ):
        run(s, HOLDER, line)
    s.cmd(IMP, "stat obj torch")
    run(s, TAKER, "put long pit")
    run(s, HOLDER, "get long pit")
    run(s, HOLDER, "get torch pit")
    s.cmd(IMP, "stat obj torch")
    run(s, HOLDER, "put potion pit")
    run(s, HOLDER, "get pit")
    run(s, HOLDER, "sacrifice pit")
    state(s, HOLDER, TAKER)
    for who in (HOLDER, TAKER):
        s.cmd(IMP, "transfer %s %d" % (who, LIMBO))
    s.cmd(IMP, "goto %d" % LIMBO)
    clean(s)


def section_persist(s: Session) -> None:
    """Inventory, nested containers and worn gear across save, quit and a
    new login (stock save.c fwrite_obj writes next_content first, so
    fread_obj rebuilds the same order; the port's pfiles are JSON)."""
    s.seed(SEED + 10)
    give(s, 3032, "bag")
    give(s, 3033, "box")
    give(s, 3011, "bread", count=2)
    give(s, 3083, "potion")
    give(s, 3061, "cap")
    give(s, 3030, "torch")
    for line in ("put bread box", "put potion box", "put box bag", "wear cap", "inventory", "equipment", "look in bag"):
        run(s, HOLDER, line)
    s.cmd(IMP, "stat char %s" % HOLDER)
    run(s, HOLDER, "save")
    s.wait_out(HOLDER)
    run(s, HOLDER, "quit")
    s.login(HOLDER)
    s.cmd(HOLDER, "scroll 0")
    for line in ("inventory", "equipment", "look in bag", "get box bag", "look in box", "worth"):
        run(s, HOLDER, line)
    s.cmd(IMP, "stat char %s" % HOLDER)
    s.rngcheck()
    s.cmd(IMP, "transfer %s %d" % (HOLDER, LIMBO))
    clean(s)


def steps(s: Session) -> None:
    """The scenario's steps: make the imp and the two players, then run each section."""
    s.make_imp(IMP)
    s.login(HOLDER)
    s.login(TAKER, answers=TAKER_ANSWERS)
    s.seed(SEED)
    s.cmd(IMP, "goto %d" % LIMBO)
    s.cmd(IMP, "holylight")  # the imp sees the invisible box it gives
    for who in (IMP, HOLDER, TAKER):
        s.cmd(who, "scroll 0")
    for who, level in ((HOLDER, 10), (TAKER, 30)):
        s.cmd(IMP, "advance %s %d" % (who, level))
        s.cmd(IMP, "transfer %s %d" % (who, LIMBO))
    s.rngcheck()
    for section in (
        section_get_drop,
        section_money,
        section_containers,
        section_wear,
        section_give,
        section_sacrifice,
        section_drink_eat,
        section_magic_items,
        section_pit,
        section_persist,
    ):
        section(s)
        for who in (HOLDER, TAKER):
            s.wait_out(who)  # keepalive (comm.c 736-739)
