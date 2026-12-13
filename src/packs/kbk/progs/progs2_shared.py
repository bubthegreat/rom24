"""KBK's progs that more than one area names (KBK iprog.c, mprog.c): the
guardians of the cabals and their items, a healing object, a paladin.

The cabals are not here yet. A character's cabal is kept (sections.py
``cabal``), so the guardians know their own; the cabal channel is KBK's
``cb``, which tells that it does not work yet, and where the cabal items
are is not saved (lib/progs2_helpers.py save_cabal_items)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, handler_magic, instance, merc

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.living import Living
    from rom24.prog_context import Ctx

act = handler_game.act

# The mobs and objects whose rows name these progs.
OUTER_GUARDIANS = (3803, 4503, 4523, 5710, 5803, 8101, 8803, 8902, 9901)
INNER_GUARDIANS = (3800, 4501, 4521, 5700, 5800, 8103, 8800, 8804, 8903, 9902)
CABAL_ITEMS = (3801, 4502, 4521, 5701, 5801, 8101, 8800, 8900, 9902)
CURE_CRITICAL = (1226, 3814, 8801, 11454)
PALADINS = (10113, 23101)

# KBK mprog.c 333-367: the way an outer guardian keeps shut, by its cabal (west for any other).
BLOCKED = {
    "rager": merc.DIR_WEST,
    "knight": merc.DIR_NORTH,
    "arcana": merc.DIR_NORTH,
    "outlaw": merc.DIR_NORTH,
    "empire": merc.DIR_NORTH,
    "ancient": merc.DIR_SOUTH,
    "bounty": merc.DIR_SOUTH,
    "sylvan": merc.DIR_NORTH,
    "enforcer": merc.DIR_WEST,
}


def _kbk() -> ModuleType:
    """KBK's prog helpers (lib/progs_helpers.py), as loaded now."""
    return api.pack_module("kbk/lib/progs_helpers.py")


def _cabals() -> ModuleType:
    """The cabals' tables and helpers (lib/progs2_helpers.py), as loaded now."""
    return api.pack_module("kbk/lib/progs2_helpers.py")


def _state() -> ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _carried(ch: Living) -> list[Items]:
    """What one carries, as its list is now (KBK walks next_content)."""
    return [instance.items[number] for number in ch.inventory[:] if number in instance.items]


def _leader(ch: Living) -> Living:
    """KBK ``if (IS_NPC(killer) && killer->leader != NULL) killer = killer->leader``."""
    if ch.is_npc() and ch.leader is not None and ch.leader in instance.characters:
        return instance.characters[ch.leader]
    return ch


def _hand_over(obj: Items, frm: Living, to: Living) -> None:
    """KBK obj_from_char, then obj_to_char."""
    frm.get(obj)
    to.put(obj)


def greet_prog_outer_guardian(ctx: Ctx) -> None:
    """KBK mprog.c 196-202: a guardian greets one of its own cabal."""
    mob, ch = cast("Npc", ctx.mob), cast("Living", ctx.actor)
    if ch.is_npc() or ch.invis_level > merc.LEVEL_HERO - 1:
        return
    cabals = _cabals()
    if cabals.cabal(mob) == cabals.cabal(ch) and cabals.cabal(ch) in cabals.CABALS:
        _kbk().command(mob, "say", cabals.ENTRY_GREETINGS[cabals.CABALS.index(cabals.cabal(ch))])


def attack_prog_outer_guardian(ctx: Ctx) -> None:
    """KBK mprog.c 204-217: a guardian cries out when a player attacks it.
    KBK's ch->ghost is a ghost's time after a death, which the guardian ends;
    a ghost here is the pack's for good (hooks/ghosts.py), which no mob ends,
    so it is told and healed but stays a ghost."""
    mob, attacker = cast("Npc", ctx.mob), cast("Living", ctx.actor)
    if attacker.is_npc():
        return
    buf = "Intruder! Intruder! %s is raiding the cabal!" % _state().original_name(attacker)
    if _kbk().is_ghost(attacker):
        _kbk().command(mob, "say", "Ghosts aren't allowed in here!")
        attacker.hit = int(attacker.max_hit * 0.75)
    _kbk().command(mob, "cb", buf)


def greet_prog_inner_guardian(ctx: Ctx) -> None:
    """KBK mprog.c 219-231: the cabal's own guardian attacks one not of it."""
    mob, ch = cast("Npc", ctx.mob), cast("Living", ctx.actor)
    if ch.is_npc() or ch.is_immortal():
        return
    cabals = _cabals()
    if cabals.cabal(ch) == cabals.cabal(mob):
        return
    _kbk().command(mob, "cb", "Intruder! Intruder! %s is raiding the cabal!" % _state().original_name(ch))
    fight.multi_hit(mob, ch, merc.TYPE_UNDEFINED)
    if ch.fighting is not mob:
        fight.set_fighting(ch, mob)


def death_prog_outer_guardian(ctx: Ctx) -> bool:
    """KBK mprog.c 233-284: as an outer guardian falls, its killer's cabal
    item, if the inner guardian holds it, goes home, and the killer's group
    earns 3 quest credits."""
    mob, killer = cast("Npc", ctx.mob), cast("Living", ctx.actor)
    cabals = _cabals()
    inner = cabals.cabal_guardian(cabals.cabal(mob))
    _kbk().command(mob, "cb", "Alas, my life has come to an end.")
    if inner is None:
        return False
    for obj in _carried(inner):
        if not cabals.is_cabal_item(obj):
            continue
        killer = _leader(killer)
        home = cabals.object_cabal(obj)
        if home == cabals.cabal(killer) and cabals.cabal(mob) != cabals.cabal(killer):
            guardian = cabals.cabal_guardian(home)
            if guardian is not None:
                buf = "As %s falls, %s returns to %s!" % (mob.short_descr, obj.short_descr, guardian.short_descr)
                for wch in reversed(list(instance.characters.values())):
                    if not wch.is_npc() and wch.is_same_group(killer):
                        wch.send("You are rewarded 3 quest credits for this retrieval!\n")
                        _state().char(wch).quest_credits += 3
                _hand_over(obj, inner, guardian)
                act(buf, mob, None, None, merc.TO_ALL)
                cabals.cabal_shudder(home)
        cabals.save_cabal_items()
    return False


