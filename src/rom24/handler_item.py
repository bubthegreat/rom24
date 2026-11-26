"""All item handlers we could ever need."""

from __future__ import annotations

import collections.abc
import json
import os
import copy
import hashlib
import time
import logging
import types
from typing import TYPE_CHECKING, Any, Self, cast, overload, override

logger = logging.getLogger(__name__)

from rom24 import atomic_file
from rom24 import instance
from rom24 import settings
from rom24 import equipment
from rom24 import game_utils
from rom24 import type_bypass
from rom24 import inventory
from rom24 import physical
from rom24 import environment
from rom24 import handler_game
from rom24 import object_creator
from rom24 import merc
from rom24.miniboa import terminal
from rom24 import state_checks
from rom24 import item_flags

if TYPE_CHECKING:
    from collections.abc import Callable, Iterable, Sequence
    from typing import Protocol, TypeVar

    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.world_classes import ExtraDescrData

    # An extra-description entry: an ExtraDescrData, or what a caller's own
    # key and text read (tools/pfile_scan.py passes a pfile's raw dicts).
    _Entry = TypeVar("_Entry")

    class _Flagged(Protocol):
        """What has an ItemFlags: an object, or _index_flags' stand-in."""

        flags: item_flags.ItemFlags

# Equip "Flags":
# Keyword: internal identifier
# Value: String Representation

equips_to_strings = {
    "left_finger": "Left Finger",
    "right_finger": "Right Finger",
    "neck": "Neck",
    "collar": "Collar",
    "body": "Body",
    "head": "Head",
    "legs": "Legs",
    "feet": "Feet",
    "hands": "Hands",
    "arms": "Arms",
    "about_body": "About Body",
    "left_wrist": "Left Wrist",
    "right_wrist": "Right Wrist",
    "waist": "Waist",
    "main_hand": "Main Hand",
    "off_hand": "Off Hand",
    "held": "Held",
    "float": "Float",
    "light": "Light",
}

item_restriction_strings = {
    "no_drop": "No Drop",
    "no_sac": "No Sacrifice",
    "no_remove": "No Remove",
    "no_uncurse": "No Uncurse",
    "no_purge": "No Purge",
    "anti_good": "Anti-Good",
    "anti_evil": "Anti-Evil",
    "anti_neutral": "Anti-Neutral",
    "no_locate": "No Locate",
}

item_attribute_strings = {
    "magic": "Magic",
    "glow": "Glowing",
    "hum": "Humming",
    "dark": "Dark",
    "lock": "Lock",
    "evil": "Evil",
    "invis": "Invisible",
    "bless": "Bless",
    "non_metal": "Non Metal",
    "had_timer": "Had Timer",
    "burn_proof": "Burn Proof",
    "melt_drop": "Melt Drop",
    "rot_death": "Rot Death",
    "vis_death": "Vis Death",
    "inventory": "Inventory",
    "sell_extract": "Sell Extract",
    "take": "Take",
}

weapon_attribute_strings = {
    "flaming": "Flaming",
    "frost": "Frost",
    "vampiric": "Vampiric",
    "sharp": "Sharp",
    "vorpal": "Vorpal",
    "two_handed": "Two-Handed",
    "shocking": "Shocking",
    "poison": "Poison",
}


def saved_affect(paf: handler_game.AFFECT_DATA) -> bool:
    """Stock save.c writes an affect only when `0 <= paf->type < MAX_SKILL`
    (fwrite_char 311, fwrite_pet 389, fwrite_obj 507). The port's affect
    type is a skill name; an int type is 0 (sn 0, "reserved", which stock
    writes) or -1 (an index affect, which it skips)."""
    from rom24 import const

    if isinstance(paf.type, int):
        return paf.type >= 0
    return paf.type in const.skill_table


class ItemValue(collections.abc.Sequence["int | str"]):
    """An object's value[0..4] (stock obj->value), a view of its own list.

    Stock keeps a weapon's flags in value[4] (merc.h IS_WEAPON_STAT reads
    them there; handler.c affect_to_obj 1137-1140 and affect_remove_obj
    1218-1221 set and clear them there). The port keeps them as names in
    item.flags, which fight.py and every other reader use. So for a
    weapon, value[4] reads those names as stock's bits, and a write to it
    sets the names (wave-4 backlog item 5): the two can never disagree.
    Every other index, and every index of another item type, is a plain
    list entry."""

    __slots__ = ("_item",)
    _item: Items

    def __init__(self, item: Items) -> None:
        self._item = item

    def _weapon_flags_at(self, index: int) -> bool:
        if self._item.item_type != merc.ITEM_WEAPON:
            return False
        raw = self._item._value
        return (index + len(raw) if index < 0 else index) == 4 and len(raw) == 5

    @override
    def __len__(self) -> int:
        return len(self._item._value)

    if TYPE_CHECKING:

        @overload
        def __getitem__(self, index: int) -> int | str: ...
        @overload
        def __getitem__(self, index: slice) -> list[int | str]: ...

    @override
    def __getitem__(self, index: int | slice) -> int | str | list[int | str]:
        if isinstance(index, slice):
            return [self[i] for i in range(*index.indices(len(self)))]
        if self._weapon_flags_at(index):
            return stock_weapon_flags(self._item)
        return self._item._value[index]

    if TYPE_CHECKING:

        @overload
        def __setitem__(self, index: int, value: int | str) -> None: ...
        @overload
        def __setitem__(self, index: slice, value: Iterable[int | str]) -> None: ...

    def __setitem__(self, index: int | slice, value: int | str | Iterable[int | str]) -> None:
        if isinstance(index, slice):
            positions = range(*index.indices(len(self)))
            # A slice takes an iterable of values (the overloads above).
            values = list(cast("Iterable[int | str]", value))
            if len(values) != len(positions):
                raise ValueError("an object's value list keeps its length")
            for i, item_value in zip(positions, values):
                self[i] = item_value
            return
        if self._weapon_flags_at(index):
            _apply_weapon_flags(self._item.flags, value)
        # An index takes one value (the overloads above).
        self._item._value[index] = cast("int | str", value)

    @override
    def __iter__(self) -> collections.abc.Iterator[int | str]:
        return (self[i] for i in range(len(self)))

    @override
    def __eq__(self, other: object) -> bool:
        if isinstance(other, ItemValue):
            other = list(other)
        if isinstance(other, list):
            return list(self) == other
        return NotImplemented

    __hash__ = None

    @override
    def __repr__(self) -> str:
        return repr(list(self))

    def copy(self) -> list[int | str]:
        return list(self)

    def __copy__(self) -> list[int | str]:
        return list(self)

    def __deepcopy__(self, memo: dict[int, object]) -> list[int | str]:
        return copy.deepcopy(list(self), memo)

    def to_json(self, outer_encoder: Callable[[Any], object] | None = None) -> list[int | str] | list[object]:
        if outer_encoder is None:
            return list(self)
        return [outer_encoder(v) for v in self]


def _ed_keyword(ed: ExtraDescrData) -> str:
    return ed.keyword


def _ed_text(ed: ExtraDescrData) -> str:
    return ed.description


if TYPE_CHECKING:

    @overload
    def split_index_tail(
        entries: Sequence[ExtraDescrData], index_entries: Sequence[ExtraDescrData]
    ) -> tuple[list[ExtraDescrData], list[ExtraDescrData]]: ...
    @overload
    def split_index_tail(
        entries: Sequence[_Entry],
        index_entries: Sequence[_Entry],
        key: Callable[[_Entry], object],
        text: Callable[[_Entry], str],
    ) -> tuple[list[_Entry], list[_Entry]]: ...


def split_index_tail(
    entries: Sequence[Any],
    index_entries: Sequence[Any],
    key: Callable[[Any], object] = _ed_keyword,
    text: Callable[[Any], str] = _ed_text,
) -> tuple[list[Any], list[Any]]:
    """(own, tail) of an object's extra descriptions. Stock keeps an
    object's own list (obj->extra_descr) and reads the index's
    (pIndexData->extra_descr) live. The port copies the index's list into
    each new object, and "string obj ... ed" puts own ones at the head, so
    the copy is the tail: the last len(index_entries) entries, when their
    keys match the index's in order. Otherwise every entry is own.

    When entries come before that tail, each tail entry must also match
    the index entry's current text, compared after rstrip (fix round 3,
    controller ruling). An own entry can carry the index's keyword, and an
    old loader could leave it last; its text tells it apart. The rstrip
    lets the old converter's copies, which lack only the final newline,
    still count. A list that is only the tail is the copy by its keys
    alone: every port version saved the copy with each object, and an
    area's text fix must still reach it."""
    count = len(index_entries)
    if not count or len(entries) < count:
        return list(entries), []
    head, tail = list(entries[:-count]), list(entries[-count:])
    if [key(e) for e in tail] != [key(e) for e in index_entries]:
        return list(entries), []
    if head and any(
        text(e).rstrip() != text(i).rstrip() for e, i in zip(tail, index_entries)
    ):
        return list(entries), []
    return head, tail


