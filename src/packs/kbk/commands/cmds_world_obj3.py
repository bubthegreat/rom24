"""KBK's own object commands (KBK act_obj.c): dual, request, demand, embalm,
butcher, skin, trophy and ranger staff. Stock has none of them."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    fight,
    game_utils,
    handler_game,
    instance,
    merc,
    nanny,
    object_creator,
    prog_triggers,
    state_checks,
)

if TYPE_CHECKING:
    from collections.abc import Sequence

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK merc.h 868, 1288-1298, 1380-1385.
MOB_VNUM_KNIGHT = 4501
OBJ_VNUM_SACK, OBJ_VNUM_STEAK, OBJ_VNUM_RANGER_STAFF, OBJ_VNUM_PONCHO = 2901, 2902, 2905, 2907
BODY_PARTS = (12, 13, 14, 15, 16, 17)  # severed head, torn heart, sliced arm, sliced leg, guts, brains


# --- helpers -----------------------------------------------------------------------------


def _learned(ch: Living, name: str) -> int:
    """KBK's `ch->pcdata->learned[gsn]`. A mob has no pcdata, and KBK's C
    would crash there: a mob gets its get_skill."""
    return cast("Pc", ch).learned.get(name, 0) if ch.is_pc else ch.get_skill(name)


def _below_level(ch: Living, name: str) -> bool:
    """KBK's `ch->level < skill_table[gsn].skill_level[ch->class]`. A mob's
    class is 0 in KBK's C: the warrior."""
    guild = ch.guild if ch.is_pc and ch.guild is not None else const.guild_table["warrior"]
    return ch.level < guild.level_of(const.skill_table[name])


def _improve(ch: Living, name: str, success: bool, mult: int) -> None:
    if ch.is_pc:
        cast("Pc", ch).check_improve(name, success, mult)


def _is_good(ch: Living) -> bool:
    return ch.alignment >= 1  # KBK merc.h 3262


def _is_evil(ch: Living) -> bool:
    return ch.alignment <= -1  # KBK merc.h 3263


def _is_cabal_item(obj: Items) -> bool:
    """KBK act_info.c 4433 isCabalItem: a cabal's own item. The cabals are not
    here yet, so no object is one."""
    return False


def _after_three_words(text: str) -> str:
    """KBK's three one_argument calls over a short description ("the corpse of
    the cityguard" gives "the cityguard")."""
    for _ in range(3):
        text, _word = game_utils.read_word(text)
    return text


def _affect(ch: Living, name: str, duration: int) -> None:
    """KBK's skill timer: an affect of the skill's type that does nothing
    else. KBK's aftype is not kept here."""
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = name
    af.level = ch.level
    af.duration = duration
    af.location = merc.APPLY_NONE
    af.modifier = 0
    af.bitvector = 0
    ch.affect_add(af)


def _myell(ch: Living, argument: str) -> None:
    """KBK act_comm.c 1358 do_myell: a yell for help, heard in the area.
    KBK garbles it for one under the spell garble, which is not here yet;
    the cabal enforcer's "yells in panic" waits for the cabals."""
    if ch.invis_level >= merc.LEVEL_HERO:
        return
    if ch.comm & api.CommFlag.NOSHOUT:
        ch.send("You can't yell.\n")
        return
    if not argument:
        ch.send("Yell what?\n")
        return
    if state_checks.is_affected(ch, "tigerclaw"):
        ch.send("Your throat constricts too painfully.\n")
        return
    if state_checks.is_affected(ch, "gag"):
        ch.send("You find difficultly talking.\n")
        return
    if state_checks.is_affected(ch, "deafen"):
        argument = argument.upper()
    handler_game.act("You yell '$t'", ch, argument, None, merc.TO_CHAR)
    area = cast("Room", ch.in_room).area
    for d in merc.descriptor_list:
        other = cast("Living | None", d.character)
        if (
            d.is_connected(nanny.con_playing)
            and other is not None
            and other is not ch
            and other.in_room is not None
            and other.in_room.area == area
            and not other.comm & api.CommFlag.QUIET
        ):
            handler_game.act("$n yells '$t'", ch, argument, other, merc.TO_VICT)


def _hands_over(ch: Living, victim: Living, obj: Items) -> None:
    """The end of request and demand: KBK act_obj.c 3165-3174, 3584-3593."""
    if obj.equipped_to:
        handler_game.act("$n stops using $p.", victim, obj, None, merc.TO_ROOM)
        handler_game.act("You stop using $p.", victim, obj, None, merc.TO_CHAR)
    handler_game.act("$N gives $p to $n.", ch, obj, victim, merc.TO_NOTVICT)
    handler_game.act("$N gives you $p.", ch, obj, victim, merc.TO_CHAR)


