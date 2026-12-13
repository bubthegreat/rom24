"""The immortals' commands of KBK's extra.c: pload, punload, crumble,
praclist, affrem, divine, ccb, finger and otrack.

KBK's player file is one text file (.plr); here a player is a folder
(handler_pc.pfile_dir: player.json, and a file for each object), and a
character who died for good lies in PLAYER_DIR/dead/<Name>. finger and
otrack read those."""

from __future__ import annotations

import glob
import json
import os
from typing import TYPE_CHECKING, Any, cast

from rom24 import (
    api,
    comm,
    const,
    game_utils,
    handler_game,
    handler_pc,
    hooks,
    instance,
    merc,
    nanny,
    pet_persist,
    player_files,
    sections,
    settings,
    state_checks,
)
from rom24.flags import CommFlag, PlrFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_room import Room
    from rom24.living import Living

CON_DIE_BOUND = 3  # KBK merc.h 231
# KBK act_info.c where_name, by the engine's slot (KBK's WEAR_* order).
WHERE = (
    ("light", "<used as light>     "), ("left_finger", "<worn on finger>    "), ("right_finger", "<worn on finger>    "),
    ("neck", "<worn around neck>  "), ("collar", "<worn around neck>  "), ("body", "<worn on torso>     "),
    ("head", "<worn on head>      "), ("legs", "<worn on legs>      "), ("feet", "<worn on feet>      "),
    ("hands", "<worn on hands>     "), ("arms", "<worn on arms>      "), ("off_hand", "<worn as shield>    "),
    ("about", "<worn on body>      "), ("waist", "<worn on waist>     "), ("left_wrist", "<worn around wrist> "),
    ("right_wrist", "<worn around wrist> "), ("main_hand", "<wielded>           "), ("held", "<held>              "),
)
DUAL_WIELDED = "<dual wielded>      "
EMPIRE_WHO = ("[ANATHEMA] ", "", "", "[BLOODOATH] ", "[CITIZEN] ", "[LEADER] ", "[EMPEROR] ", "")  # tables.c empire_table
SEXES = ("none", "male", "female", "either")  # tables.c sex_table
EMPIRE_SLEADER, CABAL_LEADER = 4, 5  # merc.h 763, 768


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _helpers() -> types.ModuleType:
    return api.pack_module("kbk/lib/extra_helpers.py")


# --- pload, punload ------------------------------------------------------------------------


@api.command("pload", pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS)
def do_pload(ctx: api.CommandCtx) -> None:
    """KBK extra.c 1571-1625: a player who is away comes into the game, with
    no connection, beside the immortal."""
    ch = ctx.ch
    if not ctx.arg:
        ch.send("Load who?\n")
        return
    name = ctx.word().capitalize()
    if ch.get_char_world(name) is not None:
        ch.send("That person is already connected!\n")
        return
    try:
        victim = handler_pc.Pc.load(name) if name.isalpha() else None
    except player_files.PlayerFileError:
        victim = None
    if victim is None:
        ch.send("Load Who? Are you sure? I can't seem to find them.\n")
        return
    victim.desc = None
    pet_persist.restore_pet(victim)
    victim.add_to_char_list()
    victim.reset()
    room = cast("Room", ch.in_room)  # Room: an immortal stands somewhere
    room.put(victim)
    handler_game.act("$n has pulled $N from the pattern!", ch, None, victim, merc.TO_ROOM)
    handler_game.act("You pull $N from the pattern!", ch, None, victim, merc.TO_CHAR)
    for charmie in list(instance.characters.values()):
        if charmie.leader == victim.instance_id and charmie is not victim:
            if charmie.in_room is not None:
                charmie.in_room.get(charmie)
            room.put(charmie)
            handler_game.act("$n has entered the game.", charmie, None, None, merc.TO_ROOM)


@api.command("punload", pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS)
def do_punload(ctx: api.CommandCtx) -> None:
    """KBK extra.c 1627-1658: one with no connection is saved and leaves.
    KBK's quit (do_quit_new with autoq) is the quit part's; what it adds
    (its messages, the limited objects of one under level 10) is not run."""
    ch = ctx.ch
    victim = ch.get_char_world(ctx.word())
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim.desc is not None:
        ch.send("I dont think that would be a good idea...\n")
        return
    if victim.is_npc():
        return  # KBK's quit does nothing for a mob
    player = cast("handler_pc.Pc", victim)  # Pc: is_npc() above
    if player.was_in_room is not None:
        cast("Room", player.in_room).get(player)
        player.was_in_room.put(player)
    player.save(force=True)
    for name in ("channel", "fortitude"):
        if player.is_affected(name):
            player.affect_strip(name)
    hooks.logged_out(player)
    player.save(logout=True, force=True)
    handler_game.act("$n has released $N back to the pattern.", ch, None, player, merc.TO_ROOM)
    handler_game.act("You release $N back to the pattern.", ch, None, player, merc.TO_CHAR)
    player.extract(True)


