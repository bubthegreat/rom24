"""KBK's cabals at a login (comm.c 2640-2664): a cabal's item one carries
goes back, and the cabal's guardian tells the cabal (announce_login).

A ghost has no part in cabals (docs/superpowers/specs/2026-12-12-kbk-ghosts-design.md,
"It leaves its cabal"). When one becomes a permanent ghost (hooks/ghosts.py)
it leaves its cabal, as KBK's easy_uninduct (morecabal.c 46-70) takes one
out: its cabal's skills go too."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from rom24 import api, instance

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.living import Living


def _leave(ch: Living) -> None:
    wiz = api.pack_module("kbk/lib/wiz_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    if ch.is_npc() or not state.is_permanent_ghost(ch) or not cabals.of(ch):
        return
    cabal = cabals.of(ch)
    cabals.easy_uninduct(ch)
    wiz.add_history(None, ch, "AUTO: Left %s as a ghost.\n" % cabal.capitalize())
    ch.send("You are now homeless! %s\n" % cabals.GHOST_REFUSAL)


@api.hook(api.hooks.corpse_made)
def ghost_leaves_cabal(dead: Living, corpse: Items) -> None:
    """The death that made a ghost."""
    _leave(dead)


@api.hook(api.hooks.logged_in)
def cabal_login(ch: Pc) -> None:
    """KBK comm.c 2640-2664: no cabal item comes back with a player (KBK
    extracts it), and the cabal hears of its member. A ghost saved in a
    cabal leaves it."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    for number in list(ch.inventory):
        item = instance.items.get(number)
        if item is not None and cabals.is_cabal_item(item):
            item.extract()
    _leave(ch)
    cabals.announce(ch, False)


@api.hook(api.hooks.pulse)
def ghosts_leave(kind: Literal["area", "mobile", "violence", "tick"]) -> None:
    """At each tick: a ghost made by an immortal's word (`ghost <name> yes`)."""
    if kind == "tick":
        for ch in list(instance.players.values()):
            _leave(ch)


@api.hook(api.hooks.boot_finished)
def cabal_items_back(port: int, areas: int, seconds: float) -> None:
    """KBK db.c boot_db 1079: after the first reset of the areas, the cabal
    items are where they were (lib/cabals_helpers.py load_cabal_items)."""
    api.pack_module("kbk/lib/cabals_helpers.py").load_cabal_items()
