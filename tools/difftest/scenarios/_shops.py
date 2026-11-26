"""The stock world's shops, read from the stock area files (parity wave 4,
Task 15). Not a scenario itself (no ``steps``): ``shops`` uses it.

Stock is the authority, so the list comes from the area files the stock
server boots (``.superpowers/stock_c/area``, in ``area.lst`` order):

- each ``#SHOPS`` line (db.c load_shops 1020-1054): the keeper's vnum, five
  buy types, the buy and sell profit, and the open and close hours;
- the keeper's room: its ``M`` reset (db.c reset_area, case 'M' 1240-1294);
- its wares: the ``G`` resets that follow that ``M`` reset. reset_room gives
  each one to a shop keeper with ITEM_INVENTORY set (db.c 1366-1420), so
  `list` shows them with "--" and they never run out.

A ware is on sale only when get_cost gives it a price above 0 (act_obj.c
get_cost 2456-2459: cost * profit_buy / 100) and the buyer can see it, so
``sale_wares`` leaves out a ware that costs nothing ("wild flowers" at
Luxan, the venison at George's) or is ITEM_INVIS.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast, override

from tools.difftest.scenarios import _census

if TYPE_CHECKING:
    import pathlib
    from collections.abc import Collection, Mapping


class Shop:
    keeper: int
    area: str
    buy_types: list[int]
    profit_buy: int
    profit_sell: int
    open_hour: int
    close_hour: int
    room: int | None
    wares: list[int]
    sale_wares: list[int]
    visible_wares: list[int]
    prices: dict[int, int]
    keyword: str
    room_mobs: list[int]

    def __init__(
        self,
        keeper: int,
        area: str,
        buy_types: list[int],
        profit_buy: int,
        profit_sell: int,
        open_hour: int,
        close_hour: int,
    ) -> None:
        self.keeper = keeper
        self.area = area
        self.buy_types = buy_types  # nonzero item type numbers, in file order
        self.profit_buy = profit_buy
        self.profit_sell = profit_sell
        self.open_hour = open_hour
        self.close_hour = close_hour
        self.room = None
        self.wares = []  # obj vnums of the G resets after the keeper's M reset
        self.sale_wares = []  # the wares `list` shows (sale_wares below)
        self.visible_wares = []  # the wares a buyer can see, sale or not, in reset order
        self.prices = {}  # ware vnum -> get_cost's buy price (cost * profit_buy / 100)
        self.keyword = ""  # a word that finds the keeper in its room
        self.room_mobs = []  # every M reset of the keeper's room (mob vnums)

    @override
    def __repr__(self) -> str:
        return "Shop(%d in %s)" % (self.keeper, self.room)


class ObjInfo:
    """What the shop sweep needs of an object prototype (db2.c load_objects:
    type, extra and wear flags, then the values, then level, weight and
    cost)."""

    names: str
    item_type: str
    extra: str
    wear: str
    cost: int

    def __init__(self, names: str, item_type: str, extra: str, wear: str, cost: int) -> None:
        self.names = names
        self.item_type = item_type
        self.extra = extra
        self.wear = wear
        self.cost = cost


def _flag_letters(field: str) -> str:
    """An area flag field as letters: stock reads letters or a number
    (db.c fread_flag)."""
    if field.lstrip("-").isdigit():
        n = int(field)
        return "".join(chr(ord("A") + i) for i in range(26) if n >> i & 1)
    return field


def load_objs(area_dir: pathlib.Path = _census.AREA_DIR) -> dict[int, ObjInfo]:
    """vnum -> ObjInfo for every object of the areas in area.lst."""
    out = {}
    for name in (area_dir / "area.lst").read_text().split():
        if name == "$":
            break
        text = (area_dir / name).read_text(encoding="latin-1")
        for section, body in _census._sections(text):
            if section != "OBJECTS":
                continue
            for vnum, entry in _census._entries(body):
                (names, _short, _long, _material), rest = _census._strings(entry, 4)
                lines = rest.strip().splitlines()
                fields = lines[0].split()
                cost = int(lines[2].split()[2]) if len(lines) > 2 else 0
                out[vnum] = ObjInfo(names, fields[0], _flag_letters(fields[1]), _flag_letters(fields[2]), cost)
    return out


ITEM_INVIS = "F"  # merc.h ITEM_INVIS (F)
ITEM_NODROP = "H"  # merc.h ITEM_NODROP (H)


def _names(entry_names: str) -> list[str]:
    return [w for w in entry_names.split() if w.lower() != "oldstyle"]


def load_shops(area_dir: pathlib.Path = _census.AREA_DIR) -> tuple[list[Shop], dict[int, str]]:
    """Every shop, in area.lst and file order, with its room and wares;
    and the object names (vnum -> keyword list) of the whole world."""
    areas = _census.load_areas(area_dir)
    mob_names, obj_names = cast("dict[int, str]", {}), cast("dict[int, str]", {})  # empty literals, typed for ty
    for area in areas:
        mob_names.update(area.mob_names)
        obj_names.update(area.obj_names)
    shops = []
    by_keeper = {}
    room_mobs = {}
    for area in areas:
        text = (area_dir / area.file).read_text(encoding="latin-1")
        for section, body in _census._sections(text):
            if section == "SHOPS":
                for line in body.splitlines():
                    fields = line.split("*", 1)[0].split()
                    if not fields or not fields[0].isdigit() or not int(fields[0]):
                        continue
                    nums = [int(f) for f in fields[:10]]
                    shop = Shop(nums[0], area.file, [t for t in nums[1:6] if t], nums[6], nums[7], nums[8], nums[9])
                    shops.append(shop)
                    by_keeper[shop.keeper] = shop
    for area in areas:
        text = (area_dir / area.file).read_text(encoding="latin-1")
        for section, body in _census._sections(text):
            if section != "RESETS":
                continue
            last = None
            for line in body.splitlines():
                fields = line.split("*", 1)[0].split()
                if len(fields) < 4 or fields[0] not in "MOPGED":
                    continue
                if fields[0] == "M":
                    last = int(fields[2])
                    room = int(fields[4])
                    room_mobs.setdefault(room, []).append(last)
                    if last in by_keeper and by_keeper[last].room is None:
                        by_keeper[last].room = room
                elif fields[0] == "G" and last in by_keeper:
                    by_keeper[last].wares.append(int(fields[2]))
                elif fields[0] in "OPD":
                    pass
    for shop in shops:
        shop.room_mobs = room_mobs.get(shop.room, [])
        words = _names(mob_names.get(shop.keeper, ""))
        others = [w.lower() for vnum in shop.room_mobs if vnum != shop.keeper for w in _names(mob_names[vnum])]
        # get_char_room takes the first name match (is_name: a prefix of a
        # name); pick the first word no other mob of the room starts with.
        shop.keyword = next((w for w in words if not any(o.startswith(w.lower()) for o in others)), words[0])
    objs = load_objs(area_dir)
    for shop in shops:
        shop.visible_wares = [vnum for vnum in shop.wares if vnum in objs and ITEM_INVIS not in objs[vnum].extra]
        shop.prices = {vnum: objs[vnum].cost * shop.profit_buy // 100 for vnum in shop.wares if vnum in objs}
        shop.sale_wares = [vnum for vnum in shop.visible_wares if shop.prices[vnum] > 0]
    return shops, obj_names


def is_name(word: str, obj_names: Mapping[int, str], vnum: int) -> bool:
    """Stock is_name for one word: a prefix of one of the names, any case."""
    return any(name.lower().startswith(word.lower()) for name in _names(obj_names.get(vnum, "")))


def _nth(
    word: str, vnum: int, carrying: Collection[int], obj_names: Mapping[int, str], skip_twins: bool
) -> int | None:
    """The N of "N.word" that finds vnum in carrying, or None."""
    count, prev = 0, None
    for other in carrying:
        if skip_twins and other == prev:
            continue
        prev = other
        if is_name(word, obj_names, other):
            count += 1
            if other == vnum:
                return count
    return None


def object_keyword(
    obj_names: Mapping[int, str], vnum: int, carrying: Collection[int], skip_twins: bool = False
) -> str:
    """The argument that makes stock's lookup find object ``vnum`` in
    ``carrying``: a list of vnums, newest first (obj_to_char puts each new
    object at the head, so a keeper carries its G wares in the reverse of
    their reset order).

    A word of the object's names that no other object in the list starts
    with, as before. When every word is shared (wave 4 parked minor 11:
    the wares of 3004, 3010, 9584 and 10454), the word whose match comes
    soonest, with number_argument's "N." prefix: the Nth is_name match
    (handler.c get_obj_carry). get_obj_keeper counts a run of twins once
    (act_obj.c 2420-2448): ``skip_twins``."""
    words = _names(obj_names.get(vnum, ""))
    if not words:
        return str(vnum)
    others = [other for other in carrying if other != vnum]
    for word in words:
        if not any(is_name(word, obj_names, other) for other in others):
            return word
    best = min(words, key=lambda word: _nth(word, vnum, carrying, obj_names, skip_twins) or len(carrying) + 1)
    number = _nth(best, vnum, carrying, obj_names, skip_twins)
    if number is None:
        raise ValueError("object %d is not in %r" % (vnum, carrying))
    return best if number == 1 else "%d.%s" % (number, best)
