"""KBK's own immortal commands of act_wiz.c: leader, leaderpeek, history,
multicheck, empower, lagout, damage, access, undeny, clearreply, smite,
classes and testcrash. Each takes its row of KBK's interp.c cmd_table.

KBK's player file is one text file (.plr), and a denied player's lies in
PLAYER_DIR/dead_char. Here a player is a folder (handler_pc.pfile_dir), and
one kept among the dead lies in PLAYER_DIR/dead/<Name> (handler_pc.retire_pfile).
undeny reads that."""

from __future__ import annotations

import os
import shutil
from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    comm,
    const,
    fight,
    game_utils,
    handler_game,
    handler_pc,
    instance,
    merc,
    nanny,
    settings,
    state_checks,
)
from rom24.flags import CommFlag, PlrFlag, WizFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.miniboa.telnet import TelnetClient

PK_KILLS = PK_KILLED = 0  # KBK merc.h 2017, 2022
# KBK act_wiz.c 250-254 pos_table: a position's word, at its number.
POS_WORDS = ("dead", "mortal", "incap", "stun", "sleep", "rest", "sit", "fight", "stand")
# KBK act_wiz.c 256-261 eq_table: a word, and the engine's slot of KBK's WEAR_*
# of the same number (do_smite 375-391 reads the word's number as the place).
# KBK's bug, copied: after dual_wield (18) the words are one off, so "float"
# blows away a brand (19), "trinal_wield" what is strapped on (20), and
# "brand" and "strap" name no place.
EQ_WORDS = (
    ("light", "light"),
    ("finger_l", "left_finger"),
    ("finger_r", "right_finger"),
    ("neck_1", "neck"),
    ("neck_2", "collar"),
    ("torso", "body"),
    ("head", "head"),
    ("legs", "legs"),
    ("feet", "feet"),
    ("hands", "hands"),
    ("arms", "arms"),
    ("shield", "off_hand"),
    ("body", "about_body"),
    ("waist", "waist"),
    ("wrist_l", "left_wrist"),
    ("wrist_r", "right_wrist"),
    ("wield", "main_hand"),
    ("hold", "held"),
    ("dual_wield", "dual_wield"),
    ("float", "brand"),
    ("trinal_wield", "strapped"),
    ("brand", ""),
    ("strap", ""),
)
MAX_SMITE_FRACTION = 99  # KBK act_wiz.c 274
# KBK merc.h 423-442 CON_*: the number multicheck shows for a connection's
# state. The engine's states that KBK lacks (the weapon, the time code) show -1.
CON_NUMBERS = {
    nanny.con_playing: 0,
    nanny.con_get_name: 1,
    nanny.con_get_old_password: 2,
    nanny.con_confirm_new_name: 3,
    nanny.con_get_new_password: 4,
    nanny.con_confirm_new_password: 5,
    nanny.con_get_new_race: 6,
    nanny.con_get_new_sex: 7,
    nanny.con_get_new_class: 8,
    nanny.con_get_alignment: 10,
    nanny.con_default_choice: 13,
    nanny.con_gen_groups: 14,
    nanny.con_read_imotd: 16,
    nanny.con_read_motd: 17,
    nanny.con_break_connect: 18,
}


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _wiz() -> types.ModuleType:
    return api.pack_module("kbk/lib/wiz_helpers.py")


# --- leader, leaderpeek ---------------------------------------------------------------------


