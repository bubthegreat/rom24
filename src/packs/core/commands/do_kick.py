"""ctx-style pilot: the kick command (skill-gated combat)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, hooks

if TYPE_CHECKING:
    from rom24.handler_npc import Npc


@api.command("kick", pos=api.POS_FIGHTING, level=0)
def do_kick(ctx: api.CommandCtx) -> None:
    """Stock fight.c do_kick: kick the current victim for 1 to the character's level bash damage.
    A miss does 0 damage. A mob needs the kick off-flag. A player needs the skill level."""
    ch = ctx.ch
    if not ch.is_npc() and ch.level < ctx.skill_level("kick"):
        ctx.send("You better leave the martial arts to fighters.")
        return
    if (
        ch.is_npc() and not cast("Npc", ch).off_flags & api.OffFlag.KICK
    ):  # Npc: is_npc() on the line (see Living.is_npc)
        return

    victim = ctx.fighting
    if not victim:
        ctx.send("You aren't fighting anyone.")
        return

    ctx.wait(ctx.skill_beats("kick"), "kick")
    # Stock fight.c 2958: `if ( get_skill(ch,gsn_kick) > number_percent())`.
    if hooks.skill_chance(ch, victim, "kick", ctx.skill("kick")) > ctx.percent():
        ctx.damage(victim, ctx.rand(1, ch.level), "kick", api.DAM_BASH, True)
        ctx.improve("kick", True, 1)
    else:
        ctx.damage(victim, 0, "kick", api.DAM_BASH, True)
        ctx.improve("kick", False, 1)
    ctx.check_killer(victim)
