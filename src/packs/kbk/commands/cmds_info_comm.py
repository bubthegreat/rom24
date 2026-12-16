"""KBK's channels and talk (KBK act_comm.c): whisper, tell, the channels
(auction, question, answer, globaltalk, immtalk, builder, pray, cb), their
switches, and the group.

say, reply, yell, emote, pmote and gtell are stock's: what KBK does
differently in them, and in those here, is in hooks/speech.py. KBK's colour
codes and its PLR_COLOR branches are left out: the text is the same without
them.

Left out, as no part of KBK has it here yet: a room's speech prog (the
engine has none).
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, channels, game_utils, handler_game, instance, merc, state_checks
from rom24.flags import AffectFlag, CommFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.const import Guild
    from rom24.handler_npc import Npc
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

def own_name(ch: Living) -> str:
    """KBK's original_name: one's own name, as typed."""
    return terminal.as_typed(ch.true_name)


def original(ch: Living) -> Living:
    """``d->original ? d->original : d->character``: who plays ``ch``."""
    d = ch.desc
    return cast("Living", d.original) if d is not None and d.original else ch  # Living: a switched immortal's own character


def in_room(ch: Living) -> Room:
    return cast("Room", ch.in_room)  # Room: one who talks is somewhere (KBK reads ch->in_room)


# --- the room ----------------------------------------------------------------------------


@api.command("whisper", pos=merc.POS_RESTING, aliases=("[",))
def do_whisper(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 955-1022. Only a player needs words; all in the room
    who are awake hear it."""
    ch, argument = ctx.ch, ctx.arg
    if not ch.is_npc() and not argument:
        ch.send("Whisper what?\n")
        return
    said = channels.words(ch, argument, "whisper")
    if said is not None:
        channels.in_room(ch, said, "$n whispers '$t'", "You whisper '$T'", "whisper")
        api.hooks.spoke(ch, said, "whisper")


# --- to one ------------------------------------------------------------------------------


def _tell_target(ch: Living, word: str) -> Living | None:
    """KBK act_comm.c 1117-1130: the Nth one in the game of that name whom
    ``ch`` sees, but a decoy. An immortal finds one by its own name."""
    state = api.pack_module("kbk/lib/state.py")
    number, arg = game_utils.number_argument(word)
    count = 0
    for victim in cast("list[Living]", state.characters()):
        if game_utils.is_name(victim.name, arg) and victim.is_npc() and cast("Npc", victim).vnum == MOB_VNUM_DECOY:  # Npc: is_npc() first
            continue
        shown = victim.true_name if state_checks.IS_IMMORTAL(ch) else victim.name
        if victim.in_room is None or not game_utils.is_name(arg, shown) or not ch.can_see(victim):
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
    reason = api.pack_module("kbk/lib/extra_helpers.py").mouth_stopped(ch, "tell")
    if reason:
        ch.send(reason + "\n")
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
        channels.keep_tell(ch, victim, argument)
        return
    asleep = not (state_checks.IS_IMMORTAL(ch) and ch.level > merc.LEVEL_IMMORTAL) and not state_checks.IS_AWAKE(victim)
    if asleep or not api.hooks.hears(ch, victim, "tell"):
        handler_game.act("$E can't hear you.", ch, None, victim, merc.TO_CHAR)
        return
    if (victim.comm & CommFlag.QUIET or victim.comm & CommFlag.DEAF) and not state_checks.IS_IMMORTAL(ch):
        handler_game.act("$E is not receiving tells.", ch, None, victim, merc.TO_CHAR)
        return
    channels.tell(ch, victim, argument, "tell")


# --- the area ----------------------------------------------------------------------------


def _player_in_area(ch: Living, listener: Living) -> bool:
    """KBK's auction (act_comm.c 349) reads where the one who plays is: a
    switched immortal's own body."""
    return api.same_area(ch, original(listener))


# KBK act_comm.c do_auction 299-370, do_question 373-446, do_answer 449-521:
# stock's, but in the area only.
api.channel("auction", off=CommFlag.NOAUCTION, heard_at=merc.POS_DEAD, scope=_player_in_area, pos=merc.POS_RESTING, override=True)
api.channel("question", off=CommFlag.NOQUESTION, title="Q/A", listed="Q/A", scope=api.same_area, pos=merc.POS_RESTING, override=True)
api.channel("answer", off=CommFlag.NOQUESTION, title="Q/A", listed="", scope=api.same_area, pos=merc.POS_RESTING, override=True)


# --- the world ---------------------------------------------------------------------------


