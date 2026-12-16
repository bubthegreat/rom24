"""All item handlers we could ever need."""

from __future__ import annotations

import copy
import logging
import os
from typing import TYPE_CHECKING, Any, cast, override

from rom24 import (
    environment,
    equipment,
    game_utils,
    handler_game,
    hooks,
    instance,
    inventory,
    merc,
    object_creator,
    physical,
    player_files,
    prog_triggers,
    sections,
    state_checks,
    type_bypass,
)
from rom24.flags import AffectFlag, ExtraFlag, PlrFlag, WeaponFlag, WearFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from collections.abc import Callable, Iterable

    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.world_classes import ExtraDescrData

logger = logging.getLogger(__name__)


def saved_affect(paf: handler_game.AFFECT_DATA) -> bool:
    """Stock save.c writes an affect only when `0 <= paf->type < MAX_SKILL`
    (fwrite_char 311, fwrite_pet 389, fwrite_obj 507). The port's affect
    type is a skill name; an int type is 0 (sn 0, "reserved", which stock
    writes) or -1 (an index affect, which it skips). A name that no skill has
    is written too: its pack may be off."""
    return paf.type >= 0 if isinstance(paf.type, int) else bool(paf.type)


# The fields stock save.c fwrite_obj (433-467: Name, ShD, Desc, ExtF, WeaF,
# Ityp, Wt, Lev and Val) writes only when they differ from the index's. A
# weapon's flags are its value[4], so they go with Val.
_INDEX_FIELDS = (
    "name", "short_descr", "description", "extra_flags", "wear_flags", "item_type", "weight", "level", "value",
)


def affect_rows(affects: Iterable[handler_game.AFFECT_DATA]) -> list[dict[str, object]]:
    """Affects as player_files.AffectFile holds them: those stock writes."""
    return [
        {
            "type": paf.type,
            "where": paf.where,
            "level": paf.level,
            "duration": paf.duration,
            "location": paf.location,
            "modifier": paf.modifier,
            "bitvector": int(paf.bitvector),
            "packs": sections.write(paf.packs),
        }
        for paf in affects
        if saved_affect(paf)
    ]


