"""Convert player files to the form the game reads now (player_files.FORMAT).

    python tools/convert_players.py <old folder> <new folder>

Reads every character in <old folder> and writes it to <new folder>, which
must be empty or missing. Nothing is ever written into <old folder>. Run it
from a checkout of the build you are about to start, on a copy of the live
players folder.

The old files are dumps of engine objects. The game that wrote them repaired
them a little at each load; those repairs are done here, once:

- lists saved oldest first are turned round (files before parity wave 2);
- the wave 4 repairs: trust 1 above level 1, the swapped condition, played 0,
  and a pet's old armor and cleric flag;
- an object's copy of its index's extra descriptions is taken off its own;
- an object's fields that equal its index's are left out, as stock does.

Each character is converted whole or not at all. Notes (an object whose vnum
no area has, a file no list names) go to stdout. A character that cannot be
converted is named on stderr, the others still are, and the exit code is 1.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import sys
import time
from typing import TYPE_CHECKING, Any, cast

if TYPE_CHECKING:
    import enum
    from collections.abc import Generator

    from rom24.handler_item import Items

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
if __name__ == "__main__":
    os.environ.setdefault("ROM24_LOGGING_LEVEL", "WARNING")  # the notes are what to read

from rom24 import (  # noqa: E402
    flags as F,  # noqa: N812 short: most lines of the table name it
    game_utils,
    instance,
    merc,
    object_creator,
    packs,
    player_files,
)
from rom24.handler_pc import _SAME_NAME  # noqa: E402

type Old = dict[str, Any]


class CannotConvert(ValueError):  # noqa: N818 it reads as what it says
    """This character's files make no sense. The text says why."""


# --- the old codec ------------------------------------------------------------

_BIT = "__class__/rom24.bit.Bit"
_ITEM_FLAGS = "__class__/rom24.item_flags.ItemFlags"
_FLAG_TABLES: dict[str, type[enum.IntFlag]] = {
    "affect_flags": F.AffectFlag,
    "off_flags": F.OffFlag,
    "imm_flags": F.ImmFlag,
    "form_flags": F.FormFlag,
    "part_flags": F.PartFlag,
    "comm_flags": F.CommFlag,
    "exit_flags": F.ExitFlag,
    "wiznet_table": F.WizFlag,
}


def decode(data: Any) -> Any:  # noqa: ANN401 any JSON value
    """An old file's value, with its tags undone: a tagged object is the dict
    of its fields, a flag value a number, and a flag set (extra, wear,
    weapon)."""
    if isinstance(data, list):
        return [decode(value) for value in data]
    if not isinstance(data, dict):
        return data
    if _BIT in data:
        return data[_BIT]["bits"]
    if _ITEM_FLAGS in data:
        return _item_flags(data[_ITEM_FLAGS])
    if len(data) == 1:
        ((tag, value),) = data.items()
        if tag in ("__type__/tuple", "__type__/set"):
            return decode(value)
        if tag in ("__type__/dict", "__type__/OrderedDict"):
            return {decode(key): decode(one) for key, one in value}
        if tag == "__type__/namedtuple":  # a table row: a skill's name is what is left of it
            return value["values"][0]
        if tag.startswith("__class__/"):
            return decode(value)
    return {key: decode(value) for key, value in data.items()}


def _item_flags(sets: Old) -> tuple[F.ExtraFlag, F.WearFlag, F.WeaponFlag]:
    """Four sets of names: the wear slots, the attributes, the restrictions
    and the weapon's. The "light" slot is the item type, not a flag."""
    found = {name for key in ("equips_to", "item_attributes", "item_restrictions") for name in decode(sets[key])}
    if "shop_inventory" in found:  # an old reset's name for it
        found.add("inventory")
    wear = F.WearFlag(0)
    for bit, slots in F.WEAR_SLOTS.items():
        if found & set(slots):
            wear |= bit
    for name, bit in (("take", F.WearFlag.TAKE), ("no_sac", F.WearFlag.NO_SAC)):
        if name in found:
            wear |= bit
    extra, weapon = F.ExtraFlag(0), F.WeaponFlag(0)
    for name, bit in F.names(F.ExtraFlag).items():
        if name in found:
            extra |= bit
    for name, bit in F.names(F.WeaponFlag).items():
        if name in decode(sets["weapon_attributes"]):
            weapon |= bit
    return extra, wear, weapon