@api.command("globaltalk", pos=merc.POS_SLEEPING, aliases=("gl",))
def do_globaltalk(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 183-247. No row of api.channel: quiet mode does not
    shut it, and it has its own refusal."""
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
    said = channels.words(ch, argument, "globaltalk")
    if said is None:
        return
    ch.comm &= ~NOGLOBAL
    handler_game.act("(GLOBAL) $n: $t", ch, said, None, merc.TO_CHAR, merc.POS_DEAD)
    for victim, _player in channels.listeners(ch):
        if not victim.comm & NOGLOBAL:
            channels.hear(ch, victim, said, "(GLOBAL) $n: $t", "globaltalk", merc.POS_DEAD)
    api.hooks.spoke(ch, said, "globaltalk")


@api.command("pray", pos=merc.POS_SLEEPING, log=merc.LOG_ALWAYS)
def do_pray(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 1024-1063: to the gods of level 53 and up."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, argument = ctx.ch, ctx.arg
    if not argument:
        ch.send("Pray what?\n")
        return
    if ch.comm & CommFlag.NOCHANNELS:
        ch.send("You can't pray.\n")
        return
    state_checks.WAIT_STATE(ch, 10)
    ch.send("You pray to the heavens!\n")
    for victim in state.playing():
        god = original(victim)
        if victim is ch or god.comm & CommFlag.SHOUTSOFF or god.comm & CommFlag.QUIET or god.level < 53:
            continue
        victim.send(
            "%s : %s [[%d]] is PRAYing for: %s\n"
            % (extra.timestamp(), own_name(ch), in_room(ch).vnum, terminal.as_typed(argument))
        )


@api.command("immtalk", pos=merc.POS_DEAD, aliases=(":",), override=True)
def do_immtalk(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 620-716. Heroes with KBK's heroimm and those given
    COMM_IMMORTAL hear it too. A first word that is a level from 51 to one's
    trust keeps the line from those below it."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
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
        tail = " (%s) [[%d]]: %s" % (extra.timestamp(), level, said)
    else:
        tail = " (%s): %s" % (extra.timestamp(), said)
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
    extra = api.pack_module("kbk/lib/extra_helpers.py")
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
    reason = extra.mouth_stopped(ch, "cb")
    if reason:
        ch.send(reason + "\n")
        return
    # The engine gives every mob NOCHANNELS (stock db.c create_mobile); KBK's
    # create_mobile does not, and its cabal guardians speak here.
    if ch.comm & CommFlag.NOCHANNELS and not ch.is_npc():
        ch.send("The gods have revoked your channel priviliges.\n")
        return
    argument = api.hooks.speech(ch, argument, "cb")
    ch.comm &= ~nocabal
    who = terminal.as_typed(cabals.row(cabal).who_name)
    speaker = terminal.as_typed(cast("Npc", ch).short_descr) if ch.is_npc() else own_name(ch)
    said = terminal.as_typed(argument)
    if not state_checks.IS_IMMORTAL(ch):
        ch.send("%s%s: %s\n" % (who, speaker, said))
    else:
        ch.send("%s%s (%s): %s\n" % (who, speaker, extra.timestamp(), said))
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
            other.send("%s%s (%s): %s\n" % (who, name, extra.timestamp(), said))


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
            if not gch.is_same_group(ch):
                continue
            ch.send(
                "[[%2d %s]] %s %3d%%hp %3d%%mana %3d%%mv %5d xp\n"
                % (
                    gch.level,
                    "Mob" if gch.is_npc() else cast("Guild", gch.guild).who_name,  # Guild: a player has a class
                    terminal.as_typed("%-16s" % state_checks.PERS(gch, ch).capitalize()),
                    state.percent(gch.hit, gch.max_hit),
                    state.percent(gch.mana, gch.max_mana),
                    state.percent(gch.move, gch.max_move),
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
    if victim.is_same_group(ch) and ch is not victim:
        victim.leader = None
        handler_game.act("$n removes $N from $s group.", ch, None, victim, merc.TO_NOTVICT, merc.POS_RESTING)
        handler_game.act("$n removes you from $s group.", ch, None, victim, merc.TO_VICT, merc.POS_SLEEPING)
        handler_game.act("You remove $N from your group.", ch, None, victim, merc.TO_CHAR, merc.POS_SLEEPING)
        return
    if state.is_good(victim) and state.is_evil(ch):
        ch.send("That person is too pure to group with you.\n")
        return
    if state.is_evil(victim) and state.is_good(ch):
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
        if gch.is_same_group(ch) and not gch.affected_by & AffectFlag.CHARM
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
        if gch is not ch and gch.is_same_group(ch) and not gch.affected_by & AffectFlag.CHARM:
            handler_game.act("$n splits %d gold coins. Your share is %d gold." % (amount, share), ch, None, gch, merc.TO_VICT)
            gch.gold += share


@api.command("order", pos=merc.POS_RESTING, override=True)
def do_order(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c 2100-2201. A charmed one will not remove, delete, nor
    use the skills KBK names."""
    ch = ctx.ch
    argument, arg = game_utils.read_word(ctx.arg)
    _rest, arg2 = game_utils.read_word(argument)
    if arg2 == "remove" or arg == "rem":
        ch.send("Don't do that!\n")
        return
    reason = api.pack_module("kbk/lib/extra_helpers.py").mouth_stopped(ch, "order")
    if reason:
        ch.send(reason + "\n")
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
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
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