# --- crumble, praclist, affrem, divine ------------------------------------------------------------


@api.command("crumble", pos=merc.POS_DEAD, level=55)
def do_crumble(ctx: api.CommandCtx) -> None:
    """KBK extra.c 522-581. KBK takes a worn thing off the immortal
    (unequip_char(ch, ...)), which leaves the wearer its armor; here it comes
    off its wearer."""
    ch = ctx.ch
    arg1, arg2, arg3 = ctx.word(), ctx.word(), ctx.word()
    if not arg1 or not arg2 or not arg3:
        ch.send("Syntax: crumble <char> <inv/eq> <item>\n")
        return
    victim = ch.get_char_world(arg1)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim.trust > ch.trust:
        ch.send("You can't do that.\n")
        return
    prefix = _helpers().prefix
    if prefix(arg2, "inventory"):
        obj = victim.get_item_carry(arg3, ch)
    elif prefix(arg2, "equipment"):
        obj = victim.get_item_wear(arg3)
    else:
        ch.send("Syntax: crumble <char> <inv/eq> <item>\n")
        return
    if obj is None:
        ch.send("You can't find it.\n")
        return
    victim.get(obj)
    if _state().char(victim).dual_wield == obj.instance_id:
        _state().char(victim).dual_wield = 0
    # KBK tells of it after extract_obj, from freed memory: here before.
    handler_game.act("$p crumbles into dust.", victim, obj, None, merc.TO_CHAR)
    handler_game.act("$N: $p crumbles into dust.", ch, obj, victim, merc.TO_CHAR)
    obj.extract()


@api.command("praclist", pos=merc.POS_DEAD, level=merc.IM)
def do_praclist(ctx: api.CommandCtx) -> None:
    """KBK extra.c 2152-2210: what a player has learned, three to a line. KBK
    shows a warrior's unchosen specialty in red; colour aside, it is alike."""
    ch = ctx.ch
    arg1 = ctx.word()
    if not arg1:
        ch.send("See whose praclist?\n")
        return
    victim = ch.get_char_world(arg1)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim.is_npc():
        return
    player = cast("handler_pc.Pc", victim)  # Pc: is_npc() above
    guild = cast("const.Guild", player.guild)  # const.Guild: a player has a class
    col = 0
    for sn, skill in const.skill_table.items():
        level = guild.level_of(skill)
        if level > 52 or player.level < level or player.learned.get(sn, 0) < 1:
            continue
        ch.send("%-24s %3d%%  " % (skill.name, player.learned[sn]))
        col += 1
        if col % 3 == 0:
            ch.send("\n")
    if col % 3 != 0:
        ch.send("\n")
    ch.send("%d practice sessions left.\n" % player.practice)


@api.command("affrem", pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS)
def do_affrem(ctx: api.CommandCtx) -> None:
    """KBK extra.c 2522-2579: an immortal takes an affect away. KBK strips
    it whether or not it is strippable, and then says which it was."""
    ch = ctx.ch
    arg1, arg2 = ctx.word(), ctx.word()
    if not arg1:
        ch.send("Syntax: affrem <char> <affect>\n")
        return
    victim = ch.get_char_world(arg1)
    if victim is None:
        ch.send("They aren't playing.\n")
        return
    if not arg2:
        ch.send("Syntax: affrem <char> <affect>\n")
        return
    prefix = _helpers().prefix
    sn = next((name for name in const.skill_table if prefix(arg2, name)), None)  # KBK skill_lookup
    if sn is None:
        ch.send("No such skill or spell.\n")
        return
    paf = state_checks.affect_find(victim.affected, sn)
    if paf is None:
        ch.send("Target is not affected by that.\n")
        return
    victim.affect_strip(sn)
    if const.skill_table[sn].msg_off:
        victim.send(const.skill_table[sn].msg_off + "\n")
    if _state().affect(paf).strippable:
        ch.send("The %s affect is removed from %s.\n" % (sn, victim.name))
    else:
        ch.send("The %s affect on %s is not removable.\n" % (sn, victim.name))


