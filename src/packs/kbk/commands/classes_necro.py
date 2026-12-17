"""KBK's necromancer commands of necro.c: the ritual of abominations (a
phylactery from a player's corpse) and lich (an immortal makes a player a
lich)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, instance, merc, object_creator

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

# KBK merc.h 1315-1347: the phylacteries.
BLACK_SAPPHIRE, FIRE_OPAL, BLACK_OPAL, SOAPSTONE, BLOODSTONE, BLACK_PEARL, DIAMOND = (
    2969,
    2970,
    2971,
    2972,
    2973,
    2974,
    2975,
)
PALE_JADE, VIOLET_GARNET, SPHERICAL_MALACHITE, SUNSTONE, ZIRCON, STRIPED_GLASS = 2976, 2977, 2978, 2979, 2980, 2981
BASALT, STAR_DIOPSIDE, ROUNDED_JADE, MALACHITE_DISC, PALE_AQUAMARINE, GRANITE = 2982, 2983, 2984, 2985, 2986, 2987
AMETHYST, MILKY_QUARTZ, TAUROIDAL_BERYL, SOMETHING_OILY, ANGLED_JASPER, JADE = 2988, 2989, 2990, 2991, 2992, 2993
CATS_EYE, CATS_EYE_AGATE, FACETED_JASPER, RAINBOW_MOONSTONE, BLACK_DIAMOND = 2994, 2995, 2996, 2997, 2998

# KBK necro.c 461-655: by the dead one's class, the least roll for each
# phylactery, highest first; below them all, a cat's eye.
PHYLACTERIES: dict[str, tuple[tuple[int, int], ...]] = {
    "necromancer": (
        (90, DIAMOND),
        (80, CATS_EYE_AGATE),
        (65, ROUNDED_JADE),
        (50, BLACK_SAPPHIRE),
        (25, FACETED_JASPER),
    ),
    "healer": ((90, BLACK_DIAMOND), (80, AMETHYST), (60, PALE_AQUAMARINE), (40, STAR_DIOPSIDE)),
    "elementalist": (
        (90, RAINBOW_MOONSTONE),
        (75, BASALT),
        (60, STRIPED_GLASS),
        (45, ZIRCON),
        (35, MALACHITE_DISC),
        (25, VIOLET_GARNET),
    ),
    "channeler": (
        (90, SPHERICAL_MALACHITE),
        (80, CATS_EYE_AGATE),
        (65, SOMETHING_OILY),
        (50, PALE_AQUAMARINE),
        (40, SOAPSTONE),
        (25, TAUROIDAL_BERYL),
    ),
    "ranger": ((90, FIRE_OPAL), (75, JADE), (60, BASALT), (45, STRIPED_GLASS), (30, ZIRCON)),
    "assassin": ((95, FIRE_OPAL), (85, MALACHITE_DISC), (65, ANGLED_JASPER), (45, MILKY_QUARTZ), (25, BLACK_OPAL)),
    "thief": ((90, CATS_EYE_AGATE), (80, ROUNDED_JADE), (60, ANGLED_JASPER), (40, MILKY_QUARTZ), (25, PALE_AQUAMARINE)),
    "warrior": ((90, FIRE_OPAL), (80, GRANITE), (60, ROUNDED_JADE), (40, BASALT), (25, ZIRCON)),
    "zealot": (
        (90, SPHERICAL_MALACHITE),
        (75, MALACHITE_DISC),
        (60, PALE_JADE),
        (45, BLOODSTONE),
        (35, BLACK_OPAL),
        (25, BLACK_SAPPHIRE),
    ),
    "anti-paladin": ((90, BLACK_PEARL), (70, PALE_JADE), (55, SUNSTONE), (35, STAR_DIOPSIDE), (25, FIRE_OPAL)),
    "paladin": (
        (90, BLACK_PEARL),
        (70, PALE_JADE),
        (55, SUNSTONE),
        (45, BASALT),
        (35, ZIRCON),
        (25, PALE_AQUAMARINE),
    ),
    "druid": (
        (90, GRANITE),
        (70, JADE),
        (60, TAUROIDAL_BERYL),
        (50, BASALT),
        (40, STRIPED_GLASS),
        (30, ZIRCON),
        (25, AMETHYST),
    ),
}


def phylactery_vnum(owner_class: str, roll: int) -> int:
    """KBK necro.c 461-655: the phylactery a corpse of that class gives."""
    return next((vnum for least, vnum in PHYLACTERIES.get(owner_class, ()) if roll >= least), CATS_EYE)


def do_ritual_of_abominations(ctx: api.CommandCtx) -> None:
    """KBK necro.c do_ritual_of_abominations 430-670: from a player's corpse,
    a phylactery that its class and a roll choose. As KBK, it asks for no
    skill: 300 mana does it, once in 80 hours."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/classes_helpers.py")
    ch, argument = ctx.ch, ctx.rest
    roll = game_utils.number_percent()
    if ch.mana < 300:
        ch.send("You don't have the 300 mana required to perform the Ritual of Abominations.\n")
        return
    if not argument:
        ch.send("Which corpse do you wish to perform it on?\n")
        return
    corpse = ch.get_item_here(argument)
    if corpse is None:
        ch.send("That corpse is not here.\n")
        return
    if corpse.vnum != helpers.OBJ_VNUM_CORPSE_PC or corpse.packs["kbk"].no_phylactery:
        ch.send("You cannot perform the Ritual of Abominations on that.\n")
        return
    if ch.is_affected("ritual of abominations"):
        ch.send("Your mind is still too weary from your previous Ritual.\n")
        return
    ch.mana -= 300
    corpse.packs["kbk"].no_phylactery = True
    handler_game.act(
        "You kneel over $p and begin reciting unholy and forbidden incantations.", ch, corpse, None, merc.TO_CHAR
    )
    handler_game.act(
        "Resting your bony hand on its already-rotting chest, you begin to drain its life energy.",
        ch,
        corpse,
        None,
        merc.TO_CHAR,
    )
    handler_game.act(
        "A phylactery formed from $p's own energy pulses into existence before you!", ch, corpse, None, merc.TO_CHAR
    )
    handler_game.act(
        "$n kneels over $p and begins reciting unholy and forbidden incantations.", ch, corpse, None, merc.TO_ROOM
    )
    handler_game.act(
        "Pulsing with energy, a phylactery appears before $n, surrounded in a hazy, dark aura.",
        ch,
        corpse,
        None,
        merc.TO_ROOM,
    )
    handler_game.act(
        "$p grows charred and black, devoid of anything beyond rotting flesh and bones.", ch, corpse, None, merc.TO_CHAR
    )
    handler_game.act(
        "$p grows charred and black, devoid of anything beyond rotting flesh and bones.", ch, corpse, None, merc.TO_ROOM
    )
    corpse.description = "A corpse is charred and blackened beyond recognition here."
    template = instance.item_templates[phylactery_vnum(corpse.packs["kbk"].owner_class, roll)]
    phylactery = object_creator.create_item(template, 0)
    ch.put(phylactery)
    handler_game.act(
        "A sickening aura surrounds you as you stand, your hand wrapped around $p.", ch, phylactery, None, merc.TO_CHAR
    )
    handler_game.act(
        "A sickening aura surrounds $n as $e stands, $s hand wrapped around $p.", ch, phylactery, None, merc.TO_ROOM
    )
    af = handler_game.AFFECT_DATA(where=merc.TO_AFFECTS, type="ritual of abominations", level=60, duration=80)
    kbk = state.affect(af)
    kbk.name = "ritual of abominatio"
    kbk.aftype = state.AFT_POWER
    kbk.affect_list_msg = "inability to perform the Ritual of Abominations"
    kbk.dispel_at_death = False
    ch.affect_add(af)


