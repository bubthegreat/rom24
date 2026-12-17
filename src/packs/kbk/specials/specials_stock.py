"""Stock's special procedures where KBK's special.c differs from stock's, and
when a mob's special procedure runs (KBK update.c).

The others of stock's (fido, janitor, mayor, nasty, the breath of gas, the
judge, the troll and ogre members, the patrolman) are the same in KBK's C
(compared without whitespace), so core's answer for them.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, merc
from rom24.flags import CommFlag

if TYPE_CHECKING:
    import types

    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living


def _h() -> types.ModuleType:
    return api.pack_module("kbk/lib/specials_helpers.py")


def _criminal() -> int:
    return int(api.pack_module("kbk/lib/state.py").flag(api.PlrFlag, "criminal"))


@api.hook(api.hooks.special_may_run)
def special_may_run(mob: Npc) -> bool:
    """KBK update.c mobile_update 580: a mob's special procedure runs only
    while it does not wait."""
    return mob.wait <= 0


# --- the dragons' breath ------------------------------------------------------------------------


def dragon(ch: Npc, spell_name: str) -> bool:
    """KBK special.c dragon 526-555: stock's, and the victim's absorb may
    take the breath."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/magic.py")
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    victim = h.attacker(ch, 3)
    if victim is None or not h.known(spell_name):
        return False
    if kbk_fight.check_absorb(ch, victim, spell_name):
        return False
    magic.cast_spell(spell_name, ch.level, ch, victim)
    return True


@api.special("spec_breath_any", override=True)
def spec_breath_any(ch: Npc) -> bool:
    """KBK special.c 557-580: stock's, with KBK's breaths."""
    if ch.position != merc.POS_FIGHTING:
        return False
    bits = game_utils.number_bits(3)
    if bits == 0:
        return spec_breath_fire(ch)
    if bits in (1, 2):
        return spec_breath_lightning(ch)
    if bits == 3:
        return bool(_h().spec("spec_breath_gas", ch))
    if bits == 4:
        return spec_breath_acid(ch)
    return spec_breath_frost(ch)


@api.special("spec_breath_acid", override=True)
def spec_breath_acid(ch: Npc) -> bool:
    """KBK special.c 582-585."""
    return dragon(ch, "acid breath")


@api.special("spec_breath_fire", override=True)
def spec_breath_fire(ch: Npc) -> bool:
    """KBK special.c 587-590."""
    return dragon(ch, "fire breath")


@api.special("spec_breath_frost", override=True)
def spec_breath_frost(ch: Npc) -> bool:
    """KBK special.c 592-595."""
    return dragon(ch, "frost breath")


@api.special("spec_breath_lightning", override=True)
def spec_breath_lightning(ch: Npc) -> bool:
    """KBK special.c 610-613."""
    return dragon(ch, "lightning breath")


# --- the casters --------------------------------------------------------------------------------

ADEPT = ("armor", "bless", "cure blindness", "cure light", "cure poison", "refresh", "cure disease")


@api.special("spec_cast_adept", override=True)
def spec_cast_adept(ch: Npc) -> bool:
    """KBK special.c 615-672: the adept nods at a young player and casts
    (stock's utters a word of each spell)."""
    magic = api.pack_module("kbk/lib/magic.py")
    state = api.pack_module("kbk/lib/state.py")
    if not ch.is_awake():
        return False
    victim = None
    for vch in state.people(ch.in_room):
        if vch is not ch and ch.can_see(vch) and game_utils.number_bits(1) == 0 and not vch.is_npc() and vch.level < 11:
            victim = vch
            break
    if victim is None:
        return False
    handler_game.act("$n closes his eyes for a moment and nods at $N", ch, None, victim, merc.TO_ROOM)
    handler_game.act("$n closes his eyes for a moment and nods at you", ch, None, victim, merc.TO_VICT)
    number = game_utils.number_bits(4)
    if number < len(ADEPT):
        magic.cast_spell(ADEPT[number], ch.level, ch, victim)
        return number != 6  # KBK: cure disease falls out of the switch
    return False


def _caster(ch: Npc, pick: list[tuple[int, str]]) -> bool:
    """KBK special.c's spec_cast_cleric, mage and undead: one who fights the
    mob, then a spell of its level by number_bits(4) (the last row for 11 and
    up of a list of 11, ...), then the victim's absorb."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/magic.py")
    h = _h()
    if ch.position != merc.POS_FIGHTING:
        return False
    victim = h.attacker(ch)
    if victim is None:
        return False
    while True:
        min_level, spell = pick[min(game_utils.number_bits(4), len(pick) - 1)]
        if ch.level >= min_level:
            break
    if not h.known(spell) or kbk_fight.check_absorb(ch, victim, spell):
        return False
    magic.cast_spell(spell, ch.level, ch, victim)
    return True


CLERIC = [
    (0, "blindness"),
    (3, "cause serious"),
    (7, "earthquake"),
    (9, "cause critical"),
    (10, "dispel evil"),
    (12, "blindness"),
    (12, "change sex"),
    (13, "flamestrike"),
    (15, "harm"),
    (15, "harm"),
    (15, "harm"),
    (15, "plague"),
    (16, "dispel magic"),
]
MAGE = [
    (0, "blindness"),
    (3, "chill touch"),
    (7, "weaken"),
    (8, "burning hands"),
    (11, "colour spray"),
    (12, "change sex"),
    (13, "energy drain"),
    (13, "earthmaw"),
    (15, "fire and ice"),
    (18, "teleport"),
    (20, "plague"),
    (20, "acid blast"),
]
UNDEAD = [
    (0, "weaken"),
    (3, "weaken"),
    (6, "chill touch"),
    (9, "blindness"),
    (12, "poison"),
    (15, "energy drain"),
    (18, "harm"),
    (21, "teleport"),
    (20, "plague"),
    (18, "harm"),
]


@api.special("spec_cast_cleric", override=True)
def spec_cast_cleric(ch: Npc) -> bool:
    """KBK special.c 674-760: stock's with blindness for curse, and absorb."""
    return _caster(ch, CLERIC)