# --- one object ---------------------------------------------------------------

# Fields of an old object that the game never read back, or works out again.
_OBJECT_UNUSED = set(
    "_environment _equipped _equipped_to _equips_to _room_vnum area available_light carry_number carry_weight count "
    "form parts is_area is_item is_living is_room long_descr material new_format on owner reset_num size valid "
    "was_in_room zone zone_template".split()
)
_OBJECT_USED = set(
    "vnum instance_id inventory name short_descr description flags extra_flags wear_flags item_type weight level value "
    "condition cost timer enchanted affected extra_descr ed_own_only".split()
)


def _affects(rows: list[Old]) -> list[dict[str, object]]:
    return [
        {key: row.get(key, 0) for key in ("type", "where", "level", "duration", "location", "modifier", "bitvector")}
        for row in rows
    ]


def own_extra_descr(entries: list[Old], index: Items) -> list[Old] | None:
    """An object's own extra descriptions, newest first. An old file ends with
    a copy of the index's: the last entries, when their keywords are the
    index's in order and, if own entries come first, their texts too. None:
    the list ends otherwise, so nothing tells the two apart."""
    count = len(index.extra_descr)
    if not count or not entries:
        return entries
    head, tail = entries[:-count], entries[-count:]
    copied = [one["keyword"] for one in tail] == [one.keyword for one in index.extra_descr] and (
        not head
        or all(
            one["description"].rstrip() == known.description.rstrip()
            for one, known in zip(tail, index.extra_descr)
        )
    )
    return head if copied else None


def convert_object(old: Old, path: str, oldest_first: bool, notes: list[str]) -> player_files.ObjectFile | None:
    """One object's row, or None when no area has its vnum (the game frees
    such an object: stock save.c fread_obj 1369-1372)."""
    if type(old["vnum"]) is not int:
        raise CannotConvert("%r is no vnum" % (old["vnum"],))
    unknown = set(old) - _OBJECT_USED - _OBJECT_UNUSED
    if unknown:
        raise CannotConvert("unknown fields: %s" % ", ".join(sorted(unknown)))
    index = instance.item_templates.get(old["vnum"])
    if index is None:
        return None
    fresh = cast("dict[str, Any]", object_creator.index_fields(index))
    fields = {key: old[key] for key in fresh if key in old}
    if "extra_flags" in fields:
        fields["extra_flags"] = F.ExtraFlag(fields["extra_flags"])
    if "wear_flags" in fields:
        fields["wear_flags"] = F.WearFlag(fields["wear_flags"])
    if "flags" in old and "extra_flags" not in old:
        extra, wear, weapon = old["flags"]
        fields["extra_flags"], fields["wear_flags"] = extra, wear
        if fields.get("item_type", index.item_type) == merc.ITEM_WEAPON:
            # value[4] could be stale: the names are what the game played by.
            fields["value"] = [*fields.get("value", fresh["value"])[:4], int(weapon)]
    enchanted = old.get("enchanted", False)
    affects = [
        paf
        for paf in _affects(old.get("affected", []))
        # A copy of the index's own affect (type -1) is read from the index.
        if paf["type"] != -1 or (enchanted and paf["location"] != merc.APPLY_SPELL_AFFECT)
    ]
    texts = old.get("extra_descr", [])
    own = texts if old.get("ed_own_only") else own_extra_descr(texts, index)
    if own is None:
        notes.append(
            "object %s: cannot tell its own extra descriptions from an old copy of its index's; kept all"
            % old["instance_id"]
        )
        own = texts[::-1]  # the old game did not turn such a list round
    contents = old.get("inventory", [])
    condition = old.get("condition", 0)
    return player_files.make(
        player_files.ObjectFile,
        path,
        format=player_files.FORMAT,
        vnum=old["vnum"],
        id=old["instance_id"],
        contents=contents[::-1] if oldest_first else contents,
        condition=0 if condition == index.condition else condition,
        cost=old.get("cost", 0),
        timer=old.get("timer", 0),
        enchanted=enchanted,
        affects=affects,
        extra_descr=own,
        **{key: value for key, value in fields.items() if value != fresh[key]},
    )