api.register("ritual", do_ritual_of_abominations, pos=merc.POS_STANDING, show=1)


def do_lich(ctx: api.CommandCtx) -> None:
    """KBK necro.c do_lich 357-428: an immortal of level 56 or more, or a
    cabal's leader, makes a player a lich: its race, the minion spells and
    the ritual, and the stats of the maker's race at their most. As KBK,
    the stats it then tells are the maker's. A mob's name finds no one here
    (KBK would read a mob's missing pcdata)."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_npc():
        return
    arg1 = ctx.word()
    if ch.level < 56 and state.char(ch).induct != api.pack_module("kbk/lib/cabals_helpers.py").CABAL_LEADER:
        ch.send("Huh?\n")
        return
    if not arg1:
        ch.send("Syntax: lich <char>\n")
        return
    victim = ch.get_char_world(arg1)
    if victim is None or victim.is_npc():
        ch.send("They aren't playing.\n")
        return
    if victim.race.name == "lich":
        ch.send("They are lich already.\n")
        return
    ch.send("%s is now a Lich.\n" % victim.name)
    victim.send("Your mortal body begins to decompose as you gain unholy power!\n")
    player = cast("Pc", victim)
    for name in api.pack_module("kbk/lib/sys_fight.py").LICH_SKILLS:
        player.learned[name] = 1
    player.race = "lich"
    maker = const.pc_race_table.get(ch.race.name)
    stats = (merc.STAT_STR, merc.STAT_INT, merc.STAT_WIS, merc.STAT_DEX, merc.STAT_CON)
    for stat in stats:
        if maker is not None:
            player.perm_stat[stat] = maker.max_stats[stat]
        player.mod_stat[stat] = 0
    victim.send(
        "Your stats are Str: %2d Int: %2d Wis: %2d Dex: %2d Con: %2d\n" % tuple(ch.perm_stat[stat] for stat in stats)
    )


# KBK interp.c 562 has lich's row commented out: POS_DEAD, ML, LOG_ALWAYS, show 1.
api.register("lich", do_lich, pos=merc.POS_DEAD, level=merc.MAX_LEVEL, log=merc.LOG_ALWAYS, show=1)
