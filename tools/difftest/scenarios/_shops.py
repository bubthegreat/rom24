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
"""

from tools.difftest.scenarios import _census


class Shop:
    def __init__(self, keeper, area, buy_types, profit_buy, profit_sell, open_hour, close_hour):
        self.keeper = keeper
        self.area = area
        self.buy_types = buy_types  # nonzero item type numbers, in file order
        self.profit_buy = profit_buy
        self.profit_sell = profit_sell
        self.open_hour = open_hour
        self.close_hour = close_hour
        self.room = None
        self.wares = []  # obj vnums of the G resets after the keeper's M reset
        self.keyword = ""  # a word that finds the keeper in its room
        self.room_mobs = []  # every M reset of the keeper's room (mob vnums)

    def __repr__(self):
        return "Shop(%d in %s)" % (self.keeper, self.room)


def _names(entry_names):
    return [w for w in entry_names.split() if w.lower() != "oldstyle"]


def load_shops(area_dir=_census.AREA_DIR):
    """Every shop, in area.lst and file order, with its room and wares;
    and the object names (vnum -> keyword list) of the whole world."""
    areas = _census.load_areas(area_dir)
    mob_names, obj_names = {}, {}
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
    return shops, obj_names


def ware_keyword(obj_names, vnum):
    words = _names(obj_names.get(vnum, ""))
    return words[0] if words else str(vnum)
