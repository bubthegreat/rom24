"""KBK's commands of olc.c, olc_save.c and sqlite.c.

The engine has no online editor (OLC) and no database. An area is a folder of
JSON files in src/packs/kbk/areas, made by tools/convert_areas.py from KBK's
.are files; it is edited there and put in the running game with
``reload kbk/<area>``. A player is a folder of JSON files (handler_pc.pfile_dir).

- What only reads the world or the player files is ported on them: alist,
  resets (its list of a room's resets), cabalstat and charmed.
- The editors (edit, aedit, redit, medit, oedit), resets' editing, asave and
  progset say how it is done here.
- ltrack searches KBK's log of logins (lib/creation_helpers.py login_log).
  pktrack is hooks/sys_fight.py's, on the log of player kills.
"""

from __future__ import annotations

import glob
import os
import time
from typing import TYPE_CHECKING, cast

from rom24 import api, comm, game_utils, handler_pc, instance, merc, player_files, sections, settings
from rom24.flags import RoomFlag

if TYPE_CHECKING:
    from rom24.living import Living
    from rom24.world_classes import Reset

MAX_VNUM = 99999  # KBK merc.h 202
WEAR_NONE = -1  # KBK merc.h 1931
# KBK tables.c wear_loc_strings 672-694, by KBK's WEAR_* number.
WEAR_LOC_STRINGS = {
    WEAR_NONE: "in the inventory",
    0: "as a light",
    1: "on the left finger",
    2: "on the right finger",
    3: "around the neck (1)",
    4: "around the neck (2)",
    5: "on the body",
    6: "over the head",
    7: "on the legs",
    8: "on the feet",
    9: "on the hands",
    10: "on the arms",
    11: "as a shield",
    12: "about the shoulders",
    13: "around the waist",
    14: "on the left wrist",
    15: "on the right wrist",
    16: "wielded",
    17: "held in the hands",
    18: "dual wielded",
}

NO_OLC = (
    "There is no online editor here. Each area is a folder of JSON files in src/packs/kbk/areas\n"
    "(made by tools/convert_areas.py from KBK's .are files): edit them there, then type\n"
    "'reload kbk/<area>' to put the new version in the game.\n"
)


def _wear_loc_string(number: int) -> str:
    """KBK bit.c flag_string 162-184 on wear_loc_strings, a table of values:
    the name of that value, "none" for one it does not have."""
    return WEAR_LOC_STRINGS.get(number, "none")


# --- the editors, asave and progset ---------------------------------------------------------


@api.command("edit", pos=merc.POS_DEAD, level=53)
def do_olc(ctx: api.CommandCtx) -> None:
    """KBK olc.c do_olc 688-713: the editors' entry (area, room, object,
    mobile). The engine has none: it says how an area is edited here."""
    ctx.ch.send(NO_OLC)


@api.command("aedit", pos=merc.POS_DEAD, level=53)
def do_aedit(ctx: api.CommandCtx) -> None:
    """KBK olc.c do_aedit 717-769: the area editor. None here (do_olc)."""
    ctx.ch.send(NO_OLC)


@api.command("redit", pos=merc.POS_DEAD, level=53)
def do_redit(ctx: api.CommandCtx) -> None:
    """KBK olc.c do_redit 772-835: the room editor. None here (do_olc). Its
    "redit reset" resets the room; areset resets an area here."""
    ctx.ch.send(NO_OLC)


@api.command("oedit", pos=merc.POS_DEAD, level=53)
def do_oedit(ctx: api.CommandCtx) -> None:
    """KBK olc.c do_oedit 837-906: the object editor. None here (do_olc).
    As in KBK, a mob gets no answer."""
    if ctx.ch.is_npc():
        return
    ctx.ch.send(NO_OLC)


@api.command("medit", pos=merc.POS_DEAD, level=53)
def do_medit(ctx: api.CommandCtx) -> None:
    """KBK olc.c do_medit 908-973: the mobile editor. None here (do_olc)."""
    ctx.ch.send(NO_OLC)


@api.command("asave", pos=merc.POS_DEAD, level=53)
def do_asave(ctx: api.CommandCtx) -> None:
    """KBK olc_save.c do_asave: writes the areas that OLC changed to their
    .are files. Nothing in the game changes an area here: its files are
    edited where they are (do_olc)."""
    ctx.ch.send(
        "Nothing to save: no area is changed in the game here. Each area is a folder of JSON files\n"
        "in src/packs/kbk/areas (made by tools/convert_areas.py from KBK's .are files): edit them\n"
        "there, then type 'reload kbk/<area>' to put the new version in the game.\n"
    )


