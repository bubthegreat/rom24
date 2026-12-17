"""KBK's special procedures of blows and fighters (KBK special.c): the
flurries, pincers and drums, the destructor, the knights and the lords who
hit, gouge, ram or heal at their turn.

Each roll is called where KBK's C calls it (game_utils, as a module
attribute), so the draws come in KBK's order. One that a blow has taken out of
the game (a mob that died) gets no more blows: KBK's C goes on with freed
memory there.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    fight,
    game_utils,
    handler_game,
    handler_magic,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import AffectFlag, OffFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK db.c 74 and 689: obsidian_prince_timer, a global that a boot sets to 45.
# It lives here: a reload of the pack starts it again, as a reboot does.
TIMER = {"obsidian prince": 45}
OBSIDIAN_PHANTASMAL = 2926  # KBK special.c spec_ishmael: the phantasmal of one's worst nightmare


def _h() -> types.ModuleType:
    return api.pack_module("kbk/lib/specials_helpers.py")


def _fight() -> types.ModuleType:
    return api.pack_module("kbk/lib/fight.py")


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _blows(ch: Npc, victim: Living, hits: int, miss_over: int, dt: str) -> None:
    """The blows of a flurry, a pincer or a drum: each misses when
    number_percent() is past ``miss_over`` (a damage of 0), else hits."""
    f = _fight()
    for _hit in range(hits):
        if not _h().present(victim):
            break
        if game_utils.number_percent() > miss_over:
            f.damage(ch, victim, 0, dt, merc.DAM_NONE, True)
            continue
        f.one_hit_new(ch, victim, dt, f.HIT_NOSPECIALS, f.HIT_UNBLOCKABLE, f.HIT_NOADD, f.HIT_NOMULT, None)


# --- flurry, pincer, drum, and those who use them ---------------------------------------------


@api.special("spec_flurry")
def spec_flurry(ch: Npc) -> bool:
    """KBK special.c 4249-4279: 4 to 9 blows, each with a fifth to miss."""
    hits = game_utils.number_range(4, 9)
    victim = _h().first_attacker(ch)
    if ch.position != merc.POS_FIGHTING or victim is None:
        return False
    if game_utils.number_percent() > 30:
        return True
    handler_game.act("$n begins a wild flurry of attacks!", ch, None, None, merc.TO_ROOM)
    _blows(ch, victim, hits, 80, "flurry")
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 3)
    return True


@api.special("spec_pincer")
def spec_pincer(ch: Npc) -> bool:
    """KBK special.c 4281-4312: two blows between its axes."""
    hits = game_utils.number_range(2, 2)
    victim = _h().first_attacker(ch)
    if ch.position != merc.POS_FIGHTING or victim is None:
        return False
    if game_utils.number_percent() > 30:
        return True
    handler_game.act("$n pincers $s between his axes!", ch, None, None, merc.TO_ROOM)
    _blows(ch, victim, hits, 80, "pincer")
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    return True


@api.special("spec_drum")
def spec_drum(ch: Npc) -> bool:
    """KBK special.c 4314-4346: 3 to 6 blows of its maces, then a pincer
    half again as hard."""
    hits = game_utils.number_range(3, 6)
    victim = _h().first_attacker(ch)
    if ch.position != merc.POS_FIGHTING or victim is None:
        return False
    if game_utils.number_percent() > 30:
        return True
    handler_game.act("$n drums at $N with $s maces.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n drums at you with $s maces.", ch, None, victim, merc.TO_VICT)
    _blows(ch, victim, hits, 95, "drum")
    if _h().present(victim):
        f = _fight()
        f.one_hit_new(ch, victim, "pincer", f.HIT_NOSPECIALS, f.HIT_UNBLOCKABLE, f.HIT_NOADD, 150, None)
    state_checks.WAIT_STATE(ch, 3 * merc.PULSE_VIOLENCE)
    return True


@api.special("spec_rager")
def spec_rager(ch: Npc) -> bool:
    """KBK special.c 3161-3184: a flurry or a pincer."""
    if ch.position != merc.POS_FIGHTING:
        return False
    if game_utils.number_range(1, 2) == 2:
        _h().spec("spec_pincer", ch)
    else:
        _h().spec("spec_flurry", ch)
    return True


@api.special("spec_lothar")
def spec_lothar(ch: Npc) -> bool:
    """KBK special.c 4869-4873: the goodie's judgement, then a flurry."""
    _h().spec("spec_goodie", ch)
    _h().spec("spec_flurry", ch)
    return True


@api.special("spec_cire")
def spec_cire(ch: Npc) -> bool:
    """KBK special.c 4875-4880: the goodie's judgement, then a drum."""
    _h().spec("spec_goodie", ch)
    _h().spec("spec_drum", ch)
    return True


@api.special("spec_tara")
def spec_tara(ch: Npc) -> bool:
    """KBK special.c 5298-5303: now and then a yell, and a flurry."""
    if game_utils.number_percent() == 1:
        _state().do(ch, "yell", "With the power of Infinity I will destroy you, Obsidian Prince!")
    return bool(_h().spec("spec_flurry", ch))


