"""The skills' objects and mobs (KBK iprog.c, mprog.c): the rangers' staves,
the warriors' quest rewards, the liches' phylacteries, and the animated armor
and weapon of the spells that make them."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, instance, merc, nanny, state_checks


def _kbk() -> ModuleType:
    """KBK's prog helpers (lib/progs_helpers.py), as loaded now."""
    return api.pack_module("kbk/lib/progs_helpers.py")


if TYPE_CHECKING:
    from collections.abc import Callable

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.prog_context import Ctx

act = handler_game.act


def _who(ctx: Ctx) -> tuple[Living, Items]:
    return cast("Living", ctx.actor), cast("Items", ctx.obj)


# --- the rangers' staves --------------------------------------------------------------------


def fight_prog_ranger_staff(ctx: Ctx) -> None:
    """KBK iprog.c 642-651."""
    ch, obj = _who(ctx)
    if ch.slots.main_hand is obj and game_utils.number_percent() < 8:
        ch.send("Your ranger's staff glows blue!\n")
        act("$n's ranger's staff glows blue!", ch, None, None, merc.TO_ROOM)
        ch.hit = min(ch.hit + 75, ch.max_hit)


for _vnum in (2963, 2964, 2965):
    api.on_fight(obj=_vnum)(fight_prog_ranger_staff)


# --- the warriors' quest rewards ----------------------------------------------------------------

BOOTS, GAUNTLETS, PLATE, WEAPON = 2966, 2967, 2968, 2999


@api.on_wear(BOOTS)
def wear_prog_quest_reward_warrior_boots(ctx: Ctx) -> None:
    """KBK iprog.c 3466-3472."""
    ch = cast("Living", ctx.actor)
    if not ch.is_npc():
        cast("Pc", ch).learned["march"] = 100
    ch.send("You feel a rush of insight into the March skill!\n")


@api.on_remove(BOOTS)
def remove_prog_quest_reward_warrior_boots(ctx: Ctx) -> None:
    """KBK iprog.c 3481-3487."""
    ch = cast("Living", ctx.actor)
    if not ch.is_npc():
        cast("Pc", ch).learned["march"] = -2
    ch.send("You lose your ability to March!\n")


@api.on_wear(WEAPON)
def wear_prog_quest_reward_warrior_weapon(ctx: Ctx) -> None:
    """KBK iprog.c 3459-3464."""
    ch, obj = _who(ctx)
    ch.send("As you grip %s, you feel empowered by the spirit of Victory.\n" % obj.short_descr)


@api.on_remove(WEAPON)
def remove_prog_quest_reward_warrior_weapon(ctx: Ctx) -> None:
    """KBK iprog.c 3474-3479."""
    ch, obj = _who(ctx)
    ch.send("The spirit of Victory leaves you as you remove %s.\n" % obj.short_descr)


@api.on_remove(PLATE)
def remove_prog_quest_reward_warrior_plate(ctx: Ctx) -> None:
    """KBK iprog.c 3489-3497."""
    ch, obj = _who(ctx)
    if ch.is_affected("valiant wrath"):
        act("You lose your fervor as you remove $p.", ch, obj, None, merc.TO_CHAR)
        act("$n looks less zealous as $e removes $p.", ch, obj, None, merc.TO_ROOM)
        ch.affect_strip("valiant wrath")


@api.on_remove(GAUNTLETS)
def remove_prog_quest_reward_warrior_gauntlets(ctx: Ctx) -> None:
    """KBK iprog.c 3499-3511."""
    ch, obj = _who(ctx)
    af = state_checks.affect_find(ch.affected, "spiderhands")
    if af is not None and af.packs["kbk"].name == "weaponmeld":
        act("As you remove $p, your weapon is freed from their clasp.", ch, obj, None, merc.TO_CHAR)
        act("$n's weapon is freed from $p's clasp as $e removes them.", ch, obj, None, merc.TO_ROOM)
        ch.affect_remove(af)


@api.on_pulse(obj=PLATE)
def pulse_prog_quest_reward_warrior_plate(ctx: Ctx) -> None:
    """KBK iprog.c 3649-3671: at a tick, it may fill its wearer with zeal."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = ctx.actor, cast("Items", ctx.obj)
    if ch is None or ch.is_npc() or not _kbk().is_worn(obj) or ctx.arg != "tick":
        return
    if not ch.is_affected("valiant wrath") and game_utils.number_percent() < 30:
        act("$p glows a deep red and you are suddenly filled with fervor and zeal!", ch, obj, None, merc.TO_CHAR)
        act("$n's $p glows a deep red.", ch, obj, None, merc.TO_ROOM)
        ch.affect_add(
            handler.init_affect(
                "valiant wrath",
                ch.level,
                3,
                location=merc.APPLY_DAMROLL,
                modifier=10,
                aftype=state.AFT_POWER,
                msg="raises damroll by 10 and modifies your strikes to deal Sound-elemental damage",
            )
        )


@api.on_pulse(obj=GAUNTLETS)
def pulse_prog_quest_reward_warrior_gauntlets(ctx: Ctx) -> None:
    """KBK iprog.c 3673-3693: at a tick, the weapon may meld to the hand."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = ctx.actor, cast("Items", ctx.obj)
    if ch is None or ch.is_npc() or not _kbk().is_worn(obj) or ctx.arg != "tick":
        return
    if not ch.is_affected("spiderhands") and game_utils.number_percent() < 30:
        act("You feel a burning sensation as $p melds with your gauntlets.", ch, obj, None, merc.TO_CHAR)
        act("$n's weapon melds with $s gauntlets!", ch, obj, None, merc.TO_ROOM)
        ch.affect_add(
            handler.init_affect(
                "spiderhands",
                duration=game_utils.number_range(1, 2),
                aftype=state.AFT_POWER,
                name="weaponmeld",
                msg="grants immunity to disarm attempts",
            )
        )


