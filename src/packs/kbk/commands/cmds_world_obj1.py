"""KBK's get, take, drop, put, give, sacrifice, junk, value and steal (KBK act_obj.c).

Each takes the place of stock's command of the same name. Each keeps the
refusals (hooks.refused) that stock's makes, at the same place: ghosts.py and
limits.py answer them.

Coins: KBK has only gold, and its money object holds the gold in value[0].
The engine's money holds silver in value[0] and gold in value[1]
(object_creator.create_money). These commands keep the engine's money, so no
coin is lost; what KBK says of coins (only gold) they say as KBK does.

Not here yet, each named where KBK has it:
- KBK's spirits (pcdata->death_status, HAS_DIED) and its short ghosts
  (ch->ghost): no state for them.
- Cabal items (isCabalItem, cabal_table): there is no cabal table.
  ``_is_cabal_item`` answers False until there is one.
- A newbie may not loot (can_loot, pcdata->newbie): no newbie state.
- The drop and give progs of an object, and a mob's bribe prog: the engine
  has no such trigger; drop and give fire "object drop" and "object give",
  which nothing registers yet.
- damage_newer's own noun ("The poisonous corpse"): stock's damage message
  is shown until KBK's damage is here.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    fight,
    game_utils,
    handler_game,
    hooks,
    instance,
    merc,
    nanny,
    object_creator,
    prog_triggers,
    shop_utils,
    state_checks,
)
from rom24.flags import AffectFlag, CommFlag, ContainerFlag, ExtraFlag, PlrFlag, WearFlag, WizFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK's flags (flags/flags.py names them; the same name and bit again change nothing).
MALEDICTED = api.flag(api.ExtraFlag, "maledicted", 1 << 31)
LEADER = api.flag(api.WeaponFlag, "leader", 1 << 12)
INNER_GUARDIAN = api.flag(api.ActFlag, "inner_guardian", 1 << 3)


# --- KBK's helpers ---------------------------------------------------------------------


def _is_all_form(word: str) -> bool:
    """`all` or `all.<x>`: KBK's `!str_cmp(arg, "all") || !str_prefix("all.", arg)`."""
    return word == "all" or word.startswith("all.")


def _sneaking(ch: Living) -> bool:
    return bool(ch.is_affected(AffectFlag.SNEAK))


def _is_cabal_item(item: Items) -> bool:
    """KBK act_info.c 4433 isCabalItem: the item of a cabal in cabal_table.
    Stub: no cabal table is here yet, so nothing is a cabal item."""
    return False


def _held(item: Items) -> object:
    return item.packs["kbk"]


def _limtotal(item: Items) -> int:
    """KBK's obj->pIndexData->limtotal: the template's limit (sections.py)."""
    index = instance.item_templates.get(item.vnum)
    return cast("int", getattr(_held(index), "limit", 0)) if index else 0


def _is_leader_weapon(item: Items) -> bool:
    return item.item_type == merc.ITEM_WEAPON and bool(cast("int", item.value[4]) & LEADER)


def _people(room: Room | None) -> list[Living]:
    return [instance.characters[number] for number in room.people] if room else []


def _imm_in_room(fmt: str, ch: Living) -> None:
    """KBK comm.c 3092, act(..., TO_IMMINROOM): to each immortal in the room
    but ch who sees ch."""
    for to in _people(ch.in_room):
        if to is not ch and state_checks.IS_IMMORTAL(to) and to.can_see(ch):
            handler_game.act(fmt, ch, None, to, merc.TO_VICT)


def _can_loot(ch: Living, item: Items) -> bool:
    """KBK act_obj.c 64-85 can_loot: anyone may loot a player's corpse, but a
    charmed mob. KBK logs the looting and adds to ch->pause, which is not
    here; a newbie may not (pcdata->newbie, not here either)."""
    if item.item_type != merc.ITEM_CORPSE_PC:
        return True
    return not (ch.is_npc() and ch.is_affected(AffectFlag.CHARM))


def _is_owner(ch: Living, corpse: Items) -> bool:
    """KBK act_obj.c 4203 is_owner. KBK's cloak form keeps the original name;
    a name does not change here, so both are ch.name."""
    return ch.name.lower() == (corpse.owner or "").lower()


