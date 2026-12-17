"""KBK's special procedures of casters and great foes (KBK special.c): the ones
that cast, summon, breathe and strike from afar.

A spell is cast by its name through the skill table (specials_helpers
cast_spell): one that has no code here yet does nothing, and works as soon as
another part of the port gives it its code. Where KBK's C hands a spell no
victim (NULL, or a pointer that is no character), the spell gets None: KBK's
spells of that kind (unholy fire, windwall, fireball, iceball, deathspell)
strike the whole room and do not read it.

KBK's ch->last_fought is read where KBK reads it (bane, darokin, hydra,
drannor wraith, titan); KBK sets it in violence_update (fight.c 247), which
is the combat core's: until that is ported, no mob has one.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, handler_magic, instance, merc, object_creator, state_checks
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

MOB_VNUM_SLAYER = 2920  # KBK merc.h 855
MOB_VNUM_BONES = 13725  # KBK merc.h 880
OBJ_VNUM_HEAVENLY_SCEPTRE = 23263  # KBK merc.h 1434


def _h() -> types.ModuleType:
    return api.pack_module("kbk/lib/specials_helpers.py")


def _fight() -> types.ModuleType:
    return api.pack_module("kbk/lib/fight.py")


def _room(ch: Living) -> Room:
    return cast("Room", ch.in_room)  # Room: a mob at its turn of mobile_update is in a room


def _half(saved: bool, dam: int) -> int:
    """KBK ``saves_spell(...) ? dam / 2 : dam``."""
    return game_utils.c_div(dam, 2) if saved else dam


def _known(name: str) -> str | None:
    """KBK ``sn = skill_lookup(name)``: the name, or None for -1."""
    return name if _h().known(name) else None


def _slayer(ch: Living) -> Npc | None:
    """KBK create_mobile(get_mob_index(MOB_VNUM_SLAYER)) at ``ch``'s side, as
    its charmed follower; None when the area of the slayer is not here."""
    template = instance.npc_templates.get(MOB_VNUM_SLAYER)
    if template is None:
        return None
    mob = object_creator.create_mobile(template)
    _room(ch).put(mob)
    mob.leader = mob.master = ch.instance_id
    mob.affected_by |= AffectFlag.CHARM
    return mob


def _slayer_here(ch: Living) -> bool:
    state = api.pack_module("kbk/lib/state.py")
    return any(vch.is_npc() and state.mob_vnum(vch) == MOB_VNUM_SLAYER for vch in state.people(ch.in_room))


def _foe_spell(ch: Npc, odds: int, high: int, spells: tuple[str, ...], default: str, level: int | None = None) -> bool:
    """The common shape of KBK's later specials (warder, seneschal, outlaw,
    sage, familiar, stalker, phantom, grand assassin, cast_cold): at odds of
    ``odds`` in 100, in a fight, at the first who fights it, the spell of
    number_range(0, high) (``default`` past the list)."""
    magic = api.pack_module("kbk/lib/magic.py")
    h = _h()
    if game_utils.number_percent() > odds:
        return False
    if ch.position != merc.POS_FIGHTING:
        return False
    victim = h.first_attacker(ch)
    if victim is None:
        return False
    number = game_utils.number_range(0, high)
    spell = spells[number] if number < len(spells) else default
    if not h.known(spell):
        return False
    magic.cast_spell(spell, ch.level if level is None else level, ch, victim)
    return True


# --- the law and the bishops ----------------------------------------------------------------


@api.special("spec_enforcer")
def spec_enforcer(ch: Npc) -> bool:
    """KBK special.c 1231-1265: a guard will not follow a criminal, and
    attacks one it sees."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    if not ch.is_awake() or ch.fighting is not None:
        return False
    criminal = int(api.pack_module("kbk/lib/state.py").flag(api.PlrFlag, "criminal"))
    leader = state.by_id(ch.leader)
    if leader is not None and leader.act & criminal:
        leader.send("Guards will not follow a CRIMINAL!\n")
        ch.affected_by &= ~AffectFlag.CHARM
        state.do(ch, "follow", "self")
    victim = next(
        (vch for vch in state.people(ch.in_room) if not vch.is_npc() and vch.act & criminal and ch.can_see(vch)), None
    )
    if victim is None:
        return False
    ch.comm &= ~api.CommFlag.NOSHOUT
    extra.myell(ch, "%s is a criminal!  PROTECT THE INNOCENT!!" % victim.name)
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
    return True


@api.special("spec_bishop")
def spec_bishop(ch: Npc) -> bool:
    """KBK special.c 1788-1811: with the heavenly sceptre held, a word of
    god; else a cleric's spell."""
    if ch.fighting is None:
        return False
    sceptre = ch.get_eq("held")
    if sceptre is not None and sceptre.vnum == OBJ_VNUM_HEAVENLY_SCEPTRE and game_utils.number_bits(2) == 0:
        if not ch.is_affected("heavenly wrath") and game_utils.number_percent() < 50:
            _h().say(ch, "I am the wrath of god")
        else:
            _h().say(ch, "Feel the force of god")
        return True
    return bool(_h().spec("spec_cast_cleric", ch))


@api.special("spec_godfather")
def spec_godfather(ch: Npc) -> bool:
    """KBK special.c 1754-1786: it casts gsn_revolt at a player who fights
    it. KBK never gives gsn_revolt a skill (const.c has none), so it is 0,
    "reserved", and the cast does nothing (spell_null)."""
    magic = api.pack_module("kbk/lib/magic.py")
    state = api.pack_module("kbk/lib/state.py")
    if ch.position != merc.POS_FIGHTING:
        return False
    victim = None
    for vch in state.people(ch.in_room):
        if vch.is_npc():
            continue
        if vch.fighting is ch and game_utils.number_bits(2) == 0:
            victim = vch
            break
    if victim is None:
        return False
    if _fight().check_absorb(ch, victim, "reserved"):
        return False
    magic.cast_spell("reserved", 52, ch, victim)
    return True


