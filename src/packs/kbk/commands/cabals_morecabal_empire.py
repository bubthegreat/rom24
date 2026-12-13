"""KBK morecabal.c: the Empire's commands. Its ranks (pc_data empire) are
KBK's EMPIRE_* numbers, kept in the player's section (``empire``,
``empire_pay``, ``empire_prev``).

A permanent ghost (hooks/ghosts.py) has no part in cabals: after the test
that one has the power, a ghost is told so and stops. Paying the
centurions is no power, and has no such test.

``check_bloodoath`` (KBK morecabal.c 719-744) is the oath that do_say
finishes; the talk part calls it with what was said.
"""

from __future__ import annotations

import logging
import types
from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_ch, handler_game, instance, merc, object_creator, state_checks
from rom24.flags import AffectFlag, PlrFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)

# KBK merc.h 758-765: the ranks of the Empire.
EMPIRE_ANATH, EMPIRE_NONE, EMPIRE_PBLOOD, EMPIRE_BLOOD = -1, 0, 1, 2
EMPIRE_CITIZEN, EMPIRE_SLEADER, EMPIRE_EMPEROR, EMPIRE_IMM = 3, 4, 5, 6
# KBK tables.c 894-906 empire_table: each rank's name and who entry, from anathema (-1).
EMPIRE_TABLE = (
    ("anathema", "[ANATHEMA] "),
    ("nonempire", ""),
    ("prebloodoath", ""),
    ("bloodoath", "[BLOODOATH] "),
    ("citizen", "[CITIZEN] "),
    ("leader", "[LEADER] "),
    ("emperor", "[EMPEROR] "),
    ("immortal", ""),
)
IMPERIAL_OFFENSE, IMPERIAL_NONE, IMPERIAL_DEFENSE = 1, 0, -1  # KBK merc.h 1956-1958
MOB_VNUM_CENTURION, MOB_VNUM_EMPIRE = 8102, 8103  # KBK merc.h 884, 873
MOB_VNUM_STALKER = 2925  # KBK merc.h 861
# KBK act_wiz.c easy_induct 889-898: the Empire's powers, at 75%.
EMPIRE_POWERS = ("nightfist", "shove", "centurions", "black shroud", "imperial training", "devour", "sigil of pain")
PULSE = merc.PULSE_VIOLENCE
BLOODOATH = "My heart, my soul, my life for the Empire"


# --- small helpers --------------------------------------------------------------------


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _cabals() -> types.ModuleType:
    return api.pack_module("kbk/lib/cabals_helpers.py")


def _helpers() -> types.ModuleType:
    return api.pack_module("kbk/lib/skills_fight_helpers.py")


def ghost_refused(ch: Living) -> bool:
    """A permanent ghost has no part in cabals: it is told so."""
    if _cabals().is_ghost(ch):
        ch.send(_cabals().GHOST_REFUSAL + "\n")
        return True
    return False


def empire_of(ch: Living) -> int:
    """KBK ch->pcdata->empire; a mob has none (KBK's C would read no pcdata)."""
    return 0 if ch.is_npc() else cast("int", _state().char(ch).empire)


def empire_lookup(name: str) -> int:
    """KBK lookup.c empire_lookup 149-160: the rank whose name ``name``
    starts (first letters alike); -2 for none."""
    for number, (rank, _who) in enumerate(EMPIRE_TABLE):
        if name and name[0].lower() == rank[0] and rank.startswith(name.lower()):
            return number - 1
    return -2


def _wait(ch: Living, pulses: int) -> None:
    """KBK WAIT_STATE (tracerah.c 618)."""
    _helpers().wait_state(ch, pulses)


def _affect(ch: Living, sn: str, duration: int, *, location: int = merc.APPLY_NONE, modifier: int = 0, msg: str = "") -> None:
    """KBK init_affect, an AFT_POWER affect of ``sn`` at ``ch``'s level."""
    af = api.pack_module("kbk/lib/spells_magicB_helpers.py").affect(
        sn, ch.level, duration, location=location, modifier=modifier, aftype=_state().AFT_POWER, msg=msg
    )
    ch.affect_add(af)


