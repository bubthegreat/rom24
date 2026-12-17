"""Every shop in the stock world (parity wave 4, Task 15).

Players: the imp (Harnessimp), Shopper (a level-51 warrior with haggle at
60%, so number_percent gives both outcomes) and Pauper (level 1, for the
refusals).

The shops come from the stock area files (``_shops.load_shops``): 62
keepers, each in the room of its ``M`` reset, with its ``G`` wares. For
each shop, in area.lst order, one block (act_obj.c, stock line numbers):

    rngseed n   time   stat mob <keeper>   set char <keeper> gold 500   list
    buy <first ware>   buy 2*<second ware>   stat obj <second>
    value <first>   sell <first>
    for each buy type: load an object of that type, give it, value, sell
    (a keeper with no wares: list, buy back the first kit object, stat obj)
    list   rngstat   stat mob <keeper>   worth

The wares are the ones `list` shows (``_shops.sale_wares``). Each one is
named so that stock's lookup finds it (``_shops.object_keyword``): a word
no other object in the list starts with, or, when every word is shared
(the wares of 3004, 3010, 9584 and 10454), number_argument's "N.word".
The shopper gets enough gold for the first ware and two of the second
(``shopper_gold``; Stanley's figurines need more than 400).

so do_list (2742-2839), do_buy (2502-2738, with mult_argument and the
haggle roll), do_sell (2843-2931, its haggle roll and number_range timer),
do_value (2935-2987), get_cost (2450-2498: profit, the 3/4 and 1/2 rules
for stock the keeper holds, and the wand and staff charge rule),
obj_to_keeper (2378-2418) and find_keeper (2312-2375, the hours) run in
every shop. `stat mob` compares the keeper's gold and silver before and
after, and the second `list` its stock. Each block reseeds (Diff Protocol
step 1) and ends with an rngcheck.

Before the shops, a refusals section at Midgaard's grocer (3010): no
argument, a count out of range, a ware the keeper lacks, more than it
holds, too little money, too high a level, too many items, an invisible
buyer, a NODROP item, an item the keeper cannot see, a keeper too poor to
buy, and a used wand (the charge rule). After the shops, the clock runs on
to the morning and the shops with short hours are visited again.
"""

from __future__ import annotations

import re
from typing import TYPE_CHECKING

from tools.difftest.scenarios import _shops

if TYPE_CHECKING:
    from collections.abc import Iterable

    from tools.difftest.report import StepRecord
    from tools.difftest.scenario import Session

IMP = "Harnessimp"
SHOPPER = "Shopper"
PAUPER = "Pauper"
SEED = 150000
LIMBO = 2  # limbo.are "Limbo": where the shopper empties its pack between shops
GROCER = 3010  # midgaard.are, the grocer (3002): buys types 1 8 13 15 19
GROCER_KW = "grocer"
KEEPALIVE_EVERY = 4  # shops between the players' keepalive lines (comm.c 736-739)
KEEPER_GOLD = 500  # each keeper's gold once its own wealth is compared
SHOPPER_GOLD = 400  # the shopper's gold at each shop, unless its buys cost more
PULSE_TICK = 240  # passes per game hour (merc.h PULSE_TICK, 60 seconds at 4 passes a second)

# One takeable object of each item type a shop buys (merc.h ITEM_*), with
# a keyword no other carried object starts with, a cost above 0 (get_cost)
# and no NODROP (do_sell's can_drop_obj). Types 16 and 21 appear in two
# stock #SHOPS lines but are no item type; no object has them.
KIT = {
    1: (3030, "torch"),  # midgaard "a torch"
    2: (3040, "scroll"),  # midgaard "a scroll of identify"
    3: (3044, "wand"),  # midgaard "a wand of magic missiles"
    4: (1326, "staff"),  # hitower "a red and white staff"
    5: (3020, "dagger"),  # midgaard "a dagger"
    8: (3043, "ring"),  # midgaard "a ring of protection"
    9: (3061, "cap"),  # midgaard "a leather cap"
    10: (3083, "potion"),  # midgaard "a potion of cure light wounds"
    11: (2116, "whistle"),  # hood "a police whistle" (clothing, cost 100)
    12: (5011, "rope"),  # eastern "a coil of rope" (furniture)
    13: (308, "stick"),  # plains "a druish staff" (trash, cost 10: do_sell extracts it)
    15: (3032, "bag"),  # midgaard "a bag"
    17: (3138, "skin"),  # midgaard "a buffalo water skin"
    19: (3011, "bread"),  # midgaard "a bread"
    22: (3051, "canoe"),  # midgaard "a canoe"
    30: (5032, "emerald"),  # eastern "a fiery green emerald" (warp stone)
    32: (3373, "pearl"),  # midgaard "a small pearl" (gem)
    33: (1509, "necklace"),  # gnome "a bead necklace" (jewelry)
}
AMULET = (7704, "amulet")  # astral "a small demon's amulet": EVIL and NODROP
HOURS_SHOPS = (3006, 3100, 5311, 5312, 5313, 5314, 5317)  # the keepers with hours other than 0-23
TIME_RE = re.compile(r"It is (\d+) o'clock (am|pm)")


