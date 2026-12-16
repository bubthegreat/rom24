from __future__ import annotations

import logging

from rom24 import api, game_utils, handler_game, hooks, instance, merc, state_checks
from rom24.flags import AffectFlag
from rom24.miniboa import terminal

logger = logging.getLogger(__name__)


def do_group(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_group: with no name, show your group and their hp, mana, move and xp. With a
    name, add or remove that follower from your group.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        leader = instance.characters.get(ch.leader, ch) if ch.leader else ch
        # Stock act_comm.c 1710 and 1718-1727 copy the names as they are; a
        # mob's short description (which `string` can set) goes in as
        # typed, padded first, so its width stays stock's.
        ch.send("%s's group:\n" % terminal.as_typed(state_checks.PERS(leader, ch)))

        # Stock act_comm.c do_group (1713-1727) walks char_list, newest
        # first, and prints capitalize(PERS(gch, ch)).
        for gch in reversed(list(instance.characters.values())):
            if gch.is_same_group(ch):
                ch.send(
                    "[[%2d %s]] %s %4d/%4d hp %4d/%4d mana %4d/%4d mv %5d xp\n"
                    % (
                        gch.level,
                        "Mob" if state_checks.IS_NPC(gch) else gch.guild.who_name,  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                        terminal.as_typed("%-16s" % state_checks.PERS(gch, ch).capitalize()),
                        gch.hit,
                        gch.max_hit,
                        gch.mana,
                        gch.max_mana,
                        gch.move,
                        gch.max_move,
                        gch.exp,
                    )
                )
        return
    victim = ch.get_char_room(arg)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if ch.master or (ch.leader and ch.leader != ch.instance_id):
        ch.send("But you are following someone else!\n")
        return
    if victim.master != ch.instance_id and ch != victim:
        handler_game.act(
            "$N isn't following you.", ch, None, victim, merc.TO_CHAR, merc.POS_SLEEPING
        )
        return
    if ch != victim and hooks.refused(ch, "group", victim):
        return
    if victim.is_affected(AffectFlag.CHARM):
        ch.send("You can't remove charmed mobs from your group.\n")
        return
    if ch.is_affected(AffectFlag.CHARM):
        handler_game.act(
            "You like your master too much to leave $m!",
            ch,
            None,
            victim,
            merc.TO_VICT,
            merc.POS_SLEEPING,
        )
        return
    if victim.is_same_group(ch) and ch != victim:
        victim.leader = None
        handler_game.act(
            "$n removes $N from $s group.",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
            merc.POS_RESTING,
        )
        handler_game.act(
            "$n removes you from $s group.",
            ch,
            None,
            victim,
            merc.TO_VICT,
            merc.POS_SLEEPING,
        )
        handler_game.act(
            "You remove $N from your group.",
            ch,
            None,
            victim,
            merc.TO_CHAR,
            merc.POS_SLEEPING,
        )
        return
    victim.leader = ch.instance_id
    handler_game.act(
        "$N joins $n's group.", ch, None, victim, merc.TO_NOTVICT, merc.POS_RESTING
    )
    handler_game.act(
        "You join $n's group.", ch, None, victim, merc.TO_VICT, merc.POS_SLEEPING
    )
    handler_game.act(
        "$N joins your group.", ch, None, victim, merc.TO_CHAR, merc.POS_SLEEPING
    )
    return


api.register("group", do_group, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
