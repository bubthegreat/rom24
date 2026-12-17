"""The Obsidian Palace (KBK iprog.c 1040-1605, mprog.c 456-524): the holy sword
Infinity, the keys that carry the party on, the arms of the Arch-Dukes, Elthian
the Wizard and the Obsidian Prince."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, handler_magic, instance, merc, state_checks


def _kbk() -> ModuleType:
    """KBK's prog helpers (lib/progs_helpers.py), as loaded now."""
    return api.pack_module("kbk/lib/progs_helpers.py")


if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.prog_context import Ctx

INFINITY = 28025
ANCESTORS = 110  # KBK limbo
act = handler_game.act


def _who(ctx: Ctx) -> tuple[Living, Items, Room]:
    """Who does it, the sword, and where. An object's prog has all three."""
    ch = cast("Living", ctx.actor)
    return ch, cast("Items", ctx.obj), cast("Room", ch.in_room)


@api.on_wear(INFINITY)
def wear(ctx: Ctx) -> None:
    """Wear prog of Infinity: the wearer and the room see the sword glow white."""
    ch, sword, _room = _who(ctx)
    handler_game.act(
        "$p glows blazing white as the memories of those who have fought evil for centuries surge through you!",
        ch,
        sword,
        None,
        merc.TO_CHAR,
    )
    handler_game.act("$p begins to glow blazing white!", ch, sword, None, merc.TO_ROOM)


@api.on_remove(INFINITY)
def remove(ctx: Ctx) -> None:
    """Remove prog of Infinity: strip the divine intervention affect from the one who took it off."""
    _who(ctx)[0].affect_strip("divine intervention")


@api.on_get(INFINITY)
def get(ctx: Ctx) -> None:
    """Get prog of Infinity: a good picker is left alone.
    Anyone else takes 1000 damage, and the sword goes back to the room.
    """
    ch, sword, room = _who(ctx)
    if ch.is_good():
        return
    handler_game.act("Sensing your impurity, a holy sword named 'Infinity' rejects you!", ch, None, None, merc.TO_CHAR)
    handler_game.act("Sensing $n's impurity, a holy sword named 'Infinity' rejects $m!", ch, None, None, merc.TO_ROOM)
    fight.damage(ch, ch, 1000, "zealotism", merc.DAM_OTHER, True)
    if sword.in_living is ch:  # it may have killed them, and lie in the corpse
        ch.get(sword)
        room.put(sword)


@api.on_sacrifice(INFINITY)
def sacrifice(ctx: Ctx) -> bool:
    """Sacrifice prog of Infinity: the sacrificer takes 1000 damage. Gives True."""
    ch, sword, _room = _who(ctx)
    ch.send("YOU DARE?!?!?!\n")
    handler_game.act(
        "$p glows blinding white and unleashes its heavenly wrath upon you!", ch, sword, None, merc.TO_CHAR
    )
    handler_game.act("$p glows blinding white and unleashes its heavenly wrath upon $n!", ch, sword, None, merc.TO_ROOM)
    fight.damage(ch, ch, 1000, "zealotism", merc.DAM_OTHER, True)
    return True


@api.on_death(obj=INFINITY)
def death(ctx: Ctx) -> bool:
    """Death prog of Infinity: a player who dies wielding it fights no more and wakes in the temple with a third
    of the hit points. The sword is destroyed. Gives False for a mob or when the sword is not worn.
    """
    state = api.pack_module("kbk/lib/state.py")
    ch, sword, room = _who(ctx)
    if not sword.equipped_to or ch.is_npc():
        return False
    for text, to in (
        (
            "As $n's lifeless body falls to the ground, $p begins to glow with a soft white light that gradually envelops him.",
            merc.TO_ROOM,
        ),
        ("As your body dies, $p begins to glow with a soft white light that gradually envelops you.", merc.TO_CHAR),
        ("$n vanishes in a blinding flash of light, leaving only the ashes of $p remaining!", merc.TO_ROOM),
        ("You feel yourself transported, as $p slips from your grasp.", merc.TO_CHAR),
    ):
        handler_game.act(text, ch, sword, None, to)
    fight.stop_fighting(ch, False)
    room.get(ch)
    state.room(merc.ROOM_VNUM_TEMPLE).put(ch)
    ch.hit = ch.max_hit // 3
    sword.extract()
    return True