# Each form of Victory: the word, its condition, its class, what it is called,
# its keywords, what lies on the ground, its weight, and how its form is told.
VICTORY = (
    (
        "sword",
        91,
        "sword",
        "a finely-honed longsword named 'Victory'",
        "victory longsword sword",
        "The Sword of Victory lies here. A meticulously inscribed message is carved into it.",
        9,
        "the form of a sword",
    ),
    (
        "axe",
        92,
        "axe",
        "a mithril-edged decapitator named 'Victory'",
        "victory decapitator axe",
        "The Axe of Victory lies here. A meticulously inscribed message is carved into it.",
        11,
        "the form of an axe",
    ),
    (
        "dagger",
        93,
        "dagger",
        "a serrated mithril knife named 'Victory'",
        "victory dagger knife",
        "The Knife of Victory lies here. A meticulously inscribed message is carved into it.",
        6,
        "the form of a dagger",
    ),
    (
        "flail",
        94,
        "flail",
        "a mithril-chained morning-star named 'Victory'",
        "victory morning-star flail",
        "The Flail of Victory lies here. A meticulously inscribed message is carved into it.",
        13,
        "the form of a flail",
    ),
    (
        "mace",
        95,
        "mace",
        "a spiked mace of reinforced mithril named 'Victory'",
        "victory mace",
        "The Mace of Victory lies here. A meticulously inscribed message is carved into it.",
        10,
        "the form of a mace",
    ),
    (
        "polearm",
        96,
        "polearm",
        "a slender poleaxe of shining mithril named 'Victory'",
        "victory poleaxe polearm",
        "The Polearm of Victory lies here. A meticulously inscribed message is carved into it.",
        20,
        "the form of a polearm",
    ),
    (
        "spear",
        97,
        "spear",
        "a mithril dragon-lance named 'Victory'",
        "victory dragonlance dragon-lance spear",
        "The Spear of Victory lies here. A meticulously inscribed message is carved into it.",
        17,
        "the form of a spear",
    ),
    (
        "staff",
        98,
        "staff",
        "a mithril-laced staff of fine wood named 'Victory'",
        "victory staff",
        "The Staff of Victory lies here. A meticulously inscribed message is carved into it.",
        14,
        "the form of a staff",
    ),
    (
        "whip",
        99,
        "whip",
        "a lightweight dragonscale whip named 'Victory'",
        "victory whip",
        "The Whip of Victory lies here. A meticulously inscribed message is carved into it.",
        8,
        "the form of a whip",
    ),
    (
        "fist",
        100,
        "exotic",
        "an oddly-shaped steel weapon named 'Fist of Victory'",
        "victory fist",
        "The Fist of Victory lies here. A meticulously inscribed message is carved into it.",
        8,
        None,
    ),
)


@api.on_speech(obj=WEAPON)
def speech_prog_quest_reward_warrior_weapon(ctx: Ctx) -> None:
    """KBK iprog.c 3513-3647: Victory takes the form its wielder calls for."""
    ch, obj = _who(ctx)
    for word, condition, weapon, short, name, description, weight, form in VICTORY:
        call = "ictory to the %s!" % word
        if (
            ("V" + call not in ctx.arg and "v" + call not in ctx.arg)
            or not _kbk().is_worn(obj)
            or obj.condition == condition
        ):
            continue
        act("$p glows and is encompassed in a bright light.", ch, obj, None, merc.TO_CHAR)
        act("$n's $p glows and is encompassed in a bright light.", ch, obj, None, merc.TO_ROOM)
        if form is None:
            act("As the light fades, $p has taken an odd, fist-like shape!", ch, obj, None, merc.TO_CHAR)
            act(
                "As the light around it fades, $n's $p has taken the form of an odd, fist-like shape!",
                ch,
                obj,
                None,
                merc.TO_ROOM,
            )
        else:
            act("As the light fades, $p has taken %s!" % form, ch, obj, None, merc.TO_CHAR)
            act("As the light around it fades, $n's $p has taken %s!" % form, ch, obj, None, merc.TO_ROOM)
        obj.value[0] = weapon
        obj.short_descr, obj.name, obj.description = short, name, description
        obj.condition, obj.weight = condition, weight


# --- the liches' phylacteries -------------------------------------------------------------------

type Invoke = Callable[[Living, Items, str], bool | None]

ESCAPES = "The purpose of this phylactery escapes you.\n"
HOLD_IT = "You must be holding it to invoke its powers!\n"
FIGHTING = "You must be fighting to invoke this phylactery's powers.\n"


def _raise(ch: Living, obj: Items) -> None:
    act("You raise $p in a clenched fist!", ch, obj, None, merc.TO_CHAR)
    act("$n raises $p in a clenched fist!", ch, obj, None, merc.TO_ROOM)


def phylactery(vnum: int) -> Callable[[Invoke], Invoke]:
    """A lich's phylactery (KBK iprog.c 2052-3400): only a lich who holds it
    may invoke it. The power runs; when it returns False, it was not spent.
    Spent, the phylactery wears (it crumbles at the last), and the lich waits
    two rounds."""

    def deco(power: Invoke) -> Invoke:
        def invoke(ctx: Ctx) -> None:
            ch, obj = _who(ctx)
            if ch.race.name != "lich":
                ch.send(ESCAPES)
                return
            if not _kbk().is_worn(obj):
                ch.send(HOLD_IT)
                return
            if power(ch, obj, ctx.arg) is False:
                return
            if obj.condition == 1:
                act("$p crumbles into dust in your hands.", ch, obj, None, merc.TO_CHAR)
                act("$p crumbles into dust in $n's hands.", ch, obj, None, merc.TO_ROOM)
                obj.extract()
            else:
                obj.condition -= 1
            state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)

        invoke.__name__ = getattr(power, "__name__", "invoke")
        api.on_invoke(vnum)(invoke)
        return power

    return deco


