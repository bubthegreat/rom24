"""KBK's bank (act_info.c do_balance, do_withdraw, do_deposit): gold kept
with a banker (ACT_BANKER, flags/flags.py), in KBK's section of a player
(gold_bank). A mob keeps no account here: the commands do nothing for one."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast

from rom24 import api, game_utils, instance, interp, merc

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

BANKER = api.flag(api.ActFlag, "banker", 1 << 30)  # merc.h ACT_BANKER (flags/flags.py adds it too)


def account(ch: Living) -> Any:  # noqa: ANN401 KBK's section of a player (sections.py)
    """KBK's section of a player, where the bank account is kept."""
    return cast("Pc", ch).packs["kbk"]


def tell(banker: Living, text: str) -> None:
    """The banker's do_tell (KBK's own, when the pack has it)."""
    interp.cmd_table["tell"].do_fun(banker, text)


def banker_here(ch: Living, npc_only: bool) -> Living | None:
    """The first banker in the room. KBK's do_withdraw does not ask that it
    be a mob (``npc_only``)."""
    for number in cast("Room", ch.in_room).people:  # Room: one types a command somewhere
        one = instance.characters[number]
        if (one.is_npc() or not npc_only) and one.act & BANKER:
            return one
    return None


@api.command("balance", pos=merc.POS_RESTING)
def do_balance(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_balance 4199-4221."""
    ch = ctx.ch
    if banker_here(ch, True) is None:
        ch.send("You can't do that here.\n")
        return
    if ch.is_npc():
        return
    bank = account(ch).gold_bank
    ch.send("You have %d gold coins in your account.\n" % bank if bank else "You have no account here!\n")


@api.command("withdraw", pos=merc.POS_RESTING)
def do_withdraw(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_withdraw 4223-4264: a third of it is the fee."""
    ch = ctx.ch
    banker = banker_here(ch, False)
    if banker is None:
        ch.send("You can't do that here.\n")
        return
    arg = ctx.word()
    if not arg or not game_utils.is_number(arg):
        ch.send("Withdraw how much?\n")
        return
    if ch.is_npc():
        return
    amount = game_utils.atoi(arg)
    if amount <= 0:
        tell(banker, "%s Sorry, withdraw how much?" % ch.name)
        return
    charges = game_utils.c_div(amount, 3)
    held = account(ch)
    if held.gold_bank < amount:
        tell(banker, "%s Sorry, we don't give loans." % ch.name)
        return
    held.gold_bank -= amount
    ch.gold += amount - charges
    ch.send("You withdraw %d gold.\n" % amount)
    ch.send("You are charged a fee of %d gold.\n" % charges)


@api.command("deposit", pos=merc.POS_RESTING)
def do_deposit(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_deposit 4266-4301."""
    ch = ctx.ch
    banker = banker_here(ch, True)
    if banker is None:
        ch.send("You can't do that here.\n")
        return
    arg = ctx.word()
    amount = game_utils.atoi(arg)
    if not arg or not game_utils.is_number(arg) or amount <= 0:
        ch.send("Deposit how much?\n")
        return
    if ch.is_npc():
        return
    if ch.gold < amount:
        tell(banker, "%s Sorry, we don't offer loans." % ch.name)
        return
    held = account(ch)
    held.gold_bank += amount
    ch.gold -= amount
    ch.send("You deposit %d gold.\n" % amount)
    ch.send("Your new balance is %d gold.\n" % held.gold_bank)
