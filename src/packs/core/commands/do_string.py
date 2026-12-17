from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, merc, special, state_checks, world_classes

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_string(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_string: change a text of a character (name, short, long, desc, title, spec) or of an object.
    A PC's name cannot be changed."""
    ch = ctx.ch
    # Stock act_wiz.c 3709: smash_tilde(argument) first.
    argument = game_utils.smash_tilde(ctx.arg)
    argument, type = game_utils.read_word(argument)
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)
    arg3 = argument.strip()

    if not type or not arg1 or not arg2 or not arg3:
        ch.send("Syntax:\n")
        ch.send("  string char <name> <field> <string>\n")
        ch.send("    fields: name short long desc title spec\n")
        ch.send("  string obj  <name> <field> <string>\n")
        ch.send("    fields: name short long extended\n")
        return
    if "mobile".startswith(type) or "character".startswith(type):
        victim = ch.get_char_world(arg1)
        if not victim:
            ch.send("They aren't here.\n")
            return
        # clear zone for mobs
        victim.zone = None
        # string something
        if "name".startswith(arg2):
            if not victim.is_npc():
                ch.send("Not on PC's.\n")
                return
            victim.name = arg3
            return
        if "description".startswith(arg2):
            victim.description = arg3
            return
        if "short".startswith(arg2):
            victim.short_descr = arg3
            return
        if "long".startswith(arg2):
            victim.long_descr = arg3 + "\n"
            return
        if "title".startswith(arg2):
            if victim.is_npc():
                ch.send("Not on NPC's.\n")
                return
            game_utils.set_title(
                cast("Pc", victim), arg3
            )  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
            return
        if "spec".startswith(arg2):
            if not victim.is_npc():
                ch.send("Not on PC's.\n")
                return
            # Stock assigns before it tests (act_wiz.c 3792): a name that
            # matches no spec fun clears the mob's spec_fun.
            cast("Npc", victim).spec_fun = state_checks.prefix_lookup(
                {name: name for name in special.spec_table}, arg3
            )  # Npc: the is_npc() test above returned for a player (see Living.is_npc)
            if not cast(
                "Npc", victim
            ).spec_fun:  # Npc: the is_npc() test above returned for a player (see Living.is_npc)
                ch.send("No such spec fun.\n")
                return
            return
    if "object".startswith(type):
        # string an obj
        obj = ch.get_item_world(arg1)
        if not obj:
            ch.send("Nothing like that in heaven or earth.\n")
            return
        if "name".startswith(arg2):
            obj.name = arg3
            return
        if "short".startswith(arg2):
            obj.short_descr = arg3
            return
        if "long".startswith(arg2):
            obj.description = arg3
            return
        if "extended".startswith(arg2) or "ed".startswith(arg2):
            argument, arg3 = game_utils.read_word(argument)
            if argument is None:
                ch.send("Syntax: oset <object> ed <keyword> <string>\n")
                return
            argument += "\n"
            ed = world_classes.ExtraDescrData()
            ed.keyword = arg3
            ed.description = argument
            # Stock puts the new one at the head of obj->extra_descr.
            obj.extra_descr.insert(0, ed)
            return
    # echo bad use message
    ch.do_string("")


api.register("string", do_string, pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS, show=1)
