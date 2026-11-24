import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import comm
from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24 import state_checks
from rom24 import instance
from rom24.miniboa import terminal


def do_owhere(ctx):
    ch = ctx.ch
    argument = ctx.arg
    found = False
    number = 0
    max_found = 200

    if not argument:
        ch.send("Find what?\n")
        return
    output = game_utils.Buffer()  # stock act_wiz.c 1879, one add a line (1912)
    # Stock walks object_list, newest first (act_wiz.c 1887). The port's
    # instance.items is oldest first.
    for item in reversed(list(instance.items.values())):
        if (
            not ch.can_see_item(item)
            or not game_utils.is_name(argument, item.name)
            or ch.level < item.level
        ):
            continue
        found = True
        number += 1
        # for (in_obj = obj; in_obj->in_obj != NULL; in_obj = in_obj->in_obj)
        in_obj = item
        while in_obj.environment is not None and in_obj.environment.is_item:
            in_obj = in_obj.environment
        # Stock in_obj->carried_by and in_obj->in_room: its own holder only.
        holder = in_obj.environment
        carried_by = holder if holder is not None and holder.is_living else None
        in_room = holder if holder is not None and holder.is_room else None
        if (
            carried_by is not None
            and ch.can_see(carried_by)
            and carried_by.in_room is not None
        ):
            # Stock act_wiz.c 1901-1909 copies the short descriptions and
            # the name as they are: as typed.
            buf = "%3d) %s is carried by %s [[Room %d]]\n" % (
                number,
                terminal.as_typed(item.short_descr),
                terminal.as_typed(state_checks.PERS(carried_by, ch)),
                carried_by.in_room.vnum,
            )
        elif in_room is not None and ch.can_see_room(in_room.instance_id):
            buf = "%3d) %s is in %s [[Room %d]]\n" % (
                number,
                terminal.as_typed(item.short_descr),
                in_room.name,
                in_room.vnum,  # ty: ignore[missing-union-attribute] in_room is a Room here: only a Room sets is_room (the test above)
            )
        else:
            buf = "%3d) %s is somewhere\n" % (number, terminal.as_typed(item.short_descr))
        output.add(buf[0].upper() + buf[1:])
        if number >= max_found:
            break

    if not found:
        ch.send("Nothing like that in heaven or earth.\n")
    else:
        comm.page_to_char(output.string, ch)


api.register("owhere", do_owhere, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
