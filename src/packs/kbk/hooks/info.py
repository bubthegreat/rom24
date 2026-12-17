"""KBK's `score` and `affects` (act_info.c 1984-2435). KBK's colours are left
out, as the area converter leaves them out.

They live here, in a folder that pack.json already loads, until the pack has a
folder of commands of its own."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, hooks, merc, state_checks, tables
from rom24.flags import CommFlag, ImmFlag, PlrFlag, text

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

LINE = "-" * 79 + "\n"
# KBK act_info.c do_score 2112-2142: armor, a hundredth of it in 75s, to words.
ARMOR_WORDS = (
    (-2, "Hopelessly vulnerable"),
    (-1, "Defenseless"),
    (0, "Barely protected"),
    (1, "Slightly armored"),
    (3, "Somewhat armored"),
    (6, "Armored"),
    (10, "Well-armored"),
    (15, "Very well-armored"),
    (21, "Heavily armored"),
    (28, "Superbly armored"),
    (36, "Supremely armored"),
    (45, "Almost invulnerable"),
)
AGE_WORDS = ((20, "young"), (120, "mature"), (220, "middle aged"), (300, "old"), (350, "very old"), (1000, "ancient"))


def armor_words(ac: int) -> str:
    """``GET_AC / AC_PER_ONE_PERCENT_DECREASE_DAMAGE`` (an int over -75.0, a
    double, back to an int) to KBK's words."""
    share = int(ac / -75.0)
    return next((words for most, words in ARMOR_WORDS if share <= most), "Divinely armored")


def save_words(save: int) -> str:
    """KBK act_info.c do_score 2215-2224."""
    for most, words in (
        (-30, "Highly protected"),
        (-20, "Well protected"),
        (-10, "Somewhat protected"),
        (-5, "Barely protected"),
    ):
        if save <= most:
            return words
    return "Unprotected"


def age_name(ch: Pc) -> str:
    """KBK update.c get_age_name: by the hours played."""
    hours = (ch.played + int(merc.current_time - ch.logon)) // 3600
    return next((words for most, words in AGE_WORDS if hours <= most), "worm-food")