def affects_from(rows: Iterable[player_files.AffectFile]) -> list[handler_game.AFFECT_DATA]:
    """Make affect objects from the saved rows, reading each row's pack sections."""
    return [
        handler_game.AFFECT_DATA(**{**dict(row), "packs": sections.read("affect", row.packs)}) for row in rows
    ]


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
    """An object, either a template or a live copy: its text, type, cost, level, values, flags and affects."""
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
    # spell, a liquid). A weapon's value[4] is its flags (weapon_flags).
    value: list[int | str]
    extra_flags: ExtraFlag
    wear_flags: WearFlag
    packs: dict[str, Any]  # each pack's section (rom24.sections)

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
        self.value = [0] * 5
        self.extra_flags = ExtraFlag(0)
        self.wear_flags = WearFlag(0)
        self.packs = sections.read("object", {})
        if kwargs:
            [setattr(self, k, copy.deepcopy(v)) for k, v in kwargs.items()]
        if template:
            [setattr(self, k, copy.deepcopy(v)) for k, v in template.__dict__.items()]
            # The object's own only. The index's are read from the index, as
            # stock does (obj->pIndexData->extra_descr).
            self.extra_descr = []
            self.instancer()
        if self.instance_id:
            self.instance_setup()
            Items.instance_count += 1
        else:
            Items.template_count += 1

    def __del__(self) -> None:
        try:
            logger.trace("Freeing %s" % str(self))  # ty: ignore[missing-attribute] logging.Logger has no trace, so this raises and the except returns: the body never runs (wave-7 backlog, "Every __del__ stops at its first line")
            if self.instance_id:
                Items.instance_count -= 1
                if instance.items.get(self.instance_id, None):
                    self.instance_destructor()
            else:
                Items.template_count -= 1
        except Exception:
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
    def weapon_flags(self) -> WeaponFlag:
        """Stock keeps a weapon's flags in value[4] (merc.h IS_WEAPON_STAT).
        Any other object has none."""
        bits = self.value[4] if self.item_type == merc.ITEM_WEAPON else 0
        return WeaponFlag(bits if isinstance(bits, int) else 0)

    @weapon_flags.setter
    def weapon_flags(self, bits: int) -> None:
        if self.item_type == merc.ITEM_WEAPON:
            # value[4] can be any number (`set obj`), and ostat prints it: a
            # negative one stays negative.
            self.value[4] = int(bits) - (1 << 64) * (int(bits) >> 63)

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

    def _contents_counted_to(self, container: Items) -> bool:
        """Whether what this object holds counts for the carrier of
        ``container``, the outermost container it sits in: get_number asks
        contents_counted of each container from there down to this one, and
        stops at the first that says no. Stock: every one says yes."""
        inner: Items = self
        while True:
            if not hooks.contents_counted(inner):
                return False
            if inner is container:
                return True
            inner = cast("Items", inner.environment)  # below the outermost, each container sits in an object

    @override
    def get(self, instance_object: Items) -> Items:
        if instance_object.is_item and instance_object.instance_id in self.inventory:
            self.inventory.remove(instance_object.instance_id)
            # Stock handler.c obj_from_obj 1853-1861: the carrier of the
            # outermost container loses get_obj_number(obj) and
            # get_obj_weight(obj) * WEIGHT_MULT(that container) / 100.
            carrier, container = self._carrier_and_container()
            if carrier is not None:
                # A carrier comes with its container (_carrier_and_container).
                if self._contents_counted_to(cast("Items", container)):
                    carrier.carry_number -= instance_object.get_number()
                carrier.carry_weight -= game_utils.c_div(
                    instance_object.get_weight() * hooks.contents_weight_percent(cast("Items", container)), 100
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
                # A carrier comes with its container (_carrier_and_container).
                if self._contents_counted_to(cast("Items", container)):
                    carrier.carry_number += instance_object.get_number()
                carrier.carry_weight += game_utils.c_div(
                    instance_object.get_weight() * hooks.contents_weight_percent(cast("Items", container)), 100
                )
            return instance_object
        else:
            raise KeyError(
                "Item to be added to Item, already in inventory or wrong type "
                "%d, %r" % (instance_object.instance_id, type(instance_object))
            )

    def instance_setup(self) -> None:
        """Record this object in the instance tables, by id and by vnum. Only __init__ calls it."""
        # Only __init__ calls this, and only once the object has an id.
        instance.items[cast(int, self.instance_id)] = self
        instance.global_instances[cast(int, self.instance_id)] = self
        if self.vnum not in instance.instances_by_item.keys():
            instance.instances_by_item[self.vnum] = [cast(int, self.instance_id)]
        else:
            instance.instances_by_item[self.vnum] += [cast(int, self.instance_id)]

    def instance_destructor(self) -> None:
        """Take this object out of the instance tables, by id and by vnum."""
        instance.instances_by_item[self.vnum].remove(self.instance_id)  # ty: ignore[invalid-argument-type] a registered object has an id; an unregistered one raises ValueError here, as before
        del instance.items[self.instance_id]  # ty: ignore[invalid-argument-type] a registered object has an id; an unregistered one raises ValueError above, as before
        del instance.global_instances[self.instance_id]  # ty: ignore[invalid-argument-type] a registered object has an id; an unregistered one raises ValueError above, as before
        # Remove an object.

    def apply_ac(self, ac_position: int) -> int:
        """The armor class this armor gives at one position, times the slot's count (hooks.armor_times).
        0 for anything that is not armor or is not worn.
        """
        if self.item_type != merc.ITEM_ARMOR:
            return 0
        # An armor's value[0..3] are its AC numbers: only a weapon's class, a
        # spell or a liquid is a name (_WEAPON_CLASSES, _SPELL_VALUES,
        # _LIQUID_TYPES).
        slot = self.equipped_to
        return hooks.armor_times(slot) * cast(int, self.value[ac_position]) if slot else 0

    # enchanted stuff for eq */
    def affect_enchant(self) -> None:
        """Stock handler.c affect_enchant: on the first call, copy the template's affects onto this object (newest
        first)
        so that it holds its own list.
        """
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

    # give an affect to an object */

    def affect_add(self, paf: handler_game.AFFECT_DATA) -> None:
        """Stock handler.c affect_to_obj: add a copy of the affect at the head of the list
        and set its bit in the object's extra flags or weapon flags.
        """
        paf_new = handler_game.AFFECT_DATA()
        paf_new.where = paf.where
        paf_new.type = paf.type
        paf_new.level = paf.level
        paf_new.duration = paf.duration
        paf_new.location = paf.location
        paf_new.modifier = paf.modifier
        paf_new.bitvector = paf.bitvector
        paf_new.packs = copy.deepcopy(paf.packs)
        # Stock handler.c affect_to_obj 1126-1127: the new affect goes at
        # the head of obj->affected (newest first). The port appended.
        self.affected.insert(0, paf_new)
        # apply any affect vectors to the object's extra_flags
        if paf.bitvector:
            if paf.where == merc.TO_OBJECT:
                self.extra_flags |= paf.bitvector
            elif paf.where == merc.TO_WEAPON:
                self.weapon_flags |= paf.bitvector

    def affect_remove(self, paf: handler_game.AFFECT_DATA) -> None:
        """Stock handler.c affect_remove_obj: take an affect off the object and clear its bit.
        It first undoes the affect on the wearer. It logs a BUG line, and does nothing, when the affect is not there.
        """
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
                self.extra_flags &= ~paf.bitvector
            elif paf.where == merc.TO_WEAPON:
                self.weapon_flags &= ~paf.bitvector

        if paf not in self.affected:
            print("BUG: Affect_remove_object: cannot find paf.")
            return
        self.affected.remove(paf)
        hooks.object_affect_ended(self, paf)
        del paf
        if wearer is not None:
            wearer.affect_check(where, vector)
        return

    # Extract an obj from the world.
    def extract(self) -> None:
        """Stock handler.c extract_obj: take the object out of where it is (a wearer unequips it)
        and extract everything it holds.
        """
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
        """Stock handler.c count_users: how many characters in the room use this object (sit or lie on it)."""
        total = 0
        if self.in_room:
            for person_id in self.in_room.people[:]:
                person = instance.characters[person_id]
                if person.on == self.instance_id:
                    total += 1
        return total

        # Serialization

    def file(self, player_name: str, keep: Callable[[Items], bool]) -> tuple[str, player_files.ObjectFile]:
        """The path and the row of this object's file in a pfile (stock
        save.c fwrite_obj). `keep` (pfile_keeps for the saving character)
        picks the contents to write. PlayerFileError when a value is wrong."""
        path = _pfile_path(player_name, cast(int, self.instance_id))
        index = instance.item_templates.get(self.vnum)
        changed: dict[str, object] = {}
        if index is not None:
            fresh = object_creator.index_fields(index)
            changed = {key: getattr(self, key) for key in _INDEX_FIELDS if getattr(self, key) != fresh[key]}
        if "value" in changed:
            # Flags in it (a weapon's, a container's) are plain numbers.
            changed["value"] = [int(v) if isinstance(v, int) else v for v in self.value]
        packs = sections.write(self.packs)
        return path, player_files.make(
            player_files.ObjectFile,
            path,
            format=player_files.FORMAT,
            vnum=self.vnum,
            id=self.instance_id,
            contents=[i for i in self.inventory if i in instance.items and keep(instance.items[i])],
            # Cond (449-450) too, and fread_obj reads none as 0.
            condition=0 if index is not None and self.condition == index.condition else self.condition,
            cost=self.cost,
            timer=self.timer,
            enchanted=self.enchanted,
            affects=affect_rows(self.affected),
            extra_descr=[{"keyword": ed.keyword, "description": ed.description} for ed in self.extra_descr],
            packs=packs if index is None or packs != sections.write(index.packs) else None,
            **changed,
        )

    @classmethod
    def load(
        cls,
        instance_id: int,
        player_name: str,
        fresh_id: bool = False,
        live_before: set[int] | None = None,
        copies: dict[int, int] | None = None,
    ) -> Items | None:
        """Load an object of a pfile, and its contents.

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
        fresh = fresh_id and instance_id in instance.items
        if fresh and live_before is None:
            live_before = set(instance.items)
        if live_before is not None and copies is None:
            copies = {}
        if instance_id in instance.items and not fresh:
            logger.warning("Instance %d of item already loaded!", instance_id)
            return None
        path = _pfile_path(player_name, instance_id)
        if not os.path.isfile(path):
            raise ValueError("Cannot find %s" % os.path.basename(path))
        file = player_files.read(path, player_files.ObjectFile)
        # Stock fread_obj: a vnum with no index is bugged and the object
        # freed (1369-1372, 1495-1500).
        index = instance.item_templates.get(file.vnum)
        if index is None:
            logger.error("BUG: Fread_obj: bad vnum %d.", file.vnum)
            logger.error("BUG: Fread_obj: incomplete object.")
            raise ValueError("Fread_obj: bad vnum %d." % file.vnum)
        number = instance_id
        if fresh:
            ticket = instance.Instancer()
            ticket.instancer()
            number = cast(int, ticket.instance_id)
            # Record the copy before its contents load. A content that names
            # this id again (two files that list each other, left by a save
            # cut short) is then a repeat inside this pfile, and the first
            # holder keeps it; copying it again would recurse without end.
            cast("dict[int, int]", copies)[instance_id] = number
        obj = cls._from_file(file, index, number)
        obj.load_inventory(player_name, live_before=live_before, copies=copies)
        return obj

    @classmethod
    def _from_file(cls, file: player_files.ObjectFile, index: Items, number: int) -> Items:
        """Stock save.c fread_obj (1344-1664): the object starts as
        create_object(index, -1) (1375), and what the file holds overlays
        it. Affc and ExDe put each one at the head of the list (1432-1455,
        1480-1491), so both lists come back reversed."""
        fields: dict[str, Any] = dict(object_creator.index_fields(index))
        for key in _INDEX_FIELDS:
            if getattr(file, key) is not None:
                fields[key] = getattr(file, key)
        # create_object copies each index APPLY_SPELL_AFFECT affect (db.c
        # 1957-1959; each at the head, so in reverse), with the index's
        # type -1, which fwrite_obj never writes (save.c 507-508). The
        # saved affects then go in front of them, reversed.
        from rom24 import world_classes

        copied = [paf for paf in index.affected if paf.location == merc.APPLY_SPELL_AFFECT]
        return cls(
            instance_id=number,
            vnum=file.vnum,
            area=index.area,
            material=index.material,
            condition=file.condition,
            cost=file.cost,
            timer=file.timer,
            enchanted=file.enchanted,
            affected=affects_from(file.affects)[::-1] + copied[::-1],
            extra_descr=[
                world_classes.ExtraDescrData(keyword=ed.keyword, description=ed.description)
                for ed in reversed(file.extra_descr)
            ],
            inventory=list(file.contents),
            packs=sections.read("object", sections.write(index.packs) if file.packs is None else file.packs),
            **fields,
        )

    def load_inventory(
        self,
        player_name: str,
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
            live = number in instance.items
            fresh = live and live_before is not None and number in live_before and number not in copies
            if not fresh and (live or number in copies):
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
                obj = Items.load(number, player_name, fresh_id=fresh, live_before=live_before, copies=copies)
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
            obj._environment = self.instance_id


def files_of(player_name: str, numbers: Iterable[int]) -> dict[int, player_files.ObjectFile]:
    """The file of each object, and of what it holds. A wrong one raises
    (player_files.PlayerFileError): a load would drop that object, and the
    next save would delete its file. One that is gone is a load's matter."""
    todo, found = list(numbers), dict[int, player_files.ObjectFile]()
    while todo:
        number = todo.pop()
        path = _pfile_path(player_name, number)
        if number not in found and os.path.isfile(path):
            found[number] = player_files.read(path, player_files.ObjectFile)
            todo += found[number].contents
    return found


def _pfile_path(player_name: str, number: int) -> str:
    # Imported here: handler_pc imports this module at module level.
    from rom24 import handler_pc

    return os.path.join(handler_pc.pfile_dir(player_name), "inventory", "%d-item.json" % number)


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
    """Stock act_obj.c get_obj: a character takes an object, from the floor or from a container.
    It refuses on the take flag, too many items, too much weight, looting rules, a pack's refusal and an object in use.
    Money is added to the purse (and split for autosplit) and the object is extracted.
    """
    # variables for AUTOSPLIT
    if not item.wear_flags & WearFlag.TAKE:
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

    if hooks.refused(ch, "take", item):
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
            and not this_container.wear_flags & WearFlag.TAKE
            and not item.extra_flags & ExtraFlag.HAD_TIMER
        ):
            item.timer = 0
        handler_game.act("You get $p from $P.", ch, item, this_container, merc.TO_CHAR)
        handler_game.act("$n gets $p from $P.", ch, item, this_container, merc.TO_ROOM)
        item.extra_flags &= ~ExtraFlag.HAD_TIMER
        this_container.get(item)
    # Get a normal thing.
    else:
        handler_game.act("You get $p.", ch, item, this_container, merc.TO_CHAR)
        handler_game.act("$n gets $p.", ch, item, this_container, merc.TO_ROOM)
        # Room: the item lies in one. It is not always ch's: in a "get all",
        # the prog of the object before this one may have moved ch.
        cast("Room", item.in_room).get(item)

    if item.item_type == merc.ITEM_MONEY:
        # Money's value[0] and value[1] are its silver and gold (numbers).
        ch.silver += cast(int, item.value[0])
        ch.gold += cast(int, item.value[1])
        if ch.act & PlrFlag.AUTOSPLIT:
            # AUTOSPLIT code
            members = len(
                [
                    gch
                    for gch in ch.in_room.people[:]  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError, as before: stock get_obj (act_obj.c 167) walks the NULL in_room's people
                    if not instance.characters[gch].is_affected(AffectFlag.CHARM)
                    and instance.characters[gch].is_same_group(ch)
                ]
            )
            if members > 1 and (cast(int, item.value[0]) > 1 or item.value[1]):
                ch.do_split("%d %d" % (item.value[0], item.value[1]))
        ch.get(item)
        item.extract()
    else:
        ch.put(item)
        prog_triggers.fire_object("get", item, ch)
    return


