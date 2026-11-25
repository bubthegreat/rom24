from __future__ import annotations

import logging
from typing import cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import game_utils
from rom24 import state_checks
from rom24 import tables
from rom24 import api

__author__ = "venom"

# Stock reference: flags.c do_flag. Fields, in stock's exact lookup order,
# each as (field name, victim attribute, flag table, npc_requirement):
#   npc_requirement is True/False to require/forbid IS_NPC, or None for
#   fields that apply to both mobs and PCs.
_FIELDS = (
    ("act", "act", lambda: tables.act_flags, True, "Use plr for PCs.\n"),
    ("plr", "act", lambda: tables.plr_flags, False, "Use act for NPCs.\n"),
    ("aff", "affected_by", lambda: tables.affect_flags, None, None),
    ("immunity", "imm_flags", lambda: tables.imm_flags, None, None),
    ("resist", "res_flags", lambda: tables.imm_flags, None, None),
    ("vuln", "vuln_flags", lambda: tables.imm_flags, None, None),
    ("form", "form", lambda: tables.form_flags, True, "Form can't be set on PCs.\n"),
    ("parts", "parts", lambda: tables.part_flags, True, "Parts can't be set on PCs.\n"),
    ("comm", "comm", lambda: tables.comm_flags, False, "Comm can't be set on NPCs.\n"),
)


def do_flags(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg

    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)
    argument, arg3 = game_utils.read_word(argument)

    # Stock flags.c 55-58: type = argument[0]; for + - or = one_argument
    # takes that WHOLE word. So "+ holylight" adds holylight, but in
    # "+holylight" the flag goes with the operator and nothing is left
    # ("Which flags do you wish to change?").
    argument = argument.lstrip()
    op = argument[0] if argument else ""
    if op in ("+", "-", "="):
        argument, _word = game_utils.read_word(argument)

    if not arg1:
        ch.send("Syntax:\n")
        ch.send("  flag mob  <name> <field> <flags>\n")
        ch.send("  flag char <name> <field> <flags>\n")
        ch.send("  mob  flags: act,aff,off,imm,res,vuln,form,part\n")
        ch.send("  char flags: plr,comm,aff,imm,res,vuln,\n")
        ch.send("  +: add flag, -: remove flag, = set equal to\n")
        ch.send("  otherwise flag toggles the flags listed.\n")
        return

    if not arg2:
        ch.send("What do you wish to set flags on?\n")
        return

    if not arg3:
        ch.send("You need to specify a flag to set.\n")
        return

    if not argument:
        ch.send("Which flags do you wish to change?\n")
        return

    if "mob".startswith(arg1) or "char".startswith(arg1):
        victim = ch.get_char_world(arg2)
        if not victim:
            ch.send("You can't find them.\n")
            return
    else:
        return

    # Select a flag field. Stock checks str_prefix(arg3, "<field>"): the
    # typed word must be a PREFIX of the field name (so "res" matches
    # "resist", "imm" matches "immunity"), not the other way around.
    selected = None
    for name, attr, table_fn, npc_required, wrong_target_msg in _FIELDS:
        if not name.startswith(arg3):
            continue
        if npc_required is True and not victim.is_npc():
            ch.send(cast("str", wrong_target_msg))  # each field with an npc requirement names its message
            return
        if npc_required is False and victim.is_npc():
            ch.send(cast("str", wrong_target_msg))  # each field with an npc requirement names its message
            return
        selected = (attr, table_fn())
        break

    if selected is None:
        ch.send("That's not an acceptable flag.\n")
        return

    attr_name, flag_table = selected

    flag_obj = getattr(victim, attr_name)
    old = flag_obj.bits
    victim.zone = None

    new = old if op != "=" else 0

    # Mark the words: each one must prefix-match a name in the chosen
    # table (stock flag_lookup -> str_prefix(word, flag_name)).
    marked = 0
    remaining = argument
    while remaining:
        remaining, word = game_utils.read_word(remaining)
        if not word:
            break
        entry = state_checks.prefix_lookup(flag_table, word)
        if entry is None:
            ch.send("That flag doesn't exist!\n")
            return
        marked |= entry.bit

    for entry in flag_table.values():
        if not entry.settable and (old & entry.bit):
            new |= entry.bit
            continue

        # Stock flags.c 223-239 still sets a marked npc bit that is not set
        # yet, so `flag char <player> plr + npc` would make a Pc read as an
        # NPC (merc.h 1217: PLR_IS_NPC "Don't EVER set"). The port refuses
        # it; the bit stays as it was (Living.is_npc's invariant).
        if not entry.settable and attr_name == "act" and entry.bit == merc.ACT_IS_NPC:
            continue

        if marked & entry.bit:
            if op in ("=", "+"):
                new |= entry.bit
            elif op == "-":
                new &= ~entry.bit
            else:
                if new & entry.bit:
                    new &= ~entry.bit
                else:
                    new |= entry.bit

    flag_obj.bits = new


api.register("flag", do_flags, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
