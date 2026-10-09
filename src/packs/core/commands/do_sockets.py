import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import comm
from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24 import nanny

# Stock CON_* values (merc.h). The port represents a descriptor's connected
# state as a bound nanny.con_* method rather than an int; this maps the
# underlying function back to stock's number for display. con_get_timecode
# has no stock equivalent (a port addition), so it gets the next free slot.
_CON_STATE_NUMBERS = {
    nanny.con_playing: 0,
    nanny.con_get_name: 1,
    nanny.con_get_old_password: 2,
    nanny.con_confirm_new_name: 3,
    nanny.con_get_new_password: 4,
    nanny.con_confirm_new_password: 5,
    nanny.con_get_new_race: 6,
    nanny.con_get_new_sex: 7,
    nanny.con_get_new_class: 8,
    nanny.con_get_alignment: 9,
    nanny.con_default_choice: 10,
    nanny.con_gen_groups: 11,
    nanny.con_pick_weapon: 12,
    nanny.con_read_imotd: 13,
    nanny.con_read_motd: 14,
    nanny.con_break_connect: 15,
    nanny.con_get_timecode: 16,
}


def _connected_number(d):
    func = getattr(d.connected, "__func__", d.connected)
    return _CON_STATE_NUMBERS.get(func, -1)


def do_sockets(ctx):
    ch = ctx.ch
    argument = ctx.arg
    _, arg = game_utils.read_word(argument)
    count = 0
    lines = []
    for d in merc.descriptor_list:
        # Stock act_wiz.c do_sockets: d->character != NULL && can_see(ch,
        # d->character) && name filter. Stock's d->character is always the
        # fully loaded CHAR_DATA (load_char_obj runs at CON_GET_NAME), so
        # can_see() always applies. The port loads the pfile only after the
        # password; before then d.character is a nanny.CharDummy with a
        # name but no visibility fields (no invis_level, no is_npc()). It
        # still has a name at any connected state, so it is listed like any
        # other character; only the can_see() test is skipped for it.
        is_dummy = isinstance(d.character, nanny.CharDummy)
        if d.character is not None and (is_dummy or ch.can_see(d.character)) and (
            not arg
            or game_utils.is_name(arg, d.character.name)
            or (d.original and game_utils.is_name(arg, d.original.name))
        ):
            count += 1
            name = (
                d.original.name
                if d.original
                else d.character.name
                if d.character
                else "(none)"
            )
            # Stock: [%3d %2d] %s@%s -- d->descriptor, d->connected. The
            # port's descriptor number is the real socket file descriptor
            # (d.fileno), the same one `disconnect <n>` compares against.
            lines.append(
                "[%3d %2d] %s@%s\n"
                % (d.fileno, _connected_number(d), name, d.host)
            )
    if count == 0:
        ch.send("No one by that name is connected.\n")
        return
    lines.append("%d user%s\n" % (count, "" if count == 1 else "s"))
    comm.page_to_char("".join(lines), ch)
    return


api.register("sockets", do_sockets, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_NORMAL, show=1)