# KBK extra.c 2627-2688: a word to its location, and whether more is good.
INTERVENTIONS = (
    ("hp", merc.APPLY_HIT, 1), ("mana", merc.APPLY_MANA, 1), ("move", merc.APPLY_MOVE, 1), ("ac", merc.APPLY_AC, -1),
    ("hitroll", merc.APPLY_HITROLL, 1), ("damroll", merc.APPLY_DAMROLL, 1), ("saves", merc.APPLY_SAVING_SPELL, -1),
)


@api.command("divine", pos=merc.POS_DEAD, level=58, log=merc.LOG_ALWAYS)
def do_divine_intervention(ctx: api.CommandCtx) -> None:
    """KBK extra.c 2581-2715: an immortal's blessing or curse."""
    ch = ctx.ch
    arg1, arg2, arg3, arg4 = ctx.word(), ctx.word(), ctx.word(), ctx.word()
    if not arg1 or not arg2 or not arg3 or not arg4:
        ch.send("Syntax:  intervention <char> <affect> <value> <duration>\n")
        ch.send("Affects: hp mana move ac hitroll damroll saves\n")
        return
    victim = ch.get_char_world(arg1)
    if victim is None:
        ch.send("They aren't playing.\n")
        return
    if not game_utils.is_number(arg3):
        ch.send("Value must be numeric.\n")
        return
    if not game_utils.is_number(arg4):
        ch.send("Duration must be numeric.\n")
        return
    value, duration = game_utils.atoi(arg3), game_utils.atoi(arg4)
    prefix = _helpers().prefix
    found = next(((location, sign) for word, location, sign in INTERVENTIONS if prefix(arg2, word)), None)
    if found is None:
        ch.send("No affect of that name.\n")
        return
    location, sign = found
    state = _state()
    paf = handler_game.AFFECT_DATA(
        type="divine intervention", where=merc.TO_AFFECTS, level=ch.level, duration=duration, modifier=value, location=location
    )
    state.affect(paf).aftype = state.AFT_SKILL
    victim.affect_add(paf)
    if value * sign > 0:
        ch.send("%s is blessed with %s.\n" % (victim.name, arg2))
        victim.send("You have been blessed by the Immortals.\n")
    else:
        ch.send("%s is cursed with %s.\n" % (victim.name, arg2))
        victim.send("You have been cursed by the Immortals.\n")


# --- ccb ------------------------------------------------------------------------------------------


@api.command("ccb", pos=merc.POS_DEAD, level=merc.L7)
def do_ccb(ctx: api.CommandCtx) -> None:
    """KBK extra.c 2717-2780: an immortal speaks on a cabal's channel."""
    state, helpers = _state(), _helpers()
    ch = ctx.ch
    arg1 = ctx.word()
    arg2 = ctx.arg
    if not arg1 or not arg2:
        ch.send("Syntax: ccb <cabal> <message>\n")
        return
    cabal = helpers.cabal_lookup(arg1)
    if not cabal:
        ch.send("That's not a valid cabal.\n")
        return
    who = helpers.CABAL_WHO[cabal]
    name = ch.short_descr if ch.is_npc() else ch.name
    if not state_checks.IS_IMMORTAL(ch):
        ch.send("%s%s: %s\n" % (who, name, arg2))
    else:
        ch.send("%s%s (%s): %s\n" % (who, name, helpers.timestamp(), arg2))
    nocabal = state.flag(CommFlag, "nocabal")
    all_cabals = state.flag(CommFlag, "all_cabals")
    for d in merc.descriptor_list:
        other = cast("Living", d.character)  # Living: a playing descriptor holds its character
        if not d.is_connected(nanny.con_playing) or other is ch:
            continue
        theirs = state.char(other).cabal
        if (not other.comm & nocabal and theirs and theirs == cabal) or other.comm & all_cabals:
            pers = state_checks.PERS(ch, other)
            if not state_checks.IS_IMMORTAL(other):
                other.send("%s%s: %s\n" % (who, pers, arg2))
            else:
                other.send("%s%s (%s): %s\n" % (who, pers, helpers.timestamp(), arg2))


# --- finger -----------------------------------------------------------------------------------------


def _player_folder(name: str) -> tuple[str, bool] | None:
    """The folder of a player's files, and whether it lies among the dead."""
    try:
        folder = handler_pc.pfile_dir(name)
    except ValueError:
        return None
    if os.path.isfile(os.path.join(folder, "player.json")):
        return folder, False
    dead = os.path.join(settings.PLAYER_DIR, "dead", name.capitalize())
    if os.sep not in name and os.path.isfile(os.path.join(dead, "player.json")):
        return dead, True
    return None


