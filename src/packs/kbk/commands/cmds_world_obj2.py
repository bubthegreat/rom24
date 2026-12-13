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
    fight,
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
from rom24.flags import ActFlag, AffectFlag, ExtraFlag, WeaponFlag, WearFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)

# KBK merc.h
OBJ_VNUM_CORRECT_LICH_ELIXIR = 200
OBJ_VNUM_INCORRECT_LICH_ELIXIR = 201
OBJ_VNUM_DIVERS_DRAUGHT = 31109
OBJ_VNUM_HORN_VALERE = 13739
OBJ_VNUM_SCEPTRE_DEAD = 29750  # act_obj.c do_brandish
OBJ_VNUM_LIBRAM_CONJURATION = 29806  # act_obj.c do_recite
MOB_VNUM_DRANNOR_KNIGHT = 13730
MOB_VNUM_BANE = 13718  # act_obj.c obj_brandish_horn_valere
APPLY_ENHANCED_MOD = 30  # KBK's own affect location; the engine logs it as unknown, and keeps the affect
WEAR_BRAND = "brand"  # KBK's tattoo slot; the engine has none yet


def _improve(ch: Living, name: str, success: bool, mult: int) -> None:
    if ch.is_pc:
        cast("Pc", ch).check_improve(name, success, mult)  # Pc: is_pc above (see Living.is_npc)


def _kbk(af: handler_game.AFFECT_DATA, aftype: str, msg: str = "") -> handler_game.AFFECT_DATA:
    """KBK's af.aftype (AFT_SPELL, ...) and af.affect_list_msg of an affect."""
    state = api.pack_module("kbk/lib/state.py")
    state.affect(af).aftype = getattr(state, aftype)
    state.affect(af).affect_list_msg = msg
    return af


def _cabal_of(ch: Living) -> str:
    """KBK's ch->cabal (lib/cabals_helpers.py)."""
    return cast("str", api.pack_module("kbk/lib/cabals_helpers.py").of(ch))


def _rager_refuses(ch: Living, what: str) -> bool:
    """KBK act_obj.c do_brandish, do_zap, do_quaff, do_recite: a Rager uses
    no magic items."""
    if _cabal_of(ch) == "rager" and not ch.is_immortal():
        ch.send("You are a Rager, you don't use such things as %s!\n" % what)
        return True
    return False


def _spell(sn: object) -> str:
    """An object's spell value as the engine keeps it: a skill's name."""
    return sn if isinstance(sn, str) else ""


# --- shops ---------------------------------------------------------------------------