def easy_induct(ch: Living, cabal: str) -> None:
    """KBK act_wiz.c easy_induct 823-911, as do_empire uses it (the Empire):
    the cabal, its group, and its powers at 75%."""
    cabals = _cabals()
    found = cabals.lookup(cabal)
    if not found:
        ch.send("No such cabal exists.\n")
        return
    cabals.set_cabal(ch, found)
    player = cast("Pc", ch)  # Pc: only a player is made a citizen (do_empire)
    player.group_add(found, False)
    if found == "empire":
        for power in EMPIRE_POWERS:
            if power in const.skill_table:
                player.learned[power] = 75
    logger.info("%s has been inducted into %s.", ch.name, cabals.row(found).long_name.capitalize())


def check_bloodoath(victim: Living, argument: str) -> None:
    """KBK morecabal.c check_bloodoath 719-744: one asked to bloodoath who
    says the words is of the Empire's blood. KBK's test of the words with a
    period can never stop one who said them without it."""
    if argument.lower() != BLOODOATH.lower() or victim.is_npc():
        return
    held = _state().char(victim)
    if held.empire != EMPIRE_PBLOOD or victim.affected_by & AffectFlag.CHARM:
        return
    handler_game.wiznet("$N has bloodoathed.", victim, None, 0, 0, victim.trust)
    handler_game.act("The bloodoath is finalized.", victim, None, None, merc.TO_ALL)
    held.empire = EMPIRE_BLOOD
    _cabals().easy_uninduct(victim)
    if not _state().is_evil(victim):
        victim.act |= _state().flag(PlrFlag, "betrayer")
    held.oalign = victim.alignment + 2000
    victim.alignment = -1000
    held.oethos = held.ethos + 2000
    held.ethos = 1000


def _restored(old: int, now: int) -> int:
    """KBK morecabal.c 845-878: what an anathema's alignment (or ethos) was."""
    if not old:
        return now
    return {1: -1000, 2: 0, 3: 1000}.get(old, old - 2000)


# --- the ranks --------------------------------------------------------------------------