@api.special("spec_goodie")
def spec_goodie(ch: Npc) -> bool:
    """KBK special.c 4844-4867: one of alignment 1000 who fights it dies."""
    victim = _h().first_attacker(ch)
    if ch.position != merc.POS_FIGHTING or victim is None:
        return False
    if victim.alignment == 1000:
        handler_game.act(
            "$n sighs softly and calls the wrath of an Immortal onto $N.", ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act("$n sighs softly and calls the wrath of an Immortal onto you.", ch, None, victim, merc.TO_VICT)
        _fight().raw_kill(ch, victim)
    return True


@api.special("spec_templar")
def spec_templar(ch: Npc) -> bool:
    """KBK special.c 4803-4842: a trip or a bash, one time in nine each."""
    if ch.position != merc.POS_FIGHTING or _h().first_attacker(ch) is None:
        return False
    number = game_utils.number_range(0, 8)
    if number == 0:
        _state().do(ch, "trip")
    elif number == 1:
        _state().do(ch, "bash")
    return True


@api.special("spec_omegus")
def spec_omegus(ch: Npc) -> bool:
    """KBK special.c 5003-5041: a trip, a shove, dirt, a flurry or a drum."""
    if ch.position != merc.POS_FIGHTING:
        return False
    victim = _h().first_attacker(ch)
    if victim is None:
        return False
    number = game_utils.number_range(0, 4)
    if number == 0:
        _state().do(ch, "trip")
    elif number == 1:
        _state().do(ch, "shove", victim.name)
    elif number == 2:
        _state().do(ch, "dirt")
    elif number == 3:
        _h().spec("spec_flurry", ch)
    else:
        _h().spec("spec_drum", ch)
    return True


@api.special("spec_bounty_hunter")
def spec_bounty_hunter(ch: Npc) -> bool:
    """KBK special.c 5348-5368: now and then a bounty of 500 on a player
    who fights it, then a drum or a flurry."""
    h = _h()
    if ch.fighting is None:
        return False
    if game_utils.number_percent() < 7:
        for vch in _state().people(ch.in_room):
            if vch.is_npc() or _state().char(vch).bounty >= 500 or vch.fighting is None or vch.fighting is not ch:
                continue
            handler_game.act("$n places a bounty of 500 gold on the head of $N!", ch, None, vch, merc.TO_NOTVICT)
            handler_game.act("$n places a bounty of 500 gold on your head!", ch, None, vch, merc.TO_VICT)
            _state().char(vch).bounty = 500
            break
    if game_utils.number_percent() < 30:
        return bool(h.spec("spec_drum", ch))
    if game_utils.number_percent() < 30:
        return bool(h.spec("spec_flurry", ch))
    return True


# --- the destructor -------------------------------------------------------------------------------


@api.special("spec_destructor")
def spec_destructor(ch: Npc) -> bool:
    """KBK special.c 5305-5346: a blitz, a combination or a rage."""
    if ch.position != merc.POS_FIGHTING or _h().first_attacker(ch) is None:
        return False
    number = game_utils.number_range(0, 2)
    if number == 0:
        if game_utils.number_percent() < 60:
            _h().spec("spec_blitz", ch)
    elif number == 1:
        if game_utils.number_percent() < 60:
            _h().spec("spec_destructorcombo", ch)
    elif game_utils.number_percent() < 85:
        _h().spec("spec_destructorrage", ch)
    return True


@api.special("spec_destructorrage")
def spec_destructorrage(ch: Npc) -> bool:
    """KBK special.c 4215-4247: two blows of fury at each one here not of its
    cabal (itself is) and no immortal; each may strike back."""
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    for victim in _state().people(ch.in_room):
        if not h.present(ch):
            break
        if not h.present(victim) or h.same_cabal(ch, victim) or victim.is_immortal():
            continue
        handler_game.act(
            "$n lets out a wild warcry and begins attacking you in a berserker rage!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "$n lets out a wild warcry and begins attacking $N in a berserker rage!", ch, None, victim, merc.TO_NOTVICT
        )
        _fight().named_blow(ch, victim, game_utils.number_range(60, 70), merc.DAM_BASH, "berserker fury")
        if victim.in_room == ch.in_room:
            _fight().named_blow(ch, victim, game_utils.number_range(60, 70), merc.DAM_BASH, "berserker fury")
        if game_utils.number_percent() < 60 and h.present(victim):
            handler_game.act("You find a moment of weakness in $n's furious assault!", ch, None, victim, merc.TO_VICT)
            handler_game.act(
                "$N finds a moment of weakness in $n's furious assault!", ch, None, victim, merc.TO_NOTVICT
            )
            _fight().named_blow(victim, ch, game_utils.number_range(100, 120), merc.DAM_BASH, "reprisal")
    return True


# Each spell a blitz may knock away: its affect, the level the dispel takes off, what the room sees.
BLITZ_DISPELS = (
    ("sanctuary", 3, "The white aura about $n vanishes!"),
    ("fireshield", 0, "The fire around $n vanishes!"),
    ("stone skin", 2, "The skin of $n softens into flesh!"),
    ("wraithform", 2, "The body of $n fades back into the Prime Material Plane!"),
    ("shroud", 0, "The black aura about $n vanishes!"),
)


@api.special("spec_blitz")
def spec_blitz(ch: Npc) -> bool:
    """KBK special.c 3998-4127: it slams the first one in the room, if that
    one fights it, and may knock a spell of defence away. The dispel is the
    engine's check_dispel, which is KBK's (hooks/sys_handler.py)."""
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    here = _state().people(ch.in_room)
    if not here:
        return False
    victim = here[0]
    if victim.fighting is not ch or h.same_cabal(ch, victim):
        return True
    c_div = game_utils.c_div
    chance = 80 + c_div(ch.carry_weight, 200) - c_div(victim.carry_weight, 200)
    chance += (ch.size - victim.size) * 5
    if victim.is_affected("protective shield"):
        chance -= 5
    if victim.is_affected("fireshield"):
        chance -= 5
    chance += ch.stat(merc.STAT_STR) + 5
    chance -= victim.stat(merc.STAT_DEX)
    chance -= c_div(state_checks.GET_AC(victim, merc.AC_BASH), 20)
    if api.pack_module("kbk/lib/skills_fight_helpers.py").off(ch, OffFlag.FAST) or ch.is_affected(AffectFlag.HASTE):
        chance += 10
    if ch.is_affected("bloodthirst"):
        chance += 10
    if ch.is_affected("berserk"):
        chance += 10
    if api.pack_module("kbk/lib/skills_fight_helpers.py").off(victim, OffFlag.FAST) or victim.is_affected(
        AffectFlag.HASTE
    ):
        chance -= 5
    chance += ch.level - victim.level
    dodge = _state().skill(victim, "dodge")
    if not victim.is_npc() and chance < dodge:
        chance -= 3 * (dodge - chance)
    chance += 15
    handler_game.act("$n pummels you to the ground with excruciating force!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You slam into $N, pummeling $M into the ground!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n pummels $N into the ground with a powerful blitz.", ch, None, victim, merc.TO_NOTVICT)
    _fight().damage(ch, victim, c_div(3 * ch.size + chance, 2), "blitz", merc.DAM_BASH, True)
    state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE)
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
    if game_utils.number_percent() < 40 and h.present(victim):
        for spell, less, gone in BLITZ_DISPELS:
            if victim.is_affected(spell) and game_utils.number_percent() < 20:
                if handler_magic.check_dispel(ch.level - less, victim, spell):
                    handler_game.act(
                        "$n looks stunned as $s mind wanders from $s spells.", victim, None, None, merc.TO_ROOM
                    )
                    handler_game.act(
                        "Your head throbs with pain as you lose control over your spells.",
                        victim,
                        None,
                        None,
                        merc.TO_CHAR,
                    )
                    handler_game.act(gone, victim, None, None, merc.TO_ROOM)
                    break
    return True


