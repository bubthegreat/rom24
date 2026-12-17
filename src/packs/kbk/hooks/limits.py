"""Ghostly things, and how many of a limited thing there are.

All that a ghost has is ghostly: only a ghost can have it, and it counts
toward no limit. A limited thing of which every copy is out comes as a ghostly
copy too, and crumbles when a living player kills the mob that has it.
"""

from __future__ import annotations

import functools
import glob
import json
import os
from collections import Counter
from typing import TYPE_CHECKING, Any, cast

from rom24 import (
    api,
    handler_ch,
    handler_game,
    handler_item,
    handler_pc,
    hooks,
    instance,
    merc,
    object_creator,
    settings,
    state_checks,
)

if TYPE_CHECKING:
    from collections.abc import Iterator

    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

CORPSES = (merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC)


def _held(thing: Items) -> Any:  # noqa: ANN401 KBK's section of an object (sections.py)
    return thing.packs["kbk"]


def _with_contents(thing: Items) -> Iterator[Items]:
    yield thing
    for number in thing.inventory:
        yield from _with_contents(instance.items[number])


def _make_ghostly(thing: Items) -> None:
    """For good, with all that is in it."""
    for one in _with_contents(thing):
        if not _held(one).ghostly:
            _held(one).ghostly = True
            one.short_descr = "(Ghostly) " + one.short_descr
            one.description = "(Ghostly) " + one.description


def _now_of_the_living(thing: Items) -> None:
    for one in _with_contents(thing):
        _held(one).held = True


# --- who has it ----------------------------------------------------------------------


@api.hook(api.hooks.carried)
def carried(ch: Living, obj: Items) -> None:
    """Answer carried: mark the object by who now holds it. A permanent ghost makes it ghostly. A living player
    makes it held, and a non-immortal's ghostly object gets a timer of 1. A mob's limited object that a reset
    made beyond its limit becomes ghostly.
    """
    state = api.pack_module("kbk/lib/state.py")
    if state.is_permanent_ghost(ch):
        _make_ghostly(obj)
    elif not ch.is_npc():
        _now_of_the_living(obj)
        if not state_checks.IS_IMMORTAL(ch):
            for one in _with_contents(obj):
                if _held(one).ghostly:
                    one.timer = 1  # no living player keeps one, by whatever way it came
    elif (
        _limit(obj.vnum)
        and not _held(obj).held
        and not obj.extra_flags & api.ExtraFlag.INVENTORY
        and real_copies(obj.vnum) > _limit(obj.vnum)
    ):
        _make_ghostly(obj)  # a reset made one more than there may be


@api.hook(api.hooks.logged_in)
def logged_in(ch: Pc) -> None:
    """What it had before this rule came."""
    for number in ch.inventory:
        carried(ch, instance.items[number])


@api.hook(api.hooks.brought)
def brought(ch: Living, obj: Items) -> None:
    """A ghost's mushroom is for ghosts, and so is the sword that it struck from
    a mob's hand; the living's are theirs."""
    state = api.pack_module("kbk/lib/state.py")
    one = handler_ch.answers_for(ch)
    if one.is_npc() or _held(obj).held:
        return
    if state.is_permanent_ghost(one):
        _make_ghostly(obj)
    else:
        _now_of_the_living(obj)


@api.hook(api.hooks.character_died)
def a_mob_died(victim: Living, killer: Living) -> None:
    """What a ghost's kill leaves is the ghost's, but for what the living had.
    At any other's, ghostly things crumble. A poison kills in the mob's own
    name, so there the last fight tells (ghosts.py)."""
    state = api.pack_module("kbk/lib/state.py")
    if not victim.is_npc():
        return
    ghosts = (
        victim.packs["kbk"].ghosts if killer is victim else state.is_permanent_ghost(handler_ch.answers_for(killer))  # ty: ignore[missing-attribute] a mob has its sections
    )
    if ghosts:
        if victim.gold > 0:  # as the corpse would hold it (fight.make_corpse)
            victim.put(object_creator.create_money(victim.gold, victim.silver))
            victim.gold = victim.silver = 0
        for number in victim.inventory:
            if not any(_held(one).held for one in _with_contents(instance.items[number])):
                _make_ghostly(instance.items[number])
        return
    for number in victim.inventory[:]:
        thing = instance.items[number]
        if _held(thing).ghostly:
            handler_game.act("$p crumbles to dust.", victim, thing, None, merc.TO_ROOM)
            thing.extract()


@api.hook(api.hooks.refusal)
def refusal(ch: Living, deed: hooks.Deed, target: Living | Items | Room | None) -> str | None:
    """Of things. An immortal may do anything, and a mob too."""
    if deed not in ("take", "use", "sacrifice", "sell", "buy", "buy many"):
        return None
    return _refused(ch, deed, cast("Items", target))


