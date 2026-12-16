"""Pet persistence: stock save.c fwrite_pet / fread_pet.

A pet is saved in player.json under "pet". Pc.file writes it (pet_file) and a
loaded one waits in ch._pet_save until nanny.con_read_motd rebuilds the pet
(restore_pet). Saved instance ids are
never trusted; the rebuilt pet gets fresh ones.
"""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import object_creator

# object_creator comes first: the engine's modules import each other in a ring, and
# only this way in finds each base class made.
# isort: split
from rom24 import game_utils, handler_item, instance, merc, player_files, sections
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)

# Set straight back on load, when the pfile holds them.
_FIELDS = (
    "name", "short_descr", "long_descr", "description", "sex", "level", "hit", "max_hit", "mana", "max_mana", "move",
    "max_move", "gold", "silver", "exp", "act", "affected_by", "comm", "position", "saving_throw", "alignment",
    "hitroll", "damroll", "armor", "perm_stat", "mod_stat",
)
# Written only when they differ from the mob's index, and only when not 0.
_INDEX_FIELDS = ("short_descr", "long_descr", "description", "level", "act", "affected_by", "alignment", "hitroll")
_NUMBERS = ("gold", "silver", "exp", "comm", "saving_throw")


def pet_file(ch: Pc, path: str) -> player_files.PetFile | None:
    """Stock fwrite_pet: the pet's part of the owner's pfile, or None for no
    #PET block. save_char_obj writes it only when ch->pet stands in ch's
    room."""
    # A pet is a mob: only the pet shop (do_buy) and restore_pet set
    # ch.pet, each to a mob it made (create_mobile).
    pet = cast("Npc | None", instance.characters.get(ch.pet) if ch.pet else None)
    if pet is None or pet.in_room is not ch.in_room:
        return None
    template = instance.npc_templates[pet.vnum]
    # Stock writes "Pos" as `pet->position = POS_FIGHTING ? POS_STANDING :
    # pet->position` (save.c 367, an = for ==): the saved position is always
    # standing, and every save stands the live pet up as well.
    pet.position = merc.POS_STANDING
    some: dict[str, object] = {f: getattr(pet, f) for f in _INDEX_FIELDS if getattr(pet, f) != getattr(template, f)}
    some |= {f: getattr(pet, f) for f in _NUMBERS if getattr(pet, f) > 0 or (f == "saving_throw" and pet.saving_throw)}
    if pet._race != template._race:
        some["race"] = pet._race
    if pet._clan:
        some["clan"] = pet._clan
    # Stock save.c 374-375 compares damroll to pIndexData->damage[DICE_BONUS],
    # the value create_mobile (db.c 1567) gives a new mob.
    if pet.damroll != template.dam_dice[merc.DICE_BONUS]:
        some["damroll"] = pet.damroll
    always = ("name", "sex", "hit", "max_hit", "mana", "max_mana", "move", "max_move", "position", "armor", "perm_stat")
    return player_files.make(
        player_files.PetFile,
        path,
        vnum=pet.vnum,
        logoff=int(merc.current_time),
        mod_stat=pet.mod_stat,
        affects=handler_item.affect_rows(pet.affected),
        packs=sections.write(pet.packs),
        **{f: getattr(pet, f) for f in always},
        **some,
    )


def restore_pet(ch: Pc) -> None:
    """Stock fread_pet: rebuild ch's saved pet as a live mob.

    The pet is not placed in a room; nanny.con_read_motd puts it with the
    owner. The saved affects are linked without affect_modify, because the
    saved stats already include their modifiers.
    """
    file = ch._pet_save
    ch._pet_save = None
    if file is None:
        return

    template = instance.npc_templates.get(file.vnum)
    if template is None:
        logger.error("BUG: Fread_pet: bad vnum %d.", file.vnum)
        template = instance.npc_templates[merc.MOB_VNUM_FIDO]
    pet = object_creator.create_mobile(template)

    for field in _FIELDS:
        value = getattr(file, field)
        if value is not None:
            setattr(pet, field, value)
    if file.race is not None:
        pet.race = file.race
    if file.clan is not None:
        pet.clan = file.clan
    # Stock fread_pet "Affc" (1209-1231) puts each saved affect at the head
    # of the list create_mobile made, so they come back reversed, ahead of
    # the new mob's own.
    pet.affected[:0] = reversed(handler_item.affects_from(file.affects))
    pet.packs = sections.read("mob", file.packs)

    pet.master = ch.instance_id
    pet.leader = ch.instance_id
    ch.pet = pet.instance_id

    # Adjust hp, mana and move up for the time logged off. Stock checks the
    # OWNER's poison and plague here, not the pet's.
    percent = game_utils.c_div((merc.current_time - file.logoff) * 25, 2 * 60 * 60)
    if (
        percent > 0
        and not ch.is_affected(AffectFlag.POISON)
        and not ch.is_affected(AffectFlag.PLAGUE)
    ):
        percent = min(percent, 100)
        pet.hit += game_utils.c_div((pet.max_hit - pet.hit) * percent, 100)
        pet.mana += game_utils.c_div((pet.max_mana - pet.mana) * percent, 100)
        pet.move += game_utils.c_div((pet.max_move - pet.move) * percent, 100)
