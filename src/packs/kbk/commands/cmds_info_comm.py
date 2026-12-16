"""KBK's channels and talk (KBK act_comm.c): say, whisper, tell, reply, yell,
emote, pmote, gtell, the channels (auction, question, answer, globaltalk,
immtalk, builder, pray), and their switches.

Each takes the place of stock's command of the same name where KBK has one.
KBK's colour codes and its PLR_COLOR branches are left out: the text is the
same without them. KBK's ``$f`` and ``$F`` (a character's own name, which
no disguise hides: comm.c act_new 3142-3147) are filled in here before act
reads the rest.

Left out, as no part of KBK has it here yet: a room's speech prog (the
engine has none).
"""

from __future__ import annotations

import time
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, instance, merc, state_checks
from rom24.flags import AffectFlag, CommFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.const import Guild
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK merc.h; the same names and bits as flags/cmds_info_flags.py and
# flags/cmds_info_comm_flags.py (flags.flag gives the flag back).
HEROIMM = api.flag(api.PlrFlag, "heroimm", 1 << 12)
IMMORTAL = api.flag(api.CommFlag, "immortal", 1 << 18)
BUILDER = api.flag(api.CommFlag, "builder", 1 << 23)
ALL_CABALS = api.flag(api.CommFlag, "all_cabals", 1 << 26)
NOGLOBAL = api.flag(api.CommFlag, "noglobal", 1 << 27)

MOB_VNUM_DECOY = 2916  # KBK merc.h 851

# What stops a character's mouth, and what it hears then (KBK act_comm.c).
SILENCE = ("silence", "You cannot find the words within you.")
TIGERCLAW = ("tigerclaw", "Your throat constricts too painfully.")
GAG = ("gag", "You find difficultly talking.")
CLOAK = "cloak"  # KBK's gsn_cloak_form


def stopped(ch: Living, *checks: tuple[str, str]) -> bool:
    """The first of ``checks`` (an affect and what it tells) that ``ch`` has
    stops it, in KBK's order for each command."""
    for name, told in checks:
        if state_checks.is_affected(ch, name):
            ch.send(told + "\n")
            return True
    return False


def garble(ch: Living, text: str) -> str:
    """KBK act_comm.c 799-826: under garble, each letter becomes a random one
    of its case (a draw for each letter)."""
    if not state_checks.is_affected(ch, "garble"):
        return text
    out = []
    for letter in text:
        if "A" <= letter <= "Z":
            out.append(chr(game_utils.number_range(65, 90)))
        elif "a" <= letter <= "z":
            out.append(chr(game_utils.number_range(97, 122)))
        else:
            out.append(letter)
    return "".join(out)


def upstring(text: str) -> str:
    """KBK act_comm.c 845-857: C's UPPER on each letter."""
    return "".join(letter.upper() if "a" <= letter <= "z" else letter for letter in text)


def timestamp() -> str:
    """KBK act_wiz.c 8118-8123: strftime "%l:%M%P", as " 1:05pm"."""
    now = time.localtime(merc.current_time)
    return "%2d:%02d%s" % ((now.tm_hour + 11) % 12 + 1, now.tm_min, "pm" if now.tm_hour >= 12 else "am")


def own_name(ch: Living) -> str:
    """KBK's original_name: one's own name, as typed."""
    return terminal.as_typed(ch.true_name)


def names(fmt: str, ch: Living, victim: Living | None = None) -> str:
    """KBK act_new's $f and $F: ``ch``'s and ``victim``'s own names."""
    fmt = fmt.replace("$f", own_name(ch))
    return fmt.replace("$F", own_name(victim)) if victim is not None else fmt


def original(ch: Living) -> Living:
    """``d->original ? d->original : d->character``: who plays ``ch``."""
    d = ch.desc
    return cast("Living", d.original) if d is not None and d.original else ch  # Living: a switched immortal's own character


def in_room(ch: Living) -> Room:
    return cast("Room", ch.in_room)  # Room: one who talks is somewhere (KBK reads ch->in_room)


def is_same_group(ach: Living | None, bch: Living | None) -> bool:
    """KBK act_comm.c 2448-2469: a mob that follows one who follows a leader
    counts in the leader's group."""
    if ach is None or bch is None:
        return False
    return _head(ach) is _head(bch)


def _head(ch: Living) -> Living:
    if ch.leader is None:
        return ch
    leader = instance.characters.get(ch.leader, ch)
    if ch.is_npc() and leader.leader is not None:
        return instance.characters.get(leader.leader, leader)
    return leader


# --- the room ----------------------------------------------------------------------------


