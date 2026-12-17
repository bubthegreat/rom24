"""What a kill gives and a death takes in KBK (fight.c).

What a level costs and gives is stock's (owner's order, 2026-12-17). In KBK
everyone began at level 51, so its own price (skills.c exp_per_level) was
never paid, and its advance_level gave a title and nothing more."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, instance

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
