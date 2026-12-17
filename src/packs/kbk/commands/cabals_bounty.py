"""KBK bounty.c's commands: ``bounty`` (a price on a player's life) and
``topbounties`` (the ten highest). The book of bounties, the log and the
channel are in hooks/cabals_bounty.py.

A ghost has no part in the cabals (hooks/ghosts.py): it may not place a
bounty, nor have one placed on it.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, merc

if TYPE_CHECKING:
    import types


def _bounty() -> types.ModuleType:
    return api.pack_module("kbk/hooks/cabals_bounty.py")


@api.command("bounty", pos=merc.POS_DEAD, level=0, log=merc.LOG_ALWAYS, show=1)
def do_bounty(ctx: api.CommandCtx) -> None:
    """KBK bounty.c do_bounty 174-223 (interp.c 420)."""
    bounty = _bounty()
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    arg1 = ctx.word()
    arg2 = ctx.word()
    immortal = ch.is_immortal()
    if not arg1 or not arg2 or (not game_utils.is_number(arg2) and not immortal):
        ch.send("Syntax:   bounty <character> <amount>\n")
        ch.send("Places a bounty of the specified amount on the life of the specified character.\n")
        if immortal:
            ch.send("\t\tbounty <character> <clear>\n")
            ch.send("Clears the bounty on the specified character.\n")
        return
    victim = ch.get_char_world(arg1)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if (
        victim.is_npc()
        or cabals.of(ch) == "bounty"
        or ((victim.is_immortal() or cabals.is_heroimm(victim)) and not immortal)
    ):
        ch.send("You can't do that.\n")
        return
    if not immortal and (state.is_permanent_ghost(ch) or state.is_permanent_ghost(victim)):
        ch.send(cabals.GHOST_REFUSAL + "\n")
        return
    theirs = state.char(victim)
    if not game_utils.is_number(arg2) and immortal and arg2 == "clear":
        handler_game.act(
            "The bounty on $N's head has been cleared. (formerly $t gold)",
            ch,
            "%d" % theirs.bounty,
            victim,
            merc.TO_CHAR,
        )
        theirs.bounty = 0
        bounty.forget(state.original_name(victim))
        return
    if not game_utils.is_number(arg2):
        ch.send("Invalid amount.\n")
        return
    amount = int(arg2)
    if amount < 1000:
        ch.send("You must place a bounty of at least 1000 gold coins.\n")
        return
    if amount > ch.gold:
        ch.send("You don't have enough money.\n")
        return
    if victim is ch and not immortal:
        ch.send("Desperate for attention?\n")
        return
    theirs.bounty += amount
    ch.gold -= amount
    handler_game.act("You have placed a bounty of $t gold on $N's head.", ch, arg2, victim, merc.TO_CHAR)
    news = "Someone has placed a bounty of %i gold on the life of %s." % (amount, victim.name)
    bounty.record_bounty(ch, victim, amount)
    bounty.bounty_cb(news)
    bounty.bounty_log(
        "%s places a bounty of %i gold on the life of %s." % (state.original_name(ch), amount, victim.name)
    )


@api.command("topbounties", pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=0)
def do_topbounties(ctx: api.CommandCtx) -> None:
    """KBK bounty.c do_topbounties 145-172 (interp.c 423): ``SELECT * FROM
    bounties ORDER BY amount DESC LIMIT 10``; rows of the same amount keep
    the order they were written in."""
    ch = ctx.ch
    ch.send("      The Top Ten Most Wanted:\n")
    rows = _bounty().book()
    if not rows:
        ch.send("No bounties have been recorded.\n")
        return
    ranked = sorted(rows, key=lambda row: -cast("int", row[0]))[:10]
    for number, row in enumerate(ranked, 1):
        ch.send("%2i) %-15s %d gold\n" % (number, row[2], cast("int", row[0])))
