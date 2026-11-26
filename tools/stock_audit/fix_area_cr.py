"""One-time fix: the area strings that a bare carriage return broke.

Run from the repo root (it rewrites src/areas/*/rooms.json, mobiles.json
and objects.json in place):

    uv run python tools/stock_audit/fix_area_cr.py

Stock fread_string (db.c 2293-2390) skips every '\\r' it reads (2344).
Four strings in the stock area files hold a bare '\\r' at the start of a
line: plains.are object 301 (its long description) and newthalos.are
rooms 9689, 9703 and 9704 (an exit keyword each). audit_areas.StockWorld
read the files with Python's universal newlines, which turn a lone '\\r'
into '\\n', so fix_area_data.py wrote each of those strings with one line
end too many (an extra blank line in `look` and `stat room`).
audit_areas now reads with newline="" (Task 9).

This script changes a string only when the port holds exactly what the
old universal-newline read gave and the stock value differs from it. It
touches nothing else, so it keeps every later deliberate data change
(fix_area_data.py would undo the owner's social corrections). Re-running
it changes nothing.
"""

from __future__ import annotations

import os
import sys
from typing import TYPE_CHECKING, override

if TYPE_CHECKING:
    from typing import Any

    # A pfile-style area blob and a stock record are free-form dicts and
    # lists of mixed values, hence `Any`.
    type Blob = Any
    type Rec = dict[str, Any]

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audit_areas as aa  # noqa: E402
import fix_area_data as fad  # noqa: E402


class UniversalNewlineWorld(aa.StockWorld):
    """The world as the old reader saw it: a lone '\\r' became '\\n'."""

    @override
    def load_all(self) -> None:
        with open(os.path.join(aa.STOCK_AREA, "area.lst")) as fp:
            files = [w for w in fp.read().split() if w != "$"]
        for name in files:
            with open(os.path.join(aa.STOCK_AREA, name), encoding="latin-1") as fp:
                self.load_file(name, aa.StockReader(fp.read()))
        self.fix_exits()


def _fix(holder: Rec, key: str, stock_value: str, old_value: str, where: str, changes: list[str]) -> None:
    new, old = fad.text(stock_value), fad.text(old_value)
    if new != old and holder.get(key) == old:
        holder[key] = new
        changes.append("%s %s: %r -> %r" % (where, key, old, new))


def fix_rooms(rooms: list[Blob], stock: aa.StockWorld, old: aa.StockWorld, changes: list[str]) -> None:
    for blob in rooms:
        r = blob[fad.ROOM]
        sr, orr = stock.rooms[r["vnum"]], old.rooms[r["vnum"]]
        where = "room %d" % r["vnum"]
        for key in ("name", "description"):
            _fix(r, key, sr[key], orr[key], where, changes)
        for i, ed in enumerate(r["extra_descr"]):
            e = ed[fad.ED]
            _fix(e, "keyword", sr["extra_descr"][i][0], orr["extra_descr"][i][0], where, changes)
            _fix(e, "description", sr["extra_descr"][i][1], orr["extra_descr"][i][1], where, changes)
        for door, ex in enumerate(r["exit"]):
            if ex is None:
                continue
            e, se, oe = ex[fad.EXIT], sr["exit"][door], orr["exit"][door]
            for key in ("keyword", "description"):
                _fix(e, key, se[key], oe[key], "%s door %d" % (where, door), changes)


def fix_mobiles(mobs: list[Blob], stock: aa.StockWorld, old: aa.StockWorld, changes: list[str]) -> None:
    for blob in mobs:
        m = blob[fad.NPC]
        sm, om = stock.mobs[m["vnum"]], old.mobs[m["vnum"]]
        for key in ("name", "short_descr", "long_descr", "description"):
            _fix(m, key, sm[key], om[key], "mob %d" % m["vnum"], changes)


def fix_objects(objs: list[Blob], stock: aa.StockWorld, old: aa.StockWorld, changes: list[str]) -> None:
    for blob in objs:
        o = blob[fad.ITEM]
        so, oo = stock.objs[o["vnum"]], old.objs[o["vnum"]]
        where = "obj %d" % o["vnum"]
        for key in ("name", "short_descr", "description", "material"):
            _fix(o, key, so[key], oo[key], where, changes)
        for i, ed in enumerate(o["extra_descr"]):
            e = ed[fad.ED]
            _fix(e, "keyword", so["extra_descr"][i][0], oo["extra_descr"][i][0], where, changes)
            _fix(e, "description", so["extra_descr"][i][1], oo["extra_descr"][i][1], where, changes)


def main() -> None:
    aa.logging.disable(aa.logging.CRITICAL)
    aa.load_port_tables()
    stock = aa.StockWorld(aa.Tables())
    stock.load_all()
    old = UniversalNewlineWorld(aa.Tables())
    old.load_all()
    changes: list[str] = []
    for name in sorted(os.listdir(fad.AREAS)):
        d = os.path.join(fad.AREAS, name)
        if name == "_global" or not os.path.isfile(os.path.join(d, "area.json")):
            continue
        for fn, fixer in (("rooms.json", fix_rooms), ("mobiles.json", fix_mobiles), ("objects.json", fix_objects)):
            path = os.path.join(d, fn)
            blob = fad.load(path)
            before = len(changes)
            fixer(blob, stock, old, changes)
            if len(changes) != before:
                fad.write(path, blob)
    for line in changes:
        print(line)
    print("%d strings fixed" % len(changes))


if __name__ == "__main__":
    main()
