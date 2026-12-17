from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, handler_magic, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "cancellation",
    skill_level={"mage": 18, "cleric": 26, "thief": 34, "warrior": 34},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(507),
    min_mana=20,
    beats=12,
    # Stock const.c writes `""  "!cancellation!",  ""` with no comma after
    # the first "": C joins the two literals, so the noun is "!cancellation!"
    # and msg_off is the trailing "".
    noun_damage="!cancellation!",
    msg_off="",
    msg_obj="",
)
def spell_cancellation(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_cancellation: strip many spells (armor, bless, haste, sanctuary, and more) from
    the target with no save. A player cannot cast it on a mob (but one charmed by that mob can), nor a mob
    on a player."""
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    found = False
    level += 2
    if (
        not ch.is_npc()
        and victim.is_npc()
        and not (ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id)
    ) or (ch.is_npc() and not victim.is_npc()):
        ch.send("You failed, try dispel magic.\n")
        return
    # unlike dispel magic, the victim gets NO save */
    # begin running through the spells */
    spells = {
        "armor": None,
        "bless": None,
        "blindness": "$n is no longer blinded.",
        "calm": "$n no longer looks so peaceful...",
        "change sex": "$n looks more like $mself again.",
        "charm person": "$n regains $s free will.",
        "chill touch": "$n looks warmer.",
        "curse": None,
        "detect evil": None,
        "detect good": None,
        "detect hidden": None,
        "detect invis": None,
        "detect magic": None,
        "faerie fire": "$n's outline fades.",
        "fly": "$n falls to the ground!",
        "frenzy": "$n no longer looks so wild.",
        "giant strength": "$n no longer looks so mighty.",
        "haste": "$n is no longer moving so quickly.",
        "infravision": None,
        "invisibility": "$n fades into existance.",
        "mass invis": "$n fades into existance.",
        "pass door": None,
        "protection evil": None,
        "protection good": None,
        "sanctuary": "The white aura around $n's body vanishes.",
        "shield": "The shield protecting $n vanishes.",
        "sleep": None,
        "slow": "$n is no longer moving so slowly.",
        "stone skin": "$n's skin regains its normal texture.",
        "weaken": "$n looks stronger.",
    }

    for k, v in spells.items():
        if handler_magic.check_dispel(level, victim, k):
            if v:
                handler_game.act(v, victim, None, None, merc.TO_ROOM)
            found = True

    if found:
        ch.send("Ok.\n")
    else:
        ch.send("Spell failed.\n")
