"""One-time conversion: make the JSON areas hold what stock's loader holds.

Run from the repo root (it rewrites src/areas/*/*.json in place):

    uv run python tools/stock_audit/fix_area_data.py

The JSON areas came from an old .are loader (src/rom24/uait/legacy_loads.py,
since deleted, and the game_utils read_* helpers) that broke several stock db.c / db2.c
loader rules. tools/stock_audit/audit_areas.py lists each kind of mismatch.
This script reads the stock area files with the stock rules (audit_areas.
StockWorld) and writes the stock values into the JSON, field by field:

- mob act: the old loader's mobs kept Living's default act bit PLR_NOSUMMON
  (Q), which is ACT_CLERIC on a mob (893 mobs).
- mob armor: db2.c load_mobiles 263-266 reads each AC number times 10.
- mob sex: db2.c 281 sex_lookup over stock's "none", "male", "female",
  "either". The old table named 0 "either" and had no "none".
- mob act/aff/off/imm/res/vuln/form/parts: the 'F' lines (db2.c 293-331)
  remove flags; the old loader skipped them.
- exits: db.c load_rooms 963-969 turns locks 2 into EX_ISDOOR|EX_PICKPROOF.
  The old loader kept the raw 2 (EX_CLOSED) for 134 exits.
- object values: fread_flag reads a leading '-'; the old read_flags made
  "-1" (an endless light) a 0.
- object affects: db2.c 462-512 gives each 'A' and 'F' affect the object's
  level (the old loader used 20), keeps the 'F' affects (it dropped three),
  and puts each at the head of the list (reverse file order).
- extra descriptions: db.c 983-984 and db2.c 521-522 put each at the head
  of the list (reverse file order).
- text: fread_string keeps each line's trailing blanks and the newline
  before '~'. The old read_string stripped them. Line ends are "\\n" in the
  port (comm.c adds the "\\r").
- mob names: the old loader lowercased 30 of them.
- socials: the strings as fread_string_eol reads them.
- helps: a list in stock file order (help.are, rom.are, group.are), so two
  helps may share a keyword (stock has two STEAL helps). The port's own
  helps for its own or stock immortal commands (debug, owhere, sset) follow
  them, and its placeholder "at" help gives way to stock's AT. (Its DOAT
  help, for a command that does not exist, is gone: ruled 2026-10-13.) A
  literal bracket in help text is stored as "[[" or "]]", the port's colour
  escapes, so the colour pass prints it as written (wave 4 Task 12).

Re-running it is harmless: a second run changes nothing.
"""

from __future__ import annotations

import json
import os
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typing import Any

    # The JSON of an area file is free-form: dicts and lists of mixed values.
    type Blob = Any

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audit_areas as aa  # noqa: E402
from rom24.miniboa.terminal import escape  # noqa: E402

REPO = aa.REPO
AREAS = os.path.join(REPO, "src", "areas")
PORT_ONLY_HELPS = ("DEBUG", "OWHERE", "SSET")

ROOM = "__class__/rom24.handler_room.Room"
NPC = "__class__/rom24.handler_npc.Npc"
ITEM = "__class__/rom24.handler_item.Items"
EXIT = "__class__/rom24.world_classes.Exit"
ED = "__class__/rom24.world_classes.ExtraDescrData"
AFF = "__class__/rom24.handler_game.AFFECT_DATA"
BIT = "__class__/rom24.bit.Bit"
AREA = "__class__/rom24.world_classes.Area"
SOCIAL = "__class__/rom24.handler_game.SOCIAL_DATA"
HELP = "__class__/rom24.handler_game.HELP_DATA"


def text(stock_text: str) -> str:
    """A stock fread_string value with the port's "\\n" line ends."""
    return stock_text.replace("\n\r", "\n")


def load(path: str) -> Blob:
    with open(path) as fp:
        return json.load(fp)


def write(path: str, blob: Blob) -> None:
    with open(path, "w") as fp:
        json.dump(blob, fp, indent=2, sort_keys=True)


def extra_descr(stock_eds: list[tuple[str, str]]) -> list[Blob]:
    return [{ED: {"description": text(d), "keyword": text(k)}} for k, d in stock_eds]