def index_copy_unknown(own: Sequence[object], tail: Sequence[object], index_entries: Sequence[object]) -> bool:
    """True when an object's extra descriptions may hold a stale copy of
    its index's that split_index_tail cannot find: the index has some,
    no tail matches them, and there are entries that could be one."""
    return bool(index_entries) and not tail and bool(own)


_ITEM_KEY = "__class__/" + __name__ + ".Items"
# Stock save.c fwrite_obj 433-467 writes Name, ShD, Desc, Ityp, Wt, Lev and
# Val only when they differ from the index. (ExtF and WeaF, the other two,
# are in the port's "flags": see _drop_index_fields.)
_INDEX_FIELDS = ("name", "short_descr", "description", "item_type", "weight", "level", "value")


def _same_flags(one: item_flags.ItemFlags, other: item_flags.ItemFlags) -> bool:
    return (
        one._equips_to == other._equips_to
        and one._item_attributes == other._item_attributes
        and one._item_restrictions == other._item_restrictions
        and one._weapon_attributes == other._weapon_attributes
    )


def _index_flags(
    template: Items,
    item_type: str | int,
    extra_bits: int | None,
    wear_bits: int | None,
    value: Sequence[int | str] | None,
) -> item_flags.ItemFlags:
    """The flags stock fread_obj ends with: create_object's copy of the
    index's extra_flags, wear_flags and (a weapon's) value[4] (db.c
    1853-1859), then ExtF, WeaF and Val when the pfile wrote them (save.c
    1478, 1649, 1622-1630). None is a field not written."""
    flags = copy.deepcopy(template.flags)
    holder = types.SimpleNamespace(flags=flags)
    if extra_bits is not None:
        set_stock_extra_flags(holder, extra_bits)
    if wear_bits is not None:
        set_stock_wear_flags(holder, wear_bits)
    if value is not None and item_type == merc.ITEM_WEAPON and len(value) == 5:
        _apply_weapon_flags(flags, value[4])
    return flags


def _drop_index_fields(item: Items, fields: dict[str, object]) -> None:
    """Stock save.c fwrite_obj 433-467: in a pfile, Name, ShD, Desc, ExtF,
    WeaF, Ityp, Wt, Lev and Val are written only when they differ from the
    index, and fread_obj (1375) reads each one left out from the index as
    it is at load (wave-4 backlog item 21). `fields` is the object's
    to_json dict; take out each field equal to what create_object(index,
    -1) gives it (object_creator.index_fields). Stock compares with the
    raw index. That differs from create_object's values only for a
    LIGHT's 999, a JUKEBOX and an old-format index (the port's areas have
    none): there stock always writes the field, and reads back the same.

    The port keeps extra_flags, wear_flags and a weapon's value[4] as
    names, in one "flags" key. Each of ExtF and WeaF that differs is
    written as stock's bits ("extra_flags", "wear_flags"), and a weapon's
    flags go with "value" (its value[4]). "flags" is kept only when those
    cannot rebuild the object's own names from the index, so no name is
    ever lost."""
    template = instance.item_templates.get(item.vnum)
    if template is None:
        return
    fresh = object_creator.index_fields(template)
    for key in _INDEX_FIELDS:
        mine = list(item.value) if key == "value" else getattr(item, key)
        if key in fields and mine == fresh[key]:
            del fields[key]
    extra_bits = stock_extra_flags(item)
    if extra_bits == stock_extra_flags(template):
        extra_bits = None
    wear_bits = stock_wear_flags(item)
    if wear_bits == stock_wear_flags(template):
        wear_bits = None
    rebuilt = _index_flags(
        template,
        item.item_type,
        extra_bits,
        wear_bits,
        list(item.value) if "value" in fields else None,
    )
    if "flags" in fields and _same_flags(rebuilt, item.flags):
        del fields["flags"]
        if extra_bits is not None:
            fields["extra_flags"] = extra_bits
        if wear_bits is not None:
            fields["wear_flags"] = wear_bits
    # fwrite_obj writes only obj->extra_descr (520-524); look reads the
    # index's live (act_info.c 1121 and 1130, 1153 and 1161). Write the own
    # head only, and mark it, so the load adds the index's list as it is
    # then. A tail that no longer matches the index (an area renamed a
    # keyword since the copy was made) cannot be told from own entries:
    # write the whole list unmarked, as a file written before this change.
    # The load keeps such a list in the file's order (_read_from_pfile), so
    # this save sees the list the load saw, and each load decides the same
    # way.
    own, tail = split_index_tail(item.extra_descr, template.extra_descr)
    if not index_copy_unknown(own, tail, template.extra_descr):
        fields["extra_descr"] = instance.to_json(own)
        fields["ed_own_only"] = True


def pfile_keeps(ch: Living, item: Items) -> bool:
    """Stock save.c fwrite_obj 420-423, "Castrate storage characters": a
    pfile holds no key, no map whose value[0] is 0, and nothing but a
    container more than two levels above the character. What such an
    object holds is not written either."""
    if ch.level < item.level - 2 and item.item_type != merc.ITEM_CONTAINER:
        return False
    if item.item_type == merc.ITEM_KEY:
        return False
    if item.item_type == merc.ITEM_MAP and not item.value[0]:
        return False
    return True


