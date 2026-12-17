"""The immortals' tattoos (KBK iprog.c), each of which does its thing only
while worn, and Graelik's throne."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, handler_magic, hooks, merc, state_checks
from rom24.flags import AffectFlag


def _kbk() -> ModuleType:
    """KBK's prog helpers (lib/progs_helpers.py), as loaded now."""
    return api.pack_module("kbk/lib/progs_helpers.py")


if TYPE_CHECKING:
    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.living import Living
    from rom24.prog_context import Ctx

GRAELIKS_THRONE = 27
ORMTHRAK, ZORNATH, KAT, DETLEF, TRACERAH, DAED = 41, 42, 52, 57, 59, 60

act = handler_game.act


def _who(ctx: Ctx) -> tuple[Living, Items]:
    """Who wears it, and the tattoo."""
    return cast("Living", ctx.actor), cast("Items", ctx.obj)


@api.on_invoke(DETLEF)
def invoke_prog_tattoo_detlef(ctx: Ctx) -> None:
    """KBK iprog.c 582-640."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = _who(ctx)
    if not _kbk().is_worn(obj):
        return
    if ch.is_affected("phat blunt"):
        ch.send("You cannot smoke phat blunt too much!\n")
        return
    act("$n's $p glows blue.", ch, obj, None, merc.TO_ROOM)
    act("Your $p glows blue.", ch, obj, None, merc.TO_CHAR)
    ch.hit += (ch.level * 2) * 8
    ch.hit = min(ch.hit, ch.max_hit)
    ch.send("You feel MUCH better.\n")
    act("$n looks much better.", ch, None, None, merc.TO_ROOM)
    for sn, text in (
        ("blindness", "$n is no longer blinded."),
        ("curse", "$n is no longer cursed."),
        ("faerie fire", "$n's pink outline fades."),
        ("slow", "$n is no longer moving so slowly."),
        ("weaken", "$n looks stronger."),
        ("poison", "$n looks less ill."),
        ("plague", "$n's sores vanish."),
        ("windwall", "$n's is no longer blinded by dust and dirt."),
    ):
        if handler.check_dispel(ch.level + 3, ch, sn):
            act(text, ch, None, None, merc.TO_ROOM)
    ch.send("Your pulse races fiercely as you burn with raging fury!\n")
    act("$n gets a furious look in $s eyes as $e burns with raging fury!", ch, None, None, merc.TO_ROOM)
    for location in (merc.APPLY_HITROLL, merc.APPLY_DAMROLL):
        ch.affect_add(
            handler.init_affect(
                "phat blunt",
                ch.level,
                ch.level // 4,
                location=location,
                modifier=ch.level // 3,
                aftype=state.AFT_SKILL,
            )
        )


@api.on_fight(obj=KAT)
def fight_prog_tattoo_kat(ctx: Ctx) -> None:
    """KBK iprog.c 967-1038."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = _who(ctx)
    victim = ch.fighting
    if not _kbk().is_worn(obj) or victim is None:
        return
    if game_utils.number_percent() > 94:
        _kbk().command(ch, "yell", "Maria!  Ayudame!")
        _kbk().command(ch, "zecho", "You feel a deep chill as %s calls to the dead." % ch.name)
        act("A pale banshee fades into existence and enters the body of $n.", ch, None, victim, merc.TO_NOTVICT)
        act("A pale banshee fades into existence and enters the body of $n.", ch, None, victim, merc.TO_VICT)
        act("A pale banshee fades into existence and enters your body.", ch, None, victim, merc.TO_CHAR)
        for _coil in range(3):
            kbk_fight.named_blow(ch, victim, game_utils.number_range(100, 150), merc.DAM_NEGATIVE, "death coil")
        act("$n's body seems more frail as the banshee leaves him.", ch, None, victim, merc.TO_NOTVICT)
        act("$n's body seems more frail as the banshee leaves him.", ch, None, victim, merc.TO_VICT)
        act("Your body feels more frail as the banshee leaves you.", ch, None, victim, merc.TO_CHAR)
        ch.hit -= 50
    if game_utils.number_percent() > 96:
        act("A wicked grin plays across $n's features as a knife appears in $s hand.", ch, None, None, merc.TO_ROOM)
        act("You feel a sinister force taking you over.", ch, None, None, merc.TO_CHAR)
        dam = game_utils.dice(game_utils.number_range(ch.level, 60), 6)
        kbk_fight.named_blow(ch, victim, dam, merc.DAM_PIERCE, "savage knifing")
        if not victim.is_affected("plague"):
            victim.affect_add(
                handler.init_affect(
                    "plague",
                    ch.level,
                    ch.level // 4,
                    location=merc.APPLY_STR,
                    modifier=-7,
                    bitvector=api.AffectFlag.PLAGUE,
                    owner=ch.true_name,
                )
            )
        if not victim.is_affected("poison"):
            victim.affect_add(
                handler.init_affect(
                    "poison",
                    ch.level,
                    ch.level // 4,
                    location=merc.APPLY_STR,
                    modifier=-5,
                    bitvector=api.AffectFlag.POISON,
                    owner=ch.true_name,
                )
            )
        if not victim.is_affected("haunting"):
            victim.affect_add(
                handler.init_affect(
                    "haunting",
                    ch.level,
                    ch.level // 4,
                    location=merc.APPLY_SAVES,
                    modifier=ch.level // 2,
                    bitvector=api.AffectFlag.CURSE,
                    owner=ch.true_name,
                )
            )
        victim.send("You lurch forward and feel very sick.\n")


