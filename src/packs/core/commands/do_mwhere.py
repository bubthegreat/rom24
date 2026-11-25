import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import comm
from rom24 import handler_game
from rom24 import merc
from rom24 import interp
from rom24 import nanny
from rom24 import instance
from rom24 import game_utils
from rom24.miniboa import terminal


def do_mwhere(ctx):
    ch = ctx.ch
    argument = ctx.arg
    count = 0
    if not argument:
        output = game_utils.Buffer()  # stock act_wiz.c 1941, one add a line (1958)
        # show characters logged
        for d in merc.descriptor_list:
            # Stock nests the "in the body of"/plain line INSIDE this check
            # (act_wiz.c:1942-1960) -- it used to run for every descriptor,
            # printing a line (or crashing on a stale `victim`) for ones
            # that failed the visibility/connected check.
            if (
                d.character
                and d.is_connected(nanny.con_playing)
                and d.character.in_room  # ty: ignore[missing-union-attribute] a playing descriptor's character (con_playing, checked above) is never a CharDummy: it lasts only until the password
                and ch.can_see(d.character)
                and ch.can_see_room(d.character.in_room.instance_id)  # ty: ignore[missing-union-attribute] a playing descriptor's character (con_playing, checked above) is never a CharDummy: it lasts only until the password
            ):
                victim = d.character
                count += 1
                if d.original:
                    output.add(
                        "%3d) %s (in the body of %s) is in %s [[%d]]\n"
                        % (
                            count,
                            d.original.name,
                            terminal.as_typed(victim.short_descr),  # ty: ignore[missing-union-attribute] a playing descriptor's character (con_playing, checked above) is never a CharDummy: it lasts only until the password
                            victim.in_room.name,  # ty: ignore[missing-union-attribute] victim is a playing descriptor's character (con_playing, checked above), never a CharDummy (it lasts only until the password), and the test above found it in a room
                            victim.in_room.vnum,  # ty: ignore[missing-union-attribute] victim is a playing descriptor's character (con_playing, checked above), never a CharDummy (it lasts only until the password), and the test above found it in a room
                        )
                    )
                else:
                    output.add(
                        "%3d) %s is in %s [[%d]]\n"
                        % (count, victim.name, victim.in_room.name, victim.in_room.vnum)  # ty: ignore[missing-union-attribute] victim is a playing descriptor's character (con_playing, checked above), never a CharDummy (it lasts only until the password), and the test above found it in a room
                    )
        comm.page_to_char(output.string, ch)
        return
    found = False
    output = game_utils.Buffer()  # stock act_wiz.c 1968, one add a line (1981)
    # Stock walks char_list, newest first; instance.characters is oldest
    # first.
    for victim in reversed(list(instance.characters.values())):
        if victim.in_room and game_utils.is_name(argument, victim.name):
            found = True
            count += 1
            output.add(
                # Stock act_wiz.c 1976-1980 pads the short description as it
                # is; padded first, then escaped, so its width stays stock's.
                "%3d) [[%5d]] %s [[%5d]] %s\n"
                % (
                    count,
                    0 if not victim.is_npc() else victim.vnum,
                    terminal.as_typed("%-28s" % (victim.short_descr if victim.is_npc() else victim.name)),
                    victim.in_room.vnum,
                    victim.in_room.name,
                )
            )
    if not found:
        handler_game.act("You didn't find any $T.", ch, None, argument, merc.TO_CHAR)
    else:
        comm.page_to_char(output.string, ch)


api.register("mwhere", do_mwhere, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
