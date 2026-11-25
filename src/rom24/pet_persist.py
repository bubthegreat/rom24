"""Pet persistence: stock save.c fwrite_pet / fread_pet.

A pet's saved block lives in player.json under "pet_save". Pc.to_json writes
it (pet_block) and Pc.__init__ holds a loaded one in ch._pet_save until
nanny.con_read_motd rebuilds the pet (restore_pet). Saved instance ids are
never trusted; the rebuilt pet gets fresh ones.
"""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Any, cast

logger = logging.getLogger(__name__)

from rom24 import bit
from rom24 import game_utils
from rom24 import handler_game
from rom24 import handler_item
from rom24 import instance
from rom24 import merc
from rom24 import object_creator
from rom24 import tables

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc

# Saved as-is and set straight back on load.
_FIELDS = (
    "name",
    "short_descr",
    "long_descr",
    "description",
    "sex",
    "level",
    "hit",
    "max_hit",
    "mana",
    "max_mana",
    "move",
    "max_move",
    "gold",
    "silver",
    "exp",
    "act",
    "affected_by",
    "comm",
    "position",
    "saving_throw",
    "alignment",
    "hitroll",
    "damroll",
)


def pet_block(ch: Pc) -> dict[str, object] | None:
    """Stock fwrite_pet: the pet's saved fields, or None for no #PET block.

    save_char_obj writes the block only when ch->pet stands in ch's room.
    Some fields are written only when they differ from the mob template,
    and others only when nonzero, as in stock.
    """
    # A pet is a mob: only the pet shop (do_buy) and restore_pet set
    # ch.pet, each to a mob it made (create_mobile).
    pet = cast("Npc | None", instance.characters.get(ch.pet) if ch.pet else None)
    if pet is None or pet.in_room is not ch.in_room:
        return None
    template = instance.npc_templates[pet.vnum]

    block: dict[str, object] = {"vnum": pet.vnum, "name": pet.name, "logoff": merc.current_time}
    for field in ("short_descr", "long_descr", "description"):
        if getattr(pet, field) != getattr(template, field):
            block[field] = getattr(pet, field)
    if pet._race != template._race:
        block["race"] = pet._race
    if pet._clan:
        block["clan"] = pet._clan
    block["sex"] = pet.sex
    if pet.level != template.level:
        block["level"] = pet.level
    for field in ("hit", "max_hit", "mana", "max_mana", "move", "max_move"):
        block[field] = getattr(pet, field)
    for field in ("gold", "silver", "exp"):
        if getattr(pet, field) > 0:
            block[field] = getattr(pet, field)
    # A mob's bit fields hold deep copies of the flag tables. Save them with
    # the shared tables, so the JSON stores table names, not whole tables.
    if pet.act.bits != template.act.bits:
        block["act"] = bit.Bit(pet.act.bits, [tables.act_flags, tables.plr_flags])
    if pet.affected_by.bits != template.affected_by.bits:
        block["affected_by"] = bit.Bit(pet.affected_by.bits, tables.affect_flags)
    if pet.comm.bits:
        block["comm"] = bit.Bit(pet.comm.bits, tables.comm_flags)
    # Stock writes "Pos" as `pet->position = POS_FIGHTING ? POS_STANDING :
    # pet->position` (save.c 367, an = for ==): the saved position is always
    # standing, and every save stands the live pet up as well.
    pet.position = merc.POS_STANDING
    block["position"] = merc.POS_STANDING
    if pet.saving_throw != 0:
        block["saving_throw"] = pet.saving_throw
    for field in ("alignment", "hitroll"):
        if getattr(pet, field) != getattr(template, field):
            block[field] = getattr(pet, field)
    # Stock save.c 374-375 compares damroll to pIndexData->damage[DICE_BONUS],
    # the value create_mobile (db.c 1567) gives a new mob.
    if pet.damroll != template.dam_dice[merc.DICE_BONUS]:
        block["damroll"] = pet.damroll
    block["armor"] = list(pet.armor)
    block["perm_stat"] = list(pet.perm_stat)
    block["mod_stat"] = list(pet.mod_stat)
    # Stock skips an affect whose type is not a valid skill number.
    block["affected"] = [
        handler_game.AFFECT_DATA(
            where=paf.where,
            type=paf.type,
            level=paf.level,
            duration=paf.duration,
            modifier=paf.modifier,
            location=paf.location,
            bitvector=paf.bitvector,
        )
        for paf in pet.affected
        if handler_item.saved_affect(paf)
    ]
    return block