def _same_area(ch: Living) -> list[Living]:
    """The players in ch's area but ch (KBK walks descriptor_list)."""
    found = []
    for d in merc.descriptor_list:
        other = d.character
        if not d.is_connected(nanny.con_playing) or other is None or other is ch:
            continue
        other = cast("Living", other)
        if other.in_room is not None and ch.in_room is not None and other.in_room.in_area is ch.in_room.in_area:
            found.append(other)
    return found


@phylactery(2969)
def invoke_prog_black_sapphire(ch: Living, obj: Items, argument: str) -> None:
    """KBK iprog.c 2052-2101: a curse on all others in the area."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    _raise(ch, obj)
    for other in _same_area(ch):
        if other.is_immortal() or state.is_ghost(other) or other.is_affected(api.AffectFlag.CURSE):
            continue
        act("You feel your stomach twist suddenly as dark magic washes over you.", other, None, None, merc.TO_CHAR)
        act("You feel unclean.", other, None, None, merc.TO_CHAR)
        act("$n looks uncomfortable.", other, None, None, merc.TO_ROOM)
        for location, modifier in (
            (merc.APPLY_SAVING_SPELL, int(ch.level / 8.5)),
            (merc.APPLY_HITROLL, int((ch.level / 8.5) * -1)),
        ):
            other.affect_add(
                handler.init_affect(
                    "curse",
                    ch.level,
                    ch.level // 5,
                    location=location,
                    modifier=modifier,
                    bitvector=api.AffectFlag.CURSE,
                )
            )


@phylactery(2971)
def invoke_prog_black_opal(ch: Living, obj: Items, argument: str) -> None:
    """KBK iprog.c 2103-2147: plague on all others in the area."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    _raise(ch, obj)
    for other in _same_area(ch):
        if other.is_immortal() or state.is_ghost(other) or other.is_affected(api.AffectFlag.PLAGUE):
            continue
        act("You feel your stomach twist suddenly as dark magic washes over you.", other, None, None, merc.TO_CHAR)
        act("You scream in agony as plague sores erupt from your skin.", other, None, None, merc.TO_CHAR)
        act("$n screams in agony as plague sores erupt from $s skin.", other, None, None, merc.TO_ROOM)
        other.affect_add(
            handler.init_affect(
                "plague",
                ch.level - 15,
                ch.level // 5,
                location=merc.APPLY_STR,
                modifier=ch.level // 10,
                bitvector=api.AffectFlag.PLAGUE,
            )
        )


@phylactery(2972)
def invoke_prog_soapstone(ch: Living, obj: Items, argument: str) -> bool | None:
    """KBK iprog.c 2149-2207: the foe slows and softens."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    victim = ch.fighting
    if victim is None:
        ch.send(FIGHTING)
        return False
    _raise(ch, obj)
    if not victim.is_affected(api.AffectFlag.SLOW):
        act("You feel yourself slow down.", ch, None, victim, merc.TO_VICT)
        act("$N is moving more slowly.", ch, None, victim, merc.TO_CHAR)
        act("$N is moving more slowly.", ch, None, victim, merc.TO_NOTVICT)
        victim.affect_add(
            handler.init_affect(
                "slow",
                ch.level - 15,
                ch.level // 5,
                location=merc.APPLY_DEX,
                modifier=ch.level // 10,
                bitvector=api.AffectFlag.SLOW,
            )
        )
    else:
        ch.send("They are already slowed.\n")
    if not victim.is_affected("soften"):
        act("You feel more frail.", ch, None, victim, merc.TO_VICT)
        act("$N seems more frail.", ch, None, victim, merc.TO_CHAR)
        act("$N seems more frail.", ch, None, victim, merc.TO_NOTVICT)
        victim.affect_add(handler.init_affect("soften", ch.level - 15, ch.level // 5))
    else:
        ch.send("They are already frail.\n")
    return None


@phylactery(2973)
def invoke_prog_bloodstone(ch: Living, obj: Items, argument: str) -> bool | None:
    """KBK iprog.c 2209-2252: one rots, and attacks the lich."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    if not argument:
        ch.send("Invoke it upon who?\n")
        return False
    victim = ch.get_char_room(argument)
    if victim is None:
        ch.send("They aren't here.\n")
        return False
    _raise(ch, obj)
    if not victim.is_affected("rot"):
        act("You feel your body begin to decompose!", ch, None, victim, merc.TO_VICT)
        act("$N's body begins decomposing before him!", ch, None, victim, merc.TO_CHAR)
        act("$N's body begins decomposing before him!", ch, None, victim, merc.TO_NOTVICT)
        victim.affect_add(handler.init_affect("rot", ch.level - 15, int(ch.level / 3.5)))
    else:
        ch.send("They are already rotting away.\n")
    _spend(ch, obj)
    fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
    return False


def _spend(ch: Living, obj: Items) -> None:
    """A phylactery wears (KBK's tail of each invoke prog), where the attack
    comes between it and the wait."""
    if obj.condition == 1:
        act("$p crumbles into dust in your hands.", ch, obj, None, merc.TO_CHAR)
        act("$p crumbles into dust in $n's hands.", ch, obj, None, merc.TO_ROOM)
        obj.extract()
    else:
        obj.condition -= 1