# --- one pet ------------------------------------------------------------------


def convert_pet(old: Old, repair: bool, path: str) -> player_files.PetFile:
    """Convert an old pet record. With `repair`, give back the template's armor if it was loaded as a tenth, and
    take off a cleric flag the template lacks.
    """
    fields = {key: value for key, value in old.items() if key != "affected"}
    if "act" in fields:
        fields["act"] = F.ActFlag(fields["act"])
    if "affected_by" in fields:
        fields["affected_by"] = F.AffectFlag(fields["affected_by"])
    if "comm" in fields:
        fields["comm"] = F.CommFlag(fields["comm"])
    template = instance.npc_templates.get(old["vnum"])
    if repair and template is not None:
        # Backlog item 35: a mob's armor was loaded as a tenth of stock's, and
        # most mobs had a cleric flag that stock does not give them.
        if all(a == game_utils.c_div(i, 10) for a, i in zip(fields["armor"], template.armor)):
            fields["armor"] = list(template.armor)
        if "act" in fields and not template.act & F.ActFlag.CLERIC:
            fields["act"] &= ~F.ActFlag.CLERIC
    fields["logoff"] = int(fields.get("logoff", time.time()))
    return player_files.make(player_files.PetFile, path, affects=_affects(old.get("affected", [])), **fields)


# --- one character ------------------------------------------------------------

# Fields of an old player.json that the game never read back, or sets anew at
# each load.
_PLAYER_UNUSED = set(
    "_environment _equipped _equipped_to _equips_to _fighting _saved_room_vnum area available_light buffer captured "
    "carry_number carry_weight confirm_delete dam_type daze failed_attempts form gen_data group imm_flags is_area "
    "is_item is_living is_room leader logon master material on parts pet prefix reply res_flags size timer valid "
    "vuln_flags wait was_in_room weight zone zone_template".split()
)
_PLAYER_USED = {*_SAME_NAME} | set(
    "instance_id id auth _race _clan _guild _trust _title _room_vnum alias group_known affected slots pet_save "
    "list_order repairs version logoff _last_login _last_logout".split()
)


def _room(old: Old) -> int | None:
    """A character saved idling in limbo is in the room it left. The oldest
    files hold that room whole (was_in_room)."""
    was = old.get("was_in_room")
    vnum: int | None = old.get("_room_vnum")  # ty: ignore[unsound-assignment] an old file's value; player_files checks it
    if vnum == merc.ROOM_VNUM_LIMBO and isinstance(was, dict) and isinstance(was.get("vnum"), int):
        return int(was["vnum"])
    return vnum