@api.on_speech(obj=INFINITY)
def speech(ctx: Ctx) -> None:
    """Speech prog of Infinity: the wielder who says the ancestors phrase goes to the ancestral home, loses half
    the hit points and nine tenths of the mana, and waits 8 violence pulses.
    """
    state = api.pack_module("kbk/lib/state.py")
    ch, sword, room = _who(ctx)
    if not sword.equipped_to or ctx.arg.lower() != "take me to the home of my ancestors!":
        return
    handler_game.act(
        "$p glows blinding white, enveloping $n. When your eyes recover, $e is gone!", ch, sword, None, merc.TO_ROOM
    )
    handler_game.act(
        "You feel yourself transported to the ancestral home of those who forged Infinity.",
        ch,
        sword,
        None,
        merc.TO_CHAR,
    )
    room.get(ch)
    state.room(ANCESTORS).put(ch)
    handler_game.act(
        "Your journey causes you to contemplate on the lives of your ancestors for some time.",
        ch,
        None,
        None,
        merc.TO_CHAR,
    )
    handler_game.act("$n arrives in a blaze of light, $p burning brightly!", ch, sword, None, merc.TO_ROOM)
    ch.hit //= 2
    ch.mana //= 10
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 8)
    ch.do_look("auto")


@api.on_fight(obj=INFINITY)
def fight_prog_sword_infinity(ctx: Ctx) -> None:
    """KBK iprog.c 1418-1462. KBK's wrath and dispel magic answer by name."""
    magic = api.pack_module("kbk/lib/magic.py")
    ch, sword, _room_ = _who(ctx)
    victim = ch.fighting
    if not _kbk().is_worn(sword):
        return
    if ch.is_affected("hold person"):
        ch.send("A disdainful voice in your mind whispers 'Paralyse my wielder? I think not.'\n")
        ch.affect_strip("hold person")
        ch.send("The stiffness in your body wears off.\n")
    if game_utils.number_percent() < 5 and victim is not None and not victim.is_evil():
        ch.send("A voice in your mind whispers 'Wouldn't you rather be fighting evil? That is what I was made for.'\n")
        return
    if game_utils.number_percent() < 40 and victim is not None:
        infchance = game_utils.number_percent()
        if victim.is_evil() and infchance > 50:
            act(
                "The holy sword Infinity glows a blinding white as it bites into $N!", ch, None, victim, merc.TO_NOTVICT
            )
            act("The holy sword Infinity glows a blinding white as it bites into $N!", ch, None, victim, merc.TO_CHAR)
            act("The holy sword Infinity glows a blinding white as it bites into you!", ch, None, victim, merc.TO_VICT)
            magic.cast_spell("wrath", 58, ch, victim)
        if infchance < 10:
            act("The holy sword Infinity glows with a blinding light!", ch, None, victim, merc.TO_ALL)
            act("$n looks healthier as $s righteous wrath is strengthened!", ch, None, None, merc.TO_ROOM)
            ch.send("A warm feeling fills your body.\n")
            ch.hit = min(ch.hit + 125, ch.max_hit)
        if 20 < infchance < 40:
            text = "The holy sword Infinity blazes brightly as it lays $N open to righteous vengeance!"
            act(text, ch, None, victim, merc.TO_CHAR)
            act(text, ch, None, victim, merc.TO_NOTVICT)
            act(
                "The holy sword Infinity blazes brightly as it lays you open to righteous vengeance!",
                ch,
                None,
                victim,
                merc.TO_VICT,
            )
            magic.cast_spell("dispel magic", 53, ch, victim)