@phylactery(2974)
def invoke_prog_black_pearl(ch: Living, obj: Items, argument: str) -> None:
    """KBK iprog.c 2254-2284."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    _raise(ch, obj)
    ch.send("Your heart fills with darkness.\n")
    ch.affect_add(
        handler.init_affect(
            "darkheart",
            ch.level,
            ch.level,
            bitvector=api.ImmFlag.HOLY,
            where=merc.TO_IMMUNE,
            aftype=state.AFT_POWER,
        )
    )


@phylactery(2975)
def invoke_prog_diamond(ch: Living, obj: Items, argument: str) -> None:
    """KBK iprog.c 2286-2323."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    _raise(ch, obj)
    ch.send("Your rotting flesh hardens into stone.\n")
    act("$n's rotting flesh hardens into stone.", ch, None, None, merc.TO_ROOM)
    if not ch.is_affected("stone skin"):
        ch.affect_add(
            handler.init_affect(
                "stone skin",
                ch.level,
                -1,
                location=merc.APPLY_AC,
                modifier=-40,
                aftype=state.AFT_POWER,
            )
        )
    else:
        ch.send("Your skin is already hardened.\n")


@phylactery(2976)
def invoke_prog_pale_jade(ch: Living, obj: Items, argument: str) -> None:
    """KBK iprog.c 2325-2362."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    _raise(ch, obj)
    ch.send("You feel aligned with darkness.\n")
    if not ch.is_affected(api.AffectFlag.PROTECT_GOOD):
        ch.affect_add(
            handler.init_affect(
                "protection good",
                ch.level,
                ch.level,
                location=merc.APPLY_SAVING_SPELL,
                modifier=-10,
                bitvector=api.AffectFlag.PROTECT_GOOD,
                aftype=state.AFT_POWER,
            )
        )
    else:
        ch.send("You are already aligned with darkness.\n")


@phylactery(2970)
def invoke_prog_fire_opal(ch: Living, obj: Items, argument: str) -> bool | None:
    """KBK iprog.c 2364-2400."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    _raise(ch, obj)
    if ch.is_affected("transform"):
        ch.send("Your body is already transformed.\n")
        return False
    ch.send("Your bones and rotting flesh rearrange themselves, granting you increased vitality.\n")
    act(
        "$n grins as $s bones and rotting flesh rearrange themselves in a gruesome manner.",
        ch,
        None,
        None,
        merc.TO_ROOM,
    )
    ch.affect_add(
        handler.init_affect(
            "transform",
            ch.level,
            ch.level,
            location=merc.APPLY_HIT,
            modifier=game_utils.number_range(850, 950),
            aftype=state.AFT_POWER,
        )
    )
    return None


# The six elemental shields of the violet garnet: the skill, and what is told.
SHIELDS = (
    (
        "shield of flames",
        "A shield of flames flares into existence around you.",
        "A shield of flames flares into existence around $n.",
        "You are already shielded in flames.\n",
    ),
    (
        "shield of bubbles",
        "A protective shield of bubbles envelops you.",
        "A protective shield of bubbles envelops $n.",
        "You are already shielded in bubbles.\n",
    ),
    (
        "shield of lightning",
        "A shield of lightning crackles into existence around you.",
        "A shield of lightning crackles into existence around $n.",
        "You are already shielded in lightning.\n",
    ),
    (
        "shield of frost",
        "The temperature around you drops suddenly, forming a shield of frost about you.",
        "The temperature around $n drops suddenly, forming a shield of frost about $m.",
        "You are already shielded in frost.\n",
    ),
    (
        "shield of wind",
        "Strong winds coalesce about you in a shield of wind.",
        "Strong winds coalesce about $n in a shield of wind.",
        "You are already shielded in wind.\n",
    ),
    (
        "shield of dust",
        "The dust picks up from the earth, forming a shield of dust around you.",
        "The dust picks up from the earth, forming a shield of dust around $n.",
        "You are already shielded in dust.\n",
    ),
)


@phylactery(2977)
def invoke_prog_violet_garnet(ch: Living, obj: Items, argument: str) -> None:
    """KBK iprog.c 2402-2530: the elements shield the lich's group. KBK walks
    from the room's first person along the list of all characters
    (gch->next), as fight.c's check_assist does."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    _raise(ch, obj)
    for number in fight._char_list_from_room_head(cast("Room", ch.in_room)):  # noqa: SLF001 KBK's same walk
        gch = instance.characters.get(number)
        if gch is None or not (ch.is_same_group(gch) or gch is ch):
            continue
        gch.send("The elements gather about you, protecting you from harm.\n")
        for sn, to_char, to_room, already in SHIELDS:
            if gch.is_affected(sn):
                gch.send(already)
                continue
            act(to_char, gch, None, None, merc.TO_CHAR)
            act(to_room, gch, None, None, merc.TO_ROOM)
            gch.affect_add(
                handler.init_affect(
                    sn,
                    gch.level,
                    gch.level // 3,
                    location=state.APPLY_DAM_MOD,
                    modifier=-3,
                    aftype=state.AFT_POWER,
                )
            )


def _guard(ch: Living, sn: str, already: str) -> bool:
    """KBK's early return: the lich has it already, and the phylactery is
    not spent."""
    if ch.is_affected(sn):
        ch.send(already)
        return True
    return False


@phylactery(2978)
def invoke_prog_spherical_malachite(ch: Living, obj: Items, argument: str) -> bool | None:
    """KBK iprog.c 2532-2565."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    _raise(ch, obj)
    if _guard(ch, "anti-magic shell", "You are already armored in an anti-magic shell.\n"):
        return False
    ch.send("You feel immune to the effects of magic.\n")
    ch.affect_add(
        handler.init_affect(
            "anti-magic shell",
            ch.level,
            ch.level // 2,
            bitvector=api.ImmFlag.MAGIC,
            where=merc.TO_IMMUNE,
            aftype=state.AFT_POWER,
        )
    )
    return None