@api.on_invoke(DAED)
def invoke_prog_tattoo_daed(ctx: Ctx) -> None:
    """KBK iprog.c 1590-1612."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = _who(ctx)
    if not _kbk().is_worn(obj):
        return
    if ch.is_affected(api.AffectFlag.HASTE):
        ch.send("Even Daedelex can't make you any faster!\n")
        return
    ch.affect_add(
        handler.init_affect(
            "haste",
            duration=5,
            location=merc.APPLY_DEX,
            modifier=15,
            bitvector=api.AffectFlag.HASTE,
            aftype=state.AFT_POWER,
        )
    )
    act(
        "Your blood races as $p glows briefly...hey, keep that in your pants!\nYour blood shouldn't be racing there...",
        ch,
        obj,
        None,
        merc.TO_CHAR,
    )
    act("$n's pants seem to move slightly as $p glows.", ch, obj, None, merc.TO_ROOM)


@api.on_fight(obj=DAED)
def fight_prog_tattoo_daed(ctx: Ctx) -> None:
    """KBK iprog.c 1614-1644."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = _who(ctx)
    if not _kbk().is_worn(obj):
        return
    victim = ch.fighting
    if victim is None:
        return
    if game_utils.number_percent() < 95:
        return
    if victim.is_affected(api.AffectFlag.BLIND):
        return
    _kbk().command(ch, "yell", "Daedelex!  Your bitch is in need!")
    act("A giant pant zipper appears and quickly opens, revealing a tall dark-elf.", ch, None, None, merc.TO_ALL)
    act("The drow quickly turns and drops his pants, revealing a bleached white ass!", ch, None, None, merc.TO_ALL)
    victim.send("You are blinded!\n")
    act("$N appears to be blinded.", ch, None, victim, merc.TO_CHAR)
    act("$N appears to be blinded.", ch, None, victim, merc.TO_NOTVICT)
    victim.affect_add(
        handler.init_affect(
            "blindness",
            duration=ch.level // 7,
            location=merc.APPLY_HITROLL,
            modifier=-10,
            bitvector=api.AffectFlag.BLIND,
            aftype=state.AFT_MALADY,
            owner=ch.true_name,
        )
    )


ORMTHRAK_WORDS = (
    "The wind howls, beckoning darkness...\nSoon, the flame of oblivion will consume this earth...\n"
    "Cultures, people, ideals,\nDecimated and wrought anew, their hearts,\nEternally blackened by the crimson flame...\n"
    "And at the center of the Inevitable, Lord Ormthrak.\nCome! Let his limitless power embrace your soul!"
)


