from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, instance, merc, nanny
from rom24.flags import WizFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_room import Room

logger = logging.getLogger(__name__)


def do_restore(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_restore: give a character, the room, or (top trust) everyone full hp, mana and
    move, and cure plague, poison, blindness, sleep and curse.
    """
    ch = ctx.ch
    argument = ctx.arg
    junky, arg = game_utils.read_word(argument)
    if not arg or arg == "room":
        # cure room
        for vch_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] a restorer in no room raises AttributeError here, as before: stock do_restore (act_wiz.c 2768) walks the NULL in_room's people
            vch = instance.characters[vch_id]
            vch.affect_strip("plague")
            vch.affect_strip("poison")
            vch.affect_strip("blindness")
            vch.affect_strip("sleep")
            vch.affect_strip("curse")
            vch.hit = vch.max_hit
            vch.mana = vch.max_mana
            vch.move = vch.max_move
            fight.update_pos(vch)
            handler_game.act("$n has restored you.", ch, None, vch, merc.TO_VICT)
        handler_game.wiznet(
            "$N restored room %d."
            % cast(
                "Room", ch.in_room
            ).vnum,  # Room: the people loop above read ch.in_room, which raises AttributeError for None
            ch,
            None,
            WizFlag.RESTORE,
            WizFlag.SECURE,
            ch.trust,
        )
        ch.send("Room restored.\n")
        return
    if ch.trust >= merc.MAX_LEVEL - 1 and arg == "all":
        # cure all
        for d in merc.descriptor_list:
            victim = d.character
            # Stock restores every real d->character. A nanny.CharDummy (the
            # port's password, authenticator and break-connect prompts) is
            # only the login stub, not a character: skip it like a NULL one.
            if victim is None or isinstance(victim, nanny.CharDummy):
                continue
            if victim.is_npc():
                continue
            victim.affect_strip("plague")
            victim.affect_strip("poison")
            victim.affect_strip("blindness")
            victim.affect_strip("sleep")
            victim.affect_strip("curse")
            victim.hit = victim.max_hit
            victim.mana = victim.max_mana
            victim.move = victim.max_move
            fight.update_pos(victim)
            if victim.in_room:
                handler_game.act("$n has restored you.", ch, None, victim, merc.TO_VICT)
        ch.send("All active players restored.\n")
        return
    victim = ch.get_char_world(arg)
    if not victim:
        ch.send("They aren't here.\n")
        return
    victim.affect_strip("plague")
    victim.affect_strip("poison")
    victim.affect_strip("blindness")
    victim.affect_strip("sleep")
    victim.affect_strip("curse")
    victim.hit = victim.max_hit
    victim.mana = victim.max_mana
    victim.move = victim.max_move
    fight.update_pos(victim)
    handler_game.act("$n has restored you.", ch, None, victim, merc.TO_VICT)
    # Stock act_wiz.c 2835-2836: the short description as typed.
    buf = "$N restored %s" % terminal.as_typed(victim.short_descr if victim.is_npc() else victim.name)
    handler_game.wiznet(buf, ch, None, WizFlag.RESTORE, WizFlag.SECURE, ch.trust)
    ch.send("Ok.\n")
    return


api.register("restore", do_restore, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