def death_prog_inner_guardian(ctx: Ctx) -> bool:
    """KBK mprog.c 286-327: as an inner guardian falls, each cabal item it
    holds goes home, or, its own or one with no guardian, to the killer."""
    mob, killer = cast("Npc", ctx.mob), cast("Living", ctx.actor)
    cabals = _cabals()
    _kbk().command(mob, "cb", "Alas, my life has come to an end.")
    for obj in _carried(mob):
        found = False
        if not cabals.is_cabal_item(obj):
            continue
        home = cabals.object_cabal(obj)
        if home != cabals.cabal(mob):
            guardian = cabals.cabal_guardian(home)
            if guardian is not None:
                buf = "As %s falls, %s returns to %s!" % (mob.short_descr, obj.short_descr, guardian.short_descr)
                _hand_over(obj, mob, guardian)
                found = True
                act(buf, mob, None, None, merc.TO_ALL)
                cabals.cabal_shudder(home)
        cabals.save_cabal_items()
        if home == cabals.cabal(mob) or not found:
            killer = _leader(killer)
            act("As $N falls, $p appears in $n's hands!", killer, obj, mob, merc.TO_ROOM)
            act("As $N falls, $p appears in your hands!", killer, obj, mob, merc.TO_CHAR)
            obj.timer = 21
            _hand_over(obj, mob, killer)
    return False


def move_prog_outer_guardian(ctx: Ctx) -> bool:
    """KBK mprog.c 329-386: a guardian bars its cabal's way to those not of
    it. KBK's FALSE (stopped) is True here."""
    mob, ch = cast("Npc", ctx.mob), cast("Living", ctx.actor)
    if ch.is_immortal():
        return False
    cabals = _cabals()
    if merc.dir_name.index(ctx.arg) != BLOCKED.get(cabals.cabal(mob), merc.DIR_WEST):
        return False
    if ch.is_npc():
        return True
    if cabals.cabal(mob) != cabals.cabal(ch):
        act("$n moves to block $N.", mob, None, ch, merc.TO_NOTVICT)
        act("$n moves to block you.", mob, None, ch, merc.TO_VICT)
        return True
    act("$n steps aside to allow $N to pass.", mob, None, ch, merc.TO_NOTVICT)
    act("$n steps aside to allow you to pass.", mob, None, ch, merc.TO_VICT)
    return False


def give_prog_cabal_item(ctx: Ctx) -> bool:
    """KBK iprog.c 499-529: a cabal's item is given only to a cabal's
    guardian, by one of its cabal; any other give does nothing (KBK's
    do_give returns after the prog)."""
    frm, to, obj = cast("Living", ctx.actor), ctx.victim, cast("Items", ctx.obj)
    if frm.is_immortal():
        return True
    if to is None or not _state().cabal_guard(to):
        return False
    cabals = _cabals()
    if cabals.cabal(frm) != cabals.cabal(to) and not frm.is_immortal():
        _kbk().command(to, "say", "I want nothing from the likes of you.")
        return True
    cabals.cabal_shudder(cabals.object_cabal(obj))
    _kbk().command(to, "cb", "%s has given me %s." % (_state().original_name(frm), obj.short_descr))
    _hand_over(obj, frm, to)
    cabals.save_cabal_items()
    return True


def fight_prog_cure_critical(ctx: Ctx) -> None:
    """KBK iprog.c 710-720."""
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    if _cabals().cabal(ch) == "rager":
        return
    if game_utils.number_percent() < 8 and _kbk().is_worn(obj):
        act("$n's $p glows bright blue!", ch, obj, None, merc.TO_ROOM)
        act("$p glows bright blue!", ch, obj, None, merc.TO_CHAR)
        handler_magic.obj_cast_spell("cure critical", obj.level, ch, ch, obj)


def greet_prog_battlefield_paladin(ctx: Ctx) -> None:
    """KBK mprog.c 429-436: a paladin murders the evil."""
    ch = cast("Living", ctx.actor)
    if ch.alignment < 0:
        _kbk().command(cast("Npc", ctx.mob), "murder", ch.name)


for _vnum in OUTER_GUARDIANS:
    api.on_greet(_vnum)(greet_prog_outer_guardian)
    api.on_attack(_vnum)(attack_prog_outer_guardian)
    api.on_death(mob=_vnum)(death_prog_outer_guardian)
    api.on_move(_vnum)(move_prog_outer_guardian)
for _vnum in INNER_GUARDIANS:
    api.on_greet(_vnum)(greet_prog_inner_guardian)
    api.on_death(mob=_vnum)(death_prog_inner_guardian)
for _vnum in CABAL_ITEMS:
    api.on_give(obj=_vnum)(give_prog_cabal_item)
for _vnum in CURE_CRITICAL:
    api.on_fight(obj=_vnum)(fight_prog_cure_critical)
for _vnum in PALADINS:
    api.on_greet(_vnum)(greet_prog_battlefield_paladin)
