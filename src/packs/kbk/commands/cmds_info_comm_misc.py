"""KBK's quit, save, the healer, unread, rename and two switches (KBK
act_comm.c, healer.c, note.c, comm.c).

Left out, as no part of KBK has them here yet:

- the arena, the adrenaline of a fight (``pause``), saveCharmed and the
  save timer (``save_timer``): `save` saves each time.
"""

from __future__ import annotations

import logging
import os
from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    comm,
    const,
    game_utils,
    handler_ch,
    handler_game,
    handler_pc,
    hooks,
    instance,
    merc,
    nanny,
    notes,
    state_checks,
)
from rom24.flags import AffectFlag, RoomFlag, WizFlag

if TYPE_CHECKING:
    from rom24.const import SpellFun
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.miniboa.telnet import TelnetClient

logger = logging.getLogger(__name__)

# KBK merc.h; the same names and bits as flags/cmds_info_flags.py.
EVALUATION = api.flag(api.PlrFlag, "evaluation", 1 << 9)
NO_TRANSFER = api.flag(api.PlrFlag, "no_transfer", 1 << 19)
HEROIMM = api.flag(api.PlrFlag, "heroimm", 1 << 12)

MOB_VNUM_SHADOW, MOB_VNUM_DECOY = 2914, 2916  # KBK merc.h 849, 851
QUIT_TAKES = 1231  # KBK act_comm.c 1876: this object never leaves with a player
NEWBIE_HEALER = 2002  # healer.c 211: the training grounds' healer asks a quarter


def _cabal(thing: Npc | Room) -> str:
    """The cabal a mob or a room is of (KBK's section, sections.py); "": none."""
    return cast("str", thing.packs["kbk"].cabal)


# --- switches ------------------------------------------------------------------------------