def _objects(folder: str, numbers: list[int]) -> list[player_files.ObjectFile]:
    """The files of these objects (not what they hold) that are there."""
    found = []
    for number in numbers:
        path = os.path.join(folder, "inventory", "%d-item.json" % number)
        try:
            found.append(player_files.read(path, player_files.ObjectFile))
        except (OSError, player_files.PlayerFileError):
            continue
    return found


def _short(vnum: int) -> str:
    index = instance.item_templates.get(vnum)
    return index.short_descr if index is not None else "# NON-EXISTANT #"


def _is_limited(vnum: int) -> bool:
    index = instance.item_templates.get(vnum)
    return index is not None and cast("int", index.packs["kbk"].limit) > 0


def _equipment(folder: str, file: player_files.PlayerFile, held: Any) -> str:  # noqa: ANN401 sections.py's Player
    """KBK save.c FingEQ: each worn thing, in KBK's order of places."""
    vnums = {row.id: row.vnum for row in _objects(folder, [*file.worn.values(), held.dual_wield])}
    lines = ["%s%s (%d)\n" % (where, _short(vnums[file.worn[slot]]), vnums[file.worn[slot]])
             for slot, where in WHERE if file.worn.get(slot) in vnums]
    if held.dual_wield in vnums:
        lines.append("%s%s (%d)\n" % (DUAL_WIELDED, _short(vnums[held.dual_wield]), vnums[held.dual_wield]))
    return "".join(lines)


def _ages(file: player_files.PlayerFile, held: Any) -> tuple[int, str, int]:  # noqa: ANN401 sections.py's Player
    """KBK update.c get_age_new, get_age_name_new and get_death_age_new, of
    a file: its age, the name of it, and the age it dies at."""
    aging = api.pack_module("kbk/hooks/aging.py")
    per_year, start, most, con = aging.LIVES.get(file.race, aging.OTHERS)
    hours = game_utils.c_div(file.played, 3600)
    age = int(int(hours / per_year) + start)
    name = next((word for most_hours, word in ((20, "young"), (120, "mature"), (220, "middle aged"), (300, "old"),
                                               (350, "very old"), (1000, "ancient")) if hours <= most_hours), "worm-food")
    return age, name, int(most + con * file.perm_stat[merc.STAT_CON] - cast("int", held.age_mod))


def _dead_mark(file: player_files.PlayerFile, held: Any, dead: bool) -> str:  # noqa: ANN401 sections.py's Player
    """KBK extra.c 1027-1031. One who died of constitution here is a ghost
    who went to the light; KBK denies it too."""
    if not dead:
        return ""
    denied = bool(file.act & PlrFlag.DENY)
    if (denied and file.perm_stat[merc.STAT_CON] < CON_DIE_BOUND) or held.ghost == "CON-DIE":
        return "*** CON-DEAD CHARACTER: ***\n"
    if denied:
        return "*** DENIED CHARACTER: ***\n"
    if held.ghost == "OLD-AGE":
        return "*** AGE-DEAD CHARACTER: ***\n"
    return "*** DELETED CHARACTER: ***\n"