def _skill_level(ch: Living, name: str) -> int:
    """KBK's skill_table[sn].skill_level[ch->class]. A mob's class is 0 in KBK;
    here a mob has none, so it is never too low."""
    if ch.is_npc() or ch.guild is None:
        return 0
    return ch.guild.level_of(const.skill_table[name])


def _improve(ch: Living, name: str, success: bool, mult: int) -> None:
    if ch.is_pc:
        cast("Pc", ch).check_improve(name, success, mult)  # Pc: is_pc above


def _myell(ch: Living, text: str) -> None:
    """KBK act_comm.c 1358 do_myell: a yell that is not typed. KBK's garble
    (the garble spell) and the enforcers' "yells in panic" wait for those
    parts."""
    if ch.invis_level >= merc.LEVEL_HERO:
        return
    if ch.comm & CommFlag.NOSHOUT:
        ch.send("You can't yell.\n")
        return
    if not text:
        ch.send("Yell what?\n")
        return
    if ch.is_affected("tigerclaw"):
        ch.send("Your throat constricts too painfully.\n")
        return
    if ch.is_affected("gag"):
        ch.send("You find difficultly talking.\n")
        return
    if ch.is_affected("deafen"):
        text = text.upper()
    handler_game.act("You yell '$t'", ch, text, None, merc.TO_CHAR)
    area = cast("Room", ch.in_room).area
    for d in merc.descriptor_list:
        other = cast("Living", d.character)  # Living: a playing descriptor holds its character
        if (
            d.is_connected(nanny.con_playing)
            and other is not ch
            and other.in_room is not None
            and other.in_room.area == area
            and not other.comm & CommFlag.QUIET
        ):
            handler_game.act("$n yells '$t'", ch, text, other, merc.TO_VICT)


# --- get and take ------------------------------------------------------------------------


def get_obj(ch: Living, item: Items, container: Items | None) -> None:
    """KBK act_obj.c 116-224 get_obj. KBK's cant_carry (3312) is always FALSE,
    so the burn that do_get asks of it never comes."""
    if not item.wear_flags & WearFlag.TAKE:
        ch.send("You can't take that.\n")
        return
    if item.item_type == merc.ITEM_CORPSE_PC and not state_checks.IS_IMMORTAL(ch):
        ch.send("You can't take that.\n")
        return
    if (item.owner or "").lower() != ch.name.lower() and _is_leader_weapon(item) and not state_checks.IS_IMMORTAL(ch):
        handler_game.act("As $p comes into contact with $n's hands, it zaps $m and $e drops it.", ch, item, None, merc.TO_ROOM)
        handler_game.act("As $p comes into contact with your hands, it zaps you and you drop it.", ch, item, None, merc.TO_CHAR)
        return
    if ch.carry_number + item.get_number() > ch.can_carry_n():
        handler_game.act("$d: you can't carry that many items.", ch, None, item.name, merc.TO_CHAR)
        return
    in_obj = item.in_item
    if (in_obj is None or in_obj._environment != ch.instance_id) and (
        state_checks.get_carry_weight(ch) + item.get_weight() > ch.can_carry_w()
    ):
        handler_game.act("$d: you can't carry that much weight.", ch, None, item.name, merc.TO_CHAR)
        return
    if not _can_loot(ch, item):
        handler_game.act("Corpse looting is not permitted.", ch, None, None, merc.TO_CHAR)
        return
    if hooks.refused(ch, "take", item):  # as stock's get_item (handler_item.py)
        return
    if item.in_room:
        for gch in _people(item.in_room):
            if gch.on == item.instance_id:
                handler_game.act("$N appears to be using $p.", ch, item, gch, merc.TO_CHAR)
                return
    if container is not None:
        if container.vnum == merc.OBJ_VNUM_CORPSE_PC and container.extra_flags & MALEDICTED:
            # KBK's ch->ghost == 0 (no short ghost here) and damage_newer's
            # noun "The poisonous corpse": stock's damage until KBK's is here.
            fight.damage(ch, ch, 50, merc.TYPE_UNDEFINED, merc.DAM_POISON, True)
        if (
            container.vnum == merc.OBJ_VNUM_PIT
            and not container.wear_flags & WearFlag.TAKE
            and not item.extra_flags & ExtraFlag.HAD_TIMER
        ):
            item.timer = 0
        handler_game.act("You get $p from $P.", ch, item, container, merc.TO_CHAR)
        if not _sneaking(ch):
            handler_game.act("$n gets $p from $P.", ch, item, container, merc.TO_ROOM)
        item.extra_flags &= ~ExtraFlag.HAD_TIMER
        container.get(item)
    else:
        handler_game.act("You get $p.", ch, item, None, merc.TO_CHAR)
        if not _sneaking(ch):
            handler_game.act("$n gets $p.", ch, item, None, merc.TO_ROOM)
        cast("Room", item.in_room).get(item)  # Room: it lies in one
    if item.item_type == merc.ITEM_MONEY:
        silver, gold = cast("int", item.value[0]), cast("int", item.value[1])  # the engine's money
        ch.silver += silver
        ch.gold += gold
        if ch.act & PlrFlag.AUTOSPLIT:
            members = sum(
                1 for gch in _people(ch.in_room) if not gch.is_affected(AffectFlag.CHARM) and gch.is_same_group(ch)
            )
            if members > 1 and (silver > 1 or gold):
                ch.do_split("%d %d" % (silver, gold))
        ch.get(item)
        item.extract()
    else:
        ch.put(item)
        prog_triggers.fire_object("get", item, ch)