# The steps of the destructor's combination: the chance under which it ends
# there, the words of the end and the wait; then the words and the blow of the next.
COMBO = (
    (
        20,
        "You manage to hold your ground despite $n's powerful bash.",
        "$N manages to hold his ground despite $n's powerful bash.",
        1,
        "Momentarily stunned from the blow, you hunch over only to meet $n's kick with your head!",
        "Momentarily stunned from the blow, $N hunches over only to meet $n's kick with his head!",
        (45, 65, "kick"),
    ),
    (
        45,
        "You fall to the ground in agony, but manage to pick yourself up again before sustaining further damage.",
        "$N falls to the ground in agony, but manage to pick himself up again before sustaining further damage.",
        2,
        "Dazed, you faintly feel your body being picked up off the ground and hurled across the room!",
        "$n hurls $N across the room mercilessly!",
        (50, 75, "throw"),
    ),
    (
        65,
        "Recovering, you land solidly on your feet, regaining your equilibrium.",
        "$N lands solidly on his feet, regaining his equilibrium.",
        3,
        "As you lie on the ground in pain, $n leaps on top of you, crushing you with his weight!",
        "As $N lies on the ground in pain, $n leaps on top of him, crushing him with his weight!",
        (60, 85, "crush"),
    ),
    (
        85,
        "You manage to shove $n off of you and regain your balance.",
        "$N manages to shove $n off of him and regain his balance.",
        4,
        "Seizing the opportunity, $n kicks you while you are down!",
        "Seizing the opportunity, $n kicks $N while he is down!",
        (65, 90, "cheap shot"),
    ),
    (
        95,
        "Wincing in pain, you manage to roll away from $n and pick yourself up.",
        "$N manages to roll away from $n and pick himself up.",
        5,
        "$n pummels you into the ground with a series of deadly attacks!",
        # KBK sends this one TO_VICT too: the victim reads both.
        "$n pummels $N into the ground with a series of deadly attacks!",
        None,
    ),
)


