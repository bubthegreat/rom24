"""Special functions (stock special.c): the code a mob runs on its own, and the spec_table that names them."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import const, fight, game_utils, handler_ch, handler_game, hooks, instance, merc, registry, state_checks
from rom24.flags import AffectFlag, CommFlag, PlrFlag, WearFlag

if TYPE_CHECKING:
    from rom24.const import SpellFun
    from rom24.handler_npc import Npc, SpecFun

logger = logging.getLogger(__name__)


def spec_troll_member(ch: Npc) -> bool:
    """Stock special.c spec_troll_member: a calm, free troll picks a random ogre in the room and attacks it,
    with a shout. Does nothing if a patrolman is in the room.
    """
    if (
        not ch.is_awake()
        or ch.affected_by & AffectFlag.CALM
        or ch.in_room is None
        or ch.affected_by & AffectFlag.CHARM
        or ch.fighting is not None
    ):
        return False
    victim = None
    count = 0
    # find an ogre to beat up */
    for vch_id in ch.in_room.people[:]:
        vch = instance.characters[vch_id]
        if not vch.is_npc() or ch == vch:
            continue

        if cast("Npc", vch).vnum == merc.MOB_VNUM_PATROLMAN:  # Npc: the is_npc() test above skipped a player (see Living.is_npc)
            return False

        # Stock special.c 145: the INDEX group (vch->pIndexData->group).
        # `mset <mob> group` changes only the mob's own.
        if (
            instance.npc_templates[cast("Npc", vch).vnum].group == merc.GROUP_VNUM_OGRES  # Npc: the is_npc() test above skipped a player (see Living.is_npc)
            and ch.level > vch.level - 2
            and not fight.is_safe(ch, vch)
        ):
            # Stock's count++ runs for every qualifying candidate, not
            # only the ones the roll picks (special.c:148-151); doing it
            # only on a hit breaks the reservoir-sampling uniformity.
            if game_utils.number_range(0, count) == 0:
                victim = vch
            count += 1

    if victim is None:
        return False

    # say something, then raise hell */
    messages = [
        "$n yells 'I've been looking for you, punk!'",
        "With a scream of rage, $n attacks $N.",
        "$n says 'What's slimy Ogre trash like you doing around here?'",
        "$n cracks his knuckles and says 'Do ya feel lucky?'",
        "$n says 'There's no cops to save you this time!'",
        "$n says 'Time to join your brother, spud.'",
        "$n says 'Let's rock.'",
    ]
    message = messages[game_utils.number_range(0, len(messages) - 1)]
    handler_game.act(message, ch, None, victim, merc.TO_ALL)
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
    return True


def spec_ogre_member(ch: Npc) -> bool:
    """Stock special.c spec_ogre_member: a calm, free ogre picks a random troll in the room and attacks it,
    with a shout. Does nothing if a patrolman is in the room.
    """
    if (
        not ch.is_awake()
        or ch.affected_by & AffectFlag.CALM
        or not ch.in_room
        or ch.affected_by & AffectFlag.CHARM
        or ch.fighting
    ):
        return False
    count = 0
    victim = None
    # find an troll to beat up */
    for vch_id in ch.in_room.people[:]:
        vch = instance.characters[vch_id]
        if not vch.is_npc() or ch == vch:
            continue

        if cast("Npc", vch).vnum == merc.MOB_VNUM_PATROLMAN:  # Npc: the is_npc() test above skipped a player (see Living.is_npc)
            return False

        # Stock special.c 204: the INDEX group, as in spec_troll_member.
        if (
            instance.npc_templates[cast("Npc", vch).vnum].group == merc.GROUP_VNUM_TROLLS  # Npc: the is_npc() test above skipped a player (see Living.is_npc)
            and ch.level > vch.level - 2
            and not fight.is_safe(ch, vch)
        ):
            if game_utils.number_range(0, count) == 0:
                victim = vch
            count += 1

    if victim is None:
        return False

    messages = [
        "$n yells 'I've been looking for you, punk!'",
        "With a scream of rage, $n attacks $N.'",
        "$n says 'What's Troll filth like you doing around here?'",
        "$n cracks his knuckles and says 'Do ya feel lucky?'",
        "$n says 'There's no cops to save you this time!'",
        "$n says 'Time to join your brother, spud.'",
        "$n says 'Let's rock.'",
    ]
    message = messages[game_utils.number_range(0, len(messages) - 1)]
    handler_game.act(message, ch, None, victim, merc.TO_ALL)
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
    return True


def spec_patrolman(ch: Npc) -> bool:
    """Stock special.c spec_patrolman: look for a fight in the room, blow the whistle if worn
    (the area hears it), and join in against a random fighter. Does nothing against its own kind.
    """
    if (
        not ch.is_awake()
        or ch.affected_by & AffectFlag.CALM
        or not ch.in_room
        or ch.affected_by & AffectFlag.CHARM
        or ch.fighting
    ):
        return False
    victim = None
    count = 0
    # look for a fight in the room */
    for vch_id in ch.in_room.people[:]:
        vch = instance.characters[vch_id]
        if vch == ch:
            continue

        if vch.fighting is not None:  # break it up! */
            # Stock's count++ runs for every qualifying candidate, not
            # only the ones the roll picks (special.c:263-266); doing it
            # only on a hit breaks the reservoir-sampling uniformity.
            if game_utils.number_range(0, count) == 0:
                victim = vch if (vch.level > vch.fighting.level) else vch.fighting
            count += 1

    if victim is None or (victim.is_npc() and cast("Npc", victim).spec_fun == ch.spec_fun):  # Npc: is_npc() on the line (see Living.is_npc)
        return False
    whistle = next(
        (
            worn
            for worn in (ch.get_eq("neck"), ch.get_eq("collar"))
            if worn and worn.vnum == merc.OBJ_VNUM_WHISTLE
        ),
        None,
    )
    if whistle:
        handler_game.act("You blow down hard on $p.", ch, whistle, None, merc.TO_CHAR)
        handler_game.act(
            "$n blows on $p, ***WHEEEEEEEEEEEET***", ch, whistle, None, merc.TO_ROOM
        )

        for vch in instance.characters.values():
            if vch.in_room is None:
                continue
            if vch.in_room != ch.in_room and vch.in_room.area == ch.in_room.area:
                vch.send("You hear a shrill whistling sound.\n")

    messages = [
        "$n yells 'All roit! All roit! break it up!'",
        "$n says 'Society's to blame, but what's a bloke to do?'",
        "$n mumbles 'bloody kids will be the death of us all.'",
        "$n shouts 'Stop that! Stop that!' and attacks.",
        "$n pulls out his billy and goes to work.",
        "$n sighs in resignation and proceeds to break up the fight.",
        "$n says 'Settle down, you hooligans!'",
    ]
    message = messages[game_utils.number_range(0, len(messages) - 1)]
    handler_game.act(message, ch, None, None, merc.TO_ALL)
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
    return True


def spec_nasty(ch: Npc) -> bool:
    """Stock special.c spec_nasty: when not fighting, backstab (or murder) a player a little above its level.
    When fighting, a quarter of the time it rips the victim's purse for 10% of the gold, a quarter it flees.
    """
    if not ch.is_awake():
        return False

    if ch.position != merc.POS_FIGHTING:
        for victim_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a mob in no room raises AttributeError here, as before: stock spec_nasty (special.c 333) walks the NULL in_room's people
            victim = instance.characters.get(victim_id)
            if victim is None:  # extracted earlier in this loop
                continue
            if (
                not victim.is_npc()
                and (victim.level > ch.level)
                and (victim.level < ch.level + 10)
            ):
                ch.do_backstab(victim.name)
                if ch.position != merc.POS_FIGHTING:
                    ch.do_murder(victim.name)

                # should steal some coins right away? :) */
                return True
        return False  # No one to attack */

    # okay, we must be fighting.... steal some coins and flee */
    if not ch.fighting:
        return False  # let's be paranoid.... */
    # Living.fighting's getter already resolves the stored id to the live
    # character (instance.characters.get(self._fighting)); indexing
    # instance.characters by it again used the object as a dict key, which
    # KeyErrors for every real victim. spec_poison (below) already does
    # this correctly with a plain `victim = ch.fighting`.
    victim = ch.fighting
    # Stock switches on number_bits(2) (0..3): case 0 steal, case 1 flee,
    # default (2 and 3) do nothing. randint(0, 2) only ever produced 0..2,
    # so "do nothing" fired 1/3 of the time instead of stock's 2/4 (1/2).
    num = game_utils.number_bits(2)
    if num == 0:
        handler_game.act(
            "$n rips apart your coin purse, spilling your gold!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        handler_game.act(
            "You slash apart $N's coin purse and gather his gold.",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        handler_game.act(
            "$N's coin purse is ripped apart!", ch, None, victim, merc.TO_NOTVICT
        )
        gold = game_utils.c_div(victim.gold, 10)  # steal 10% of his gold */
        victim.gold -= gold
        ch.gold += gold
        return True
    elif num == 1:
        ch.do_flee("")
        return True

    else:  # 2 and 3: do nothing, matching stock's switch default
        return False


#
# Core procedure for dragons.
def dragon(ch: Npc, spell_name: str) -> bool:
    """Stock special.c dragon: when fighting, in 1 case in 8 per fighter, cast the named breath spell at one that
    fights it.
    Gives back True when it cast.
    """
    if ch.position != merc.POS_FIGHTING:
        return False
    victim = None
    for vch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a mob in no room raises AttributeError here, as before: stock dragon (special.c 389) walks the NULL in_room's people
        vch = instance.characters[vch_id]
        # Stock: number_bits(3) == 0 (1/8 chance), not number_bits(2).
        if vch.fighting == ch and game_utils.number_bits(3) == 0:
            victim = vch
            break

    if victim is None:
        return False
    if spell_name not in const.skill_table:
        return False
    # Each spec casts a spell by name. A spell's spell_fun is its function:
    # None is spell_null (a skill's), and SPELL_FUN_NULL is only "reserved"
    # (read_tables puts it in place of skill_table.json's "NULL").
    cast("SpellFun", const.skill_table[spell_name].spell_fun)(spell_name, ch.level, ch, victim, merc.TARGET_CHAR)  # a spell's function (see dragon)
    return True


# Special procedures for mobiles.


def spec_breath_any(ch: Npc) -> bool:
    """Stock special.c spec_breath_any: when fighting, pick a breath at random (fire, lightning, gas, acid or frost,
    weighted as stock is) and use it.
    """
    if ch.position != merc.POS_FIGHTING:
        return False

    # Stock switches on number_bits(3) (0..7) with a weighted mapping, not a
    # uniform pick over the 5 breath types: 0->fire, 1-2->lightning,
    # 3->gas, 4->acid, 5-7->frost.
    bits = game_utils.number_bits(3)
    if bits == 0:
        return spec_breath_fire(ch)
    elif bits in (1, 2):
        return spec_breath_lightning(ch)
    elif bits == 3:
        return spec_breath_gas(ch)
    elif bits == 4:
        return spec_breath_acid(ch)
    else:  # 5, 6, 7
        return spec_breath_frost(ch)


def spec_breath_acid(ch: Npc) -> bool:
    """Stock special.c spec_breath_acid: breathe acid (see `dragon`)."""
    return dragon(ch, "acid breath")


def spec_breath_fire(ch: Npc) -> bool:
    """Stock special.c spec_breath_fire: breathe fire (see `dragon`)."""
    return dragon(ch, "fire breath")


def spec_breath_frost(ch: Npc) -> bool:
    """Stock special.c spec_breath_frost: breathe frost (see `dragon`)."""
    return dragon(ch, "frost breath")


def spec_breath_gas(ch: Npc) -> bool:
    """Stock special.c spec_breath_gas: when fighting, breathe gas at the room (no single victim)."""
    if ch.position != merc.POS_FIGHTING:
        return False

    if "gas breath" not in const.skill_table:
        return False
    cast("SpellFun", const.skill_table["gas breath"].spell_fun)("gas breath", ch.level, ch, None, merc.TARGET_CHAR)  # a spell's function (see dragon)
    return True


def spec_breath_lightning(ch: Npc) -> bool:
    """Stock special.c spec_breath_lightning: breathe lightning (see `dragon`)."""
    return dragon(ch, "lightning breath")


def spec_cast_adept(ch: Npc) -> bool | None:
    """Stock special.c spec_cast_adept: cast a helpful spell on a player under level 11 that it can see
    (armor, bless, a cure, or refresh), with a chant. Only half the time a player is found.
    """
    if not ch.is_awake():
        return False
    victim = None
    for vch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a mob in no room raises AttributeError here, as before: stock spec_cast_adept (special.c 483) walks the NULL in_room's people
        vch = instance.characters[vch_id]
        if (
            vch != ch
            and ch.can_see(vch)
            and game_utils.number_bits(1) == 0  # special.c 486
            and not vch.is_npc()
            and vch.level < 11
        ):
            victim = vch
            break

    if victim is None:
        return False

    num = game_utils.number_bits(4)  # special.c 494: switch (number_bits(4)), 0-15
    if num == 0:
        handler_game.act("$n utters the word 'abrazak'.", ch, None, None, merc.TO_ROOM)
        cast("SpellFun", const.skill_table["armor"].spell_fun)(  # a spell's function (see dragon)
            "armor", ch.level, ch, victim, merc.TARGET_CHAR
        )
        return True
    elif num == 1:
        handler_game.act("$n utters the word 'fido'.", ch, None, None, merc.TO_ROOM)
        cast("SpellFun", const.skill_table["bless"].spell_fun)(  # a spell's function (see dragon)
            "bless", ch.level, ch, victim, merc.TARGET_CHAR
        )
        return True
    elif num == 2:
        handler_game.act(
            "$n utters the words 'judicandus noselacri'.", ch, None, None, merc.TO_ROOM
        )
        cast("SpellFun", const.skill_table["cure blindness"].spell_fun)(  # a spell's function (see dragon)
            "cure blindness", ch.level, ch, victim, merc.TARGET_CHAR
        )
        return True
    elif num == 3:
        handler_game.act(
            "$n utters the words 'judicandus dies'.", ch, None, None, merc.TO_ROOM
        )
        cast("SpellFun", const.skill_table["cure light"].spell_fun)(  # a spell's function (see dragon)
            "cure light", ch.level, ch, victim, merc.TARGET_CHAR
        )
        return True
    elif num == 4:
        handler_game.act(
            "$n utters the words 'judicandus sausabru'.", ch, None, None, merc.TO_ROOM
        )
        cast("SpellFun", const.skill_table["cure poison"].spell_fun)(  # a spell's function (see dragon)
            "cure poison", ch.level, ch, victim, merc.TARGET_CHAR
        )
        return True
    elif num == 5:
        handler_game.act(
            "$n utters the word 'candusima'.", ch, None, None, merc.TO_ROOM
        )
        cast("SpellFun", const.skill_table["refresh"].spell_fun)(  # a spell's function (see dragon)
            "refresh", ch.level, ch, victim, merc.TARGET_CHAR
        )
        return True
    elif num == 6:
        handler_game.act(
            "$n utters the words 'judicandus eugzagz'.", ch, None, None, merc.TO_ROOM
        )
        cast("SpellFun", const.skill_table["cure disease"].spell_fun)(  # a spell's function (see dragon)
            "cure disease", ch.level, ch, victim, merc.TARGET_CHAR
        )
        return False


def spec_cast_cleric(ch: Npc) -> bool:
    """Stock special.c spec_cast_cleric: when fighting, cast a harmful cleric spell at one who fights it.
    It rolls a spell and tries again until its level is high enough.
    """
    if ch.position != merc.POS_FIGHTING:
        return False
    victim = None
    for vch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a mob in no room raises AttributeError here, as before: stock spec_cast_cleric (special.c 550) walks the NULL in_room's people
        vch = instance.characters[vch_id]
        # special.c 553, 604, 633, 685: number_bits(2) == 0
        if vch.fighting == ch and game_utils.number_bits(2) == 0:
            victim = vch
            break

    if victim is None:
        return False

    while True:
        # Stock switches on number_bits(4) (0..15); randint(0, 16) added a 17th outcome.
        num = game_utils.number_bits(4)
        if num == 0:
            min_level = 0
            spell = "blindness"
        elif num == 1:
            min_level = 3
            spell = "cause serious"
        elif num == 2:
            min_level = 7
            spell = "earthquake"
        elif num == 3:
            min_level = 9
            spell = "cause critical"
        elif num == 4:
            min_level = 10
            spell = "dispel evil"
        elif num == 5:
            min_level = 12
            spell = "curse"
        elif num == 6:
            min_level = 12
            spell = "change sex"
        elif num == 7:
            min_level = 13
            spell = "flamestrike"
        elif num in [8, 9, 10]:
            min_level = 15
            spell = "harm"
        elif num == 11:
            min_level = 15
            spell = "plague"
        else:
            min_level = 16
            spell = "dispel magic"

        if ch.level >= min_level:
            break

    if spell not in const.skill_table:
        return False
    cast("SpellFun", const.skill_table[spell].spell_fun)(spell, ch.level, ch, victim, merc.TARGET_CHAR)  # a spell's function (see dragon)
    return True


def spec_cast_judge(ch: Npc) -> bool:
    """Stock special.c spec_cast_judge: when fighting, cast high explosive at one who fights it."""
    if ch.position != merc.POS_FIGHTING:
        return False

    victim = None
    for vch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a mob in no room raises AttributeError here, as before: stock spec_cast_judge (special.c 601) walks the NULL in_room's people
        vch = instance.characters[vch_id]
        # special.c 553, 604, 633, 685: number_bits(2) == 0
        if vch.fighting == ch and game_utils.number_bits(2) == 0:
            victim = vch
            break

    if victim is None:
        return False

    spell = "high explosive"
    if spell not in const.skill_table:
        return False
    cast("SpellFun", const.skill_table[spell].spell_fun)(spell, ch.level, ch, victim, merc.TARGET_CHAR)  # a spell's function (see dragon)
    return True


def spec_cast_mage(ch: Npc) -> bool:
    """Stock special.c spec_cast_mage: when fighting, cast a mage spell at one who fights it.
    It rolls a spell and tries again until its level is high enough.
    """
    if ch.position != merc.POS_FIGHTING:
        return False
    victim = None
    for vch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a mob in no room raises AttributeError here, as before: stock spec_cast_mage (special.c 630) walks the NULL in_room's people
        vch = instance.characters[vch_id]
        # special.c 553, 604, 633, 685: number_bits(2) == 0
        if vch.fighting == ch and game_utils.number_bits(2) == 0:
            victim = vch
            break

    if victim is None:
        return False

    while True:
        # Stock switches on number_bits(4) (0..15); randint(0, 16) added a 17th outcome.
        num = game_utils.number_bits(4)
        if num == 0:
            min_level = 0
            spell = "blindness"
        elif num == 1:
            min_level = 3
            spell = "chill touch"
        elif num == 2:
            min_level = 7
            spell = "weaken"
        elif num == 3:
            min_level = 8
            spell = "teleport"
        elif num == 4:
            min_level = 11
            spell = "colour spray"
        elif num == 5:
            min_level = 12
            spell = "change sex"
        elif num == 6:
            min_level = 13
            spell = "energy drain"
        elif num in [7, 8, 9]:
            min_level = 15
            spell = "fireball"
        elif num == 10:
            min_level = 20
            spell = "plague"
        else:
            min_level = 20
            spell = "acid blast"

        if ch.level >= min_level:
            break

    if spell not in const.skill_table:
        return False
    cast("SpellFun", const.skill_table[spell].spell_fun)(spell, ch.level, ch, victim, merc.TARGET_CHAR)  # a spell's function (see dragon)
    return True


def spec_cast_undead(ch: Npc) -> bool:
    """Stock special.c spec_cast_undead: when fighting, cast an undead spell (curse, weaken, chill touch, ...) at one
    who fights it.
    It rolls a spell and tries again until its level is high enough.
    """
    if ch.position != merc.POS_FIGHTING:
        return False

    # Stock special.c 682-690: the loop leaves victim NULL when no fighter
    # passes the roll. The port never set it, so that raised.
    victim = None
    for vch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a mob in no room raises AttributeError here, as before: stock spec_cast_undead (special.c 682) walks the NULL in_room's people

        vch = instance.characters[vch_id]
        # special.c 553, 604, 633, 685: number_bits(2) == 0
        if vch.fighting == ch and game_utils.number_bits(2) == 0:
            victim = vch
            break
    if victim is None:
        return False

    while True:
        # Stock switches on number_bits(4) (0..15); randint(0, 16) added a 17th outcome.
        num = game_utils.number_bits(4)
        if num == 0:
            min_level = 0
            spell = "curse"
        elif num == 1:
            min_level = 3
            spell = "weaken"
        elif num == 2:
            min_level = 6
            spell = "chill touch"
        elif num == 3:
            min_level = 9
            spell = "blindness"
        elif num == 4:
            min_level = 12
            spell = "poison"
        elif num == 5:
            min_level = 15
            spell = "energy drain"
        elif num == 6:
            min_level = 18
            spell = "harm"
        elif num == 7:
            min_level = 21
            spell = "teleport"
        elif num == 8:
            min_level = 20
            spell = "plague"
        else:
            min_level = 18
            spell = "harm"

        if ch.level >= min_level:
            break
    if spell not in const.skill_table:
        return False
    cast("SpellFun", const.skill_table[spell].spell_fun)(spell, ch.level, ch, victim, merc.TARGET_CHAR)  # a spell's function (see dragon)
    return True


def spec_executioner(ch: Npc) -> bool:
    """Stock special.c spec_executioner: yell and attack a visible player flagged KILLER or THIEF in the room."""
    if not ch.is_awake() or ch.fighting is not None:
        return False

    # Stock special.c spec_executioner: each check `{ crime = "..."; break;
    # }` on its first match -- the FIRST killer/thief in room order, not
    # the last. The port never broke, so the loop kept scanning and the
    # LAST match in the room overwrote every earlier one.
    crime = ""
    victim = None
    for vch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a mob in no room raises AttributeError here, as before: stock spec_executioner (special.c 732) walks the NULL in_room's people
        vch = instance.characters[vch_id]
        if not vch.is_npc() and vch.act & PlrFlag.KILLER and ch.can_see(vch):
            victim = vch
            crime = "KILLER"
            break

        if not vch.is_npc() and vch.act & PlrFlag.THIEF and ch.can_see(vch):
            victim = vch
            crime = "THIEF"
            break

    if victim is None:
        return False

    ch.comm &= ~CommFlag.NOSHOUT
    ch.do_yell(
        "%s is a %s!  PROTECT THE INNOCENT!  MORE BLOOOOD!!!" % (victim.name, crime)
    )
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
    return True


def spec_fido(ch: Npc) -> bool:
    """Stock special.c spec_fido: devour the first NPC corpse in the room, and drop its contents on the floor."""
    if not ch.is_awake():
        return False

    for corpse_id in ch.in_room.items:  # ty: ignore[missing-union-attribute] a mob in no room raises AttributeError here, as before: stock spec_fido (special.c 768) walks the NULL in_room's contents
        corpse = instance.items[corpse_id]
        if corpse.item_type != merc.ITEM_CORPSE_NPC:
            continue
        handler_game.act("$n savagely devours a corpse.", ch, None, None, merc.TO_ROOM)
        for item_id in corpse.inventory[:]:
            item = instance.items[item_id]
            corpse.get(item)
            ch.in_room.put(item)  # ty: ignore[missing-union-attribute] the loop above read the room's objects, so it is a room (stock spec_fido, special.c 779, hands obj_to_room the same in_room)

        corpse.extract()
        return True
    return False


def spec_guard(ch: Npc) -> bool:
    """Stock special.c spec_guard: attack a visible KILLER or THIEF in the room with a yell.
    Failing that, attack the most evil fighter in the room who is not fighting the guard.
    """
    if not ch.is_awake() or ch.fighting is not None:
        return False

    max_evil = 300
    ech = None
    crime = ""
    victim = None
    for vch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a mob in no room raises AttributeError here, as before: stock spec_guard (special.c 806) walks the NULL in_room's people
        vch = instance.characters[vch_id]
        if not vch.is_npc() and vch.act & PlrFlag.KILLER and ch.can_see(vch):
            victim = vch
            crime = "KILLER"
            break

        if not vch.is_npc() and vch.act & PlrFlag.THIEF and ch.can_see(vch):
            crime = "THIEF"
            victim = vch
            break

        if vch.fighting and vch.fighting != ch and vch.alignment < max_evil:
            max_evil = vch.alignment
            ech = vch

    if victim:
        buf = "%s is a %s!  PROTECT THE INNOCENT!!  BANZAI!!" % (victim.name, crime)
        ch.comm &= ~CommFlag.NOSHOUT
        ch.do_yell(buf)
        fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
        return True

    if ech:
        handler_game.act(
            "$n screams 'PROTECT THE INNOCENT!!  BANZAI!!", ch, None, None, merc.TO_ROOM
        )
        fight.multi_hit(ch, ech, merc.TYPE_UNDEFINED)
        return True
    return False


def spec_janitor(ch: Npc) -> bool:
    """Stock special.c spec_janitor: pick up the first thing it may take that is a drink container, trash, or costs
    under 10."""
    if not ch.is_awake():
        return False

    for trash_id in ch.in_room.items:  # ty: ignore[missing-union-attribute] a mob in no room raises AttributeError here, as before: stock spec_janitor (special.c 858) walks the NULL in_room's contents
        trash = instance.items[trash_id]
        if not trash.wear_flags & WearFlag.TAKE or not ch.can_loot(trash):
            continue
        if (
            trash.item_type == merc.ITEM_DRINK_CON
            or trash.item_type == merc.ITEM_TRASH
            or trash.cost < 10
        ):
            handler_game.act("$n picks up some trash.", ch, None, None, merc.TO_ROOM)
            ch.in_room.get(trash)  # ty: ignore[missing-union-attribute] the loop above read the room's objects, so it is a room
            ch.put(trash)
            return True
    return False


pos = 0
move = False
path = ""


def spec_mayor(ch: Npc) -> bool:
    """Stock special.c spec_mayor: walk the mayor's route from the module's path string. It opens the gate at 6 and
    closes it at 20.
    When fighting it casts like a mage. It always gives back False.
    """
    open_path = "W3a3003b33000c111d0d111Oe333333Oe22c222112212111a1S."

    close_path = "W3a3003b33000c111d0d111CE333333CE22c222112212111a1S."

    global pos, move, path

    if not move:
        if handler_game.time_info.hour == 6:
            path = open_path
            move = True
            pos = 0

        if handler_game.time_info.hour == 20:
            path = close_path
            move = True
            pos = 0

    if ch.fighting is not None:
        return spec_cast_mage(ch)
    if not move or ch.position < merc.POS_SLEEPING:
        return False

    if path[pos] == "0" or path[pos] == "1" or path[pos] == "2" or path[pos] == "3":
        handler_ch.move_char(ch, int(path[pos]), False)
    elif path[pos] == "W":
        ch.position = merc.POS_STANDING
        handler_game.act("$n awakens and groans loudly.", ch, None, None, merc.TO_ROOM)
    elif path[pos] == "S":
        ch.position = merc.POS_SLEEPING
        handler_game.act("$n lies down and falls asleep.", ch, None, None, merc.TO_ROOM)
    elif path[pos] == "a":
        handler_game.act("$n says 'Hello Honey!'", ch, None, None, merc.TO_ROOM)
    elif path[pos] == "b":
        handler_game.act(
            "$n says 'What a view!  I must do something about that dump!'",
            ch,
            None,
            None,
            merc.TO_ROOM,
        )
    elif path[pos] == "c":
        handler_game.act(
            "$n says 'Vandals!  Youngsters have no respect for anything!'",
            ch,
            None,
            None,
            merc.TO_ROOM,
        )
    elif path[pos] == "d":
        handler_game.act("$n says 'Good day, citizens!'", ch, None, None, merc.TO_ROOM)
    elif path[pos] == "e":
        handler_game.act(
            "$n says 'I hereby declare the city of Midgaard open!'",
            ch,
            None,
            None,
            merc.TO_ROOM,
        )
    elif path[pos] == "E":
        handler_game.act(
            "$n says 'I hereby declare the city of Midgaard closed!'",
            ch,
            None,
            None,
            merc.TO_ROOM,
        )
    elif path[pos] == "O":
        # do_function(ch, &do_unlock, "gate" ) */
        ch.do_open("gate")
    elif path[pos] == "C":
        ch.do_close("gate")
        # do_function(ch, &do_lock, "gate" ) */
    elif path[pos] == ".":
        move = False
    pos += 1
    return False


def spec_poison(ch: Npc) -> bool:
    """Stock special.c spec_poison: when fighting, with a chance of twice its level in percent, bite the victim and
    cast poison."""
    if (
        ch.position != merc.POS_FIGHTING
        or not ch.fighting
        or game_utils.number_percent() > 2 * ch.level  # special.c 987
    ):
        return False
    victim = ch.fighting
    handler_game.act("You bite $N!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n bites $N!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n bites you!", ch, None, victim, merc.TO_VICT)
    cast("SpellFun", const.skill_table["poison"].spell_fun)(  # a spell's function (see dragon)
        "poison", ch.level, ch, victim, merc.TARGET_CHAR
    )
    return True


def _umin_roll(cap: int) -> int:
    """Stock special.c 1028 and 1032: `UMIN(number_range(1,20), cap)`. UMIN
    is a macro (merc.h 1801), `((a) < (b) ? (a) : (b))`, so number_range
    runs once for the test and AGAIN for the result when the first roll is
    the smaller."""
    if game_utils.number_range(1, 20) < cap:
        return game_utils.number_range(1, 20)
    return cap


def spec_thief(ch: Npc) -> bool:
    """Stock special.c spec_thief: when standing, take gold and silver from a player in the room (1 time in 32 per
    player).
    It may be caught, awake and 1 in level+1, and then steals nothing.
    """
    if ch.position != merc.POS_STANDING:
        return False

    for victim_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a mob in no room raises AttributeError here, as before: stock spec_thief (special.c 1008) walks the NULL in_room's people

        victim = instance.characters[victim_id]
        if (
            victim.is_npc()
            or victim.level >= merc.LEVEL_IMMORTAL
            or game_utils.number_bits(5) != 0  # special.c 1014
            or not ch.can_see(victim)
            or hooks.refusal(ch, "steal", victim)
        ):
            continue

        if state_checks.IS_AWAKE(victim) and game_utils.number_range(0, ch.level) == 0:
            handler_game.act(
                "You discover $n's hands in your wallet!",
                ch,
                None,
                victim,
                merc.TO_VICT,
            )
            handler_game.act(
                "$N discovers $n's hands in $S wallet!",
                ch,
                None,
                victim,
                merc.TO_NOTVICT,
            )
            return True
        else:
            gold = game_utils.c_div(victim.gold * _umin_roll(game_utils.c_div(ch.level, 2)), 100)
            gold = min(gold, ch.level * ch.level * 10)
            ch.gold += gold
            victim.gold -= gold
            silver = game_utils.c_div(victim.silver * _umin_roll(game_utils.c_div(ch.level, 2)), 100)
            silver = min(silver, ch.level * ch.level * 25)
            ch.silver += silver
            victim.silver -= silver
            return True
    return False


spec_table: dict[str, SpecFun] = {
    "spec_breath_any": spec_breath_any,
    "spec_breath_acid": spec_breath_acid,
    "spec_breath_fire": spec_breath_fire,
    "spec_breath_frost": spec_breath_frost,
    "spec_breath_gas": spec_breath_gas,
    "spec_breath_lightning": spec_breath_lightning,
    "spec_cast_adept": spec_cast_adept,
    "spec_cast_cleric": spec_cast_cleric,
    "spec_cast_judge": spec_cast_judge,
    "spec_cast_mage": spec_cast_mage,
    "spec_cast_undead": spec_cast_undead,
    "spec_executioner": spec_executioner,
    "spec_fido": spec_fido,
    "spec_guard": spec_guard,
    "spec_janitor": spec_janitor,
    "spec_mayor": spec_mayor,
    "spec_poison": spec_poison,
    "spec_thief": spec_thief,
    "spec_nasty": spec_nasty,
    "spec_troll_member": spec_troll_member,
    "spec_ogre_member": spec_ogre_member,
    "spec_patrolman": spec_patrolman,
}


SPECIALS = registry.Kind("special procedure", spec_table)


def run(ch: Npc) -> bool | None:
    """Do what a mob's special procedure does, at its turn in mobile_update.
    A name that no loaded code has does nothing."""
    spec_fun = spec_table.get(ch.spec_fun or "")
    return spec_fun(ch) if spec_fun else False
