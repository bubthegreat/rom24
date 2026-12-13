"""KBK's ranger skills (ranger.c): serpent strike, clear brush and
dragsnare. check_fam (ranger.c 198-285) is in lib/skills_fight_helpers.py.

Clear brush makes a new room in play and marks both rooms with a room
affect; dragsnare marks a room with a room affect that act_move.c springs.
The engine has no room affects yet (nor rooms made in play), so both
commands make all of KBK's checks and then tell the player they do not
work yet.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, merc, state_checks
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.living import Living


def _not_yet(ch: Living, skill: str, needs: str) -> None:
    """A stub's whole answer: the skill needs a part of KBK that is not here
    yet, and does nothing."""
    ch.send("The %s skill does not work yet: it needs %s.\n" % (skill, needs))


def _prefix(word: str, argument: str) -> bool:
    """KBK !str_prefix(word, argument): ``word`` begins ``argument``."""
    return argument.lower().startswith(word)


# --- serpent strike -------------------------------------------------------------------------


def do_serpent_strike(ctx: api.CommandCtx) -> None:
    """KBK ranger.c do_serpent_strike 289-387: a blow at 150% that no
    defense stops, and anaconda venom. Venom already in the foe grows
    stronger. KBK's first venom has no location and no poison bit, so it
    takes nothing; that is kept. A miss is a blow of 0%."""
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    chance = state.skill(ch, "serpent strike")
    if chance == 0 or ch.level < helpers.skill_level(ch, "serpent strike"):
        ch.send("You don't know how to move with the speed of a serpent.\n")
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    chance -= victim.stat(merc.STAT_DEX)
    chance += game_utils.c_div(ch.stat(merc.STAT_STR), 3)
    chance += game_utils.c_div(ch.stat(merc.STAT_DEX), 2)
    poison = state_checks.affect_find(victim.affected, "poison")
    level, duration, str_loss = ch.level, 3, -1
    beats = const.skill_table["serpent strike"].beats
    if game_utils.number_percent() < chance:
        state.improve(ch, "serpent strike", True, 1)
        helpers.wait_state(ch, beats)
        handler_game.act("$n strikes forward suddenly, piercing through your defenses!", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n strikes forward suddenly, piercing through $N's defenses!", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("With the speed of an Anaconda, you penetrate $N's defenses!", ch, None, victim, merc.TO_CHAR)
        fight.one_hit_new(
            ch, victim, merc.TYPE_UNDEFINED, fight.HIT_NOSPECIALS, fight.HIT_UNBLOCKABLE, fight.HIT_NOADD, 150,
            "serpent strike",
        )
        venom = handler_game.AFFECT_DATA(where=merc.TO_AFFECTS, type="poison")
        if poison is not None:
            if state.affect(poison).name != "anaconda venom":
                return
            level = min(poison.level + 2, 100)
            duration = min(poison.duration + 3 if poison.duration < 10 else poison.duration, 100)
            str_loss = min(poison.modifier - 1, 100)
            handler_game.act("You feel your body tingle as poison seeps into your veins.", ch, None, victim, merc.TO_VICT)
            handler_game.act("$N looks very sick.", ch, None, victim, merc.TO_NOTVICT)
            handler_game.act("You release poison into $N's veins!", ch, None, victim, merc.TO_CHAR)
            victim.affect_remove(poison)
            venom.location = merc.APPLY_STR
            venom.bitvector = AffectFlag.POISON
        else:
            handler_game.act("You feel your body tingle as poison seeps into your veins.", ch, None, victim, merc.TO_VICT)
            handler_game.act("$N looks very sick.", ch, None, victim, merc.TO_ROOM)
            handler_game.act("You release poison into $N's veins!", ch, None, victim, merc.TO_CHAR)
        venom.level, venom.duration, venom.modifier = level, duration, str_loss
        kbk = state.affect(venom)
        kbk.aftype = state.AFT_SKILL
        kbk.name = "anaconda venom"
        kbk.owner_name = state.original_name(ch)
        victim.affect_add(venom)
        return
    state.improve(ch, "serpent strike", False, 1)
    helpers.wait_state(ch, beats)
    handler_game.act("$n strikes forward suddenly, but cannot penetrate your defenses!", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n strikes forward suddenly, but cannot penetrate through $N's defenses!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("Your serpent strike is blocked by $N's defenses!", ch, None, victim, merc.TO_CHAR)
    fight.one_hit_new(
        ch, victim, merc.TYPE_UNDEFINED, fight.HIT_NOSPECIALS, fight.HIT_UNBLOCKABLE, fight.HIT_NOADD, 0, "serpent strike",
    )


api.register("serpentstrike", do_serpent_strike, pos=merc.POS_FIGHTING, show=1)


# --- clear brush ----------------------------------------------------------------------------


def do_clearbrush(ctx: api.CommandCtx) -> None:
    """KBK ranger.c do_clearbrush 38-143: in the wild, a way cut through the
    brush to a new clearing. Its checks are KBK's (a room is never marked:
    no room affects here); then the stub (module's note)."""
    fight = api.pack_module("kbk/lib/fight.py")
    ch = ctx.ch
    argument = ctx.rest
    if ch.is_affected("clear brush"):
        ch.send("You don't have the energy to clear more brush right now.\n")
        return
    if not fight.in_wilderness(ch):
        ch.send("You must be in the wilderness to clear brush.\n")
        return
    if not argument or not any(_prefix(word, argument) for word in "nesw"):
        ch.send("Invalid direction.\n")
        return
    door = merc.DIR_NORTH
    for word, number in (("e", merc.DIR_EAST), ("n", merc.DIR_NORTH), ("s", merc.DIR_SOUTH), ("w", merc.DIR_WEST)):
        if _prefix(word, argument):
            door = number
    if cast("Room", ch.in_room).exit[door]:  # Room: one who acts is somewhere
        ch.send("That way is already clear!\n")
        return
    _not_yet(ch, "clear brush", "KBK's room affects and rooms made in play")


api.register("clearbrush", do_clearbrush, pos=merc.POS_STANDING, show=1)


# --- dragsnare ------------------------------------------------------------------------------


def do_dragsnare(ctx: api.CommandCtx) -> None:
    """KBK ranger.c do_dragsnare 145-196 ("under construction" in KBK): a
    snare laid in the wild for the next one to come. KBK asks no skill, and
    gsn_dragsnare has no row (it is 0), which no affect here has. Its checks
    are KBK's; then the stub (module's note)."""
    fight = api.pack_module("kbk/lib/fight.py")
    ch = ctx.ch
    argument = ctx.rest
    if not fight.in_wilderness(ch):
        ch.send("You must be in the wilds to set a dragging snare.\n")
        return
    if not argument or not any(_prefix(word, argument) for word in "nsew"):
        ch.send("Invalid direction.\n")
        return
    door = merc.DIR_NORTH
    for word, number in (("n", merc.DIR_NORTH), ("s", merc.DIR_SOUTH), ("e", merc.DIR_EAST), ("w", merc.DIR_WEST)):
        if _prefix(word, argument):
            door = number
    if not cast("Room", ch.in_room).exit[door]:  # Room: one who acts is somewhere
        ch.send("Alas, you cannot go that way.\n")
        return
    _not_yet(ch, "dragsnare", "KBK's room affects")


api.register("dragsnare", do_dragsnare, pos=merc.POS_STANDING, show=1)