def repair_old_pet(block: dict[str, Any]) -> bool:
    """Wave 4 Task 3 one-time repair (backlog item 35; save.c fwrite_pet
    330-400, its Act write at 361-362 / fread_pet 1150-1231).

    Task 16 fixed two bugs in the mob index loader: a mob's armor was a
    tenth of the stock value (db2.c 263-266 never multiplied by 10), and
    893 mobs carried a leaked ACT_CLERIC (bit Q, left over from the Pc
    default PLR_NOSUMMON). fwrite_pet always saves armor, and saves act
    whenever it differs from the index, so a pet saved before that fix
    still carries both bugs forever: every later restore_pet puts the old,
    weak armor and the leaked flag right back on the rebuilt pet.

    Mutates `block` (the raw "#PET" dict held in Pc._pet_save) in place,
    to match the now-correct index exactly. Returns True if anything in it
    changed.
    """
    vnum = block.get("vnum")
    template = instance.npc_templates.get(vnum) if vnum is not None else None
    if template is None:
        return False
    changed = False
    armor = block.get("armor")
    if (
        isinstance(armor, list)
        and len(armor) == len(template.armor)
        and all(a == game_utils.c_div(i, 10) for a, i in zip(armor, template.armor))
    ):
        block["armor"] = list(template.armor)
        changed = True
    act = block.get("act")
    if (
        act is not None
        and act.is_set(merc.ACT_CLERIC)
        and not template.act.is_set(merc.ACT_CLERIC)
    ):
        act.rem_bit(merc.ACT_CLERIC)
        changed = True
    return changed


def restore_pet(ch: Pc) -> None:
    """Stock fread_pet: rebuild ch's saved pet as a live mob.

    The pet is not placed in a room; nanny.con_read_motd puts it with the
    owner. The saved affects are linked without affect_modify, because the
    saved stats already include their modifiers.
    """
    block = ch._pet_save
    ch._pet_save = None
    if not block:
        return

    vnum = block.get("vnum")
    template = instance.npc_templates.get(vnum) if vnum is not None else None
    if template is None:
        if vnum is None:
            logger.error("BUG: Fread_pet: no vnum in file.")
        else:
            logger.error("BUG: Fread_pet: bad vnum %d.", vnum)
        template = instance.npc_templates[merc.MOB_VNUM_FIDO]
    pet = object_creator.create_mobile(template)

    for field in _FIELDS:
        if field in block:
            setattr(pet, field, block[field])
    if "race" in block:
        pet.race = block["race"]
    if "clan" in block:
        pet.clan = block["clan"]
    for field in ("armor", "perm_stat", "mod_stat"):
        if field in block:
            setattr(pet, field, list(block[field]))
    # Stock fread_pet "Affc" (1209-1231) puts each saved affect at the head
    # of the list create_mobile made, so they come back reversed, ahead of
    # the new mob's own.
    pet.affected[:0] = reversed(block.get("affected", []))

    pet.master = ch.instance_id
    pet.leader = ch.instance_id
    ch.pet = pet.instance_id

    # Adjust hp, mana and move up for the time logged off. Stock checks the
    # OWNER's poison and plague here, not the pet's.
    lastlogoff = block.get("logoff", merc.current_time)
    percent = game_utils.c_div((merc.current_time - lastlogoff) * 25, 2 * 60 * 60)
    if (
        percent > 0
        and not ch.is_affected(merc.AFF_POISON)
        and not ch.is_affected(merc.AFF_PLAGUE)
    ):
        percent = min(percent, 100)
        pet.hit += game_utils.c_div((pet.max_hit - pet.hit) * percent, 100)
        pet.mana += game_utils.c_div((pet.max_mana - pet.mana) * percent, 100)
        pet.move += game_utils.c_div((pet.max_move - pet.move) * percent, 100)