def give(s: Session, vnum: int, keyword: str, to: str) -> None:
    """Load an object and give it to a player."""
    s.cmd(IMP, "load obj %d" % vnum)
    s.cmd(IMP, "give %s %s" % (keyword, to))


def keepalive(s: Session, players: Iterable[str]) -> None:
    """Wait out the lag of each of the players."""
    for who in players:
        s.wait_out(who)


def empty_pack(s: Session, room: int | None) -> None:
    """The shopper drops what it carries in Limbo; the imp purges it."""
    s.cmd(IMP, "transfer %s %d" % (SHOPPER, LIMBO))
    s.cmd(IMP, "goto %d" % LIMBO)
    s.cmd(SHOPPER, "drop all")
    s.cmd(IMP, "purge")


def shopper_gold(shop: _shops.Shop) -> int:
    """Gold for the first ware and two of the second at full price
    (get_cost 2456-2459: cost * profit_buy / 100; do_buy's money check
    2660-2670), and never less than SHOPPER_GOLD. With 400 the shopper
    could not afford Stanley's (10454) `buy 2*` (wave 4 parked minor 12)."""
    wares = shop.sale_wares
    if not wares:
        return SHOPPER_GOLD
    second = wares[1] if len(wares) > 1 else wares[0]
    silver = shop.prices[wares[0]] + 2 * shop.prices[second]
    return max(SHOPPER_GOLD, -(-silver // 100))


def shop_block(s: Session, shop: _shops.Shop, obj_names: dict[int, str], seed: int) -> None:
    """Test one shop: list, buy the first and second ware, value, sell, then one of each type the keeper buys.
    The keeper has money and the random numbers are reseeded first."""
    s.cmd(IMP, "set char %s gold %d" % (SHOPPER, shopper_gold(shop)))
    s.cmd(IMP, "set char %s silver 0" % SHOPPER)
    s.cmd(IMP, "transfer %s %d" % (SHOPPER, shop.room))
    s.cmd(IMP, "goto %d" % shop.room)
    s.seed(seed)
    s.cmd(SHOPPER, "time")
    s.cmd(IMP, "stat mob %s" % shop.keyword)
    # Enough money for every sale (some keepers start too poor to buy
    # anything: Thaellor, the old wizard). The grocer's "too poor" refusal
    # is in the refusals section.
    s.cmd(IMP, "set char %s gold %d" % (shop.keyword, KEEPER_GOLD))
    s.cmd(SHOPPER, "list")
    # The wares first, so no kit object the keeper has just bought shares
    # a keyword with them (the wizard's "potion").
    wares = shop.sale_wares
    if wares:
        first = wares[0]
        second = wares[1] if len(wares) > 1 else first
        keeper = list(reversed(shop.visible_wares))  # the keeper's list, newest first
        buy_first = _shops.object_keyword(obj_names, first, keeper, skip_twins=True)
        buy_second = _shops.object_keyword(obj_names, second, keeper, skip_twins=True)
        # The shopper's pack, newest first: two of the second, then the
        # first. The buy word, when it finds the first ware there too.
        pack = [second, second, first]
        sell_first = buy_first
        if "." in buy_first or any(_shops.is_name(buy_first, obj_names, v) for v in pack if v != first):
            sell_first = _shops.object_keyword(obj_names, first, pack)
        s.cmd(SHOPPER, "buy %s" % buy_first)
        s.cmd(SHOPPER, "buy 2*%s" % buy_second)
        # The newest object of that name is a bought one: its cost is the
        # price paid, its timer cleared (do_buy 2730-2736).
        s.cmd(IMP, "stat obj %s" % buy_second.split(".", 1)[-1])
        s.cmd(SHOPPER, "value %s" % sell_first)
        s.cmd(SHOPPER, "sell %s" % sell_first)
    sold = []
    for item_type in shop.buy_types:
        if item_type not in KIT:
            continue
        vnum, keyword = KIT[item_type]
        give(s, vnum, keyword, SHOPPER)
        s.cmd(SHOPPER, "value %s" % keyword)
        s.cmd(SHOPPER, "sell %s" % keyword)
        sold.append(keyword)
    if not wares and sold:
        # A keeper with no wares (no G reset) sells what it just bought:
        # do_buy on a non-inventory object, and its sale timer cleared.
        s.cmd(SHOPPER, "list")
        s.cmd(SHOPPER, "buy %s" % sold[0])
        s.cmd(IMP, "stat obj %s" % sold[0])
    s.cmd(SHOPPER, "list")
    s.rngcheck()
    s.cmd(IMP, "stat mob %s" % shop.keyword)
    s.cmd(SHOPPER, "worth")
    empty_pack(s, shop.room)


def refusals(s: Session) -> None:
    """do_buy, do_sell and do_value refusals at the grocer (3010)."""
    s.seed(SEED + 1)
    s.cmd(IMP, "transfer %s %d" % (PAUPER, GROCER))
    s.cmd(IMP, "transfer %s %d" % (SHOPPER, GROCER))
    s.cmd(IMP, "goto %d" % GROCER)
    s.cmd(IMP, "set char %s gold 400" % SHOPPER)
    for line in (
        "buy",
        "sell",
        "value",
        "buy nothing",
        "sell nothing",
        "value nothing",
        "buy 0*bag",
        "buy 100*bag",
        "buy -2*bag",
        "list bag",
        "list nothing",
        "buy 2.bag",
    ):
        s.cmd(SHOPPER, line)
    s.rngcheck()

    # Money: Pauper has no gold, then little, then enough; then too many
    # items at once. (A keeper takes no gifts, act_obj.c do_give 784-789,
    # so the level refusal is at the wizard below.)
    s.seed(SEED + 2)
    s.cmd(IMP, "set char %s gold 0" % PAUPER)
    s.cmd(IMP, "set char %s silver 0" % PAUPER)
    s.cmd(PAUPER, "buy bag")
    s.cmd(PAUPER, "buy 2*bag")
    s.cmd(IMP, "set char %s silver 15" % PAUPER)
    s.cmd(PAUPER, "buy 2*bag")
    s.cmd(PAUPER, "buy bag")
    s.cmd(IMP, "set char %s gold 50" % PAUPER)
    s.cmd(PAUPER, "list")
    s.cmd(PAUPER, "buy 99*torch")
    s.cmd(PAUPER, "buy 30*torch")
    s.rngcheck()
    s.cmd(PAUPER, "drop all")
    s.cmd(IMP, "purge")

    # A keeper that cannot see the buyer, or the item; a NODROP item.
    s.seed(SEED + 3)
    s.cmd(IMP, "set skill %s all 100" % IMP)
    s.cmd(IMP, "set char %s mana 30000" % IMP)
    s.cmd(IMP, "restore %s" % IMP)
    s.cmd(IMP, "cast invisibility %s" % PAUPER)
    s.wait_out(IMP)
    s.cmd(PAUPER, "list")
    s.cmd(PAUPER, "buy bag")
    s.cmd(PAUPER, "visible")
    s.cmd(PAUPER, "buy bag")
    # Pauper sees the invisible box (a potion of see invisible); the grocer
    # does not. A box, not a torch: a lit light is always seen (handler.c
    # can_see_obj 2495-2520, the light at 2506-2507).
    give(s, 3041, "potion", PAUPER)
    s.cmd(PAUPER, "quaff potion")
    s.wait_out(PAUPER)
    s.cmd(IMP, "load obj 3033")
    s.cmd(IMP, "cast invisibility box")
    s.wait_out(IMP)
    s.cmd(IMP, "give box %s" % PAUPER)
    s.cmd(PAUPER, "sell box")
    s.cmd(PAUPER, "value box")
    give(s, *AMULET, PAUPER)
    s.cmd(PAUPER, "sell amulet")
    s.cmd(PAUPER, "value amulet")
    s.rngcheck()

    # Stock the keeper already holds: a second box (inventory: half),
    # bags sold twice (not inventory: 3/4 each time); a keeper too poor.
    s.seed(SEED + 4)
    for _ in range(3):
        give(s, 3033, "box", SHOPPER)
    s.cmd(SHOPPER, "value box")
    s.cmd(SHOPPER, "sell box")
    for _ in range(3):
        give(s, 3031, "lantern", SHOPPER)
    give(s, 3011, "bread", SHOPPER)
    give(s, 3011, "bread", SHOPPER)
    s.cmd(SHOPPER, "sell bread")
    s.cmd(SHOPPER, "value bread")
    s.cmd(SHOPPER, "sell bread")
    s.cmd(SHOPPER, "list")
    s.cmd(SHOPPER, "buy 3*bread")  # two in stock (do_buy 2638-2657)
    s.cmd(SHOPPER, "buy 2*bread")
    s.cmd(SHOPPER, "buy bread")
    s.cmd(IMP, "stat obj bread")
    s.cmd(IMP, "stat mob %s" % GROCER_KW)
    s.cmd(IMP, "set char %s gold 0" % GROCER_KW)
    s.cmd(IMP, "set char %s silver 3" % GROCER_KW)
    s.cmd(SHOPPER, "sell box")
    s.cmd(SHOPPER, "value box")
    s.cmd(IMP, "set char %s silver 30" % GROCER_KW)
    s.cmd(SHOPPER, "sell lantern")
    s.cmd(IMP, "stat mob %s" % GROCER_KW)
    s.rngcheck()
    s.cmd(SHOPPER, "drop all")
    s.cmd(PAUPER, "drop all")
    s.cmd(IMP, "purge")

    # The charge rule (get_cost 2489-2495): a wand with fewer charges, and
    # with none, at the wizard (3033) who buys wands; the haggle cap.
    s.seed(SEED + 5)
    s.cmd(IMP, "transfer %s 3033" % SHOPPER)
    s.cmd(IMP, "goto 3033")
    s.cmd(IMP, "set char %s gold 400" % SHOPPER)
    s.cmd(IMP, "load obj 3044")
    s.cmd(IMP, "set obj wand v2 3")
    s.cmd(IMP, "give wand %s" % SHOPPER)
    s.cmd(SHOPPER, "value wand")
    s.cmd(SHOPPER, "sell wand")
    s.cmd(IMP, "load obj 3044")
    s.cmd(IMP, "set obj wand v1 0")
    s.cmd(IMP, "give wand %s" % SHOPPER)
    s.cmd(SHOPPER, "value wand")
    s.cmd(SHOPPER, "sell wand")
    s.cmd(SHOPPER, "list")
    # Too high a level: the wizard's scroll of recall is level 17.
    s.cmd(IMP, "transfer %s 3033" % PAUPER)
    s.cmd(PAUPER, "buy recall")
    s.cmd(IMP, "transfer %s %d" % (PAUPER, GROCER))
    s.rngcheck()
    empty_pack(s, 3033)


def hour_of(step: StepRecord) -> int | None:
    """The game hour a step's time output shows, in 24 hours, or None if it shows none."""
    text = step.outputs.get(SHOPPER, {}).get("stock", "")
    found = TIME_RE.search(text)
    if not found:
        return None
    hour = int(found.group(1)) % 12
    return hour + 12 if found.group(2) == "pm" else hour


def steps(s: Session) -> None:
    """Make the imp and two players, then test each shop in area.lst order, then the refusals."""
    s.make_imp(IMP)
    s.login(SHOPPER)
    s.login(PAUPER)
    s.seed(SEED)
    for who in (IMP, SHOPPER, PAUPER):
        s.cmd(who, "scroll 0")
    s.cmd(IMP, "holylight")  # the imp sees the invisible box it gives (refusals)
    s.cmd(IMP, "advance %s 51" % SHOPPER)
    s.cmd(IMP, "set skill %s haggle 60" % SHOPPER)
    s.rngcheck()
    refusals(s)
    shops, obj_names = _shops.load_shops()
    for index, shop in enumerate(shops):
        if index % KEEPALIVE_EVERY == 0:
            keepalive(s, (SHOPPER, PAUPER))
        shop_block(s, shop, obj_names, SEED + 100 + index)

    # The morning: run the clock on to ten o'clock, then visit the shops
    # with short hours again (find_keeper 2353-2363).
    hour = hour_of(s.cmd(SHOPPER, "time"))
    if hour is not None:
        passes = ((10 - hour) % 24) * PULSE_TICK
        while passes > 0:
            chunk = min(passes, 200)
            s.step(chunk)
            keepalive(s, (SHOPPER, PAUPER))
            passes -= chunk
    by_keeper = {shop.keeper: shop for shop in shops}
    for index, keeper in enumerate(HOURS_SHOPS):
        shop_block(s, by_keeper[keeper], obj_names, SEED + 900 + index)