@phylactery(2979)
def invoke_prog_sunstone(ch: Living, obj: Items, argument: str) -> bool | None:
    """KBK iprog.c 2567-2602."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    _raise(ch, obj)
    if _guard(ch, "dark essence", "You already resist the effects of the light.\n"):
        return False
    ch.send("You build a natural resistance to all that is holy.\n")
    for bit in (api.ImmFlag.HOLY, api.ImmFlag.LIGHT):
        ch.affect_add(
            handler.init_affect(
                "dark essence",
                ch.level,
                ch.level // 2,
                bitvector=bit,
                where=merc.TO_RESIST,
                aftype=state.AFT_POWER,
            )
        )
    return None


def _resist(vnum: int, bit: api.ImmFlag, sn: str, already: str, told: str, duration: Callable[[int], int]) -> None:
    """A phylactery that gives one resistance (KBK iprog.c 2604-2707,
    2816-2884)."""

    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")

    def resist(ch: Living, obj: Items, argument: str) -> bool | None:
        _raise(ch, obj)
        if bit == api.ImmFlag.MAGIC:  # the malachite disc asks for the shell, not the flag
            if _guard(ch, "anti-magic shell", already):
                return False
        elif ch.res_flags & bit:
            ch.send(already)
            return False
        ch.send(told)
        ch.affect_add(
            handler.init_affect(
                sn,
                ch.level,
                duration(ch.level),
                bitvector=bit,
                where=merc.TO_RESIST,
                aftype=state.AFT_POWER,
            )
        )
        return None

    resist.__name__ = "invoke_prog_%d" % vnum
    phylactery(vnum)(resist)


_resist(
    2980,
    api.ImmFlag.COLD,
    "resist cold",
    "You already resist cold.\n",
    "The chill of the grave flows through you, protecting you from cold.\n",
    lambda level: level // 2,
)
_resist(
    2981,
    api.ImmFlag.LIGHTNING,
    "resist lightning",
    "You are already resistant to lightning.\n",
    "Your bones and rotting flesh develop a resistance to lightning.\n",
    lambda level: level // 2,
)
_resist(
    2982,
    api.ImmFlag.FIRE,
    "resist heat",
    "You are already resistant to fire and heat.\n",
    "You build a natural resistance to fire and heat.\n",
    lambda level: level // 2,
)
_resist(
    2985,
    api.ImmFlag.MAGIC,
    "anti-magic shell",
    "You are already armored in an anti-magic shell.\n",
    "You feel resistant to the effects of magic.\n",
    lambda level: int(level / 1.5),
)
_resist(
    2986,
    api.ImmFlag.MENTAL,
    "resist mental",
    "You are already resistant to mental attacks.\n",
    "You build a natural resistance to mental attacks.\n",
    lambda level: level // 2,
)


@phylactery(2983)
def invoke_prog_star_diopside(ch: Living, obj: Items, argument: str) -> None:
    """KBK iprog.c 2709-2775."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    _raise(ch, obj)
    holy = bool(ch.res_flags & api.ImmFlag.HOLY)
    negative = bool(ch.res_flags & api.ImmFlag.NEGATIVE)
    if holy:
        ch.send("You are already resistant to holy energy.\n")
    if negative:
        ch.send("You are already resistant to negative energy.\n")
    if holy and not negative:
        ch.send("You build a natural resistance to negative energy.\n")
    if not holy and negative:
        ch.send("You build a natural resistance to positive energy.\n")
    if not holy and not negative:
        ch.send("You build a natural resistance to positive and negative energy.\n")
    for has, sn, bit in (
        (holy, "resist positive", api.ImmFlag.HOLY),
        (negative, "resist negative", api.ImmFlag.NEGATIVE),
    ):
        if not has:
            ch.affect_add(
                handler.init_affect(
                    sn,
                    ch.level,
                    ch.level // 2,
                    bitvector=bit,
                    where=merc.TO_RESIST,
                    aftype=state.AFT_POWER,
                )
            )


@phylactery(2984)
def invoke_prog_rounded_jade(ch: Living, obj: Items, argument: str) -> bool | None:
    """KBK iprog.c 2777-2814."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    if ch.fighting is None:
        ch.send(FIGHTING)
        return False
    _raise(ch, obj)
    if not ch.is_affected("wraithform"):
        act(
            "You become briefly insubstantial as you pull yourself into the Prime Negative Plane.",
            ch,
            None,
            None,
            merc.TO_CHAR,
        )
        act(
            "$n becomes briefly insubstantial as $e pulls $mself into the Prime Negative Plane.",
            ch,
            None,
            None,
            merc.TO_ROOM,
        )
        ch.affect_add(handler.init_affect("wraithform", ch.level, ch.level // 2, aftype=state.AFT_POWER))
    else:
        ch.send("You are already in the Prime Negative Plane.\n")
    return None


@phylactery(2987)
def invoke_prog_granite(ch: Living, obj: Items, argument: str) -> bool | None:
    """KBK iprog.c 2886-2919."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    _raise(ch, obj)
    if _guard(ch, "body of stone", "Your body is already stone.\n"):
        return False
    ch.send("Your bones and rotting flesh harden into pure stone.\n")
    act("$n's bones and rotting flesh harden into pure stone.", ch, None, None, merc.TO_ROOM)
    ch.affect_add(handler.init_affect("body of stone", ch.level, ch.level, aftype=state.AFT_POWER))
    return None


@phylactery(2988)
def invoke_prog_amethyst(ch: Living, obj: Items, argument: str) -> None:
    """KBK iprog.c 2921-2947."""
    _raise(ch, obj)
    ch.send("You feel the energy of the grave coursing through your bones, revitalizing you.\n")
    act("The energy of the grave courses through $n's bones, revitalizing $m.", ch, None, None, merc.TO_ROOM)
    ch.hit += game_utils.number_range(850, 925)
    ch.hit = min(ch.hit, ch.max_hit)


