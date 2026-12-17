"""KBK's commands for shops, magic items, food and drink, and what one wears
(KBK act_obj.c). Each takes the place of stock's command of the same name.

The affects made here carry KBK's aftype (and its words for `affects`).
"""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    game_utils,
    handler_game,
    handler_magic,
    hooks,
    instance,
    merc,
    object_creator,
    shop_utils,
    state_checks,
    update,
)
from rom24.flags import AffectFlag, ExtraFlag, WeaponFlag, WearFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)

# KBK merc.h
WEAR_BRAND = "brand"  # KBK's tattoo slot; the engine has none yet


def _spell(sn: object) -> str:
    """An object's spell value as the engine keeps it: a skill's name."""
    return sn if isinstance(sn, str) else ""


# --- shops ---------------------------------------------------------------------------


@api.command("buy", pos=merc.POS_RESTING, override=True)
def do_buy(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_buy 2751-2886. No pet shops; gold only; the keeper keeps no
    money; no upper limit on the number."""
    state = api.pack_module("kbk/lib/state.py")
    ch, argument = ctx.ch, ctx.arg
    if not argument:
        ch.send("Buy what?\n")
        return
    keeper = shop_utils.find_keeper(ch)
    if keeper is None or keeper is ch:
        return
    number, arg = game_utils.mult_argument(argument)
    obj = shop_utils.get_obj_keeper(ch, keeper, arg)
    cost = shop_utils.get_cost(keeper, obj, True)
    if number < 1:
        handler_game.act("$n tells you 'Get real!", keeper, None, ch, merc.TO_VICT)
        return
    if cost <= 0 or not ch.can_see_item(obj):
        handler_game.act("$n tells you 'I don't sell that -- try 'list''.", keeper, None, ch, merc.TO_VICT)
        ch.reply = keeper
        return
    obj = cast("Items", obj)  # get_cost gives 0 for None, so the test above returned
    if hooks.refused(ch, "buy", obj) or number > 1 and hooks.refused(ch, "buy many", obj):
        return
    items = [obj]
    if not obj.extra_flags & ExtraFlag.INVENTORY:
        carrying = list(keeper.inventory)
        for t_obj_id in carrying[
            carrying.index(cast("int", obj.instance_id)) + 1 :
        ]:  # obj is in the keeper's list (get_obj_keeper), so it has an id
            if len(items) >= number:
                break
            t_obj = instance.items[t_obj_id]
            if not shop_utils.is_twin(t_obj, obj):
                break
            items.append(t_obj)
        if len(items) < number:
            handler_game.act("$n tells you 'I don't have that many in stock.", keeper, None, ch, merc.TO_VICT)
            ch.reply = keeper
            return
    if ch.gold < cost * number:
        if number > 1:
            handler_game.act("$n tells you 'You can't afford to buy that many.", keeper, obj, ch, merc.TO_VICT)
        else:
            handler_game.act("$n tells you 'You can't afford to buy $p'.", keeper, obj, ch, merc.TO_VICT)
        ch.reply = keeper
        return
    if obj.level > ch.level:
        handler_game.act("$n tells you 'You can't use $p yet'.", keeper, obj, ch, merc.TO_VICT)
        ch.reply = keeper
        return
    if ch.carry_number + number * obj.get_number() > ch.can_carry_n():
        ch.send("You can't carry that many items.\n")
        return
    if ch.carry_weight + number * obj.get_weight() > ch.can_carry_w():
        ch.send("You can't carry that much weight.\n")
        return
    roll = game_utils.number_percent()  # haggle
    if not obj.extra_flags & ExtraFlag.SELL_EXTRACT and roll < ch.get_skill("haggle"):
        cost -= game_utils.c_div(game_utils.c_div(obj.cost, 2) * roll, 100)
        handler_game.act("You haggle with $N.", ch, None, keeper, merc.TO_CHAR)
        state.improve(ch, "haggle", True, 4)
    if number > 1:
        handler_game.act("$n buys $p[[%d]]." % number, ch, obj, None, merc.TO_ROOM)
        handler_game.act("You buy $p[[%d]] for %d gold." % (number, cost * number), ch, obj, None, merc.TO_CHAR)
    else:
        handler_game.act("$n buys $p.", ch, obj, None, merc.TO_ROOM)
        handler_game.act("You buy $p for %d gold." % cost, ch, obj, None, merc.TO_CHAR)
    ch.gold -= min(ch.gold, cost * number)  # KBK handler.c deduct_cost 2929: gold only
    if obj.extra_flags & ExtraFlag.INVENTORY:
        items = [object_creator.create_item(instance.item_templates[obj.vnum], obj.level) for _ in range(number)]
    for t_obj in items:
        if not obj.extra_flags & ExtraFlag.INVENTORY:
            keeper.get(t_obj)
        if t_obj.timer > 0 and not t_obj.extra_flags & ExtraFlag.HAD_TIMER:
            t_obj.timer = 0
        t_obj.extra_flags &= ~ExtraFlag.HAD_TIMER
        ch.put(t_obj)
        if cost < t_obj.cost:
            t_obj.cost = cost


@api.command("list", pos=merc.POS_RESTING, override=True)
def do_list(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_list 2888-2935. No pet shops, and no vnums for immortals."""
    ch = ctx.ch
    keeper = shop_utils.find_keeper(ch)
    if keeper is None:
        return
    _rest, arg = game_utils.read_word(ctx.arg)
    found = False
    carrying = [i for i in keeper.inventory if i in instance.items]
    index = 0
    while index < len(carrying):
        item = instance.items[carrying[index]]
        index += 1
        cost = shop_utils.get_cost(keeper, item, True)
        if (
            item.equipped_to
            or not ch.can_see_item(item)
            or cost <= 0
            or (arg and not game_utils.is_name(arg, item.name))
        ):
            continue
        if not found:
            found = True
            ch.send("[[Lv Price Qty]] Item\n")
        if item.extra_flags & ExtraFlag.INVENTORY:
            ch.send("[[%2d %5d -- ]] %s\n" % (item.level, cost, terminal.as_typed(item.short_descr)))
            continue
        count = 1
        while index < len(carrying) and shop_utils.is_twin(item, instance.items[carrying[index]]):
            item = instance.items[carrying[index]]
            index += 1
            count += 1
        ch.send("[[%2d %5d %2d ]] %s\n" % (item.level, cost, count, terminal.as_typed(item.short_descr)))
    if not found:
        ch.send("You can't buy anything here.\n")


@api.command("sell", pos=merc.POS_RESTING, override=True)
def do_sell(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_sell 2937-2952: no shop buys anything. Nothing changes hands,
    so there is no sale for a refusal to stop."""
    ch = ctx.ch
    if not ctx.arg:
        ch.send("Sell what?\n")
        return
    keeper = shop_utils.find_keeper(ch)
    if keeper is None:
        return
    keeper.do_say("I don't want to buy anything from the likes of you.")


# --- staves --------------------------------------------------


@api.command("brandish", pos=merc.POS_RESTING, override=True)
def do_brandish(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_brandish 2355-2461: stock's, but a staff that is a
    phylactery (value[4] 1) is invoked. The sceptre of the dead and the horn
    of Valere are progs (areas/legion, areas/mythruins); a Rager's refusal is
    hooks/commands.py's."""
    ch = ctx.ch
    staff = ch.get_eq("held")
    if (
        staff is not None
        and staff.item_type == merc.ITEM_STAFF
        and staff.value[4] == 1
        and not hooks.refusal(ch, "brandish", staff)
    ):
        _brandish_phylactery(ch, staff)
        return
    api.pack_module("core/commands/do_brandish.py").do_brandish(ctx)


def _brandish_phylactery(ch: Living, staff: Items) -> None:
    """KBK act_obj.c obj_brandish_phylactery 4194-4201."""
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    handler_game.act("$n invokes $p.", ch, staff, None, merc.TO_ROOM)
    handler_game.act("You invoke $p.", ch, staff, None, merc.TO_CHAR)
    handler_magic.obj_cast_spell(_spell(staff.value[3]), cast("int", staff.value[0]), ch, None, None)


_RACES_OF = {
    "human": ("human",),
    "dwarf": ("dwarf", "duergar"),
    "elf": ("elf",),
    "drow": ("dark-elf",),
    "giant": ("cloud", "storm", "fire"),
    "centaur": ("centaur",),
    "troll": ("troll",),
    "draconian": ("draconian",),
    "gnome": ("gnome",),
}
_CLASSES = (
    "ranger",
    "warrior",
    "assassin",
    "paladin",
    "thief",
    "necromancer",
    "channeler",
    "elementalist",
    "healer",
    "zealot",
    "bard",
)
_CABALS = ("ancient", "arcana", "rager", "outlaw", "bounty", "knight", "sylvan")
_MAGES = ("anti-paladin", "channeler", "necromancer", "elementalist")


def is_restricted(ch: Living, obj: Items) -> bool:
    """KBK act_obj.c is_restricted 3317-3364. The names are those of the
    object's ``restrict`` list (sections.py); newbie only is off in KBK."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    if ch.is_npc() and not ch.affected_by & AffectFlag.CHARM:
        return False
    if obj.owner not in ("", "none") and obj.owner.lower() != ch.true_name.lower():
        return True
    held = cast("list[str]", obj.packs["kbk"].restrict)
    race = ch.race.name
    guild = cast("const.Guild", ch.guild).name if ch.guild else ""
    status = any(word in held and cabals.of(ch) != word for word in _CABALS)
    status |= any(word in held and race not in races for word, races in _RACES_OF.items())
    status |= any(word in held and guild != word for word in _CLASSES)
    status |= "anti_paladin" in held and guild != "anti-paladin"
    status |= "mage" in held and guild not in _MAGES
    return status


# --- food and drink ---------------------------------------------------------------------


@api.command("drink", pos=merc.POS_RESTING, override=True)
def do_drink(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_drink 1378-1505. Not while fighting; no fullness."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    obj = None
    if not arg:
        for f_id in cast("Room", ch.in_room).items:  # Room: one who does this is in a room, as in KBK's C
            if instance.items[f_id].item_type == merc.ITEM_FOUNTAIN:
                obj = instance.items[f_id]
                break
        if obj is None:
            ch.send("Drink what?\n")
            return
    else:
        obj = ch.get_item_here(arg)
        if obj is None:
            ch.send("You can't find it.\n")
            return
    if hooks.refused(ch, "use", obj):
        return
    if ch.fighting is not None:
        ch.send("You're too busy fighting to drink anything.\n")
        return
    if not ch.is_npc() and cast("Pc", ch).condition[merc.COND_DRUNK] > 10:
        ch.send("You fail to reach your mouth.  *Hic*\n")
        return
    if obj.item_type not in (merc.ITEM_FOUNTAIN, merc.ITEM_DRINK_CON):
        ch.send("You can't drink from that.\n")
        return
    if obj.item_type == merc.ITEM_DRINK_CON and cast("int", obj.value[1]) <= 0:
        ch.send("It is already empty.\n")
        return
    liquid = cast("str", obj.value[2])  # the engine keeps the liquid's name
    if liquid not in const.liq_table:
        logger.warning("BUG: Do_drink: bad liquid number, %s, on %s.", liquid, obj.short_descr)
        liquid = obj.value[2] = "water"
    liq = const.liq_table[liquid]
    amount = liq.ssize * 3 if obj.item_type == merc.ITEM_FOUNTAIN else min(liq.ssize, cast("int", obj.value[1]))
    handler_game.act("$n drinks $T from $p.", ch, obj, liq.name, merc.TO_ROOM)
    handler_game.act("You drink $T from $p.", ch, obj, liq.name, merc.TO_CHAR)
    update.gain_condition(ch, merc.COND_DRUNK, game_utils.c_div(amount * liq.proof, 36))
    update.gain_condition(ch, merc.COND_THIRST, game_utils.c_div(amount * liq.thirst, 3))
    update.gain_condition(ch, merc.COND_HUNGER, game_utils.c_div(amount * liq.food, 3))
    if not ch.is_npc() and cast("Pc", ch).condition[merc.COND_DRUNK] > 10:
        ch.send("You feel drunk.\n")
    if not ch.is_npc() and cast("Pc", ch).condition[merc.COND_THIRST] > 40:
        ch.send("Your thirst is quenched.\n")
    if obj.value[3] != 0:  # the drink was poisoned
        handler_game.act("$n chokes and gags.", ch, None, None, merc.TO_ROOM)
        ch.send("You choke and gag.\n")
        ch.affect_join(
            handler.init_affect(
                "poison",
                game_utils.number_fuzzy(amount),
                3 * amount,
                bitvector=AffectFlag.POISON,
            )
        )
    if cast("int", obj.value[0]) > 0:
        obj.value[1] = cast("int", obj.value[1]) - amount


@api.command("eat", pos=merc.POS_RESTING, override=True)
def do_eat(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_eat 1507-1590. Food feeds by three times its value[1]; a
    pill casts four spells; not while fighting; no fullness."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    if not arg:
        ch.send("Eat what?\n")
        return
    obj = ch.get_item_carry(arg, ch)
    if obj is None:
        ch.send("You do not have that item.\n")
        return
    if ch.fighting is not None:
        ch.send("You're too busy fighting to worry about food.\n")
        return
    if not ch.is_immortal() and obj.item_type not in (merc.ITEM_FOOD, merc.ITEM_PILL):
        ch.send("That's not edible.\n")
        return
    handler_game.act("$n eats $p.", ch, obj, None, merc.TO_ROOM)
    handler_game.act("You eat $p.", ch, obj, None, merc.TO_CHAR)
    if obj.item_type == merc.ITEM_FOOD:
        if not ch.is_npc():
            pc = cast("Pc", ch)
            condition = pc.condition[merc.COND_HUNGER]
            update.gain_condition(ch, merc.COND_HUNGER, cast("int", obj.value[1]) * 3)
            if condition <= 4 and pc.condition[merc.COND_HUNGER] > 4:
                ch.send("You are no longer hungry.\n")
            elif pc.condition[merc.COND_HUNGER] > 40:
                ch.send("You are full.\n")
        if obj.value[3] != 0:  # the food was poisoned
            handler_game.act("$n chokes and gags.", ch, None, None, merc.TO_ROOM)
            ch.send("You choke and gag.\n")
            ch.affect_join(
                handler.init_affect(
                    "poison",
                    game_utils.number_fuzzy(cast("int", obj.value[0])),
                    2 * cast("int", obj.value[0]),
                    bitvector=AffectFlag.POISON,
                )
            )
    elif obj.item_type == merc.ITEM_PILL:
        for slot in (1, 2, 3, 4):
            handler_magic.obj_cast_spell(_spell(obj.value[slot]), cast("int", obj.value[0]), ch, ch, None)
    obj.extract()


@api.command("envenom", pos=merc.POS_RESTING, override=True)
def do_envenom(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_envenom 1061-1183. A weapon of any kind may take the poison; the
    venom lasts by level and adds hit and damage."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, argument = ctx.ch, ctx.arg
    if not argument:
        ch.send("Envenom what item?\n")
        return
    item = ch.get_item_list(argument, ch.inventory)
    if item is None:
        ch.send("You don't have that item.\n")
        return
    skill = ch.get_skill("envenom")
    if skill < 1:
        ch.send("Are you crazy? You'd poison yourself!\n")
        return
    beats = const.skill_table["envenom"].beats
    if item.item_type in (merc.ITEM_FOOD, merc.ITEM_DRINK_CON):
        if item.extra_flags & (ExtraFlag.BLESS | ExtraFlag.BURN_PROOF):
            handler_game.act("You fail to poison $p.", ch, item, None, merc.TO_CHAR)
            return
        if game_utils.number_percent() < skill:
            handler_game.act("$n treats $p with deadly poison.", ch, item, None, merc.TO_ROOM)
            handler_game.act("You treat $p with deadly poison.", ch, item, None, merc.TO_CHAR)
            if not item.value[3]:
                item.value[3] = 1
                state.improve(ch, "envenom", True, 4)
            state_checks.WAIT_STATE(ch, beats)
            return
        handler_game.act("You fail to poison $p.", ch, item, None, merc.TO_CHAR)
        if not item.value[3]:
            state.improve(ch, "envenom", False, 4)
        state_checks.WAIT_STATE(ch, beats)
        return
    if item.item_type == merc.ITEM_WEAPON:
        kind = cast("int", item.value[3])  # a weapon: value[3] is its attack
        if kind < 0 or const.attack_table[kind].damage == merc.DAM_BASH:
            ch.send("You can only envenom edged weapons.\n")
            return
        if item.weapon_flags & WeaponFlag.POISON:
            handler_game.act("$p is already envenomed.", ch, item, None, merc.TO_CHAR)
            return
        percent = game_utils.number_percent()
        if percent < skill:
            level = int(ch.level * 1.5 * percent / 100)  # C: (level * 1.5) * percent / 100, a double cut to an int
            duration = game_utils.c_div(game_utils.c_div(ch.level, 4) * percent, 100)
            for where, location, modifier, bit in (
                (merc.TO_WEAPON, merc.APPLY_NONE, 0, WeaponFlag.POISON),
                (merc.TO_WEAPON, merc.APPLY_DAMROLL, game_utils.c_div(ch.level, 9), 0),
                (merc.TO_WEAPON, merc.APPLY_HITROLL, game_utils.c_div(ch.level, 9), 0),
            ):
                item.affect_add(
                    handler.init_affect(
                        "poison",
                        level,
                        duration,
                        location=location,
                        modifier=modifier,
                        bitvector=bit,
                        where=where,
                        aftype=state.AFT_SKILL,
                    )
                )
            handler_game.act("$n coats $p with deadly venom.", ch, item, None, merc.TO_ROOM)
            handler_game.act("You coat $p with venom.", ch, item, None, merc.TO_CHAR)
            state.improve(ch, "envenom", True, 3)
        else:
            handler_game.act("You fail to envenom $p.", ch, item, None, merc.TO_CHAR)
            state.improve(ch, "envenom", False, 3)
        state_checks.WAIT_STATE(ch, beats)
        return
    handler_game.act("You can't poison $p.", ch, item, None, merc.TO_CHAR)


# --- what one wears ---------------------------------------------------------------------


@api.command("wear", pos=merc.POS_RESTING, override=True)
def do_wear(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_wear 1981-2027 (hold too). A charmed mob wears
    nothing, and ``wear all`` leaves the weapons. KBK's wear_obj
    (lib/remainder_helpers.py) puts each on."""
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    if not arg:
        ch.send("Wear or hold what?\n")
        return
    if ch.is_npc() and ch.affected_by & AffectFlag.CHARM:
        ch.send("A mob wearing eq? Ha!\n")
        return
    wear = api.pack_module("kbk/lib/remainder_helpers.py")
    if arg == "all":
        for item_id in list(ch.items):
            item = instance.items.get(item_id)
            if item is None or item.wear_flags & WearFlag.WIELD:
                continue  # don't try to wear weapons
            if not item.equipped_to and ch.can_see_item(item):
                wear.wear_obj(ch, item, False)
        return
    item = ch.get_item_carry(arg, ch)
    if item is None:
        ch.send("You do not have that item.\n")
        return
    wear.wear_obj(ch, item, True)


api.register("hold", do_wear, pos=merc.POS_RESTING, override=True)


@api.command("remove", pos=merc.POS_RESTING, override=True)
def do_remove(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_remove 2029-2072: ``remove all``, which leaves a
    tattoo, and KBK's remove_obj."""
    wearing = api.pack_module("kbk/lib/remainder_helpers.py")
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    if not arg:
        ch.send("Remove what?\n")
        return
    if arg == "all":
        for item_id in list(ch.items):
            item = instance.items.get(item_id)
            if item is not None and item.equipped_to and ch.can_see_item(item) and item.equipped_to != WEAR_BRAND:
                wearing.remove_obj(ch, item.equipped_to, True)
        return
    item = ch.get_item_wear(arg)
    if item is None:
        ch.send("You do not have that item.\n")
        return
    if hooks.refused(ch, "remove", item):  # hooks/commands.py
        return
    wearing.remove_obj(ch, item.equipped_to, True)
