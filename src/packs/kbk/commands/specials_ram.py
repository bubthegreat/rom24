"""KBK special.c's command: ram, the goat's head of a chimera."""

from __future__ import annotations

from typing import TYPE_CHECKING

from rom24 import api, fight, game_utils, handler_game, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


def evades(ch: Living, victim: Living) -> bool:
    """KBK special.c evades 1590-1600: half the time, more for a higher
    level and less nimble victim."""
    chance = 50 + (ch.level - victim.level) * 2
    chance += game_utils.c_div(ch.stat(merc.STAT_DEX), 3)
    chance -= game_utils.c_div(victim.stat(merc.STAT_DEX), 2)
    return game_utils.number_percent() > chance


@api.command("ram", pos=merc.POS_FIGHTING, level=0, show=0)
def do_ram(ctx: api.CommandCtx) -> None:
    """KBK special.c do_ram 1602-1650 (interp.c 299): the goat's head slams one
    down, who then waits two rounds; a player needs the skill (KBK's
    gsn_chimera_goat is the skill "ram")."""
    kfight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    h = api.pack_module("kbk/lib/specials_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    vch = ch.get_char_room(arg) if arg else ch.fighting
    if ch.is_npc() and ch.is_affected(AffectFlag.CHARM):
        return
    if not ch.is_npc() and state.skill(ch, "ram") == 0:
        ctx.send("Huh?")
        return
    if vch is None:
        ctx.send("You aren't fighting anyone.")
        return
    if not ch.is_npc() and fight.is_safe(ch, vch):
        return
    if evades(ch, vch):
        handler_game.act("$n brings $s's goat head around in a violent swing but misses.", ch, None, None, merc.TO_ROOM)
        ctx.send("You bring your goat's head around violently but miss.")
        dam = 0
    else:
        handler_game.act("$n slams $s's goat head into $N, sending $S sprawling!", ch, None, vch, merc.TO_NOTVICT)
        handler_game.act("$n slams $s's goat head into you, sending you sprawling!", ch, None, vch, merc.TO_VICT)
        handler_game.act("You slam your goat head into $N, sending $M sprawling!", ch, None, vch, merc.TO_CHAR)
        dam = game_utils.dice(ch.level, 4)
        h.wait(vch, 2 * merc.PULSE_VIOLENCE)
    kfight.damage(ch, vch, dam, "ram", merc.DAM_BASH, True)
    h.wait(ch, 2 * merc.PULSE_VIOLENCE)