@api.special("spec_destructorcombo")
def spec_destructorcombo(ch: Npc) -> bool:
    """KBK special.c 4129-4213: a charge at the first one in the room, if
    that one fights it, then one roll decides how far the combination goes:
    a kick, a throw, a crush, a cheap shot and three pummeling blows. (KBK's
    loop never steps past the first one: it ends with a break.)"""
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    here = _state().people(ch.in_room)
    victim = here[0] if here else None
    if victim is None or victim.fighting is not ch or h.same_cabal(ch, victim) or victim.in_room != ch.in_room:
        return True
    handler_game.act(
        "$n yells and charges towards you, barreling into you with his body!", ch, None, victim, merc.TO_VICT
    )
    handler_game.act(
        "$n yells and charges towards $N, barreling into him with his body!", ch, None, victim, merc.TO_NOTVICT
    )
    _fight().named_blow(ch, victim, game_utils.number_range(40, 60), merc.DAM_BASH, "charge")
    chance = game_utils.number_percent()
    for below, end_vict, end_room, beats, next_vict, next_room, blow in COMBO:
        if chance < below:
            handler_game.act(end_vict, ch, None, victim, merc.TO_VICT)
            handler_game.act(end_room, ch, None, victim, merc.TO_NOTVICT)
            state_checks.WAIT_STATE(victim, beats)
            return True
        if victim.in_room != ch.in_room:
            return True
        handler_game.act(next_vict, ch, None, victim, merc.TO_VICT)
        if blow is None:
            handler_game.act(next_room, ch, None, victim, merc.TO_VICT)
            for _blow in range(3):
                _fight().named_blow(ch, victim, game_utils.number_range(70, 95), merc.DAM_BASH, "pummeling blow")
            state_checks.WAIT_STATE(victim, 6)
            return True
        handler_game.act(next_room, ch, None, victim, merc.TO_NOTVICT)
        low, high, noun = blow
        _fight().named_blow(ch, victim, game_utils.number_range(low, high), merc.DAM_BASH, noun)
    return True


# --- the lords of the Obsidian Palace and others ----------------------------------------------


