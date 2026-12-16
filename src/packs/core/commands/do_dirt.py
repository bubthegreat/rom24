from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, hooks, merc, state_checks
from rom24.flags import AffectFlag, OffFlag

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room

logger = logging.getLogger(__name__)


def do_dirt(ctx: api.CommandCtx) -> None:
    """Stock fight.c do_dirt: kick dirt to blind the victim.
    The chance depends on dexterity, speed, level and the terrain. It is 0 on water or air.
    Needs the 'dirt kicking' skill. A victim already blind is left alone."""
    ch = ctx.ch
    argument = ctx.arg
    arghold, arg = game_utils.read_word(argument)
    chance = ch.get_skill("dirt kicking")
    if (
        chance == 0
        or (ch.is_npc() and not cast("Npc", ch).off_flags & OffFlag.DIRT_KICK)  # Npc: is_npc() on the line (see Living.is_npc)
        or (
            not ch.is_npc()
            and ch.level < ch.guild.level_of(const.skill_table["dirt kicking"])  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
        )
    ):
        ch.send("You get your feet dirty.\n")
        return
    if not arg:
        victim = ch.fighting
        if victim is None:
            ch.send("But you aren't in combat!\n")
            return
    else:
        victim = ch.get_char_room(arg)
        if victim is None:
            ch.send("They aren't here.\n")
            return
    if victim.is_affected(AffectFlag.BLIND):
        handler_game.act("$E's already been blinded.", ch, None, victim, merc.TO_CHAR)
        return
    if victim == ch:
        ch.send("Very funny.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if victim.is_npc() and not hooks.may_join_fight(ch, victim, victim.fighting):
        ch.send("Kill stealing is not permitted.\n")
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act(
            "But $N is such a good friend!", ch, None, victim, merc.TO_CHAR
        )
        return

    # modifiers
    # dexterity
    chance += ch.stat(merc.STAT_DEX)
    chance -= 2 * victim.stat(merc.STAT_DEX)

    # speed
    if (ch.is_npc() and cast("Npc", ch).off_flags & OffFlag.FAST) or ch.is_affected(  # Npc: is_npc() on the line (see Living.is_npc)
        AffectFlag.HASTE
    ):
        chance += 10
    if (
        victim.is_npc() and cast("Npc", victim).off_flags & OffFlag.FAST  # Npc: is_npc() first (see Living.is_npc)
    ) or victim.is_affected(AffectFlag.HASTE):
        chance -= 25
    # level
    chance += (ch.level - victim.level) * 2

    # sloppy hack to prevent false zeroes
    if chance % 5 == 0:
        chance += 1
    # terrain
    nochance = [merc.SECT_WATER_SWIM, merc.SECT_WATER_NOSWIM, merc.SECT_AIR]
    modifiers = {
        merc.SECT_INSIDE: -20,
        merc.SECT_CITY: -10,
        merc.SECT_FIELD: 5,
        merc.SECT_MOUNTAIN: -10,
        merc.SECT_DESERT: 10,
    }
    if ch.in_room.sector_type in nochance:  # ty: ignore[missing-union-attribute] a kicker in no room raises AttributeError here, as before: stock do_dirt (fight.c 2422) reads the NULL in_room's sector_type
        chance = 0
    elif cast("Room", ch.in_room).sector_type in modifiers:  # Room: the test above read ch.in_room, which raises AttributeError for None
        chance += modifiers[cast("Room", ch.in_room).sector_type]  # Room: the first test of this if read ch.in_room, which raises AttributeError for None

    if chance == 0:
        ch.send("There isn't any dirt to kick.\n")
        return
    chance = hooks.skill_chance(ch, victim, "dirt kicking", chance)
    # now the attack
    if game_utils.number_percent() < chance:
        handler_game.act(
            "$n is blinded by the dirt in $s eyes!", victim, None, None, merc.TO_ROOM
        )
        handler_game.act("$n kicks dirt in your eyes!", ch, None, victim, merc.TO_VICT)
        fight.damage(
            ch, victim, game_utils.number_range(2, 5), "dirt kicking", merc.DAM_NONE, False
        )
        victim.send("You can't see a thing!\n")
        if ch.is_pc:
            cast("Pc", ch).check_improve("dirt kicking", True, 2)  # Pc: is_pc above (see Living.is_npc)
        state_checks.WAIT_STATE(ch, const.skill_table["dirt kicking"].beats, "dirt kicking")
        af = handler_game.AFFECT_DATA()
        af.where = merc.TO_AFFECTS
        af.type = "dirt kicking"
        af.level = ch.level
        af.duration = 0
        af.location = merc.APPLY_HITROLL
        af.modifier = -4
        af.bitvector = AffectFlag.BLIND
        victim.affect_add(af)
    else:
        fight.damage(ch, victim, 0, "dirt kicking", merc.DAM_NONE, True)
        if ch.is_pc:
            cast("Pc", ch).check_improve("dirt kicking", False, 2)  # Pc: is_pc above (see Living.is_npc)
        state_checks.WAIT_STATE(ch, const.skill_table["dirt kicking"].beats, "dirt kicking")
    fight.check_killer(ch, victim)


api.register("dirt", do_dirt, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=1)
