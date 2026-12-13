"""What KBK's progs (iprog.c, mprog.c, rprog.c) call that the engine has in
another form. A plain module: a prog file imports it
(``from packs.kbk.lib import progs_helpers``). It registers nothing."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, hooks, instance, interp, merc

if TYPE_CHECKING:
    from rom24.const import SpellFun
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)

# KBK merc.h AFT_*: what kind of affect it is (KBK shows them apart).
AFT_SPELL, AFT_SKILL, AFT_POWER, AFT_MALADY, AFT_COMMUNE, AFT_INVIS = range(6)
# KBK merc.h APPLY_* past stock's: hooks/combat.py answers the engine for them (affect_location).
APPLY_REGENERATION, APPLY_DAM_MOD, APPLY_ATTACK_MOD, APPLY_ENHANCED_MOD, APPLY_SIZE = 27, 28, 29, 30, 31
HIT_NOMULT = 1  # KBK merc.h: damage_new's multiplier that multiplies nothing

# KBK merc.h WEAPON_*, by number. KBK has a staff class (9), which stock has not.
WEAPON_CLASSES = ("exotic", "sword", "dagger", "spear", "mace", "axe", "flail", "whip", "polearm", "staff")

# KBK's flags (flags/flags.py names them; the same name and bit again changes nothing).
NO_GATE = api.flag(api.RoomFlag, "no_gate", 1 << 20)
NO_DISARM = api.flag(api.ExtraFlag, "no_disarm", 1 << 40)
LOOKING_GLASS = api.flag(api.AffectFlag, "looking_glass", 1 << 11)


def is_worn(obj: Items) -> bool:
    """KBK handler.c 4320 is_worn: it is on, not only carried."""
    return bool(obj.equipped_to)


def wields(ch: Living, obj: Items) -> bool:
    """KBK's get_eq_char(ch, WEAR_WIELD) == obj (or WEAR_DUAL_WIELD): the
    engine's second weapon is in the off hand."""
    return obj is ch.slots.main_hand or obj is ch.slots.off_hand


def room(vnum: int) -> Room:
    """KBK get_room_index."""
    return instance.rooms[instance.instances_by_room[vnum][0]]


def move(ch: Living, to: Room) -> None:
    """KBK char_from_room, then char_to_room."""
    if ch.in_room is not None:
        ch.in_room.get(ch)
    to.put(ch)


def people(where: Room) -> list[Living]:
    """Who is in a room, as its list is now (KBK walks next_in_room)."""
    return [person for person in map(instance.characters.get, where.people) if person is not None]


def master(ch: Living) -> Living | None:
    """KBK ch->master."""
    return instance.characters.get(ch.master) if ch.master is not None else None


def is_ghost(ch: Living) -> bool:
    """KBK ch->ghost > 0 (hooks/ghosts.py keeps it on the player)."""
    return not ch.is_npc() and bool(cast("Pc", ch).packs["kbk"].ghost)


def affect(
    ch: Living,
    sn: str,
    *,
    where: int = merc.TO_AFFECTS,
    level: int = 0,
    duration: int = 0,
    location: int = merc.APPLY_NONE,
    modifier: int = 0,
    bitvector: int = 0,
    aftype: int = AFT_SPELL,
    name: str | None = None,
    owner: str | None = None,
    shown: str | None = None,
) -> handler_game.AFFECT_DATA:
    """KBK init_affect, then affect_to_char. KBK's own fields (aftype, name,
    owner_name, affect_list_msg) go in the affect's KBK section, where
    `affects` and the player file read them."""
    af = handler_game.AFFECT_DATA(
        where=where,
        type=sn,
        level=level,
        duration=duration,
        location=location,
        modifier=modifier,
        bitvector=bitvector,
    )
    held = af.packs["kbk"]
    held.aftype, held.name, held.owner_name, held.affect_list_msg = aftype, name or "", owner or "", shown or ""
    ch.affect_add(af)
    return af


