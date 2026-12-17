"""KBK magic.c spells, second half, the last part (mental knife to exude
health), and the two cabal powers whose first const.c row names them, beast
call and ward of diminution (morecabal.c)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    handler_magic,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import ActFlag, AffectFlag, ExtraFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK tables.c cabal_table: each cabal's own item (act_info.c isCabalItem).
CABAL_ITEMS = (3801, 4502, 5801, 5701, 9902, 8101, 8800, 8900, 4521)
OBJ_VNUM_CHAOS_BLADE = 9903  # KBK merc.h 1302
MOB_VNUM_BEAST = 2950  # KBK merc.h 862
ROOM_ORB_OF_MAGIC = 5805  # where the Seneschal keeps the Orb of Magic (spell_scrying)
# KBK const.c gives the timers of beast call and ward of diminution a second
# row of the same name; skill_lookup finds the first. Here an affect's type is
# its name, so the ward's timer needs one of its own ("ward timer", shown as
# KBK shows it). Beast call makes no affect of its own name, so its timer
# keeps it, and with it the row's message when it wears off.
WARD_TIMER = "ward timer"


def _look_from(ch: Living, room: Room) -> None:
    """Look as if standing in ``room``, then come back (char_from_room,
    char_to_room, do_look, and back)."""
    here = cast("Room", ch.in_room)  # Room: a caster stands somewhere
    here.get(ch)
    room.put(ch)
    ch.do_look("")
    room.get(ch)
    here.put(ch)


def _same_cabal(ch: Living, other: Living) -> bool:
    state = api.pack_module("kbk/lib/state.py")
    mine = cast("str", state.char(ch).cabal)
    return bool(mine) and mine == cast("str", state.char(other).cabal)


def _bolt(ctx: api.SpellCtx, dam_type: int) -> None:
    """KBK magic.c spell_mental_knife 9943-9958 and spell_light_of_heaven
    10444-10459: the same blow, of the mind or of heaven."""
    magic = api.pack_module("kbk/lib/magic.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    dam = ch.level * 4 + game_utils.number_percent() + 75
    if magic.check_spellcraft(ch, ctx.sn):
        dam += ch.level
    if handler_magic.saves_spell(ctx.level, victim, dam_type):
        dam = int(dam / 1.25)
    kbk_fight.damage(ch, victim, dam, ctx.sn, dam_type, True)


@api.spell(
    "mental knife",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=15,
    beats=12,
    noun_damage="mental knife",
    msg_off="!Mental Knife!",
    msg_obj="",
)
def spell_mental_knife(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_mental_knife 9943-9958."""
    _bolt(ctx, merc.DAM_MENTAL)