@api.command("finger", pos=merc.POS_DEAD, level=58)
def do_finger(ctx: api.CommandCtx) -> None:
    """KBK extra.c 810-1134: what a player's file says, whether the player
    is here, away or dead. Not kept here, and so as KBK shows a file without
    them: security (OLC, 0) and the minutes of the last stay (-1). The
    objects are counted from the files of what one carries."""
    ch = ctx.ch
    arg1, arg2 = ctx.word(), ctx.word()
    if not arg1:
        ch.send("Syntax: finger <char>\n")
        ch.send("        finger <char> history\n")
        ch.send("        finger <char> equipment\n")
        ch.send("        finger <char> description\n")
        return
    place = _player_folder(arg1)
    if place is None:
        ch.send("No such character.\n")
        return
    folder, dead = place
    try:
        file = player_files.read(os.path.join(folder, "player.json"), player_files.PlayerFile)
    except player_files.PlayerFileError:
        ch.send("No such character.\n")
        return
    held = sections.read("player", file.packs)["kbk"]
    prefix = _helpers().prefix
    carried = _objects(folder, file.inventory)
    aobj, lobj = len(carried), sum(_is_limited(row.vnum) for row in carried)
    if arg2 and prefix(arg2, "history"):
        ch.send("FINGER: %s's player history:\n" % file.name)
        if not held.history:
            ch.send("No pfile history available.\n")
        else:
            comm.page_to_char(held.history, ch)
        return
    if arg2 and prefix(arg2, "equipment"):
        ch.send("FINGER: %s's equipment:\n(Objects: %d total, %d limited)\n\n" % (file.name, aobj, lobj))
        ch.send(_equipment(folder, file, held) or "Nothing.\n")
        return
    if arg2 and prefix(arg2, "description"):
        ch.send("FINGER: %s's description:\n" % file.name)
        ch.send(file.description)
        return
    age, age_name, death = _ages(file, held)
    ch.send("%sName: %s %s%s\n" % (_dead_mark(file, held, dead), file.name, file.title, held.extitle))
    ch.send("Hours: %d, Age: %d (%s), Death: %d, History: %s\n"
            % (game_utils.c_div(file.played, 3600), age, age_name, death, "Yes" if held.history else "No"))
    ch.send("Level: %d, Class: %s, Race: %s, Sex: %s\n"
            % (file.level, file.guild, file.race, SEXES[file.sex] if 0 <= file.sex < len(SEXES) else "(none)"))
    helpers = _helpers()
    empire = held.empire
    ch.send("Cabal: %s%s%s, Align: %s, Ethos: %s\n" % (
        helpers.CABAL_WHO.get(held.cabal, "[None]"),
        EMPIRE_WHO[empire + 1] if -1 <= empire < len(EMPIRE_WHO) - 1 else "",
        "(Leader)" if held.induct == CABAL_LEADER or empire >= EMPIRE_SLEADER else "",
        "evil" if file.alignment < 0 else "neutral" if file.alignment == 0 else "good",
        "chaotic" if held.ethos < 0 else "neutral" if held.ethos == 0 else "lawful",
    ))
    state = _state()
    plr = "".join(" " + word for word in ("heroimm", "empowered", "betrayer", "moron") if file.act & state.flag(PlrFlag, word))
    town = state.HOMETOWNS[held.hometown] if 0 < held.hometown < len(state.HOMETOWNS) else "(none)"
    ch.send("Town: %s, Plr:%s, Objs: %d (%d L)\n" % (town, plr, aobj, lobj))
    ch.send("Security: %d.\n" % 0)
    kills, killed = held.kills, held.killed
    ch.send("PKs: %d (G: %d  N: %d  E: %d), PKDs: %d, MDs: %d\n" % (*kills[:4], *killed[:2]))
    ch.send("Last Login: %s (%d minutes played)\n" % (held.logon_time or "(none)", -1))
    if held.sitetrack:
        sites = held.sitetrack.split()[:5]
        ch.send("".join("Site %d) %s\n" % (number, site) for number, site in enumerate(sites, 1)))


# --- otrack ----------------------------------------------------------------------------------------


@api.command("otrack", pos=merc.POS_DEAD, level=58, log=merc.LOG_ALWAYS)
def do_otrack(ctx: api.CommandCtx) -> None:
    """KBK extra.c 1151-1238: where an object is, in the files of players
    (KBK greps them). The count is the limit's: in the game and away."""
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send("Syntax: otrack:  <item name>\n")
        ch.send("                 Tracks the location of an item, even\n")
        ch.send("                 if the carriers aren't logged on.\n")
        return
    if game_utils.is_number(argument):
        index = instance.item_templates.get(game_utils.atoi(argument))
    else:
        index = next(
            (instance.item_templates[vnum] for vnum in sorted(instance.item_templates)
             if game_utils.is_name(argument, instance.item_templates[vnum].name)),
            None,
        )
    if index is None:
        ch.send("No objects by that name found to track.\n")
        return
    limits = api.pack_module("kbk/hooks/limits.py")
    limit = cast("int", index.packs["kbk"].limit)
    ch.send("Tracking %s [Vnum %d, Limit is %d, Count is %d]\n" % (index.short_descr, index.vnum, limit, limits.real_copies(index.vnum)))
    holders = []
    for path in sorted(glob.glob(os.path.join(glob.escape(settings.PLAYER_DIR), "?", "*", "inventory", "*-item.json"))):
        try:
            with open(path, encoding="utf-8") as fp:
                vnum = json.load(fp)["vnum"]
        except (OSError, ValueError, KeyError, TypeError):
            continue
        if vnum == index.vnum:
            holders.append(path.split(os.sep)[-3])
    for number, name in enumerate(holders, 1):
        ch.send("%d) %s is carried by %s\n" % (number, index.short_descr, name))
    if not holders:
        ch.send("No players currently hold %s.\n" % index.short_descr)