def find_affect(ch: Living, sn: str) -> handler_game.AFFECT_DATA | None:
    """KBK affect_find: the newest affect of that type."""
    return next((af for af in ch.affected if af.type == sn), None)


def damage_new(
    ch: Living, victim: Living, dam: int, dam_type: int, noun: str, multiplier: int = HIT_NOMULT, addition: int = 0
) -> bool:
    """KBK fight.c 1929 damage_new(..., HIT_UNBLOCKABLE, addition, multiplier,
    noun): the addition, then the multiplier (in hundredths, /100.1), as
    damage_newer 1502-1506 has them. The rest of KBK's damage is not here:
    it goes through the engine's damage, with the noun as its word."""
    dam += addition
    if multiplier != HIT_NOMULT:
        dam = int(dam * (multiplier / 100.1))
    return fight.damage(ch, victim, dam, noun, dam_type, True)


def kill(ch: Living, victim: Living, cry: bool = True) -> None:
    """KBK fight.c raw_kill_new(ch, victim, cry, ...): death without a blow, as
    `slay` has it. Its death progs may stop it, as in KBK (fight.c 4024-4040)."""
    if fight.is_saved(victim, ch):
        return
    hooks.character_died(victim, ch)
    if victim.in_room is not None:
        fight.raw_kill(victim, cry)


def spell(name: str, level: int, ch: Living, victim: Living | None, target: int = merc.TARGET_CHAR) -> None:
    """KBK (*skill_table[sn].spell_fun)(sn, level, ch, victim, target): call a
    spell's code by its name. A spell with no code yet (KBK's that wait for
    their port) does nothing."""
    skill = const.skill_table.get(name)
    if skill is None or not skill.spell_fun:
        logger.info("A prog casts %r, which has no code yet", name)
        return
    cast("SpellFun", skill.spell_fun)(name, level, ch, victim, target)


def command(ch: Living, name: str, argument: str) -> None:
    """KBK do_<name>(ch, argument): run a command's code by its name, as the
    game has it (KBK's, once ported). A command that is not here does nothing."""
    found = interp.cmd_table.get(name)
    if found is None:
        logger.info("A prog runs %r, which is not here yet", name)
        return
    found.do_fun(ch, argument)


def random_room(ch: Living) -> Room:
    """KBK act_enter.c 37 get_random_room: stock's, and not a no_gate room."""
    while True:
        ids = instance.instances_by_room.get(game_utils.number_range(0, 65535))
        if not ids:
            continue
        found = instance.rooms[ids[0]]
        if (
            ch.can_see_room(found.instance_id)
            and not found.is_private()
            and not found.room_flags & (api.RoomFlag.PRIVATE | api.RoomFlag.SOLITARY | api.RoomFlag.SAFE | NO_GATE)
            and (ch.is_npc() or ch.act & api.ActFlag.AGGRESSIVE or not found.room_flags & api.RoomFlag.LAW)
        ):
            return found


def weapon_class(obj: Items) -> int:
    """A weapon's class as KBK's number (WEAPON_CLASSES)."""
    value = obj.value[0]
    return WEAPON_CLASSES.index(value) if value in WEAPON_CLASSES else 0


def saves_dispel(dis_level: int, spell_level: int, duration: int) -> bool:
    """KBK magic.c 304-314: a permanent affect always holds (no draw)."""
    save = 68 + (spell_level - dis_level) * 5
    if duration == -1:
        return True
    save = max(20, min(save, 80))
    return game_utils.number_percent() < save


def check_dispel(dis_level: int, victim: Living, sn: str) -> bool:
    """KBK magic.c 10479-10503: each affect of the kind tries to hold; the
    first that fails goes, with all of its kind."""
    for af in victim.affected[:]:
        if af.type == sn and not saves_dispel(dis_level, af.level, af.duration):
            victim.affect_strip(sn)
            msg_off = const.skill_table[sn].msg_off if sn in const.skill_table else ""
            if msg_off:
                victim.send(msg_off + "\n")
            return True
    return False