@api.command("get", pos=merc.POS_RESTING, override=True)
def do_get(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 226-423."""
    ch = ctx.ch
    arg1, arg2 = ctx.word(), ctx.word()
    if arg2 == "from":
        arg2 = ctx.word()
    if not arg1:
        ch.send("Get what?\n")
        return
    # KBK 243-250: a hovering spirit (death_status HAS_DIED) is not here.
    room = cast("Room", ch.in_room)
    if not arg2:
        if not _is_all_form(arg1):
            item = ch.get_item_list(arg1, room.items)
            if item is None:
                handler_game.act("I see no $T here.", ch, None, arg1, merc.TO_CHAR)
                return
            get_obj(ch, item, None)
            return
        found = False
        for number in room.items[:]:
            item = instance.items[number]
            if (len(arg1) == 3 or game_utils.is_name(arg1[4:], item.name)) and ch.can_see_item(item):
                found = True
                get_obj(ch, item, None)
                if ch.in_room is None:
                    return
        if not found:
            if len(arg1) == 3:
                ch.send("I see nothing here.\n")
            else:
                handler_game.act("I see no $T here.", ch, None, arg1[4:], merc.TO_CHAR)
        return
    if _is_all_form(arg2):
        ch.send("You can't do that.\n")
        return
    container = ch.get_item_here(arg2)
    if container is None:
        handler_game.act("I see no $T here.", ch, None, arg2, merc.TO_CHAR)
        return
    is_pc_corpse = container.item_type == merc.ITEM_CORPSE_PC
    if is_pc_corpse:
        if not _can_loot(ch, container):
            ch.send("You can't do that.\n")
            return
    elif container.item_type not in (merc.ITEM_CONTAINER, merc.ITEM_CORPSE_NPC):
        ch.send("That's not a container.\n")
        return
    if cast("int", container.value[1]) & ContainerFlag.CLOSED:  # a container or a corpse: value[1] is its flags
        handler_game.act("The $d is closed.", ch, None, container.name, merc.TO_CHAR)
        return
    looter = is_pc_corpse and not state_checks.IS_IMMORTAL(ch) and not _is_owner(ch, container)
    if not _is_all_form(arg1):
        # KBK 362: !str_infix(".", arg1), a "." in the word.
        if looter and "." in arg1:
            ch.send("What exactly is it you want to get?\n")
            return
        item = ch.get_item_list(arg1, container.inventory)
        if item is None:
            handler_game.act("I see nothing like that in the $T.", ch, None, arg2, merc.TO_CHAR)
            return
        get_obj(ch, item, container)
        return
    if looter:
        ch.send("Why not try one object at a time?\n")
        return
    found = False
    for number in container.inventory[:]:
        item = instance.items[number]
        if (len(arg1) == 3 or game_utils.is_name(arg1[4:], item.name)) and ch.can_see_item(item):
            found = True
            get_obj(ch, item, container)
    if not found:
        if len(arg1) == 3:
            handler_game.act("I see nothing in the $T.", ch, None, arg2, merc.TO_CHAR)
        else:
            handler_game.act("I see nothing like that in the $T.", ch, None, arg2, merc.TO_CHAR)


api.register("take", do_get, pos=merc.POS_RESTING, override=True)


# --- drop --------------------------------------------------------------------------------


def _dropped(ch: Living, item: Items) -> None:
    """KBK act_obj.c 662-679, the same for one and for all."""
    ch.get(item)
    cast("Room", ch.in_room).put(item)
    if not _sneaking(ch):
        handler_game.act("$n drops $p.", ch, item, None, merc.TO_ROOM)
    handler_game.act("You drop $p.", ch, item, None, merc.TO_CHAR)
    prog_triggers.fire_object("drop", item, ch)  # KBK's IPROG_DROP
    if item.extra_flags & ExtraFlag.MELT_DROP:
        handler_game.act("$p dissolves into smoke.", ch, item, None, merc.TO_ROOM)
        handler_game.act("$p dissolves into smoke.", ch, item, None, merc.TO_CHAR)
        item.extract()


@api.command("drop", pos=merc.POS_RESTING, override=True)
def do_drop(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 572-720. Coins are only gold."""
    ch = ctx.ch
    arg = ctx.word()
    if not arg:
        ch.send("Drop what?\n")
        return
    room = cast("Room", ch.in_room)
    if game_utils.is_number(arg):
        amount = game_utils.atoi(arg)
        arg = ctx.word()
        if amount <= 0 or arg != "gold":
            ch.send("Sorry, you can't do that.\n")
            return
        if hooks.refused(ch, "drop coins", None):
            return
        if ch.gold < amount:
            ch.send("You don't have that much gold.\n")
            return
        ch.gold -= amount
        gold, silver = amount, 0
        for number in room.items[:]:
            item = instance.items[number]
            if item.vnum == merc.OBJ_VNUM_GOLD_ONE:
                gold += 1
                item.extract()
            elif item.vnum in (merc.OBJ_VNUM_GOLD_SOME, merc.OBJ_VNUM_COINS):
                # the engine's money: gold in value[1], and a pile of both
                # keeps its silver
                gold += cast("int", item.value[1])
                silver += cast("int", item.value[0]) if item.vnum == merc.OBJ_VNUM_COINS else 0
                item.extract()
        room.put(object_creator.create_money(gold, silver))
        if not _sneaking(ch):
            handler_game.act("$n drops some gold.", ch, None, None, merc.TO_ROOM)
        else:
            _imm_in_room("IMM: $n drops some gold.", ch)
        ch.send("OK.\n")
        return
    if not _is_all_form(arg):
        item = ch.get_item_carry(arg, ch)
        if item is None:
            ch.send("You do not have that item.\n")
            return
        if not ch.can_drop_item(item):
            ch.send("You can't let go of it.\n")
            return
        if _is_cabal_item(item):
            ch.send("You cannot drop a cabal item.\n")
            return
        _dropped(ch, item)
        return
    found = False
    for number in ch.inventory[:]:
        item = instance.items[number]
        if (
            (len(arg) == 3 or game_utils.is_name(arg[4:], item.name))
            and ch.can_see_item(item)
            and not item.equipped_to
            and ch.can_drop_item(item)
        ):
            found = True
            if _is_cabal_item(item):
                ch.send("You cannot drop a cabal item.\n")
                return
            _dropped(ch, item)
    if not found:
        if len(arg) == 3:
            handler_game.act("You are not carrying anything.", ch, None, arg, merc.TO_CHAR)
        else:
            handler_game.act("You are not carrying any $T.", ch, None, arg[4:], merc.TO_CHAR)


# --- put ---------------------------------------------------------------------------------


def _put_in(ch: Living, item: Items, container: Items, pit_flags: Items) -> None:
    """KBK act_obj.c 498-519 (and 529-548 for all). The pit's timer: KBK tests
    the container's TAKE for one, and the object's for all (pit_flags)."""
    if container.vnum == merc.OBJ_VNUM_PIT and not pit_flags.wear_flags & WearFlag.TAKE:
        if item.timer:
            item.extra_flags |= ExtraFlag.HAD_TIMER
        else:
            item.timer = game_utils.number_range(100, 200)
    ch.get(item)
    container.put(item)
    if cast("int", container.value[1]) & ContainerFlag.PUT_ON:  # a container: value[1] is its flags
        handler_game.act("$n puts $p on $P.", ch, item, container, merc.TO_ROOM)
        handler_game.act("You put $p on $P.", ch, item, container, merc.TO_CHAR)
    else:
        handler_game.act("$n puts $p in $P.", ch, item, container, merc.TO_ROOM)
        handler_game.act("You put $p in $P.", ch, item, container, merc.TO_CHAR)


def _fits(item: Items, container: Items) -> bool:
    """The weight of the one and of all in it (value[0]), and of the one (value[3])."""
    return item.get_weight() + container.true_weight() <= cast("int", container.value[0]) * 10


@api.command("put", pos=merc.POS_RESTING, override=True)
def do_put(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 426-570."""
    ch = ctx.ch
    arg1, arg2 = ctx.word(), ctx.word()
    if arg2 in ("in", "on"):
        arg2 = ctx.word()
    if not arg1 or not arg2:
        ch.send("Put what in what?\n")
        return
    if _is_all_form(arg2):
        ch.send("You can't do that.\n")
        return
    container = ch.get_item_here(arg2)
    if container is None:
        handler_game.act("I see no $T here.", ch, None, arg2, merc.TO_CHAR)
        return
    if container.item_type != merc.ITEM_CONTAINER:
        ch.send("That's not a container.\n")
        return
    if cast("int", container.value[1]) & ContainerFlag.CLOSED:  # a container: value[1] is its flags
        handler_game.act("The $d is closed.", ch, None, container.name, merc.TO_CHAR)
        return
    largest = cast("int", container.value[3]) * 10  # a container: value[3] is its largest item's weight
    if not _is_all_form(arg1):
        item = ch.get_item_carry(arg1, ch)
        if item is None:
            ch.send("You do not have that item.\n")
            return
        if item is container:
            ch.send("You can't fold it into itself.\n")
            return
        if not ch.can_drop_item(item):
            ch.send("You can't let go of it.\n")
            return
        if _limtotal(item) > 0 or _is_cabal_item(item):
            ch.send("That item is too powerful to be contained.\n\t")  # sic, KBK 482 and 488
            return
        if state_checks.WEIGHT_MULT(item) != 100:
            ch.send("You have a feeling that would be a bad idea.\n")
            return
        if not _fits(item, container) or item.get_weight() > largest:
            ch.send("It won't fit.\n")
            return
        _put_in(ch, item, container, container)
        return
    for number in ch.inventory[:]:
        item = instance.items[number]
        if (
            (len(arg1) == 3 or game_utils.is_name(arg1[4:], item.name))
            and ch.can_see_item(item)
            and state_checks.WEIGHT_MULT(item) == 100
            and not item.equipped_to
            and item is not container
            and _limtotal(item) <= 0
            and ch.can_drop_item(item)
            and _fits(item, container)
            and item.get_weight() < largest
            and not _is_cabal_item(item)
        ):
            _put_in(ch, item, container, item)


# --- give --------------------------------------------------------------------------------


@api.command("give", pos=merc.POS_RESTING, override=True)
def do_give(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 722-863. Coins are only gold; no changer. KBK's bribe
    prog and its bounty log (the bounty cabal) are not here."""
    ch = ctx.ch
    arg1, arg2 = ctx.word(), ctx.word()
    if not arg1 or not arg2:
        ch.send("Give what to whom?\n")
        return
    if game_utils.is_number(arg1):
        amount = game_utils.atoi(arg1)
        if amount <= 0 or arg2 not in ("coins", "coin", "gold"):
            ch.send("Sorry, you can't do that.\n")
            return
        arg2 = ctx.word()
        if not arg2:
            ch.send("Give what to whom?\n")
            return
        victim = ch.get_char_room(arg2)
        if victim is None:
            ch.send("They aren't here.\n")
            return
        if ch.gold < amount:
            ch.send("You haven't got that much.\n")
            return
        if hooks.refused(ch, "give coins", victim):
            return
        ch.gold -= amount
        victim.gold += amount
        handler_game.act("$n gives you %d gold." % amount, ch, None, victim, merc.TO_VICT)
        handler_game.act("$n gives $N some coins.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("You give $N %d gold." % amount, ch, None, victim, merc.TO_CHAR)
        return
    item = ch.get_item_carry(arg1, ch)
    if item is None:
        ch.send("You do not have that item.\n")
        return
    if item.equipped_to:
        ch.send("You must remove it first.\n")
        return
    victim = ch.get_char_room(arg2)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim.is_npc() and cast("Npc", victim).pShop is not None:  # Npc: is_npc() on the line
        handler_game.act("$N tells you 'Sorry, you'll have to sell that.'", ch, None, victim, merc.TO_CHAR)
        ch.reply = victim
        return
    if hooks.refused(ch, "give", victim):
        return
    if not ch.can_drop_item(item):
        ch.send("You can't let go of it.\n")
        return
    if victim.carry_number + item.get_number() > victim.can_carry_n():
        handler_game.act("$N has $S hands full.", ch, None, victim, merc.TO_CHAR)
        return
    if state_checks.get_carry_weight(victim) + item.get_weight() > victim.can_carry_w():
        handler_game.act("$N can't carry that much weight.", ch, None, victim, merc.TO_CHAR)
        return
    if not victim.can_see_item(item):
        handler_game.act("$N can't see it.", ch, None, victim, merc.TO_CHAR)
        return
    if prog_triggers.PROGS.table.get(("object give", item.vnum)):
        # KBK 841-846: an object with a give prog gives itself, or not.
        prog_triggers.fire_object("give", item, ch, victim=victim)
        return
    ch.get(item)
    victim.put(item)
    handler_game.act("$n gives $p to $N.", ch, item, victim, merc.TO_NOTVICT)
    handler_game.act("$n gives you $p.", ch, item, victim, merc.TO_VICT)
    handler_game.act("You give $p to $N.", ch, item, victim, merc.TO_CHAR)
    if victim.is_npc():
        prog_triggers.fire_give(cast("Npc", victim), ch, item, victim.in_room)  # Npc: is_npc() above


# --- sacrifice and junk ------------------------------------------------------------------


@api.command("sacrifice", pos=merc.POS_RESTING, override=True)
def do_sacrifice(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 2074-2164. The gods give nothing back."""
    ch = ctx.ch
    arg = ctx.word()
    # KBK 2083-2090: a hovering spirit (death_status HAS_DIED) is not here.
    if not arg or arg.lower() == ch.name.lower():
        handler_game.act("$n offers $mself to the gods, who graciously decline.", ch, None, None, merc.TO_ROOM)
        ch.send("The gods appreciate your offer and may accept it later.\n")
        return
    item = ch.get_item_list(arg, cast("Room", ch.in_room).items)
    if item is None:
        ch.send("You can't find it.\n")
        return
    if item.item_type == merc.ITEM_CORPSE_PC:
        ch.send("The gods wouldn't like that.\n")
        return
    if item.owner and _is_leader_weapon(item):
        ch.send("That is not yours to sacrifice.\n")
        return
    if not item.wear_flags & WearFlag.TAKE or item.wear_flags & WearFlag.NO_SAC:
        handler_game.act("$p is not an acceptable sacrifice.", ch, item, None, merc.TO_CHAR)
        return
    for gch in _people(item.in_room):
        if gch.on == item.instance_id:
            handler_game.act("$N appears to be using $p.", ch, item, gch, merc.TO_CHAR)
            return
    if hooks.refused(ch, "sacrifice", item):
        return
    if _is_cabal_item(item):
        handler_game.act("A bolt from the heavens comes down and smites $n!", ch, item, None, merc.TO_ROOM)
        handler_game.act("A bolt from the heavens comes down and smites you!", ch, item, None, merc.TO_CHAR)
        fight.raw_kill(ch)
        return
    if item.item_type == merc.ITEM_CORPSE_NPC:
        room = cast("Room", item.in_room)
        for number in item.inventory[:]:
            content = instance.items[number]
            item.get(content)
            room.put(content)
    handler_game.act("You sacrifice $p to the gods.", ch, item, None, merc.TO_CHAR)
    handler_game.act("$n sacrifices $p to the gods.", ch, item, None, merc.TO_ROOM)
    if prog_triggers.fire_object("sacrifice", item, ch) or item.in_room is None:
        return
    handler_game.wiznet("$N sends up $p as a burnt offering.", ch, item, WizFlag.SACCING, 0, 0)
    item.in_room.get(item)
    item.extract()


api.register("junk", do_sacrifice, pos=merc.POS_RESTING, show=0, override=True)


# --- value -------------------------------------------------------------------------------


@api.command("value", pos=merc.POS_RESTING, override=True)
def do_value(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 2954-3003: the price in gold."""
    ch = ctx.ch
    arg = ctx.word()
    if not arg:
        ch.send("Value what?\n")
        return
    keeper = shop_utils.find_keeper(ch)
    if keeper is None:
        return
    item = ch.get_item_carry(arg, ch)
    if item is None:
        handler_game.act("$n tells you 'You don't have that item'.", keeper, None, ch, merc.TO_VICT)
        ch.reply = keeper
        return
    if not keeper.can_see_item(item):
        handler_game.act("$n doesn't see what you are offering.", keeper, None, ch, merc.TO_VICT)
        return
    if not ch.can_drop_item(item):
        ch.send("You can't let go of it.\n")
        return
    cost = shop_utils.get_cost(keeper, item, False)
    if cost <= 0:
        handler_game.act("$n looks uninterested in $p.", keeper, item, ch, merc.TO_VICT)
        return
    handler_game.act(
        "$n tells you 'I'll give you %d gold coins for $p.'" % game_utils.c_div(cost, 100), keeper, item, ch, merc.TO_VICT
    )
    ch.reply = keeper


# --- steal -------------------------------------------------------------------------------


def _check_eagle_eyes(ch: Living, victim: Living) -> None:
    """KBK extra.c 3867-3897."""
    for gch in _people(ch.in_room):
        if gch is ch or gch is victim or not gch.can_see(ch):
            continue
        chance = gch.get_skill("eagle eyes")
        if chance == 0:
            continue
        if game_utils.number_percent() < chance:
            gch.send(
                "You notice %s slipping into %s's inventory.\n" % (state_checks.PERS(ch, gch), state_checks.PERS(victim, gch))
            )
            _improve(gch, "eagle eyes", True, 1)


def _strip_sneak(ch: Living) -> None:
    ch.affect_strip("sneak")
    ch.affected_by &= ~AffectFlag.SNEAK


def _intercepted(ch: Living, victim: Living, item: Items) -> bool:
    """KBK act_obj.c 4382-4425: one who intercepts may snatch it."""
    for one in _people(ch.in_room):
        if not (
            not one.is_npc()
            and one.get_skill("intercept") > 1
            and state_checks.IS_AWAKE(one)
            and (not victim.can_see(one) or not state_checks.IS_AWAKE(victim))
            and one.is_affected("intercept")
            and not fight.is_safe(victim, one)
            and not fight.is_safe(ch, one)
            and one is not ch
            and one is not victim
        ):
            continue
        if one.carry_number + item.get_number() > one.can_carry_n():
            continue
        if one.carry_weight + item.get_weight() > one.can_carry_w():
            continue
        if not ch.can_drop_item(item) or not one.can_see_item(item):
            continue
        if one.get_skill("intercept") - 25 > game_utils.number_percent():
            handler_game.act(
                "As you attempt to carefully pry away $p, $n deftly snatches it from your hands!\n", one, item, ch, merc.TO_VICT
            )
            handler_game.act("As $N attempts to steal $p, you deftly snatches it from $S hands!\n", one, item, ch, merc.TO_CHAR)
            victim.get(item)
            one.put(item)
            _improve(one, "intercept", True, 5)
            # KBK 4414: skill_lookup("shadow manuevers") finds no skill (-1),
            # and get_skill(-1) is the level-based 5/2 of the level.
            if one.get_skill(-1) < game_utils.number_percent():
                _strip_sneak(ch)
                # KBK's check_improve of sn -1 improves nothing.
            state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
            return True
    return False


@api.command("steal", pos=merc.POS_STANDING, override=True)
def do_steal(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c 4229-4430."""
    ch = ctx.ch
    if ch.get_skill("steal") == 0 or ch.level < _skill_level(ch, "steal"):
        ch.send("Huh?\n")
        return
    arg1, arg2 = ctx.word(), ctx.word()
    if not arg1 or not arg2:
        ch.send("Steal what from whom?\n")
        return
    victim = ch.get_char_room(arg2)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("That's pointless.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if victim.fighting is not None:
        ch.send("Can't steal while that person is fighting.\n")  # KBK 4262 goes on after it
    if victim.is_npc() and victim.act & INNER_GUARDIAN:
        ch.send("You can't do that.\n")
        return
    if state_checks.IS_IMMORTAL(victim) or (not victim.is_npc() and ch.trust < victim.trust):
        ch.send("You cannot steal from them.\n")
        return
    _check_eagle_eyes(ch, victim)
    state_checks.WAIT_STATE(ch, const.skill_table["steal"].beats)
    chance = ch.get_skill("steal")
    percent = game_utils.number_percent() + 25 + (victim.level - ch.level) * 2
    if state_checks.IS_AWAKE(victim):
        chance += (ch.stat(merc.STAT_DEX) - victim.stat(merc.STAT_DEX)) * 3
    else:
        chance += 50
    if percent > chance:
        ch.send("Oops.\n")
        _strip_sneak(ch)
        _improve(ch, "steal", False, 3)
        handler_game.act("$n tried to steal from you.\n", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n tried to steal from $N.\n", ch, None, victim, merc.TO_NOTVICT)
        name = state_checks.PERS(ch, victim)
        buf = (
            "%s is a lousy thief!" % name,
            "%s couldn't rob %s way out of a paper bag!" % (name, "her" if ch.sex == 2 else "his"),
            "%s tried to rob me!" % name,
            "Keep your hands out of there, %s!" % name,
        )[game_utils.number_range(0, 3)]
        if state_checks.IS_AWAKE(victim):
            _myell(victim, buf)
        if not ch.is_npc():
            if victim.is_npc() and state_checks.IS_AWAKE(victim):
                fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
            else:
                handler_game.wiznet("$N tried to steal from %s." % victim.name, ch, None, WizFlag.FLAGS, 0, 0)
        return
    if arg1 in ("coin", "coins", "gold"):
        gold = game_utils.c_div(victim.gold * game_utils.number_range(1, ch.level), 60)
        if gold <= 0:
            ch.send("You couldn't get any coins.\n")
            return
        ch.gold += gold
        victim.gold -= gold
        ch.send("Bingo!  You got %d gold coins.\n" % gold)
        _improve(ch, "steal", True, 3)
        return
    item = victim.get_item_carry(arg1, ch)
    if item is None:
        ch.send("You can't find it.\n")
        return
    if not ch.can_drop_item(item) or item.extra_flags & ExtraFlag.INVENTORY:
        ch.send("You can't pry it away.\n")
        return
    if ch.carry_number + item.get_number() > ch.can_carry_n():
        ch.send("You have your hands full.\n")
        return
    if ch.carry_weight + item.get_weight() > ch.can_carry_w():
        ch.send("You can't carry that much weight.\n")
        return
    if hooks.refused(ch, "take", item):  # as stock's do_steal
        return
    if _intercepted(ch, victim, item):
        return
    victim.get(item)
    ch.put(item)
    _improve(ch, "steal", True, 3)
    ch.send("Got it!\n")