@api.on_pulse(obj=INFINITY)
def pulse_prog_sword_infinity(ctx: Ctx) -> None:
    """KBK iprog.c 1499-1506: its wielder's lag passes sooner."""
    ch, sword = ctx.actor, cast("Items", ctx.obj)
    if ch is None or ch.is_npc() or not _kbk().is_worn(sword):
        return
    if ch.wait > merc.PULSE_VIOLENCE and game_utils.number_percent() < 50:
        ch.wait = merc.PULSE_VIOLENCE


@api.on_entry(obj=INFINITY)
def entry_prog_sword_infinity(ctx: Ctx) -> None:
    """KBK iprog.c 1550-1569: it strikes at evil where its wielder arrives."""
    state = api.pack_module("kbk/lib/state.py")
    ch, sword, room = _who(ctx)
    if not _kbk().is_worn(sword):
        return
    for rch in state.people(room):
        if rch.is_evil() and game_utils.number_percent() > 60 and not fight.is_safe(ch, rch):
            act("As you see $N, $p calls out to you to strike a blow against evil!", ch, sword, rch, merc.TO_CHAR)
            act("As $n arrives, $p seems to strike out of its own accord against $N!", ch, sword, rch, merc.TO_NOTVICT)
            act("As $n arrives, $p seems to strike out of its own accord against you!", ch, sword, rch, merc.TO_VICT)
            fight.multi_hit(ch, rch, merc.TYPE_UNDEFINED)
            break


# --- the keys of the palace: each takes all who are there on ----------------------------

# The key's vnum, the room it works in, where it takes them, and what is said.
KEYS = (
    (
        28000,
        28009,
        28010,
        "As Be'lal falls to the ground, his corpse a lifeless husk, another platform appears, beckoning you onwards.",
    ),
    (
        28001,
        28010,
        28011,
        "As Ishmael falls to the ground, his corpse a lifeless husk, another platform appears, beckoning you onwards.",
    ),
    (
        28002,
        28011,
        28012,
        "As Agamemnon falls to the ground, his corpse a lifeless husk, another platform appears, beckoning you onwards.",
    ),
    (
        28003,
        28012,
        28013,
        "As Mephistopheles falls to the ground, his corpse a lifeless husk, another platform appears, beckoning you onwards.",
    ),
    (
        28004,
        28013,
        28014,
        "As Baalzebub falls to the ground, his corpse a lifeless husk, you travel upwards, escaping this hell.",
    ),
    (
        28006,
        28014,
        28015,
        "As Necruvian falls to the ground, his corpse a lifeless husk, you step through the shimmering portal, downwards to...",
    ),
)


def _key(here: int, there: int, text: str) -> api.prog_triggers.ProgFunc:
    def get_prog_palace_key(ctx: Ctx) -> None:
        """KBK iprog.c 1040-1158 get_prog_palace_key_one to _six."""
        state = api.pack_module("kbk/lib/state.py")
        ch, key = cast("Living", ctx.actor), cast("Items", ctx.obj)
        room = cast("Room", ch.in_room)
        if room.vnum == here:
            act(text, ch, None, None, merc.TO_ALL)
            for victim in state.people(room):
                victim.send("You scramble onto the platform, and are sped rapidly to...\n")
                act("$n scrambles onto the platform.", victim, None, None, merc.TO_ROOM)
                state.move(victim, state.room(there))
                victim.do_look("auto")
        key.extract()

    return get_prog_palace_key


for _vnum, _here, _there, _text in KEYS:
    api.on_get(_vnum)(_key(_here, _there, _text))


# --- the arms of the Arch-Dukes ----------------------------------------------------------


def _bearer(ctx: Ctx) -> tuple[Living, Items, Living | None]:
    """Who has it, the object, and whom they fight."""
    ch = cast("Living", ctx.actor)
    return ch, cast("Items", ctx.obj), ch.fighting