class Items(
    instance.Instancer,
    environment.Environment,
    physical.Physical,
    inventory.Inventory,
    equipment.Equipment,
    type_bypass.ObjectType,
):
    template_count = 0
    instance_count = 0
    vnum: int
    count: int
    reset_num: int
    extra_descr: list[ExtraDescrData]
    affected: list[handler_game.AFFECT_DATA]
    valid: bool
    enchanted: bool
    new_format: bool
    owner: str
    # A type name (merc.ITEM_*: "weapon", "fountain"); 0 until a template
    # or saved fields set it.
    item_type: str | int
    cost: int
    level: int
    condition: int
    timer: int
    # Stock value[0..4]: numbers, and the port's names (a weapon's class, a
    # spell, a liquid). Read it through value (ItemValue).
    _value: list[int | str]
    flags: item_flags.ItemFlags
    _last_saved: float | None  # time.time() of the last save
    _md5: str | None  # the md5 of the last saved JSON

    def __init__(self, template: Items | None = None, **kwargs: Any) -> None:  # noqa: ANN401 the JSON codec: from_json passes each saved field, of any JSON type
        super().__init__()
        self.is_item = True
        self.vnum = 0
        # instance_id is None here: Instancer.__init__ sets it (super above).
        self.count = 0
        self.reset_num = 0
        self.extra_descr = []
        self.affected = []
        self.valid = False
        self.enchanted = False
        self.new_format = True
        self.owner = ""
        self.item_type = 0
        self.cost = 0
        self.level = 0
        self.condition = 0
        self.timer = 0
        self._value = [0] * 5
        self.flags = item_flags.ItemFlags()
        if kwargs:
            # A saved "value" is the list as it was; it never rewrites the
            # flags it was saved with (see the value setter below).
            if "value" in kwargs:
                kwargs["_value"] = list(kwargs.pop("value"))
            [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]
        if template:
            [setattr(self, k, copy.deepcopy(v)) for k, v in template.__dict__.items()]
            self.instancer()
        elif kwargs and self.instance_id and not self.enchanted:
            # A saved object (pfile or world save) written before
            # create_item stopped copying the index's affects holds them
            # as type -1 copies (the index's type; stock affect_enchant
            # and every spell use another). Stock reads the index live
            # while the object is not enchanted, so drop the copies. Keep
            # an APPLY_SPELL_AFFECT one: stock's create_object makes that
            # copy too (db.c 1956-1958).
            self.affected = [
                paf
                for paf in self.affected
                if paf.type != -1 or paf.location == merc.APPLY_SPELL_AFFECT
            ]
        if self.instance_id:
            self.instance_setup()
            Items.instance_count += 1
        else:
            Items.template_count += 1
        self._last_saved = None
        self._md5 = None

    def __del__(self) -> None:
        try:
            logger.trace("Freeing %s" % str(self))  # ty: ignore[missing-attribute] logging.Logger has no trace, so this raises and the except returns: the body never runs (wave-7 backlog, "Every __del__ stops at its first line")
            if self.instance_id:
                Items.instance_count -= 1
                if instance.items.get(self.instance_id, None):
                    self.instance_destructor()
            else:
                Items.template_count -= 1
        except:
            return

    @override
    def __repr__(self) -> str:
        if not self.instance_id:
            return "<Item Template: %s : %d>" % (self.short_descr, self.vnum)
        else:
            return "<Item Instance: %s : ID %d VNUM %d>" % (
                self.short_descr,
                self.instance_id,
                self.vnum,
            )

    @property
    def value(self) -> ItemValue:
        """Stock obj->value[0..4]: a list-like view (ItemValue) in which a
        weapon's value[4] is its flags (wave-4 backlog item 5)."""
        return ItemValue(self)

    @value.setter
    def value(self, values: Iterable[int | str]) -> None:
        """`obj->value[0..4] = ...`: a weapon's value[4] sets its flags."""
        self._value = list(values)
        if self.item_type == merc.ITEM_WEAPON and len(self._value) == 5:
            _apply_weapon_flags(self.flags, self._value[4])

    # Equipped/Equips To
    @property
    def equipped_to(self) -> str | None:
        """
        Find the slot this item is equipped to on a character and return str name, or return None

        :return: :rtype: str or None
        """
        if self.in_living:
            for k, v in self.in_living.equipped.items():
                if v == self.instance_id:
                    return k
        else:
            return None

    @property
    def equips_to_names(self) -> str:
        """
        return equips_to flags as string

        :param check_occupied:
        :return: :rtype: str
        """
        check_occupied: bool = False
        things: set[str] = set({})
        used = self.equipped_to if check_occupied else None
        for name in self.equips_to:
            if used == name:
                continue
            things.add(equips_to_strings[name])
        return ", ".join(name for name in things)

    @property
    def equips_to(self) -> set[str]:
        """
        Equips To getter

        :return: equips_to set, current slot list it can equip to
        :rtype: set
        """
        if self.is_item:
            return self.flags._equips_to
        else:
            return None  # ty: ignore[invalid-explicit-return] dead: Items.__init__ sets is_item True, and nothing clears it

    @equips_to.setter
    # Default of the equippable flag is True, because the
    # caller will either want to set or clear that status.
    def equips_to(self, slots: Iterable[str]) -> None:
        """
        Clear, and re-set wear slot(s)

        :param slots: iterable
        """
        if self.flags._equips_to:
            self.flags._equips_to.clear()
        self.flags._equips_to |= set(slots)

    # Item Attributes
    @property
    def item_attributes(self) -> set[str]:
        # Item Attribute getter
        """
        return the item_attributes set

        :return: :rtype: set
        """
        return self.flags._item_attributes

    @item_attributes.setter
    def item_attributes(self, attr_set: Iterable[str]) -> None:
        """
        Clear and re-set the attribute set.

        :param attr_set:
        :raise TypeError:
        """
        if self.flags._item_attributes:
            self.flags._item_attributes.clear()
        self.flags._item_attributes |= set(attr_set)

    # Restrictions
    @property
    def item_restriction_names(self) -> str:
        """
        return restriction flags as string

        :return: :rtype: str
        """
        restrictions: set[str] = set({})
        for rstring in self.item_restrictions:
            restrictions.add(item_restriction_strings[rstring])
        return ", ".join(name for name in restrictions)

    @property
    def item_restrictions(self) -> set[str]:
        # Item Restrictions getter
        """
        return item_restriction flags as set

        :return: :rtype: set
        """
        return self.flags._item_restrictions

    @item_restrictions.setter
    def item_restrictions(self, restrictions: Iterable[str]) -> None:
        """
        clear and re-set the restriction set

        :param restrictions: input flags
        """
        if self.flags._item_restrictions:
            self.flags._item_restrictions.clear()
        self.flags._item_restrictions |= set(restrictions)

    # Weapons
    @property
    def weapon_attribute_names(self) -> str:
        """
        return weapon_attribute flags as str

        :return: :rtype: str
        """
        attributes: set[str] = set({})
        for wstring in self.item_restrictions:
            attributes.add(weapon_attribute_strings[wstring])
        return ", ".join(name for name in attributes)

    @property
    def weapon_attributes(self) -> set[str]:
        """
        return weapon_attributes flags as set

        :return: :rtype: set
        """
        return self.flags._weapon_attributes

    @weapon_attributes.setter
    def weapon_attributes(self, weap_attr: Iterable[str]) -> None:
        """
        Clear and re-set weapon_attribute flags

        :param weap_attr: input data
        """
        if self.flags._weapon_attributes:
            self.flags._weapon_attributes.clear()
        self.flags._weapon_attributes |= set(weap_attr)

    def _carrier_and_container(self) -> tuple[Living, Items] | tuple[None, None]:
        """Stock obj_to_obj / obj_from_obj walk `for (; obj_to != NULL;
        obj_to = obj_to->in_obj)` and charge `carried_by` where it is set:
        only the outermost container has it, when a character carries it.
        Return (that character, that container), or (None, None)."""
        container = self
        while container is not None and getattr(container, "is_item", False):
            holder = container.environment
            if holder is not None and getattr(holder, "is_living", False):
                # Only a Living sets is_living, and only an Items is_item
                # (the loop's test).
                return cast("Living", holder), cast("Items", container)
            container = holder
        return None, None

    @override
    def get(self, instance_object: Items) -> Items:
        if instance_object.is_item and instance_object.instance_id in self.inventory:
            self.inventory.remove(instance_object.instance_id)
            # Stock handler.c obj_from_obj 1853-1861: the carrier of the
            # outermost container loses get_obj_number(obj) and
            # get_obj_weight(obj) * WEIGHT_MULT(that container) / 100.
            carrier, container = self._carrier_and_container()
            if carrier is not None:
                carrier.carry_number -= instance_object.get_number()
                carrier.carry_weight -= game_utils.c_div(
                    # A carrier comes with its container (_carrier_and_container).
                    instance_object.get_weight() * state_checks.WEIGHT_MULT(cast("Items", container)), 100
                )
            instance_object.environment = None
            return instance_object
        else:
            raise KeyError(
                "Item to be removed from Item, not in inventory %d"
                % instance_object.instance_id
            )

    @override
    def put(self, instance_object: Items) -> Items:
        if (
            instance_object.is_item
            and instance_object.instance_id not in self.inventory
        ):
            # Stock obj_to_obj (handler.c) prepends to obj_to->contains:
            # the newest item is first.
            self.inventory.insert(0, instance_object.instance_id)  # ty: ignore[invalid-argument-type] an object put in a container is registered, with an id; a None id would be listed, as before
            instance_object.environment = self.instance_id
            # Stock handler.c obj_to_obj 1795-1796.
            if self.vnum == merc.OBJ_VNUM_PIT:
                instance_object.cost = 0
            # Stock obj_to_obj 1798-1806: the carrier of the outermost
            # container gains get_obj_number(obj) and get_obj_weight(obj) *
            # WEIGHT_MULT(that container) / 100. The port changed only this
            # container's own counters, which nothing reads.
            carrier, container = self._carrier_and_container()
            if carrier is not None:
                carrier.carry_number += instance_object.get_number()
                carrier.carry_weight += game_utils.c_div(
                    # A carrier comes with its container (_carrier_and_container).
                    instance_object.get_weight() * state_checks.WEIGHT_MULT(cast("Items", container)), 100
                )
            return instance_object
        else:
            raise KeyError(
                "Item to be added to Item, already in inventory or wrong type "
                "%d, %r" % (instance_object.instance_id, type(instance_object))
            )

    def instance_setup(self) -> None:
        # Only __init__ calls this, and only once the object has an id.
        instance.items[cast(int, self.instance_id)] = self
        instance.global_instances[cast(int, self.instance_id)] = self
        if self.vnum not in instance.instances_by_item.keys():
            instance.instances_by_item[self.vnum] = [cast(int, self.instance_id)]
        else:
            instance.instances_by_item[self.vnum] += [cast(int, self.instance_id)]

    def instance_destructor(self) -> None:
        instance.instances_by_item[self.vnum].remove(self.instance_id)  # ty: ignore[invalid-argument-type] a registered object has an id; an unregistered one raises ValueError here, as before
        del instance.items[self.instance_id]  # ty: ignore[invalid-argument-type] a registered object has an id; an unregistered one raises ValueError above, as before
        del instance.global_instances[self.instance_id]  # ty: ignore[invalid-argument-type] a registered object has an id; an unregistered one raises ValueError above, as before
        # Remove an object.

    def apply_ac(self, ac_position: int) -> int:
        if self.item_type != merc.ITEM_ARMOR:
            return 0
        # Stock handler.c apply_ac: an explicit multiplier per wear
        # location; anything else (light, fingers, wield, float, and
        # unequipped) returns 0, not 1.
        multi = {
            "body": 3,
            "head": 2,
            "legs": 2,
            "about_body": 2,
            "feet": 1,
            "hands": 1,
            "arms": 1,
            "off_hand": 1,  # stock WEAR_SHIELD
            "neck": 1,  # stock WEAR_NECK_1
            "collar": 1,  # stock WEAR_NECK_2
            "waist": 1,
            "left_wrist": 1,
            "right_wrist": 1,
            "held": 1,  # stock WEAR_HOLD
        }
        # An armor's value[0..3] are its AC numbers: only a weapon's class, a
        # spell or a liquid is a name (_WEAPON_CLASSES, _SPELL_VALUES,
        # _LIQUID_TYPES).
        return multi.get(self.equipped_to, 0) * cast(int, self.value[ac_position])

    # enchanted stuff for eq */
    def affect_enchant(self) -> None:
        # okay, move all the old flags into new vectors if we have to
        if not self.enchanted:
            self.enchanted = True
            for paf in instance.item_templates[self.vnum].affected:
                af_new = handler_game.AFFECT_DATA()
                # Stock handler.c affect_enchant 877-878 prepends each copy.
                self.affected.insert(0, af_new)

                af_new.where = paf.where
                af_new.type = max(0, paf.type)
                af_new.level = paf.level
                af_new.duration = paf.duration
                af_new.location = paf.location
                af_new.modifier = paf.modifier
                af_new.bitvector = paf.bitvector

    # given a bitvector of extra/weapon flags, apply or clear the matching
    # named flags on self.flags (mirrors stock's SET_BIT/REMOVE_BIT on
    # obj->extra_flags / obj->value[4], but the port stores flags as names).
    def _set_bitvector_flags(self, bitvector: int, in_type: str, want_set: bool) -> None:
        out_data = types.SimpleNamespace(
            attributes=set(), restrictions=set(), weapon=set(), slots=set()
        )
        game_utils.item_flags_from_bits(bitvector, out_data, in_type)
        for flag_name in out_data.attributes | out_data.restrictions | out_data.weapon:
            setattr(self.flags, flag_name, want_set)

    # give an affect to an object */

    def affect_add(self, paf: handler_game.AFFECT_DATA) -> None:
        paf_new = handler_game.AFFECT_DATA()
        paf_new.where = paf.where
        paf_new.type = paf.type
        paf_new.level = paf.level
        paf_new.duration = paf.duration
        paf_new.location = paf.location
        paf_new.modifier = paf.modifier
        paf_new.bitvector = paf.bitvector
        # Stock handler.c affect_to_obj 1126-1127: the new affect goes at
        # the head of obj->affected (newest first). The port appended.
        self.affected.insert(0, paf_new)
        # apply any affect vectors to the object's extra_flags
        if paf.bitvector:
            if paf.where == merc.TO_OBJECT:
                self._set_bitvector_flags(paf.bitvector, "extra flags", True)
            elif paf.where == merc.TO_WEAPON:
                if self.item_type == merc.ITEM_WEAPON:
                    # Stock handler.c affect_to_obj 1137-1140:
                    # SET_BIT(obj->value[4], paf->bitvector). A weapon's
                    # value[4] is a view of these flags (ItemValue).
                    self._set_bitvector_flags(paf.bitvector, "weapon flags", True)

    def affect_remove(self, paf: handler_game.AFFECT_DATA) -> None:
        if not self.affected:
            print("BUG: Affect_remove_object: no affect.")
            return

        # stock: obj->carried_by != NULL && obj->wear_loc != -1. in_living
        # is the wearer object itself, not an id.
        wearer = self.in_living if self.equipped_to else None
        if wearer is not None:
            wearer.affect_modify(paf, False)

        where = paf.where
        vector = paf.bitvector

        # remove flags from the object if needed */
        if paf.bitvector:
            if paf.where == merc.TO_OBJECT:
                self._set_bitvector_flags(paf.bitvector, "extra flags", False)
            elif paf.where == merc.TO_WEAPON:
                if self.item_type == merc.ITEM_WEAPON:
                    # Stock handler.c affect_remove_obj 1218-1221:
                    # REMOVE_BIT(obj->value[4], paf->bitvector). A weapon's
                    # value[4] is a view of these flags (ItemValue).
                    self._set_bitvector_flags(paf.bitvector, "weapon flags", False)

        if paf not in self.affected:
            print("BUG: Affect_remove_object: cannot find paf.")
            return
        self.affected.remove(paf)
        del paf
        if wearer is not None:
            wearer.affect_check(where, vector)
        return

    # Extract an obj from the world.
    def extract(self) -> None:
        # Stock extract_obj: leave wherever it is (a wearer unequips it on
        # the way out), then extract the contents whether or not it was
        # anywhere.
        if self.environment:
            self.environment.get(self)
        for item_id in self.inventory[:]:
            if self.instance_id not in instance.items:
                logger.error(
                    "Extract_obj: obj %d not found in obj_instance dict."
                    % self.instance_id
                )
                return
            tmp = instance.items[item_id]
            self.get(tmp)
            tmp.extract()
        self.instance_destructor()

    # Return the number of players "on" an object.
    def count_users(self) -> int:
        total = 0
        if self.in_room:
            for person_id in self.in_room.people[:]:
                person = instance.characters[person_id]
                if person.on == self.instance_id:
                    total += 1
        return total

        # Serialization

    def to_json(self, outer_encoder: Callable[[Any], object] | None = None) -> dict[str, object]:
        if outer_encoder is None:
            # The codec instance.to_json passes in. json.JSONEncoder.default,
            # taken unbound, raised TypeError (wave 7 Task 10).
            outer_encoder = instance.to_json

        tmp_dict: dict[str, object] = {}
        for k, v in self.__dict__.items():
            if str(type(v)) in ("<class 'function'>", "<class 'method'>"):
                continue
            elif str(k) in ("_last_saved", "_md5"):
                continue
            elif k == "_value":
                # Saved as "value", with a weapon's value[4] read from its
                # flags (ItemValue).
                tmp_dict["value"] = list(self.value)
            else:
                tmp_dict[k] = v

        cls_name = "__class__/" + __name__ + "." + self.__class__.__name__
        return {cls_name: outer_encoder(tmp_dict)}

    @classmethod
    def from_json(
        cls,
        data: dict[str, Any],
        outer_decoder: Callable[[Any], Any] | None = None,
        player_name: str | None = None,
    ) -> Self | dict[str, Any]:
        if outer_decoder is None:
            # The codec instance.from_json passes in. json.JSONDecoder.decode,
            # taken unbound, raised TypeError (wave 7 Task 10).
            outer_decoder = instance.from_json

        cls_name = "__class__/" + __name__ + "." + cls.__name__
        if cls_name in data:
            tmp_data = outer_decoder(data[cls_name])
            return cls(**tmp_data)
        return data

    def save(
        self,
        is_equipped: bool = False,
        in_inventory: bool = False,
        player_name: str | None = None,
        force: bool = False,
        keep: Callable[[Items], bool] | None = None,
    ) -> None:
        """Write this object and its contents. With a player_name it is part
        of a pfile (stock save.c fwrite_obj): it is always written, and
        `keep` (handler_item.pfile_keeps for the saving character) picks
        the contents to write."""
        if self._last_saved is None:
            self._last_saved = time.time() - settings.SAVE_LIMITER - 2
        if not force and time.time() < self._last_saved + settings.SAVE_LIMITER:
            return

        if player_name is None:
            if self.instance_id:
                top_dir = settings.INSTANCE_DIR
                number = self.instance_id
            else:
                top_dir = settings.AREA_DIR
                number = self.vnum
            if self.in_area.instance_id:  # ty: ignore[missing-union-attribute] the world save (no player_name) saves an object in an area's room; one in no area raises AttributeError, as before
                area_number = self.in_area.instance_id  # ty: ignore[missing-union-attribute] the world save (no player_name) saves an object in an area's room; one in no area raises AttributeError, as before
            else:
                area_number = self.in_area.index  # ty: ignore[missing-union-attribute] the world save (no player_name) saves an object in an area's room; one in no area raises AttributeError, as before
            pathname = os.path.join(
                top_dir, "%d-%s" % (area_number, self.in_area.name), "items"  # ty: ignore[missing-union-attribute] the world save (no player_name) saves an object in an area's room; one in no area raises AttributeError, as before
            )
        else:
            # handler_pc.pfile_dir raises ValueError if the resolved path
            # would land outside PLAYER_DIR (defense in depth -- see
            # handler_pc.pfile_dir). Local import: handler_pc imports this
            # module at module level, so a top-level import here would be
            # circular.
            from rom24 import handler_pc

            top_dir = handler_pc.pfile_dir(player_name)
            number = self.instance_id
            if is_equipped and in_inventory:
                raise ValueError(
                    "A player item cannot be BOTH equipped AND in their inventory!"
                )
            if is_equipped:
                pathname = os.path.join(top_dir, "equipment")
            elif in_inventory:
                pathname = os.path.join(top_dir, "inventory")
            else:
                raise ValueError(
                    "Player items must specify if they are equipped or in their inventory!"
                )

        os.makedirs(pathname, 0o755, True)
        filename = os.path.join(pathname, "%d-item.json" % number)
        # logger.info('Saving %s', filename)
        if player_name is None:
            contents = list(self.inventory)
            js = json.dumps(self, default=instance.to_json, indent=4, sort_keys=True)
        else:
            # Stock fwrite_obj: what it holds is written only when
            # fwrite_obj would write it (420-423), and so is an affect
            # (505-508). A stale id is not written.
            contents = [
                item_id
                for item_id in self.inventory
                if item_id in instance.items
                and (keep is None or keep(instance.items[item_id]))
            ]
            # An object's to_json: {class key: its fields}.
            data = cast("dict[str, dict[str, object]]", instance.to_json(self))
            fields = next(iter(data.values()))
            fields["inventory"] = list(contents)
            fields["affected"] = instance.to_json(
                [paf for paf in self.affected if saved_affect(paf)]
            )
            _drop_index_fields(self, fields)
            js = json.dumps(data, indent=4, sort_keys=True)
        md5 = hashlib.md5(js.encode("utf-8")).hexdigest()
        # A pfile's objects are written on every save, as stock does: a
        # file pruned while the object was elsewhere must come back.
        if player_name is not None or self._md5 != md5:
            self._md5 = md5
            # Stock save.c fwrite_obj truncated the file in place; a crash
            # or a full disk mid-write lost the old item. Write through a
            # temp file and os.replace it over the real one instead, the
            # same way handler_pc's pfile save does.
            atomic_file.write_text(filename, js)

        for item_id in contents:
            if item_id not in instance.global_instances:
                # logger.error('Item %d is in Item %d\'s inventory, but does not exist?', item_id, self.instance_id)
                continue
            # An object holds only objects (Items.put takes only an Items),
            # and an id is never reused.
            item = cast("Items", instance.global_instances[item_id])
            item.save(
                is_equipped=is_equipped,
                in_inventory=in_inventory,
                player_name=player_name,
                force=force,
                keep=keep,
            )

    @classmethod
    def load(
        cls,
        instance_id: int | None = None,
        vnum: int | None = None,
        player_name: str | None = None,
        oldest_first: bool = False,
        fresh_id: bool = False,
        live_before: set[int] | None = None,
        copies: dict[int, int] | None = None,
    ) -> Items | None:
        """Load an item and its contents. ``oldest_first`` marks a pfile
        written before Task 2 (handler_pc.LIST_ORDER): its contents lists
        are reversed once into stock's newest-first order.

        ``fresh_id``: when ``instance_id`` is already live, read the file
        into a new object with a new instance id and return it; the live
        object is never touched. Stock has no ids: fread_obj (save.c 1375)
        makes a new object for every one a pfile holds, so two pfiles that
        hold the same id each get their own (wave-5 ruling "an object id
        held by two pfiles becomes two objects").

        ``live_before`` and ``copies`` are for the contents
        (load_inventory). ``live_before`` holds the ids that were live
        before this pfile began to load: another character's objects, or
        the world's. ``copies`` maps each of those ids this pfile has
        already loaded a copy of to the copy's id; a fresh load records
        its copy there as soon as the copy has its id, before its contents
        load. A content with an id in
        live_before and not yet in copies loads with a fresh id too. A
        content this pfile already loaded (a save cut short can list one
        object twice) keeps the old rule: the first holder keeps it.
        Without live_before, a fresh load takes every id live now as
        another holder's."""
        if not vnum and not instance_id:
            raise ValueError("You must provide either a vnum or an instance_id!")
        if vnum and instance_id:
            raise ValueError(
                "You must provide either a vnum or an instance_id, not BOTH!"
            )
        fresh = bool(fresh_id and instance_id and instance_id in instance.items)
        if fresh and live_before is None:
            live_before = set(instance.items)
        if live_before is not None and copies is None:
            copies = {}
        if instance_id and instance_id in instance.items and not fresh:
            logger.warning("Instance %d of item already loaded!", instance_id)
            return

        if player_name:
            # See the save() method above: route through handler_pc.pfile_dir
            # (defense in depth), local import to avoid a circular import.
            from rom24 import handler_pc

            pathname = handler_pc.pfile_dir(player_name)
            number = instance_id
        elif instance_id:
            pathname = settings.INSTANCE_DIR
            number = instance_id
        else:
            pathname = settings.AREA_DIR
            number = vnum

        target_file = f"{number}-item.json"
        filename = None
        if player_name:
            # inventory/ is the folder the current model writes. An
            # equipment/ copy is a leftover of the old drop/put/sell of a
            # worn item and must never shadow it, whatever order os.walk
            # visits the folders in.
            for folder in ("inventory", "equipment"):
                candidate = os.path.join(pathname, folder, target_file)
                if os.path.isfile(candidate):
                    filename = candidate
                    break
        if not filename:
            for a_path, a_directory, i_files in os.walk(pathname):
                if target_file in i_files:
                    filename = os.path.join(a_path, target_file)
                    break
        if not filename:
            raise ValueError("Cannot find %s" % target_file)

        saved: list[set[str]] = []

        def object_hook(data: dict[str, Any]) -> object:
            # The keys the object's own file holds (an Items dict is
            # decoded last, after the values inside it).
            if _ITEM_KEY in data:
                saved.append(set(data[_ITEM_KEY]))
            return instance.from_json(data)

        # The fresh copy is made in the file's own branch, so each branch
        # sets obj (wave 7 Task 10: it was a second `if fresh:` after the
        # with, which ty cannot match with this one).
        with open(filename) as fp:
            if fresh:
                raw = json.load(fp)
                # Decoding builds the object with Items(**fields), which
                # registers it under the id it holds: the saved id would put
                # this copy in place of the live object. Give the file's
                # object its new id before it is decoded (Pc.load does the
                # same with a raw pfile).
                fields = raw.get(_ITEM_KEY) if isinstance(raw, dict) else None
                if not isinstance(fields, dict):
                    raise TypeError("Could not load instance %r!" % number)
                ticket = instance.Instancer()
                ticket.instancer()
                fields["instance_id"] = ticket.instance_id
                # The copy is not in the live object's holder; the caller
                # gives it its own.
                fields["_environment"] = None
                # Record the copy before its contents load. A content that
                # names this id again (two files that list each other, left by
                # a save cut short) is then a repeat inside this pfile, and the
                # first holder keeps it; copying it again would recurse
                # without end. A fresh load has copies (set above, as it has
                # live_before), and instancer() gave the ticket an id.
                cast("dict[int, int]", copies)[instance_id] = cast(int, ticket.instance_id)
                obj = json.loads(json.dumps(raw), object_hook=object_hook)
            else:
                obj = json.load(fp, object_hook=object_hook)
        if not isinstance(obj, Items):
            raise TypeError("Could not load instance %r!" % number)
        if player_name:
            obj._read_from_pfile(saved[-1])
        if obj.inventory:
            if oldest_first:
                obj.inventory.reverse()
            obj.load_inventory(
                player_name, oldest_first, live_before=live_before, copies=copies
            )
        if obj.environment:
            if (
                obj.environment.is_room
                and obj.instance_id not in obj.environment.inventory
            ):
                obj.environment.put(obj)
        return obj

    def _read_from_pfile(self, saved_keys: set[str] | None = None) -> None:
        """Stock save.c fread_obj (1344-1664) for an object in a pfile.

        A vnum with no index is bugged and the object freed (1369-1372,
        1495-1500): raise ValueError, which drops its id. Otherwise the
        object starts as create_object(index, -1) (1375) and the saved
        keys (`saved_keys`, the keys of the object's file) overlay it.
        fwrite_obj writes Name, ShD, Desc, ExtF, WeaF, Ityp, Wt, Lev and
        Val only when they differ from the index (433-467; see
        _drop_index_fields), so each one the file lacks comes from the
        index as it is now. A file written before that holds every field,
        and keeps them all. Owner and material are never written
        (create_object leaves no owner and copies the index material), and
        Cond is written only when it differs from the index (449-450), so
        a condition equal to the index's reads back as create_object's 0.
        Affc and ExDe put each one at the head of the list (1432-1455,
        1480-1491), so both lists come back reversed."""
        template = instance.item_templates.get(self.vnum)
        if template is None:
            logger.error("BUG: Fread_obj: bad vnum %d.", self.vnum)
            logger.error("BUG: Fread_obj: incomplete object.")
            self.instance_destructor()
            raise ValueError("Fread_obj: bad vnum %d." % self.vnum)
        ed_own_only = self.__dict__.pop("ed_own_only", False)
        extra_bits = self.__dict__.pop("extra_flags", None)
        wear_bits = self.__dict__.pop("wear_flags", None)
        if saved_keys is not None:
            fresh = object_creator.index_fields(template)
            for key in _INDEX_FIELDS:
                if key not in saved_keys:
                    if key == "value":
                        self._value = list(fresh["value"])
                    else:
                        setattr(self, key, fresh[key])
            if "flags" not in saved_keys:
                self.flags = _index_flags(
                    template,
                    self.item_type,
                    extra_bits,
                    wear_bits,
                    self._value if "value" in saved_keys else None,
                )
        self.owner = ""
        self.material = template.material
        if self.condition == template.condition:
            self.condition = 0
        # create_object copies each index APPLY_SPELL_AFFECT affect (db.c
        # 1957-1959; each at the head, so in reverse), with the index's
        # type -1, which fwrite_obj never writes (save.c 507-508). The
        # saved affects then go in front of them, reversed.
        own = [
            paf
            for paf in self.affected
            if not (paf.type == -1 and paf.location == merc.APPLY_SPELL_AFFECT)
        ]
        copies = []
        for paf in template.affected:
            if paf.location == merc.APPLY_SPELL_AFFECT:
                paf_new = handler_game.AFFECT_DATA()
                paf_new.__dict__ = paf.__dict__.copy()
                copies.insert(0, paf_new)
        self.affected = own[::-1] + copies
        # The port keeps a copy of the index's extra descriptions as the
        # tail of the object's list (stock reads pIndexData's live, and
        # writes only the object's own): the own head comes back reversed,
        # and the tail is a fresh copy of the index's list as it is now.
        # A file marked "ed_own_only" holds just the own head
        # (_drop_index_fields). An older file holds the copy it was made
        # with too; it is replaced when split_index_tail finds it (the
        # keywords match the index's, and, when own entries come first,
        # the text too), or when there is nothing it could be. Otherwise
        # the copy cannot be told from own entries: keep them all, in the
        # file's order, and add no copy, which could double one
        # (index_copy_unknown). Reversing them, as fread_obj does own entries,
        # could move an own entry whose keyword is the index's to the end,
        # where the next save would take it for the copy and drop its text.
        # Kept in order, the save sees this same list, writes it whole and
        # unmarked, and the next load decides the same way.
        fresh = copy.deepcopy(template.extra_descr)
        if ed_own_only:
            self.extra_descr = list(self.extra_descr)[::-1] + fresh
        else:
            own, tail = split_index_tail(self.extra_descr, template.extra_descr)
            if not index_copy_unknown(own, tail, template.extra_descr):
                self.extra_descr = own[::-1] + fresh
            else:
                logger.warning(
                    "Fread_obj: object %d (vnum %d) has extra descriptions %s that do "
                    "not end in a copy of its index's %s (the keywords differ, or own "
                    "entries come first and the copy's text differs); keeping them and "
                    "adding no index copy.",
                    self.instance_id,
                    self.vnum,
                    [ed.keyword for ed in own],
                    [ed.keyword for ed in template.extra_descr],
                )
                self.extra_descr = own

    def load_inventory(
        self,
        player_name: str | None = None,
        oldest_first: bool = False,
        live_before: set[int] | None = None,
        copies: dict[int, int] | None = None,
    ) -> None:
        """Load what this container holds. ``live_before`` and ``copies``
        are Items.load's: a content another holder had before this pfile
        began to load loads as a copy with a fresh id (stock fread_obj,
        save.c 1375 and 1530, makes a new object for each one a pfile
        holds), and the container lists the copy in its place."""
        if copies is None:
            copies = {}
        for number in self.inventory[:]:
            fresh = bool(
                player_name
                and live_before is not None
                and number in live_before
                and number not in copies
                and number in instance.items
            )
            if (
                not fresh
                and player_name
                and (number in instance.items or number in copies)
            ):
                # A pfile save cut short before player.json (Pc.save) can
                # list an object in two holders. It stays with the first
                # one that loaded it (a copy, when it is another's too).
                logger.warning(
                    "Items.load_inventory: item %d in container %d is already loaded; dropping it here.",
                    number,
                    self.instance_id,
                )
                self.inventory.remove(number)
                continue
            holder = holder_name(instance.items[number]) if fresh else None
            try:
                if self.instance_id:
                    obj = Items.load(
                        instance_id=number,
                        player_name=player_name,
                        oldest_first=oldest_first,
                        fresh_id=fresh,
                        live_before=live_before,
                        copies=copies,
                    )
                else:
                    obj = Items.load(
                        vnum=number, player_name=player_name, oldest_first=oldest_first
                    )
            except ValueError as exc:
                # A nested item's save file is gone, or its vnum has no
                # index (stock fread_obj frees it). Letting this raise
                # (Task 7's original fix) propagated out of Items.load and
                # made the caller drop the whole container, blaming the
                # container's id instead of the real stale one. Drop just
                # this id from the container so it - and the rest of its
                # contents - still loads.
                logger.warning(
                    "Items.load_inventory: item %d in container %d did not load (%s); dropping it.",
                    number,
                    self.instance_id,
                    exc,
                )
                self.inventory.remove(number)
                continue
            if not isinstance(obj, Items):
                raise TypeError("Could not load instance %r!" % number)
            if fresh:
                # Items.load recorded the copy in copies.
                # Items.load gave the copy its new id (fresh_id).
                self.inventory[self.inventory.index(number)] = cast(int, obj.instance_id)
                logger.info(
                    "Items.load_inventory: %s's item %d in container %d is also %s's; loaded as %d.",
                    player_name,
                    number,
                    self.instance_id,
                    holder,
                    obj.instance_id,
                )
            if player_name:
                obj._environment = self.instance_id