@api.command("notransfer", pos=merc.POS_SLEEPING)
def do_notransfer(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 2547-2562: refuse what the transfer object spell sends."""
    ch = ctx.ch
    if ch.is_npc():
        return
    if ch.act & NO_TRANSFER:
        ch.act &= ~NO_TRANSFER
        ch.send("You now accept transfered objects.\n")
        return
    ch.act |= NO_TRANSFER
    ch.send("You no longer accept transfered objects.\n")


@api.command("evaluate", pos=merc.POS_DEAD)
def do_evaluation(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 2564-2578: see how hurt one's foe is."""
    ch = ctx.ch
    if ch.is_npc():
        return
    if ch.act & EVALUATION:
        ch.send("You no longer attempt to evaluate your opponent's wounds.\n")
        ch.act &= ~EVALUATION
        return
    ch.send("You now attempt to evaluate your opponent's wounds.\n")
    ch.act |= EVALUATION


# --- quit and save -------------------------------------------------------------------------


@api.command("quit", pos=merc.POS_DEAD, override=True)
def do_quit_new(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 1758-1941 (do_quit_new, not an automatic one): only
    where the law holds; a player under level 10 leaves the limited objects
    behind. Its name is not do_quit: the game's own quits (delete, a ghost's
    light) call ``ch.do_quit``, which stays the engine's, as KBK's call
    do_quit_new with autoq, which asks nothing."""
    ch = ctx.ch
    if ch.is_npc():
        return
    room = cast("Room", ch.in_room)  # Room: one who quits is somewhere (KBK reads ch->in_room)
    if ch.affected_by & AffectFlag.CHARM:
        ch.send("Now why would you want to leave your master?\n")
        return
    if ch.position == merc.POS_FIGHTING:
        ch.send("No way! You are fighting.\n")
        return
    if ch.position < merc.POS_STUNNED:
        ch.send("You're not DEAD yet.\n")
        return
    if state_checks.is_affected(ch, "blackjack") or ch.affected_by & AffectFlag.SLEEP:
        ch.send("You can't quit!\n")
        return
    for name in ("channel", "fortitude"):
        if state_checks.is_affected(ch, name):
            ch.affect_strip(name)
    cabal = _cabal(room)
    if not room.room_flags & RoomFlag.LAW and not cabal and not state_checks.IS_IMMORTAL(ch):
        ch.send("You don't feel safe enough to quit here.\n")
        return
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    if cabal and not state_checks.IS_IMMORTAL(ch) and cabal != cabals.of(ch):
        ch.send("You can't quit out in an enemy Cabal!\n")
        return
    if any(cabals.is_cabal_item(item) for item in (instance.items[number] for number in ch.inventory)):
        handler_game.act("You cannot quit with cabal items in your inventory!", ch, None, None, merc.TO_CHAR)
        return
    cabals.announce(ch, True)
    ch.send("Alas, all good things must come to an end.\n")
    handler_game.act("$n has left the realm.", ch, None, None, merc.TO_ROOM)
    carried = [instance.items[number] for number in ch.inventory]
    line = "%s has quit. [[%d minutes played, %d objects %d limited objects, Room %d]]" % (
        ch.name,
        int(merc.current_time - cast("Pc", ch).logon) // 60,
        len(carried),
        sum(1 for item in carried if cast("int", item.packs["kbk"].limit) > 0),
        room.vnum,
    )
    logger.info(line.replace("[[", "[").replace("]]", "]"))
    handler_game.wiznet(line, ch, None, WizFlag.LOGINS, 0, ch.trust)
    for item in carried:
        if item.vnum == QUIT_TAKES:
            item.extract()
        elif cast("int", item.packs["kbk"].limit) != 0 and ch.level < 10:
            item.extract()
            logger.info("Extracting limited object %d from %s, player level under 10.", item.vnum, ch.name)
    for wch in list(reversed(list(instance.characters.values()))):
        if wch.instance_id not in instance.characters or not wch.is_npc():
            continue
        if cast("Npc", wch).vnum in (MOB_VNUM_DECOY, MOB_VNUM_SHADOW) and game_utils.is_name(ch.name, wch.name):  # Npc: is_npc() above
            handler_game.act("$n crumbles to dust.", wch, None, None, merc.TO_ROOM)
            wch.extract(True)
    cast("Pc", ch).packs["kbk"].quit_by_hand = True  # Pc: is_npc() above. The log of logins: LTYPE_OUT
    _leave(cast("Pc", ch))  # Pc: is_npc() above


def _leave(ch: Pc) -> None:
    """The end of a quit, as the engine's (core do_quit): save, leave and
    close the connection, and every other copy of this character."""
    hooks.logged_out(ch)
    ch.save(logout=True, force=True)
    number = ch.id
    d = cast("TelnetClient | None", ch.desc)  # a character's desc is the TelnetClient it plays on
    ch.extract(True)
    if d is not None:
        comm.close_socket(d)
    for d in merc.descriptor_list[:]:
        other = handler_ch.CH(d)
        if other and getattr(other, "id", None) == number:
            cast("Living", other).extract(True)  # Living: only a Living has an id
            comm.close_socket(d)


@api.command("save", pos=merc.POS_DEAD, override=True)
def do_save(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 1943-1961."""
    ch = ctx.ch
    if ch.is_npc():
        return
    if state_checks.is_affected(ch, "age death"):
        ch.send("You are dead; you cannot be saved.\n")
        return
    ch.send("Saving. Remember that KBK has automatic saving.\n")
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    cast("Pc", ch).save(force=True)  # Pc: is_npc() above


# --- the healer ----------------------------------------------------------------------------

# healer.c 98-109: a word (and its other word) to the spell, its name and its price.
BLESSINGS = (
    (("light",), "cure light", 50),
    (("serious",), "cure serious", 150),
    (("critical",), "cure critical", 250),
    (("heal",), "heal", 500),
    (("blindness",), "cure blindness", 250),
    (("disease",), "cure disease", 550),
    (("poison",), "cure poison", 400),
    (("uncurse", "curse"), "remove curse", 400),
    (("restoration", "restore"), "restoration", 700),
    (("refresh", "moves"), "refresh", 200),
    (("mana", "energize"), "", 400),
)


@api.command("heal", pos=merc.POS_RESTING, override=True)
def do_heal(ctx: api.CommandCtx) -> None:
    """KBK healer.c 38-243: prices in gold, and restoration. One may name
    the object that remove curse is for."""
    ch = ctx.ch
    room = cast("Room", ch.in_room)  # Room: KBK reads ch->in_room
    mob = next(
        (who for who in (instance.characters[number] for number in room.people) if who.is_npc() and who.act & api.ActFlag.HEALER),
        None,
    )
    if mob is None:
        ch.send("You can't do that here.\n")
        return
    if mob.position == merc.POS_SLEEPING:
        ch.send("The healer must be awake to heal you.\n")
        return
    argument, arg = game_utils.read_word(ctx.arg)
    own = _cabal(cast("Npc", mob))  # Npc: a healer is a mob (is_npc() above)
    friend = bool(own) and own == api.pack_module("kbk/lib/cabals_helpers.py").of(ch)
    if own and not friend:
        mob.do_say("I do not heal intruders in my cabal!")
        return
    if not arg and friend:
        mob.do_say("Hail, friend. I offer you the following supplications to aid you in the cause: ")
        ch.send("  Light       :  Cure light wounds      25  gold\n")
        ch.send("  Serious     :  Cure serious wounds    75  gold\n")
        ch.send("  Critic      :  Cure critical wounds   125 gold\n")
        ch.send("  Heal        :  Healing spell          250 gold\n")
        ch.send("  Blind       :  Cure blindness         125 gold\n")
        ch.send("  Disease     :  Cure disease           275 gold\n")
        ch.send("  Poison      :  Cure poison            200 gold\n")
        ch.send("  Uncurse     :  Remove curse           200 gold\n")
        ch.send("  Restoration :  Restoration            350 gold\n")
        ch.send("  Refresh     :  Restore movement       100 gold\n")
        ch.send("  Mana        :  Restore mana           200 gold\n")
        ch.send(" Type heal <type> to be healed.\n")
        return
    if not arg:
        mob.do_say("I offer you the following supplications: ")
        ch.send("  Light       :  Cure light wounds      50  gold\n")
        ch.send("  Serious     :  Cure serious wounds    150 gold\n")
        ch.send("  Critic      :  Cure critical wounds   250 gold\n")
        ch.send("  Heal        :  Healing spell          500 gold\n")
        ch.send("  Blind       :  Cure blindness         250 gold\n")
        ch.send("  Disease     :  Cure disease           550 gold\n")
        ch.send("  Poison      :  Cure poison            400 gold\n")
        ch.send("  Uncurse     :  Remove curse           400 gold\n")
        ch.send("  Restoration :  Restoration            700 gold\n")
        ch.send("  Refresh     :  Restore movement       200 gold\n")
        ch.send("  Mana        :  Restore mana           400 gold\n")
        ch.send(" Type heal <type> to be healed.\n")
        return
    chosen = next(((spell, cost) for words, spell, cost in BLESSINGS if any(word.startswith(arg) for word in words)), None)
    if chosen is None:
        mob.do_say("I don't offer that blessing. Type HEAL for a list of supplications.")
        return
    spell, cost = chosen
    if spell == "remove curse":
        _rest, word = game_utils.read_word(argument)
        if word and ch.get_item_wear(word) is None and ch.get_item_carry(word, ch) is None:
            ch.send("You don't have that.\n")
            return
    fun = cast("SpellFun | None", getattr(const.skill_table.get(spell), "spell_fun", None)) if spell else None
    if spell and not fun:  # every blessing's spell has its code; a guard, as KBK has none
        ch.send("The healer cannot give %s yet: that spell is not here.\n" % spell)
        return
    if friend:
        cost = game_utils.c_div(cost, 2)
    if mob.vnum == NEWBIE_HEALER:  # ty: ignore[missing-attribute] a healer is a mob (is_npc() above), and a mob has its vnum
        cost = game_utils.c_div(cost, 4)
    if cost > ch.gold:
        mob.do_say("I'm afraid you don't have enough gold for that.")
        return
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    ch.gold -= min(ch.gold, cost)  # KBK handler.c deduct_cost: gold only
    handler_game.act("$n closes $s eyes for a moment and nods at $N.", mob, None, ch, merc.TO_NOTVICT)
    handler_game.act("$n closes $s eyes for a moment and nods at you.", mob, None, ch, merc.TO_VICT)
    if not spell:
        ch.mana += game_utils.dice(4, 8) + game_utils.c_div(mob.level, 3)
        ch.mana = min(ch.mana, ch.max_mana)
        ch.send("A warm glow passes through you.\n")
        return
    cast("SpellFun", fun)(spell, mob.level, mob, ch, merc.TARGET_CHAR)  # SpellFun: tested above
    _visible(ch)


def _visible(ch: Living) -> None:
    """KBK act_move.c do_visible 2378-2387: out of every way of hiding."""
    if state_checks.is_affected(ch, "earthfade"):
        ch.affect_strip("earthfade")
        handler_game.act("$n slowly emerges from the ground.", ch, None, None, merc.TO_ROOM)
        ch.send("You slowly emerge from the ground.\n")
        state_checks.WAIT_STATE(ch, 8)
    camouflage = api.flag(api.AffectFlag, "camouflage", 1 << 30)
    if ch.affected_by & camouflage:
        ch.affected_by &= ~camouflage
        handler_game.act("$n steps out from their cover.", ch, None, None, merc.TO_ROOM)
        ch.send("You step out from your cover.\n")
    if ch.affected_by & AffectFlag.HIDE:
        ch.affected_by &= ~AffectFlag.HIDE
        handler_game.act("$n steps out of the shadows.", ch, None, None, merc.TO_ROOM)
        ch.send("You step out of the shadows.\n")
    if ch.affected_by & AffectFlag.INVISIBLE:
        ch.affect_strip("invis")
        ch.affect_strip("mass invis")
        ch.affected_by &= ~AffectFlag.INVISIBLE
        handler_game.act("$n fades into existence.\n", ch, None, None, merc.TO_ROOM)
        ch.send("You fade into existence.\n")
    if ch.race.name not in ("elf", "svirfnebli", "dark-elf") and ch.affected_by & AffectFlag.SNEAK:  # KBK's races 3, 4 and 5
        ch.affect_strip("sneak")
        ch.affected_by &= ~AffectFlag.SNEAK
        ch.send("You trample around loudly again.\n")
    if state_checks.is_affected(ch, "duo dimension"):
        ch.affect_strip("duo dimension")
        handler_game.act("$n pops back into existence.", ch, None, None, merc.TO_ROOM)
        ch.send("You step back into three dimensions.\n")
        state_checks.WAIT_STATE(ch, 2)


# --- notes ---------------------------------------------------------------------------------


def _note_is_to(ch: Living, note: notes.Note) -> bool:
    """KBK note.c is_note_to 128-149: by is_name, with heroimm and no clan
    (the cabal's name is left out: no cabals here yet)."""
    return (
        ch.name.lower() == note.sender.lower()
        or game_utils.is_name("all", note.to_list)
        or (state_checks.IS_IMMORTAL(ch) and game_utils.is_name("immortal", note.to_list))
        or (bool(ch.act & HEROIMM) and game_utils.is_name("heroimm", note.to_list))
        or game_utils.is_name(ch.name, note.to_list)
    )


def _unread(ch: Living, kind: str) -> int:
    """KBK note.c count_spool and hide_note 48-67, 171-209."""
    last = cast("int", getattr(ch, notes._LAST_READ_ATTR[kind]))
    return sum(
        1
        for note in notes.boards[kind]
        if note.date_stamp > last and ch.name.lower() != note.sender.lower() and _note_is_to(ch, note)
    )


@api.command("unread", pos=merc.POS_SLEEPING, override=True)
def do_unread(ctx: api.CommandCtx) -> None:
    """KBK note.c 69-94: notes, then changes."""
    ch = ctx.ch
    if ch.is_npc():
        return
    found = False
    count = _unread(ch, notes.NOTE_NOTE)
    if count > 0:
        found = True
        ch.send("\nYou have %d new note%s waiting.\n" % (count, "s" if count > 1 else ""))
    count = _unread(ch, notes.NOTE_CHANGES)
    if count > 0:
        found = True
        ch.send("\nThere %s %d change%s waiting to be read.\n" % ("are" if count > 1 else "is", count, "s" if count > 1 else ""))
    if not found:
        ch.send("You have no unread notes.\n")


# --- rename --------------------------------------------------------------------------------


@api.command("rename", pos=merc.POS_DEAD, level=55, log=merc.LOG_ALWAYS, show=0)
def do_rename(ctx: api.CommandCtx) -> None:
    """KBK comm.c 3280-3377: a player who is on gets a new name, and its
    pfile moves to it."""
    ch = ctx.ch
    argument, old_name = game_utils.read_word(ctx.arg)
    _rest, new_name = game_utils.read_word(argument)
    if not old_name:
        ch.send("Rename who?\n")
        return
    victim = ch.get_char_world(old_name)
    if victim is None:
        ch.send("There is no such a person online.\n")
        return
    if victim.is_npc():
        ch.send("You cannot use Rename on NPCs.\n")
        return
    if victim is not ch and victim.trust >= ch.trust:
        ch.send("You failed.\n")
        return
    if victim.desc is None or not victim.desc.is_connected(nanny.con_playing):
        ch.send("They are link-dead.\n")
        return
    if not new_name:
        ch.send("Rename to what new name?\n")
        return
    if not nanny.check_parse_name(new_name):
        ch.send("That new name is illegal..\n")
        return
    if os.path.isdir(handler_pc.pfile_dir(new_name)):
        ch.send("A player with that name already exists.\n")
        return
    if ch.get_char_world(new_name):
        ch.send("A player with the name you specified already exists.\n")
        return
    player = cast("Pc", victim)  # Pc: is_npc() above
    player.save(force=True)
    old = player.name
    player.name = new_name.capitalize()
    player.save(force=True)
    handler_pc.retire_pfile(old)
    ch.send("Character renamed.\n")
    victim.position = merc.POS_STANDING
    handler_game.act("$n has renamed you to $N!", ch, None, victim, merc.TO_VICT)


@api.command("renam", pos=merc.POS_DEAD, level=55, log=merc.LOG_ALWAYS, show=0, before="rename")
def do_renam(ctx: api.CommandCtx) -> None:
    """KBK comm.c 3379-3389."""
    ctx.ch.send("If you want to RENAME an existing player your must type rename in full.\n")
    ctx.ch.send("rename <current name> <new name>\n")