@phylactery(2989)
def invoke_prog_milky_quartz(ch: Living, obj: Items, argument: str) -> bool | None:
    """KBK iprog.c 2949-2982."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    _raise(ch, obj)
    if _guard(ch, "sneak", "You are already sneaking.\n"):
        return False
    act("$p glows in your hand and you find yourself moving silently.", ch, obj, None, merc.TO_CHAR)
    act("$n's $p glows in $s hand.", ch, obj, None, merc.TO_ROOM)
    ch.affect_add(
        handler.init_affect("sneak", ch.level, ch.level * 3, bitvector=api.AffectFlag.SNEAK, aftype=state.AFT_POWER)
    )
    return None


@phylactery(2990)
def invoke_prog_tauroidal_beryl(ch: Living, obj: Items, argument: str) -> bool | None:
    """KBK iprog.c 2984-3022."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    _raise(ch, obj)
    if _guard(ch, "giant strength", "You already have the strength of a giant.\n"):
        return False
    ch.send("Your body is infused with the strength of the dead.\n")
    act("$n is infused with the strength of the dead.", ch, None, None, merc.TO_ROOM)
    for location, modifier in ((state.APPLY_ENHANCED_MOD, 4), (merc.APPLY_STR, 5)):
        ch.affect_add(
            handler.init_affect(
                "giant strength",
                ch.level,
                ch.level * 2,
                location=location,
                modifier=modifier,
                aftype=state.AFT_POWER,
            )
        )
    return None


@phylactery(2991)
def invoke_prog_something_oily(ch: Living, obj: Items, argument: str) -> None:
    """KBK iprog.c 3024-3055: a black mist takes the lich somewhere else."""
    world = api.pack_module("kbk/lib/sys_world.py")
    state = api.pack_module("kbk/lib/state.py")
    _raise(ch, obj)
    ch.send("Your dark magic surrounds you, blocking out all light.\n")
    act("A swirling black mist consumes $n and when it fades, $e is gone!", ch, None, None, merc.TO_ROOM)
    ch.send("As it fades, you find yourself somewhere else!\n")
    state.move(ch, world.random_room(ch))
    ch.do_look("auto")
    act(
        "A swirling black mist blasts into the room and disappears, leaving $n in its wake.",
        ch,
        None,
        None,
        merc.TO_ROOM,
    )


def _sight(vnum: int, sn: str, already: str, told: str, bit: int) -> None:
    """A phylactery that gives a sight (KBK iprog.c 3057-3159)."""

    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")

    def sight(ch: Living, obj: Items, argument: str) -> bool | None:
        _raise(ch, obj)
        if _guard(ch, sn, already):
            return False
        ch.send(told)
        ch.affect_add(handler.init_affect(sn, ch.level, ch.level, bitvector=bit, aftype=state.AFT_POWER))
        return None

    sight.__name__ = "invoke_prog_%d" % vnum
    phylactery(vnum)(sight)


_sight(
    2992,
    "detect hidden",
    "You can already see that which is hidden.\n",
    "You become able to detect those who hide in shadows through your dark magic.\n",
    api.AffectFlag.DETECT_HIDDEN,
)
_sight(
    2993,
    "acute vision",
    "You can already see that which is hidden in nature.\n",
    "You become able to detect those who hide in nature through your dark magic.\n",
    0,
)
_sight(
    2994,
    "detect good",
    "You can already see the hearts of good.\n",
    "You become able to detect the lighthearted through your dark magic.\n",
    api.AffectFlag.DETECT_GOOD,
)

ZOMBIE, L_GOLEM, G_GOLEM = 2901, 2911, 2915  # KBK merc.h MOB_VNUM_*


def _servants(ch: Living, kinds: Callable[[Npc], bool]) -> list[Npc]:
    """ch's charmed mobs of those kinds, in KBK's char_list order (newest first)."""
    found = []
    for number in reversed(list(instance.characters)):
        pet = instance.characters[number]
        if (
            pet.is_npc()
            and pet.is_affected(api.AffectFlag.CHARM)
            and kinds(cast("Npc", pet))
            and pet.master == ch.instance_id
        ):
            found.append(cast("Npc", pet))
    return found


@phylactery(2995)
def invoke_prog_cats_eye_agate(ch: Living, obj: Items, argument: str) -> None:
    """KBK iprog.c 3161-3210: the lich's zombies become ghouls."""
    _raise(ch, obj)
    for pet in _servants(ch, lambda pet: bool(pet.act & api.ActFlag.UNDEAD) and pet.vnum == ZOMBIE):
        act(
            "%s kneels before $n as $s phylactery infuses it with power!" % pet.short_descr,
            ch,
            None,
            None,
            merc.TO_ROOM,
        )
        act(
            "%s kneels before you as your phylactery infuses it with incredible power!" % pet.short_descr,
            ch,
            None,
            None,
            merc.TO_CHAR,
        )
        act("%s's body collapses into dust." % pet.short_descr, ch, None, None, merc.TO_ROOM)
        act("%s's body collapses into dust." % pet.short_descr, ch, None, None, merc.TO_CHAR)
        act("Moments later, a menacing ghoul appears in a dark mist to take its place!", ch, None, None, merc.TO_ROOM)
        act("Moments later, a menacing ghoul appears in a dark mist to take its place!", ch, None, None, merc.TO_CHAR)
        pet.level += 5
        pet.max_hit *= 3
        pet.damroll = int(pet.damroll * 1.5)
        pet.hitroll *= 3
        pet.name = "ghoul"
        pet.hit = pet.max_hit
        pet.short_descr = "a horrifying, decaying ghoul"
        pet.long_descr = "A menacing ghoul stands here with a grin on its rotting face.\n"
        pet.description = (
            "This once-living being is no ordinary zombie; power echoes\n from within it, a dark power that threatens"
            " to consume\n the entire room.\n"
        )