def holder_name(item: Items) -> str:
    """Who holds a live object, for a log line: the character that carries
    it (or carries its container), else the room it lies in."""
    living = item.in_living
    if living is not None:
        return living.name
    room = item.in_room
    if room is not None:
        return "room %d" % room.vnum
    return "no one"


def get_item(ch: Living, item: Items, this_container: Items | None) -> None:
    # variables for AUTOSPLIT
    if not item.flags.take:
        ch.send("You can't take that.\n")
        return
    if ch.carry_number + item.get_number() > ch.can_carry_n():
        handler_game.act(
            "$d: you can't carry that many items.", ch, None, item.name, merc.TO_CHAR
        )
        return
    # Stock act_obj.c get_obj 109-115: `(!obj->in_obj ||
    # obj->in_obj->carried_by != ch) && get_carry_weight(ch) +
    # get_obj_weight(obj) > can_carry_w(ch)`, before can_loot. An object on
    # the floor has no in_obj, so its weight counts; only an object in a
    # container the character carries (directly) is already carried.
    in_obj = item.in_item
    if (in_obj is None or in_obj._environment != ch.instance_id) and (
        state_checks.get_carry_weight(ch) + item.get_weight() > ch.can_carry_w()
    ):
        handler_game.act(
            "$d: you can't carry that much weight.",
            ch,
            None,
            item.name,
            merc.TO_CHAR,
        )
        return
    if not ch.can_loot(item):
        handler_game.act(
            "Corpse looting is not permitted.", ch, None, None, merc.TO_CHAR
        )
        return

    # Make sure nobody is using the item before we allow someone to get it.
    if item.in_room:
        for gch_id in item.in_room.people[:]:
            gch = instance.characters[gch_id]
            if gch.on == item.instance_id:
                handler_game.act(
                    "$N appears to be using $p.", ch, item, gch, merc.TO_CHAR
                )
                return
    # Get things from a container.
    if this_container:
        if this_container.vnum == merc.OBJ_VNUM_PIT and ch.trust < item.level:
            ch.send("You are not powerful enough to use it.\n")
            return
        # Stock act_obj.c get_obj 144-150: the pit (which cannot be taken)
        # gave the object its timer unless it already had one (HAD_TIMER).
        elif (
            this_container.vnum == merc.OBJ_VNUM_PIT
            and not this_container.flags.take
            and not item.flags.had_timer
        ):
            item.timer = 0
        handler_game.act("You get $p from $P.", ch, item, this_container, merc.TO_CHAR)
        handler_game.act("$n gets $p from $P.", ch, item, this_container, merc.TO_ROOM)
        item.flags.had_timer = False
        this_container.get(item)
    # Get a normal thing.
    else:
        handler_game.act("You get $p.", ch, item, this_container, merc.TO_CHAR)
        handler_game.act("$n gets $p.", ch, item, this_container, merc.TO_ROOM)
        # Room: each caller with no container read ch.in_room first, which
        # raises AttributeError for None (do_get's lookup in ch.in_room.items;
        # disarm's victim.in_room.put), and nothing here moves ch.
        cast("Room", ch.in_room).get(item)

    if item.item_type == merc.ITEM_MONEY:
        # Money's value[0] and value[1] are its silver and gold (numbers).
        ch.silver += cast(int, item.value[0])
        ch.gold += cast(int, item.value[1])
        if ch.act.is_set(merc.PLR_AUTOSPLIT):
            # AUTOSPLIT code
            members = len(
                [
                    gch
                    for gch in ch.in_room.people[:]  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError, as before: stock get_obj (act_obj.c 167) walks the NULL in_room's people
                    if not instance.characters[gch].is_affected(merc.AFF_CHARM)
                    and instance.characters[gch].is_same_group(ch)
                ]
            )
            if members > 1 and (cast(int, item.value[0]) > 1 or item.value[1]):
                ch.do_split("%d %d" % (item.value[0], item.value[1]))
        ch.get(item)
        item.extract()
    else:
        ch.put(item)
    return


