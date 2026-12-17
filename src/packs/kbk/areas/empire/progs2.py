"""The Empire's Centurion (KBK mprog.c 388-418), and the emperor's throne."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, fight, handler_game, instance, merc

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.living import Living
    from rom24.prog_context import Ctx

CENTURION = 8102
THRONE = 8102  # KBK merc.h 1451 OBJ_VNUM_EMPERORTHRONE


@api.on_greet(CENTURION)
def greet_prog_centurion(ctx: Ctx) -> None:
    """KBK mprog.c 388-418: a Centurion attacks the first anathema of the
    Empire it sees in the room. KBK's ccb (the Empire's channel) is not here
    yet; the prog asks for it all the same."""
    mob = cast("Npc", ctx.mob)
    if mob.position <= merc.POS_SLEEPING or mob.fighting is not None or mob.in_room is None:
        return
    anath = api.pack_module("kbk/lib/cabals_helpers.py").EMPIRE_ANATH
    for number in mob.in_room.people[:]:
        victim = instance.characters.get(number)
        if (
            victim is None
            or victim.is_npc()
            or cast("Pc", victim).packs["kbk"].empire != anath
            or not mob.can_see(victim)
        ):
            continue
        handler_game.act(
            "An Imperial Centurion is infuriated at the sight of you and attacks!", victim, None, None, merc.TO_CHAR
        )
        handler_game.act(
            "An Imperial Centurion is infuriated at the sight of $n and attacks!", victim, None, None, merc.TO_ROOM
        )
        helpers = api.pack_module("kbk/lib/progs_helpers.py")
        helpers.command(mob, "ccb", "empire The anathema %s is here!" % victim.name)
        helpers.command(mob, "murder", victim.name)
        return


@api.on_sit(THRONE)
def the_emperors_throne(ctx: Ctx) -> bool:
    """KBK act_move.c do_rest 1607-1615, do_sit 1758-1766 and do_sleep
    1931-1936: it burns any player but the emperor."""
    ch = cast("Living", ctx.actor)
    if ch.is_npc() or cast("Pc", ch).packs["kbk"].empire == api.pack_module("kbk/lib/cabals_helpers.py").EMPIRE_EMPEROR:
        return False
    handler_game.act("$n is rejected by $p!", ch, ctx.obj, None, merc.TO_ROOM)
    fight.damage(ch, ch, ch.level * 200, merc.TYPE_HIT, merc.DAM_OTHER, True)
    return True