def wear_refusal(ch: Living, thing: Items) -> str | None:
    """Why ``ch`` may not wear ``thing``, as refusal's. KBK's answer to the
    engine's may_wear asks it (hooks/sys_world.py)."""
    return _refused(ch, "wear", thing)


def _refused(ch: Living, deed: str, thing: Items) -> str | None:
    state = api.pack_module("kbk/lib/state.py")
    one = handler_ch.answers_for(ch)
    if one.is_npc() or state_checks.IS_IMMORTAL(one):
        return None
    ghost = state.is_permanent_ghost(one)
    ghostly = _held(thing).ghostly
    if deed in ("buy", "buy many"):
        if ghost or not _limit(thing.vnum) or not thing.extra_flags & api.ExtraFlag.INVENTORY:
            return None
        if deed == "buy many":
            return "There are not many of those. Buy them one at a time."
        return "That is sold out." if real_copies(thing.vnum) >= _limit(thing.vnum) else None
    if deed == "sell":
        return "The shopkeeper's hand passes through it." if ghostly else None
    if deed == "sacrifice" and thing.item_type == merc.ITEM_CORPSE_NPC:
        # what lies in it is its killer's
        if any(_held(content).ghostly != ghost for content in _with_contents(thing) if content is not thing):
            return "That kill is not yours to give."
        return None
    if not ghost:
        return "Your hand passes through it." if ghostly else None
    if any(_held(part).held and not _held(part).ghostly for part in _with_contents(thing)):
        return "That belongs to the living."
    if deed == "wear" or ghostly:
        return None
    if _held(thing).cabal:
        return "The dead have no part in cabals."
    if thing.item_type == merc.ITEM_CORPSE_PC or _lies_in_a_corpse(thing):
        return "That belongs to the living."
    return None


def _lies_in_a_corpse(thing: Items) -> bool:
    holder = thing.in_item
    while holder is not None:
        if holder.item_type in CORPSES:
            return True
        holder = holder.in_item
    return False


# --- limits --------------------------------------------------------------------------


def _limit(vnum: int) -> int:
    """How many real ones there may be; 0: any number."""
    index = instance.item_templates.get(vnum)
    return cast("int", _held(index).limit) if index else 0


def real_copies(vnum: int) -> int:
    """In the game, but for what a shop has on its shelf, and in the files of
    the players who are away."""
    here = sum(
        not _held(thing).ghostly and not thing.extra_flags & api.ExtraFlag.INVENTORY
        for number in instance.instances_by_item.get(vnum, ())
        if (thing := instance.items.get(number))
    )
    # One who reads the message of the day has its things in the game already.
    waiting = [d.character for d in merc.descriptor_list if isinstance(d.character, handler_pc.Pc)]
    playing = {player.name.capitalize() for player in (*instance.players.values(), *waiting)}
    return here + sum(
        things[vnum]
        for name, things in _away(settings.PLAYER_DIR).items()
        if things[vnum]
        and name not in playing
        and os.path.isdir(os.path.join(settings.PLAYER_DIR, name[0].lower(), name))
    )


@functools.cache
def _away(player_dir: str) -> dict[str, Counter[int]]:
    """Each player's limited things, as the files have them. Read once, when
    the first reset asks; a player who quits brings its own up to date."""
    found: dict[str, Counter[int]] = {}
    for path in glob.glob(os.path.join(glob.escape(player_dir), "?", "*", "inventory", "*-item.json")):
        try:
            with open(path, encoding="utf-8") as fp:
                row = json.load(fp)
            vnum, ghostly = row["vnum"], row.get("packs", {}).get("kbk", {}).get("ghostly")
        except (OSError, ValueError, KeyError, AttributeError, TypeError):
            continue  # its player's login tells what is wrong with it
        if _limit(vnum) and not ghostly:
            found.setdefault(path.split(os.sep)[-3], Counter())[vnum] += 1
    return found


@api.hook(api.hooks.logged_out)
def leaves(ch: Pc) -> None:
    """On logout, record how many of each limited object the player takes away, not counting ghostly ones."""
    _away(settings.PLAYER_DIR)[ch.name.capitalize()] = Counter(
        one.vnum
        for number in ch.inventory
        for one in _with_contents(instance.items[number])
        if _limit(one.vnum) and not _held(one).ghostly and handler_item.pfile_keeps(ch, one)
    )


@api.hook(api.hooks.may_reset)
def may_reset(template: Items) -> bool | None:
    """For a room or a container (KBK db.c 2360, 2398): none while all are out."""
    return False if _limit(template.vnum) and real_copies(template.vnum) >= _limit(template.vnum) else None
