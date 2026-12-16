"""What KBK changes inside stock's commands, where stock's command asks
(rom24.hooks): so the pack keeps no copy of them.

- What KBK's own C of a command refuses at its top (command_refusal). The
  affects that keep one from typing at all are hooks/sys_handler.py's, and
  are asked first.
- What it refuses once the thing or the person is found (refusal)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, hooks

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living


def _rager_refusal(ch: Living, what: str) -> str | None:
    """KBK act_obj.c do_brandish, do_zap, do_quaff, do_recite: a Rager uses
    no magic items."""
    if api.pack_module("kbk/lib/cabals_helpers.py").of(ch) == "rager" and not ch.is_immortal():
        return "You are a Rager, you don't use such things as %s!" % what
    return None


_MAGIC_ITEMS = {"zap": "wands", "quaff": "potions", "recite": "scrolls"}


@api.hook(api.hooks.command_refusal)
def command_refusal(ch: Living, command: str, position: int, argument: str) -> str | None:
    """The first lines of KBK's do_zap (act_obj.c 2472), do_quaff (2175) and
    do_recite (2280)."""
    if ch.position < position:
        return None  # one asleep is told that first
    if command in _MAGIC_ITEMS:
        return _rager_refusal(ch, _MAGIC_ITEMS[command])
    return None


@api.hook(api.hooks.refusal)
def refusal(ch: Living, deed: hooks.Deed, target: Living | Items | Room | None) -> str | None:
    if deed == "brandish":  # KBK act_obj.c do_brandish 2377
        return _rager_refusal(ch, "staves")
    if deed == "zap":  # KBK act_obj.c do_zap 2498
        restricted = api.pack_module("kbk/commands/cmds_world_obj2.py").is_restricted(ch, target)
        return "This wand was not meant for your use." if restricted else None
    if deed == "transfer":  # KBK act_wiz.c do_transfer 1622: oneself too
        victim = cast("Living", target)
        return "They are too high for you to mess with." if victim.is_pc and victim.level >= ch.level else None
    return None