def convert_player(old: Old, path: str) -> player_files.PlayerFile:
    """Convert an old player.json to a PlayerFile. Raises CannotConvert for unknown fields or a version other than 5.
    With `repair`, it also does the wave 4 repairs of trust, condition and played time.
    """
    unknown = set(old) - _PLAYER_USED - _PLAYER_UNUSED
    if unknown:
        raise CannotConvert("unknown fields: %s" % ", ".join(sorted(unknown)))
    if old.get("version", 5) != 5:
        raise CannotConvert("version %s; every build wrote 5" % old["version"])
    fields = {name: old[name] for name in _SAME_NAME if name in old}
    for name, family in (
        ("act", F.PlrFlag), ("affected_by", F.AffectFlag), ("comm", F.CommFlag), ("wiznet", F.WizFlag),
    ):
        if fields.get(name) is not None:
            fields[name] = family(fields[name])
    # A flag field that an old bug saved as null starts again.
    if not fields.get("act"):
        fields["act"] = F.PlrFlag.NOSUMMON
    if fields.get("affected_by") is None:
        fields["affected_by"] = F.AffectFlag(0)
    if fields.get("comm") is None:
        fields["comm"] = F.CommFlag.COMBINE | F.CommFlag.PROMPT
    if fields["position"] == merc.POS_FIGHTING:
        fields["position"] = merc.POS_STANDING
    inventory = list(dict.fromkeys(old.get("inventory", [])))
    fields["inventory"] = inventory if old.get("list_order") == "newest_first" else inventory[::-1]
    fields["learned"] = {name: value for name, value in old.get("learned", {}).items() if value and value > 0}
    trust = old.get("_trust", 0)
    repair = "wave4" not in (old.get("repairs") or [])
    if repair:
        # Backlog items 23 and 36, and wave 3's item 20 (see Pc's history).
        if trust == 1 and old["level"] > 1:
            trust = 0
        if fields["condition"] == [48, 48, 48, 0]:
            fields["condition"] = [0, 48, 48, 48]
        if not fields.get("played") and old["level"] > 1:
            fields["played"] = old["level"] * 3 * 3600
    worn: dict[str, int] = {}
    for slot, item_id in old["slots"]["equipped"].items():
        # An object is worn once (the oldest files hold a two-handed weapon
        # in off_hand too; main_hand comes first).
        if item_id and item_id not in worn.values():
            worn[slot] = item_id
    alias = old.get("alias") or {}
    pet = old.get("pet_save")
    return player_files.make(
        player_files.PlayerFile,
        path,
        **fields,
        format=player_files.FORMAT,
        id=old["instance_id"],
        pc_id=old.get("id") or 0,
        auth=(old.get("auth") or {}).get("secret"),
        race=old.get("_race") or "human",
        clan=old.get("_clan") or None,
        guild=old.get("_guild") or "mage",
        trust=trust,
        title=old.get("_title") or "",
        room=_room(old),
        alias=[list(pair) for pair in (alias.items() if isinstance(alias, dict) else alias)],
        groups=[name for name, known in old.get("group_known", {}).items() if known],
        last_login=old.get("_last_login"),
        last_logout=old.get("_last_logout"),
        logoff=int(old.get("logoff", time.time())),
        affects=_affects(old.get("affected", [])),
        worn=worn,
        pet=convert_pet(pet, repair, path) if pet else None,
    )


def convert_login(old: Old, player: player_files.PlayerFile, path: str) -> player_files.LoginFile:
    """Make the LoginFile (password, auth, flags, login times) from an old login record and the converted player."""
    return player_files.make(
        player_files.LoginFile,
        path,
        format=player_files.FORMAT,
        name=old.get("name") or player.name,
        pwd=old["pwd"],
        auth=(old.get("auth") or {}).get("secret"),
        is_immortal=bool(old.get("is_immortal")),
        is_banned=bool(old.get("is_banned")),
        is_permit=bool(old.get("is_permit", player.act & F.PlrFlag.PERMIT)),
        id=player.id,
        last_login=old.get("last_login"),
        last_logout=old.get("last_logout"),
    )


# What a damaged file makes the code above raise.
_DAMAGED = (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError, RecursionError)


@contextlib.contextmanager
def _naming(path: str) -> Generator[None]:
    """Put the old file's name in front of whatever is wrong with it."""
    try:
        yield
    except _DAMAGED as exc:
        what = str(exc) if isinstance(exc, CannotConvert) else "%s: %s" % (type(exc).__name__, exc)
        raise CannotConvert("%s: %s" % (os.path.basename(path), what)) from exc


def _read(path: str) -> Old:
    with open(path) as fp:
        data = json.load(fp)
    if isinstance(data, dict) and not player_files.is_old(data):
        raise CannotConvert("it is in the new form already")
    data = decode(data)
    if not isinstance(data, dict):
        raise CannotConvert("it holds no JSON object")
    return data


