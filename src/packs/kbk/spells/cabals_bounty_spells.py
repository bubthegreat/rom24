"""KBK bounty.c's spells: the bounty cabal's powers (informant, hunters
strength, hire mercenary) and those of its ranks (web, hunters vision).
None is a stock spell. A ghost has no part in the cabals (hooks/ghosts.py):
it cannot use them."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_ch, handler_game, handler_magic, instance, merc, object_creator
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK merc.h 826-829.
MOB_VNUM_WARRIOR_MERCENARY, MOB_VNUM_THIEF_MERCENARY = 8805, 8806
MOB_VNUM_ASSASSIN_MERCENARY, MOB_VNUM_SHAMAN_MERCENARY = 8807, 8808


def _ranks() -> tuple[int, ...]:
    """bounty_table's credits_required (hooks/cabals_bounty.py)."""
    return tuple(
        cast("int", rank.credits_required) for rank in api.pack_module("kbk/hooks/cabals_bounty.py").BOUNTY_TABLE
    )


@api.spell(
    "hire mercenary",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=100,
    beats=12,
    noun_damage="",
    msg_off="The guild will put you in touch with a new mercenary-for-hire.",
    msg_obj="",
)
def spell_hire_mercenary(ctx: api.SpellCtx) -> None:
    """KBK bounty.c spell_hire_mercenary 305-370. KBK makes the mercenary
    before it counts the gold (create_mobile draws); one that is not paid
    for is taken out of the game here, where KBK leaves it nowhere."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    if cabals.ghost_refused(ch):
        return
    if cabals.cabal_down(ch, "bounty", True) or ch.is_npc():
        return
    if ch.is_affected(ctx.sn):
        ch.send("You cannot hire another mercenary yet.\n")
        return
    credits = cast("int", state.char(ch).bounty_credits)
    ranks = _ranks()
    target_name = handler_magic.target_name
    if not target_name:
        ch.send("You can call the following mercenaries:\n")
        if credits >= ranks[0]:
            ch.send("warrior       - 40 gold\n")
        if credits >= ranks[1]:
            ch.send("thief         - 60 gold\n")
        if credits >= ranks[2]:
            ch.send("assassin      - 80 gold\n")
        if credits >= ranks[3]:
            ch.send("healer        - 100 gold\n")
        return
    for other in reversed(list(instance.characters.values())):
        if (
            other.is_npc()
            and MOB_VNUM_WARRIOR_MERCENARY <= state.mob_vnum(other) <= MOB_VNUM_SHAMAN_MERCENARY
            and other.master == ch.instance_id
        ):
            ch.send("You already have a mercenary.\n")
            return
    choice = game_utils.capitalize(target_name)
    merc_vnum = -1
    if choice == "Warrior" and credits >= ranks[0]:
        merc_vnum = MOB_VNUM_WARRIOR_MERCENARY
    if choice == "Thief" and credits >= ranks[1]:
        merc_vnum = MOB_VNUM_THIEF_MERCENARY
    if choice == "Assassin" and credits >= ranks[2]:
        merc_vnum = MOB_VNUM_ASSASSIN_MERCENARY
    if choice == "Healer" and credits >= ranks[3]:
        merc_vnum = MOB_VNUM_SHAMAN_MERCENARY
    if merc_vnum < 0:
        ch.send("Invalid mercenary choice.\n")
        return
    hired = object_creator.create_mobile(instance.npc_templates[merc_vnum])
    amount = 20 + (1 + (merc_vnum - MOB_VNUM_WARRIOR_MERCENARY)) * 20
    if amount > ch.gold:
        ch.send("You don't have enough gold to hire that mercenary.\n")
        hired.extract(True)
        return
    handler_game.act("$n hires $N.", ch, None, hired, merc.TO_ROOM)
    ch.send("The mercenary's guild charges you %i gold for your hired mercenary.\n" % amount)
    ch.gold -= amount
    cast("Room", ch.in_room).put(hired)
    handler_ch.add_follower(hired, ch)
    hired.alignment = ch.alignment
    if merc_vnum != MOB_VNUM_SHAMAN_MERCENARY:
        hired.leader = ch.instance_id
    hired.affected_by |= AffectFlag.CHARM
    state.do(hired, "gtell", "Reporting for duty.")
    ch.affect_add(
        handler.init_affect(ctx.sn, level, 50, aftype=state.AFT_POWER, msg="unable to hire another mercenary")
    )


@api.spell(
    "hunters strength",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=100,
    beats=12,
    noun_damage="",
    msg_off="Your hunter's strength wanes as your concentration wavers.",
    msg_obj="",
)
def spell_hunters_strength(ctx: api.SpellCtx) -> None:
    """KBK bounty.c spell_hunters_strength 372-392."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    if cabals.ghost_refused(ch):
        return
    if ch.is_affected(ctx.sn) or ch.is_npc():
        ch.send("You already have the enhanced strength of a hunter.\n")
        return
    duration = ch.get_skill(ctx.sn) - 60
    ch.affect_add(
        handler.init_affect(ctx.sn, level, duration, location=merc.APPLY_STR, modifier=5, aftype=state.AFT_POWER)
    )
    damroll = 10 + cast("int", state.char(ch).bounty_credits) // 40
    ch.affect_add(
        handler.init_affect(
            ctx.sn, level, duration, location=merc.APPLY_DAMROLL, modifier=damroll, aftype=state.AFT_POWER
        )
    )
    ch.send("You feel your body surge with the newfound strength of a hunter seeking his prey!\n")
    handler_game.act("$n seems to move with a newfound strength and agility.", ch, None, None, merc.TO_ROOM)