@phylactery(2996)
def invoke_prog_faceted_jasper(ch: Living, obj: Items, argument: str) -> bool | None:
    """KBK iprog.c 3212-3250: the lich's undead and golems come to it."""
    state = api.pack_module("kbk/lib/state.py")
    _raise(ch, obj)
    found = False
    for pet in _servants(ch, lambda pet: bool(pet.act & api.ActFlag.UNDEAD) or pet.vnum in (L_GOLEM, G_GOLEM)):
        fight.stop_fighting(pet, True)
        act("$n disappears suddenly.", pet, None, None, merc.TO_ROOM)
        state.move(pet, cast("Room", ch.in_room))
        act("$n arrives suddenly, kneeling before $N.", pet, None, ch, merc.TO_ROOM)
        found = True
    if not found:
        ch.send("Your summonings went unanswered.\n")
        return False
    return None


# KBK merc.h MOB_VNUM_*: the servants the rainbow moonstone banishes.
SERVITORS = frozenset(
    (2902, 2903, 2904, 2905, 2901, 2950, 2912, 2915, 2911, 2907, 2908, 2909, 2906, 113, 2917, 2918, 2919)
)


@phylactery(2997)
def invoke_prog_rainbow_moonstone(ch: Living, obj: Items, argument: str) -> bool | None:
    """KBK iprog.c 3252-3339: it banishes a servitor."""
    if not argument:
        ch.send("Invoke it upon who?\n")
        return False
    victim = ch.get_char_room(argument)
    if victim is None:
        ch.send("They aren't here.\n")
        return False
    if not victim.is_npc() or victim.master is None:
        ch.send("This phylactery can only be invoked on servitors.\n")
        return False
    kill = cast("Npc", victim).vnum in SERVITORS
    _raise(ch, obj)
    act("You call upon your dark magic to banish %s!" % victim.short_descr, ch, None, None, merc.TO_CHAR)
    act("$n calls upon $s dark magic to banish %s!" % victim.short_descr, ch, None, None, merc.TO_ROOM)
    if kill:
        text = "With a blinding flash, %s is blown away into particles!" % victim.short_descr
        act(text, ch, None, None, merc.TO_CHAR)
        act(text, ch, None, None, merc.TO_ROOM)
        api.pack_module("kbk/lib/fight.py").raw_kill(ch, victim, cry=False)
    else:
        act("%s is unaffected by your dark magic." % victim.short_descr, ch, None, None, merc.TO_CHAR)
        act("%s is unaffected by $n's dark magic." % victim.short_descr, ch, None, None, merc.TO_ROOM)
    return None


@phylactery(2998)
def invoke_prog_black_diamond(ch: Living, obj: Items, argument: str) -> None:
    """KBK iprog.c 3341-3400: pain goes through the soul; each invoke more."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    _raise(ch, obj)
    level = 0
    for af in ch.affected:
        if af.type == "soul channel":
            level = af.level  # KBK keeps the last one it meets
    if level == 0:
        ch.send("You channel your physical pain through your blackened soul, where it is lost eternally.\n")
    else:
        ch.send("You channel an even greater amount of your physical pain through your blackened soul.\n")
        ch.affect_strip("soul channel")
    dam_redux = previous = 20
    for _step in range(level):
        dam_redux = int(dam_redux + previous * 0.8)
        previous = int(previous * 0.8)
    ch.affect_add(
        handler.init_affect(
            "soul channel",
            level + 1,
            -1,
            location=state.APPLY_DAM_MOD,
            modifier=-1 * dam_redux,
            aftype=state.AFT_POWER,
            msg="reduces damage taken by %d%%" % dam_redux,
        )
    )


# --- the animated armor and weapon -------------------------------------------------------------------


@api.on_fight(mob=2917)
def fight_prog_animate_armor(ctx: Ctx) -> None:
    """KBK mprog.c 526-571: it rescues its master."""
    state = api.pack_module("kbk/lib/state.py")
    ch = cast("Npc", ctx.mob)
    master = state.by_id(ch.master)
    if master is None:
        return
    if master.in_room is not ch.in_room:
        return
    if game_utils.number_percent() < 50 and not ch.is_affected(api.AffectFlag.BLIND):
        for rch in state.people(cast("Room", ch.in_room)):
            if rch.fighting is not None and rch.fighting is master:
                rescue = game_utils.number_range(0, 4)
                ch.do_say(
                    (
                        "You will not harm the master!",
                        "Infidel! The master will crush you!",
                        "I will never let the master fall!",
                        "Begone!",
                        "Fool, your quarrel is with me!",
                    )[rescue]
                )
                _kbk().command(ch, "rescue", master.name)
                return


def _wound(ch: Npc, victim: Living, name: str, level: int, duration: int = 4) -> None:
    """KBK's bleeding: a critical strike that its master owns."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    owner = state.by_id(ch.master)
    victim.affect_add(
        handler.init_affect(
            "critical strike",
            level,
            duration,
            name=name,
            owner=owner.true_name if owner is not None else "",
            msg="bleeding uncontrollably",
        )
    )


def _crush(victim: Living, modifier: int) -> None:
    handler = api.pack_module("kbk/lib/sys_handler.py")
    for location in (merc.APPLY_STR, merc.APPLY_DEX):
        victim.affect_add(
            handler.init_affect("boneshatter", duration=6, location=location, modifier=modifier, name="boneshatter")
        )