# trust levels for load and clone
def item_check(ch: Living, obj: Items) -> bool:
    # Stock act_wiz.c obj_check (2281-2291): GOD, IMMORTAL, DEMI, ANGEL and
    # AVATAR are merc.h MAX_LEVEL - 4 .. MAX_LEVEL - 8 (L4 .. L8).
    if (
        state_checks.IS_TRUSTED(ch, merc.L4)
        or (state_checks.IS_TRUSTED(ch, merc.L5) and obj.level <= 20 and obj.cost <= 1000)
        or (state_checks.IS_TRUSTED(ch, merc.L6) and obj.level <= 10 and obj.cost <= 500)
        or (state_checks.IS_TRUSTED(ch, merc.L7) and obj.level <= 5 and obj.cost <= 250)
        or (state_checks.IS_TRUSTED(ch, merc.L8) and obj.level == 0 and obj.cost <= 100)
    ):
        return True
    else:
        return False


# --- Stock numbers for the port's named item data ---------------------------
# Stock keeps an object's extra_flags and wear_flags, and a weapon's flags
# (value[4]), as bit vectors, and every value[] as a number. The port keeps
# the flags as names in item.flags, and some values as names: a weapon's
# class (value[0]), the spells of a scroll, potion or pill (value[1..4]) and
# of a wand or staff (value[3]), and the liquid of a drink container or
# fountain (value[2]). act_wiz.c do_ostat prints stock's numbers and do_oset
# takes them; these helpers convert both ways.