def fix_rooms(rooms: list[Blob], stock: aa.StockWorld) -> None:
    for blob in rooms:
        r = blob[ROOM]
        sr = stock.rooms[r["vnum"]]
        r["name"] = text(sr["name"])
        r["description"] = text(sr["description"])
        r["extra_descr"] = extra_descr(sr["extra_descr"])
        for door, ex in enumerate(r["exit"]):
            if ex is None:
                continue
            e, se = ex[EXIT], sr["exit"][door]
            e["exit_info"][BIT]["bits"] = se["exit_info"]
            e["keyword"] = text(se["keyword"])
            e["description"] = text(se["description"])


def fix_mobiles(mobs: list[Blob], stock: aa.StockWorld) -> None:
    for blob in mobs:
        m = blob[NPC]
        sm = stock.mobs[m["vnum"]]
        m["name"] = text(sm["name"])
        m["short_descr"] = text(sm["short_descr"])
        m["long_descr"] = text(sm["long_descr"])
        m["description"] = text(sm["description"])
        for f in ("act", "affected_by", "off_flags", "imm_flags", "res_flags", "vuln_flags", "form", "parts"):
            m[f][BIT]["bits"] = sm[f]
        m["armor"] = list(sm["ac"])
        m["sex"] = sm["sex"]


def fix_objects(objs: list[Blob], stock: aa.StockWorld) -> None:
    for blob in objs:
        o = blob[ITEM]
        so = stock.objs[o["vnum"]]
        o["name"] = text(so["name"])
        o["short_descr"] = text(so["short_descr"])
        o["description"] = text(so["description"])
        o["material"] = text(so["material"])
        for i, v in enumerate(so["value"]):
            if isinstance(v, int) and isinstance(o["value"][i], int) and v != o["value"][i]:
                o["value"][i] = v
        o["affected"] = [
            {AFF: {
                "bitvector": a["bitvector"], "duration": a["duration"], "level": a["level"],
                "location": a["location"], "modifier": a["modifier"], "type": a["type"],
                "valid": True, "where": a["where"],
            }}
            for a in so["affected"]
        ]
        o["extra_descr"] = extra_descr(so["extra_descr"])


def fix_area(area_blob: Blob, stock: aa.StockWorld, fname: str) -> None:
    a = area_blob[AREA]
    sa = next(x for x in stock.areas if x["file"] == fname)
    a["credits"] = text(sa["credits"])


def fix_socials(socials: list[Blob], stock: aa.StockWorld) -> None:
    by_name = {s["name"]: s for s in stock.socials}
    for blob in socials:
        s = blob[SOCIAL]
        ss = by_name[s["name"]]
        for f, v in ss.items():
            if f != "name":
                s[f] = v


def fix_helps(helps: Blob, stock: aa.StockWorld) -> list[Blob]:
    """helps.json was a dict keyed by keyword (alphabetical, one help per
    keyword). Make it a list in stock order."""
    if isinstance(helps, list):
        port = {h[HELP]["keyword"]: h for h in helps}
    else:
        port = helps
    out = [
        {HELP: {"keyword": h["keyword"], "level": h["level"], "text": escape(text(h["text"]), "pyom")}}
        for h in stock.helps
    ]
    for keyword in PORT_ONLY_HELPS:
        h = dict(port[keyword][HELP])
        if not h["text"].endswith("\n"):
            h["text"] += "\n"  # as stock help text ends
        out.append({HELP: h})
    return out


def main() -> None:
    aa.logging.disable(aa.logging.CRITICAL)
    aa.load_port_tables()
    stock = aa.StockWorld(aa.Tables())
    stock.load_all()
    for name in sorted(os.listdir(AREAS)):
        d = os.path.join(AREAS, name)
        if name == "_global" or not os.path.isfile(os.path.join(d, "area.json")):
            continue
        area_blob = load(os.path.join(d, "area.json"))
        fname = area_blob[AREA]["file_name"]
        fix_area(area_blob, stock, fname)
        write(os.path.join(d, "area.json"), area_blob)
        for fn, fixer in (("rooms.json", fix_rooms), ("mobiles.json", fix_mobiles), ("objects.json", fix_objects)):
            blob = load(os.path.join(d, fn))
            fixer(blob, stock)
            write(os.path.join(d, fn), blob)
    g = os.path.join(AREAS, "_global")
    socials = load(os.path.join(g, "socials.json"))
    fix_socials(socials, stock)
    write(os.path.join(g, "socials.json"), socials)
    write(os.path.join(g, "helps.json"), fix_helps(load(os.path.join(g, "helps.json")), stock))


if __name__ == "__main__":
    main()