@api.spell(
    "light of heaven",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=15,
    beats=12,
    noun_damage="light of heaven",
    msg_off="!Light of Heaven!",
    msg_obj="",
)
def spell_light_of_heaven(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_light_of_heaven 10444-10459."""
    _bolt(ctx, merc.DAM_HOLY)


@api.spell(
    "garble",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You feel you can speak again.",
    msg_obj="",
)
def spell_garble(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_garble 10051-10084."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if ch is victim:
        ch.send("Garble whose speech?\n")
        return
    if victim.is_affected(ctx.sn):
        handler_game.act("$N's speech is already garbled.", ch, None, victim, merc.TO_CHAR)
        return
    if handler_magic.saves_spell(ctx.level, victim, merc.DAM_MENTAL) and game_utils.number_percent() < 85:
        return
    victim.affect_add(
        handler.init_affect(ctx.sn, ctx.level, 10, aftype=state.AFT_POWER, msg="garbles speech and prevents casting")
    )
    handler_game.act("You have garbled $N's speech!", ch, None, victim, merc.TO_CHAR)
    victim.send("You feel your tongue contort.\n")


@api.spell(
    "wraithform",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You slowly fade back in to the Prime Material Plane.",
    msg_obj="",
)
def spell_wraithform(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_wraithform 6415-6448: three affects of one kind; a
    lich's each also fly."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_affected(ctx.sn):
        ch.send("You are already partially in the Prime Negative Plane.\n")
        return
    lich = ch.race.name == "lich"
    flying = AffectFlag.FLYING if lich else 0
    messages = ["reduces damage taken by 35%", "grants immunity to most bashing attempts"]
    if lich:
        messages.append("grants flight")
    for msg in messages:
        ch.affect_add(handler.init_affect(ctx.sn, ctx.level, 8, bitvector=flying, aftype=state.AFT_SPELL, msg=msg))
    handler_game.act(
        "$n is briefly surrounded in darkness as he pulls himself into the Prime Negative Plane.",
        ch,
        None,
        None,
        merc.TO_ROOM,
    )
    ch.send("You become briefly insubstantial as you pull yourself into the Prime Negative Plane.\n")


@api.spell(
    "unholy bless",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=653,
    min_mana=500,
    beats=12,
    noun_damage="",
    msg_off="Your cursed blessing wears off.",
    msg_obj="",
)
def spell_unholy_bless(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_unholy_bless 10086-10163: one unholy weapon for each
    living owner; its own affects give way to KBK's four."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    obj = ch.get_item_carry(handler_magic.target_name, ch)
    if obj is None:
        ch.send("You are not carrying that.\n")
        return
    if obj.item_type != merc.ITEM_WEAPON:
        ch.send("You can only give weapons an unholy blessing.\n")
        return
    if any(paf.type == "unholy bless" for paf in obj.affected):
        ch.send("That weapon already contains a dark blessing.\n")
        return
    for other in instance.items.values():
        blessing = next((paf for paf in other.affected if paf.type == "unholy bless"), None)
        if blessing is None:
            continue
        owner = state.owner(blessing)
        if owner is not None and state.original_name(owner).lower() == state.original_name(ch).lower():
            ch.send("You already have an unholy weapon somewhere in Thera.\n")
            return
    obj.affected = []
    obj.enchanted = True
    owner_name = state.original_name(ch)
    for location, modifier in (
        (merc.APPLY_HITROLL, 1),
        (merc.APPLY_DAMROLL, 1),
        (merc.APPLY_HIT, 50),
        (merc.APPLY_MANA, 50),
    ):
        obj.affect_add(
            handler.init_affect(
                "unholy bless",
                ctx.level,
                -1,
                location=location,
                modifier=modifier,
                where=merc.TO_OBJECT,
                aftype=state.AFT_SPELL,
                owner=owner_name,
            )
        )
    ch.affect_add(handler.init_affect(ctx.sn, 0, -1, aftype=state.AFT_INVIS))
    handler_game.act("$p feels strangely alive in your hands as you utter a dark ritual.", ch, obj, None, merc.TO_CHAR)


@api.spell(
    "eyes of intrigue",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=801,
    min_mana=150,
    beats=24,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_eyes_of_intrigue(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_eyes_of_intrigue 10165-10225: Ancient's spies show
    where someone is."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    if cabals.cabal_down(ch, "ancient", True):
        return
    if ch.is_affected(ctx.sn):
        ch.send("You cannot call upon your spy network again so soon.\n")
        return
    victim = ch.get_char_world(handler_magic.target_name)
    if victim is None:
        ch.send("Your spy network reveals no such player.\n")
        return
    if (victim.level > ch.level + 7 and handler_magic.saves_spell(level, victim, merc.DAM_NONE)) or state.is_explore(
        victim.in_room
    ):
        ch.send("Your spy network cannot find that player.\n")
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 5)
        return
    if fight.is_safe(victim, ch):
        return
    if ch is victim:
        ch.do_look("")
        return
    _look_from(ch, cast("Room", victim.in_room))  # Room: get_char_world finds only those in a room
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 4)
    if handler_magic.saves_spell(level - 10, victim, merc.DAM_NONE):
        victim.send("You feel somebody is watching you.\n")
    duration = game_utils.number_range(5, 10)
    ch.affect_add(
        handler.init_affect(ctx.sn, level, duration, aftype=state.AFT_INVIS, msg="restricts use of Eyes of Intrigue")
    )


@api.spell(
    "confuse",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=802,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You feel less confused.",
    msg_obj="",
)
def spell_confuse(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_confuse 10227-10278: the victim attacks the first
    one the caster sees in the room (KBK's count stays 0, so no draw picks
    another), then the caster."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if victim.is_affected("confuse"):
        handler_game.act("$N is already thoroughly confused.", ch, None, victim, merc.TO_CHAR)
        return
    if cabals.cabal_down(ch, "outlaw", True):
        return
    if handler_magic.saves_spell(ctx.level, victim, merc.DAM_MENTAL) and game_utils.number_percent() < 90:
        victim.send("You failed.\n")  # KBK tells the victim
        return
    victim.affect_add(
        handler.init_affect(ctx.sn, ctx.level, 3, aftype=state.AFT_POWER, msg="inflicts a confused state")
    )
    victim.send("You feel so confused, you don't know where to go.\n")
    handler_game.act("$N is very confused.", ch, None, victim, merc.TO_CHAR)
    people = [
        instance.characters[number] for number in cast("Room", ch.in_room).people
    ]  # Room: a caster stands somewhere
    count = sum(1 for rch in people if rch is ch and not ch.can_see(rch))
    found = next(
        (rch for rch in people if rch is not ch and ch.can_see(rch) and game_utils.number_range(1, count) == 1), None
    )
    if found is not None:
        victim.do_murder(found.name)
    victim.do_murder(ch.name)


@api.spell(
    "crushing hand",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=20,
    beats=24,
    noun_damage="crushing hand",
    msg_off="",
    msg_obj="",
)
def spell_crushing_hand(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_crushing_hand 10279-10309."""
    magic = api.pack_module("kbk/lib/magic.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    dam = 160
    if magic.check_spellcraft(ch, ctx.sn):
        dam = 200
        level += 2
    dam += game_utils.number_percent() // 2
    if handler_magic.saves_spell(level + 1, victim, merc.DAM_OTHER):
        dam -= 60
    handler_game.act("$n creates a huge spectral hand to brutally pummel $N!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n creates a huge spectral hand to brutally pummel you!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You create a huge spectral hand to brutally pummel $N!", ch, None, victim, merc.TO_CHAR)
    if game_utils.number_percent() < 60:
        handler_game.act("$N appears to be stunned by the blow.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("You feel stunned by the brutal blow.", ch, None, victim, merc.TO_VICT)
        handler_game.act("$N appears to be stunned by the blow.", ch, None, victim, merc.TO_CHAR)
        state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE * 2)
    kbk_fight.damage_new(
        ch,
        victim,
        dam,
        ctx.sn,
        merc.DAM_BASH,
        True,
        kbk_fight.HIT_UNBLOCKABLE,
        kbk_fight.HIT_NOADD,
        kbk_fight.HIT_NOMULT,
        "crushing hand",
    )


@api.spell(
    "deafen",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=804,
    min_mana=20,
    beats=12,
    noun_damage="",
    msg_off="The ringing in your ears finally stops.",
    msg_obj="",
)
def spell_deafen(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_deafen 10311-10355."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if ch is victim:
        ch.send("Deafen who?\n")
        return
    if victim.is_affected(ctx.sn) or victim.is_affected("shock sphere"):
        handler_game.act("$N is already deafened.", ch, None, victim, merc.TO_CHAR)
        return
    if handler_magic.saves_spell(ctx.level + 10, victim, merc.DAM_NONE):
        handler_game.act("You failed to deafen $N.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("You feel a slight ringing in your ears, but it stops.", ch, None, victim, merc.TO_VICT)
        return
    duration = game_utils.number_range(1, 3)
    victim.affect_add(
        handler.init_affect(
            ctx.sn, ctx.level, duration, aftype=state.AFT_SPELL, msg="prevents casting and inflicts a deafened state"
        )
    )
    handler_game.act("You have deafened $N!", ch, None, victim, merc.TO_CHAR)
    victim.send("A loud ringing fills your ears...you can't hear anything!\n")


@api.spell(
    "scrying",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=801,
    min_mana=150,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_scrying(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_scrying 9960-9999: Arcana's Orb of Magic shows where
    someone is."""
    state = api.pack_module("kbk/lib/state.py")
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    ch = ctx.ch
    if cabals.cabal_down(ch, "arcana", True):
        return
    victim = ch.get_char_world(handler_magic.target_name)
    if victim is None:
        ch.send("You can find no such person with your magical powers.\n")
        return
    if cast("Room", ch.in_room).vnum != ROOM_ORB_OF_MAGIC:  # Room: a caster stands somewhere
        ch.send("You must be with the Seneschal and the Orb of Magic to peer into it!\n")
        return
    if (
        victim.level > ch.level + 7 and handler_magic.saves_spell(ctx.level, victim, merc.DAM_NONE)
    ) or state.is_explore(victim.in_room):
        ch.send("You peer intently into the Orb of Magic, but cannot see who you search for.\n")
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 4)
        return
    if ch is victim:
        ch.send("The mists inside the Orb of Magic swirl about, slowly revealing what you seek.\n")
        ch.do_look("")
        return
    victim.send("You feel somebody is watching you.\n")
    _look_from(ch, cast("Room", victim.in_room))  # Room: get_char_world finds only those in a room
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 5)


@api.spell(
    "nova",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=20,
    beats=12,
    noun_damage="nova",
    msg_off="",
    msg_obj="",
)
def spell_nova(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_nova 10000-10049: heat sears all in the room but
    one's group, the safe and one's cabal."""
    magic = api.pack_module("kbk/lib/magic.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    dambase = 220
    if not ch.is_npc() and magic.check_spellcraft(ch, ctx.sn):
        dambase = 350
        level += 2
    handler_game.act(
        "With hands outstretched and face to the sky, $n opens $s mouth in a soundless scream as waves of heat roll out from $m.",
        ch,
        None,
        None,
        merc.TO_ROOM,
    )
    handler_game.act("You utter the words 'iaza'.", ch, None, None, merc.TO_CHAR)
    for number in list(cast("Room", ch.in_room).people):  # Room: a caster stands somewhere
        vch = instance.characters.get(number)
        if vch is None:  # gone in the blast (KBK's next pointer was taken before it)
            continue
        if vch.is_same_group(ch) or fight.is_safe(ch, vch):
            continue
        if _same_cabal(ch, vch):
            continue
        if not vch.is_npc() and (ch.fighting is None or vch.fighting is None):
            api.pack_module("kbk/lib/extra_helpers.py").myell(
                vch, "Die, %s, you sorcerous dog!" % state_checks.PERS(ch, vch)
            )
        dam = dambase + game_utils.number_percent()
        dam = int(dam + game_utils.number_percent() * 1.3)
        if handler_magic.saves_spell(level + 1, vch, merc.DAM_FIRE):
            dam -= 125
        handler_game.act("$N is seared by the blistering heat of $n's spell.", ch, None, vch, merc.TO_NOTVICT)
        handler_game.act("You are seared by the blistering heat of $n's spell.", ch, None, vch, merc.TO_VICT)
        handler_game.act("$N is seared by the blistering heat of your spell.", ch, None, vch, merc.TO_CHAR)
        kbk_fight.damage(ch, vch, dam, ctx.sn, merc.DAM_FIRE, True)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)


@api.spell(
    "chaos blade",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=0,
    beats=0,
    noun_damage="",
    msg_off="You are ready to make another chaos blade.",
    msg_obj="",
)
def spell_chaos_blade(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_chaos_blade 10357-10393."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_affected("chaos blade"):
        ch.send("You still have the blade!\n")
        return
    if ch.mana < 30:
        ch.send("You don't have the mana.\n")
        return
    ch.send("You create a blade of chaos!\n")
    handler_game.act("$n creates a blade of chaos!", ch, None, None, merc.TO_ROOM)
    ch.mana -= 30
    blade = object_creator.create_item(instance.item_templates[OBJ_VNUM_CHAOS_BLADE], ctx.level)
    blade.timer = 58
    ch.put(blade)
    ch.affect_add(handler.init_affect("chaos blade", ch.level, 60, aftype=state.AFT_POWER))
    state.improve(ch, "chaos blade", True, 1)


@api.spell(
    "incinerate",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=0,
    noun_damage="incineration",
    msg_off="You finally stop burning.",
    msg_obj="",
)
def spell_incinerate(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_incinerate 10395-10442: a burning that slows; two
    more failed saves leave ash."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living | None", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if victim is ch or victim is None:
        return
    if not victim.is_npc():
        api.pack_module("kbk/lib/extra_helpers.py").myell(victim, "Help! I'm being incinerated!")
    handler_game.act(
        "Chanting incantations, you step up to $N and trace an arcane rune in the air.", ch, None, victim, merc.TO_CHAR
    )
    handler_game.act(
        "Chanting incantations, $n steps up to $N and traces an arcane rune in the air.",
        ch,
        None,
        victim,
        merc.TO_NOTVICT,
    )
    handler_game.act(
        "Chanting incantations, $n steps up to you and traces an arcane rune in the air.",
        ch,
        None,
        victim,
        merc.TO_VICT,
    )
    handler_game.act(
        "Concentrating your energies, you gesture to $N and will $M to burn!", ch, None, victim, merc.TO_CHAR
    )
    handler_game.act("Concentrating $s energies, $n wills $M to burn!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("Concentrating $s energies, $n wills you to burn!", ch, None, victim, merc.TO_VICT)
    dam = game_utils.number_range(250, 500)
    killed = False
    if not handler_magic.saves_spell(level + game_utils.number_range(1, 8), victim, merc.DAM_FIRE):
        dam = game_utils.number_range(300, 800)
        victim.affect_add(
            handler.init_affect(
                "incinerate",
                ch.level,
                ch.level // 10,
                location=merc.APPLY_STR,
                modifier=-20,
                bitvector=AffectFlag.SLOW,
                aftype=state.AFT_SPELL,
            )
        )
        handler_game.act("$N bursts into a roaring conflagration of flames!", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$N bursts into a roaring conflagration of flames!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("You burst into a roaring conflagration of flames!", ch, None, victim, merc.TO_VICT)
        if not handler_magic.saves_spell(level, victim, merc.DAM_FIRE) and not handler_magic.saves_spell(
            level, victim, merc.DAM_FIRE
        ):
            handler_game.act(
                "Seared beyond recognition by your spell, $N collapses into a pile of ash!",
                ch,
                None,
                victim,
                merc.TO_CHAR,
            )
            handler_game.act(
                "Seared beyond recognition by $n's spell, $N collapses into a pile of ash!",
                ch,
                None,
                victim,
                merc.TO_NOTVICT,
            )
            handler_game.act(
                "Seared beyond recognition by $n's spell, you collapse into a pile of ash!",
                ch,
                None,
                victim,
                merc.TO_VICT,
            )
            kbk_fight.raw_kill(ch, victim)
            killed = True
    # KBK goes on to damage the ash; here the dead (gone, or carried off to
    # their temple) take no blow from a room they are no longer in.
    if not killed or (victim.instance_id in instance.characters and victim.in_room is ch.in_room):
        kbk_fight.damage(ch, victim, dam, "incinerate", merc.DAM_FIRE, True)
    ch.mana -= 50
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 4)


@api.spell(
    "beast call",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="The beasts of the wilds are ready to lend you their aid once more.",
    msg_obj="",
)
def spell_beast_call(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_beast_call 2418-2497: Sylvan's power. A beast of
    the wilds comes, follows and attacks."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if cabals.cabal_down(ch, "sylvan", True) and not state_checks.IS_IMMORTAL(ch):
        return
    # KBK looks only at the head of char_list, the newest character, then breaks.
    newest = next(reversed(instance.characters.values()), None)
    if newest is not None and newest.master == ch.instance_id and state.mob_vnum(newest) == MOB_VNUM_BEAST:
        ch.send("You can't call for more than one beast at a time.\n")
        return
    for gch in instance.characters.values():
        if (
            gch.is_npc()
            and gch.is_affected(AffectFlag.CHARM)
            and gch.master == ch.instance_id
            and state.mob_vnum(gch) == MOB_VNUM_BEAST
        ):
            ch.send("You cannot call upon more than one beast at a time!\n")
            return
    room = cast("Room", ch.in_room)  # Room: a caster stands somewhere
    if room.sector_type in (merc.SECT_CITY, merc.SECT_INSIDE):
        ch.send("You must be in a wilderness area to call beasts.\n")
        return
    if ch.is_affected("beast call"):  # KBK's gsn_beast_timer: the second row of this name
        ch.send("You cannot call upon the beasts of the wilds yet.\n")
        return
    mob = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_BEAST])
    mob.level = ch.level
    mob.max_hit = game_utils.dice(ch.level, 2 * ch.level)
    mob.hit = mob.max_hit
    mob.damroll = game_utils.dice(ch.level // 2, 3)
    room.put(mob)
    handler_ch.add_follower(mob, ch)
    mob.leader = ch.instance_id
    mob.affected_by |= AffectFlag.CHARM
    handler_game.act("You call out to nature and $N responds.", ch, None, mob, merc.TO_CHAR)
    handler_game.act("$N responds to $n's call!", ch, None, mob, merc.TO_ROOM)
    if not victim.is_npc():
        api.pack_module("kbk/lib/extra_helpers.py").myell(
            victim, "%s is calling the beasts of the wilds on me!" % ch.name
        )
    kbk_fight.multi_hit(mob, victim, merc.TYPE_UNDEFINED)
    ch.affect_add(
        handler.init_affect("beast call", ch.level, 12, aftype=state.AFT_POWER, msg="prevents usage of beast call")
    )


@api.spell(
    "ward of diminution",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=100,
    beats=12,
    noun_damage="",
    msg_off="Your ward of diminution crumbles.",
    msg_obj="",
)
def spell_ward_diminution(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_ward_diminution 2587-2625: Arcana's shield of
    mana (what it stops is lib fight.check_ward_diminution's part)."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_affected(ctx.sn):
        ch.send("You are already shielded by a ward of diminution.\n")
        return
    if ch.is_affected(WARD_TIMER):
        ch.send("You cannot yet gather the energies to summon another ward of diminution.\n")
        return
    if cabals.cabal_down(ch, "arcana", True):
        return
    ch.affect_add(handler.init_affect(ctx.sn, ctx.level, 6, aftype=state.AFT_POWER))
    ch.affect_add(
        handler.init_affect(
            WARD_TIMER,
            ctx.level,
            24,
            aftype=state.AFT_POWER,
            name="ward of diminution",
            msg="prevents usage of ward of diminution",
        )
    )
    handler_game.act("A shield of pure mana forms around you.", ch, None, None, merc.TO_CHAR)
    handler_game.act("A shield of pure mana forms around $n.", ch, None, None, merc.TO_ROOM)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)


@api.spell(
    "unholy affinity",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=300,
    beats=24,
    noun_damage="Placeholder",
    msg_off="You feel as though you could release your weapon.",
    msg_obj="",
)
def spell_unholy_affinity(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_unholy_affinity 10461-10477 (what it stops is the
    disarm's part)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_affected("unholy affinity"):
        ch.send("You are already in tune with your unholy weapon.\n")
        return
    ch.affect_add(
        handler.init_affect(
            "unholy affinity",
            ctx.level,
            6,
            aftype=state.AFT_SPELL,
            owner=state.original_name(ch),
            msg="grants immunity to most disarm attempts",
        )
    )
    ch.send("You feel a strange affinity for your unholy weapon, as if you couldn't bear to drop it.\n")


@api.spell(
    "hand of vengeance",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=25,
    beats=12,
    noun_damage="hand of vengeance",
    msg_off="",
    msg_obj="",
)
def spell_hand_of_vengeance(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_hand_of_vengeance 10705-10731: Enforcer's fist, for
    criminals only. KBK tests PLR_CRIMINAL (bb) in act: on a mob that bit is
    ACT_GAIN; on a player, the criminal flag (the Enforcers' ``wanted``)."""
    state = api.pack_module("kbk/lib/state.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    criminal = ActFlag.GAIN if victim.is_npc() else state.flag(api.PlrFlag, "criminal")
    if not victim.act & criminal:
        handler_game.act(
            "A huge clenched fist appears above $n but fades without striking.", victim, None, None, merc.TO_ROOM
        )
        victim.send("A huge clenched fist appears above you but fades without striking.\n")
        ch.send("The Immortal of Enforcer frowns upon the abuse of this power.\n")
        return
    dam = game_utils.dice(level, 6) + game_utils.dice(level, 3)
    handler_game.act("A huge clenched fist appears above $n and strikes down.", victim, None, None, merc.TO_ROOM)
    victim.send("A huge clenched fist appears above you and strikes down.\n")
    if handler_magic.saves_spell(level, victim, merc.DAM_BASH):
        dam //= 2
    if game_utils.number_percent() > 75 or (victim.is_affected("bloody shackles") and game_utils.number_percent() > 45):
        handler_game.act("The blow hammers $n to the ground with savage force!", victim, None, None, merc.TO_ROOM)
        victim.send("The blow hammers you to the ground with savage force!\n")
        dam += game_utils.dice(level, 4)
        state_checks.WAIT_STATE(victim, 24)
    kbk_fight.damage(ch, victim, dam, ctx.sn, merc.DAM_BASH, True)


@api.spell(
    "exude health",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=350,
    beats=36,
    noun_damage="",
    msg_off="Your magical boost of health weakens.",
    msg_obj="",
)
def spell_exude_health(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_exude_health 10733-10784: a limited magic item
    becomes hit points (C's float arithmetic)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch = ctx.ch
    obj = cast("Items", ctx.target)  # Items: a TAR_OBJ_INV spell's target is an object
    if ch.is_affected(ctx.sn):
        ch.send("You can't exude another item yet.\n")
        return
    if obj.vnum in CABAL_ITEMS or state.weapon_stat(obj, "leader"):
        ch.send("You can't exude cabal items or leader weapons.\n")
        return
    template = instance.item_templates.get(obj.vnum)
    limtotal = template.packs["kbk"].limit if template is not None else 0
    if limtotal <= 0 or limtotal > 12:
        ch.send("That item is not powerful enough to exude.\n")
        return
    if not obj.extra_flags & ExtraFlag.MAGIC:
        ch.send("You can only exude magical items.\n")
        return
    if game_utils.number_percent() > state.skill(ch, ctx.sn) - 5:
        handler_game.act(
            "$p explodes into fragments as you attempt to cast a spell upon it.", ch, obj, None, merc.TO_CHAR
        )
        handler_game.act(
            "$p explodes into fragments as $n attempts to cast a spell upon it.", ch, obj, None, merc.TO_ROOM
        )
        obj.extract()
        return
    hpmod = kbk_fight.f32(game_utils.number_range(50, 100) + (12 - limtotal) * obj.level)
    for flag in (ExtraFlag.MAGIC, ExtraFlag.GLOW, ExtraFlag.INVIS):
        if obj.extra_flags & flag:
            hpmod = kbk_fight.f32(hpmod * 1.05)
    if obj.material.lower() == "energy":
        hpmod = kbk_fight.f32(hpmod * 1.05)
    ch.affect_add(
        handler.init_affect(
            ctx.sn, ctx.level, 1000 // 24, location=merc.APPLY_HIT, modifier=int(hpmod), aftype=state.AFT_SPELL
        )
    )
    handler_game.act(
        "$p vanishes in an eruption of mana as you siphon it's magical power.", ch, obj, None, merc.TO_CHAR
    )
    handler_game.act(
        "$p vanishes in an eruption of mana as $n siphons it's magical power.", ch, obj, None, merc.TO_ROOM
    )
    obj.extract()