@api.on_fight(obj=28018)
def fight_prog_sword_baalzebub(ctx: Ctx) -> None:
    """KBK iprog.c 1160-1169."""
    magic = api.pack_module("kbk/lib/magic.py")
    ch, obj, victim = _bearer(ctx)
    if _kbk().is_worn(obj) and game_utils.number_percent() < 16 and victim is not None:
        text = "The unholy sword of Baalzebub pulses with dark energy as it siphons the life from $N!"
        act(text, ch, None, victim, merc.TO_NOTVICT)
        act(text, ch, None, victim, merc.TO_CHAR)
        act(
            "The unholy sword of Baalzebub pulses with dark energy as it siphons the life from you!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        magic.cast_spell("vampiric touch", 56, ch, victim)


@api.on_fight(obj=28010)
def fight_prog_sword_belal(ctx: Ctx) -> None:
    """KBK iprog.c 1171-1181."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, obj, victim = _bearer(ctx)
    if _kbk().is_worn(obj) and game_utils.number_percent() < 11 and victim is not None:
        act("$n plunges $p deep into your side!", ch, obj, victim, merc.TO_VICT)
        act("$n plunges $p deep into $N's side!", ch, obj, victim, merc.TO_NOTVICT)
        act("You plunge $p deep into $N's side!", ch, obj, victim, merc.TO_CHAR)
        kbk_fight.named_blow(ch, victim, game_utils.number_range(80, 140), merc.DAM_PIERCE, "jab")


@api.on_fight(obj=28026)
def fight_prog_sword_prince(ctx: Ctx) -> None:
    """KBK iprog.c 1183-1193."""
    magic = api.pack_module("kbk/lib/magic.py")
    ch, obj, victim = _bearer(ctx)
    if _kbk().is_worn(obj) and game_utils.number_percent() < 9 and victim is not None:
        act("$p glows with a crimson light and engulfs $N in a blaze of hellfire!", ch, obj, victim, merc.TO_NOTVICT)
        act("$p glows with a crimson light and engulfs $N in a blaze of hellfire!", ch, obj, victim, merc.TO_CHAR)
        act("$p glows with a crimson light and engulfs you in a blaze of hellfire!", ch, obj, victim, merc.TO_VICT)
        magic.cast_spell("incinerate", 50, ch, victim)


# KBK's name of each weapon class, as the prince's blade takes its form.
PRINCE_FORMS = ("wrath", "blade", "talon", "spear", "mace", "battle-axe", "scourge", "barbed whip", "halberd", "staff")


@api.on_speech(obj=28026)
def speech_prog_sword_prince(ctx: Ctx) -> None:
    """KBK iprog.c 1285-1326: it takes the next form, worn or not."""
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    if "My vengeance is inexorable" not in ctx.arg and "my vengeance is inexorable" not in ctx.arg:
        return
    tval = _kbk().weapon_class(obj) + 1
    if tval > len(_kbk().WEAPON_CLASSES) - 1:
        tval = 0
    tname = PRINCE_FORMS[tval]
    form = "deadly weapon" if tval == 0 else tname
    act("$n's $p seems to twist and contort into a %s!" % form, ch, obj, None, merc.TO_ROOM)
    act("You feel a surge of power as your $p twists and contorts into a %s!" % form, ch, obj, None, merc.TO_CHAR)
    obj.short_descr = "the flaming %s of the Obsidian Prince" % tname
    obj.value[0] = _kbk().WEAPON_CLASSES[tval]


@api.on_fight(obj=28027)
def fight_prog_crown_prince(ctx: Ctx) -> None:
    """KBK iprog.c 1195-1238."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj, victim = _bearer(ctx)
    if not (_kbk().is_worn(obj) and game_utils.number_percent() < 80 and victim is not None):
        return
    infchance = game_utils.number_percent()
    if infchance > 90:
        text = "The obsidian gem in the center of the spiked crown of the Obsidian Prince begins to glow with an unholy black light!"
        act(text, ch, None, victim, merc.TO_ROOM)
        act(text, ch, None, victim, merc.TO_CHAR)
        if not victim.is_affected("hold person") and not handler_magic.saves_spell(ch.level, victim, merc.DAM_OTHER):
            victim.affect_add(handler.init_affect("hold person", level=ch.level))
            victim.send("Your muscles stop responding as the terror of the Abyss strikes you!\n")
            act(
                "$n suddenly stiffens up, $s face the only sign of the terrors $e faces.",
                victim,
                None,
                None,
                merc.TO_ROOM,
            )
    if 60 < infchance < 90:
        text = "The right-hand emerald in the spiked crown of the Obsidian Prince begins to glow with a sickly green light!"
        act(text, ch, None, victim, merc.TO_ROOM)
        act(text, ch, None, victim, merc.TO_CHAR)
        fight.damage(ch, victim, game_utils.number_range(75, 190), "acid blast", merc.DAM_ACID, True)
    if infchance < 15:
        text = "The left-hand ruby in the spiked crown of the Obsidian Prince begins to glow with a blood red light!"
        act(text, ch, None, victim, merc.TO_ROOM)
        act(text, ch, None, victim, merc.TO_CHAR)
        act("$n looks better as $s unholy strength fortifies $m.", ch, None, victim, merc.TO_ROOM)
        ch.send("A warm feeling fills your body.\n")
        ch.hit = min(ch.hit + 125, ch.max_hit)


@api.on_speech(obj=28027)
def speech_prog_crown_prince(ctx: Ctx) -> None:
    """KBK iprog.c 1240-1283: with the prince's blade in hand, a word stuns."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, obj, victim = _bearer(ctx)
    if not _kbk().is_worn(obj):
        return
    if not any(blade is not None and blade.vnum == 28026 for blade in (ch.slots.main_hand, ch.slots.off_hand)):
        return
    if victim is None:
        return
    if ctx.arg.lower() != "suffer!" or victim.is_affected("stun"):
        return
    act(
        "Your body stiffens up as something alien takes over, as you glare at $N with unholy might!",
        ch,
        None,
        victim,
        merc.TO_CHAR,
    )
    act("$n's glares at $N with unholy might!", ch, None, victim, merc.TO_NOTVICT)
    act("$n's glares at you with unholy might!", ch, None, victim, merc.TO_VICT)
    if game_utils.number_percent() > 75:
        act("$n seems to shudder for a moment.", victim, None, None, merc.TO_ROOM)
        act("You reel under $n's assault, but it passes.", ch, None, victim, merc.TO_VICT)
        state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        return
    act("Your wrath crushes $N into submission!", ch, None, victim, merc.TO_CHAR)
    act("$n's wrath crushes $N into submission!", ch, None, victim, merc.TO_NOTVICT)
    act("$n's wrath crushes you into submission!", ch, None, victim, merc.TO_VICT)
    fight.stop_fighting(victim, True)
    victim.position = merc.POS_SLEEPING
    victim.affect_add(
        handler.init_affect("stun", obj.level, 2, bitvector=api.AffectFlag.SLEEP, aftype=state.AFT_MALADY)
    )
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 3)


@api.on_fight(obj=28014)
def fight_prog_gloves_fortitude(ctx: Ctx) -> None:
    """KBK iprog.c 1328-1336."""
    ch, obj, _victim = _bearer(ctx)
    if _kbk().is_worn(obj) and game_utils.number_percent() > 90:
        act("$n's $p glows a faint violet.", ch, obj, None, merc.TO_ROOM)
        act("Your $p glows a faint violet, and you feel a surge of mental strength!", ch, obj, None, merc.TO_CHAR)
        ch.mana = game_utils.c_umin(lambda: ch.mana + game_utils.number_range(50, 80), ch.max_mana)


@api.on_fight(obj=28009)
def fight_prog_crystal_talon(ctx: Ctx) -> None:
    """KBK iprog.c 1338-1348."""
    ch, obj, victim = _bearer(ctx)
    if victim is None:
        return
    if _kbk().is_worn(obj) and game_utils.number_percent() > 92 and not victim.is_affected("deafen"):
        act("A brutally loud blast of sound rumbles from $p!", ch, obj, None, merc.TO_ALL)
        handler_magic.obj_cast_spell("deafen", 58, ch, victim, obj)


@api.on_fight(obj=28016)
def fight_prog_belt_fire_demon(ctx: Ctx) -> None:
    """KBK iprog.c 1350-1372: its hellfire sears the foe's side."""
    state = api.pack_module("kbk/lib/state.py")
    ch, obj, victim = _bearer(ctx)
    if not (_kbk().is_worn(obj) and game_utils.number_percent() < 6):
        return
    act("You hear mocking laughter as an inferno roars out of $p!", ch, obj, None, merc.TO_ALL)
    for vch in state.people(cast("Room", ch.in_room)):
        if vch.in_room is not ch.in_room:
            continue  # the hellfire killed it already
        if not vch.is_same_group(victim) and vch.fighting is not ch:
            continue
        dam = game_utils.number_range(150, 350)
        if handler_magic.saves_spell(obj.level - 4, vch, merc.DAM_FIRE):
            dam -= game_utils.number_range(80, 100)
        act("$N is seared by the blistering heat of $n's hellfire.", ch, None, vch, merc.TO_NOTVICT)
        act("You are seared by the blistering heat of $n's hellfire.", ch, None, vch, merc.TO_VICT)
        act("$N is seared by the blistering heat of your hellfire.", ch, None, vch, merc.TO_CHAR)
        fight.damage(ch, vch, dam, "nova", merc.DAM_FIRE, True)


@api.on_fight(obj=28013)
def fight_prog_bracer_diamond(ctx: Ctx) -> None:
    """KBK iprog.c 1374-1385."""
    ch, obj, victim = _bearer(ctx)
    if _kbk().is_worn(obj) and game_utils.number_percent() > 93:
        if cast("Room", ch.in_room).sector_type == merc.SECT_INSIDE:
            return
        if victim is not None:
            act("Sunlight strikes out from $p in a deadly torrent of light at $n!", victim, obj, None, merc.TO_ROOM)
            act("Sunlight strikes out from $p in a deadly torrent of light at you!", victim, obj, None, merc.TO_CHAR)
        handler_magic.obj_cast_spell("sunray", obj.level, ch, victim, obj)


@api.on_fight(obj=28028)
def fight_prog_devil_shield(ctx: Ctx) -> None:
    """KBK iprog.c 1387-1416: it may devour the foe, or the foe's weapon."""
    ch, obj, victim = _bearer(ctx)
    if not _kbk().is_worn(obj) or victim is None:
        return
    wield = victim.slots.main_hand
    if wield is None:
        return
    if game_utils.number_percent() < 95:
        return
    if game_utils.number_percent() > 94:
        act(
            "As your weapon nears $p, it shifts into a gaping maw, poised to devour you AND your weapon!",
            ch,
            obj,
            victim,
            merc.TO_VICT,
        )
        act("The mouth of $p shifts into a gaping maw and DEVOURS $n!", victim, obj, ch, merc.TO_ROOM)
        act(
            "The world goes permanently black as the shield closes its maw around you.",
            victim,
            None,
            None,
            merc.TO_CHAR,
        )
        api.pack_module("kbk/lib/fight.py").raw_kill(ch, victim)
        return
    if wield.extra_flags & api.ExtraFlag.NO_REMOVE and game_utils.number_percent() < 5 and wield.level < 54:
        return
    if wield.extra_flags & _kbk().NO_DISARM and game_utils.number_percent() < 5 and wield.level < 54:
        return
    if game_utils.number_percent() < 5 and wield.level < 54:
        act("$p shifts into a gaping maw and devours $T!", ch, obj, wield.short_descr, merc.TO_ALL)
        victim.get(wield)
        wield.extract()


# --- Elthian the Wizard, and the Obsidian Prince ------------------------------------------


@api.on_greet(28003)
def greet_prog_elthian(ctx: Ctx) -> None:
    """KBK mprog.c 456-465."""
    ch = cast("Living", ctx.actor)
    if ch.is_npc():
        return
    cast("Npc", ctx.mob).do_say(
        "Greetings, %s. The Obsidian Prince has summoned the Arch-Dukes of Hell to stop you. I can only send you"
        " on your path, should you so choose. Do you wish to proceed?" % ch.name
    )


@api.on_speech(28003)
def speech_prog_elthian(ctx: Ctx) -> None:
    """KBK mprog.c 467-488: the platform, which ends a short ghost
    (ch->ghost = 0)."""
    state = api.pack_module("kbk/lib/state.py")
    mob, ch = cast("Npc", ctx.mob), cast("Living", ctx.actor)
    if cast("Room", mob.in_room).vnum != 28008 or ("Yes" not in ctx.arg and "yes" not in ctx.arg) or ch.is_npc():
        return
    act("Elthian steps forward, muttering something under his breath about brave fools.", ch, None, None, merc.TO_ALL)
    act("Elthian the Wizard utters the words, 'xvhahatq'.", ch, None, None, merc.TO_ALL)
    act(
        "A shimmering white platform suddenly appears, speeding $n away to an unknown destination.",
        ch,
        None,
        None,
        merc.TO_ROOM,
    )
    act(
        "A shimmering white platform suddenly appears, and as you step on it, it speeds you away over the fire below you to..",
        ch,
        None,
        None,
        merc.TO_CHAR,
    )
    api.pack_module("kbk/lib/state.py").char(ch).ghost_timer = 0
    state.move(ch, state.room(28009))
    ch.do_look("auto")
    for bel in state.people(cast("Room", ch.in_room)):
        if not bel.is_npc() or cast("Npc", bel).vnum != 28004:
            continue
        act(
            "The Devil Be'lal throws his horned head back, laughing mockingly, his voice booming with infernal majesty.",
            ch,
            None,
            None,
            merc.TO_CHAR,
        )
        act("The Devil Be'lal says 'You're the best they've got to send against me?'", ch, None, None, merc.TO_CHAR)


@api.on_death(mob=28011)
def death_prog_obsidian_prince(ctx: Ctx) -> bool:
    """KBK mprog.c 490-524: he escapes, and leaves his arms to a player there."""
    state = api.pack_module("kbk/lib/state.py")
    mob = cast("Npc", ctx.mob)
    mob.do_say("I cannot be defeated! I will rise again!")
    room = cast("Room", mob.in_room)
    rec = next((person for person in state.people(room) if not person.is_npc()), None)
    if rec is None:
        return False
    act(
        "A cloud of crimson mist descends over the room, and when it disperses, $n is gone!",
        mob,
        None,
        None,
        merc.TO_ALL,
    )
    if mob.inventory:
        act("Upon the Throne of the Obsidian Prince $n finds $N's items of power!", rec, None, mob, merc.TO_ROOM)
        act("Upon the Throne of the Obsidian Prince you find $N's items of power!", rec, None, mob, merc.TO_CHAR)
        for number in mob.inventory[:]:
            obj = instance.items[number]
            mob.get(obj)
            rec.put(obj)
    mob.extract(True)
    act("Behind the Throne, you find a shimmering portal that seems the only way out.", rec, None, None, merc.TO_ALL)
    for looper in state.people(cast("Room", rec.in_room)):
        act(
            "You step through the shimmering portal to find yourself back on your home plane.",
            looper,
            None,
            None,
            merc.TO_CHAR,
        )
        act("$n passes through the shimmering portal.", looper, None, None, merc.TO_NOTVICT)
        state.move(looper, state.room(3005))
        looper.do_look("auto")
    return True