@api.command("empire", pos=merc.POS_RESTING, log=merc.LOG_ALWAYS)
def do_empire(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_empire 746-914: a leader or the Emperor sets one's
    rank in the Empire."""
    ch = ctx.ch
    if ch.is_npc():
        return
    arg1, arg2 = ctx.word(), ctx.word()
    mine = empire_of(ch)
    if ch.level < 56 and mine not in (EMPIRE_SLEADER, EMPIRE_EMPEROR):
        ch.send("Huh?\n")
        return
    if ghost_refused(ch):
        return
    if not arg1 or not arg2:
        ch.send("Syntax: empire <char> <state>\n")
        return
    victim = ch.get_char_world(arg1)
    if victim is None:
        ch.send("They aren't playing.\n")
        return
    if victim.is_npc():
        ch.send("You can't do that.\n")
        return
    empire = empire_lookup(arg2)
    if empire == -2:
        ch.send("No such Empire state.\n")
        return
    theirs = empire_of(victim)
    if empire == EMPIRE_ANATH and (mine < EMPIRE_SLEADER or theirs <= EMPIRE_PBLOOD or theirs >= mine):
        ch.send("You can't make them anathema.\n")
        return
    if empire == EMPIRE_IMM and ch.level != merc.MAX_LEVEL:
        ch.send("You can't do that!\n")
        return
    if empire == EMPIRE_EMPEROR and mine < EMPIRE_IMM:
        ch.send("You can't make them the Emperor.\n")
        return
    if empire == EMPIRE_SLEADER and mine < EMPIRE_IMM:
        ch.send("You can't make them a leader.\n")
        return
    if empire == EMPIRE_CITIZEN and (mine < EMPIRE_SLEADER or theirs != EMPIRE_BLOOD):
        ch.send("You can't make them a citizen.\n")
        return
    if empire == EMPIRE_PBLOOD and (
        mine < EMPIRE_CITIZEN or theirs > EMPIRE_PBLOOD or (theirs == EMPIRE_ANATH and mine < EMPIRE_IMM)
    ):
        ch.send("You can't attempt to bloodoath them.\n")
        return
    if empire == EMPIRE_BLOOD:
        ch.send("No such Empire state.\n")
        return
    if empire == EMPIRE_NONE and not ch.is_immortal():
        ch.send("Anathema them!\n")
        return
    if _cabals().is_ghost(victim):
        ch.send(_cabals().GHOST_REFUSAL + "\n")
        return
    held = _state().char(victim)
    if empire == EMPIRE_ANATH:
        victim.send("You have betrayed your Empire and are now anathema!\n")
        victim.send("You are now anathema to the Empire!\n")
        _cabals().easy_uninduct(victim)
        victim.alignment = _restored(held.oalign, victim.alignment)
        held.ethos = _restored(held.oethos, held.ethos)
        _cabals().set_extitle(victim, ", Anathema to the Empire")
        _cabals().add_history(None, victim, "AUTO: Anathamaed by %s.\n" % ch.name)
    if empire == EMPIRE_CITIZEN:
        victim.send("You have become a citizen of the Empire.\n")
        easy_induct(victim, "empire")
        _cabals().add_history(None, victim, "AUTO: Inducted into %s by %s.\n" % (_cabals().of(victim).capitalize(), ch.name))
        _cabals().set_extitle(victim, ", Citizen of the Empire")
    if empire == EMPIRE_PBLOOD:
        victim.send("Speak the words, and you shall be bloodoathed.\n")
    if empire == EMPIRE_SLEADER:
        victim.send("You have become a Leader of the Empire.\n")
    if empire == EMPIRE_EMPEROR:
        victim.send("You have become the Emperor of the Empire.\n")
        _cabals().set_extitle(victim, ", Emperor of Thera")
    held.empire = empire
    ch.send("Ok.\n")


def _rank(ctx: api.CommandCtx, name: str, rank: str) -> None:
    """KBK morecabal.c 916-971: do_empire with a rank of its own."""
    arg1 = ctx.word()
    if not arg1:
        ctx.ch.send("Syntax: %s <character>\n" % name)
        return
    do_empire(api.CommandCtx(ctx.ch, "%s %s" % (arg1, rank)))


@api.command("bloodoath", pos=merc.POS_RESTING, log=merc.LOG_ALWAYS)
def do_bloodoath(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_bloodoath 916-933."""
    _rank(ctx, "bloodoath", "preblood")


@api.command("citizen", pos=merc.POS_RESTING, log=merc.LOG_ALWAYS)
def do_citizen(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_citizen 935-952."""
    _rank(ctx, "citizen", "citizen")


@api.command("anathema", pos=merc.POS_RESTING, log=merc.LOG_ALWAYS)
def do_anathema(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_anathema 954-971."""
    _rank(ctx, "anathema", "anathema")


# --- the powers -------------------------------------------------------------------------


@api.command("nightfist", pos=merc.POS_FIGHTING)
def do_nightfist(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_nightfist 973-1031: unholy might. KBK sums a
    leader's bonus (mod) it never uses."""
    ch = ctx.ch
    state = _state()
    chance = state.skill(ch, "nightfist")
    if chance == 0:
        ch.send("Huh?\n")
        return
    if ghost_refused(ch):
        return
    if ch.is_affected("nightfist"):
        ch.send("You are already filled with unholy might.\n")
        return
    if ch.mana < 80:
        ch.send("You don't have the mana.\n")
        return
    if game_utils.number_percent() > chance:
        ch.send("Your pulse races, then calms.\n")
        state.improve(ch, "nightfist", False, 2)
        ch.mana -= 40
        _wait(ch, PULSE)
        return
    handler_game.act("$n's eyes fill with unholy anger.", ch, None, None, merc.TO_ROOM)
    ch.send("Your pulse races as you are filled with unholy might!\n")
    state.improve(ch, "nightfist", True, 2)
    for location, modifier in ((merc.APPLY_HITROLL, 10), (merc.APPLY_DAMROLL, 10), (merc.APPLY_SAVES, -5)):
        _affect(ch, "nightfist", ch.level // 3, location=location, modifier=modifier)
    ch.mana -= 80
    _wait(ch, PULSE)


def is_centurion(ch: Living) -> bool:
    """KBK morecabal.c is_centurion 1033-1039."""
    return bool(ch.is_npc() and _state().mob_vnum(ch) == MOB_VNUM_CENTURION)


def room_centurions(ch: Living) -> int:
    """KBK morecabal.c room_centurions 1041-1057."""
    return sum(1 for gch in _cabals().in_room(ch.in_room) if is_centurion(gch))


@api.command("pay", pos=merc.POS_FIGHTING)
def do_pay(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_pay 1059-1130: gold to the centurions who block a
    road, the level times 20. KBK's line that the centurion scoffs is
    written over before it is sent: only the price is told."""
    ch = ctx.ch
    arg1 = ctx.word()
    if ch.is_npc() or room_centurions(ch) == 0 or empire_of(ch) >= EMPIRE_BLOOD:
        ch.send("You don't need to pay to pass through here.\n")
        return
    last = cast("str", _state().char(ch).last_fight_name)
    imperial = ch.get_char_world(last) if last else None
    if imperial is not None and empire_of(imperial) >= EMPIRE_BLOOD:
        ch.send("An Imperial Centurion refuses your pament.\n")
        return
    pay = ch.level * 20
    if not arg1:
        ch.send("You must pay %d gold coins to pass.\n" % pay)
        return
    if not game_utils.is_number(arg1):
        return
    paid = game_utils.atoi(arg1)
    if ch.gold < paid:
        ch.send("You can't afford that.\n")
        return
    if empire_of(ch) == EMPIRE_ANATH:
        ch.send("An Imperial Centurion snorts disdainfully at you.\n")
        return
    if paid < pay:
        ch.send("You must pay %d gold coins to pass.\n" % pay)
        return
    ch.gold -= min(ch.gold, paid)  # KBK handler.c deduct_cost 2929: gold only
    handler_game.act("$n slips an Imperial Centurion something.", ch, None, None, merc.TO_ROOM)
    handler_game.act("An Imperial Centurion motions that you can leave.", ch, None, None, merc.TO_CHAR)
    handler_game.act("An Imperial Centurion motions that $n can leave.", ch, None, None, merc.TO_ROOM)
    _state().char(ch).empire_pay = paid


def _my_centurions(ch: Living) -> list[Living]:
    return [
        fch for fch in _cabals().characters()
        if fch.is_npc() and fch.leader == ch.instance_id and _state().mob_vnum(fch) == MOB_VNUM_CENTURION
    ]


@api.command("centurions", pos=merc.POS_STANDING)
def do_centurion_call(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_centurion_call 1132-1257: two centurions (three for
    a leader, four for the Emperor) block a road; `centurions release`
    sends them home."""
    ch = ctx.ch
    state = _state()
    chance = state.skill(ch, "centurions")
    if chance == 0:
        ch.send("Huh?\n")
        return
    if ghost_refused(ch):
        return
    if ctx.arg.lower() == "release":
        found = False
        for fch in _my_centurions(ch):
            if fch.in_room is None:
                return
            ch.send("Your centurion at %s has been relieved of his duty.\n" % fch.in_room.name)
            fch.extract(True)
            found = True
        if ch.is_affected("centurions") and found:
            ch.affect_strip("centurions")
            ch.send("You can call centurions again.\n")
        return
    if ch.is_affected("centurions"):
        ch.send("You can't call more Centurions yet.\n")
        return
    if ch.mana <= 100:
        ch.send("You do not have the mana.\n")
        return
    if _my_centurions(ch):
        ch.send("You can't call more Centurions yet.\n")
        return
    room = cast("Room", ch.in_room)  # Room: one who calls stands somewhere
    here = _cabals().of(room)
    if (
        api.pack_module("kbk/commands/cmds_world_move2.py").is_in_wilderness(ch)
        or room.sector_type == merc.SECT_INSIDE
        or room.room_flags & RoomFlag.LAW
        or (here and here != "empire")
    ):
        ch.send("You can't call Centurions here.\n")
        return
    if room_centurions(ch) > 0:
        ch.send("There are already Centurions here.\n")
        return
    handler_game.act("$n calls for Centurions to block this road.", ch, None, None, merc.TO_ROOM)
    ch.send("You call for Centurions to block this road.\n")
    if game_utils.number_percent() > chance:
        ch.send("Centurions do not respond to your call.\n")
        state.improve(ch, "centurions", False, 1)
        ch.mana -= 50
        _wait(ch, PULSE * 2)
        return
    ch.mana -= 100
    most = 2 + (empire_of(ch) >= EMPIRE_SLEADER) + (empire_of(ch) >= EMPIRE_EMPEROR)
    for _count in range(most):
        centurion = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_CENTURION])
        centurion.level = ch.level + 3
        centurion.max_hit = ch.max_hit * 8 // 5
        centurion.damroll += ch.level * 9 // 5
        centurion.hitroll += ch.level * 8 // 5
        centurion.alignment = ch.alignment
        room.put(centurion)
        handler_ch.add_follower(centurion, ch)
        centurion.leader = ch.instance_id
        centurion.affected_by |= AffectFlag.CHARM
        handler_game.act("$N arrives at $n's demand!", ch, None, centurion, merc.TO_ROOM)
        handler_game.act("$N arrives at your demand!", centurion, None, ch, merc.TO_CHAR)
        centurion.hit = centurion.max_hit
    _affect(ch, "centurions", ch.level // 2)
    state.improve(ch, "centurions", True, 1)


@api.command("devour", pos=merc.POS_RESTING, show=0)
def do_devour(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_devour 1259-1345: one eats a corpse for hit points,
    mana and moves; it cannot be animated after."""
    ch = ctx.ch
    state = _state()
    if state.skill(ch, "devour") == 0:
        ch.send("Huh?\n")
        return
    if ghost_refused(ch):
        return
    if state.cabal_down(ch, "empire", True):
        return
    number, arg1 = game_utils.number_argument(ctx.arg)
    corpse = None
    count = 0
    room = cast("Room", ch.in_room)  # Room: one who eats stands somewhere
    for item_id in room.items:
        find = instance.items.get(item_id)
        if find is not None and ch.can_see_item(find) and (not arg1 or game_utils.is_name(arg1, find.name)):
            count += 1
            if count == number:
                corpse = find
    if corpse is None:
        ch.send("You don't see that here.\n")
        return
    if corpse.item_type not in (merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC):
        ch.send("You can only devour a corpse.\n")
        return
    no_animate = state.flag(api.ExtraFlag, "corpse_no_animate")
    if corpse.extra_flags & no_animate:
        ch.send("You cannot devour that corpse.\n")
        return
    last_name = corpse.short_descr
    for _word in range(3):  # KBK reads three words off the short description
        last_name = game_utils.read_word(last_name)[0]
    corpse.description = "The bloodless, mutilated corpse of %s is here." % last_name
    corpse.extra_flags |= no_animate
    if game_utils.number_percent() > state.skill(ch, "devour"):
        handler_game.act("Your stomach churns and you destroy the corpse.", ch, corpse, None, merc.TO_CHAR)
        handler_game.act("$n tries to devour a corpse but destroys it.", ch, None, None, merc.TO_ROOM)
        state.improve(ch, "devour", False, 2)
        _wait(ch, PULSE // 2)
        return
    handler_game.act("$n thrashes in a flurry of blood as $e devours $p.", ch, corpse, None, merc.TO_ROOM)
    handler_game.act("You thrash in a flurry of blood as you devour $p.", ch, corpse, None, merc.TO_CHAR)
    gain = ch.level + corpse.level * 2
    ch.hit = min(ch.hit + gain, ch.max_hit)
    ch.mana = min(ch.mana + gain, ch.max_mana)
    ch.move = min(ch.move + gain, ch.max_move)
    _wait(ch, PULSE // 2)
    state.improve(ch, "devour", True, 1)


@api.command("shove", pos=merc.POS_FIGHTING)
def do_shove(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_shove 1347-1427: one's foes turn on another,
    shoved in front. The Empire's mob and its centurions shove at 100%."""
    ch = ctx.ch
    state = _state()
    arg = ctx.word()
    skill = state.skill(ch, "shove")
    if skill == 0:
        if ch.is_npc() and state.mob_vnum(ch) in (MOB_VNUM_EMPIRE, MOB_VNUM_CENTURION):
            skill = 100
        else:
            ch.send("Huh?\n")
            return
    if ghost_refused(ch):
        return
    if state.cabal_down(ch, "empire", True):
        return
    if ch.fighting is None:
        ch.send("You aren't fighting anymore.\n")
        return
    if not arg:
        ch.send("Shove whom?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("You can't shove yourself.\n")
        return
    if not ch.is_npc() and victim.is_npc():
        ch.send("You can't do that!\n")
        return
    if fight.is_safe(ch, victim):
        return
    _helpers().myell(victim, "Help! %s is shoving me into battle!" % state_checks.PERS(ch, victim))
    if game_utils.number_percent() > skill:
        ch.send("You failed.\n")
        state.improve(ch, "shove", False, 1)
        fight.set_fighting(ch, victim)
        fight.set_fighting(victim, ch)
        _wait(ch, PULSE * 2)
        return
    fight.stop_fighting(ch, False)
    for fch in _cabals().characters():
        if state.cabal_guard(fch) or (ch.is_npc() and state.mob_vnum(ch) == MOB_VNUM_STALKER):
            continue
        if fch.fighting is ch and fch is not victim:
            fight.stop_fighting(fch, False)
            fight.set_fighting(fch, victim)
    handler_game.act("You shove $N in front of you to take your blows!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n shoves you in front of $m to take $s blows!", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n shoves $N in front of $m to take $s blows!", ch, None, victim, merc.TO_NOTVICT)
    state.improve(ch, "shove", True, 1)
    _wait(ch, PULSE)


def check_imperial_training(ch: Living) -> int:
    """KBK morecabal.c check_imperial_training 1429-1444: the focus of the
    first affect of imperial training (IMPERIAL_NONE without one)."""
    return next((paf.modifier for paf in ch.affected if paf.type == "imperial training"), IMPERIAL_NONE)


SYNTAX = "Syntax: imperial none\n        imperial offense\n        imperial defense\n"


@api.command("imperial", pos=merc.POS_FIGHTING)
def do_imperial_training(ctx: api.CommandCtx) -> None:
    """KBK morecabal.c do_imperial_training 1446-1543: a focus on offense or
    on defense. What the focus does in a fight is read by fight.c, which
    asks check_imperial_training."""
    ch = ctx.ch
    state = _state()
    if state.skill(ch, "imperial training") == 0:
        ch.send("Huh?\n")
        return
    if ghost_refused(ch):
        return
    if state.cabal_down(ch, "empire", True):
        return
    argument = ctx.arg
    if not argument:
        ch.send(SYNTAX)
        focus = check_imperial_training(ch)
        if focus == IMPERIAL_OFFENSE:
            ch.send("Your training is currently focused on offense.\n")
        elif focus == IMPERIAL_DEFENSE:
            ch.send("Your training is currently focused on defense.\n")
        else:
            ch.send("Your training is currently focused on nothing.\n")
        return
    _wait(ch, PULSE)
    word = argument.lower()
    if "none".startswith(word):
        if ch.is_affected("imperial training"):
            ch.send("You no longer focus on offense or defense.\n")
            ch.affect_strip("imperial training")
        else:
            ch.send("You aren't focused on offensive or defensive training.\n")
        return
    if "offense".startswith(word):
        kind, told, msg = IMPERIAL_OFFENSE, "offense", "improves offensive combat ability"
    elif "defense".startswith(word):
        kind, told, msg = IMPERIAL_DEFENSE, "defense", "improves defensive combat ability"
    else:
        ch.send(SYNTAX)
        return
    if ch.is_affected("imperial training"):
        ch.send("You are already focused in your training.\n")
        return
    ch.send("You now focus your training on %s.\n" % told)
    ch.affect_strip("imperial training")
    _affect(ch, "imperial training", ch.level // 2, modifier=kind, msg=msg)
