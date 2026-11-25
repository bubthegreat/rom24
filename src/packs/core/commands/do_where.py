import logging

logger = logging.getLogger(__name__)

from rom24 import game_utils
from rom24 import merc
from rom24 import interp
from rom24 import nanny
from rom24 import state_checks
from rom24 import handler_ch
from rom24 import handler_game
from rom24 import instance
from rom24 import api
from rom24.miniboa import terminal


def do_where(ctx):
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Players near you:\n")
        found = False
        for d in merc.descriptor_list:
            # Stock 2274: victim = d->character (a switched immortal's mob,
            # which the IS_NPC test then skips), not the original.
            victim = d.character
            if (
                d.is_connected(nanny.con_playing)
                and victim
                and not victim.is_npc()  # ty: ignore[missing-union-attribute] a playing descriptor's character (con_playing, checked above) is never a CharDummy: it lasts only until the password
                and victim.in_room  # ty: ignore[missing-union-attribute] a playing descriptor's character (con_playing, checked above) is never a CharDummy: it lasts only until the password
                and not state_checks.IS_SET(
                    victim.in_room.room_flags, merc.ROOM_NOWHERE  # ty: ignore[missing-union-attribute] a playing descriptor's character (con_playing, checked above) is never a CharDummy: it lasts only until the password
                )
                and (
                    ch.is_room_owner(victim.in_room) or not victim.in_room.is_private()  # ty: ignore[missing-union-attribute] a playing descriptor's character (con_playing, checked above) is never a CharDummy: it lasts only until the password
                )
                and victim.in_room.area == ch.in_room.area  # ty: ignore[missing-union-attribute] a playing descriptor's character (con_playing, checked above) is never a CharDummy: it lasts only until the password
                and ch.can_see(victim)
            ):
                found = True
                ch.send("%-28s %s\n" % (victim.name, victim.in_room.name))  # ty: ignore[missing-union-attribute] a playing descriptor's character (con_playing, checked above) is never a CharDummy: it lasts only until the password
        if not found:
            ch.send("None\n")

    else:
        found = False
        # Stock 2295-2302 walks char_list, newest first (instance.characters
        # is oldest first), and matches with is_name, not a substring.
        for victim in reversed(list(instance.characters.values())):
            if (
                victim.in_room
                and victim.in_room.area == ch.in_room.area
                and not victim.is_affected(merc.AFF_HIDE)
                and not victim.is_affected(merc.AFF_SNEAK)
                and ch.can_see(victim)
                and game_utils.is_name(arg, victim.name)
            ):
                found = True
                # Stock act_info.c 2305-2306 pads the name as it is; padded
                # first, then escaped, so its width stays stock's.
                ch.send(
                    "%s %s\n" % (terminal.as_typed("%-28s" % state_checks.PERS(victim, ch)), victim.in_room.name)
                )
                break
        if not found:
            handler_game.act("You didn't find any $T.", ch, None, arg, merc.TO_CHAR)
    return


api.register("where", do_where, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
