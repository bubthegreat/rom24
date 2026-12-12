from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api
from rom24 import const
from rom24 import handler_game
from rom24 import handler_magic
from rom24 import merc
from rom24 import state_checks
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "dispel magic",
    skill_level={"mage": 16, "cleric": 24, "thief": 30, "warrior": 30},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(59),
    min_mana=15,
    beats=12,
    noun_damage="",
    msg_off="!Dispel Magic!",
    msg_obj="",
)
def spell_dispel_magic(ctx: api.SpellCtx) -> None:
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    target = ctx.target_type
    # modified for enhanced use */
    if handler_magic.saves_spell(level, victim, merc.DAM_OTHER):
        victim.send("You feel a brief tingling sensation.\n")
        ch.send("You failed.\n")
        return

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
        "invis": "$n fades into existance.",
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

    found = False
    for k, v in spells.items():
        resolved = handler_magic.skill_lookup(k)
        if resolved and handler_magic.check_dispel(level, victim, resolved):
            if v:
                handler_game.act(v, victim, None, None, merc.TO_ROOM)
            found = True

        # Stock runs the permanent-sanctuary block (magic.c 2144-2152) right
        # after the sanctuary check_dispel and before shield, so its line
        # and its saves_dispel roll come in that place.
        if k == "sanctuary" and (
            victim.is_affected(AffectFlag.SANCTUARY)
            and not handler_magic.saves_dispel(level, victim.level, -1)
            and not state_checks.is_affected(victim, "sanctuary")
        ):
            # Stock REMOVE_BIT changes the flag in place; state_checks.REMOVE_BIT
            # only returns a new value.
            victim.affected_by &= ~AffectFlag.SANCTUARY
            handler_game.act(
                "The white aura around $n's body vanishes.",
                victim,
                None,
                None,
                merc.TO_ROOM,
            )
            found = True

    if found:
        ch.send("Ok.\n")
    else:
        ch.send("Spell failed.\n")