@api.special("spec_cast_mage", override=True)
def spec_cast_mage(ch: Npc) -> bool:
    """KBK special.c 789-876: burning hands, earthmaw, fire and ice and a
    later teleport where stock has its own, and absorb."""
    return _caster(ch, MAGE)


@api.special("spec_cast_undead", override=True)
def spec_cast_undead(ch: Npc) -> bool:
    """KBK special.c 878-957: weaken for curse, and absorb."""
    return _caster(ch, UNDEAD)


# --- the law ------------------------------------------------------------------------------------


def _criminal_here(ch: Npc) -> Living | None:
    state = api.pack_module("kbk/lib/state.py")
    criminal = _criminal()
    return next(
        (vch for vch in state.people(ch.in_room) if not vch.is_npc() and vch.act & criminal and ch.can_see(vch)), None
    )


@api.special("spec_executioner", override=True)
def spec_executioner(ch: Npc) -> bool:
    """KBK special.c 959-996: a criminal (not a killer or a thief), and a
    yell that is not typed."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    if not ch.is_awake() or ch.fighting is not None:
        return False
    victim = _criminal_here(ch)
    if victim is None:
        return False
    ch.comm &= ~CommFlag.NOSHOUT
    extra.myell(ch, "%s is a criminal!  PROTECT THE INNOCENT!  MORE BLOOOOD!!!" % victim.name)
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
    return True


@api.special("spec_guard", override=True)
def spec_guard(ch: Npc) -> bool:
    """KBK special.c 1028-1055: a criminal, a yell, and a word to the
    enforcers on their cabal's channel (ccb, which waits for the cabals)."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    if not ch.is_awake() or ch.fighting is not None:
        return False
    victim = _criminal_here(ch)
    if victim is None:
        return False
    ch.comm &= ~CommFlag.NOSHOUT
    extra.myell(ch, "%s is a criminal!  PROTECT THE INNOCENT!!" % victim.name)
    state.do(
        ch, "ccb", "enforcer I just spotted %s at %s!" % (victim.name, cast("Room", victim.in_room).name)
    )  # Room: one seen here is in a room
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
    return True


@api.special("spec_poison", override=True)
def spec_poison(ch: Npc) -> bool:
    """KBK special.c 1182-1194: it bites as often as number_range(60, 80)
    (stock: twice its level)."""
    magic = api.pack_module("kbk/lib/magic.py")
    victim = ch.fighting
    if (
        ch.position != merc.POS_FIGHTING
        or victim is None
        or game_utils.number_percent() > game_utils.number_range(60, 80)
    ):
        return False
    handler_game.act("You bite $N!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n bites $N!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n bites you!", ch, None, victim, merc.TO_VICT)
    magic.cast_spell("poison", ch.level, ch, victim)
    return True


@api.special("spec_thief", override=True)
def spec_thief(ch: Npc) -> bool:
    """KBK special.c 1196-1229: gold only (stock takes silver too)."""
    state = api.pack_module("kbk/lib/state.py")
    if ch.position != merc.POS_STANDING:
        return False
    for victim in state.people(ch.in_room):
        if (
            victim.is_npc()
            or victim.level >= merc.LEVEL_IMMORTAL
            or game_utils.number_bits(5) != 0
            or not ch.can_see(victim)
        ):
            continue
        if victim.is_awake() and game_utils.number_range(0, ch.level) == 0:
            handler_game.act("You discover $n's hands in your wallet!", ch, None, victim, merc.TO_VICT)
            handler_game.act("$N discovers $n's hands in $S wallet!", ch, None, victim, merc.TO_NOTVICT)
            return True
        gold = game_utils.c_div(
            victim.gold * game_utils.c_umin(lambda: game_utils.number_range(1, 20), game_utils.c_div(ch.level, 2)), 100
        )
        gold = min(gold, ch.level * ch.level * 10)
        ch.gold += gold
        victim.gold -= gold
        return True
    return False


# --- KBK's own, of no other part -----------------------------------------------------------------


@api.special("spec_troll")
def spec_troll(ch: Npc) -> bool:
    """KBK special.c 1432-1489: KBK's body starts with ``return FALSE``; the
    trolls of the Dead Forest lick bark and spit acid only below it, where
    nothing runs."""
    return False