@api.on_invoke(ORMTHRAK)
def invoke_prog_tattoo_ormthrak(ctx: Ctx) -> None:
    """KBK iprog.c 1715-1770. KBK's gsn_ormthrak is the skill "dark embrace"."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = _who(ctx)
    if ch.is_affected("dark embrace"):
        ch.send("You cannot call upon the power of your lord so soon.\n")
        return
    if not _kbk().is_worn(obj):
        ch.send("Nothing happens.\n")
        return
    if ch.fighting is not None:
        ch.send("You cannot invoke that during combat.\n")
        return
    if not ctx.arg:
        ch.send("Who do you wish to invoke upon?\n")
        return
    victim = ch.get_char_room(ctx.arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("You cannot invoke that upon yourself.\n")
        return
    if fight.is_safe(ch, victim):
        ch.send("You cannot strike them.\n")
        return
    act("You call the power of your lord, Ormthrak, upon $N!", ch, None, victim, merc.TO_CHAR)
    _kbk().command(ch, "whisper", ORMTHRAK_WORDS)
    act(
        "Shadowy arms fade into existence and grasp your body, restricting your movement!",
        ch,
        None,
        victim,
        merc.TO_VICT,
    )
    act(
        "Shadowy arms fade into existence and grasp $N's body, restricting his movement!",
        ch,
        None,
        victim,
        merc.TO_NOTVICT,
    )
    act(
        "Shadowy arms fade into existence and grasp $N's body, restricting his movement!",
        ch,
        None,
        victim,
        merc.TO_CHAR,
    )
    victim.affect_add(handler.init_affect("shadowstrike", ch.level, 5, aftype=state.AFT_POWER, name="dark embrace"))
    ch.affect_add(handler.init_affect("dark embrace", ch.level, 5, aftype=state.AFT_POWER))
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)


@api.on_fight(obj=ORMTHRAK)
def fight_prog_tattoo_ormthrak(ctx: Ctx) -> None:
    """KBK iprog.c 1772-1784."""
    ch, obj = _who(ctx)
    victim = ch.fighting
    if victim is not None and game_utils.number_percent() > 86 and _kbk().is_worn(obj):
        _kbk().command(ch, "whisper", "Feel your battered body falter under the fiery touch of Lord Ormthrak!")
        handler_magic.obj_cast_spell("unholy fire", ch.level + 6, ch, victim, obj)


def _channel(ch: Living, level: int, damroll: int) -> None:
    """Zornath's power, at its level: KBK's two affects of "omnipotent wrath"."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    for aftype, location, modifier in (
        (state.AFT_POWER, merc.APPLY_NONE, 0),
        (state.AFT_INVIS, merc.APPLY_DAMROLL, damroll),
    ):
        ch.affect_add(
            handler.init_affect(
                "omnipotent wrath",
                level,
                1,
                location=location,
                modifier=modifier,
                aftype=aftype,
                name="omnipotent wrath",
                msg="channeling Zornath's might",
            )
        )