# --- spell pickers ----------------------------------------------------------------------------

PRESERVER = ((60, "acid blast"),) * 3 + ((63, "firestream"), (57, "earthmaw"), (55, "blindness"), (55, "concatenate"))


@api.special("spec_preserver")
def spec_preserver(ch: Npc) -> bool:
    """KBK special.c 1269-1324."""
    magic = api.pack_module("kbk/lib/magic.py")
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    victim = h.attacker(ch)
    if victim is None:
        return False
    level, spell = PRESERVER[game_utils.number_range(0, 6)]
    if not h.known(spell) or _fight().check_absorb(ch, victim, spell):
        return False
    magic.cast_spell(spell, level, ch, victim)
    return True


@api.special("spec_fallen_angel")
def spec_fallen_angel(ch: Npc) -> bool:
    """KBK special.c 1372-1405: unholy fire, windwall (both given no victim,
    as KBK's NULL) or a breath of gas."""
    magic = api.pack_module("kbk/lib/magic.py")
    h = _h()
    if ch.fighting is None:
        return False
    num = game_utils.number_percent()
    if num >= 50:
        return False
    if num < 10:
        h.say(ch, "Burn in Hell!")
        magic.cast_spell("unholy fire", 60, ch, None)
        return True
    if num < 30:
        handler_game.act("$n rise up on $s blackened wings and beats them into the air!", ch, None, None, merc.TO_ROOM)
        magic.cast_spell("windwall", 60, ch, None)
        return True
    handler_game.act("$n hisses and a steaming green gas explodes forth!", ch, None, None, merc.TO_ROOM)
    return bool(h.spec("spec_breath_gas", ch))


DAROKIN = (
    "concatenate",
    "concatenate",
    "fireball",
    "fireball",
    "windwall",
    "blindness",
    "cone of cold",
    "acid blast",
    "firestream",
    "firestream",
)


