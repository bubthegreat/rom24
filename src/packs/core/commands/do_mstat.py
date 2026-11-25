from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24 import tables
from rom24 import const
from rom24 import db
from rom24 import game_utils
from rom24 import state_checks
from rom24 import instance
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from types import FunctionType

    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc


def do_mstat(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    _, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Stat whom?\n")
        return
    # Stock act_wiz.c 1539: get_char_world(ch, argument), the whole line.
    victim = ch.get_char_world(argument)
    if not victim:
        ch.send("They aren't here.\n")
        return
    # Stock act_wiz.c 1545-1697 copies the names and descriptions as they
    # are; `string` can set a mob's, so they go in as typed.
    ch.send("Name: %s\n" % terminal.as_typed(victim.name))
    # Stock pIndexData->new_format. Every JSON area mob is new format.
    new_format = victim.is_npc() and getattr(
        instance.npc_templates.get(cast("Npc", victim).vnum), "new_format", True  # Npc: is_npc() on the line above (see Living.is_npc)
    )
    ch.send(
        "Vnum: %d  Format: %s  Race: %s  Group: %d  Sex: %s  Room: %d\n"
        % (
            0 if not victim.is_npc() else cast("Npc", victim).vnum,  # Npc: is_npc() on the line (see Living.is_npc)
            "pc" if not victim.is_npc() else ("new" if new_format else "old"),
            victim.race.name,
            0 if not victim.is_npc() else victim.group,
            tables.sex_table[victim.sex],
            0 if not victim.in_room else victim.in_room.vnum,
        )
    )

    if victim.is_npc():
        # stock pIndexData->count/killed: the template's totals, not this
        # instance's (fight.py increments npc_templates[vnum].killed).
        ch.send(
            "Count: %d  Killed: %d\n"
            % (db.npc_count(cast("Npc", victim).vnum), instance.npc_templates[cast("Npc", victim).vnum].killed)  # Npc: the is_npc() test above (see Living.is_npc)
        )
    ch.send(
        "Str: %d(%d)  Int: %d(%d)  Wis: %d(%d)  Dex: %d(%d)  Con: %d(%d)\n"
        % (
            victim.perm_stat[merc.STAT_STR],
            victim.stat(merc.STAT_STR),
            victim.perm_stat[merc.STAT_INT],
            victim.stat(merc.STAT_INT),
            victim.perm_stat[merc.STAT_WIS],
            victim.stat(merc.STAT_WIS),
            victim.perm_stat[merc.STAT_DEX],
            victim.stat(merc.STAT_DEX),
            victim.perm_stat[merc.STAT_CON],
            victim.stat(merc.STAT_CON),
        )
    )
    ch.send(
        "Hp: %d/%d  Mana: %d/%d  Move: %d/%d  Practices: %d\n"
        % (
            victim.hit,
            victim.max_hit,
            victim.mana,
            victim.max_mana,
            victim.move,
            victim.max_move,
            # Stock act_wiz.c 1584: IS_NPC(ch), the viewer, not the victim. A mob
            # has a practice count too (0 unless mset gave it one).
            0 if ch.is_npc() else getattr(victim, "practice", 0),
        )
    )
    ch.send(
        "Lv: %d  Class: %s  Align: %d  Gold: %ld  Silver: %ld  Exp: %d\n"
        % (
            victim.level,
            "mobile" if victim.is_npc() else victim.guild.name,  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            victim.alignment,
            victim.gold,
            victim.silver,
            victim.exp,
        )
    )
    ch.send(
        "Armor: pierce: %d  bash: %d  slash: %d  magic: %d\n"
        % (
            state_checks.GET_AC(victim, merc.AC_PIERCE),
            state_checks.GET_AC(victim, merc.AC_BASH),
            state_checks.GET_AC(victim, merc.AC_SLASH),
            state_checks.GET_AC(victim, merc.AC_EXOTIC),
        )
    )
    ch.send(
        "Hit: %d  Dam: %d  Saves: %d  Size: %s  Position: %s  Wimpy: %d\n"
        % (
            state_checks.GET_HITROLL(victim),
            state_checks.GET_DAMROLL(victim),
            victim.saving_throw,
            tables.size_table[victim.size],
            tables.position_table[victim.position].name,
            victim.wimpy,
        )
    )
    if victim.is_npc() and new_format:
        ch.send(
            "Damage: %dd%d  Message:  %s\n"
            % (
                cast("Npc", victim).damage[merc.DICE_NUMBER],  # Npc: the is_npc() test above (see Living.is_npc)
                cast("Npc", victim).damage[merc.DICE_TYPE],  # Npc: the is_npc() test above (see Living.is_npc)
                const.attack_table[victim.dam_type].noun,
            )
        )
    ch.send("Fighting: %s\n" % (terminal.as_typed(victim.fighting.name) if victim.fighting else "(none)"))
    if not victim.is_npc():
        ch.send(
            "Thirst: %d  Hunger: %d  Full: %d  Drunk: %d\n"
            % (
                cast("Pc", victim).condition[merc.COND_THIRST],  # Pc: the not is_npc() test above (see Living.is_npc)
                cast("Pc", victim).condition[merc.COND_HUNGER],  # Pc: the not is_npc() test above (see Living.is_npc)
                cast("Pc", victim).condition[merc.COND_FULL],  # Pc: the not is_npc() test above (see Living.is_npc)
                cast("Pc", victim).condition[merc.COND_DRUNK],  # Pc: the not is_npc() test above (see Living.is_npc)
            )
        )
    ch.send(
        "Carry number: %d  Carry weight: %ld\n"
        % (victim.carry_number, game_utils.c_div(state_checks.get_carry_weight(victim), 10))
    )
    if not victim.is_npc():
        ch.send(
            "Age: %d  Played: %d  Last Level: %d  Timer: %d\n"
            % (
                cast("Pc", victim).get_age(),  # Pc: the not is_npc() test above (see Living.is_npc)
                # Stock 1639: current_time, the game clock, not the wall clock.
                game_utils.c_div(int(cast("Pc", victim).played + merc.current_time - cast("Pc", victim).logon), 3600),  # Pc: the not is_npc() test above (see Living.is_npc)
                victim.last_level,
                victim.timer,
            )
        )
    # Stock act_wiz.c 1645-1686: the handler.c *_bit_name helpers. repr() of a Bit
    # names a player's PLR_ bits from the mob flag table, and uses the
    # port's own flag names.
    ch.send("Act: %s\n" % merc.act_bit_name(victim.act))
    if victim.comm:
        ch.send("Comm: %s\n" % merc.comm_bit_name(victim.comm))
    if victim.is_npc() and cast("Npc", victim).off_flags:  # Npc: is_npc() on the line (see Living.is_npc)
        ch.send("Offense: %s\n" % merc.off_bit_name(cast("Npc", victim).off_flags))  # Npc: the is_npc() test above (see Living.is_npc)
    if victim.imm_flags:
        ch.send("Immune: %s\n" % merc.imm_bit_name(victim.imm_flags))
    if victim.res_flags:
        ch.send("Resist: %s\n" % merc.imm_bit_name(victim.res_flags))
    if victim.vuln_flags:
        ch.send("Vulnerable: %s\n" % merc.imm_bit_name(victim.vuln_flags))
    ch.send(
        "Form: %s\nParts: %s\n"
        % (merc.form_bit_name(victim.form), merc.part_bit_name(victim.parts))
    )
    if victim.affected_by:
        ch.send("Affected by %s\n" % merc.affect_bit_name(victim.affected_by))
    ch.send(
        "Master: %s  Leader: %s  Pet: %s\n"
        % (
            terminal.as_typed(instance.characters[victim.master].name) if victim.master else "(none)",
            terminal.as_typed(instance.characters[victim.leader].name) if victim.leader else "(none)",
            terminal.as_typed(instance.characters[victim.pet].name) if victim.pet else "(none)",
        )
    )
    # Stock act_wiz.c 1695-1697 prints the long description as it is: in a
    # stock area it ends in a newline (db.c fread_string keeps it).
    long_descr = victim.long_descr
    ch.send(
        "Short description: %s\nLong  description: %s"
        % (terminal.as_typed(victim.short_descr), terminal.as_typed(long_descr) if long_descr else "(none)\n")
    )
    if victim.is_npc() and cast("Npc", victim).spec_fun is not None:  # Npc: is_npc() on the line (see Living.is_npc)
        ch.send("Mobile has special procedure %s.\n" % cast("FunctionType", cast("Npc", victim).spec_fun).__name__)  # Npc: the is_npc() test above (see Living.is_npc); FunctionType: a mob holds a special.spec_table function, not its name (Npc.spec_fun's note; do_string sets one from the table too), and the test above skipped None

    for paf in victim.affected:
        ch.send(
            "Spell: '%s' modifies %s by %d for %d hours with bits %s, level %d.\n"
            % (
                paf.type,
                merc.affect_loc_name(paf.location),
                paf.modifier,
                paf.duration,
                merc.affect_bit_name(paf.bitvector),
                paf.level,
            )
        )


api.register("mstat", do_mstat, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