@api.command("progset", pos=merc.POS_DEAD, level=60)
def do_progset(ctx: api.CommandCtx) -> None:
    """KBK olc.c do_progset 1496-1570: names the C function of an object's,
    a mob's or a room's prog. A prog here is Python, bound to its vnum by
    the decorator of its trigger: it is written in the area's progs.py. As
    in KBK, a mob gets no answer."""
    if ctx.ch.is_npc():
        return
    ctx.ch.send(
        "Progs are Python here, not named in the game: a prog is a function in its area's progs.py\n"
        "(src/packs/kbk/areas/<area>/progs.py) with the decorator of its trigger and vnum, for\n"
        "example @api.on_wear(28025). Write it there, then type 'reload kbk/<area>'.\n"
    )


# --- alist ---------------------------------------------------------------------------------------


@api.command("alist", pos=merc.POS_DEAD, level=53)
def do_alist(ctx: api.CommandCtx) -> None:
    """KBK olc.c do_alist 1467-1494: each area, its vnums, file, security
    and builders (KBK's area section). KBK's interp.c lists alist at L3
    and at 53; its interpret tests the level as it looks for a row, so one
    of 53 finds the second: 53."""
    wiz = api.pack_module("kbk/lib/wiz_helpers.py")
    ch = ctx.ch
    if ctx.arg.lower() == "free":
        _alist_free(ctx)
        return
    result = "[%3s] [%-27s] (%-5s-%5s) [%-10s] %3s [%-10s]\n" % (
        "Num",
        "Area Name",
        "lvnum",
        "uvnum",
        "Filename",
        "Sec",
        "Builders",
    )
    for area in wiz.areas():
        held = area.packs["kbk"]
        result += "[%3d] %-29.29s (%-5d-%5d) %-12.12s [%d] [%-10.10s]\n" % (
            area.index,
            area.name,
            area.min_vnum,
            area.max_vnum,
            area.file_name,
            held.security,
            held.builders,
        )
    ch.send(result)