def _too_much(ch: Living, obj: Items) -> str | None:
    if ch.carry_weight + obj.get_weight() > ch.can_carry_w():
        return "weight"
    if ch.carry_number + 1 > ch.can_carry_n():
        return "number"
    return None


# --- dual --------------------------------------------------------------------------------


@api.command("dual", pos=merc.POS_RESTING)
def do_dual(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 1952 do_dual, and the first checks of dual_obj (4660).
    The engine has no slot for a second weapon, so the wielding itself
    does not work yet."""
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    if not arg:
        ch.send("Dual wield what?\n")
        return
    if ch.is_npc() and ch.is_affected(api.AffectFlag.CHARM):
        ch.send("A mob wearing eq? Ha!\n")
        return
    obj = ch.get_item_carry(arg, ch)
    if obj is None:
        ch.send("You do not have that item.\n")
        return
    if not obj.wear_flags & api.WearFlag.WIELD:
        ch.send("You can't dual wield that.\n")
        return
    if (
        (ch.size < merc.SIZE_LARGE and obj.weapon_flags & api.WeaponFlag.TWO_HANDED)
        or obj.value[0] in ("staff", "polearm", "spear")
    ):
        ch.send("You can't dual wield a two-handed weapon.\n")
        return
    ch.send("Dual wielding does not work yet: there is no slot for a second weapon.\n")


# --- request and demand --------------------------------------------------------------------


@api.command("request", pos=merc.POS_STANDING)
def do_request(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 3007 do_request: a good character asks a good mob for a
    thing it has."""
    ch = ctx.ch
    target_name, i_name = game_utils.read_word(ctx.arg)
    _rest, m_name = game_utils.read_word(target_name)
    if ch.is_npc():
        return
    if not i_name or not m_name:
        ch.send("Request what of whom?\n")
        return
    victim = ch.get_char_room(m_name)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if state_checks.is_affected(ch, "request timer"):
        ch.send("You are still in conemplation of the last act of generosity.\n")
        return
    if not victim.is_npc():
        ch.send("Why not ask for it yourself?\n")
        return
    mob = cast("Npc", victim)
    for refused, line in (
        (mob.vnum == MOB_VNUM_KNIGHT, "Do not dare to request my belongings!"),
        (not _is_good(victim), "You dare to ask for my belongings!"),
        (not _is_good(ch), "You are unworthy to ask for anything!"),
    ):
        if refused:
            victim.do_say(line)
            victim.do_murder(ch.name)
            return
    obj = victim.get_item_list(i_name, victim.items)
    if obj is None or not ch.can_see_item(obj):
        ch.send("They do not have that object.\n")
        return
    if not victim.can_see(ch):
        victim.do_say("I don't give to those I can't see.")
        return
    if not victim.can_see_item(obj):
        victim.do_say("I'm afraid I can't see it.")
        return
    if victim.level >= ch.level + 8:
        victim.do_say("All in good time, my child.")
        return
    if ch.move < obj.level:
        victim.do_say("You look tired, perhaps you should rest a bit first.")
        return
    if (obj.equipped_to and obj.extra_flags & api.ExtraFlag.NO_REMOVE) or obj.extra_flags & api.ExtraFlag.NO_DROP:
        victim.do_say("Alas, I am unable to let go of it.")
        return
    too_much = _too_much(ch, obj)
    if too_much:
        victim.do_say("You can't carry that %s, I'm afraid." % ("much weight" if too_much == "weight" else "many items"))
        return
    if _is_cabal_item(obj):
        handler_game.act("A bolt from the heavens comes down and smites $n!", ch, obj, None, merc.TO_ROOM)
        handler_game.act("A bolt from the heavens comes down and smites you!", ch, obj, None, merc.TO_CHAR)
        fight.raw_kill(ch)
        return
    handler_game.act("$n requests $p from $N.", ch, obj, victim, merc.TO_ROOM)
    _hands_over(ch, victim, obj)
    victim.get(obj)
    ch.put(obj)
    prog_triggers.fire_object("give", obj, ch, victim=mob)
    prog_triggers.fire_give(mob, ch, obj, ch.in_room)
    ch.send("You stop and contemplate the goodness you have seen in the world.\n")
    ch.move -= obj.level
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 6)
    handler_game.wiznet(
        "%s has requested %s (%d) from %s in room %d."
        % (ch.name, instance.item_templates[obj.vnum].short_descr, obj.vnum, victim.short_descr, cast("Room", ch.in_room).vnum),
        ch, None, 0, 0, 0,
    )