@api.command("say", pos=merc.POS_RESTING, aliases=("'",), override=True)
def do_say(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 859-953."""
    ch, argument = ctx.ch, ctx.arg
    if not argument:
        ch.send("Say what?\n")
        return
    if stopped(ch, SILENCE, TIGERCLAW, GAG):
        return
    argument = garble(ch, argument)
    if state_checks.is_affected(ch, "deafen"):
        do_yell(api.CommandCtx(ch, argument))
        return
    room = in_room(ch)
    for victim in [instance.characters[number] for number in room.people]:
        if not state_checks.IS_AWAKE(victim):
            continue
        if state_checks.is_affected(victim, "shock sphere") or (
            not state_checks.IS_IMMORTAL(ch) and state_checks.is_affected(victim, "deafen")
        ):
            handler_game.act("$n says something you can't quite hear.", ch, None, victim, merc.TO_VICT)
        elif (
            (state_checks.IS_IMMORTAL(victim) or api.pack_module("kbk/lib/cabals_helpers.py").of(victim) == "ancient")
            and victim is not ch
            and state_checks.is_affected(ch, CLOAK)
        ):
            victim.send("A %s [[%s]] says '%s'\n" % (terminal.as_typed(ch.name), own_name(ch), terminal.as_typed(argument)))
        else:
            handler_game.act("$n says '$t'", ch, argument, victim, merc.TO_VICT)
    handler_game.act("You say '$T'", ch, None, argument, merc.TO_CHAR)
    for number in room.people[:]:
        mob = instance.characters.get(number)
        if mob is not None and mob is not ch and mob.is_npc():
            api.prog_triggers.fire_speech(cast("Npc", mob), ch, argument, room)  # Npc: is_npc() above
    api.pack_module("kbk/lib/cabals_helpers.py").report_cabal_items(ch, argument)
    api.pack_module("kbk/commands/cabals_morecabal_empire.py").check_bloodoath(ch, argument)
    for number in (*ch.inventory, *room.items):
        item = instance.items.get(number)
        if item is not None:
            api.prog_triggers.fire_object("speech", item, ch, argument)


@api.command("whisper", pos=merc.POS_RESTING, aliases=("[",))
def do_whisper(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 955-1022. Only a player needs words; all in the room
    who are awake hear it."""
    ch, argument = ctx.ch, ctx.arg
    if not ch.is_npc() and not argument:
        ch.send("Whisper what?\n")
        return
    if stopped(ch, SILENCE, TIGERCLAW, GAG):
        return
    argument = garble(ch, argument)
    if state_checks.is_affected(ch, "deafen"):
        do_yell(api.CommandCtx(ch, argument))
        return
    for victim in [instance.characters[number] for number in in_room(ch).people]:
        if not state_checks.IS_AWAKE(victim):
            continue
        if state_checks.is_affected(victim, "shock sphere") or (
            not state_checks.IS_IMMORTAL(ch) and state_checks.is_affected(victim, "deafen")
        ):
            handler_game.act("$n says something you can't quite hear.", ch, None, victim, merc.TO_VICT)
        elif state_checks.IS_IMMORTAL(victim) and state_checks.is_affected(ch, CLOAK):
            victim.send("A %s [[%s]] whispers '%s'\n" % (terminal.as_typed(ch.name), own_name(ch), terminal.as_typed(argument)))
        else:
            handler_game.act("$n whispers '$t'", ch, argument, victim, merc.TO_VICT)
    handler_game.act("You whisper '$T'", ch, None, argument, merc.TO_CHAR)


@api.command("emote", pos=merc.POS_RESTING, override=True)
def do_emote(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 1416-1453. KBK converts an immortal's colour codes
    here; the engine's colour pass does that for all."""
    ch, argument = ctx.ch, ctx.arg
    if not ch.is_npc() and ch.comm & CommFlag.NOEMOTE:
        ch.send("You can't show your emotions.\n")
        return
    if stopped(ch, GAG):
        return
    if not argument:
        ch.send("Emote what?\n")
        return
    argument = garble(ch, argument)
    handler_game.act("$n $T", ch, None, argument, merc.TO_ROOM)
    handler_game.act("$n $T", ch, None, argument, merc.TO_CHAR)


api.register(",", do_emote, pos=merc.POS_RESTING, show=0, override=True)


def _pmote_splice(argument: str, name: str, matches: int) -> tuple[str | None, int]:
    """KBK act_comm.c 1488-1541 (stock's): the first ``name`` in
    ``argument`` becomes "you", and "'s" after it "r". ``matches`` lasts the
    whole command, as in C. None: the name is not there."""
    at = argument.find(name)
    if at == -1:
        return None, matches
    size, temp, last, held = len(name), argument[:at], "", 0
    for letter in argument[at:]:
        if letter == "'" and matches == size:
            temp += "r"
            continue
        if letter == "s" and matches == size:
            matches = 0
            continue
        if matches == size:
            matches = 0
        if held < size and letter == name[held]:
            matches += 1
            held += 1
            if matches == size:
                temp, last, held = temp + "you", "", 0
                continue
            last += letter
            continue
        matches = 0
        temp, last, held = temp + last + letter, "", 0
    return temp, matches


@api.command("pmote", pos=merc.POS_RESTING, override=True)
def do_pmote(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 1455-1549. KBK garbles the text again for each
    listener, before and after it is spliced."""
    ch, argument = ctx.ch, ctx.arg
    if not ch.is_npc() and ch.comm & CommFlag.NOEMOTE:
        ch.send("You can't show your emotions.\n")
        return
    if stopped(ch, GAG):
        return
    if not argument:
        ch.send("Emote what?\n")
        return
    argument = garble(ch, argument)
    handler_game.act("$n $t", ch, argument, None, merc.TO_CHAR)
    matches = 0
    for vch in [instance.characters[number] for number in in_room(ch).people]:
        if vch.desc is None or vch is ch:
            continue
        argument = garble(ch, argument)
        temp, matches = _pmote_splice(argument, vch.name, matches)
        if temp is None:
            handler_game.act("$N $t", vch, argument, ch, merc.TO_CHAR)
            continue
        argument = garble(ch, argument)
        handler_game.act("$N $t", vch, temp, ch, merc.TO_CHAR)


# --- to one ------------------------------------------------------------------------------


def _store(ch: Living, victim: Living, argument: str) -> None:
    """A tell for one who is away: it waits in the buffer."""
    buf = "%s tells you '%s'\n" % (terminal.as_typed(state_checks.PERS(ch, victim)), terminal.as_typed(argument))
    cast("Pc", victim).buffer.add(buf[:1].upper() + buf[1:])  # Pc: the callers test not is_npc()


def _told(ch: Living, victim: Living, argument: str) -> None:
    """The end of KBK's do_tell and do_reply (act_comm.c 1182-1192, 1282-1292)."""
    argument = garble(ch, argument)
    if state_checks.is_affected(ch, "deafen"):
        argument = upstring(argument)
    if state_checks.IS_IMMORTAL(ch):
        handler_game.act(names("You tell $F '$t'", ch, victim), ch, argument, victim, merc.TO_CHAR)
    else:
        handler_game.act("You tell $N '$t'", ch, argument, victim, merc.TO_CHAR)
    fmt = names("$f tells you '$t'", ch) if state_checks.IS_IMMORTAL(victim) else "$n tells you '$t'"
    handler_game.act(fmt, ch, argument, victim, merc.TO_VICT, merc.POS_DEAD)
    victim.reply = ch


def _tell_target(ch: Living, word: str) -> Living | None:
    """KBK act_comm.c 1117-1130: the Nth one in the game of that name whom
    ``ch`` sees, but a decoy. An immortal finds one by its own name."""
    state = api.pack_module("kbk/lib/state.py")
    number, arg = game_utils.number_argument(word)
    count = 0
    for victim in cast("list[Living]", state.characters()):
        if game_utils.is_name(victim.name, arg) and victim.is_npc() and cast("Npc", victim).vnum == MOB_VNUM_DECOY:  # Npc: is_npc() first
            continue
        if victim.in_room is None or not game_utils.is_name(arg, victim.name) or not ch.can_see(victim):
            continue
        count += 1
        if count == number:
            return victim
    return None


@api.command("tell", pos=merc.POS_RESTING, override=True)
def do_tell(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 1065-1195. Unlike stock, a tell to one who is AFK goes
    through."""
    ch = ctx.ch
    if stopped(ch, SILENCE, TIGERCLAW, GAG):
        return
    if ch.comm & CommFlag.NOTELL or ch.comm & CommFlag.DEAF:
        ch.send("Your message didn't get through.\n")
        return
    if ch.comm & CommFlag.QUIET:
        ch.send("You must turn off quiet mode first.\n")
        return
    argument, arg = game_utils.read_word(ctx.arg)
    if not arg or not argument:
        ch.send("Tell whom what?\n")
        return
    victim = _tell_target(ch, arg)
    if victim is None or (victim.is_npc() and victim.in_room is not ch.in_room):
        ch.send("They aren't here.\n")
        return
    if victim.desc is None and not victim.is_npc():
        handler_game.act("$N seems to have lost consciousness...try again later.", ch, None, victim, merc.TO_CHAR)
        _store(ch, victim, argument)
        return
    if not state_checks.IS_IMMORTAL(ch) and state_checks.is_affected(victim, "deafen"):
        handler_game.act("$E can't hear you.", ch, None, victim, merc.TO_CHAR)
        return
    if not (state_checks.IS_IMMORTAL(ch) and ch.level > merc.LEVEL_IMMORTAL) and not state_checks.IS_AWAKE(victim):
        handler_game.act("$E can't hear you.", ch, None, victim, merc.TO_CHAR)
        return
    if state_checks.is_affected(victim, "shock sphere"):
        handler_game.act("$E can't hear you.", ch, None, victim, merc.TO_CHAR)
        return
    if (victim.comm & CommFlag.QUIET or victim.comm & CommFlag.DEAF) and not state_checks.IS_IMMORTAL(ch):
        handler_game.act("$E is not receiving tells.", ch, None, victim, merc.TO_CHAR)
        return
    _told(ch, victim, argument)


@api.command("reply", pos=merc.POS_RESTING, override=True)
def do_reply(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 1197-1294."""
    ch, argument = ctx.ch, ctx.arg
    if ch.comm & CommFlag.NOTELL:
        ch.send("Your message didn't get through.\n")
        return
    if stopped(ch, TIGERCLAW, GAG):
        return
    if not ch.reply:
        ch.send("They aren't here.\n")
        return
    victim = cast("Living", ch.reply)  # Living: the test above returned for 0 and None
    if victim.desc is None and not victim.is_npc():
        handler_game.act("$N seems to have misplaced $S link...try again later.", ch, None, victim, merc.TO_CHAR)
        _store(ch, victim, argument)
        return
    if not state_checks.IS_IMMORTAL(ch) and not state_checks.IS_AWAKE(victim):
        handler_game.act("$E can't hear you.", ch, None, victim, merc.TO_CHAR)
        return
    if not state_checks.IS_IMMORTAL(ch) and state_checks.is_affected(victim, "deafen"):
        handler_game.act("$E can't hear you.", ch, None, victim, merc.TO_CHAR)
        return
    if (
        (victim.comm & CommFlag.QUIET or victim.comm & CommFlag.DEAF)
        and not state_checks.IS_IMMORTAL(ch)
        and not state_checks.IS_IMMORTAL(victim)
    ):
        handler_game.act("$E is not receiving tells.", ch, None, victim, merc.TO_CHAR, merc.POS_DEAD)
        return
    if not state_checks.IS_IMMORTAL(victim) and not state_checks.IS_AWAKE(ch):
        ch.send("In your dreams, or what?\n")
        return
    if victim.comm & CommFlag.AFK:
        if victim.is_npc():
            handler_game.act("$E is AFK, and not receiving tells.", ch, None, victim, merc.TO_CHAR, merc.POS_DEAD)
            return
        handler_game.act(
            "$E is AFK, but your tell will go through when $E returns.", ch, None, victim, merc.TO_CHAR, merc.POS_DEAD
        )
        _store(ch, victim, argument)
        return
    _told(ch, victim, argument)


# --- the area ----------------------------------------------------------------------------


@api.command("yell", pos=merc.POS_RESTING, override=True)
def do_yell(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 1296-1356: all in the area who are not quiet hear it."""
    state = api.pack_module("kbk/lib/state.py")
    ch, argument = ctx.ch, ctx.arg
    if stopped(ch, TIGERCLAW, SILENCE, GAG):
        return
    if ch.comm & CommFlag.NOSHOUT:
        ch.send("You can't yell.\n")
        return
    if not argument:
        ch.send("Yell what?\n")
        return
    argument = garble(ch, argument)
    if state_checks.is_affected(ch, "deafen"):
        argument = upstring(argument)
    handler_game.act("You yell '$t'", ch, argument, None, merc.TO_CHAR)
    area = in_room(ch).area
    for victim in state.playing():
        if victim is ch or victim.in_room is None or victim.in_room.area != area or victim.comm & CommFlag.QUIET:
            continue
        if state_checks.is_affected(victim, "shock sphere"):
            continue
        if state_checks.IS_IMMORTAL(victim) and state_checks.is_affected(ch, CLOAK):
            victim.send("A %s [[%s]] yells '%s'\n" % (terminal.as_typed(ch.name), own_name(ch), terminal.as_typed(argument)))
        else:
            handler_game.act("$n yells '$t'", ch, argument, victim, merc.TO_VICT)


def _area_channel(ch: Living, argument: str, verb: str, mute: tuple[str, str], off: CommFlag, min_pos: int) -> None:
    """KBK's auction, question and answer, sent: to all who play in the area
    and have the channel on and are not quiet. Auction reads where the one
    who plays is (a switched immortal's own body); the others, where its
    character is."""
    state = api.pack_module("kbk/lib/state.py")
    if ch.comm & CommFlag.QUIET:
        ch.send("You must turn off quiet mode first.\n")
        return
    if ch.comm & CommFlag.NOCHANNELS:
        ch.send("The gods have revoked your channel priviliges.\n")
        return
    if stopped(ch, mute, GAG):
        return
    argument = garble(ch, argument)
    ch.comm &= ~off
    ch.send("You %s '%s'\n" % (verb, terminal.as_typed(argument)))
    area = in_room(ch).area
    for victim in state.playing():
        listener = original(victim)
        where = listener if verb == "auction" else victim
        if victim is ch or cast("Room", where.in_room).area != area:  # Room: a playing character is in a room (KBK reads it)
            continue
        if listener.comm & off or listener.comm & CommFlag.QUIET:
            continue
        handler_game.act("$n %ss '$t'" % verb, ch, argument, victim, merc.TO_VICT, min_pos)


def _switch(ch: Living, off: CommFlag, name: str) -> None:
    """A channel's switch: "<name> channel is now ON." or OFF."""
    if ch.comm & off:
        ch.send("%s channel is now ON.\n" % name)
        ch.comm &= ~off
    else:
        ch.send("%s channel is now OFF.\n" % name)
        ch.comm |= off


@api.command("auction", pos=merc.POS_RESTING, override=True)
def do_auction(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 299-370: in the area only."""
    if not ctx.arg:
        _switch(ctx.ch, CommFlag.NOAUCTION, "Auction")
    else:
        _area_channel(ctx.ch, ctx.arg, "auction", SILENCE, CommFlag.NOAUCTION, merc.POS_DEAD)


@api.command("question", pos=merc.POS_RESTING, override=True)
def do_question(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 373-446: in the area only."""
    if not ctx.arg:
        _switch(ctx.ch, CommFlag.NOQUESTION, "Q/A")
    else:
        _area_channel(ctx.ch, ctx.arg, "question", TIGERCLAW, CommFlag.NOQUESTION, merc.POS_SLEEPING)


@api.command("answer", pos=merc.POS_RESTING, override=True)
def do_answer(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 449-521: in the area only."""
    if not ctx.arg:
        _switch(ctx.ch, CommFlag.NOQUESTION, "Q/A")
    else:
        _area_channel(ctx.ch, ctx.arg, "answer", TIGERCLAW, CommFlag.NOQUESTION, merc.POS_SLEEPING)


# --- the world ---------------------------------------------------------------------------


@api.command("globaltalk", pos=merc.POS_SLEEPING, aliases=("gl",))
def do_globaltalk(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 183-247."""
    state = api.pack_module("kbk/lib/state.py")
    ch, argument = ctx.ch, ctx.arg
    if not argument:
        if ch.comm & NOGLOBAL:
            ch.send("Global talk channel is now ON.\n")
            ch.comm &= ~NOGLOBAL
        else:
            ch.send("Global talk channel is now OFF.\n")
            ch.comm |= NOGLOBAL
        return
    if ch.comm & CommFlag.NOCHANNELS:
        ch.send("The gods have revoked your channel priviliges. Haha.\n")
        return
    if stopped(ch, SILENCE, TIGERCLAW, ("gag", "That won't work with a gag in your mouth.")):
        return
    argument = garble(ch, argument)
    ch.comm &= ~NOGLOBAL
    handler_game.act("(GLOBAL) $n: $t", ch, argument, None, merc.TO_CHAR, merc.POS_DEAD)
    for victim in state.playing():
        if victim is not ch and not victim.comm & NOGLOBAL:
            if state_checks.IS_IMMORTAL(victim) and ch.name.lower() != ch.true_name.lower():
                victim.send(
                    "(GLOBAL) %s (%s): %s\n" % (terminal.as_typed(ch.name), own_name(ch), terminal.as_typed(argument))
                )
            else:
                handler_game.act("(GLOBAL) $n: $t", ch, argument, victim, merc.TO_VICT, merc.POS_DEAD)


@api.command("pray", pos=merc.POS_SLEEPING, log=merc.LOG_ALWAYS)
def do_pray(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 1024-1063: to the gods of level 53 and up."""
    state = api.pack_module("kbk/lib/state.py")
    ch, argument = ctx.ch, ctx.arg
    if not argument:
        ch.send("Pray what?\n")
        return
    if ch.comm & CommFlag.NOCHANNELS:
        ch.send("You can't pray.\n")
        return
    state.wait_state(ch, 10)
    ch.send("You pray to the heavens!\n")
    for victim in state.playing():
        god = original(victim)
        if victim is ch or god.comm & CommFlag.SHOUTSOFF or god.comm & CommFlag.QUIET or god.level < 53:
            continue
        victim.send(
            "%s : %s [[%d]] is PRAYing for: %s\n"
            % (timestamp(), own_name(ch), in_room(ch).vnum, terminal.as_typed(argument))
        )


@api.command("immtalk", pos=merc.POS_DEAD, aliases=(":",), override=True)
def do_immtalk(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 620-716. Heroes with KBK's heroimm and those given
    COMM_IMMORTAL hear it too. A first word that is a level from 51 to one's
    trust keeps the line from those below it."""
    state = api.pack_module("kbk/lib/state.py")
    ch, argument = ctx.ch, ctx.arg
    trust = ch.trust
    if trust < 52 and not ch.comm & IMMORTAL and not _heroimm(ch):
        ch.send("Huh?\n")
        return
    if not argument:
        if ch.comm & CommFlag.NOWIZ:
            ch.send("Immortal channel is now ON\n")
            ch.comm &= ~CommFlag.NOWIZ
        else:
            ch.send("Immortal channel is now OFF\n")
            ch.comm |= CommFlag.NOWIZ
        return
    said = argument
    rest, arg1 = game_utils.read_word(argument)
    if not arg1:
        ch.send("Syntax: immtalk <level?> <message>\n")
        return
    level = merc.LEVEL_HERO
    if arg1.isdigit():
        level = int(arg1)
        if level > trust or level < merc.LEVEL_HERO:
            level = merc.LEVEL_HERO
        else:
            said = rest
    if not said:
        ch.send("Syntax: immtalk <level?> <message>\n")
        return
    said = terminal.as_typed(said)
    if level > merc.LEVEL_HERO:
        tail = " (%s) [[%d]]: %s" % (timestamp(), level, said)
    else:
        tail = " (%s): %s" % (timestamp(), said)
    ch.comm &= ~CommFlag.NOWIZ
    line = "[[IMM]] %s%s\n" % (own_name(ch), tail)
    ch.send(line)
    for wch in state.characters():
        if (wch.is_npc() and wch.desc is None) or wch is ch:
            continue
        switched = wch.is_npc() and wch.desc is not None and wch.desc.original is not None
        if not (
            state_checks.IS_IMMORTAL(wch)
            or wch.comm & IMMORTAL
            or _heroimm(wch)
            or (switched and state_checks.IS_IMMORTAL(wch.desc.original))
        ):
            continue
        if level > wch.trust:
            continue
        wch.send(line)


def _heroimm(ch: Living) -> bool:
    """IS_HEROIMM: the bit of PLR_HEROIMM in act, a mob's too (KBK merc.h 3252)."""
    return bool(int(ch.act) & int(HEROIMM))


@api.command("builder", pos=merc.POS_SLEEPING, show=0, aliases=("bd",))
def do_builder(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 719-751: for those with COMM_BUILDER."""
    state = api.pack_module("kbk/lib/state.py")
    ch, argument = ctx.ch, ctx.arg
    if not ch.comm & BUILDER:
        ch.send("Huh?\n")
        return
    if not argument:
        return
    handler_game.act("[[BUILDER]] $n: $t", ch, argument, None, merc.TO_CHAR, merc.POS_DEAD)
    for wch in state.characters():
        if not wch.is_npc() and wch.comm & BUILDER:
            handler_game.act("[[BUILDER]] $n: $t", ch, argument, wch, merc.TO_VICT, merc.POS_DEAD)


@api.command("cb", pos=merc.POS_SLEEPING)
def do_cb(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 524-603, the cabal channel (lib/cabals_helpers.py). A
    member hears it, those with all_cabals, and one who eavesdrops on the
    speaker's cabal (KBK keeps the cabal's number in ``eavesdrop``). A
    ghost has no part in cabals."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, argument = ctx.ch, ctx.arg
    cabal = cabals.of(ch)
    if not cabal or cabals.row(cabal).independent:
        ch.send("You aren't in a cabal.\n")
        return
    if cabals.ghost_refused(ch):
        return
    nocabal = state.flag(CommFlag, "nocabal")
    if not argument:
        if ch.comm & nocabal:
            ch.send("Cabal channel is now ON\n")
            ch.comm &= ~nocabal
        else:
            ch.send("Cabal channel is now OFF\n")
            ch.comm |= nocabal
        return
    if stopped(ch, SILENCE, TIGERCLAW, GAG):
        return
    # The engine gives every mob NOCHANNELS (stock db.c create_mobile); KBK's
    # create_mobile does not, and its cabal guardians speak here.
    if ch.comm & CommFlag.NOCHANNELS and not ch.is_npc():
        ch.send("The gods have revoked your channel priviliges.\n")
        return
    argument = garble(ch, argument)
    if state_checks.is_affected(ch, "deafen"):
        argument = upstring(argument)
    ch.comm &= ~nocabal
    who = terminal.as_typed(cabals.row(cabal).who_name)
    speaker = terminal.as_typed(cast("Npc", ch).short_descr) if ch.is_npc() else own_name(ch)
    said = terminal.as_typed(argument)
    if not state_checks.IS_IMMORTAL(ch):
        ch.send("%s%s: %s\n" % (who, speaker, said))
    else:
        ch.send("%s%s (%s): %s\n" % (who, speaker, timestamp(), said))
    for other in state.playing():
        if other is ch:
            continue
        hears = cabals.same(ch, other) and not other.comm & nocabal
        hears = hears or bool(other.comm & ALL_CABALS)
        eavesdrop = state.char(other).eavesdrop
        hears = hears or (eavesdrop != 0 and eavesdrop == cabals.number(cabal))
        if not hears:
            continue
        name = own_name(ch) if not ch.is_npc() and other.can_see(ch) else terminal.as_typed(state_checks.PERS(ch, other))
        if not state_checks.IS_IMMORTAL(other):
            other.send("%s%s: %s\n" % (who, name, said))
        else:
            other.send("%s%s (%s): %s\n" % (who, name, timestamp(), said))


@api.command("allcabals", pos=merc.POS_DEAD, level=53)
def do_global(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 605-618 (do_global): hear every cabal's channel."""
    ch = ctx.ch
    if ch.comm & ALL_CABALS:
        ch.send("You will no longer hear all Cabal channels.\n")
        ch.comm &= ~ALL_CABALS
    else:
        ch.send("You will now hear all Cabal channels.\n")
        ch.comm |= ALL_CABALS


@api.command("channels", pos=merc.POS_DEAD, override=True)
def do_channels(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 103-181. KBK's PAGELEN is 0: any scroll is told."""
    ch = ctx.ch

    def row(name: str, on: bool) -> None:
        ch.send("%-15s%s\n" % (name, "ON" if on else "OFF"))

    ch.send("CHANNEL        STATUS\n")
    ch.send("---------------------\n")
    row("auction", not ch.comm & CommFlag.NOAUCTION)
    row("Q/A", not ch.comm & CommFlag.NOQUESTION)
    if state_checks.IS_IMMORTAL(ch):
        row("god channel", not ch.comm & CommFlag.NOWIZ)
    row("tells", not ch.comm & CommFlag.DEAF)
    if api.pack_module("kbk/lib/cabals_helpers.py").of(ch):
        row("cabal channel", not ch.comm & api.pack_module("kbk/lib/state.py").flag(CommFlag, "nocabal"))
    row("global talk", not ch.comm & NOGLOBAL)
    row("quiet mode", bool(ch.comm & CommFlag.QUIET))
    if ch.comm & CommFlag.SNOOP_PROOF:
        ch.send("You are immune to snooping.\n")
    if ch.lines:
        ch.send("You display %d lines of scroll.\n" % (ch.lines + 2))
    if ch.comm & CommFlag.NOTELL:
        ch.send("You cannot use tell.\n")
    if ch.comm & CommFlag.NOCHANNELS:
        ch.send("You cannot use channels.\n")
    if ch.comm & CommFlag.NOEMOTE:
        ch.send("You cannot show emotions.\n")


# --- the group ---------------------------------------------------------------------------


@api.command("gtell", pos=merc.POS_DEAD, aliases=(";",), override=True)
def do_gtell(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 2393-2440."""
    state = api.pack_module("kbk/lib/state.py")
    ch, argument = ctx.ch, ctx.arg
    if stopped(ch, SILENCE, GAG):
        return
    if not argument:
        ch.send("Tell your group what?\n")
        return
    if ch.comm & CommFlag.NOTELL:
        ch.send("Your message didn't get through!\n")
        return
    argument = garble(ch, argument)
    if state_checks.is_affected(ch, "deafen"):
        argument = upstring(argument)
    for gch in state.characters():
        if is_same_group(gch, ch):
            handler_game.act("$n tells the group '$t'", ch, argument, gch, merc.TO_VICT, merc.POS_SLEEPING)
    handler_game.act("You tell the group '$t'", ch, argument, None, merc.TO_CHAR, merc.POS_SLEEPING)


@api.command("group", pos=merc.POS_SLEEPING, override=True)
def do_group(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 2203-2304: the list shows shares of hit points, mana and
    moves. Good and evil do not group, nor a Rager and a caster."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    if not arg:
        leader = instance.characters.get(ch.leader, ch) if ch.leader is not None else ch
        ch.send("%s's group:\n" % terminal.as_typed(state_checks.PERS(leader, ch)))
        for gch in state.characters():
            if not is_same_group(gch, ch):
                continue
            ch.send(
                "[[%2d %s]] %s %3d%%hp %3d%%mana %3d%%mv %5d xp\n"
                % (
                    gch.level,
                    "Mob" if gch.is_npc() else cast("Guild", gch.guild).who_name,  # Guild: a player has a class
                    terminal.as_typed("%-16s" % state_checks.PERS(gch, ch).capitalize()),
                    _share(gch.hit, gch.max_hit),
                    _share(gch.mana, gch.max_mana),
                    _share(gch.move, gch.max_move),
                    gch.exp,
                )
            )
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if ch.master is not None or (ch.leader is not None and ch.leader != ch.instance_id):
        ch.send("But you are following someone else!\n")
        return
    if victim.master != ch.instance_id and ch is not victim:
        handler_game.act("$N isn't following you.", ch, None, victim, merc.TO_CHAR, merc.POS_SLEEPING)
        return
    if ch is not victim and api.hooks.refused(ch, "group", victim):
        return
    if victim.affected_by & AffectFlag.CHARM:
        ch.send("You can't remove charmed mobs from your group.\n")
        return
    if ch.affected_by & AffectFlag.CHARM:
        handler_game.act("You like your master too much to leave $m!", ch, None, victim, merc.TO_VICT, merc.POS_SLEEPING)
        return
    if is_same_group(victim, ch) and ch is not victim:
        victim.leader = None
        handler_game.act("$n removes $N from $s group.", ch, None, victim, merc.TO_NOTVICT, merc.POS_RESTING)
        handler_game.act("$n removes you from $s group.", ch, None, victim, merc.TO_VICT, merc.POS_SLEEPING)
        handler_game.act("You remove $N from your group.", ch, None, victim, merc.TO_CHAR, merc.POS_SLEEPING)
        return
    if state_checks.IS_GOOD(victim) and state_checks.IS_EVIL(ch):
        ch.send("That person is too pure to group with you.\n")
        return
    if state_checks.IS_EVIL(victim) and state_checks.IS_GOOD(ch):
        ch.send("That person is too evil to group with you.\n")
        return
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    if (cabals.of(ch) == "rager" and getattr(victim.guild, "ctype", None) == "caster") or (
        cabals.of(victim) == "rager" and getattr(ch.guild, "ctype", None) == "caster"
    ):
        ch.send("Ragers and mages are incompatible as groupmates.\n")
        return
    victim.leader = ch.instance_id
    handler_game.act("$N joins $n's group.", ch, None, victim, merc.TO_NOTVICT, merc.POS_RESTING)
    handler_game.act("You join $n's group.", ch, None, victim, merc.TO_VICT, merc.POS_SLEEPING)
    handler_game.act("$N joins your group.", ch, None, victim, merc.TO_CHAR, merc.POS_SLEEPING)


def _share(now: int, most: int) -> int:
    """``(now * 100) / most``, C's division; 0 when ``most`` is 0."""
    return 0 if most == 0 else game_utils.c_div(now * 100, most)


@api.command("split", pos=merc.POS_RESTING, override=True)
def do_split(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 2306-2391: gold only. As in KBK's C, the amount is the
    second word: `split 30` hands out zero coins, `split gold 30` splits 30."""
    ch = ctx.ch
    argument, arg1 = game_utils.read_word(ctx.arg)
    _rest, arg2 = game_utils.read_word(argument)
    if not arg1:
        ch.send("Split how much?\n")
        return
    amount = game_utils.atoi(arg2)
    if amount < 0:
        ch.send("Your group wouldn't like that.\n")
        return
    if amount == 0:
        ch.send("You hand out zero coins, but no one notices.\n")
        return
    if ch.gold < amount:
        ch.send("You don't have that much to split.\n")
        return
    room = in_room(ch)
    group = [
        gch
        for gch in (instance.characters[number] for number in room.people)
        if is_same_group(gch, ch) and not gch.affected_by & AffectFlag.CHARM
    ]
    if len(group) < 2:
        ch.send("Just keep it all.\n")
        return
    share, extra = divmod(amount, len(group))
    if share == 0:
        ch.send("Don't even bother, cheapskate.\n")
        return
    ch.gold += share + extra - amount
    ch.send("You split %d gold coins. Your share is %d gold.\n" % (amount, share + extra))
    for gch in [instance.characters[number] for number in room.people]:
        if gch is not ch and is_same_group(gch, ch) and not gch.affected_by & AffectFlag.CHARM:
            handler_game.act("$n splits %d gold coins. Your share is %d gold." % (amount, share), ch, None, gch, merc.TO_VICT)
            gch.gold += share


@api.command("order", pos=merc.POS_RESTING, override=True)
def do_order(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 2100-2201. A charmed one will not remove, delete, nor
    use the skills KBK names."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    argument, arg = game_utils.read_word(ctx.arg)
    _rest, arg2 = game_utils.read_word(argument)
    if arg2 == "remove" or arg == "rem":
        ch.send("Don't do that!\n")
        return
    if stopped(ch, TIGERCLAW, GAG):
        return
    if arg2 in ("delete", "mob"):
        ch.send("That will NOT be done.\n")
        return
    if not arg or not argument:
        ch.send("Order whom to do what?\n")
        return
    if ch.affected_by & AffectFlag.CHARM:
        ch.send("You feel like taking, not giving, orders.\n")
        return
    if arg2 in ("trip", "bash", "palm", "disarm", "crush", "throw"):
        return
    victim = None
    every = arg == "all"
    if not every:
        victim = ch.get_char_room(arg)
        if victim is None:
            ch.send("They aren't here.\n")
            return
        if victim is ch:
            ch.send("Aye aye, right away!\n")
            return
        if (
            not victim.affected_by & AffectFlag.CHARM
            or victim.master != ch.instance_id
            or (state_checks.IS_IMMORTAL(victim) and victim._trust >= ch._trust)
        ):
            ch.send("Do it yourself!\n")
            return
    found = False
    for number in in_room(ch).people[:]:
        och = instance.characters.get(number)
        if och is None:
            continue  # an earlier order's command took it away
        if och.affected_by & AffectFlag.CHARM and och.master == ch.instance_id and (every or och is victim):
            found = True
            handler_game.act("$n orders you to '%s'." % terminal.as_typed(argument), ch, None, och, merc.TO_VICT)
            och.interpret(argument)
    if found:
        state.wait_state(ch, merc.PULSE_VIOLENCE)
        ch.send("Ok.\n")
    else:
        ch.send("You have no followers here.\n")


@api.command("release", pos=merc.POS_FIGHTING)
def do_release(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 2471-2506: a charmed mob fades away."""
    ch = ctx.ch
    _rest, arg = game_utils.read_word(ctx.arg)
    if not arg:
        ch.send("Release which follower?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if not victim.affected_by & AffectFlag.CHARM or victim.master != ch.instance_id:
        ch.send("They aren't under your control.\n")
        return
    if victim.is_npc():
        handler_game.act("$n slowly fades away.", victim, None, None, merc.TO_ROOM)
        victim.extract(True)
    else:
        ch.send("You can't release a player into the void..maybe nofollow them?\n")
