from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, instance, merc, state_checks
from rom24.flags import ActFlag

if TYPE_CHECKING:
    from rom24.const import SpellFun

logger = logging.getLogger(__name__)


def do_heal(ctx: api.CommandCtx) -> None:
    """Stock healer.c do_heal: buy a spell from the first healer mob in the room.
    With no argument it lists the prices. Costs are in silver. The healer casts the spell on the buyer."""
    ch = ctx.ch
    argument = ctx.arg
    # check for healer. Stock healer.c do_heal: `for (mob = ch->in_room->
    # people; mob; mob = mob->next_in_room) if (IS_NPC(mob) && IS_SET(mob
    # ->act, ACT_IS_HEALER)) break;` -- the FIRST healer in room order
    # (room.people is newest-first since Task 2). The port had no break,
    # so it kept the LAST healer instead.
    mob = None
    for mob_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock do_heal (healer.c 50) walks the NULL in_room's people
        healer = instance.characters[mob_id]
        if healer.is_npc() and healer.act & ActFlag.HEALER:
            mob = healer
            break
    if not mob:
        ch.send("You can't do that here.\n")
        return
    argument, arg = game_utils.read_word(argument)
    if not arg:
        # display price list: stock healer.c 67-78, tabs and all
        handler_game.act(
            "$N says 'I offer the following spells:'", ch, None, mob, merc.TO_CHAR
        )
        ch.send("  light: cure light wounds      10 gold\n")
        ch.send("  serious: cure serious wounds  15 gold\n")
        ch.send("  critic: cure critical wounds  25 gold\n")
        ch.send("  heal: healing spell\t      50 gold\n")
        ch.send("  blind: cure blindness         20 gold\n")
        ch.send("  disease: cure disease         15 gold\n")
        ch.send("  poison:  cure poison\t      25 gold\n")
        ch.send("  uncurse: remove curse\t      50 gold\n")
        ch.send("  refresh: restore movement      5 gold\n")
        ch.send("  mana:  restore mana\t      10 gold\n")
        ch.send(" Type heal <type> to be healed.\n")
        return
    spell = None
    sn = None
    words = None
    cost = 0
    if "light".startswith(arg):
        sn = const.skill_table["cure light"]
        spell = sn.spell_fun
        words = "judicandus dies"
        cost = 1000
    elif "serious".startswith(arg):
        sn = const.skill_table["cure serious"]
        spell = sn.spell_fun
        words = "judicandus gzfuajg"
        cost = 1600
    elif "critical".startswith(arg):
        sn = const.skill_table["cure critical"]
        spell = sn.spell_fun
        words = "judicandus qfuhuqar"
        cost = 2500
    elif "heal".startswith(arg):
        sn = const.skill_table["heal"]
        spell = sn.spell_fun
        words = "pzar"
        cost = 5000
    elif "blindness".startswith(arg):
        sn = const.skill_table["cure blindness"]
        spell = sn.spell_fun
        words = "judicandus noselacri"
        cost = 2000
    elif "disease".startswith(arg):
        sn = const.skill_table["cure disease"]
        spell = sn.spell_fun
        words = "judicandus eugzagz"
        cost = 1500
    elif "poison".startswith(arg):
        sn = const.skill_table["cure poison"]
        spell = sn.spell_fun
        words = "judicandus sausabru"
        cost = 2500
    elif "uncurse".startswith(arg) or "curse".startswith(arg):
        sn = const.skill_table["remove curse"]
        spell = sn.spell_fun
        words = "candussido judifgz"
        cost = 5000
    elif "mana".startswith(arg) or "energize".startswith(arg):
        spell = None
        sn = None
        words = "energizer"
        cost = 1000
    elif "refresh".startswith(arg) or "moves".startswith(arg):
        sn = const.skill_table["refresh"]
        spell = sn.spell_fun
        words = "candusima"
        cost = 500
    else:
        handler_game.act(
            "$N says 'Type 'heal' for a list of spells.'", ch, None, mob, merc.TO_CHAR
        )
        return
    if cost > (ch.gold * 100 + ch.silver):
        handler_game.act(
            "$N says 'You do not have enough gold for my services.'",
            ch,
            None,
            mob,
            merc.TO_CHAR,
        )
        return
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE, "healer")

    ch.deduct_cost(cost)
    mob.gold += game_utils.c_div(cost, 100)
    mob.silver += cost % 100
    handler_game.act("$n utters the words '$T'.", mob, None, words, merc.TO_ROOM)

    if spell is None:  # restore mana trap... kinda hackish... kinda?
        ch.mana += game_utils.dice(2, 8) + game_utils.c_div(mob.level, 3)
        ch.mana = min(ch.mana, ch.max_mana)
        ch.send("A warm glow passes through you.\n")
        return
    # Stock healer.c 192-193: if (sn == -1) return. The port's no-skill
    # value is None, not -1.
    if sn is None:
        return
    cast("SpellFun", spell)(sn.name, mob.level, mob, ch, merc.TARGET_CHAR)  # SpellFun: each choice above takes a cure or refresh spell's spell_fun (a real spell); mana returned above


api.register("heal", do_heal, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