@api.on_fight(obj=ZORNATH)
def fight_prog_tattoo_zornath(ctx: Ctx) -> None:
    """KBK iprog.c 1914-2038. KBK's gsn_zornath is the skill "omnipotent wrath"."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, obj = _who(ctx)
    victim = ch.fighting
    chance = game_utils.number_percent()
    if not _kbk().is_worn(obj) or victim is None:
        return
    if not ch.is_affected("omnipotent wrath"):
        act(
            "$n's body begins shimmering softly as Zornath's power channels through $m.",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        act(
            "$n's body begins shimmering softly as Zornath's power channels through $m.", ch, None, victim, merc.TO_VICT
        )
        act(
            "Your body begins shimmering softly as Zornath's power channels through it.", ch, None, victim, merc.TO_CHAR
        )
        _channel(ch, 1, 4)
        return
    counter = cast(
        "AFFECT_DATA", state_checks.affect_find(ch.affected, "omnipotent wrath")
    ).level  # AFFECT_DATA: is_affected above
    if counter >= 4:
        act("A bolt of energy explodes from within $n towards $N!", ch, None, victim, merc.TO_NOTVICT)
        act("A bolt of energy explodes from within $n towards you!", ch, None, victim, merc.TO_VICT)
        act("A bolt of energy explodes towards $N from within you!", ch, None, victim, merc.TO_CHAR)
        kbk_fight.named_blow(ch, victim, 60, merc.DAM_SLASH, "crackling bolt", 100 + counter * 15)
    if counter >= 7:
        act("Zornath's energy heals $n!", ch, None, victim, merc.TO_NOTVICT)
        act("Zornath's energy heals $n!", ch, None, victim, merc.TO_VICT)
        act("You feel healed by Zornath's energy!", ch, None, victim, merc.TO_CHAR)
        handler_magic.obj_cast_spell("rejuvenate", ch.level * 2, ch, ch, obj)
    if counter == 10:
        act("A mighty and fearsome force overtakes $n!", ch, None, victim, merc.TO_NOTVICT)
        act("A mighty and fearsome force overtakes $n!", ch, None, victim, merc.TO_VICT)
        act("A mighty and fearsome force overtakes you!", ch, None, victim, merc.TO_CHAR)
        act("$n is lifted into the air, arms towards the sky.", ch, None, victim, merc.TO_NOTVICT)
        act("$n is lifted into the air, arms towards the sky.", ch, None, victim, merc.TO_VICT)
        act("You are lifted into the air, your arms spread towards the sky.", ch, None, victim, merc.TO_CHAR)
        _kbk().command(ch, "yell", "Zornath! Grant me your divine assistance to crush he who would oppose you!")
        _kbk().command(
            ch,
            "zecho",
            "The sky darkens as countless lightning bolts of immense strength begin to plummet to the earth!",
        )
        act("Zornath's lightning bolts obliterate $N completely!", ch, None, victim, merc.TO_NOTVICT)
        act(
            "You feel an immense pain and a charge of electricity, and everything goes black.",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        act("Zornath's lightning bolts obliterate $N completely!", ch, None, victim, merc.TO_CHAR)
        if not victim.is_npc():
            api.pack_module("kbk/lib/fight.py").raw_kill(ch, victim)
        else:
            kbk_fight.named_blow(
                ch, victim, game_utils.number_range(100, 150), merc.DAM_SLASH, "wrath of Zornath", 1500
            )
        ch.affect_strip("omnipotent wrath")
        return
    if chance <= 100 - counter * 5:
        if 0 < counter <= 3:
            act("$n's body glows softly as Zornath's power channels through $m.", ch, None, victim, merc.TO_NOTVICT)
            act("$n's body glows softly as Zornath's power channels through $m.", ch, None, victim, merc.TO_VICT)
            act("Your body glows softly as Zornath's power channels through it.", ch, None, victim, merc.TO_CHAR)
        elif 3 < counter <= 5:
            act("$n's body pulses brightly as Zornath's power channels through $m!", ch, None, victim, merc.TO_NOTVICT)
            act("$n's body pulses brightly as Zornath's power channels through $m!", ch, None, victim, merc.TO_VICT)
            act("Your body pulses brightly as Zornath's power channels through it!", ch, None, victim, merc.TO_CHAR)
        elif 5 < counter <= 10:
            text = "$n's body is surrounded by a flaming aura as Zornath's power channels through $m!"
            act(text, ch, None, victim, merc.TO_NOTVICT)
            act(text, ch, None, victim, merc.TO_VICT)
            act(
                "Your body is surrounded by a flaming aura as Zornath's power channels through it!",
                ch,
                None,
                victim,
                merc.TO_CHAR,
            )
        ch.affect_strip("omnipotent wrath")
        _channel(ch, counter + 1, (counter + 1) * 4)
        return
    act("The energy stored within $n unleashes itself suddenly and rips through $N!", ch, None, victim, merc.TO_NOTVICT)
    act("The energy stored within $n unleashes itself suddenly and rips through you!", ch, None, victim, merc.TO_VICT)
    act("The energy stored within you unleashes itself suddenly and rips through $N!", ch, None, victim, merc.TO_CHAR)
    kbk_fight.named_blow(ch, victim, 100, merc.DAM_SLASH, "omnipotent wrath", counter * 40)
    ch.affect_strip("omnipotent wrath")


@api.on_fight(obj=TRACERAH)
def fight_prog_tattoo_tracerah(ctx: Ctx) -> None:
    """KBK iprog.c 4025-4060."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj = _who(ctx)
    victim = ch.fighting
    if not _kbk().is_worn(obj) or victim is None:
        return
    if game_utils.number_percent() > 96:
        if victim.is_affected("confuse"):
            return
        act(
            "Your heart races and you begin to panic as an intense feeling of delirium overcomes you!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        act("An expression of panic overcomes $N.", ch, None, victim, merc.TO_NOTVICT)
        act("An expression of panic overcomes $N.", ch, None, victim, merc.TO_CHAR)
        victim.affect_add(
            handler.init_affect(
                "confuse",
                ch.level,
                12,
                bitvector=_kbk().LOOKING_GLASS,
                aftype=state.AFT_MALADY,
                name="delirium",
            )
        )
        if not victim.is_affected("deafen"):
            handler_magic.obj_cast_spell("deafen", 60, ch, victim, obj)
    elif game_utils.number_percent() > 94:
        handler_magic.obj_cast_spell("chain lightning", 60, ch, victim, obj)


@api.on_sit(GRAELIKS_THRONE)
def graeliks_throne(ctx: Ctx) -> bool:
    """KBK act_move.c do_sit 1790-1803, 1823-1836 and 1861-1874: only Graelik
    sits on it. The touch of it kills any other."""
    ch, throne = _who(ctx)
    asleep = ch.position == merc.POS_SLEEPING
    if ctx.arg != "sit" or ch.position == merc.POS_SITTING:
        return False
    if asleep and (ch.is_affected(AffectFlag.SLEEP) or hooks.refusal(ch, "wake", ch)):
        return False
    ch.on = throne.instance_id
    wakes = "wakes and " if asleep else ""
    if game_utils.is_name("Graelik", ch.name) or game_utils.is_name("Graelik", ch.true_name):
        act("You sit on $p and rest.", ch, throne, None, merc.TO_CHAR)
        act("$n %ssits on $p and rests." % wakes, ch, throne, None, merc.TO_ROOM)
    else:
        act("The mere touch of $p burns you to a crisp.", ch, throne, None, merc.TO_CHAR)
        act(
            "$n %stries to sit on $p, but merely touching it burns them to a crisp." % wakes,
            ch,
            throne,
            None,
            merc.TO_ROOM,
        )
        api.pack_module("kbk/lib/fight.py").raw_kill(ch, ch)
    ch.position = merc.POS_SITTING
    return True