# trust levels for load and clone
def item_check(ch: Living, obj: Items) -> bool:
    """Stock act_wiz.c obj_check: may this immortal load or clone this object?
    Trust 4 levels from the top may do any. Lower trusts are limited by the object's level and cost.
    """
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
# Stock keeps every value[] as a number. The port keeps some as names: a
# weapon's class (value[0]), the spells of a scroll, potion or pill
# (value[1..4]) and of a wand or staff (value[3]), and the liquid of a drink
# container or fountain (value[2]). act_wiz.c do_ostat prints stock's numbers
# and do_oset takes them; these helpers convert both ways.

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
    """Stock act_info.c format_obj_to_char. The lists ask hooks.item_line,
    whose stock answer this is."""
    buf: str = ""
    if (fShort and not item.short_descr) or not item.description:
        return buf

    if item.extra_flags & ExtraFlag.INVIS:
        buf += "(Invis) "
    # Stock act_info.c format_obj_to_char 98-103: IS_OBJ_STAT(obj, ITEM_EVIL
    # / ITEM_BLESS / ITEM_MAGIC).
    if ch.is_affected(AffectFlag.DETECT_EVIL) and item.extra_flags & ExtraFlag.EVIL:
        buf += "(Red Aura) "
    if ch.is_affected(AffectFlag.DETECT_GOOD) and item.extra_flags & ExtraFlag.BLESS:
        buf += "(Blue Aura) "
    if ch.is_affected(AffectFlag.DETECT_MAGIC) and item.extra_flags & ExtraFlag.MAGIC:
        buf += "(Magical) "
    if item.extra_flags & ExtraFlag.GLOW:
        buf += "(Glowing) "
    if item.extra_flags & ExtraFlag.HUM:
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
    if not ch.is_npc() and ch.act & PlrFlag.OMNI:
        buf += "(%d)" % item.instance_id
    return buf


# Count occurrences of an obj in a list.
def count_obj_list(itemInstance: Items, contents: Iterable[int]) -> int:
    """Stock handler.c count_obj_list: how many objects in the list are of the same vnum as this one."""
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
    """Stock act_wiz.c recursive_clone: copy what an object holds into its clone, level after level,
    skipping what the character may not load (item_check).
    """
    for c_item_id in item.inventory[:]:
        c_item = instance.items[c_item_id]
        if item_check(ch, c_item):
            t_obj = object_creator.create_item(instance.item_templates[c_item.vnum], 0)
            object_creator.clone_item(c_item, t_obj)
            clone.put(t_obj)
            recursive_clone(ch, c_item, t_obj)