def _three(ch: Npc, victim: Living, to_vict: str, to_notvict: str, to_char: str | None = None) -> None:
    """KBK's three acts: to the victim, to the others, to the mob."""
    act(to_vict, ch, None, victim, merc.TO_VICT)
    act(to_notvict, ch, None, victim, merc.TO_NOTVICT)
    act(to_char or to_notvict, ch, None, victim, merc.TO_CHAR)


WEAPON_KINDS = ("sword", "axe", "spear", "mace", "polearm", "flail", "whip", "staff")


@api.on_fight(mob=2918)
def fight_prog_animate_weapon(ctx: Ctx) -> None:
    """KBK mprog.c 573-871: it strikes as the weapon it was."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, victim = cast("Npc", ctx.mob), cast("Living", ctx.victim)
    if ch.position != merc.POS_FIGHTING:
        return
    if game_utils.number_percent() < 75:
        return
    material = cast("str", getattr(ch, "material", ""))
    kind = WEAPON_KINDS[game_utils.number_range(0, 7)] if material.lower() == "exotic" else material.lower()
    dr = ch.damroll  # KBK's GET_DAMROLL (merc.h 3278)

    def hit(times: int, dam_type: int, noun: str) -> None:
        kbk_fight = api.pack_module("kbk/lib/fight.py")
        kbk_fight.named_blow(ch, victim, game_utils.dice(dr, times), dam_type, noun)

    spin = ("$n begins spinning wildly and soars into you!", "$n begins spinning wildly and soars into $N!")
    arcing = ("$n cleaves you with a wide arcing slash!", "$n cleaves $N with a wide arcing slash!")
    crunch = (
        "You hear the sound of your bones crunching as you are struck by $n's boneshattering blow!",
        "You hear the sound of bones crunching as $N is struck by $n's boneshattering blow!",
    )
    if kind == "sword":
        _three(ch, victim, *spin)
        hit(2, merc.DAM_SLASH, "whirling slash")
        if game_utils.number_percent() < 70 and not victim.is_affected("critical strike"):
            _three(
                ch,
                victim,
                "$n's whirling slash tears a large wound in you!",
                "$n's whirling slash tears a large wound in $N!",
            )
            _wound(ch, victim, "whirling slash", 4)
    elif kind in ("axe", "polearm"):
        _three(ch, victim, *arcing)
        hit(3 if kind == "axe" else 4, merc.DAM_SLASH, "arcing slash")
        if game_utils.number_percent() < (40 if kind == "axe" else 20) and not victim.is_affected("critical strike"):
            _three(
                ch,
                victim,
                "$n's arcing slash tears a large wound in you!",
                "$n's arcing slash tears a large wound in $N!",
            )
            _wound(ch, victim, "arcing slash", 5 if kind == "axe" else 6)
    elif kind in ("mace", "staff", "hands"):
        _three(ch, victim, *spin)
        hit(4 if kind == "staff" else 2, merc.DAM_BASH, "boneshattering blow")
        if game_utils.number_percent() < (30 if kind == "staff" else 70) and not victim.is_affected("boneshatter"):
            _three(ch, victim, *crunch)
            _crush(victim, -7 if kind == "staff" else -4)
    elif kind == "spear":
        _three(ch, victim, "$n dives into you and impales you!", "$n dives into $N and impales $M!")
        hit(4, merc.DAM_PIERCE, "impalement")
        if game_utils.number_percent() < 20 and not victim.is_affected("critical strike"):
            _three(
                ch,
                victim,
                "$n's impalement drives deep into you, spilling blood!",
                "$n's impalement drives deep into $N, spilling blood!",
            )
            _wound(ch, victim, "impalement", 6)
    elif kind == "flail":
        _three(ch, victim, "$n repeatedly smashes you mercilessly!", "$n repeatedly smashes $N mercilessly!")
        hit(1, merc.DAM_BASH, "smash")
        hit(2, merc.DAM_BASH, "smash")
        for chance, times in ((50, 3), (25, 4), (10, 5)):
            if game_utils.number_percent() < chance:
                hit(times, merc.DAM_BASH, "smash")
    elif kind == "whip":
        _three(ch, victim, "$n repeatedly lashes you mercilessly!", "$n repeatedly lashes $N mercilessly!")
        hit(1, merc.DAM_BASH, "lash")
        hit(1, merc.DAM_BASH, "lash")
        for chance, times in ((80, 1), (65, 1), (50, 2), (35, 3)):
            if game_utils.number_percent() < chance:
                hit(times, merc.DAM_BASH, "lash")
    elif kind == "dagger":
        _three(
            ch,
            victim,
            "$n darts through the air and plunges into you!",
            "$n darts through the air and plunges into $N!",
        )
        hit(1, merc.DAM_PIERCE, "plunge")
        kind_of = game_utils.number_range(1, 3)
        if kind_of == 1:
            if game_utils.number_percent() < 30 and not victim.is_affected("hobble"):
                _three(
                    ch,
                    victim,
                    "$n plunges into your leg, shredding your muscles!",
                    "$n plunges into $N's leg, shredding $S muscles!",
                )
                victim.affect_add(
                    handler.init_affect("hobble", duration=6, location=merc.APPLY_DEX, modifier=-10, name="hobble")
                )
        elif kind_of == 2:
            if game_utils.number_percent() < 30 and not victim.is_affected("critical strike"):
                _three(
                    ch,
                    victim,
                    "$n plunges into your chest, spraying blood!",
                    "$n plunges into $N's chest, spraying blood!",
                )
                _wound(ch, victim, "stab wound", 3, 5)
        else:
            _three(ch, victim, "$n twists inside you!", "$n twists inside $N!")
            hit(3, merc.DAM_PIERCE, "twist")