@api.command("score", pos=merc.POS_DEAD, override=True)
def do_score(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_score 1984-2378."""
    state = api.pack_module("kbk/lib/state.py")
    if ctx.ch.is_npc():
        ctx.ch.send("Nope, not for NPC's. Try stat <mob>\n")
        return
    ch = cast("Pc", ctx.ch)
    held = state.char(ch)
    send = ch.send
    send("%s%s\n" % (state.original_name(ch), ch.title))
    send(LINE)
    align = "Good" if ch.alignment >= 350 else "Evil" if ch.alignment <= -350 else "Neutral"
    ethos = "Lawful" if held.ethos >= 350 else "Chaotic" if held.ethos <= -350 else "Neutral"
    sex = {merc.SEX_MALE: "male", merc.SEX_FEMALE: "female"}.get(ch.sex, "sexless")
    guild = ch.guild.name if ch.guild else ""
    towns = api.pack_module("kbk/lib/creation_helpers.py").HOMETOWNS
    town = towns[held.hometown].name if 0 <= held.hometown < len(towns) else ""
    send("Level    : %-13d Sex      : %-13s Race     : %-13s\n" % (ch.level, sex, ch.race.name))
    send("Ethos    : %-13s Align    : %-13s Class    : %-13s\n" % (ethos, align, guild))
    send("Practices: %-13d Trains   : %-13d Hometown : %s\n" % (ch.practice, ch.train, town))
    to_level = 0 if ch.level >= merc.LEVEL_HERO else hooks.exp_for_level(ch, ch.level + 1) - ch.exp
    send("Exp      : %-13d To Level : %-13d\n" % (ch.exp, to_level))
    played = ch.played + int(merc.current_time - ch.logon)
    send("Age      : %s, %d years old (%d hours)\n" % (age_name(ch), hooks.age_of(ch), played // 3600))
    send(
        "Hit Point: %-4d/%-10d Mana     : %-4d/%-10d Move     : %-4d/%-10d\n"
        % (ch.hit, ch.max_hit, ch.mana, ch.max_mana, ch.move, ch.max_move)
    )
    perm, stat = ch.perm_stat, ch.stat
    if ch.level >= 20:
        send(
            "Str      : %d(%d)       Int      : %d(%d)         Wis      : %d(%d)  \n"
            % (
                perm[merc.STAT_STR],
                stat(merc.STAT_STR),
                perm[merc.STAT_INT],
                stat(merc.STAT_INT),
                perm[merc.STAT_WIS],
                stat(merc.STAT_WIS),
            )
        )
        # KBK shows strength where its charisma would be.
        send(
            "Dex      : %d(%d)       Con      : %d(%d)         Chr      : %d(%d)  \n"
            % (
                perm[merc.STAT_DEX],
                stat(merc.STAT_DEX),
                perm[merc.STAT_CON],
                stat(merc.STAT_CON),
                perm[merc.STAT_STR],
                stat(merc.STAT_STR),
            )
        )
    else:
        send(
            "Str      : %d(?)        Int      : %d(?)          Wis      : %d(?)   \n"
            % (perm[merc.STAT_STR], perm[merc.STAT_INT], perm[merc.STAT_WIS])
        )
        send(
            "Dex      : %d(?)        Con      : %d(?)          Chr      : %d(?)   \n"
            % (perm[merc.STAT_DEX], perm[merc.STAT_CON], perm[merc.STAT_STR])
        )
    position = tables.position_table[ch.position].name
    if ch.level >= 30:
        send("Wimpy    : %4d hp      Position : %-13s\n" % (ch.wimpy, position))
    else:
        send("Wimpy    : %4d%%       Position : %-13s\n" % (ch.wimpy, position))
    if ch.level >= 15:
        send(
            "Hitroll  : %2d(%2d )     Damroll  : %2d(%2d )\n"
            % (ch.hitroll, state.hitroll(ch), ch.damroll, state.damroll(ch))
        )
    if ch.level >= 25:
        ac = [state_checks.GET_AC(ch, kind) for kind in (merc.AC_PIERCE, merc.AC_BASH, merc.AC_SLASH, merc.AC_EXOTIC)]
        send(
            "AC pierce : %-4d  %-20s  AC bash   : %-4d  %-20s\n"
            % (ac[0], armor_words(ac[0]), ac[1], armor_words(ac[1]))
        )
        send(
            "AC slash  : %-4d  %-20s  AC magic  : %-4d  %-20s\n"
            % (ac[2], armor_words(ac[2]), ac[3], armor_words(ac[3]))
        )
        save, words = ch.saving_throw, save_words(ch.saving_throw)
        send("vs Spell    : %-3d  %-20s  vs Paralysis: %-3d  %-20s\n" % (save, words, save, words))
        send("vs Breath   : %-3d  %-20s  vs Mental   : %-3d  %-20s\n" % (save, words, save, words))
    send(LINE)
    send("Summon     : You can only be summoned by players within PK range.\n")
    send("Corpseguard: You attempt to guard corpses from lower level looters.\n")
    send("Rescue     : You allow others to rescue you.\n")
    send("Give       : You allow things to be given to you.\n")
    send("Trust      : You trust your group and your cabal with questionable spells/supplications.\n")
    send("Follow     : You accept followers.\n")
    thirst, full = ch.condition[merc.COND_THIRST], ch.condition[merc.COND_FULL]
    send(
        "You are not thirsty.\n"
        if thirst > 20
        else "You are slightly thirsty.\n"
        if thirst > 10
        else "You are very thirsty.\n"
    )
    send(
        "You are not hungry.\n"
        if full > 20
        else "You are slightly hungry.\n"
        if full > 10
        else "You are very hungry.\n"
    )
    send(LINE)
    if ch.comm & CommFlag.SHOW_AFFECTS:
        do_affects(ctx)
    if state_checks.IS_IMMORTAL(ch):
        send(LINE)
        send("Holy Light: " + ("on" if ch.act & PlrFlag.HOLYLIGHT else "off"))
        if ch.invis_level:
            send("  Invisible: level %d" % ch.invis_level)
        if ch.incog_level:
            send("  Incognito: level %d" % ch.incog_level)
        send("\n")
    if ch.level >= 30:
        dam_mod = held.dam_mod
        more = dam_mod - 100 >= 0
        shown = abs(dam_mod - 100)
        capped = " [CAPPED]" if shown > 80 and not more else " "
        send("All damage received %s by %d%%.%s\n" % ("increased" if more else "decreased", min(shown, 80), capped))
        dealt = held.enhanced_dam_mod
        send("All damage dealt %s by %.0f%%.\n" % ("increased" if dealt - 100 >= 0 else "decreased", abs(dealt - 100)))
        send(
            "Number of attacks %s by %d.\n" % ("increased" if held.num_attacks >= 0 else "decreased", held.num_attacks)
        )
        send("Regenerating up to %d hit points at a constant rate.\n" % held.regen_rate)
    if guild == "paladin" and held.dedication == state.DED_TWOHAND:
        send("You have dedicated yourself to the Two-Handed Sword.\n")
    elif guild == "paladin" and held.dedication == state.DED_SHIELD:
        send("You have dedicated yourself to the Shield.\n")
    if not state_checks.IS_IMMORTAL(ch):
        for kind in held.warrior_specs:
            if 0 < kind <= 10:
                name = state.WEAPON_NAMES[kind]
                name = {
                    "whip": "whip/flail",
                    "flail": "whip/flail",
                    "staff": "staff/spear",
                    "spear": "staff/spear",
                }.get(name, name)
                send("You are specialized in %s.\n" % name)
    if held.pause != 0:
        send("Your adrenaline is gushing.\n")


@api.command("affects", pos=merc.POS_DEAD, override=True)
def do_affects(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_affects 2380-2464: by kind (spell, skill, power,
    malady, commune), with what each does; a hidden one (AFT_INVIS) is left
    out. Below level 20 only the names."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    first_hidden = bool(ch.affected) and state.affect(ch.affected[0]).aftype == state.AFT_INVIS
    if not ch.affected or (first_hidden and len(ch.affected) == 1):
        ch.send("You are not affected by anything.\n")
        return
    shown = [paf for paf in ch.affected if state.affect(paf).aftype != state.AFT_INVIS]
    ch.send("You are affected by:\n")
    last = None
    for paf in shown:
        held = state.affect(paf)
        if last is not None and paf.type == last.type:
            if ch.level < 20:
                continue
            ch.send(" " * 27)
        else:
            name = held.name or str(paf.type)
            kind = {
                state.AFT_SKILL: "Skill: %-20s",
                state.AFT_POWER: "Power: %-20s",
                state.AFT_MALADY: "Malady: %-19s",
                state.AFT_COMMUNE: "Commune: %-18s",
            }.get(held.aftype, "Spell: %-20s")
            ch.send(kind % name)
        if ch.level >= 20:
            if held.affect_list_msg and held.affect_list_msg != "(null)":
                ch.send(": %s " % held.affect_list_msg)
            elif paf.where in (merc.TO_IMMUNE, merc.TO_RESIST, merc.TO_VULN):
                grants = {
                    merc.TO_IMMUNE: "grants immunity to",
                    merc.TO_RESIST: "grants resistance to",
                }.get(paf.where, "induces a vulnerability to")
                ch.send(": %s %s attacks " % (grants, text(ImmFlag(paf.bitvector))))
            else:
                modifier = 0 if paf.type == "ward of diminution" else paf.modifier
                ch.send(": modifies %s by %d " % (state.APPLY_NAMES.get(paf.location, "(unknown)"), modifier))
            if paf.duration == -1:
                ch.send("permanently")
            elif paf.duration == 0:
                ch.send("for less than an hour")
            else:
                ch.send("for %d %s" % (paf.duration, "hour" if paf.duration == 1 else "hours"))
        ch.send(".\n")
        last = paf