@api.command("leader", pos=merc.POS_DEAD, level=merc.L6, log=merc.LOG_ALWAYS)
def do_leader(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 193-248: give a player the power to induct into a
    cabal (pc_data induct CABAL_LEADER), or take it back."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    ch = ctx.ch
    if ch.level < 54 or ch.is_npc():
        ch.send("Huh?\n")
        return
    arg1 = ctx.word()
    if not arg1:
        ch.send("Syntax: leader <char>\n")
        return
    victim = ch.get_char_world(arg1)
    if victim is None:
        ch.send("They aren't playing.\n")
        return
    if victim.is_npc():
        ch.send("Can't make mobs leaders.\n")
        return
    held = _state().char(victim)
    # KBK passes add_history a line that ends in "\n\r" and adds another.
    if held.induct == cabals.CABAL_LEADER:
        victim.send("Your power to INDUCT has been taken away!\n")
        ch.send("You have taken away %s's power to induct.\n" % victim.name)
        held.induct = 0
        line = "AUTO: Cabal leader status revoked by %s.\n" % _state().original_name(ch)
    else:
        victim.send("You have been given the power to INDUCT!\n")
        ch.send("You have given %s the power to induct.\n" % victim.name)
        held.induct = cabals.CABAL_LEADER
        line = "AUTO: Made cabal leader by %s.\n" % _state().original_name(ch)
    if not victim.is_immortal():
        _wiz().add_history(None, victim, line)


@api.command("leaderpeek", pos=merc.POS_DEAD, level=0, log=merc.LOG_ALWAYS)
def do_leaderpeek(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 727-807: a cabal's leader (or the emperor, or an
    immortal) sees what one of the cabal in the room knows best, its record
    of kills, its alignment and ethos, and its hours."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    ch = ctx.ch
    arg1 = ctx.word()
    if ch.is_npc():
        return
    state = _state()
    mine = state.char(ch)
    if ch.level < 56 and mine.induct != cabals.CABAL_LEADER and mine.empire != cabals.EMPIRE_EMPEROR:
        ch.send("Huh?\n")
        return
    victim = ch.get_char_room(arg1)
    if victim is not None and state.char(victim).cabal and state.char(victim).cabal != mine.cabal:
        ch.send("You may not do that to people in another cabal.\n")
        return
    if not arg1:
        ch.send("Who is it you wish to know more about?\n")
        return
    victim = ch.get_char_room(arg1)
    if victim is None:
        ch.send("They must be in the room for you to find out that much.\n")
        return
    if victim.is_npc():
        ch.send("You cannot use this command on NPCs.\n")
        return
    if victim.is_immortal():
        handler_game.act("A bolt from the heavens comes down and smites your ass!", ch, None, None, merc.TO_CHAR)
        ch.hit = game_utils.c_div(ch.hit, 2)
        return
    pc = cast("Pc", victim)  # Pc: is_npc() above
    held = state.char(pc)
    guild = cast("const.Guild", pc.guild)  # const.Guild: a player has a class
    name = state.original_name(pc)
    ch.send("%s has the following abilities at 90 percent or higher:\n" % name)
    col = 0
    for sn, skill in const.skill_table.items():
        level = guild.level_of(skill)
        if level > 52 or pc.level < level or pc.learned.get(sn, 0) < 90:
            continue
        ch.send("%-20s %3d%%  " % (skill.name, pc.learned[sn]))
        col += 1
        if col % 3 == 0:
            ch.send("\n")
    ch.send("\n")
    ch.send("%s has a PK record of %d/%d" % (pc.name, held.kills[PK_KILLS], held.killed[PK_KILLED]))
    ch.send("\n")
    ch.send("%s is " % name)
    ch.send("good," if pc.alignment == 1000 else "neutral," if pc.alignment == 0 else "evil,")
    ch.send(" and has a ")
    ch.send("lawful ethos.\n" if held.ethos == 1000 else "neutral ethos.\n" if held.ethos == 0 else "chaotic ethos.\n")
    ch.send("%s has %d hours played.\n" % (name, _wiz().hours_played(pc)))
    if col % 3 != 0:
        ch.send("\n")


# --- history --------------------------------------------------------------------------------


def _show_temp_history(ch: Living, victim: Living) -> None:
    """KBK act_wiz.c show_temp_history 6404-6423."""
    ch.send(victim.name)
    ch.send("'s temporary history buffer:\n")
    draft = _state().char(victim).temp_history
    if not draft:
        ch.send("Temporary buffer is clear.\n")
    else:
        comm.page_to_char(draft, ch)


def _show_history(ch: Living, victim: Living) -> None:
    """KBK act_wiz.c show_history 6425-6443."""
    ch.send(victim.name)
    ch.send("'s player history:\n")
    history = _state().char(victim).history
    if not history:
        ch.send("No pfile history available.\n")
    else:
        comm.page_to_char(history, ch)


@api.command("history", pos=merc.POS_DEAD, level=56)
def do_history(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 6229-6374: read a player's history, or write a draft
    of lines and add it. One not in the game is read by `finger`. KBK ends
    each line with "\\n\\r"; here with "\\n"."""
    ch = ctx.ch
    arg1, arg2 = ctx.word(), ctx.word()
    if not arg1:
        ch.send("Syntax: history <character>          = read a character's history\n")
        ch.send("        history <character> + <info> = add to the temporary buffer\n")
        ch.send("        history <character> -        = remove the last line from the temporary buffer\n")
        ch.send("        history <character> show     = shows the temporary buffer\n")
        ch.send("        history <character> add      = write the temporary buffer to their pfile\n")
        ch.send("        history <character> clear    = clear a player's history (IMP ONLY)\n")
        return
    victim = ch.get_char_world(arg1)
    if victim is None:
        ch.send("They aren't here, attempting offline history...\n")
        ch.interpret("finger %s history" % arg1)
        return
    if victim.is_npc():
        ch.send("You can't history a mob.\n")
        return
    if victim.level >= ch.level and ch.trust < 60:
        ch.send("Access denied.\n")
        return
    if not arg2:
        _show_history(ch, victim)
        return
    held = _state().char(victim)
    if arg2 == "clear":
        if ch.level < 60:
            ch.send("You are not permitted to complete that operation.\n")
            return
        held.history = ""
    if arg2 == "add":
        if not held.temp_history:
            ch.send("The temporary buffer for that character is empty.\n")
            return
        _wiz().add_history(ch, victim, held.temp_history)
        held.temp_history = ""
        _show_history(ch, victim)
        return
    if arg2 == "show":
        _show_temp_history(ch, victim)
        return
    if arg2 == "+":
        if not ctx.arg:
            ch.send("Add what?\n")
            return
        held.temp_history += game_utils.smash_tilde(ctx.arg) + "\n"
        _show_temp_history(ch, victim)
    if arg2 == "-":
        if not held.temp_history:
            ch.send("No lines left to remove.\n")
            return
        # KBK walks back past the last line's end to the one before it, and
        # cuts there: the last line goes; with only one line, all of it.
        body = held.temp_history[:-1] if held.temp_history.endswith("\n") else held.temp_history
        held.temp_history = body[: body.rfind("\n") + 1]
        _show_temp_history(ch, victim)


# --- multicheck, lagout, clearreply ----------------------------------------------------------


def _end_host(host: str) -> str:
    """KBK act_wiz.c get_end_host 5366-5376: the host past its first dot
    (all of it when it has none)."""
    dot = host.find(".")
    return host if dot < 0 else host[dot + 1 :]


def _seen(d: TelnetClient) -> Living | None:
    """The character a connection holds, as can_see reads it: at the
    password the engine has only the name (nanny.CharDummy), and reads the
    saved character (core's do_sockets does the same)."""
    seen = d.character
    if isinstance(seen, nanny.CharDummy):
        seen = seen.pfile_view()
    return cast("Living | None", seen)


@api.command("multicheck", pos=merc.POS_DEAD, level=59)
def do_multicheck(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 5383-5452: the connections that share a host past its
    first part. KBK sorts them with qsort, which keeps no order among equal
    hosts; here the sort is stable (the order of descriptor_list)."""
    ch = ctx.ch
    state = _state()
    found: list[TelnetClient] = []
    for d in merc.descriptor_list:
        if d.character is not None:
            seen = _seen(d)
            if seen is None or ch.can_see(seen):
                found.append(d)
        if len(found) > 80:
            ch.send("Max 80 characters, have coder fix.\n")
            return
    found.sort(key=lambda d: _end_host(d.host))
    if len(found) < 2:
        ch.send("This command is not usable with only 1 player.\n")
        return

    def number(d: TelnetClient) -> int:
        return CON_NUMBERS.get(getattr(d.connected, "__func__", d.connected), -1)

    lines = []
    for j in range(len(found) - 1):
        here = _end_host(found[j].host)
        if here == _end_host(found[j + 1].host) or (j != 0 and here == _end_host(found[j - 1].host)):
            who = found[j].original or found[j].character
            # KBK's original_name; one at the password has only its name.
            if who is None:
                name = "(none)"
            elif isinstance(who, nanny.CharDummy):
                name = who.name
            else:
                name = state.original_name(who)
            lines.append("[%3d %2d] %s@%s\n" % (found[j].fileno, number(found[j]), name, found[j].host))
    last = found[-1]
    if _end_host(last.host) == _end_host(found[-2].host):
        who = last.original or last.character
        lines.append(
            "[%3d %2d] %s@%s\n" % (last.fileno, number(last), who.name if who is not None else "(none)", last.host)
        )
    if not lines:
        ch.send("No matches were found.\n")
        return
    lines.append("%d user%s\n" % (len(lines), "" if len(lines) == 1 else "s"))
    comm.page_to_char("".join(lines), ch)


@api.command("lagout", pos=merc.POS_DEAD, level=60, show=0)
def do_lagout(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 5455-5471: a spammer waits 24 pulses (KBK's
    WAIT_STATE: the highest immortal waits for nothing)."""
    ch = ctx.ch
    whole = ctx.arg
    arg = ctx.word()
    if not arg or not whole:
        return
    victim = ch.get_char_world(arg)
    if victim is None:
        return
    state_checks.WAIT_STATE(victim, 24)


@api.command("clearreply", pos=merc.POS_DEAD, level=54)
def do_clearreply(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 8084-8116: no one may `reply` to the immortal any more,
    or one player may reply to no one. KBK then sends a buffer it never
    filled (memory that holds anything): left out."""
    ch = ctx.ch
    arg = ctx.word()
    if not arg:
        for d in list(merc.descriptor_list):
            if d.is_connected(nanny.con_playing) and d.character is not None:
                other = cast("Living", d.character)  # Living: a playing descriptor holds one
                if other.reply is ch:
                    ch.send("Replies from %s cleared.\n" % other.name)
                    other.reply = None
        return
    victim = ch.get_char_world(arg)
    if victim is None or victim.is_npc():
        ch.send("They aren't here.\n")
        return
    victim.reply = None
    ch.send("Replies from %s cleared.\n" % victim.name)


# --- empower, access, undeny ------------------------------------------------------------------


@api.command("empower", pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS)
def do_empower(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 7177-7243: set or take away a player's PLR_EMPOWERED."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    ch = ctx.ch
    arg, arg2 = ctx.word(), ctx.word()
    if not arg or not arg2:
        ch.send("Syntax: empower <char> <yes/no>\n")
        return
    victim = ch.get_char_world(arg)
    if victim is None or victim.is_npc():
        ch.send("They aren't here.\n")
        return
    empowered = _state().flag(PlrFlag, "empowered")
    if extra.prefix(arg2, "no"):
        if not victim.act & empowered:
            ch.send("They are not empowered in the first place.\n")
            return
        victim.act &= ~empowered
        victim.send("The Immortals have revoked your empowerment!\n")
        ch.send("OK.\n")
        handler_game.wiznet("$N revokes %s's empowerment." % victim.name, ch, None, WizFlag.PENALTIES, 0, 0)
        _wiz().add_history(None, victim, "AUTO: Unempowered by %s.\n" % ch.name)
    elif extra.prefix(arg2, "yes"):
        if victim.act & empowered:
            ch.send("They are already empowered.\n")
            return
        victim.act |= empowered
        victim.send("You have been empowered by the Immortals.\n")
        ch.send("OK.\n")
        handler_game.wiznet("$N empowers %s." % victim.name, ch, None, WizFlag.PENALTIES, 0, 0)
        _wiz().add_history(None, victim, "AUTO: Empowered by %s.\n" % ch.name)
    else:
        ch.send("Syntax: empower <char> <yes/no>\n")


@api.command("access", pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS)
def do_access(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 5845-5880: give or take away the builder channel."""
    ch = ctx.ch
    arg = ctx.word()
    if not arg:
        ch.send("Allow who to access Builder channel?\n")
        return
    victim = ch.get_char_world(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim.is_npc():
        ch.send("Not on mobiles.\n")
        return
    builder = _state().flag(CommFlag, "builder")
    if victim.comm & builder:
        victim.comm &= ~builder
        handler_game.act("Builder channel removed from $N.", ch, None, victim, merc.TO_CHAR)
        return
    victim.comm |= builder
    handler_game.act("Builder channel given to $N.", ch, None, victim, merc.TO_CHAR)
    victim.send("You now have Builder channel access.\n")


@api.command("undeny", pos=merc.POS_DEAD, level=57, log=merc.LOG_ALWAYS)
def do_undeny(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 1296-1319: a player kept among the dead comes back to
    the players, as KBK's `mv` from dead_char. Here that is the folder
    PLAYER_DIR/dead/<Name> back to the player's own (handler_pc.pfile_dir);
    like `mv`, it takes the place of one there."""
    ch = ctx.ch
    if not ctx.arg:
        ch.send("Load who?\n")
        return
    name = game_utils.capitalize(ctx.arg)
    kept = os.path.join(settings.PLAYER_DIR, "dead", name)
    if not name.isalpha() or not os.path.isdir(kept):
        ch.send("That player file does not exist.\n")
        return
    home = handler_pc.pfile_dir(name)
    shutil.rmtree(home, ignore_errors=True)
    os.makedirs(os.path.dirname(home), exist_ok=True)
    os.rename(kept, home)
    ch.send("%s has been allowed access.\n" % name)


# --- damage, smite --------------------------------------------------------------------------


@api.command("damage", pos=merc.POS_DEAD, level=57, log=merc.LOG_ALWAYS)
def do_damage(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 7627-7662: a blow of so much damage, named by the
    immortal, that nothing blocks and nothing adds to; then no fight."""
    ch = ctx.ch
    arg1, arg2 = ctx.word(), ctx.word()
    if not arg1 or not arg2 or not ctx.arg:
        ch.send("Syntax: damage <char> <damage> <noun>\n")
        return
    victim = ch.get_char_room(arg1)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if not game_utils.is_number(arg2):
        ch.send("Damage must be numerical.\n")
        return
    kfight = api.pack_module("kbk/lib/fight.py")
    kfight.damage_new(
        ch,
        victim,
        game_utils.atoi(arg2),
        merc.TYPE_UNDEFINED,
        merc.DAM_OTHER,
        True,
        kfight.HIT_UNBLOCKABLE,
        kfight.HIT_NOADD,
        kfight.HIT_NOMULT,
        ctx.arg,
    )
    if ch.fighting is victim:
        fight.stop_fighting(ch, False)
    if victim.fighting is ch:
        fight.stop_fighting(victim, False)


def _worn(victim: Living, slot: str) -> Items | None:
    """KBK get_eq_char(victim, eq) by the engine's slot (EQ_WORDS)."""
    if not slot:
        return None
    number = victim.equipped.get(slot)
    return instance.items.get(number) if number else None


@api.command("smite", pos=merc.POS_DEAD, level=54, log=merc.LOG_ALWAYS)
def do_smite(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 263-439: an immortal's wrath takes a share of one's
    life, mana and moves, may knock one down and blow away a thing worn."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    ch = ctx.ch
    arg1, arg2, arg3, arg4, arg5, arg6 = (ctx.word() for _ in range(6))
    if ch.is_npc():
        return
    if not arg1:
        ch.send("Syntax:\n")
        ch.send("Smite <victim> <hp> <mana> <move> <position> <equipment>\n")
        return
    victim = ch.get_char_world(arg1)
    if victim is None:
        ch.send("They are saved only through their abscence.\n")
        return
    if not victim.is_npc() and victim.level >= ch.trust:
        ch.send("Your reach exceeds your grasp.\n")
        return
    hp_percent = game_utils.atoi(arg2) if arg2 else 50
    if hp_percent > MAX_SMITE_FRACTION:
        ch.send("Hp percent must be between 0 and 95.\n")
        return
    mana_percent = game_utils.atoi(arg3) if arg3 else 0
    if mana_percent > MAX_SMITE_FRACTION or mana_percent < 0:
        ch.send("Mana percent must be between 0 and 95.\n")
        return
    move_percent = game_utils.atoi(arg4) if arg4 else 0
    if move_percent > MAX_SMITE_FRACTION or move_percent < 0:
        ch.send("Move percent must be between 0 and 95.\n")
        return

    def tell(to_victim: str, to_others: str) -> None:
        handler_game.act(to_victim, ch, None, victim, merc.TO_VICT, merc.POS_DEAD)
        handler_game.act(to_others, ch, None, victim, merc.TO_NOTVICT, merc.POS_DEAD)

    if ch.alignment > 300:
        tell(
            "Your actions have brought the holy power of $n upon you!",
            "$N has brought the holy power of $n upon themselves!",
        )
    if -301 < ch.alignment < 301:
        tell(
            "Your actions have called the divine fury of $n upon you!",
            "$N has called the divine fury of $n upon themselves!",
        )
    if ch.alignment < -300:
        tell(
            "You are struck down by the infernal power of $n!!",
            "The hellspawned, infernal power of $n has struck down $N!!",
        )
    smite = _state().char(ch).smite
    if smite:
        victim.send(smite)
    if hp_percent > 75 and victim.hit > victim.max_hit // 4:
        victim.send("That really did HURT!\n")
    for word, slot in EQ_WORDS:
        if extra.prefix(word, arg6):
            item = _worn(victim, slot)
            if item is not None:
                handler_game.act("$n's %s is blown away!" % item.short_descr, victim, None, None, merc.TO_ROOM)
                victim.send("Your %s is blown away!\n" % item.short_descr)
                victim.get(item)
                cast("Room", victim.in_room).put(item)
            break
    for pos, word in enumerate(POS_WORDS):
        if extra.prefix(word, arg5):
            victim.position = pos
            if victim.position == merc.POS_FIGHTING:
                victim.position = merc.POS_STANDING
            if victim.position < merc.POS_STUNNED:
                victim.position = merc.POS_STUNNED
            if victim.position == merc.POS_STUNNED:
                handler_game.act("$n is stunned, but will probably recover.", victim, None, None, merc.TO_ROOM)
                victim.send("You are stunned, but will probably recover.\n")
            if victim.position in (merc.POS_RESTING, merc.POS_SITTING):
                handler_game.act("$n is knocked onto $s butt!", victim, None, None, merc.TO_ROOM)
                victim.send("You are knocked onto your butt!\n")
            break
    victim.hit = max(1, victim.hit - game_utils.c_div(victim.hit * hp_percent, 100))
    victim.mana = max(1, victim.mana - game_utils.c_div(victim.mana * mana_percent, 100))
    victim.move = max(1, victim.move - game_utils.c_div(victim.move * move_percent, 100))
    ch.send("Your will is done, your power felt.\n")


# --- classes, testcrash -----------------------------------------------------------------------


@api.command("classes", pos=merc.POS_DEAD, level=52)
def do_classes(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 5821-5843: each race a player may have, and its classes.
    KBK starts past its race 0 ("null") and stops at the first race no
    player may have."""
    ch = ctx.ch
    for race in const.race_table.values():
        if race.name == "null":
            continue
        if not isinstance(race, const.PcRace):
            break
        ch.send("\n%s:\n" % race.name)
        classes = cast(
            "list[str]", getattr(race, "classes", [])
        )  # list[str]: KBK's races hold their classes (races.py)
        for guild in const.guild_table.values():
            if guild.name in classes:
                ch.send("%s " % guild.name)


@api.command("testcrash", pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS)
def do_testcrash(ctx: api.CommandCtx) -> None:
    """KBK act_wiz.c 8224-8244: KBK writes through a null pointer, so that
    the game dies and leaves its core and stack for the logs. Python has no
    such crash: here the command raises, and the engine's guard of a command
    catches it, logs its trace and reports it, and the game goes on. KBK's
    line about its hosting (kubectl) is told as rom24 does it."""
    ch = ctx.ch
    if ch.trust < merc.MAX_LEVEL:
        ch.send("Huh?\n")
        return
    ch.send("Intentionally crashing the MUD for core dump testing...\n")
    ch.send("rom24 does not stop: the error's trace goes to the log and to the error report.\n")
    raise RuntimeError("testcrash: an intentional error, asked for by %s" % ch.name)