def _attacked(ch: Living, victim: Living) -> None:
    _myell(ch, "Help! I'm being attacked by %s!" % victim.short_descr)
    fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)


@api.command("demand", pos=merc.POS_STANDING)
def do_demand(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 3455 do_demand: a bully takes a thing from a mob."""
    ch = ctx.ch
    target_name, i_name = game_utils.read_word(ctx.arg)
    _rest, m_name = game_utils.read_word(target_name)
    chance = _learned(ch, "demand")
    if chance == 0 or _below_level(ch, "demand"):
        ch.send("You are hardly intimidating enough to demand off others.\n")
        return
    if ch.is_npc():
        return
    victim = ch.get_char_room(m_name)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if not victim.is_npc():
        ch.send("Why not just threaten them in person?\n")
        return
    vlevel = victim.level
    chance = game_utils.c_div(chance, 2) + 3 * ch.level - 2 * vlevel
    if _is_good(victim):
        chance -= 4 * vlevel
    elif _is_evil(victim):
        chance -= 2 * vlevel
    else:
        chance -= 3 * vlevel
    vlevel += 8
    obj = victim.get_item_list(i_name, victim.items)
    if obj is None or not ch.can_see_item(obj):
        ch.send("They do not have that object.\n")
        return
    if vlevel > ch.level or game_utils.number_percent() > chance:
        _improve(ch, "demand", False, 2)
        victim.do_say("I don't think i'd give my belongings to one as weak as you!")
        _attacked(ch, victim)
        return
    if not victim.can_see(ch):
        handler_game.act("$N tells you, 'I can't give to those i can't see.'", ch, None, victim, merc.TO_CHAR)
        return
    if not victim.can_see_item(obj):
        handler_game.act("$N tells you, 'I can't see such an object.'", ch, None, victim, merc.TO_CHAR)
        return
    if obj.level > ch.level + 8:
        victim.do_say("That item is far to precious to hand over to scum like you!")
        _attacked(ch, victim)
        return
    if ch.move < obj.level:
        handler_game.act("$N tells you, 'Hah! You couldn't even get away if i chased you!'.", ch, None, victim, merc.TO_CHAR)
        _attacked(ch, victim)
        return
    if ch.hit < game_utils.c_div(ch.max_hit * 3, 7):
        victim.do_say("Hah! You look weak enough that even I could kill you!")
        _attacked(ch, victim)
        return
    if ch.mana < 30:
        ch.send("You don't have the mana.\n")
        return
    if (obj.equipped_to and obj.extra_flags & api.ExtraFlag.NO_REMOVE) or obj.extra_flags & api.ExtraFlag.NO_DROP:
        handler_game.act("$N tells you, 'I'm unable to release $p'.", ch, obj, victim, merc.TO_CHAR)
        handler_game.act("$N cowers back from you in fright.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$N cowers back from $n in fright.", ch, None, victim, merc.TO_NOTVICT)
        return
    too_much = _too_much(ch, obj)
    if too_much == "weight":
        handler_game.act("$N tells you, 'You can't carry the weight $n.'", ch, None, victim, merc.TO_CHAR)
        return
    if too_much == "number":
        handler_game.act("$N tells you, 'You can't carry that many items $n.'", ch, None, victim, merc.TO_CHAR)
        return
    handler_game.act("$N caves in to the bully tactics of $n.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$N shivers in fright and caves in to your bully tactics.", ch, None, victim, merc.TO_CHAR)
    _hands_over(ch, victim, obj)
    _improve(ch, "demand", True, 2)
    state_checks.WAIT_STATE(ch, 24)
    victim.get(obj)
    ch.put(obj)
    ch.mana -= 30
    ch.hit -= 30


# --- corpses -------------------------------------------------------------------------------


@api.command("embalm", pos=merc.POS_STANDING, show=0)
def do_embalm(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 3203 do_embalm: a corpse lasts longer."""
    ch = ctx.ch
    if ch.get_skill("embalm") == 0 or _below_level(ch, "embalm"):
        ch.send("You don't know how to embalm corpses.\n")
        return
    _rest, arg = game_utils.read_word(ctx.arg)
    if not arg:
        ch.send("Embalm what?\n")
        return
    corpse = ch.get_item_here(arg)
    if corpse is None:
        ch.send("You don't have that item to embalm.\n")
        return
    if corpse.item_type != merc.ITEM_CORPSE_NPC:
        handler_game.act("$p isn't a corpse you can embalm.\n", ch, corpse, None, merc.TO_CHAR)
        return
    if corpse.value[4] == 1:
        ch.send("That corpse has already been embalmed.\n")
        return
    if game_utils.number_percent() > _learned(ch, "embalm"):
        handler_game.act("You spill your embalming fluids all over $p, ruining it.", ch, corpse, None, merc.TO_CHAR)
        handler_game.act("$n spills embalming fuilds over $p and ruins it.", ch, corpse, None, merc.TO_ROOM)
        _improve(ch, "embalm", False, 4)
        corpse.extract()
        return
    handler_game.act("$n embalms $p!", ch, corpse, None, merc.TO_ROOM)
    handler_game.act("You succeed in embalming $p.", ch, corpse, None, merc.TO_CHAR)
    corpse.timer += game_utils.c_div(ch.level, 2)
    corpse.value[4] = 1
    _improve(ch, "embalm", False, 4)  # KBK's C counts even a success as a failure


def _nth_corpse(ch: Living, argument: str, where: Sequence[int], carried: bool) -> Items | None:
    """KBK's search of butcher and skin: number_argument over the whole
    argument, and an empty name matches anything."""
    number, arg1 = game_utils.number_argument(argument)
    found, count = None, 0
    for number_id in where:
        thing = instance.items[number_id]
        if carried and thing.equipped_to:
            continue
        if ch.can_see_item(thing) and (not arg1 or game_utils.is_name(arg1, thing.name)):
            count += 1
            if count == number:
                found = thing
    return found


def _empty_into_room(ch: Living, corpse: Items) -> None:
    room = cast("Room", ch.in_room)
    for number_id in corpse.inventory[:]:
        thing = instance.items[number_id]
        corpse.get(thing)
        room.put(thing)


def _make(vnum: int, level: int) -> Items:
    return object_creator.create_item(instance.item_templates[vnum], level)


@api.command("butcher", pos=merc.POS_STANDING, show=0)
def do_butcher(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 977 do_butcher: a corpse in the room becomes a steak."""
    ch = ctx.ch
    if ch.get_skill("butcher") == 0 or _below_level(ch, "butcher"):
        ch.send("But you don't know how to butcher.\n")
        return
    corpse = _nth_corpse(ch, ctx.arg, cast("Room", ch.in_room).items, False)
    if corpse is None:
        ch.send("You don't have that.\n")
        return
    if corpse.item_type not in (merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC):
        ch.send("You can only butcher a corpse.\n")
        return
    if game_utils.number_percent() > _learned(ch, "butcher"):
        handler_game.act("You fail and destroy $p.", ch, corpse, None, merc.TO_CHAR)
        handler_game.act("$n tries to butcher a corpse but fails and destroys it.", ch, None, None, merc.TO_ROOM)
        corpse.extract()
        return
    handler_game.act("$n butchers $p.", ch, corpse, None, merc.TO_ROOM)
    handler_game.act("You butcher $p.", ch, corpse, None, merc.TO_CHAR)
    _empty_into_room(ch, corpse)
    steak = _make(OBJ_VNUM_STEAK, 1)
    steak.level = corpse.level
    name = _after_three_words(corpse.short_descr)
    steak.short_descr = "a steak of %s" % name
    steak.description = "a steak of %s is here." % name
    cast("Room", ch.in_room).put(steak)
    corpse.extract()


@api.command("skin", pos=merc.POS_STANDING, show=0)
def do_skin(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 869 do_skin: a carried corpse becomes a ranger's sack."""
    ch = ctx.ch
    if ch.get_skill("skin") == 0 or _below_level(ch, "skin"):
        ch.send("But you don't know how to skin a corpse.\n")
        return
    if state_checks.is_affected(ch, "skin"):
        ch.send("You do not feel up to fashioning a new skin yet.\n")
        return
    if ch.mana < 25:
        ch.send("You don't have the mana.\n")
        return
    corpse = _nth_corpse(ch, ctx.arg, ch.items, True)
    if corpse is None:
        ch.send("You don't have that.\n")
        return
    if corpse.item_type not in (merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC):
        ch.send("You can only skin a corpse you are carrying.\n")
        return
    if game_utils.number_percent() > _learned(ch, "skin"):
        handler_game.act("You fail and destroy $p.", ch, corpse, None, merc.TO_CHAR)
        handler_game.act("$n tries to skin a corpse but fails and destroys it.", ch, None, None, merc.TO_ROOM)
        corpse.extract()
        ch.mana -= 25
        return
    handler_game.act("$n brutally skins $p and fashions $mself a bloody sack.", ch, corpse, None, merc.TO_ROOM)
    handler_game.act("You skin $p and make a new rangers sack!", ch, corpse, None, merc.TO_CHAR)
    _empty_into_room(ch, corpse)
    sack = _make(OBJ_VNUM_SACK, 1)
    sack.level = corpse.level
    name = _after_three_words(corpse.short_descr)
    sack.short_descr = "a sack made from the skin of %s" % name
    sack.description = "a bloody sack fashioned from the torn skin of %s is here." % name
    ch.put(sack)
    corpse.extract()
    ch.mana -= 25
    _affect(ch, "skin", 24)


@api.command("trophy", pos=merc.POS_RESTING)
def do_trophy(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 3360 do_trophy: a body part becomes a poncho."""
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    chance = ch.get_skill("trophy")
    if chance == 0 or _below_level(ch, "trophy"):
        ch.send("Huh?\n")
        return
    if state_checks.is_affected(ch, "trophy"):
        ch.send("You don't feel up to making a new trophy yet.\n")
        return
    if ch.mana < 30:
        ch.send("You don't have the mana.\n")
        return
    obj = ch.get_item_carry(arg, ch)
    if obj is None or not arg:
        ch.send("Make a trophy from what body part?\n")
        return
    if obj.vnum not in BODY_PARTS:
        ch.send("You can't make a trophy from that.\n")
        return
    if game_utils.number_percent() > chance:
        handler_game.act("$n tries to make a trophy from $p but destroys it.", ch, obj, None, merc.TO_ROOM)
        ch.send("You fail and destroy it.\n")
        _improve(ch, "trophy", False, 1)
        ch.mana -= 15
        obj.extract()
        return
    handler_game.act("$n makes a poncho from $p.", ch, obj, None, merc.TO_ROOM)
    handler_game.act("You make a bloody trophy from $p.", ch, obj, None, merc.TO_CHAR)
    ch.mana -= 30
    poncho = _make(OBJ_VNUM_PONCHO, 0)
    name = _after_three_words(obj.short_descr)
    poncho.level = ch.level
    poncho.short_descr = "a poncho from the carcass of %s" % name
    poncho.description = "A blood stained poncho from the remains of %s lies here." % name
    poncho.timer = 58
    ch.put(poncho)
    obj.extract()
    _affect(ch, "trophy", 60)
    _improve(ch, "trophy", True, 1)


# --- ranger staff --------------------------------------------------------------------------

# KBK act_obj.c 4103-4162: below each level, the staff's (number, dice).
_STAFF = (
    (32, 6, 5), (34, 11, 3), (36, 5, 8), (38, 6, 7), (40, 6, 7), (42, 5, 9), (44, 5, 9),
    (46, 5, 9), (47, 13, 3), (48, 6, 8), (49, 8, 6), (50, 8, 6),
)


@api.command("ranger staff", pos=merc.POS_STANDING)
def do_ranger_staff(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 4084 do_ranger_staff: a ranger fashions a staff."""
    ch = ctx.ch
    if ch.get_skill("ranger staff") == 0:
        ch.send("Huh?\n")
        return
    staff = _make(OBJ_VNUM_RANGER_STAFF, 0)
    ch_level = ch.level
    if game_utils.number_percent() < 50:
        ch_level -= game_utils.number_range(0, 3)
    else:
        ch_level += game_utils.number_range(0, 2)
    number, dice = next(((n, d) for below, n, d in _STAFF if ch_level < below), (6, 9))
    bonus = game_utils.c_div(ch.level, 4)
    for location in (merc.APPLY_HITROLL, merc.APPLY_DAMROLL):
        af = handler_game.AFFECT_DATA()
        af.where = merc.TO_OBJECT
        af.type = "ranger staff"
        af.level = ch.level
        af.duration = -1
        af.location = location
        af.modifier = bonus
        af.bitvector = 0
        staff.affect_add(af)
    staff.level = ch.level
    staff.value[1] = number
    staff.value[2] = dice
    ch.put(staff)
    handler_game.act("$n fashions $p!", ch, staff, None, merc.TO_ROOM)
    handler_game.act("You fashion $p!", ch, staff, None, merc.TO_CHAR)
