from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import game_utils
from rom24 import handler_magic
from rom24 import state_checks
from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import const
from rom24 import fight
from rom24 import instance
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.const import SpellFun
    from rom24.handler_pc import Pc
    from rom24.living import Living


def do_cast(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    # Switched NPC's can cast spells, but others can't.
    if ch.is_npc() and not ch.desc:
        return

    argument, arg1 = game_utils.read_word(argument)
    # Stock: target_name = one_argument(argument, arg1); then
    # one_argument(target_name, arg2) only to populate arg2 -- target_name
    # itself keeps the WHOLE remainder (needed verbatim by spells like
    # ventriloquate), while arg2 is just its first word.
    handler_magic.target_name = argument
    _, arg2 = game_utils.read_word(argument)

    if not arg1:
        ch.send("Cast which what where?\n")
        return
    sn = handler_magic.find_spell(ch, arg1)
    if (
        not sn
        # None is spell_null; SPELL_FUN_NULL ("reserved") is falsy too, as
        # stock's `sn < 1` refuses it.
        or not sn.spell_fun
        or (
            not ch.is_npc()
            and (
                ch.level < ch.guild.level_of(sn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                or cast("Pc", ch).learned.get(sn.name, 0) == 0  # Pc: the not is_npc() test above (see Living.is_npc)
            )
        )
    ):
        ch.send("You don't know any spells of that name.\n")
        return
    if ch.position < sn.minimum_position:
        ch.send("You can't concentrate enough.\n")
        return
    # Stock prices the spell from ch->level and skill_level[ch->class]. An
    # NPC's class is new_char's 0, the mage (create_mobile never sets it);
    # the port's NPC has no guild at all.
    skill_level = (const.first_guild() if ch.is_npc() else ch.guild).level_of(sn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
    if ch.level + 2 == skill_level:
        mana = 50
    else:
        mana = max(sn.min_mana, game_utils.c_div(100, 2 + ch.level - skill_level))
    # Locate targets.
    victim = None
    obj = None
    vo = None
    target = merc.TARGET_NONE
    if sn.target == merc.TAR_IGNORE:
        pass
    elif sn.target == merc.TAR_CHAR_OFFENSIVE:
        if not arg2:
            victim = ch.fighting
            if not victim:
                ch.send("Cast the spell on whom?\n")
                return
        else:
            victim = ch.get_char_room(handler_magic.target_name)
            if not victim:
                ch.send("They aren't here.\n")
                return
            # if ch == victim:
            # ch.send("You can't do that to yourself.\n")
            # return
        if not ch.is_npc():
            if fight.is_safe(ch, victim) and victim != ch:
                ch.send("Not on that target.\n")
                return

            fight.check_killer(ch, victim)

        if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
            ch.send("You can't do that on your own follower.\n")
            return
        vo = victim
        target = merc.TARGET_CHAR
    elif sn.target == merc.TAR_CHAR_DEFENSIVE:
        if not arg2:
            victim = ch
        else:
            victim = ch.get_char_room(handler_magic.target_name)
        if not victim:
            ch.send("They aren't here.\n")
            return
        vo = victim
        target = merc.TARGET_CHAR
    elif sn.target == merc.TAR_CHAR_SELF:
        # Stock: arg2[0] != '\0' && !is_name(target_name, ch->name).
        if arg2 and not game_utils.is_name(handler_magic.target_name, ch.name):
            ch.send("You cannot cast this spell on another.\n")
            return

        vo = ch
        target = merc.TARGET_CHAR
    elif sn.target == merc.TAR_OBJ_INV:
        if not arg2:
            ch.send("What should the spell be cast upon?\n")
            return
        obj = ch.get_item_carry(handler_magic.target_name, ch)
        if not obj:
            ch.send("You are not carrying that.\n")
            return
        vo = obj
        target = merc.TARGET_ITEM
    elif sn.target == merc.TAR_OBJ_CHAR_OFF:
        # Stock: with no argument the victim is ch->fighting; either way a
        # char target then runs the one sanity block below and sets vo.
        if not arg2:
            victim = ch.fighting
            if not victim:
                ch.send("Cast the spell on whom or what?\n")
                return
            target = merc.TARGET_CHAR
        else:
            victim = ch.get_char_room(handler_magic.target_name)
            if victim:
                target = merc.TARGET_CHAR
        if target == merc.TARGET_CHAR:
            # check the sanity of the attack
            if fight.is_safe_spell(ch, cast("Living", victim), False) and victim != ch:  # Living: target is TARGET_CHAR only when victim was found above
                ch.send("Not on that target.\n")
                return
            if ch.is_affected(AffectFlag.CHARM) and ch.master == cast("Living", victim).instance_id:  # Living: target is TARGET_CHAR only when victim was found above
                ch.send("You can't do that on your own follower.\n")
                return
            if not ch.is_npc():
                fight.check_killer(ch, cast("Living", victim))  # Living: target is TARGET_CHAR only when victim was found above
            vo = victim
        else:
            obj = ch.get_item_here(handler_magic.target_name)
            if obj:
                vo = obj
                target = merc.TARGET_ITEM
            else:
                ch.send("You don't see that here.\n")
                return
    elif sn.target == merc.TAR_OBJ_CHAR_DEF:
        if not arg2:
            vo = ch
            target = merc.TARGET_CHAR
        else:
            victim = ch.get_char_room(handler_magic.target_name)
            if victim:
                vo = victim
                target = merc.TARGET_CHAR
            else:
                obj = ch.get_item_carry(handler_magic.target_name, ch)
                if obj:
                    vo = obj
                    target = merc.TARGET_ITEM
                else:
                    ch.send("You don't see that here.\n")
                    return
    else:
        logging.error("BUG: Do_cast: bad target for sn %s.", sn)
        return

    if handler_magic.cast_refused(ch, vo):
        return
    if not ch.is_npc() and ch.mana < mana:
        ch.send("You don't have enough mana.\n")
        return

    if sn.name != "ventriloquate":
        handler_magic.say_spell(ch, sn)
    state_checks.WAIT_STATE(ch, sn.beats, sn.name)

    if game_utils.number_percent() > ch.get_skill(sn.name):
        ch.send("You lost your concentration.\n")
        if ch.is_pc:
            cast("Pc", ch).check_improve(sn, False, 1)  # Pc: is_pc above (see Living.is_npc)
        ch.mana -= game_utils.c_div(mana, 2)
    else:
        ch.mana -= mana
        if ch.is_npc() or ch.guild.fMana:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            # class has spells
            cast("SpellFun", sn.spell_fun)(sn.name, ch.level, ch, vo, target)  # SpellFun: the `not sn.spell_fun` test above returned for spell_null (None) and SPELL_FUN_NULL
        else:
            cast("SpellFun", sn.spell_fun)(sn.name, game_utils.c_div(3 * ch.level, 4), ch, vo, target)  # SpellFun: the `not sn.spell_fun` test above returned for spell_null (None) and SPELL_FUN_NULL
        if ch.is_pc:
            cast("Pc", ch).check_improve(sn, True, 1)  # Pc: is_pc above (see Living.is_npc)

    # Stock magic.c 556-571.
    if sn.target == merc.TAR_CHAR_OFFENSIVE or (
        sn.target == merc.TAR_OBJ_CHAR_OFF and target == merc.TARGET_CHAR
    ):
        # Both target kinds set victim above, or returned. Reading
        # victim.master on None raised this same error.
        if victim is None:
            raise AttributeError("do_cast: no victim for a character target")
        if victim != ch and victim.master != ch.instance_id:
            for vch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock do_cast (magic.c 564) walks the NULL in_room's people
                vch = instance.characters[vch_id]
                if victim == vch and not victim.fighting:
                    fight.check_killer(victim, ch)
                    fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
                    break
    return

api.register("cast", do_cast, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=1)