def _alist_free(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c show_alist_free 8125-8166: the vnums no area has, from
    the lowest. KBK sorts by min_vnum, highest first (compare_area)."""
    wiz = api.pack_module("kbk/lib/wiz_helpers.py")
    areas = sorted(wiz.areas(), key=lambda area: area.min_vnum, reverse=True)
    out = "[%-5s-%5s] %-5s\n------------- -----\n" % ("lvnum", "uvnum", "Total")
    for i in range(len(areas) - 1, 0, -1):
        if areas[i].max_vnum + 1 != areas[i - 1].min_vnum:
            low, high = areas[i].max_vnum + 1, areas[i - 1].min_vnum - 1
            out += "[%-5d-%5d] %5d\n" % (low, high, (high - low) + 1)
    if areas:
        top = areas[0].max_vnum
        out += "[%-5d-%5d] %5d\n" % (top + 1, MAX_VNUM, (MAX_VNUM - top + 1) + 1)
    _page(ctx, out)


def _page(ctx: api.CommandCtx, text: str) -> None:
    """KBK page_to_char."""
    comm.page_to_char(text, ctx.ch)


# --- resets --------------------------------------------------------------------------------------


def room_resets(vnum: int) -> list[Reset]:
    """KBK db.c load_resets 1726-1838: the resets of each area, given to the
    rooms they load in. M and O go to their room, R to its own; G and E to
    the room of the last M, P to that of the last O (or of the last G or
    E's mob). A door's reset goes to no room. The engine keeps them by
    area; this gives a room's, in KBK's order."""
    wiz = api.pack_module("kbk/lib/wiz_helpers.py")
    found: list[Reset] = []
    for area in wiz.areas():
        last_room = last_obj = 0
        for reset in area.reset_list:
            if reset.command == "M":
                if reset.arg3 in instance.room_templates:
                    last_room = reset.arg3
                    if reset.arg3 == vnum:
                        found.append(reset)
            elif reset.command == "O":
                if reset.arg3 in instance.room_templates:
                    last_obj = reset.arg3
                    if reset.arg3 == vnum:
                        found.append(reset)
            elif reset.command == "P":
                if last_obj == vnum:
                    found.append(reset)
            elif reset.command in "GE":
                if last_room in instance.room_templates:
                    last_obj = last_room
                    if last_room == vnum:
                        found.append(reset)
            elif reset.command == "R" and reset.arg1 == vnum:
                found.append(reset)
    return found


def _display_resets(out: Living, resets: list[Reset]) -> None:
    """KBK olc.c display_resets 975-1183."""
    out.send(
        " No.  Loads    Description       Location         Vnum   Mx Mn Description\n"
        "==== ======== ============= =================== ======== ===== ===========\n"
    )
    mob = None
    for number, reset in enumerate(resets, 1):
        final = "[%2d] " % number
        if reset.command == "M":
            index = instance.npc_templates.get(reset.arg1)
            room = instance.room_templates.get(reset.arg3)
            if index is None:
                out.send(final + "Load Mobile - Bad Mob %d\n" % reset.arg1)
                continue
            if room is None:
                out.send(final + "Load Mobile - Bad Room %d\n" % reset.arg3)
                continue
            mob = index
            final += "M[%5d] %-13.13s in room             R[%5d] %2d-%2d %-15.15s\n" % (
                reset.arg1,
                mob.short_descr,
                reset.arg3,
                reset.arg2,
                reset.arg4,
                room.name,
            )
            before = instance.room_templates.get(room.vnum - 1)
            if before is not None and before.room_flags & RoomFlag.PET_SHOP:
                final = final[:5] + "P" + final[6:]
        elif reset.command == "O":
            obj = instance.item_templates.get(reset.arg1)
            room = instance.room_templates.get(reset.arg3)
            if obj is None:
                out.send(final + "Load Object - Bad Object %d\n" % reset.arg1)
                continue
            if room is None:
                out.send(final + "Load Object - Bad Room %d\n" % reset.arg3)
                continue
            final += "O[%5d] %-13.13s in room             R[%5d]       %-15.15s\n" % (
                reset.arg1,
                obj.short_descr,
                reset.arg3,
                room.name,
            )
        elif reset.command == "P":
            obj = instance.item_templates.get(reset.arg1)
            into = instance.item_templates.get(reset.arg3)
            if obj is None:
                out.send(final + "Put Object - Bad Object %d\n" % reset.arg1)
                continue
            if into is None:
                out.send(final + "Put Object - Bad To Object %d\n" % reset.arg3)
                continue
            final += "O[%5d] %-13.13s inside              O[%5d] %2d-%2d %-15.15s\n" % (
                reset.arg1,
                obj.short_descr,
                reset.arg3,
                reset.arg2,
                reset.arg4,
                into.short_descr,
            )
        elif reset.command in "GE":
            obj = instance.item_templates.get(reset.arg1)
            if obj is None:
                out.send(final + "Give/Equip Object - Bad Object %d\n" % reset.arg1)
                continue
            if mob is None:
                final += "Give/Equip Object - No Previous Mobile\n"
            elif mob.pShop is not None:
                final += "O[%5d] %-13.13s in the inventory of S[%5d]       %-15.15s\n" % (
                    reset.arg1,
                    obj.short_descr,
                    mob.vnum,
                    mob.short_descr,
                )
            else:
                where = _wear_loc_string(WEAR_NONE if reset.command == "G" else reset.arg3)
                final += "O[%5d] %-13.13s %-19.19s M[%5d]       %-15.15s\n" % (
                    reset.arg1,
                    obj.short_descr,
                    where,
                    mob.vnum,
                    mob.short_descr,
                )
        elif reset.command == "R":
            room = instance.room_templates.get(reset.arg1)
            if room is None:
                out.send(final + "Randomize Exits - Bad Room %d\n" % reset.arg1)
                continue
            final += "R[%5d] Exits are randomized in %s\n" % (reset.arg1, room.name)
        else:
            final += "Bad reset command: %s." % reset.command
        out.send(final)


@api.command("resets", pos=merc.POS_DEAD, level=53)
def do_resets(ctx: api.CommandCtx) -> None:
    """KBK olc.c do_resets 1227-1461. Alone, it lists the resets of the
    room. KBK's test of a builder's security goes: a player keeps no OLC
    security here, so all who may use the command may read them. Its
    editing (``resets <number> ...``) changes the area's files here."""
    ch = ctx.ch
    arg1 = ctx.word()
    room = ch.in_room
    if room is None:
        return
    if not arg1:
        resets = room_resets(room.vnum)
        if resets:
            ch.send("Resets: M = mobile, R = room, O = object, P = pet, S = shopkeeper\n")
            _display_resets(ch, resets)
        else:
            ch.send("No resets in this room.\n")
    if game_utils.is_number(arg1):
        ch.send(
            "Resets are not changed in the game here: they are in the area's resets.json\n"
            "(src/packs/kbk/areas/<area>/resets.json). Edit it there, then type 'reload kbk/<area>'.\n"
        )


# --- cabalstat, charmed (sqlite.c) ----------------------------------------------------------------


def _player_files() -> list[player_files.PlayerFile]:
    """Every living player's file (PLAYER_DIR/<initial>/<Name>/player.json),
    by name. KBK's table player_data holds what this reads."""
    found = []
    for path in sorted(glob.glob(os.path.join(glob.escape(settings.PLAYER_DIR), "?", "*", "player.json"))):
        try:
            found.append(player_files.read(path, player_files.PlayerFile))
        except (OSError, player_files.PlayerFileError):
            continue
    return found


@api.command("cabalstat", pos=merc.POS_RESTING, level=0)
def do_cabalstat(ctx: api.CommandCtx) -> None:
    """KBK sqlite.c do_cabalstat 843-952: a cabal's members no higher than
    the one who asks, and when each last logged in. KBK reads its table
    player_data (written at each login and induct); here, the players'
    files (written at each save), in the order of their names."""
    ch = ctx.ch
    state = api.pack_module("kbk/lib/state.py")
    arg = ctx.word()
    own = cast("str", state.char(ch).cabal) if not ch.is_npc() else ""
    if ch.is_immortal():
        if not arg:
            if not own:
                ch.send("You must either specify a cabal or be a member of a cabal.\n")
                return
            cabal = own
        else:
            cabal = api.pack_module("kbk/lib/cabals_helpers.py").lookup(arg)
            if not cabal:
                ch.send("No such cabal.\n")
                return
    else:
        if not own:
            ch.send("You aren't in a cabal.\n")
            return
        if not api.pack_module("kbk/lib/cabals_helpers.py").is_leader(ch):
            ch.send("You aren't the leader of your cabal.\n")
            return
        cabal = own
    ch.send("Member Name     Last Login\n-----------     ----------\n")
    out = ""
    count = 0
    for file in _player_files():
        if file.level > ch.level or sections.read("player", file.packs)["kbk"].cabal != cabal:
            continue
        count += 1
        if not file.last_login:
            out += "%-11s     N/A\n" % file.name
        else:
            when = time.strftime("%A %b %e", time.localtime(file.last_login))
            out += "%-11s     %-10s\n" % (file.name, when)
    _page(ctx, out)
    ch.send("\nTotal Members Found: %d.\n" % count)


@api.command("charmed", pos=merc.POS_DEAD, level=60, show=0)
def do_charmed(ctx: api.CommandCtx) -> None:
    """KBK sqlite.c do_charmed 727-740 and printCharmed 686-725: the charmed
    mobs a player's quit kept (KBK's saveCharmed: each follower in the
    room). The engine keeps only a player's pet, in its file (stock save.c
    fwrite_pet): this lists that."""
    ch = ctx.ch
    if ch.is_npc():
        return
    name = ctx.arg
    if not name:
        ch.send("Syntax: charmed <player name>\n")
        return
    pet = None
    try:
        path = os.path.join(handler_pc.pfile_dir(name), "player.json")
        if os.path.isfile(path):
            pet = player_files.read(path, player_files.PlayerFile).pet
    except (ValueError, OSError, player_files.PlayerFileError):
        pet = None
    if pet is None:
        ch.send("No charmed mobs have been recorded for %s.\n" % name)
        return
    ch.send("Num Vnum     Charmed Name\n")
    ch.send("--------------------------------------------------\n")
    index = instance.npc_templates.get(pet.vnum)
    short = pet.short_descr if pet.short_descr is not None else index.short_descr if index is not None else ""
    _page(ctx, "%-2d) %-6d - %s\n" % (1, pet.vnum, short))


# --- ltrack (sqlite.c) -------------------------------------------------------------------


@api.command("ltrack", pos=merc.POS_DEAD, level=59)
def do_ltrack(ctx: api.CommandCtx) -> None:
    """KBK sqlite.c do_ltrack 954-1041: searches KBK's log of logins
    (traffic): by name, address, host, time or room, and of one kind. As in
    KBK, "out" finds no automatic quit."""
    ch = ctx.ch
    arg1, arg2 = ctx.word(), ctx.word()
    if not arg1:
        ch.send("Syntax: ltrack <name/date/hostname/ip/vnum> [type]\n")
        ch.send("        ltrack % [type]\n")
        ch.send("Type can be: new, in, or out\n")
        ch.send("Use '%' to show all recent login records (limit 100)\n")
        return
    tables = api.pack_module("kbk/lib/creation_helpers.py")
    kind = (
        {"new": tables.LTYPE_NEW, "in": tables.LTYPE_IN, "out": tables.LTYPE_OUT}.get(arg2.lower(), -1) if arg2 else -1
    )
    rows = tables.traffic_rows(arg1, kind)
    if not rows:
        ch.send("No matching results were found.\n")
        return
    words = {tables.LTYPE_NEW: "NEW CHAR", tables.LTYPE_IN: "LOGIN", tables.LTYPE_OUT: "LOG OUT"}
    _page(
        ctx,
        "".join(
            "%s : %-8s [[%-5d]] %s@%s (%s)\n" % (when, words.get(kind, "AUTOQUIT"), vnum, name, host, ip)
            for name, ip, host, when, kind, vnum in rows
        ),
    )