_EXTRA_FLAG_NAMES = (
    ("glow", merc.ITEM_GLOW),
    ("hum", merc.ITEM_HUM),
    ("dark", merc.ITEM_DARK),
    ("lock", merc.ITEM_LOCK),
    ("evil", merc.ITEM_EVIL),
    ("invis", merc.ITEM_INVIS),
    ("magic", merc.ITEM_MAGIC),
    ("no_drop", merc.ITEM_NODROP),
    ("bless", merc.ITEM_BLESS),
    ("anti_good", merc.ITEM_ANTI_GOOD),
    ("anti_evil", merc.ITEM_ANTI_EVIL),
    ("anti_neutral", merc.ITEM_ANTI_NEUTRAL),
    ("no_remove", merc.ITEM_NOREMOVE),
    ("inventory", merc.ITEM_INVENTORY),
    ("no_purge", merc.ITEM_NOPURGE),
    ("rot_death", merc.ITEM_ROT_DEATH),
    ("vis_death", merc.ITEM_VIS_DEATH),
    ("non_metal", merc.ITEM_NONMETAL),
    ("no_locate", merc.ITEM_NOLOCATE),
    ("melt_drop", merc.ITEM_MELT_DROP),
    ("had_timer", merc.ITEM_HAD_TIMER),
    ("sell_extract", merc.ITEM_SELL_EXTRACT),
    ("burn_proof", merc.ITEM_BURN_PROOF),
    ("no_uncurse", merc.ITEM_NOUNCURSE),
)
# Each stock wear bit and the port slots it opens (game_utils
# item_flags_from_bits). ITEM_TAKE is the "take" attribute and ITEM_NO_SAC
# the "no_sac" restriction. The port's "light" slot comes from the item
# type (stock wears a light in WEAR_LIGHT by type), not from a wear bit.
_WEAR_FLAG_SLOTS = (
    (merc.ITEM_WEAR_FINGER, ("left_finger", "right_finger")),
    (merc.ITEM_WEAR_NECK, ("neck", "collar")),
    (merc.ITEM_WEAR_BODY, ("body",)),
    (merc.ITEM_WEAR_HEAD, ("head",)),
    (merc.ITEM_WEAR_LEGS, ("legs",)),
    (merc.ITEM_WEAR_FEET, ("feet",)),
    (merc.ITEM_WEAR_HANDS, ("hands",)),
    (merc.ITEM_WEAR_ARMS, ("arms",)),
    (merc.ITEM_WEAR_SHIELD, ("off_hand",)),
    (merc.ITEM_WEAR_ABOUT, ("about_body",)),
    (merc.ITEM_WEAR_WAIST, ("waist",)),
    (merc.ITEM_WEAR_WRIST, ("left_wrist", "right_wrist")),
    (merc.ITEM_WIELD, ("main_hand",)),
    (merc.ITEM_HOLD, ("held",)),
    (merc.ITEM_WEAR_FLOAT, ("float",)),
)
_WEAPON_FLAG_NAMES = (
    ("flaming", merc.WEAPON_FLAMING),
    ("frost", merc.WEAPON_FROST),
    ("vampiric", merc.WEAPON_VAMPIRIC),
    ("sharp", merc.WEAPON_SHARP),
    ("vorpal", merc.WEAPON_VORPAL),
    ("two_handed", merc.WEAPON_TWO_HANDS),
    ("shocking", merc.WEAPON_SHOCKING),
    ("poison", merc.WEAPON_POISON),
)
# merc.h WEAPON_*. The areas name the spear class "staff" (const.c
# weapon_table: "staff" is WEAPON_SPEAR), so both names read as 3.
_WEAPON_CLASSES = {
    "exotic": merc.WEAPON_EXOTIC,
    "sword": merc.WEAPON_SWORD,
    "dagger": merc.WEAPON_DAGGER,
    "staff": merc.WEAPON_SPEAR,
    "spear": merc.WEAPON_SPEAR,
    "mace": merc.WEAPON_MACE,
    "axe": merc.WEAPON_AXE,
    "flail": merc.WEAPON_FLAIL,
    "whip": merc.WEAPON_WHIP,
    "polearm": merc.WEAPON_POLEARM,
}
_WEAPON_CLASS_NAMES = {
    merc.WEAPON_EXOTIC: "exotic",
    merc.WEAPON_SWORD: "sword",
    merc.WEAPON_DAGGER: "dagger",
    merc.WEAPON_SPEAR: "staff",
    merc.WEAPON_MACE: "mace",
    merc.WEAPON_AXE: "axe",
    merc.WEAPON_FLAIL: "flail",
    merc.WEAPON_WHIP: "whip",
    merc.WEAPON_POLEARM: "polearm",
}
_SPELL_VALUES = {
    merc.ITEM_SCROLL: (1, 2, 3, 4),
    merc.ITEM_POTION: (1, 2, 3, 4),
    merc.ITEM_PILL: (1, 2, 3, 4),
    merc.ITEM_WAND: (3,),
    merc.ITEM_STAFF: (3,),
}
_LIQUID_TYPES = (merc.ITEM_DRINK_CON, merc.ITEM_FOUNTAIN)


