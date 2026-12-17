"""KBK's induction into a cabal (act_wiz.c do_induct): a cabal's leader or an
immortal puts a player in a cabal, which gives the cabal's group of skills
(const.c group_table "ancient", "knight", ...) at 70%, or takes one out.

Left out: log_naughty (KBK writes nothing for its type 5) and
updatePlayerDb (KBK's database of players: the engine saves the player).
A ghost has no part in cabals: it is not inducted.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, handler_game, merc, state_checks

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.living import Living


@api.command("induct", pos=merc.POS_DEAD, log=merc.LOG_ALWAYS)
def do_induct(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c do_induct 485-717."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_npc():
        return
    arg1, arg2 = ctx.word(), ctx.word()
    if ch.level < 56 and not cabals.is_leader(ch):
        ch.send("Huh?\n")
        return
    if not arg1 or not arg2:
        _syntax(ch)
        return
    victim = ch.get_char_world(arg1)
    if victim is None:
        ch.send("They aren't playing.\n")
        return
    if victim.is_npc():
        ch.send("Mobs can't be inducted into Cabals.\n")
        return
    if extra.prefix(arg2, "empire"):
        ch.send("Use the EMPIRE command.\n")
        return
    if extra.prefix(arg2, "none"):
        _uninduct(ch, cast("Pc", victim))
        return
    if cabals.of(victim):
        ch.send("That person is already in a cabal!\n")
        return
    cabal = cabals.lookup(arg2)
    if not cabal:
        ch.send("No such cabal exists.\n")
        return
    if cabal != cabals.of(ch) and ch.trust < 56:
        ch.send("You may only induct into the cabal which you belong.\n")
        return
    if victim.act & state.flag(api.PlrFlag, "moron") and not state_checks.IS_IMMORTAL(ch):
        ch.send("Are you sure?\n")
        return
    if not cabals.row(cabal).induct and ch.trust < 60:
        ch.send("That cabal is CLOSED.\n")
        return
    if state.is_permanent_ghost(victim):
        ch.send(cabals.GHOST_REFUSAL + "\n")
        return
    restriction = cabals.RESTRICTIONS[cabals.number(cabal)]
    align = cabals.ALIGN_E if victim.alignment < 0 else cabals.ALIGN_N if victim.alignment == 0 else cabals.ALIGN_G
    if not restriction.align & align and not state_checks.IS_IMMORTAL(victim):
        ch.send("That cabal does not accept %s characters.\n" % {1: "good", 2: "neutral", 4: "evil"}[align])
        return
    ethos = state.char(victim).ethos
    kind = cabals.ETHOS_C if ethos < 0 else cabals.ETHOS_N if ethos == 0 else cabals.ETHOS_L
    if not restriction.ethos & kind and not state_checks.IS_IMMORTAL(victim):
        ch.send("That cabal does not accept %s characters.\n" % {1: "lawful", 2: "neutral", 4: "chaotic"}[kind])
        return
    _induct(ch, cast("Pc", victim), cabal)


def _syntax(ch: Living) -> None:
    """KBK act_wiz.c 508-541: the cabals and, for an immortal, their members."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    if ch.trust > 55:
        ch.send("INDUCT:   Members / Max:\n")
        ch.send("--------------------------\n")
        for row in cabals.CABALS[1:]:
            most = str(row.max_members) if row.max_members != 1 else "none"
            ch.send("%-12s %-4d / %s\n" % (row.name.capitalize(), cabals.members(row.name), most))
        ch.send("--------------------------\n")
        ch.send("Syntax: induct <char> <cabal name>\n")
        return
    ch.send("Syntax: induct <char> <cabal name>\n")
    ch.send("Valid Cabals are: ")
    for row in cabals.CABALS[1:-1]:
        ch.send("%s, " % row.name)
    ch.send("%s.\n" % cabals.CABALS[-1].name)
    if cabals.of(ch) and cabals.is_leader(ch):
        ch.send("There are %d people in your cabal.\n" % cabals.members(cabals.of(ch)))


def _uninduct(ch: Living, victim: Pc) -> None:
    """KBK act_wiz.c 553-603: out of a cabal, by its leader or an immortal."""
    wiz = api.pack_module("kbk/lib/wiz_helpers.py")
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    if cabals.of(ch) != cabals.of(victim) and ch.level < 56:
        ch.send("You have no power over that person's affiliations!\n")
        return
    cabal = cabals.of(victim)
    if not cabal:
        ch.send("They are already not in a cabal.\n")
        return
    if victim is not ch:
        ch.send("They are now homeless!\n")
    victim.send("You are now homeless!\n")
    cabals.easy_uninduct(victim)
    line = "AUTO: Uninducted from %s by %s.\n" % (cabal.capitalize(), state.original_name(ch))
    if not state_checks.IS_IMMORTAL(victim):
        wiz.add_history(None, victim, line)


def _induct(ch: Living, victim: Pc, cabal: str) -> None:
    """KBK act_wiz.c 686-716: the news, the cabal's skills, the knights' and
    the hunters' titles."""
    wiz = api.pack_module("kbk/lib/wiz_helpers.py")
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    row = cabals.row(cabal)
    told = "%s has been inducted into the %s." % (victim.name, row.long_name)
    handler_game.act(told, victim, None, ch, merc.TO_NOTVICT)
    ch.send(told + "\n")
    victim.send("You have been inducted into the %s.\n" % row.long_name)
    # KBK's group_remove of row 0's empty name finds nothing: left out.
    cabals.set_cabal(victim, cabal)
    line = "AUTO: Inducted into %s by %s.\n" % (cabal.capitalize(), state.original_name(ch))
    if not state_checks.IS_IMMORTAL(victim):
        wiz.add_history(None, victim, line)
    cabals.give_powers(victim, cabal)
    if cabal == "knight":
        state.set_extitle(victim, ", Knight of Thera")
    if cabal == "bounty":
        state.set_extitle(victim, ", Neophyte Hunter")
