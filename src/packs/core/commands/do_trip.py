from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, hooks, merc, state_checks
from rom24.flags import AffectFlag, OffFlag

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_trip(ctx: api.CommandCtx) -> None:
    """Stock fight.c do_trip: try to trip your opponent, or a named one in the room. The roll uses size,
    dex, speed and level. Success dazes the victim and does a little damage; failure lags you.
    """
    ch = ctx.ch
    argument = ctx.arg
    arghold, arg = game_utils.read_word(argument)
    chance = ch.get_skill("trip")
    if (
        chance == 0
        or (ch.is_npc() and not cast("Npc", ch).off_flags & OffFlag.TRIP)  # Npc: is_npc() on the line (see Living.is_npc)
        or (
            not ch.is_npc()
            and ch.level < ch.guild.level_of(const.skill_table["trip"])  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
        )
    ):
        ch.send("Tripping?  What's that?\n\r")
        return
    if not arg:
        victim = ch.fighting
        if victim is None:
            ch.send("But you aren't fighting anyone!\n\r")
            return
    else:
        victim = ch.get_char_room(arg)
        if victim is None:
            ch.send("They aren't here.\n\r")
            return
    if fight.is_safe(ch, victim):
        return
    if victim.is_npc() and not hooks.may_join_fight(ch, victim, victim.fighting):
        ch.send("Kill stealing is not permitted.\n\r")
        return
    if victim.is_affected(AffectFlag.FLYING):
        handler_game.act(
            "$S feet aren't on the ground.", ch, None, victim, merc.TO_CHAR
        )
        return
    if victim.position < merc.POS_FIGHTING:
        handler_game.act("$N is already down.", ch, None, victim, merc.TO_CHAR)
        return
    if victim == ch:
        ch.send("You fall flat on your face!\n\r")
        state_checks.WAIT_STATE(ch, 2 * const.skill_table["trip"].beats, "trip")
        handler_game.act("$n trips over $s own feet!", ch, None, None, merc.TO_ROOM)
        return

    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act("$N is your beloved master.", ch, None, victim, merc.TO_CHAR)
        return
    # modifiers */
    # size */
    if ch.size < victim.size:
        chance += (ch.size - victim.size) * 10  # bigger = harder to trip */

    # dex */
    chance += ch.stat(merc.STAT_DEX)
    chance -= game_utils.c_div(victim.stat(merc.STAT_DEX) * 3, 2)

    # speed */
    if (ch.is_npc() and cast("Npc", ch).off_flags & OffFlag.FAST) or ch.is_affected(  # Npc: is_npc() on the line (see Living.is_npc)
        AffectFlag.HASTE
    ):
        chance += 10
    if (
        victim.is_npc() and cast("Npc", victim).off_flags & OffFlag.FAST  # Npc: is_npc() on the line (see Living.is_npc)
    ) or victim.is_affected(AffectFlag.HASTE):
        chance -= 20
    # level */
    chance += (ch.level - victim.level) * 2
    chance = hooks.skill_chance(ch, victim, "trip", chance)
    # now the attack */
    if game_utils.number_percent() < chance:
        handler_game.act(
            "$n trips you and you go down!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "You trip $N and $N goes down!", ch, None, victim, merc.TO_CHAR
        )
        handler_game.act(
            "$n trips $N, sending $M to the ground.", ch, None, victim, merc.TO_NOTVICT
        )
        if ch.is_pc:
            cast("Pc", ch).check_improve("trip", True, 1)  # Pc: is_pc above (see Living.is_npc)
        state_checks.DAZE_STATE(victim, 2 * merc.PULSE_VIOLENCE, "trip")
        state_checks.WAIT_STATE(ch, const.skill_table["trip"].beats, "trip")
        victim.position = merc.POS_RESTING
        fight.damage(
            ch,
            victim,
            game_utils.number_range(2, 2 + 2 * victim.size),
            "trip",
            merc.DAM_BASH,
            True,
        )
    else:
        fight.damage(ch, victim, 0, "trip", merc.DAM_BASH, True)
        state_checks.WAIT_STATE(ch, game_utils.c_div(const.skill_table["trip"].beats * 2, 3), "trip")
        if ch.is_pc:
            cast("Pc", ch).check_improve("trip", False, 1)  # Pc: is_pc above (see Living.is_npc)
    fight.check_killer(ch, victim)


api.register("trip", do_trip, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=1)
