"""The bounty hunters' mercenaries (KBK mprog.c 873-966)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, merc, state_checks

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.living import Living
    from rom24.prog_context import Ctx

WARRIOR, THIEF, ASSASSIN = 8805, 8806, 8807

act = handler_game.act


def _fight() -> ModuleType:
    return api.pack_module("kbk/lib/fight.py")


def _blow(mob: Npc, ch: Living, dt: str, multiplier: int) -> None:
    """KBK one_hit_new(mob, ch, dt, HIT_NOSPECIALS, HIT_UNBLOCKABLE, HIT_NOADD, multiplier, NULL)."""
    fight = _fight()
    fight.one_hit_new(mob, ch, dt, fight.HIT_NOSPECIALS, fight.HIT_UNBLOCKABLE, fight.HIT_NOADD, multiplier, None)


@api.on_fight(mob=WARRIOR)
def fight_prog_warrior_mercenary(ctx: Ctx) -> None:
    """KBK mprog.c 873-915: the drum of maces, or a bone-shattering blow."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    mob, ch = cast("Npc", ctx.mob), cast("Living", ctx.victim)
    if game_utils.number_percent() < 15:
        act("$n drums at $N with $s maces.", mob, None, ch, merc.TO_NOTVICT)
        act("$n drums at you with $s maces.", mob, None, ch, merc.TO_VICT)
        blows = 0
        while blows < game_utils.number_range(1, 4):  # C draws again at each test of the loop
            _blow(mob, ch, "drum", 130)
            blows += 1
        _blow(mob, ch, "drum", 175)
        return
    if game_utils.number_percent() < 8:
        if game_utils.number_percent() < 45:
            act(
                "$n brings $s mace around in a powerful bone-shattering blow, but misses $N.",
                mob,
                None,
                ch,
                merc.TO_NOTVICT,
            )
            act(
                "$n brings $s mace around in a powerful bone-shattering blow, but misses you.",
                mob,
                None,
                ch,
                merc.TO_VICT,
            )
            _fight().damage(mob, ch, 0, "boneshatter", merc.DAM_NONE, True)
            return
        act("$n brings $s mace around in a powerful bone-shattering blow, striking $N.", mob, None, ch, merc.TO_NOTVICT)
        act("$n brings $s mace around in a powerful bone-shattering blow, striking you.", mob, None, ch, merc.TO_VICT)
        _blow(mob, ch, "boneshatter", 200)
        for location in (merc.APPLY_STR, merc.APPLY_DEX):
            if ch.is_affected("boneshatter"):
                ch.affect_add(
                    handler.init_affect(
                        "boneshatter",
                        mob.level,
                        5,
                        location=location,
                        modifier=-8,
                        aftype=state.AFT_MALADY,
                    )
                )


@api.on_fight(mob=THIEF)
def fight_prog_thief_mercenary(ctx: Ctx) -> None:
    """KBK mprog.c 917-931: a circle, or a trip."""
    mob, ch = cast("Npc", ctx.mob), cast("Living", ctx.victim)
    if game_utils.number_percent() < 35:
        act("$n circles around $N to land a deadly strike!", mob, None, ch, merc.TO_NOTVICT)
        act("$n circles around you to land a deadly strike!", mob, None, ch, merc.TO_VICT)
        _blow(mob, ch, "circle", 200)
        return
    if game_utils.number_percent() < 30:
        api.pack_module("kbk/lib/progs_helpers.py").command(mob, "trip", "")


@api.on_fight(mob=ASSASSIN)
def fight_prog_assassin_mercenary(ctx: Ctx) -> None:
    """KBK mprog.c 933-966: a stunning throw."""
    mob = cast("Npc", ctx.mob)
    if game_utils.number_percent() > 90:
        return
    ch = mob.fighting
    if ch is None or (ch.fighting is not mob and mob.fighting is not ch):
        return
    if ch.is_affected("protective shield"):
        act("$N's throw seems to slide around you.", ch, None, mob, merc.TO_CHAR)
        act("$N's throw seems to slide around $n.", ch, None, mob, merc.TO_NOTVICT)
        act("Your throw seems to slide around $n.", ch, None, mob, merc.TO_VICT)
        return
    dam = 40 + game_utils.number_range(10, 20) * 2 // 3
    dam += api.pack_module("kbk/lib/skills_fight_helpers.py").str_todam(mob)
    act("$n grabs $N and throws $M to the ground with stunning force!", mob, None, ch, merc.TO_NOTVICT)
    act("You grab $N and throw $M to the ground with stunning force!", mob, None, ch, merc.TO_CHAR)
    act("$n grabs you and throws you to the ground with stunning force!", mob, None, ch, merc.TO_VICT)
    _fight().damage(mob, ch, dam, "throw", merc.DAM_BASH, True)
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
