"""ctx-style pilot: the bash command.

A heavier command that shows the ctx.engine escape hatch: GET_AC and the group
check are not first-class ctx helpers yet, so they go through ctx.engine.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, hooks

if TYPE_CHECKING:
    from rom24.handler_npc import Npc


@api.command("bash", pos=api.POS_FIGHTING, level=0)
def do_bash(ctx: api.CommandCtx) -> None:
    """Stock fight.c do_bash: bash the named or current victim to the ground.
    The chance depends on size, weight, strength, dexterity, armor, speed and level.
    A hit does a little damage, dazes the victim and sets its position to resting.
    A miss makes the basher fall and rest."""
    ch = ctx.ch
    arg = ctx.word()
    chance = ctx.skill("bash")
    if (
        chance == 0
        or (
            ch.is_npc() and not cast("Npc", ch).off_flags & api.OffFlag.BASH
        )  # Npc: is_npc() on the line (see Living.is_npc)
        or (not ch.is_npc() and ch.level < ctx.skill_level("bash"))
    ):
        ctx.send("Bashing? What's that?")
        return

    if not arg:
        victim = ctx.fighting
        if not victim:
            ctx.send("But you aren't fighting anyone!")
            return
    else:
        victim = ctx.char_in_room(arg)
        if not victim:
            ctx.send("They aren't here.")
            return

    if victim.position < api.POS_FIGHTING:
        ctx.act("You'll have to let $M get back up first.", None, victim, to=api.TO_CHAR)
        return
    if victim == ch:
        ctx.send("You try to bash your brains out, but fail.")
        return
    if ctx.is_safe(victim):
        return
    if victim.is_npc() and not hooks.may_join_fight(ch, victim, victim.fighting):
        ctx.send("Kill stealing is not permitted.")
        return
    if ch.is_affected(api.AffectFlag.CHARM) and ch.master == victim.instance_id:
        ctx.act("But $N is your friend!", None, victim, to=api.TO_CHAR)
        return

    # modifiers: size and weight
    chance += game_utils.c_div(ch.carry_weight, 250)
    chance -= game_utils.c_div(victim.carry_weight, 200)
    if ch.size < victim.size:
        chance += (ch.size - victim.size) * 15
    else:
        chance += (ch.size - victim.size) * 10
    # stats
    chance += ch.stat(api.STAT_STR)
    chance -= game_utils.c_div(victim.stat(api.STAT_DEX) * 4, 3)
    # GET_AC can be negative (good armor); c_div matches stock's truncating `/`.
    chance -= game_utils.c_div(ctx.engine.state_checks.GET_AC(victim, api.AC_BASH), 25)
    # speed
    if (ch.is_npc() and cast("Npc", ch).off_flags & api.OffFlag.FAST) or ch.is_affected(
        api.AffectFlag.HASTE
    ):  # Npc: is_npc() on the line (see Living.is_npc)
        chance += 10
    if (victim.is_npc() and cast("Npc", victim).off_flags & api.OffFlag.FAST) or victim.is_affected(
        api.AffectFlag.HASTE
    ):  # Npc: is_npc() on the line (see Living.is_npc)
        chance -= 30
    # level
    chance += ch.level - victim.level
    if not victim.is_npc() and chance < victim.get_skill("dodge"):
        chance -= 3 * (victim.get_skill("dodge") - chance)

    chance = hooks.skill_chance(ch, victim, "bash", chance)
    # the attack
    if game_utils.number_percent() < chance:
        ctx.act("$n sends you sprawling with a powerful bash!", None, victim, to=api.TO_VICT)
        ctx.act("You slam into $N, and send $M flying!", None, victim, to=api.TO_CHAR)
        ctx.act("$n sends $N sprawling with a powerful bash.", None, victim, to=api.TO_NOTVICT)
        ctx.improve("bash", True, 1)
        ctx.daze(victim, 3 * api.PULSE_VIOLENCE, "bash")
        ctx.wait(ctx.skill_beats("bash"), "bash")
        victim.position = api.POS_RESTING
        ctx.damage(
            victim,
            game_utils.number_range(2, 2 + 2 * ch.size + game_utils.c_div(chance, 20)),
            "bash",
            api.DAM_BASH,
            False,
        )
    else:
        ctx.damage(victim, 0, "bash", api.DAM_BASH, False)
        ctx.act("You fall flat on your face!", None, victim, to=api.TO_CHAR)
        ctx.act("$n falls flat on $s face.", None, victim, to=api.TO_NOTVICT)
        ctx.act("You evade $n's bash, causing $m to fall flat on $s face.", None, victim, to=api.TO_VICT)
        ctx.improve("bash", False, 1)
        ch.position = api.POS_RESTING
        ctx.wait(game_utils.c_div(ctx.skill_beats("bash") * 3, 2), "bash")
    ctx.check_killer(victim)
