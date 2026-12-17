from __future__ import annotations

import enum
import logging

from rom24 import api, flags, game_utils, merc
from rom24.flags import ActFlag

logger = logging.getLogger(__name__)

__author__ = "venom"

# Stock reference: flags.c do_flag. Fields, in stock's exact lookup order,
# each as (field name, victim attribute, flag family, npc_requirement,
# the message for the wrong kind of target):
#   npc_requirement is True/False to require/forbid IS_NPC, or None for
#   fields that apply to both mobs and PCs.
_FIELDS: tuple[tuple[str, str, type[enum.IntFlag], bool | None, str], ...] = (
    ("act", "act", flags.ActFlag, True, "Use plr for PCs.\n"),
    ("plr", "act", flags.PlrFlag, False, "Use act for NPCs.\n"),
    ("aff", "affected_by", flags.AffectFlag, None, ""),
    ("immunity", "imm_flags", flags.ImmFlag, None, ""),
    ("resist", "res_flags", flags.ImmFlag, None, ""),
    ("vuln", "vuln_flags", flags.ImmFlag, None, ""),
    ("form", "form", flags.FormFlag, True, "Form can't be set on PCs.\n"),
    ("parts", "parts", flags.PartFlag, True, "Parts can't be set on PCs.\n"),
    ("comm", "comm", flags.CommFlag, False, "Comm can't be set on NPCs.\n"),
)


def do_flags(ctx: api.CommandCtx) -> None:
    """Stock flags.c do_flag: add (+), remove (-), set (=) or toggle flags on a mob or a player. The flag
    word names which field.
    """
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
    for name, attr, family, npc_required, wrong_target_msg in _FIELDS:
        if not name.startswith(arg3):
            continue
        if npc_required is True and not victim.is_npc():
            ch.send(wrong_target_msg)
            return
        if npc_required is False and victim.is_npc():
            ch.send(wrong_target_msg)
            return
        selected = (attr, family)
        break

    if selected is None:
        ch.send("That's not an acceptable flag.\n")
        return

    attr_name, family = selected

    old = int(getattr(victim, attr_name))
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
        entry = flags.lookup(family, word)
        if entry is None:
            ch.send("That flag doesn't exist!\n")
            return
        marked |= entry

    for entry in flags.names(family).values():
        if not flags.is_settable(entry) and old & entry:
            new |= entry
            continue

        # Stock flags.c 223-239 still sets a marked npc bit that is not set
        # yet, so `flag char <player> plr + npc` would make a Pc read as an
        # NPC (merc.h 1217: PLR_IS_NPC "Don't EVER set"). The port refuses
        # it; the bit stays as it was (Living.is_npc's invariant).
        if attr_name == "act" and entry == ActFlag.NPC:
            continue

        if marked & entry:
            if op in ("=", "+"):
                new |= entry
            elif op == "-":
                new &= ~entry
            else:
                if new & entry:
                    new &= ~entry
                else:
                    new |= entry

    setattr(victim, attr_name, family(new))


api.register("flag", do_flags, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
