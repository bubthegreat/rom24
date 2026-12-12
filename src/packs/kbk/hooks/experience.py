"""What a kill gives and a death takes in KBK (fight.c)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, instance, merc, state_checks

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

# xp_compute 4546-4596: the victim's level less the killer's, to a kill's worth.
BASE = {-9: 2, -8: 4, -7: 7, -6: 12, -5: 14, -4: 25, -3: 36, -2: 55, -1: 70, 0: 88, 1: 110, 2: 131, 3: 153, 4: 165}


@api.hook(api.hooks.exp_for_kill)
def exp_for_kill(ch: Pc, victim: Living, group_levels: int, members: int) -> int:
    """KBK group_gain 4385-4403 and xp_compute 4524-4680. A mob in the group
    counts double and is no member, so the engine's two sums are of no use."""
    group = [
        other
        for other_id in cast("Room", ch.in_room).people  # Room: the kill was here
        if (other := instance.characters[other_id]).is_same_group(ch)
    ]
    players = sum(not other.is_npc() for other in group)
    levels = sum(other.level * (2 if other.is_npc() else 1) for other in group)
    mult = ch.level / levels * players
    mult = (1 + mult) / 2 if mult >= 1 else mult * mult
    mult = max(0.25, min(mult, 1.1))

    above = victim.level - ch.level
    base = BASE.get(above, 0) if above <= 4 else 165 + 15 * (above - 4)
    if mult < 1 and above > 4:
        base = (2 * base + 165) // 3

    if ch.alignment == 0 or victim.alignment == 0 or victim.is_npc() and victim.act & api.ActFlag.NOALIGN:
        xp = base
    elif (ch.alignment > 0) != (victim.alignment > 0):
        xp = base * 4 // 3
    else:
        xp = -30 if ch.alignment > 0 else base // 2
    xp = int(game_utils.c_div(xp * 2, 3) * mult)
    xp = game_utils.number_range(xp, game_utils.c_div(xp * 5, 4))

    if players in (2, 3):
        return game_utils.c_div(xp * (5 if players == 2 else 7), 3)
    return game_utils.c_div(xp, players - 2) if players > 3 else xp


@api.hook(api.hooks.exp_change_at_death)
def exp_change_at_death(victim: Pc) -> int:
    """A death takes no experience in KBK."""
    return 0


@api.hook(api.hooks.character_died)
def con_death(victim: Living, killer: Living) -> None:
    """KBK raw_kill_new 4283-4296: each fourth death, and each by a lich,
    takes a point of constitution. A charmed mob kills for its master, who is
    there (fight.c 4043). What KBK does at fewer than 3, deleting the
    character, is not here."""
    if victim.is_npc():
        return
    held = cast("Pc", victim).packs["kbk"]  # Pc: is_npc() above
    master = instance.characters.get(killer.master) if killer.is_npc() and killer.master else None
    if master and killer.is_affected(api.AffectFlag.CHARM) and master.in_room is killer.in_room:
        killer = master
    held.death_count = 4 if killer.race.name == "lich" else held.death_count + 1
    if held.death_count >= 4 and not state_checks.IS_IMMORTAL(victim) and victim.perm_stat[merc.STAT_CON] >= 3:
        victim.perm_stat[merc.STAT_CON] -= 1
        held.death_count = 0
        victim.send("With this death you feel your vitality draining away from you.\n")