def _flag_sets() -> types.SimpleNamespace:
    return types.SimpleNamespace(
        attributes=set(), restrictions=set(), weapon=set(), slots=set()
    )


def stock_extra_flags(item: Items) -> int:
    """Stock obj->extra_flags for the port's named flags."""
    names = item.item_attributes | item.item_restrictions
    bits = 0
    for name, bit in _EXTRA_FLAG_NAMES:
        if name in names:
            bits |= bit
    return bits


def stock_wear_flags(item: Items) -> int:
    """Stock obj->wear_flags for the port's take, no_sac and slot names."""
    bits = 0
    if "take" in item.item_attributes:
        bits |= merc.ITEM_TAKE
    if "no_sac" in item.item_restrictions:
        bits |= merc.ITEM_NO_SAC
    for bit, slots in _WEAR_FLAG_SLOTS:
        if any(slot in item.equips_to for slot in slots):
            bits |= bit
    return bits


def stock_weapon_flags(item: Items) -> int:
    """Stock weapon flags (value[4]) for the port's named weapon flags."""
    bits = 0
    for name, bit in _WEAPON_FLAG_NAMES:
        if name in item.weapon_attributes:
            bits |= bit
    return bits


def set_stock_extra_flags(item: _Flagged, bits: int) -> None:
    """Stock `obj->extra_flags = bits`: the extra flag names become exactly
    those of `bits`. Wear flags ("take", "no_sac") are left alone."""
    names = {name for name, _ in _EXTRA_FLAG_NAMES}
    item.flags._item_attributes -= names
    item.flags._item_restrictions -= names
    out = _flag_sets()
    game_utils.item_flags_from_bits(bits, out, "extra flags")
    item.flags._item_attributes |= out.attributes
    item.flags._item_restrictions |= out.restrictions


