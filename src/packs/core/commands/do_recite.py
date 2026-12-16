from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import hooks
from rom24 import prog_triggers
from rom24 import game_utils
from rom24 import handler_game
from rom24 import handler_magic

if TYPE_CHECKING:
    from rom24.handler_pc import Pc


def do_recite(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)
    scroll = ch.get_item_carry(arg1, ch)
    if not scroll:
        ch.send("You do not have that scroll.\n")
        return
    if scroll.item_type != merc.ITEM_SCROLL:
        ch.send("You can recite only scrolls.\n")
        return
    if ch.level < hooks.level_to_use(scroll):
        ch.send("This scroll is too complex for you to comprehend.\n")
        return
    if hooks.refused(ch, "recite", scroll):
        return
    obj = None
    victim = None
    if not arg2:
        victim = ch
    else:
        # Stock act_obj.c do_recite 1920-1925: `(victim = get_char_room())
        # == NULL && (obj = get_obj_here()) == NULL`; a character match
        # leaves obj NULL.
        victim = ch.get_char_room(arg2)
        if victim is None:
            obj = ch.get_item_here(arg2)
        if not victim and not obj:
            ch.send("You can't find it.\n")
            return

    handler_game.act("$n recites $p.", ch, scroll, None, merc.TO_ROOM)
    handler_game.act("You recite $p.", ch, scroll, None, merc.TO_CHAR)
    if prog_triggers.fire_object("recite", scroll, ch, arg2, victim):
        return

    if game_utils.number_percent() >= 20 + game_utils.c_div(ch.get_skill("scrolls") * 4, 5):
        ch.send("You mispronounce a syllable.\n")
        if ch.is_pc:
            cast("Pc", ch).check_improve("scrolls", False, 2)  # Pc: is_pc above (see Living.is_npc)
    else:
        handler_magic.obj_cast_spell(cast("str", scroll.value[1]), cast("int", scroll.value[0]), ch, victim, obj)  # a scroll (item type tested above): value[1] is a spell name ("" for none), value[0] its level, a number
        handler_magic.obj_cast_spell(cast("str", scroll.value[2]), cast("int", scroll.value[0]), ch, victim, obj)  # a scroll (item type tested above): value[2] is a spell name ("" for none), value[0] its level, a number
        handler_magic.obj_cast_spell(cast("str", scroll.value[3]), cast("int", scroll.value[0]), ch, victim, obj)  # a scroll (item type tested above): value[3] is a spell name ("" for none), value[0] its level, a number
        if ch.is_pc:
            cast("Pc", ch).check_improve("scrolls", True, 2)  # Pc: is_pc above (see Living.is_npc)
    scroll.extract()
    return


api.register("recite", do_recite, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