@api.command("buy", pos=merc.POS_RESTING, override=True)
def do_buy(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_buy 2751-2886. No pet shops; gold only; the keeper keeps no
    money; no upper limit on the number."""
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
        for t_obj_id in carrying[carrying.index(cast("int", obj.instance_id)) + 1 :]:  # obj is in the keeper's list (get_obj_keeper), so it has an id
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
        _improve(ch, "haggle", True, 4)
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
        if item.equipped_to or not ch.can_see_item(item) or cost <= 0 or (arg and not game_utils.is_name(arg, item.name)):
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


# --- staves, wands, potions and scrolls --------------------------------------------------


@api.command("brandish", pos=merc.POS_RESTING, override=True)
def do_brandish(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_brandish 2355-2461."""
    ch = ctx.ch
    staff = ch.get_eq("held")
    if staff is None:
        ch.send("You hold nothing in your hand.\n")
        return
    if staff.vnum == OBJ_VNUM_SCEPTRE_DEAD:
        _brandish_sceptre_dead(ch)
        return
    if staff.vnum == OBJ_VNUM_HORN_VALERE:
        _brandish_horn_valere(ch, staff)
        return
    if _rager_refuses(ch, "staves"):
        return
    if staff.item_type != merc.ITEM_STAFF:
        ch.send("You can brandish only with a staff.\n")
        return
    if staff.value[4] == 1:
        _brandish_phylactery(ch, staff)
        return
    sn = _spell(staff.value[3])
    if sn not in const.skill_table or const.skill_table[sn].spell_fun is const.SPELL_FUN_NULL:
        logger.error("BUG: Do_brandish: bad sn %s.", sn)
        return
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
    if cast("int", staff.value[2]) > 0:  # a staff: value[2] is its charges
        handler_game.act("$n brandishes $p.", ch, staff, None, merc.TO_ROOM)
        handler_game.act("You brandish $p.", ch, staff, None, merc.TO_CHAR)
        if ch.level < staff.level or game_utils.number_percent() >= 20 + game_utils.c_div(ch.get_skill("staves") * 4, 5):
            handler_game.act("You fail to invoke $p.", ch, staff, None, merc.TO_CHAR)
            handler_game.act("...and nothing happens.", ch, None, None, merc.TO_ROOM)
            _improve(ch, "staves", False, 2)
        else:
            target = const.skill_table[sn].target
            for vch_id in list(cast("Room", ch.in_room).people):  # Room: one who does this is in a room, as in KBK's C
                vch = instance.characters.get(vch_id)
                if vch is None:  # an earlier invoke took it away
                    continue
                if target in (merc.TAR_IGNORE, merc.TAR_CHAR_SELF):
                    if vch is not ch:
                        continue
                elif target == merc.TAR_CHAR_OFFENSIVE:
                    if vch.is_npc() if ch.is_npc() else not vch.is_npc():
                        continue
                elif target == merc.TAR_CHAR_DEFENSIVE:
                    if not vch.is_npc() if ch.is_npc() else vch.is_npc():
                        continue
                else:
                    logger.error("BUG: Do_brandish: bad target for sn %s.", sn)
                    return
                handler_magic.obj_cast_spell(sn, cast("int", staff.value[0]), ch, vch, None)  # value[0]: the staff's level
                _improve(ch, "staves", True, 2)
    staff.value[2] = cast("int", staff.value[2]) - 1
    if staff.value[2] <= 0:
        handler_game.act("$n's $p blazes bright and is gone.", ch, staff, None, merc.TO_ROOM)
        handler_game.act("Your $p blazes bright and is gone.", ch, staff, None, merc.TO_CHAR)
        staff.extract()


def _brandish_sceptre_dead(ch: Living) -> None:
    """KBK act_obj.c brandish_sceptre_dead 4017-4062: the undead mobs here
    stand still, and may be stunned."""
    stun = "power word stun" if "power word stun" in const.skill_table else ""
    for victim_id in list(cast("Room", ch.in_room).people):  # Room: one who does this is in a room, as in KBK's C
        victim = instance.characters.get(victim_id)
        if victim is None or not victim.is_npc() or not victim.act & ActFlag.UNDEAD:
            continue
        chance = 65 + (ch.level - victim.level) * 3
        if game_utils.number_percent() > chance:
            handler_game.act("$n's eyes flicker as the sceptre draws their attention, but then they return to normal.", victim, None, None, merc.TO_ROOM)
            continue
        handler_game.act("$n is transfixed by the power of the unholy sceptre of the dead and stops still.", victim, None, None, merc.TO_ROOM)
        handler_game.act("You are transfixed by the unholy power of the sceptre of dead.", victim, None, None, merc.TO_CHAR)
        fight.stop_fighting(victim, True)
        if ch.fighting is victim:
            fight.stop_fighting(ch, True)
        if not stun:
            continue
        if not victim.is_affected(stun) and not handler_magic.saves_spell(ch.level, victim, merc.DAM_OTHER):
            victim.affect_add(_kbk(handler_game.AFFECT_DATA(
                where=merc.TO_AFFECTS, type=stun, location=merc.APPLY_DEX, modifier=-5, duration=6, bitvector=0, level=ch.level,
            ), "AFT_SPELL"))


def _horn_count(ch: Living) -> int:
    """KBK act_obj.c obj_brandish_horn_valere: how many knights answer each
    class."""
    name = cast("const.Guild", ch.guild).name if ch.guild else ""
    return {"warrior": 3, "paladin": 3, "ranger": 2, "healer": 2, "monk": 3, "anti-paladin": 0, "assassin": 0, "necromancer": 0}.get(name, 1)


def _horn_used(ch: Living, horn: Items) -> None:
    horn.value[1] = cast("int", horn.value[1]) - 1
    if horn.value[1] > 0:
        return
    handler_game.act("$p crumbles to dust.", ch, horn, None, merc.TO_ROOM)
    handler_game.act("$p crumbles to dust.", ch, horn, None, merc.TO_CHAR)
    horn.extract()


def _brandish_horn_valere(ch: Living, horn: Items) -> None:
    """KBK act_obj.c obj_brandish_horn_valere 3688-3788: against Bane, the
    knights of Drannor come."""
    people = [instance.characters[number] for number in cast("Room", ch.in_room).people]  # Room: one who does this is in a room, as in KBK's C
    bane = next(
        (mob for mob in people if mob.is_npc() and getattr(mob, "vnum", 0) == MOB_VNUM_BANE and (mob.fighting is ch or ch.fighting is mob)),
        None,
    )
    num = _horn_count(ch)
    if bane is None or ch.is_npc() or num == 0:
        handler_game.act("$n raises $p and blows a resounding call but nothing happens.", ch, horn, None, merc.TO_ROOM)
        handler_game.act("You raise $p and blow a resounding call but nothing happens.", ch, horn, None, merc.TO_CHAR)
        _horn_used(ch, horn)
        return
    handler_game.act("$n raises $p and blows a resounding battle call!", ch, horn, None, merc.TO_ROOM)
    handler_game.act("You raise $p and blow a resounding battle call!", ch, horn, None, merc.TO_CHAR)
    template = instance.npc_templates.get(MOB_VNUM_DRANNOR_KNIGHT)
    if template is None:
        _horn_used(ch, horn)
        return
    warriors = []
    for _ in range(max(1, num)):
        warrior = object_creator.create_mobile(template)
        cast("Room", ch.in_room).put(warrior)
        warriors.append(warrior)
    for warrior in warriors:
        handler_game.act("$n appears in a burning halo of light!", warrior, None, None, merc.TO_ROOM)
        handler_game.act("$n screams and attacks!", warrior, None, None, merc.TO_ROOM)
        fight.multi_hit(warrior, bane, merc.TYPE_UNDEFINED)
    _horn_used(ch, horn)


def _brandish_phylactery(ch: Living, staff: Items) -> None:
    """KBK act_obj.c obj_brandish_phylactery 4194-4201."""
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    handler_game.act("$n invokes $p.", ch, staff, None, merc.TO_ROOM)
    handler_game.act("You invoke $p.", ch, staff, None, merc.TO_CHAR)
    handler_magic.obj_cast_spell(_spell(staff.value[3]), cast("int", staff.value[0]), ch, None, None)


_RACES_OF = {
    "human": ("human",), "dwarf": ("dwarf", "duergar"), "elf": ("elf",), "drow": ("dark-elf",),
    "giant": ("cloud", "storm", "fire"), "centaur": ("centaur",), "troll": ("troll",), "draconian": ("draconian",),
    "gnome": ("gnome",),
}
_CLASSES = ("ranger", "warrior", "assassin", "paladin", "thief", "necromancer", "channeler", "elementalist", "healer", "zealot", "bard")
_CABALS = ("ancient", "arcana", "rager", "outlaw", "bounty", "knight", "sylvan")
_MAGES = ("anti-paladin", "channeler", "necromancer", "elementalist")


def is_restricted(ch: Living, obj: Items) -> bool:
    """KBK act_obj.c is_restricted 3317-3364. The names are those of the
    object's ``restrict`` list (sections.py); newbie only is off in KBK."""
    if ch.is_npc() and not ch.affected_by & AffectFlag.CHARM:
        return False
    if obj.owner not in ("", "none") and obj.owner.lower() != ch.true_name.lower():
        return True
    held = cast("list[str]", obj.packs["kbk"].restrict)
    race = ch.race.name
    guild = cast("const.Guild", ch.guild).name if ch.guild else ""
    status = any(word in held and _cabal_of(ch) != word for word in _CABALS)
    status |= any(word in held and race not in races for word, races in _RACES_OF.items())
    status |= any(word in held and guild != word for word in _CLASSES)
    status |= "anti_paladin" in held and guild != "anti-paladin"
    status |= "mage" in held and guild not in _MAGES
    return status


@api.command("zap", pos=merc.POS_RESTING, override=True)
def do_zap(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_zap 2463-2563."""
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    if _rager_refuses(ch, "wands"):
        return
    if not arg and ch.fighting is None:
        ch.send("Zap whom or what?\n")
        return
    wand = ch.get_eq("held")
    if wand is None:
        ch.send("You hold nothing in your hand.\n")
        return
    if wand.item_type != merc.ITEM_WAND:
        ch.send("You can zap only with a wand.\n")
        return
    if is_restricted(ch, wand):
        ch.send("This wand was not meant for your use.\n")
        return
    obj = None
    if not arg:
        victim = ch.fighting
    else:
        victim = ch.get_char_room(arg)
        if victim is None:
            obj = ch.get_item_here(arg)
        if victim is None and obj is None:
            ch.send("You can't find it.\n")
            return
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
    if cast("int", wand.value[2]) > 0:  # a wand: value[2] is its charges
        if victim is not None:
            handler_game.act("$n zaps $N with $p.", ch, wand, victim, merc.TO_NOTVICT)
            handler_game.act("You zap $N with $p.", ch, wand, victim, merc.TO_CHAR)
            handler_game.act("$n zaps you with $p.", ch, wand, victim, merc.TO_VICT)
        else:
            handler_game.act("$n zaps $P with $p.", ch, wand, obj, merc.TO_ROOM)
            handler_game.act("You zap $P with $p.", ch, wand, obj, merc.TO_CHAR)
        if ch.level < wand.level or game_utils.number_percent() >= 20 + game_utils.c_div(ch.get_skill("wands") * 4, 5):
            handler_game.act("Your efforts with $p produce only smoke and sparks.", ch, wand, None, merc.TO_CHAR)
            handler_game.act("$n's efforts with $p produce only smoke and sparks.", ch, wand, None, merc.TO_ROOM)
            _improve(ch, "wands", False, 2)
        else:
            handler_magic.obj_cast_spell(_spell(wand.value[3]), cast("int", wand.value[0]), ch, victim, obj)
            _improve(ch, "wands", True, 2)
    wand.value[2] = cast("int", wand.value[2]) - 1
    if wand.value[2] <= 0:
        handler_game.act("$n's $p explodes into fragments.", ch, wand, None, merc.TO_ROOM)
        handler_game.act("Your $p explodes into fragments.", ch, wand, None, merc.TO_CHAR)
        wand.extract()


@api.command("quaff", pos=merc.POS_RESTING, override=True)
def do_quaff(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_quaff 2167-2267. No level test; not while fighting; the lich
    quest's elixirs and the Timekeeper's diver's draught."""
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    if _rager_refuses(ch, "potions"):
        return
    if not arg:
        ch.send("Quaff what?\n")
        return
    obj = ch.get_item_carry(arg, ch)
    if obj is None:
        ch.send("You do not have that potion.\n")
        return
    if obj.item_type != merc.ITEM_POTION:
        ch.send("You can quaff only potions.\n")
        return
    if ch.fighting is not None:
        ch.send("You're too busy fighting to quaff.\n")
        return
    handler_game.act("$n quaffs $p.", ch, obj, None, merc.TO_ROOM)
    handler_game.act("You quaff $p.", ch, obj, None, merc.TO_CHAR)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    if obj.vnum in (OBJ_VNUM_CORRECT_LICH_ELIXIR, OBJ_VNUM_INCORRECT_LICH_ELIXIR):
        # The lich quest reads the level: 59 is the right elixir, 60 the wrong.
        level = 59 if obj.vnum == OBJ_VNUM_CORRECT_LICH_ELIXIR else 60
        ch.affect_add(_kbk(handler_game.AFFECT_DATA(
            where=merc.TO_AFFECTS, type="lich elixir affect", duration=-1, location=APPLY_ENHANCED_MOD, modifier=8, level=level,
        ), "AFT_INVIS"))
        obj.extract()
        return
    if obj.vnum == OBJ_VNUM_DIVERS_DRAUGHT:
        # The diver's draught. AffectFlag.SWIM is KBK's AFF_WATERBREATHING (flags.py).
        ch.affect_add(_kbk(handler_game.AFFECT_DATA(
            where=merc.TO_AFFECTS, type="water breathing", bitvector=AffectFlag.SWIM, duration=3, level=cast("int", obj.value[0]),
        ), "AFT_SKILL", "lets you breathe water, for a while"))
        if ch.is_affected("drowning"):
            ch.affect_strip("drowning")
        ch.send("Your chest tightens, then eases. The next breath tastes of pondwater.\n")
        obj.extract()
        return
    for slot in (1, 2, 3):
        handler_magic.obj_cast_spell(_spell(obj.value[slot]), cast("int", obj.value[0]), ch, ch, None)
    obj.extract()


@api.command("recite", pos=merc.POS_RESTING, override=True)
def do_recite(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_recite 2269-2353. Not while fighting; the libram of
    infinite conjuration."""
    ch = ctx.ch
    rest, arg1 = game_utils.read_word(ctx.arg)
    _rest, arg2 = game_utils.read_word(rest)
    if _rager_refuses(ch, "scrolls"):
        return
    scroll = ch.get_item_carry(arg1, ch)
    if scroll is None:
        ch.send("You do not have that scroll.\n")
        return
    if scroll.item_type != merc.ITEM_SCROLL:
        ch.send("You can recite only scrolls.\n")
        return
    if ch.level < scroll.level:
        ch.send("This scroll is too complex for you to comprehend.\n")
        return
    if ch.fighting is not None:
        ch.send("You're too busy fighting to recite.\n")
        return
    obj = None
    victim: Living | None = ch
    if arg2:
        victim = ch.get_char_room(arg2)
        if victim is None:
            obj = ch.get_item_here(arg2)
        if victim is None and obj is None:
            ch.send("You can't find it.\n")
            return
    handler_game.act("$n recites $p.", ch, scroll, None, merc.TO_ROOM)
    handler_game.act("You recite $p.", ch, scroll, None, merc.TO_CHAR)
    if game_utils.number_percent() >= 20 + game_utils.c_div(ch.get_skill("scrolls") * 4, 5):
        ch.send("You mispronounce a syllable.\n")
        _improve(ch, "scrolls", False, 2)
        if scroll.vnum == OBJ_VNUM_LIBRAM_CONJURATION:
            _recite_libram(ch, victim, scroll, obj, False)
            return
    elif scroll.vnum == OBJ_VNUM_LIBRAM_CONJURATION:
        _recite_libram(ch, victim, scroll, obj, True)
        return
    else:
        for slot in (1, 2, 3):
            handler_magic.obj_cast_spell(_spell(scroll.value[slot]), cast("int", scroll.value[0]), ch, victim, obj)
        _improve(ch, "scrolls", True, 2)
    scroll.extract()


# recite_libram_conjuration: number_range(0, 53) picks one; 0 and 53 fall to "detect invis".
_LIBRAM = (
    "detect invis", "armor", "shield", "bless", "protection good", "protection evil", "protective shield", "detect invis",
    "detect evil", "detect magic", "fireball", "iceball", "cone of cold", "power word kill", "curse", "blindness",
    "cure blind", "poison", "cure poison", "plague", "cure disease", "word of recall", "haste", "slow", "absorb",
    "chain lightning", "lightning bolt", "magic missile", "acid blast", "acid needles", "frostbolt", "grounding", "fly",
    "passdoor", "chill touch", "create spring", "pox", "charm", "energy drain", "teleport", "deathspell",
    "enchant weapon", "enchant armor", "invis", "mass invis", "timestop", "earthquake", "firestream", "sanctuary",
    "forget", "concatenate", "harm", "heal", "detect invis",
)


def _recite_libram(ch: Living, victim: Living | None, scroll: Items, obj: Items | None, read: bool) -> None:
    """KBK act_obj.c recite_libram_conjuration 3790-4016: it casts if read
    right, then (19 times in 20) writes itself new spells."""
    if read:
        for slot in (1, 2, 3):
            handler_magic.obj_cast_spell(_spell(scroll.value[slot]), cast("int", scroll.value[0]), ch, victim, obj)
        _improve(ch, "scrolls", True, 5)
    if game_utils.number_percent() < 5:
        handler_game.act("$n's libram of infinite conjuration glows brightly and vanishes!", ch, None, None, merc.TO_ROOM)
        handler_game.act("Your libram of infinite conjuration glows brightly then vanishes!", ch, None, None, merc.TO_CHAR)
        scroll.extract()
        return
    scroll.value[0] = game_utils.number_range(44, 56)
    scroll.value[1] = scroll.value[2] = scroll.value[3] = ""  # KBK's -1: no spell
    slot = 1
    while True:
        spell = _LIBRAM[game_utils.number_range(0, 53)]
        if spell not in const.skill_table or spell == "reserved":  # skill_lookup's sn <= 0
            continue
        scroll.value[slot] = spell
        if slot == 3 or game_utils.number_percent() < (75 if slot == 1 else 85):
            break
        slot += 1
    ch.send("Your libram of infinite conjuration glows softly and new words appear on the page.\n")


# --- food and drink ---------------------------------------------------------------------


@api.command("drink", pos=merc.POS_RESTING, override=True)
def do_drink(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_drink 1378-1505. Not while fighting; no fullness."""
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
        ch.affect_join(_kbk(handler_game.AFFECT_DATA(
            where=merc.TO_AFFECTS, type="poison", level=game_utils.number_fuzzy(amount), duration=3 * amount,
            location=merc.APPLY_NONE, modifier=0, bitvector=AffectFlag.POISON,
        ), "AFT_SPELL"))
    if cast("int", obj.value[0]) > 0:
        obj.value[1] = cast("int", obj.value[1]) - amount


@api.command("eat", pos=merc.POS_RESTING, override=True)
def do_eat(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_eat 1507-1590. Food feeds by three times its value[1]; a
    pill casts four spells; not while fighting; no fullness."""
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
            ch.affect_join(_kbk(handler_game.AFFECT_DATA(
                where=merc.TO_AFFECTS, type="poison", level=game_utils.number_fuzzy(cast("int", obj.value[0])),
                duration=2 * cast("int", obj.value[0]), location=merc.APPLY_NONE, modifier=0, bitvector=AffectFlag.POISON,
            ), "AFT_SPELL"))
    elif obj.item_type == merc.ITEM_PILL:
        for slot in (1, 2, 3, 4):
            handler_magic.obj_cast_spell(_spell(obj.value[slot]), cast("int", obj.value[0]), ch, ch, None)
    obj.extract()


@api.command("envenom", pos=merc.POS_RESTING, override=True)
def do_envenom(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_envenom 1061-1183. A weapon of any kind may take the poison; the
    venom lasts by level and adds hit and damage."""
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
                _improve(ch, "envenom", True, 4)
            state_checks.WAIT_STATE(ch, beats)
            return
        handler_game.act("You fail to poison $p.", ch, item, None, merc.TO_CHAR)
        if not item.value[3]:
            _improve(ch, "envenom", False, 4)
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
                item.affect_add(_kbk(handler_game.AFFECT_DATA(
                    where=where, type="poison", level=level, duration=duration, location=location, modifier=modifier, bitvector=bit,
                ), "AFT_SKILL"))
            handler_game.act("$n coats $p with deadly venom.", ch, item, None, merc.TO_ROOM)
            handler_game.act("You coat $p with venom.", ch, item, None, merc.TO_CHAR)
            _improve(ch, "envenom", True, 3)
        else:
            handler_game.act("You fail to envenom $p.", ch, item, None, merc.TO_CHAR)
            _improve(ch, "envenom", False, 3)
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


def _remove_obj(ch: Living, item: Items) -> bool:
    """KBK act_obj.c remove_obj 1595-1628: an immortal is told, and takes it
    off all the same."""
    if item.extra_flags & ExtraFlag.NO_REMOVE:
        handler_game.act("You can't remove $p.", ch, item, None, merc.TO_CHAR)
        if not ch.is_immortal():
            return False
    ch.raw_unequip(item)
    handler_game.act("$n stops using $p.", ch, item, None, merc.TO_ROOM)
    handler_game.act("You stop using $p.", ch, item, None, merc.TO_CHAR)
    return True


@api.command("remove", pos=merc.POS_RESTING, override=True)
def do_remove(ctx: api.CommandCtx) -> None:
    """KBK act_obj.c do_remove 2029-2072: ``remove all``; nobody lets go of
    an unholy-blessed weapon under unholy affinity; a tattoo stays."""
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    if not arg:
        ch.send("Remove what?\n")
        return
    if arg == "all":
        for item_id in list(ch.items):
            item = instance.items.get(item_id)
            if item is not None and item.equipped_to and ch.can_see_item(item) and item.equipped_to != WEAR_BRAND:
                _remove_obj(ch, item)
        return
    item = ch.get_item_wear(arg)
    if item is None:
        ch.send("You do not have that item.\n")
        return
    if ch.is_affected("unholy affinity") and state_checks.affect_find(item.affected, "unholy bless"):
        ch.send("You can't bear to let it out of your hand!\n")
        return
    if item.equipped_to == WEAR_BRAND and not ch.is_immortal():
        ch.send("You can't remove a tattoo!\n")
        return
    _remove_obj(ch, item)
