"""What KBK changes inside stock's commands, where stock's command asks
(rom24.hooks): so the pack keeps no copy of them.

- What KBK's own C of a command refuses at its top (command_refusal). The
  affects that keep one from typing at all are hooks/sys_handler.py's, and
  are asked first.
- What it refuses once the thing or the person is found (refusal)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, hooks, instance, merc, prog_triggers, state_checks

if TYPE_CHECKING:
    from rom24.const import skill_type
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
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
    """KBK's refusals of a deed: the words that stop it, or None to let it go on.
    Covers brandish, quaff, recite, zap, drop, put, remove, transfer, rest, sit, sleep, kill and wake."""
    if deed == "brandish":  # KBK act_obj.c do_brandish 2368-2388: a thing with a prog of its own comes first
        own = ("object brandish", cast("Items", target).vnum) in prog_triggers.PROGS.table
        return None if own else _rager_refusal(ch, "staves")
    if deed in ("quaff", "recite"):  # KBK act_obj.c 2199, 2302
        return "You're too busy fighting to %s." % deed if ch.fighting is not None else None
    if deed == "zap":  # KBK act_obj.c do_zap 2498
        restricted = api.pack_module("kbk/commands/cmds_world_obj2.py").is_restricted(ch, target)
        return "This wand was not meant for your use." if restricted else None
    if deed in ("drop", "put", "remove"):
        return _letting_go_refusal(ch, deed, cast("Items", target))
    if deed == "transfer":  # KBK act_wiz.c do_transfer 1622: oneself too
        victim = cast("Living", target)
        return "They are too high for you to mess with." if victim.is_pc and victim.level >= ch.level else None
    if deed in ("rest", "sit", "sleep"):  # KBK act_move.c 1574, 1725, 1906
        return "No way! You are still bloodthirsty!" if target is None and ch.is_affected("bloodthirst") else None
    if deed == "kill":  # KBK fight.c do_kill 5655: before "You hit yourself."
        return "You must MURDER a player." if cast("Living", target).is_pc else None
    if deed == "wake":
        return _wake_refusal(ch, cast("Living", target))
    return None


def _letting_go_refusal(ch: Living, deed: str, item: Items) -> str | None:
    """KBK act_obj.c do_drop 655, do_put 491-501 and do_remove 2060-2067."""
    if deed == "remove":
        if ch.is_affected("unholy affinity") and state_checks.affect_find(item.affected, "unholy bless"):
            return "You can't bear to let it out of your hand!"
        return "You can't remove a tattoo!" if item.equipped_to == "brand" and not ch.is_immortal() else None
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    if deed == "drop":
        return "You cannot drop a cabal item." if cabals.is_cabal_item(item) else None
    index = instance.item_templates.get(item.vnum)  # obj->pIndexData->limtotal
    limited = index is not None and cast("int", index.packs["kbk"].limit) > 0
    # KBK ends the line with "\n\t", a slip for "\n\r".
    return "That item is too powerful to be contained." if limited or cabals.is_cabal_item(item) else None


def _wake_refusal(ch: Living, sleeper: Living) -> str | None:
    """KBK act_move.c do_stand 1490 (and 1622, 1772): more than the spell
    keeps one asleep. do_wake 2009 asks if the waker, not the sleeper, is
    blackjacked; so does this."""
    if ch is sleeper:
        held = any(ch.is_affected(name) for name in ("blackjack", "pummel", "healing sleep"))
        return "You can't wake up!" if held else None
    return "You can't wake %s!" % ("it", "him", "her")[sleeper.sex] if ch.is_affected("blackjack") else None


@api.hook(api.hooks.level_to_use)
def level_to_use(item: Items) -> int | None:
    """KBK act_obj.c do_quaff 2167-2205: no level for a potion."""
    return 0 if item.item_type == merc.ITEM_POTION else None


@api.hook(api.hooks.may_join_fight)
def may_join_fight(ch: Living, victim: Living, foe: Living | None) -> bool:
    """KBK fight.c do_kill 5637-5686: no rule against stealing a kill."""
    return True


@api.hook(api.hooks.recall_room)
def recall_room(ch: Living) -> int | None:
    """KBK hometown_table[ch->hometown].recall (stock's temple for no town)."""
    towns = api.pack_module("kbk/lib/creation_helpers.py").HOMETOWNS
    town = cast("int", api.pack_module("kbk/lib/state.py").char(ch).hometown)
    return cast("int", towns[town].recall) if 0 <= town < len(towns) else None


@api.hook(api.hooks.mana_cost)
def mana_cost(ch: Living, skill: skill_type) -> int:
    """KBK magic.c do_cast 532-563 (lib/magic.py). What a ring of wizardry
    takes off, and what a garbled prayer adds, is do_cast's and do_commune's."""
    return cast("int", api.pack_module("kbk/lib/magic.py").mana_cost(ch, skill))


@api.hook(api.hooks.wakes)
def break_camp(ch: Living, position: int, furniture: Items | None) -> None:
    """KBK act_move.c do_stand 1499-1503 and do_rest 1630-1634: one who wakes
    on the ground, and does not just sit up, breaks its camp."""
    if furniture is None and position != merc.POS_SITTING and ch.is_affected("camp"):
        ch.send("You break camp feeling more refreshed.\n")
        ch.affect_strip("camp")


@api.hook(api.hooks.looks_on_waking)
def looks_on_waking(ch: Living) -> bool:
    """KBK act_move.c do_stand 1489-1524: it does not."""
    return False


@api.hook(api.hooks.quits)
def quits(ch: Pc) -> bool:
    """KBK act_comm.c do_quit_new with autoq: every quit that the game makes.
    (One's own is KBK's command, which asks more: cmds_info_comm_misc.py.)"""
    api.pack_module("kbk/commands/cmds_info_comm_misc.py").quit_new(ch, autoq=True)
    return True