def convert_character(old_dir: str, new_dir: str) -> list[str]:
    """Convert one character's folder. Returns the notes. Nothing is written
    unless every file of it converts."""
    notes: list[str] = []
    path = os.path.join(old_dir, "player.json")
    with _naming(path):
        old = _read(path)
        player = convert_player(old, os.path.join(new_dir, "player.json"))
    path = os.path.join(old_dir, "login.json")
    with _naming(path):
        login = convert_login(_read(path), player, os.path.join(new_dir, "login.json"))
    oldest_first = old.get("list_order") != "newest_first"

    found: dict[int, str] = {}
    # equipment/ holds leftovers: an object also in inventory/ is that one.
    for folder in ("equipment", "inventory"):
        where = os.path.join(old_dir, folder)
        for name in sorted(os.listdir(where)) if os.path.isdir(where) else []:
            number = name.removesuffix("-item.json")
            if number != name and number.isascii() and number.isdigit():
                found[int(number)] = os.path.join(where, name)
    objects: dict[int, player_files.ObjectFile] = {}
    todo = [*player.inventory, *player.worn.values()]
    while todo:
        number = todo.pop()
        if number in objects:
            continue
        if number not in found:
            notes.append("object %d has no file; the game drops it" % number)
            continue
        path = found.pop(number)
        with _naming(path):
            one = _read(path)
            row = convert_object(
                one, os.path.join(new_dir, "inventory", "%d-item.json" % number), oldest_first, notes
            )
        if row is None:
            notes.append("object %d: no area has vnum %s; the game drops it" % (number, one["vnum"]))
            continue
        objects[number] = row
        todo += row.contents
    notes += ["object %d: no list names it; left out" % number for number in sorted(found)]

    for number, row in objects.items():
        player_files.write(os.path.join(new_dir, "inventory", "%d-item.json" % number), row)
    player_files.write(os.path.join(new_dir, "player.json"), player)
    player_files.write(os.path.join(new_dir, "login.json"), login)
    return notes


def convert_all(old_root: str, new_root: str) -> tuple[int, dict[str, str]]:
    """Convert every character. Returns how many were, and each one that could
    not be with the reason."""
    done = 0
    failed: dict[str, str] = {}
    for folder, _dirs, files in sorted(os.walk(old_root)):
        if not {"login.json", "player.json"} & set(files):
            continue
        name = os.path.relpath(folder, old_root)
        try:
            notes = convert_character(folder, os.path.join(new_root, name))
        except (CannotConvert, OSError) as exc:
            failed[name] = str(exc)
            continue
        done += 1
        for note in notes:
            print("%s: %s" % (name, note))
    return done, failed


def load_world() -> None:
    """The tables and the areas' indexes: an object is compared with its
    index. Nothing is reset or saved."""
    from rom24 import area_loader_json
    from rom24.database.read import read_tables

    packs.load_pack_code()
    read_tables.read_tables()
    area_loader_json.load_areas_json()


def main(argv: list[str] | None = None) -> int:
    """Command line: convert the players folder `old` into the empty folder `new`. Gives 1 if any character failed."""
    parser = argparse.ArgumentParser(description="Convert player files to the form the game reads now.")
    parser.add_argument("old", help="a copy of the players folder; only read")
    parser.add_argument("new", help="the folder to write; empty or missing")
    args = parser.parse_args(argv)
    old, new = os.path.realpath(args.old), os.path.realpath(args.new)
    if not os.path.isdir(old):
        parser.error("%s is not a folder" % args.old)
    if os.path.isdir(new) and os.listdir(new):
        parser.error("%s is not empty" % args.new)
    if os.path.commonpath([old, new]) in (old, new):
        parser.error("one folder is inside the other")
    load_world()
    done, failed = convert_all(old, new)
    print("%d characters converted, %d not." % (done, len(failed)))
    for name, reason in failed.items():
        print("NOT CONVERTED %s: %s" % (name, reason), file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