def set_stock_wear_flags(item: _Flagged, bits: int) -> None:
    """Stock `obj->wear_flags = bits`: take, no_sac and the wear slots
    become exactly those of `bits`. Extra flags are left alone."""
    item.flags._item_attributes.discard("take")
    item.flags._item_restrictions.discard("no_sac")
    keep = item.flags._equips_to & {"light"}
    item.flags._equips_to.clear()
    item.flags._equips_to |= keep
    out = _flag_sets()
    game_utils.item_flags_from_bits(bits, out, "wear flags")
    item.flags._item_attributes |= out.attributes
    item.flags._item_restrictions |= out.restrictions
    item.flags._equips_to |= out.slots


def _apply_weapon_flags(flags: item_flags.ItemFlags, bits: object) -> None:
    """The weapon flag names of an ItemFlags become exactly those of stock's
    weapon bits (value[4]). Anything but a number names no flag."""
    flags._weapon_attributes.clear()
    if isinstance(bits, int):
        out = _flag_sets()
        game_utils.item_flags_from_bits(bits, out, "weapon flags")
        flags._weapon_attributes |= out.weapon


def set_stock_weapon_flags(item: Items, bits: int) -> None:
    """Stock `obj->value[4] = bits` on a weapon. The port reads a weapon's
    flags from item.flags, and a weapon's value[4] is a view of them
    (ItemValue), so this sets both."""
    item.value[4] = bits


def stock_value(item: Items, index: int) -> int:
    """Stock obj->value[index] as a number. A spell is its sn (its index in
    skill_table, -1 for none), a liquid its liq_table index, and a weapon's
    class its merc.h WEAPON_* number."""
    value = item.value[index]
    if item.item_type == merc.ITEM_WEAPON and index == 0:
        if isinstance(value, int):
            return value
        # const.c weapon_type: an unknown name is WEAPON_EXOTIC.
        return _WEAPON_CLASSES.get(value, merc.WEAPON_EXOTIC)
    if item.item_type == merc.ITEM_WEAPON and index == 4:
        return stock_weapon_flags(item)
    if index in _SPELL_VALUES.get(item.item_type, ()) and isinstance(value, str):
        from rom24 import const

        names = list(const.skill_table)
        return names.index(value) if value in const.skill_table else -1
    if index == 2 and item.item_type in _LIQUID_TYPES and isinstance(value, str):
        from rom24 import const

        names = list(const.liq_table)
        return names.index(value) if value in const.liq_table else 0
    return value if isinstance(value, int) else 0


def set_stock_value(item: Items, index: int, value: int) -> None:
    """Stock `obj->value[index] = value`, stored in the port's form. A
    number with no name in the port's tables is stored as stock's own
    fallback: a weapon class becomes "exotic" (stock get_weapon_sn treats
    an unknown class as exotic), a spell becomes "" (stock obj_cast_spell
    ignores a bad sn), and a liquid becomes water (stock do_drink resets a
    bad liquid to 0)."""
    if item.item_type == merc.ITEM_WEAPON and index == 0:
        item.value[0] = _WEAPON_CLASS_NAMES.get(value, "exotic")
        return
    if item.item_type == merc.ITEM_WEAPON and index == 4:
        set_stock_weapon_flags(item, value)
        return
    if index in _SPELL_VALUES.get(item.item_type, ()):
        from rom24 import const

        names = list(const.skill_table)
        item.value[index] = names[value] if 0 <= value < len(names) else ""
        return
    if index == 2 and item.item_type in _LIQUID_TYPES:
        from rom24 import const

        names = list(const.liq_table)
        item.value[index] = names[value] if 0 <= value < len(names) else names[0]
        return
    item.value[index] = value


def format_item_to_char(item: Items, ch: Living, fShort: bool) -> str:
    if type(item) == int:
        item = instance.items[item]
    buf: str = ""
    if (fShort and not item.short_descr) or not item.description:
        return buf

    if item.flags.invis:
        buf += "(Invis) "
    # Stock act_info.c format_obj_to_char 98-103: IS_OBJ_STAT(obj, ITEM_EVIL
    # / ITEM_BLESS / ITEM_MAGIC). The extra flags live on item.flags; there
    # is no item.evil, so these lines raised AttributeError.
    if ch.is_affected(merc.AFF_DETECT_EVIL) and item.flags.evil:
        buf += "(Red Aura) "
    if ch.is_affected(merc.AFF_DETECT_GOOD) and item.flags.bless:
        buf += "(Blue Aura) "
    if ch.is_affected(merc.AFF_DETECT_MAGIC) and item.flags.magic:
        buf += "(Magical) "
    if item.flags.glow:
        buf += "(Glowing) "
    if item.flags.hum:
        buf += "(Humming) "

    # Stock act_info.c format_obj_to_char 109-116 copies the description as
    # it is; `string` can set it, so it goes in as typed.
    if fShort:
        if item.short_descr:
            buf += terminal.as_typed(item.short_descr)
    else:
        if item.description:
            buf += terminal.as_typed(item.description)
    # PLR_OMNI is ACT_GAIN's bit: a player's only.
    if not ch.is_npc() and ch.act.is_set(merc.PLR_OMNI):
        buf += "(%d)" % item.instance_id
    return buf


# Count occurrences of an obj in a list.
def count_obj_list(itemInstance: Items, contents: Iterable[int]) -> int:
    # Stock handler.c count_obj_list 1704-1717: `obj->pIndexData ==
    # pObjIndex`, the index (vnum), not the name.
    count = 0
    for item_id in contents:
        if item_id:
            if instance.items[item_id].vnum == itemInstance.vnum:
                count += 1
    return count


# for clone, to insure that cloning goes many levels deep
def recursive_clone(ch: Living, item: Items, clone: Items) -> None:
    for c_item_id in item.inventory[:]:
        c_item = instance.items[c_item_id]
        if item_check(ch, c_item):
            t_obj = object_creator.create_item(instance.item_templates[c_item.vnum], 0)
            object_creator.clone_item(c_item, t_obj)
            clone.put(t_obj)
            recursive_clone(ch, c_item, t_obj)