@api.special("spec_darokin")
def spec_darokin(ch: Npc) -> bool:
    """KBK special.c 1652-1752: out of a fight it summons the one it last
    fought; in one, a familiar when no one is picked, else a spell."""
    magic = api.pack_module("kbk/lib/magic.py")
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    h = _h()
    familiar = "familiar" if game_utils.number_range(0, 8) < 6 and h.known("familiar") else None
    if ch.position != merc.POS_FIGHTING:
        victim = h.last_fought(ch)
        if victim is None:
            return False
        if game_utils.number_percent() < 20:
            return False
        if victim.in_room is None or victim.in_room.area != _room(ch).area:
            return False
        if victim.fighting is not None or victim.position == merc.POS_FIGHTING:
            return False
        if handler_magic.saves_spell(ch.level, victim, merc.DAM_OTHER):
            return False
        handler_game.act("$n has summoned you!", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n disappears!", victim, None, None, merc.TO_ROOM)
        state.move(victim, _room(ch))
        victim.do_look("auto")
        extra.myell(victim, "Help! I'm being summoned by %s!" % ch.short_descr)
        fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
        return True
    victim = h.attacker(ch)
    if victim is None and familiar is None:
        return False
    if victim is None:
        magic.cast_spell("familiar", ch.level, ch, None)
        return True
    spell = DAROKIN[game_utils.number_range(0, 9)]
    if not h.known(spell):
        return False
    magic.cast_spell(spell, ch.level, ch, victim)
    return True


BANE_OMENS = (
    (15, "You feel a cold chill pass over your soul as something unspeakable stirs nearby.\n"),
    (20, "A demonic laugh echoes softly around you, only to fade as a blue light flares in the distance.\n"),
    (26, "You feel something powerful and malevolent watching you from the darkness around you.\n"),
    (30, "An awesome force of pure darkness clutches your soul but then passes on...\n"),
    (
        35,
        "Something powerful demands your servitude, but it quickly fades as a green light flashes in a nearby tower.\n",
    ),
    (41, "You feel the prescence of a divine power seeking something in the ruins...\n"),
)


@api.special("spec_bane")
def spec_bane(ch: Npc) -> bool:
    """KBK special.c 1813-1958, with KBK's loops as they run:

    - At peace and with no foe, now and then it chills the first player in
      its area (char_list's order).
    - Not fighting, it walks char_list's head and the room of that head
      (``vch_next = vch->next_in_room``): one of its own group in its room
      (itself too, as KBK's is_same_group says) may yell and be attacked.
    - Not fighting, with a foe, it summons that foe's group in its area.
    - Else a spell, or a slayer to serve it. Its room spells (deathspell,
      iceball, fireball) are cast with no victim when no one is picked."""
    magic = api.pack_module("kbk/lib/magic.py")
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    h = _h()
    room = _room(ch)
    foe = h.last_fought(ch)
    if ch.fighting is None and foe is None:
        if game_utils.number_percent() > 2 and game_utils.number_percent() > 10:
            return False
        for vch in state.characters():
            if vch.in_room is None or vch.in_room.area != room.area or vch.is_npc():
                continue
            num = game_utils.number_range(0, 40)
            vch.send(next(text for below, text in BANE_OMENS if num < below))
            return True
    if ch.position == merc.POS_SLEEPING:
        return False
    if ch.fighting is None:
        everyone = state.characters()
        head = everyone[0] if everyone else None
        if head is not None and head.in_room is room:
            here = state.people(room)
            for vch in here[here.index(head) :] if head in here else []:
                if not ch.is_same_group(vch) or game_utils.number_bits(2) != 0:
                    continue
                extra.myell(vch, "Help! %s is attacking me!" % ch.short_descr)
                fight.multi_hit(ch, vch, merc.TYPE_UNDEFINED)
                return True
    if ch.fighting is None and foe is not None:
        if game_utils.number_percent() > 5:
            return False
        for vch in state.characters():
            if not h.present(vch) or vch.in_room is None or vch.in_room.area != room.area:
                continue
            if vch.is_same_group(foe) and not handler_magic.saves_spell(ch.level, vch, merc.DAM_OTHER):
                handler_game.act("$n suddenly disappears!", vch, None, None, merc.TO_ROOM)
                vch.send("You have been summoned!\n")
                state.move(vch, room)
                vch.do_look("auto")
                handler_game.act("$n arrives suddenly!", vch, None, None, merc.TO_ROOM)
                num = game_utils.number_percent()
                who = state_checks.PERS(ch, vch)
                if num < 30:
                    extra.myell(vch, "Help! I've been summoned by %s!" % who)
                elif num < 70:
                    extra.myell(vch, "Help! I'm being attacked by %s!" % who)
                else:
                    extra.myell(vch, "NO! I'm being slayed by %s!" % who)
                fight.multi_hit(ch, vch, merc.TYPE_UNDEFINED)
        return True
    num = game_utils.number_percent()
    spell = None
    for below, name in ((10, "deathspell"), (20, "acid blast"), (30, "demonfire"), (40, "iceball"), (50, "fireball")):
        if num < below:
            spell = _known(name)
            break
    else:
        if 80 <= num < 90:
            h.say(ch, "Burn in the fires of hell!")
            spell = _known("unholy fire")
    if spell is None:
        if _slayer_here(ch):
            return False
        if game_utils.number_percent() > 80:
            handler_game.act("$n's eye's glow bright red but nothing happens.", ch, None, None, merc.TO_ROOM)
            return True
        handler_game.act(
            "$n's eyes glow bright red and a dark figure materialises beside $s!", ch, None, None, merc.TO_ROOM
        )
        _slayer(ch)
        return True
    vch = h.attacker(ch)
    if vch is None and spell not in ("deathspell", "iceball", "fireball"):
        return False
    magic.cast_spell(spell, ch.level, ch, vch)
    return True


@api.special("spec_rakshasa")
def spec_rakshasa(ch: Npc) -> bool:
    """KBK special.c 1960-1979: True when one who fights it is picked."""
    if ch.position != merc.POS_FIGHTING:
        return False
    return _h().attacker(ch) is not None


@api.special("spec_rakshasa_royal")
def spec_rakshasa_royal(ch: Npc) -> bool:
    """KBK special.c 1981-2063: KBK returns spec_rakshasa's answer before
    its spells, which are never reached and not ported."""
    if ch.position != merc.POS_FIGHTING:
        return False
    return spec_rakshasa(ch)


@api.special("spec_rakshasa_lich")
def spec_rakshasa_lich(ch: Npc) -> bool:
    """KBK special.c 2065-2158: as spec_rakshasa_royal, its spells are never
    reached and not ported."""
    if ch.position != merc.POS_FIGHTING:
        return False
    return spec_rakshasa(ch)


def _three_foes(ch: Npc) -> list[Living | None]:
    """KBK spec_beholder and spec_hydra: up to three who fight it, each at a
    draw of number_percent() < 30, in up to three passes of the room."""
    state = api.pack_module("kbk/lib/state.py")
    picked: list[Living | None] = [None, None, None]
    for _pass in range(3):
        if picked[2] is not None:
            break
        for victim in state.people(ch.in_room):
            if victim.fighting is ch and game_utils.number_percent() < 30:
                if None not in picked:
                    break
                picked[picked.index(None)] = victim
    return picked


BEHOLDER = ("blindness", "energy drain", "harm", "weaken", "harm", "slow", "change sex", "fireball", "iceball")


def _beholder_spell() -> tuple[str, str | None]:
    number = game_utils.number_bits(4)
    spell = BEHOLDER[number] if number < len(BEHOLDER) else "dispel magic"
    return spell, _known(spell)


@api.special("spec_beholder")
def spec_beholder(ch: Npc) -> bool:
    """KBK special.c 2160-2351: up to three eyes, three different spells.
    As KBK, the second eye's spell is told the first's sn, and the third
    eye's words name the first victim. A victim that an earlier eye took out
    of the game is not cast at."""
    magic = api.pack_module("kbk/lib/magic.py")
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    victim1, victim2, victim3 = _three_foes(ch)
    if victim1 is None:
        return False
    spell1, sn1 = _beholder_spell()
    spell2 = sn2 = spell3 = sn3 = None
    if victim2 is not None:
        while True:
            spell2, sn2 = _beholder_spell()
            if sn2 != sn1:
                break
    if victim3 is not None:
        while True:
            spell3, sn3 = _beholder_spell()
            if sn3 not in (sn2, sn1):
                break
    handler_game.act("$n turns one of it's eyestalks upon $N.", ch, None, victim1, merc.TO_NOTVICT)
    handler_game.act("$n turns one of it's eyestalks upon you.", ch, None, victim1, merc.TO_VICT)
    if sn1 is not None:
        magic.cast_spell(spell1, ch.level, ch, victim1)
    if victim2 is not None and sn2 is not None and spell2 and h.present(victim2):
        magic.cast_spell(spell2, ch.level, ch, victim2, as_sn=sn1)
    if victim3 is not None and sn3 is not None and spell3 and h.present(victim3):
        handler_game.act("$n turns one of it's eyestalks upon $N.", ch, None, victim1, merc.TO_NOTVICT)
        handler_game.act("$n turns one of it's eyestalks upon you.", ch, None, victim1, merc.TO_VICT)
        magic.cast_spell(spell3, ch.level, ch, victim3)
    return True


DEATHKNIGHT = (
    ("Die!", "power word kill", 50),
    *(("Fire!", "fireball", 0),) * 5,
    *(("Ice!", "iceball", 0),) * 4,
    *(("", "plague", 0),) * 3,
    *(("", "energy drain", 0),) * 2,
    *(("", "wither", 51),) * 2,
)


@api.special("spec_deathknight")
def spec_deathknight(ch: Npc) -> bool:
    """KBK special.c 2355-2418: with no one picked, spec_room_throw."""
    magic = api.pack_module("kbk/lib/magic.py")
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    victim = h.attacker(ch)
    if victim is None:
        return spec_room_throw(ch)
    words, spell, level = DEATHKNIGHT[game_utils.number_range(0, 16)]
    if words:
        h.say(ch, words)
    if not h.known(spell):
        return False
    magic.cast_spell(spell, level or ch.level, ch, victim)
    return True


SPECTRE_KING = ("blindness", "chill touch", "iceball", "energy drain", "cone of cold", "acid blast")


@api.special("spec_spectre_king")
def spec_spectre_king(ch: Npc) -> bool:
    """KBK special.c 2422-2471."""
    magic = api.pack_module("kbk/lib/magic.py")
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    victim = h.attacker(ch)
    if victim is None:
        return False
    number = game_utils.number_range(0, 8)
    spell = SPECTRE_KING[number] if number < len(SPECTRE_KING) else "frost breath"
    if not h.known(spell):
        return False
    magic.cast_spell(spell, ch.level, ch, victim)
    return True


@api.special("spec_room_throw")
def spec_room_throw(ch: Npc) -> bool:
    """KBK special.c 2476-2588: KBK returns FALSE after its draw; the throw
    below that return is never reached and not ported."""
    if ch.position != merc.POS_FIGHTING:
        return False
    game_utils.number_bits(2)
    return False


@api.special("spec_hydra")
def spec_hydra(ch: Npc) -> bool:
    """KBK special.c 2592-2740: away from a fight it slips back where it
    came from; in one, up to three heads. As KBK, the heads share one level
    (the last head's), and the second head's spell is told the first's sn."""
    magic = api.pack_module("kbk/lib/magic.py")
    h = _h()
    if ch.position != merc.POS_FIGHTING and h.last_fought(ch) is not None:
        return False
    if ch.position != merc.POS_FIGHTING:
        if game_utils.number_percent() < 30:
            return False
        handler_game.act(
            "$n swings it's heads about in anger then turns and slips back to where it came.",
            ch,
            None,
            None,
            merc.TO_ROOM,
        )
        ch.extract(True)
        return True
    level = ch.level
    victim1, victim2, victim3 = _three_foes(ch)
    if victim1 is None:
        return False
    number = game_utils.number_range(0, 3)
    if number == 0:
        spell1 = "acid blast"
    elif number == 1:
        spell1, level = "fireball", 50
    else:
        spell1 = "flame scorch"
    sn1 = _known(spell1)
    spell2, sn2 = "weaken", None
    if victim2 is not None and sn1 != "flame scorch":
        number = game_utils.number_range(0, 3)
        if number == 1:
            spell2, level = "poison", 53
        elif number == 2:
            spell2, level = "slow", 55
        elif number == 3:
            spell2, level = "weaken", 55
        sn2 = _known(spell2)
    spell3, sn3 = "dispel magic", None
    if victim3 is not None and sn1 != "flame scorch":
        number = game_utils.number_range(0, 4)
        if number == 1:
            spell3, level = "harm", 58
        elif number == 2:
            spell3, level = "iceball", 55
        else:
            spell3, level = "dispel magic", 54
        sn3 = _known(spell3)
    if sn1 == "flame scorch":
        handler_game.act("The hydra's heads swing around and rise up above you.", ch, None, None, merc.TO_ROOM)
        magic.cast_spell(spell1, ch.level, ch, victim1)
        return True
    if sn1 is not None:
        handler_game.act("$n brings it's massive red head down to bear upon $N!", ch, None, victim1, merc.TO_NOTVICT)
        handler_game.act("$n brings it's massive red head around to bear upon you!", ch, None, victim1, merc.TO_VICT)
        magic.cast_spell(spell1, level, ch, victim1)
    if victim2 is not None and sn2 is not None and h.present(victim2) and victim2.in_room is ch.in_room:
        handler_game.act("$n brings it's massive green head down to bear upon $N!", ch, None, victim2, merc.TO_NOTVICT)
        handler_game.act("$n brings it's massive green head around to bear upon you!", ch, None, victim2, merc.TO_VICT)
        magic.cast_spell(spell2, level, ch, victim2, as_sn=sn1)
    if victim3 is not None and h.present(victim3) and victim3.in_room is ch.in_room and sn3 is not None:
        handler_game.act("$n brings it's massive blue head down to bear upon $N!", ch, None, victim3, merc.TO_NOTVICT)
        handler_game.act("$n brings it's massive blue head around to bear upon you!", ch, None, victim3, merc.TO_VICT)
        magic.cast_spell(spell3, level, ch, victim3)
    return True


@api.special("spec_valere_knight")
def spec_valere_knight(ch: Npc) -> bool:
    """KBK special.c 2779-2827: a knight of the horn fades away out of a
    fight; in one with the Lord of Darkness (13718), it strikes him."""
    magic = api.pack_module("kbk/lib/magic.py")
    state = api.pack_module("kbk/lib/state.py")
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        if game_utils.number_percent() < 90:
            return False
        handler_game.act("$n sighs softly and $s body slowly fades away once again.", ch, None, None, merc.TO_ROOM)
        ch.extract(True)
        return True
    if game_utils.number_percent() > 5:
        return False
    bane = ch.fighting
    if bane is None or not bane.is_npc():
        return False
    if state.mob_vnum(bane) == 13718:
        number = game_utils.number_range(0, 3)
        if number in (0, 1):
            h.say(ch, "Pay for your evil against my people Lord of Darkness!")
            fight.multi_hit(ch, bane, merc.TYPE_UNDEFINED)
            fight.multi_hit(ch, bane, merc.TYPE_UNDEFINED)
        elif number == 2:
            handler_game.act("$n is surrounded in a bright halo of burning white light!", ch, None, None, merc.TO_ROOM)
            if not h.known("concatenate"):
                return False
            magic.cast_spell("concatenate", ch.level, ch, bane)
        else:
            if not h.known("wrath"):
                return False
            magic.cast_spell("wrath", ch.level, ch, bane)
    return True


@api.special("spec_bone_demon")
def spec_bone_demon(ch: Npc) -> bool:
    """KBK special.c 2829-2937: flailing arms, a kick, demonfire, a tide of
    blood, or it bursts into shards of bone. KBK's loop over what it carries
    (obj_to_room without obj_from_char, then extract_char) leaves nothing in
    the room: all it carries goes with it."""
    state = api.pack_module("kbk/lib/state.py")
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    vch = h.attacker(ch)
    if vch is None:
        return False
    room = _room(ch)
    chance = (ch.level - vch.level) * 5 + 50
    number = game_utils.number_range(1, 7)
    if number in (1, 2):
        if game_utils.number_percent() > chance:
            handler_game.act("$n's arms reach out and flail at $N but miss.", ch, None, vch, merc.TO_NOTVICT)
            handler_game.act("$n's arms reach out and flail at you but miss.", ch, None, vch, merc.TO_VICT)
            return False
        handler_game.act("$n's arms reach out and flail across $N's body!", ch, None, vch, merc.TO_NOTVICT)
        handler_game.act("$n's arms reach out and flail across your body!", ch, None, vch, merc.TO_VICT)
        for size in (6, 4, 2):
            if size != 6 and ch.in_room is not vch.in_room:
                continue
            dam = game_utils.dice(ch.level, size)
            _fight().damage(
                ch,
                vch,
                _half(handler_magic.saves_spell(ch.level, vch, merc.DAM_SLASH), dam),
                "flail arms",
                merc.DAM_SLASH,
            )
        return True
    if number in (3, 4):
        state.do(ch, "kick")
    elif number in (5, 6):
        handler_game.act("$n raises it's bone arms and calls forth the demons of hell!", ch, None, None, merc.TO_ROOM)
        if not h.known("demonfire"):
            return False
        dam = game_utils.dice(ch.level, 7)
        if handler_magic.saves_spell(ch.level, vch, merc.DAM_NEGATIVE):
            dam = game_utils.c_div(dam, 2)
        _fight().damage(ch, vch, dam, "demonfire", merc.DAM_NEGATIVE)
    elif ch.hit > 250:
        h.say(ch, "Come share your bones mortal!")
        handler_game.act(
            "$n raises it's bone arms and the bloody waters surge up around you!", ch, None, None, merc.TO_ROOM
        )
        dam = game_utils.dice(ch.level, 7)
        for other in state.people(room):
            if other is ch or not h.present(other) or other.in_room is not room:
                continue
            if fight.is_safe(other, ch):
                continue
            _fight().damage(
                ch,
                other,
                _half(handler_magic.saves_spell(ch.level, other, merc.DAM_OTHER), dam),
                "blood tide",
                merc.DAM_COLD,
            )
    else:
        handler_game.act(
            "$n's body suddenly shudders and explodes into shards of shattered bone!", ch, None, None, merc.TO_ROOM
        )
        dam = game_utils.dice(ch.level, 12)
        for other in state.characters():
            if not h.present(other) or other.in_room is None or other.in_room.area != room.area or other is ch:
                continue
            if other.in_room is room:
                saved = handler_magic.saves_spell(ch.level, other, merc.DAM_PIERCE)
                _fight().damage(ch, other, _half(saved, dam), "shattered bone", merc.DAM_PIERCE)
            else:
                other.send("You hear an explosive detonation and shattered bits of bone fall around you.\n")
        ch.extract(True)
    return True


@api.special("spec_drannor_wraith")
def spec_drannor_wraith(ch: Npc) -> bool:
    """KBK special.c 2939-2952: one with no foe sinks into the ground."""
    if ch.position == merc.POS_FIGHTING:
        return False
    if _h().last_fought(ch) is None and game_utils.number_percent() > 20:
        handler_game.act("$n slowly sinks into the ground with a long sad sigh.", ch, None, None, merc.TO_ROOM)
        ch.extract(True)
        return True
    return False


# --- Arkham's legion (Ceran) -------------------------------------------------------------------

NECROMANCER = (
    (28, "acid blast"),
    (0, "blindness"),
    (5, "blindness"),
    (15, "energy drain"),
    (24, "fireball"),
    (28, "acid blast"),
    (35, "frostbolt"),
    (28, "acid blast"),
    (28, "acid blast"),
)


def _not_own(ch: Living, victim: Living) -> bool:
    """KBK ``victim != ch && victim->leader != ch && victim->master != ch``."""
    return victim is not ch and victim.leader != ch.instance_id and victim.master != ch.instance_id


@api.special("spec_necromancer")
def spec_necromancer(ch: Npc) -> bool:
    """KBK special.c 2954-3159: the legion's necromancers (29723, 29731)
    speak a word of death to one who sees them; in a fight, a spell of
    their level. KBK's branch for animate dead is never reached (no case
    picks it) and is not ported."""
    magic = api.pack_module("kbk/lib/magic.py")
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        if ch.level < 45 or state.mob_vnum(ch) not in (29723, 29731):
            return False
        victim = None
        for vch in state.people(ch.in_room):
            if _not_own(ch, vch) and vch.can_see(ch) and game_utils.number_bits(2) == 0:
                victim = vch
                break
        if victim is None or not h.known("power word kill"):
            return False
        handler_game.act(
            "$n raises $s cowled face and burning red eyes turn upon you in hatred!", ch, None, None, merc.TO_ROOM
        )
        if not victim.is_npc():
            extra.myell(victim, "Help! %s is casting on me!" % ch.short_descr)
        magic.cast_spell("power word kill", 60 if victim.is_npc() else ch.level - 2, ch, victim)
        return True
    victim = h.attacker(ch)
    if victim is None:
        return False
    while True:
        min_level, spell = NECROMANCER[game_utils.number_range(0, 8)]
        if ch.level >= min_level:
            break
    if not h.known(spell):
        return False
    magic.cast_spell(spell, ch.level, ch, victim)
    return True


DEMONOLOGIST = (
    (20, "acid blast"),
    (0, "blindness"),
    (5, "disease"),
    (25, "demonfire"),
    (20, "fireball"),
    (35, "deathspell"),
    (10, "power word fear"),
    (45, ""),
    (45, ""),
    (20, "cone of cold"),
    (20, "acid blast"),
)


@api.special("spec_demonologist")
def spec_demonologist(ch: Npc) -> bool:
    """KBK special.c 3186-3337: the legion's demonologist (29732) burns the
    pentagram at players who see it (a fireball given no victim: KBK passes
    ``victim + 4``, no character); in a fight, a spell or a slayer. As KBK,
    once its loop draws the slayer (7 or 8) it calls one, whatever it draws
    after for its level."""
    magic = api.pack_module("kbk/lib/magic.py")
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        if ch.level < 51 or state.mob_vnum(ch) != 29732:
            return False
        if not any(_not_own(ch, vch) and vch.can_see(ch) and not vch.is_npc() for vch in state.people(ch.in_room)):
            return False
        if not h.known("fireball"):
            return False
        handler_game.act("$n intones a word of death and the pentegram flares up!", ch, None, None, merc.TO_ROOM)
        for vch in state.people(ch.in_room):
            if _not_own(ch, vch):
                extra.myell(vch, "Help! %s is casting on me!" % ch.short_descr)
        magic.cast_spell("fireball", ch.level, ch, None)
        return True
    victim = h.attacker(ch)
    if victim is None:
        return False
    slayer = False
    while True:
        min_level, spell = DEMONOLOGIST[game_utils.number_range(0, 10)]
        slayer = slayer or not spell
        if ch.level >= min_level:
            break
    if slayer:
        if _slayer_here(ch):
            return False
        template = instance.npc_templates.get(MOB_VNUM_SLAYER)
        if template is None:
            return False
        handler_game.act("$n raises $s arms and calls forth a demonic servant!", ch, None, None, merc.TO_ROOM)
        mob = cast("Npc", _slayer(ch))  # Npc: its template is here
        mob.level = ch.level
        handler_game.act("A gate opens up and $n steps forth.", mob, None, None, merc.TO_ROOM)
        return True
    if not h.known(spell):
        return False
    level = ch.level
    if spell == "deathspell":
        handler_game.act("$n gestures and a flaming hexagram burns into the air!", ch, None, None, merc.TO_ROOM)
        ch.send("You gesture and a flaming hexagram burns into the air!\n")
        level += 3
    elif spell == "fireball" and game_utils.number_percent() > 65:
        handler_game.act("$n gestures and red runes etched into the floor explode!", ch, None, None, merc.TO_ROOM)
        level += 4
    elif spell == "cone of cold" and game_utils.number_percent() > 75:
        handler_game.act("$n gestures and blue runes etched into the floor explode!", ch, None, None, merc.TO_ROOM)
        level += 3
    magic.cast_spell(spell, level, ch, victim)
    return True


@api.special("spec_legionlord")
def spec_legionlord(ch: Npc) -> bool:
    """KBK special.c 3468-3530: it will not sleep; out of a fight it burns
    one in the room with demonfire; in one, a necromancer's, a
    demonologist's or a dragon's breath."""
    state = api.pack_module("kbk/lib/state.py")
    h = _h()
    game_utils.number_range(0, 5)  # KBK draws num, which it never reads
    if ch.position == merc.POS_SLEEPING:
        handler_game.act("$n shudders and slowly rises to $s feet.", ch, None, None, merc.TO_ROOM)
        ch.position = merc.POS_STANDING
    if ch.position != merc.POS_FIGHTING:
        victim = None
        for vch in state.people(ch.in_room):
            if vch is ch or (vch.is_npc() and state.mob_vnum(vch) == 29782):
                continue
            if game_utils.number_percent() < 80:
                victim = vch
                break
        if victim is None or not h.known("demonfire"):
            return False
        h.say(ch, "Time to die puny mortal!")
        dam = 400 + game_utils.dice(ch.level, 5)
        if handler_magic.saves_spell(ch.level, victim, merc.DAM_NEGATIVE):
            dam = game_utils.c_div(dam, 2)
        _fight().damage(ch, victim, dam, "demonfire", merc.DAM_NEGATIVE)
        return True
    number = game_utils.number_range(0, 4)
    if number == 0:
        return spec_necromancer(ch)
    if number == 1:
        return spec_demonologist(ch)
    return bool(h.spec("spec_breath_acid" if number == 3 else "spec_breath_frost", ch))


# --- the dragons (Ceran) -----------------------------------------------------------------------


def _wings(ch: Npc) -> bool:
    """KBK special.c spec_wings 3605-3626: a storm of wings at all in the
    room."""
    state = api.pack_module("kbk/lib/state.py")
    h = _h()
    if not h.known("windwall"):
        return False
    handler_game.act("$n spreads $s wings and beats violently at the air!", ch, None, None, merc.TO_ROOM)
    dam = game_utils.dice(ch.level, 6)
    for victim in state.people(ch.in_room):
        if not h.present(victim) or victim.in_room is not ch.in_room:
            continue
        if fight.is_safe(victim, ch) or victim is ch or victim.is_same_group(ch):
            continue
        _fight().damage(
            ch,
            victim,
            _half(handler_magic.saves_spell(ch.level, victim, merc.DAM_OTHER), dam),
            "windwall",
            merc.DAM_BASH,
        )
    return True


def _seen_foe(ch: Npc) -> Living | None:
    """KBK's dragons' pick: one it sees, at number_bits(1) == 0."""
    state = api.pack_module("kbk/lib/state.py")
    for victim in cast("list[Living]", state.people(ch.in_room)):
        if victim is not ch and ch.can_see(victim) and game_utils.number_bits(1) == 0:
            return victim
    return None


def _chain(ch: Npc, victim: Living, sn: str, level: int) -> None:
    """KBK spec_red_dragon 3651-3740: the bolt leaps on to others while its
    level lasts."""
    state = api.pack_module("kbk/lib/state.py")
    h = _h()
    room = _room(ch)
    last: Living = victim
    while level > 0:
        found = False
        for other in cast("list[Living]", state.people(ch.in_room)):
            if not h.present(other) or other.in_room is not room:
                continue
            if fight.is_safe_spell(ch, other, True) or other is last:
                continue
            found = True
            last = other
            if other is ch:
                if game_utils.number_percent() >= ch.level:
                    handler_game.act("The bolt arcs back to $n, and it stabilizes!", other, None, None, merc.TO_ROOM)
                    handler_game.act(
                        "The bolt arcs back to you and you stabilize its energy!", other, None, None, merc.TO_ROOM
                    )
                    level += 7
                else:
                    handler_game.act("The bolt arcs back to $n!", other, None, None, merc.TO_ROOM)
                    handler_game.act("The bolt arcs back to you!", other, None, None, merc.TO_ROOM)
            else:
                handler_game.act("The bolt arcs to $n!", other, None, None, merc.TO_ROOM)
                handler_game.act("The bolt hits you!", other, None, None, merc.TO_CHAR)
                dam = game_utils.dice(level, 6)
                if handler_magic.saves_spell(level, other, merc.DAM_LIGHTNING):
                    dam = game_utils.c_div(dam, 2)
                _fight().damage(ch, other, dam, sn, merc.DAM_LIGHTNING)
                level -= 3
        if not found:
            if last is ch:
                handler_game.act("The bolt fades away in a flickering spark.", ch, None, None, merc.TO_ROOM)
                handler_game.act("The bolt grounds out harmlessly through your body.", ch, None, None, merc.TO_CHAR)
                return
            last = ch
            handler_game.act("The bolt arcs back to $n!", ch, None, None, merc.TO_ROOM)
            ch.send("The bolt arcs harmlessly back to you.\n")
            level -= 4


@api.special("spec_red_dragon")
def spec_red_dragon(ch: Npc) -> bool:
    """KBK special.c 3628-3746: chain lightning from its talon, its breath
    of fire, its wings or a mage's spell."""
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    level = ch.level
    num = game_utils.number_range(0, 5)
    sn = _known("chain lightning") or _known("lightning bolt")
    if num == 0:
        victim = _seen_foe(ch)
        if victim is None or sn is None:
            return False
        handler_game.act("$n raises $s talon and blue lightning streaks forth!", ch, None, victim, merc.TO_ROOM)
        handler_game.act("A lightning bolt leaps from $n's claw and arcs to $N.", ch, None, victim, merc.TO_ROOM)
        handler_game.act("A lightning bolt leaps from your claw and arcs to $N.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("A lightning bolt leaps from $n's claw and hits you!", ch, None, victim, merc.TO_VICT)
        dam = game_utils.dice(level, 6)
        if handler_magic.saves_spell(level, victim, merc.DAM_LIGHTNING):
            dam = game_utils.c_div(dam, 2)
        _fight().damage(ch, victim, dam, sn, merc.DAM_LIGHTNING)
        _chain(ch, victim, sn, level - 3)
        return True
    if num in (1, 2, 3):
        return bool(h.spec("spec_breath_fire", ch))
    if num == 4:
        return _wings(ch)
    return bool(h.spec("spec_cast_mage", ch))


@api.special("spec_black_dragon")
def spec_black_dragon(ch: Npc) -> bool:
    """KBK special.c 3748-3791: a word of power (acid, poison and blindness
    at all in the room), its breath of acid, its wings or a mage's spell."""
    magic = api.pack_module("kbk/lib/magic.py")
    state = api.pack_module("kbk/lib/state.py")
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    num = game_utils.number_range(0, 5)
    level = ch.level
    if num == 0:
        if not (h.known("acid breath") and h.known("poison") and h.known("blindness")):
            return False
        handler_game.act("$n hisses out a word of draconic power!", ch, None, None, merc.TO_ROOM)
        dam = game_utils.dice(level, 5)
        for victim in state.people(ch.in_room):
            if not h.present(victim) or victim.in_room is not ch.in_room:
                continue
            if fight.is_safe(victim, ch) or victim is ch:
                continue
            _fight().damage(
                ch,
                victim,
                _half(handler_magic.saves_spell(level, victim, merc.DAM_ACID), dam),
                "acid breath",
                merc.DAM_ACID,
            )
            if h.present(victim):
                magic.cast_spell("poison", level, ch, victim)
                magic.cast_spell("blindness", level, ch, victim)
        return True
    if num in (1, 2, 3):
        return bool(h.spec("spec_breath_acid", ch))
    if num == 4:
        return _wings(ch)
    return bool(h.spec("spec_cast_mage", ch))


@api.special("spec_gold_dragon")
def spec_gold_dragon(ch: Npc) -> bool:
    """KBK special.c 3793-3837: a blast of light, its breath of fire, its
    wings or a cleric's spell."""
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    num = game_utils.number_range(0, 5)
    if num == 0:
        if not h.known("concatenate"):
            return False
        victim = _seen_foe(ch)
        if victim is None:
            return False
        handler_game.act("$n points a talon at $N and unleashes a blast of light!", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("You point a talon at $N and unleash a blast of light!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n points a talon at you and unleashes a blast of light!", ch, None, victim, merc.TO_VICT)
        dam = game_utils.dice(ch.level, 13)
        _fight().damage(
            ch,
            victim,
            _half(handler_magic.saves_spell(ch.level, victim, merc.DAM_LIGHT), dam),
            "concatenate",
            merc.DAM_LIGHT,
        )
        return True
    if num in (1, 2, 3):
        return bool(h.spec("spec_breath_fire", ch))
    if num == 4:
        return _wings(ch)
    return bool(h.spec("spec_cast_cleric", ch))


# --- the later casters --------------------------------------------------------------------------


@api.special("spec_warder")
def spec_warder(ch: Npc) -> bool:
    """KBK special.c 3839-3895. Cases 5 and 6 sit inside an ``if`` after a
    break, so the jump to them skips its test: flamestrike."""
    return _foe_spell(
        ch,
        65,
        8,
        ("beast call", "insectswarm", "earthmaw", "icelance", "breath fire", "flamestrike", "flamestrike"),
        "windwall",
    )


@api.special("spec_seneschal")
def spec_seneschal(ch: Npc) -> bool:
    """KBK special.c 3897-3944 (its case 4, nova, is past the draw)."""
    return _foe_spell(ch, 65, 3, ("ball lightning", "concatenate", "crushing hand", "hellfire"), "crushing hand")


@api.special("spec_outlaw")
def spec_outlaw(ch: Npc) -> bool:
    """KBK special.c 3946-3996 (its cases 4 and 5, faerie fire, are past the
    draw)."""
    return _foe_spell(ch, 50, 3, ("flamestrike", "ball lightning", "crushing hand", "flamestrike"), "weaken")


@api.special("spec_sage")
def spec_sage(ch: Npc) -> bool:
    """KBK special.c 4882-4941: cases 6 and 7 inside an ``if`` after a
    break, as spec_warder's: dispel magic."""
    return _foe_spell(
        ch,
        65,
        8,
        (
            "divine aid",
            "incinerate",
            "ray of truth",
            "rot",
            "mental knife",
            "mental knife",
            "dispel magic",
            "dispel magic",
        ),
        "divine aid",
    )


@api.special("spec_familiar")
def spec_familiar(ch: Npc) -> bool:
    """KBK special.c 4943-5001. KBK's ``is_affected(ch, AFF_CHARM)`` asks
    for an affect of skill number AFF_CHARM (a bit, 262144): no skill has
    it, so it is never true and is left out. Cases 4 and 5 sit inside an
    ``if`` after a break: dispel magic."""
    return _foe_spell(
        ch,
        65,
        8,
        ("mental knife", "acid blast", "concatenate", "firestream", "dispel magic", "dispel magic"),
        "mental knife",
    )


@api.special("spec_stalker")
def spec_stalker(ch: Npc) -> bool:
    """KBK special.c 5043-5086."""
    return _foe_spell(ch, 65, 3, ("crushing hand", "windwall", "flamestrike"), "crushing hand")


@api.special("spec_phantom")
def spec_phantom(ch: Npc) -> bool:
    """KBK special.c 5088-5130."""
    return _foe_spell(ch, 65, 2, ("slow", "weaken"), "slow")


@api.special("spec_grand_assassin")
def spec_grand_assassin(ch: Npc) -> bool:
    """KBK special.c 5132-5173."""
    return _foe_spell(ch, 65, 2, ("hellfire", "energy drain", "haunting"), "energy drain")


@api.special("spec_cast_cold")
def spec_cast_cold(ch: Npc) -> bool:
    """KBK special.c 5175-5227."""
    return _foe_spell(ch, 50, 4, ("icelance", "iceball", "icy shards", "cone of cold", "chill touch"), "icelance")


@api.special("spec_necruvian")
def spec_necruvian(ch: Npc) -> bool:
    """KBK special.c 4569-4632: now and then a yell, then a spell at one
    level above its own."""
    state = api.pack_module("kbk/lib/state.py")
    if game_utils.number_percent() == 1:
        if game_utils.number_percent() > 50:
            state.do(
                ch, "yell", "Make sure their corpses are properly embalmed before bringing them to me this time, hmm?"
            )
        else:
            state.do(ch, "yell", "Ah, more corpses to serve me! Splendid.")
    return _foe_spell(
        ch, 65, 5, ("nova", "windwall", "concatenate", "hellfire", "slow", "haunting"), "haunting", ch.level + 1
    )


ELTHIAN = ("scourge", "nova", "nova", "crushing hand", "scourge", "concatenate", "nova", "colour spray", "earthmaw")


@api.special("spec_elthian")
def spec_elthian(ch: Npc) -> bool:
    """KBK special.c 5229-5296."""
    magic = api.pack_module("kbk/lib/magic.py")
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    h = _h()
    if game_utils.number_percent() > 50 or ch.position != merc.POS_FIGHTING:
        return False
    victim = h.first_attacker(ch)
    if victim is None:
        return False
    spell = ELTHIAN[game_utils.number_range(0, 8)]
    if not h.known(spell):
        return False
    if game_utils.number_percent() == 1:
        extra.myell(ch, "It'll all end in tragedy!")
    magic.cast_spell(spell, ch.level, ch, victim)
    return True


@api.special("spec_spitting_snake")
def spec_spitting_snake(ch: Npc) -> bool:
    """KBK special.c 5370-5382: it spits acid at its foe."""
    magic = api.pack_module("kbk/lib/magic.py")
    victim = ch.fighting
    if victim is not None and game_utils.number_percent() > 60:
        handler_game.act("$n hisses loudly towards $N!", ch, None, victim, merc.TO_ROOM)
        magic.cast_spell("acid spit", 55, ch, victim)
        return True
    return False