@api.spell(
    "web",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=560,
    min_mana=20,
    beats=12,
    noun_damage="corrosive webs",
    msg_off="The sticky strands about your body dissolve.",
    msg_obj="",
)
def spell_web(ctx: api.SpellCtx) -> None:
    """KBK bounty.c spell_web 394-423 (the hunter rank's)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if cabals.ghost_refused(ch):
        return
    if fight.is_safe(ch, victim):
        return
    if handler_magic.saves_spell(level + 5, victim, merc.DAM_OTHER) or game_utils.number_range(20, 35) < victim.stat(
        merc.STAT_DEX
    ):
        handler_game.act("$n tries to entangle you in a sticky web, but you avoid it.", ch, None, victim, merc.TO_VICT)
        handler_game.act(
            "$n tries to entangle $N in a sticky web, but $E avoids it.", ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act("You try to entangle $N, but $E avoids it.", ch, None, victim, merc.TO_CHAR)
        return
    handler_game.act("$n releases a sticky web at you, impeding your mobility!", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n releases a sticky web at $N!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("You release a sticky web at $N!", ch, None, victim, merc.TO_CHAR)
    victim.move //= 2
    kbk_fight.damage(ch, victim, game_utils.number_range(30, 50), ctx.sn, merc.DAM_ACID, True)
    modifier = -game_utils.number_range(7, 15)
    if not victim.is_affected(ctx.sn):
        victim.affect_add(
            handler.init_affect(ctx.sn, level, 3, location=merc.APPLY_DEX, modifier=modifier, aftype=state.AFT_MALADY)
        )


@api.spell(
    "informant",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=80,
    beats=24,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_informant(ctx: api.SpellCtx) -> None:
    """KBK bounty.c spell_informant 425-446."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    if cabals.ghost_refused(ch):
        return
    if cabals.cabal_down(ch, "bounty", True):
        return
    target_name = handler_magic.target_name
    victim = ch.get_char_world(target_name) if target_name else None
    if victim is None:
        ch.send("Your informants are unable to find them.\n")
        return
    if handler_magic.saves_spell(level + 8, victim, merc.DAM_OTHER) or victim.is_npc() or victim.is_immortal():
        handler_game.act("Your spies are unable to locate $N.", ch, None, victim, merc.TO_CHAR)
        return
    amount = game_utils.number_range(25, 50)
    if state.char(victim).bounty:
        amount //= 2
    if ch.gold < amount:
        ch.send("An informant scoffs at your meager payment.\n")
        return
    ch.gold -= amount
    ch.send("An informant whispers to you 'I saw %s in %s.'\n" % (victim.name, cast("Room", victim.in_room).name))
    ch.send("An informant requires %i gold for his report.\n" % amount)


@api.spell(
    "hunters vision",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=75,
    beats=12,
    noun_damage="",
    msg_off="Your predatorial sight dulls as your concentration wavers.",
    msg_obj="",
)
def spell_hunters_vision(ctx: api.SpellCtx) -> None:
    """KBK bounty.c spell_hunters_vision 448-465 (the master rank's)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    if cabals.ghost_refused(ch):
        return
    if ch.is_affected(ctx.sn):
        ch.send("You already see with the guile of a predator.\n")
        return
    ch.affect_add(
        handler.init_affect(
            ctx.sn,
            level,
            10,
            bitvector=AffectFlag.DETECT_INVIS | AffectFlag.DETECT_HIDDEN,
            aftype=state.AFT_POWER,
            msg="grants the ability to detect the hidden and the invisible",
        )
    )
    ch.send("You begin to see the world through the undeceiving eyes of a hunter.\n")
