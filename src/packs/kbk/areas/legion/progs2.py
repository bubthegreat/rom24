"""The legion's gauntlets of striking (KBK iprog.c 653-694), its sceptre of
the dead and its libram of infinite conjuration (act_obj.c)."""

from __future__ import annotations

from types import ModuleType
from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, handler_magic, instance, merc
from rom24.flags import ActFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.prog_context import Ctx

GAUNTLETS, SCEPTRE, LIBRAM = 29711, 29750, 29806


def _fight() -> ModuleType:
    """KBK's damage (lib/fight.py), as loaded now."""
    return api.pack_module("kbk/lib/fight.py")


def _cabals() -> ModuleType:
    return api.pack_module("kbk/lib/cabals_helpers.py")


@api.on_fight(obj=GAUNTLETS)
def fight_prog_gauntlets_striking(ctx: Ctx) -> None:
    """KBK iprog.c 653-682. The number of blows is drawn first, worn or not."""
    ch, obj = cast("Living", ctx.actor), cast("Items", ctx.obj)
    numhits = game_utils.number_range(2, 6)
    victim = ch.fighting
    if victim is None or _cabals().of(ch) == "rager":
        return
    if game_utils.number_percent() < 5:
        ch.send("Your hands seem to take on a life of their own unleashing a series of deadly blows!\n")
        handler_game.act(
            "$n's hands seem to come to life, unleashing a series of deadly blows!", ch, obj, None, merc.TO_ROOM
        )
        fight = _fight()
        for _blow in range(numhits):
            if ch.in_room is not victim.in_room:
                break
            fight.damage_new(
                ch,
                victim,
                game_utils.number_range(40, 70),
                merc.TYPE_UNDEFINED,
                merc.DAM_BASH,
                True,
                fight.HIT_UNBLOCKABLE,
                fight.HIT_NOADD,
                fight.HIT_NOMULT,
                "brutal assault",
            )


@api.on_wear(GAUNTLETS)
def wear_prog_gauntlets_striking(ctx: Ctx) -> None:
    """KBK iprog.c 684-688."""
    ch = cast("Living", ctx.actor)
    handler_game.act("$n looks a lot meaner.", ch, None, None, merc.TO_ROOM)
    ch.send("You feel as if you can strike with far deadlier power than before!\n")


@api.on_remove(GAUNTLETS)
def remove_prog_gauntlets_striking(ctx: Ctx) -> None:
    """KBK iprog.c 690-694."""
    ch = cast("Living", ctx.actor)
    handler_game.act("$n doesn't look quite so mean anymore.", ch, None, None, merc.TO_ROOM)
    ch.send("Your hands don't feel quite so powerful anymore.\n")


@api.on_brandish(SCEPTRE)
def brandish_sceptre_dead(ctx: Ctx) -> bool:
    """KBK act_obj.c brandish_sceptre_dead 4017-4062: the undead mobs here
    stand still, and may be stunned."""
    ch = cast("Living", ctx.actor)
    handler = api.pack_module("kbk/lib/sys_handler.py")
    stun = "power word stun" if "power word stun" in const.skill_table else ""
    for victim_id in list(cast("Room", ch.in_room).people):  # Room: one who does this is in a room, as in KBK's C
        victim = instance.characters.get(victim_id)
        if victim is None or not victim.is_npc() or not victim.act & ActFlag.UNDEAD:
            continue
        chance = 65 + (ch.level - victim.level) * 3
        if game_utils.number_percent() > chance:
            handler_game.act(
                "$n's eyes flicker as the sceptre draws their attention, but then they return to normal.",
                victim,
                None,
                None,
                merc.TO_ROOM,
            )
            continue
        handler_game.act(
            "$n is transfixed by the power of the unholy sceptre of the dead and stops still.",
            victim,
            None,
            None,
            merc.TO_ROOM,
        )
        handler_game.act(
            "You are transfixed by the unholy power of the sceptre of dead.", victim, None, None, merc.TO_CHAR
        )
        fight.stop_fighting(victim, True)
        if ch.fighting is victim:
            fight.stop_fighting(ch, True)
        if not stun:
            continue
        if not victim.is_affected(stun) and not handler_magic.saves_spell(ch.level, victim, merc.DAM_OTHER):
            victim.affect_add(handler.init_affect(stun, ch.level, 6, location=merc.APPLY_DEX, modifier=-5))
    return True


# recite_libram_conjuration: number_range(0, 53) picks one; 0 and 53 fall to "detect invis".
_LIBRAM = (
    "detect invis",
    "armor",
    "shield",
    "bless",
    "protection good",
    "protection evil",
    "protective shield",
    "detect invis",
    "detect evil",
    "detect magic",
    "fireball",
    "iceball",
    "cone of cold",
    "power word kill",
    "curse",
    "blindness",
    "cure blind",
    "poison",
    "cure poison",
    "plague",
    "cure disease",
    "word of recall",
    "haste",
    "slow",
    "absorb",
    "chain lightning",
    "lightning bolt",
    "magic missile",
    "acid blast",
    "acid needles",
    "frostbolt",
    "grounding",
    "fly",
    "passdoor",
    "chill touch",
    "create spring",
    "pox",
    "charm",
    "energy drain",
    "teleport",
    "deathspell",
    "enchant weapon",
    "enchant armor",
    "invis",
    "mass invis",
    "timestop",
    "earthquake",
    "firestream",
    "sanctuary",
    "forget",
    "concatenate",
    "harm",
    "heal",
    "detect invis",
)


@api.on_recite(LIBRAM)
def recite_libram_conjuration(ctx: Ctx) -> bool:
    """KBK act_obj.c do_recite 2325-2342 and recite_libram_conjuration
    3790-4016: it casts if read right, then (19 times in 20) writes itself new
    spells."""
    state = api.pack_module("kbk/lib/state.py")
    ch, scroll = cast("Living", ctx.actor), cast("Items", ctx.obj)
    obj = ch.get_item_here(ctx.arg) if ctx.victim is None else None
    if game_utils.number_percent() >= 20 + game_utils.c_div(ch.get_skill("scrolls") * 4, 5):
        ch.send("You mispronounce a syllable.\n")
        state.improve(ch, "scrolls", False, 2)
    else:
        for slot in (1, 2, 3):
            handler_magic.obj_cast_spell(
                cast("str", scroll.value[slot]), cast("int", scroll.value[0]), ch, ctx.victim, obj
            )
        state.improve(ch, "scrolls", True, 5)
    if game_utils.number_percent() < 5:
        handler_game.act(
            "$n's libram of infinite conjuration glows brightly and vanishes!", ch, None, None, merc.TO_ROOM
        )
        handler_game.act(
            "Your libram of infinite conjuration glows brightly then vanishes!", ch, None, None, merc.TO_CHAR
        )
        scroll.extract()
        return True
    scroll.value[0] = game_utils.number_range(44, 56)
    scroll.value[1] = scroll.value[2] = scroll.value[3] = ""  # KBK's -1: no spell
    slot = 1
    while True:
        spell = handler_magic.skill_lookup(_LIBRAM[game_utils.number_range(0, 53)])  # a prefix will do ("invis")
        if spell is None or spell == "reserved":  # skill_lookup's sn <= 0
            continue
        scroll.value[slot] = spell
        if slot == 3 or game_utils.number_percent() < (75 if slot == 1 else 85):
            break
        slot += 1
    ch.send("Your libram of infinite conjuration glows softly and new words appear on the page.\n")
    return True