@api.special("spec_agamemnon")
def spec_agamemnon(ch: Npc) -> bool:
    """KBK special.c 4391-4451: its pincers, or a disembowelment that leaves
    the victim weaker (impale's affect, -4 dexterity and strength, 7 hours;
    none on one the blow took out of the game)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    h = _h()
    if game_utils.number_percent() == 1:
        _state().do(ch, "zecho", "You hear a horrible scuttling sound of something crawling.")
    victim = h.first_attacker(ch)
    if ch.position != merc.POS_FIGHTING or victim is None:
        return False
    if game_utils.number_percent() > 65:
        return True
    truestrike = _fight().DAM_TRUESTRIKE
    if game_utils.number_percent() < 60:
        handler_game.act(
            "$n brings its appendages around in a deadly assault, pincering $N between its claws!",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        handler_game.act(
            "$n brings its appendages around in a deadly assault, pincering you between its claws!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        _fight().named_blow(ch, victim, game_utils.number_range(120, 170), truestrike, "left pincer")
        _fight().named_blow(ch, victim, game_utils.number_range(190, 210), truestrike, "right pincer")
        state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE * 2)
        return True
    if game_utils.number_percent() > 85:
        handler_game.act(
            "$n attempts to disembowel $N with a slashing pincer, but $E evades it!", ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act(
            "$n attempts to disembowel you with a slashing pincer, but you evade it!", ch, None, victim, merc.TO_VICT
        )
        _fight().named_blow(ch, victim, 0, merc.DAM_SLASH, "disembowelment")
        return True
    handler_game.act(
        "$n disembowels $N with a sharp pincer, as blood begins to gush from $S wound!",
        ch,
        None,
        victim,
        merc.TO_NOTVICT,
    )
    handler_game.act(
        "$n disembowels you with a sharp pincer, as blood begins to gush from your wound!",
        ch,
        None,
        victim,
        merc.TO_VICT,
    )
    _fight().named_blow(ch, victim, game_utils.number_range(150, 240), truestrike, "disembowelment")
    if h.present(victim):
        skill = _state().AFT_SKILL
        for location in (merc.APPLY_DEX, merc.APPLY_STR):
            victim.affect_add(handler.init_affect("impale", ch.level, 7, location=location, modifier=-4, aftype=skill))
    return True


@api.special("spec_meph")
def spec_meph(ch: Npc) -> bool:
    """KBK special.c 4453-4511: no shield of fire lasts near it; then fire
    of a spell, or a pillar of flame that burns (incinerate's affect, -5
    strength, 3 hours), after which it does more at this turn."""
    magic = api.pack_module("kbk/lib/magic.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    h = _h()
    victim = ch.fighting
    if victim is None:
        return False
    for rmfire in _state().people(ch.in_room):
        if rmfire.is_affected("fireshield"):
            rmfire.affect_strip("fireshield")
        if rmfire.is_affected("shield of flames"):
            rmfire.affect_strip("shield of flames")
    number = game_utils.number_range(0, 6)
    spell = "nova"
    if number == 1:
        handler_game.act("$n raises $s hands and fire envelops the room!", ch, None, None, merc.TO_ALL)
        spell = "fireball"
    elif number == 2:
        handler_game.act(
            "$n draws upon the heat of the room and a towering vortex of flame forms!", ch, None, None, merc.TO_ROOM
        )
        h.say(ch, "Burn!")
        spell = "spire of flames"
    elif number in (3, 4, 5):
        handler_game.act(
            "$N throws back his head and cackles as a pillar of flame consumes $n!", victim, None, ch, merc.TO_ROOM
        )
        handler_game.act(
            "$n throws back his head and cackles as a pillar of flame consumes you!", ch, None, victim, merc.TO_VICT
        )
        _fight().named_blow(ch, victim, game_utils.number_range(200, 300), merc.DAM_FIRE, "flames of the apocalypse")
        if h.present(victim):
            victim.affect_add(
                handler.init_affect(
                    "incinerate",
                    ch.level,
                    3,
                    location=merc.APPLY_STR,
                    modifier=-5,
                    aftype=_state().AFT_MALADY,
                )
            )
        return False
    if not h.known(spell):
        return False
    magic.cast_spell(spell, ch.level, ch, victim)
    return True


@api.special("spec_baalzebub")
def spec_baalzebub(ch: Npc) -> bool:
    """KBK special.c 4513-4567: it gouges an eye of one who fights it and
    sees, or stabs."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    if game_utils.number_percent() > 85 or ch.position != merc.POS_FIGHTING:
        return False
    victim = next(
        (vch for vch in _state().people(ch.in_room) if not vch.is_affected(AffectFlag.BLIND) and vch.fighting is ch),
        None,
    )
    if victim is None:
        return False
    f = _fight()
    if game_utils.number_range(0, 1) == 0:
        handler_game.act("$n attempts to gouge at your eye.", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n attempts to gouge at $N's eye.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("You are blinded.", ch, None, victim, merc.TO_VICT)
        handler_game.act("$N appears to be blinded.", ch, None, victim, merc.TO_NOTVICT)
        victim.affect_add(
            handler.init_affect(
                "gouge",
                ch.level,
                game_utils.c_div(ch.level, 25),
                location=merc.APPLY_HITROLL,
                modifier=-5,
                bitvector=int(AffectFlag.BLIND),
                aftype=_state().AFT_MALADY,
            )
        )
        _state().improve(ch, "gouge", True, 1)
        f.one_hit_new(ch, victim, "gouge", f.HIT_NOSPECIALS, f.HIT_UNBLOCKABLE, f.HIT_NOADD, 120, "eye gouge")
    else:
        handler_game.act("$n unleashes with a viscious stab.", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n unleashes with a viscious stab on $N.", ch, None, victim, merc.TO_NOTVICT)
        f.one_hit_new(ch, victim, "stab", f.HIT_NOSPECIALS, f.HIT_UNBLOCKABLE, f.HIT_NOADD, 200, "vicious stabbing")
    return True


@api.special("spec_obsidian_prince")
def spec_obsidian_prince(ch: Npc) -> bool:
    """KBK special.c 4634-4692: each turn of a fight counts down to its
    ascension (TIMER); at 1 the devil kills all here but its own kind, and
    the count starts again at 50."""
    h = _h()
    if ch.fighting is None:
        return False
    TIMER["obsidian prince"] -= 1
    left = TIMER["obsidian prince"]
    if left == 45:
        handler_game.act(
            "The Obsidian Prince raises his eyes to the skies, as the crimson clouds loom ominously.",
            ch,
            None,
            None,
            merc.TO_ROOM,
        )
        h.say(ch, "The time of my ascension approaches!")
        return True
    if left == 25:
        handler_game.act(
            "The Obsidian Prince raises his hand in the air, and a ball of black light forms, growing ever larger.",
            ch,
            None,
            None,
            merc.TO_ROOM,
        )
        h.say(ch, "I will consume your soul!")
        return True
    if left == 10:
        handler_game.act(
            "The ball of black light seems to fold in upon itself, forming some sort of portal.",
            ch,
            None,
            None,
            merc.TO_ALL,
        )
        return True
    if left == 1:
        h.say(ch, "I reign victorious!")
        handler_game.act(
            "The portal opens and a hulking greater ice devil steps out, chittering viciously to itself.",
            ch,
            None,
            None,
            merc.TO_ALL,
        )
        handler_game.act(
            "Regarding you disdainfully, the devil kneels before the Obsidian Prince.", ch, None, None, merc.TO_ALL
        )
        handler_game.act("The Obsidian Prince smirks and says 'Kill them all.'", ch, None, None, merc.TO_ALL)
        for victim in _state().people(ch.in_room):
            if not h.present(victim) or (victim.is_npc() and _state().mob_vnum(victim) == ch.vnum):
                continue
            if victim.is_immortal() and not ch.can_see(victim):
                handler_game.act(
                    "The devil gestures at $n, uttering a word of power.", victim, None, None, merc.TO_NOTVICT
                )
            victim.send("The devil gestures at you, uttering a word of power.\n")
            handler_game.act(
                "$n gets a horrible expression on his face and falls over, dead.", victim, None, None, merc.TO_NOTVICT
            )
            victim.send("You feel your mind begin to disintegrate under the torments of Hell.\n")
            _fight().raw_kill(ch, victim)
        TIMER["obsidian prince"] = 50
        return True
    if game_utils.number_percent() > 92:
        h.say(ch, "My vengeance is inexorable!")
        return True
    if game_utils.number_percent() > 94:
        h.say(ch, "Suffer!")
        return True
    return False


@api.special("spec_golden_knight")
def spec_golden_knight(ch: Npc) -> bool:
    """KBK special.c 4694-4801: a flurry (then not again while the trophy
    affect lasts), a jab, a doublethrust, or a spell of light."""
    magic = api.pack_module("kbk/lib/magic.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    victim = h.first_attacker(ch)
    if victim is None:
        return False
    f = _fight()
    if game_utils.number_percent() > 50:
        number = game_utils.number_range(0, 2)
        if number == 0:
            if ch.is_affected("trophy"):
                return False
            hits = game_utils.number_range(3, 7)
            handler_game.act("$n begins a wild flurry of attacks!", ch, None, None, merc.TO_ROOM)
            for _hit in range(hits):
                if not h.present(victim):
                    break
                if game_utils.number_percent() > 80:
                    f.damage(ch, victim, 0, "flurry", merc.DAM_NONE, True)
                    continue
                f.one_hit(ch, victim, "flurry")
            ch.affect_add(handler.init_affect("trophy", 0, 0))
            return True
        if number == 1:
            handler_game.act("$n jabs viciously at you with his sword!", ch, None, victim, merc.TO_VICT)
            handler_game.act("$n jabs viciously at $N with his sword!", ch, None, victim, merc.TO_NOTVICT)
            if game_utils.number_percent() > 90:
                f.damage(ch, victim, 0, "dragonsword", merc.DAM_LIGHT, True)
            else:
                f.damage(ch, victim, 80 + game_utils.number_percent() * 2, "dragonsword", merc.DAM_LIGHT, True)
            return True
        handler_game.act(
            "$n brings both his swords together into your body in an attempt to doublethrust you!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        handler_game.act(
            "$n brings both his swords together into $N's body in an attempt to doublethrust $M!",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        if game_utils.number_percent() > 90:
            f.damage(ch, victim, 0, "honorable combat", merc.DAM_LIGHT, True)
        else:
            f.damage(ch, victim, 50 + game_utils.number_percent() * 2, "honorable combat", merc.DAM_LIGHT, True)
            if h.present(victim):
                f.damage(ch, victim, 50 + game_utils.number_percent() * 2, "honorable combat", merc.DAM_LIGHT, True)
        return True
    number = game_utils.number_range(0, 4)
    if number > 3:
        return True
    spell = ("crushing hand", "crushing hand", "ray of truth", "wrath")[number]
    if not h.known(spell):
        return False
    magic.cast_spell(spell, ch.level, ch, victim)
    return True


@api.special("spec_ishmael")
def spec_ishmael(ch: Npc) -> bool:
    """KBK special.c 4349-4389: while no phantasmal is here, each player here
    meets the phantasmal of a worst nightmare (3500 hit points, more for one
    of little intelligence), which attacks."""
    h = _h()
    if ch.fighting is None:
        return False
    here = _state().people(ch.in_room)
    if any(vch.is_npc() and _state().mob_vnum(vch) == OBSIDIAN_PHANTASMAL for vch in here):
        return True
    handler_game.act(
        "$n grins evilly before raising his hands and speaking a word of unholy power.", ch, None, None, merc.TO_ROOM
    )
    for victim in here:
        if victim.is_npc() or not h.present(victim):
            continue
        phantasmal = object_creator.create_mobile(instance.npc_templates[OBSIDIAN_PHANTASMAL])
        cast("Room", victim.in_room).put(phantasmal)  # Room: a player who fights is in one
        phantasmal.max_hit = game_utils.number_range(3500, (50 - victim.stat(merc.STAT_INT)) * 100)
        phantasmal.hit = phantasmal.max_hit
        handler_game.act(
            "$n's worst nightmare steps from the shadows to confront $m.", victim, None, None, merc.TO_ROOM
        )
        victim.send("Your worst nightmare steps from the shadows to confront you.\n")
        fight.multi_hit(phantasmal, victim, merc.TYPE_UNDEFINED)
    return True


# --- the other fighters ------------------------------------------------------------------------


@api.special("spec_ranger")
def spec_ranger(ch: Npc) -> bool:
    """KBK special.c 5520-5559: a pugil with a staff, else a bearcharge; a
    serpent strike; or herbs that heal 300."""
    victim = ch.fighting
    if victim is None or game_utils.number_percent() > 20:
        return False
    action = game_utils.number_range(0, 2)
    f = _fight()
    if action == 0:
        wield = ch.get_eq("main_hand")
        if wield is None:
            return False
        if wield.value[0] == "staff":
            f.one_hit_new(ch, victim, "pugil", f.HIT_NOSPECIALS, f.HIT_UNBLOCKABLE, f.HIT_NOADD, 120, "pugil")
        else:
            f.named_blow(ch, victim, game_utils.number_range(40, 80), merc.DAM_BASH, "bearcharge")
            _state().add_wait_state(victim, merc.PULSE_VIOLENCE * 2)
    elif action == 1:
        f.named_blow(ch, victim, game_utils.number_range(80, 100), merc.DAM_BASH, "serpent strike")
    else:
        ch.hit = min(ch.hit + 300, ch.max_hit)
        handler_game.act("$n applies herbs to $mself.", ch, None, None, merc.TO_ROOM)
    return True


MASTER_WORDS = (
    "You don't have the skill to defeat me.",
    "Your form is pathetic.",
    "I outmatch you by tenfold.",
    "I'm going to enjoy full looting you, weakling.",
    "I'm overpowered.",
)


@api.special("spec_master_warrior")
def spec_master_warrior(ch: Npc) -> bool:
    """KBK special.c 5561-5654: a feint, a crushing assault, a jaw smash, a
    new aim, a battle cry, or words. KBK never gives gsn_feint a skill, so the
    feint's affect is of skill 0 ("reserved"). The aim, as in KBK, sets the
    first player of the victim's group to fight the victim."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    h = _h()
    victim = ch.fighting
    if victim is None:
        return False
    action = game_utils.number_range(0, 5)
    f = _fight()
    skill = _state().AFT_SKILL
    if action == 0:
        ch.affect_add(handler.init_affect("reserved", ch.level, 1, aftype=skill, strippable=False))
    elif action == 1:
        f.one_hit_new(
            ch, victim, merc.TYPE_UNDEFINED, f.HIT_NOSPECIALS, f.HIT_UNBLOCKABLE, f.HIT_NOADD, 125, "crushing assault"
        )
        state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE * 2)
    elif action == 2:
        f.one_hit_new(
            ch, victim, merc.TYPE_UNDEFINED, f.HIT_NOSPECIALS, f.HIT_UNBLOCKABLE, f.HIT_NOADD, 250, "jaw smash"
        )
    elif action == 3:
        group = next((g for g in _state().characters() if g.is_same_group(victim) and not g.is_npc()), None)
        if group is None:
            return False
        fight.stop_fighting(ch, False)
        fight.stop_fighting(group, False)
        fight.set_fighting(group, victim)
        handler_game.act("$n starts aiming at you!", ch, None, group, merc.TO_VICT)
        handler_game.act("$n starts aiming at $N.", ch, None, group, merc.TO_NOTVICT)
    elif action == 4:
        if ch.is_affected("berserk"):
            return spec_master_warrior(ch)
        handler_game.act("$n lets out a savage battle cry!", ch, None, None, merc.TO_ALL)
        for location in (merc.APPLY_HITROLL, merc.APPLY_DAMROLL):
            ch.affect_add(handler.init_affect("berserk", ch.level, 12, location=location, modifier=20, aftype=skill))
    else:
        words = game_utils.number_range(0, 5)
        if words > 4:
            return False
        h.say(ch, MASTER_WORDS[words])
    return True


@api.special("spec_marshall")
def spec_marshall(ch: Npc) -> bool:
    """KBK special.c 5656-5700: words of the law, the hand of vengeance on a
    criminal, else a drum. KBK draws until it picks one who fights it, and
    hangs when no one here does; here it does nothing then."""
    magic = api.pack_module("kbk/lib/magic.py")
    h = _h()
    if ch.fighting is None:
        return False
    if not any(vch.fighting is ch for vch in _state().people(ch.in_room)):
        return False
    vch = None
    while vch is None:
        vch = h.attacker(ch)
    number = game_utils.number_percent()
    if number < 5:
        h.say(ch, "You are breaking the Law! Leave now or be punished!")
        return True
    if number < 10 and game_utils.number_bits(2) == 0:
        h.say(ch, "%s, you must pay for your crimes!" % _state().original_name(vch))
        _state().do(ch, "wanted", vch.name)
    if vch.act & _state().flag(api.PlrFlag, "criminal"):
        handler_game.act("$n points at $N and says, 'Defend the Protectorate!'", ch, None, vch, merc.TO_NOTVICT)
        handler_game.act("$n points at you and says, 'Defend the Protectorate!", ch, None, vch, merc.TO_VICT)
        magic.cast_spell("hand of vengeance", ch.level, ch, vch)
        return True
    return bool(h.spec("spec_drum", ch))


@api.special("spec_monk")
def spec_monk(ch: Npc) -> bool:
    """KBK special.c 1525-1551: a palm (not while its palm lasts), a throw or
    a kick."""
    if ch.fighting is None:
        return False
    action = game_utils.number_range(0, 2)
    if ch.is_affected("palm"):
        action += 1
    _state().do(ch, ("palm", "throw", "kick", "kick")[action])
    return True


@api.special("spec_chimera")
def spec_chimera(ch: Npc) -> bool:
    """KBK special.c 1553-1588: its goat head rams, its dragon head breathes
    fire, or its tail lashes."""
    magic = api.pack_module("kbk/lib/magic.py")
    h = _h()
    if ch.fighting is None:
        return False
    action = game_utils.number_range(0, 3)
    vch = h.attacker(ch) or ch.fighting
    if action == 0:
        _state().do(ch, "ram", vch.name)
    elif action == 1:
        handler_game.act("$n's dragon head opens it's giant maw.", ch, None, None, merc.TO_ROOM)
        magic.cast_spell("fire breath", ch.level, ch, vch)
    elif action == 2:
        _state().do(ch, "tail", vch.name)
    return True


def _trophy(ch: Npc) -> None:
    """The titan's trophy affect: only a mark, for 2 hours, that it spoke."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch.affect_add(handler.init_affect("trophy", 0, 2))


@api.special("spec_titan")
def spec_titan(ch: Npc) -> bool:
    """KBK special.c 3340-3466: out of a fight, now and then words (then not
    again while its trophy affect lasts); in one, a crush, a wind or a bolt
    of acid."""
    magic = api.pack_module("kbk/lib/magic.py")
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    h = _h()
    if ch.fighting is None:
        if h.last_fought(ch) is not None:
            if game_utils.number_percent() > 5 or ch.is_affected("trophy"):
                return False
            if game_utils.number_percent() > 50:
                extra.myell(ch, "Come back puny mortals and feed my hungry stomach!")
            else:
                extra.myell(ch, "You fight like mortals and flee like children!")
            _trophy(ch)
            return True
        if game_utils.number_percent() > 5 or ch.is_affected("trophy"):
            return False
        number = game_utils.number_range(0, 5)
        if number in (0, 1):
            _state().do(ch, "yell", "Release me mortals or suffer my wrath!")
        elif number == 3:
            _state().do(ch, "yell", "I shall crush you like twigs and feast on your corpses mortal fools!")
        else:
            _state().do(ch, "yell", "Ni Sothoth Den Cael Yog Nar Sethan!")
        _trophy(ch)
        return True
    victim = h.attacker(ch)
    if victim is None:
        return False
    spell = {1: "crush", 2: "windwall", 3: "acid blast"}.get(game_utils.number_range(0, 4))
    if spell is None or not h.known(spell):
        return False
    if spell == "acid blast":
        handler_game.act("$n hurls a bolt of seething acid at $N!", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$n hurls a bolt of seething acid at you!", ch, None, victim, merc.TO_VICT)
        handler_game.act("You hurl a bolt of seething acid at $N!", ch, None, victim, merc.TO_CHAR)
    elif spell == "windwall":
        handler_game.act("$n breathes out and releases a blast of gale force wind!", ch, None, None, merc.TO_ROOM)
        handler_game.act("You breath out and release a blast of gale force wind!", ch, None, None, merc.TO_CHAR)
    else:
        chance = 50 + (ch.level - victim.level) * 3
        if game_utils.number_percent() > chance:
            return False
        dam = game_utils.dice(ch.level, 8)
        if handler_magic.saves_spell(ch.level, victim, merc.DAM_BASH):
            dam = game_utils.c_div(dam, 2)
        handler_game.act("$n grabs hold of $N and slams $M to the ground!", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("You grab hold of $N and slam $M to the ground!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n grabs hold of you and slams you to the ground!", ch, None, victim, merc.TO_VICT)
        _fight().damage(ch, victim, dam, "crush", merc.DAM_BASH, True)
        state_checks.WAIT_STATE(ch, 24)
        state_checks.WAIT_STATE(victim, 12)
        return True
    magic.cast_spell(spell, ch.level, ch, victim)
    return True


@api.special("spec_cockatrice")
def spec_cockatrice(ch: Npc) -> bool:
    """KBK special.c 5384-5408: its gaze petrifies (hold person's affect,
    named petrification, until the next tick)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    victim = ch.fighting
    if victim is None or game_utils.number_percent() >= 25:
        return False
    handler_game.act("$n petrifies you with its piercing gaze!", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n petrifies $N with its piercing gaze!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("You petrify $N with your piercing gaze!", ch, None, victim, merc.TO_CHAR)
    victim.affect_add(handler.init_affect("hold person", ch.level, 0, aftype=_state().AFT_MALADY, name="petrification"))
    return True


@api.special("spec_practice_dummy")
def spec_practice_dummy(ch: Npc) -> bool:
    """KBK special.c 5466-5475: it is whole again at each turn."""
    if ch.hit < ch.max_hit:
        ch.hit = ch.max_hit
        return True
    return False


@api.special("spec_healer_mercenary")
def spec_healer_mercenary(ch: Npc) -> bool:
    """KBK special.c 5410-5464: it casts on its master: fly, heal, cure
    blindness, bless or cure critical (KBK's switch falls through), a heal
    only below 60% of the master's life. An immortal master sees the
    spell's name."""
    magic = api.pack_module("kbk/lib/magic.py")
    h = _h()
    master = _state().by_id(ch.master)
    if master is None or master.in_room != ch.in_room:
        return False
    if game_utils.number_percent() <= 38:
        return False
    number = game_utils.number_range(0, 4)
    if number == 0 and not master.is_affected(AffectFlag.FLYING):
        spell = "fly"
    elif number in (0, 1):
        spell = "heal"
    elif number == 2 and master.is_affected(AffectFlag.BLIND):
        spell = "cure blindness"
    elif number in (2, 3) and not master.is_affected("bless"):
        spell = "bless"
    else:
        spell = "cure critical"
    if not h.known(spell):
        return False
    if spell in ("heal", "cure critical") and master.hit > master.max_hit * 0.60:
        return False
    if master.is_immortal():
        master.send("(")
        master.send(spell.capitalize())
        master.send(") ")
    handler_game.act("$n closes $s eyes for a moment and nods at $N.", ch, None, master, merc.TO_NOTVICT)
    handler_game.act("$n closes $s eyes for a moment and nods at you.", ch, None, master, merc.TO_VICT)
    magic.cast_spell(spell, ch.level, ch, master)
    return True


ELEMENTALS = {2902: "fireball", 2903: "hydrolic ram", 2904: "windwall", 2905: "earthmaw"}


@api.special("spec_elemental")
def spec_elemental(ch: Npc) -> bool:
    """KBK special.c 5477-5518: a summoned elemental casts its element's
    spell, and waits its beats; it does more at this turn. (KBK tests the
    spell's number against 0 where skill_lookup gives -1; a spell not in the
    table is cast by none here.)"""
    magic = api.pack_module("kbk/lib/magic.py")
    h = _h()
    victim = ch.fighting
    if victim is None or game_utils.number_percent() > 65:
        return False
    spell = ELEMENTALS.get(ch.vnum)
    if spell is None or not h.known(spell):
        return False
    magic.cast_spell(spell, ch.level, ch, victim)
    state_checks.WAIT_STATE(ch, const.skill_table[spell].beats)
    return False
