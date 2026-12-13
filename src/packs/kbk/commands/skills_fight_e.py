"""KBK's fight skills of fight.c 9534-10993: drive, binds, unbind, blitz,
ambush, swordplay (the paladin's two-handed techniques and their combo) and
lash."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    handler_item,
    handler_magic,
    instance,
    merc,
    state_checks,
)
from rom24.flags import AffectFlag, ExtraFlag, OffFlag, WeaponFlag

if TYPE_CHECKING:
    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK comm.c 71: him_her.
HIM_HER = ("it", "him", "her")
COMBO = "paladin combo counter PC"  # KBK gsn_paladin_tech_counter_pc (const.c 9326)


def _name(ch: Living) -> str:
    """KBK IS_NPC(ch) ? ch->short_descr : ch->name."""
    return ch.short_descr if ch.is_npc() else ch.name


def _prefix(arg: str, word: str) -> bool:
    """KBK !str_prefix(arg, word): ``arg`` starts ``word``, case aside."""
    return word.lower().startswith(arg.lower())


# --- drive ------------------------------------------------------------------------------


def do_drive(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_drive 9534-9627: ``ch`` charges the one it fights and
    drives it out of the room, and follows. KBK puts an invisible "drive"
    affect on the victim so that its followers stay behind (act_move.c 515);
    KBK's affect_remove is then given a copy that is not on the list, so the
    affect stays until the next tick, as here."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    victim = ch.fighting
    arg = ctx.word()
    if state.skill(ch, "drive") < 5:
        ch.send("You do not know how to drive others.\n")
        return
    if victim is None:
        ch.send("But you aren't fighting anyone!\n")
        return
    if arg and victim.is_npc():
        ch.send("You cannot seem to budge them.\n")
        return
    if not arg:
        ch.send("Drive in which direction?\n")
        return
    order = (("east", merc.DIR_EAST), ("west", merc.DIR_WEST), ("north", merc.DIR_NORTH),
             ("south", merc.DIR_SOUTH), ("up", merc.DIR_UP), ("down", merc.DIR_DOWN))
    direction = next((door for word, door in order if _prefix(arg, word)), -1)
    if direction == -1:
        ch.send("That is not a valid direction.")
        return
    him = HIM_HER[max(0, min(victim.sex, 2))]
    where = "%swards" % merc.dir_name[direction] if direction in (merc.DIR_UP, merc.DIR_DOWN) else "to the %s" % merc.dir_name[direction]
    if game_utils.number_percent() < state.skill(ch, "drive") * 0.75:
        helpers.myell(victim, "Help! %s is driving me away!" % ch.name)
        handler_game.act("You charge at %s and drive %s %s!" % (_name(victim), him, where), ch, None, victim, merc.TO_CHAR)
        handler_game.act(
            "%s charges at %s, driving %s %s!" % (_name(ch), _name(victim), him, where), ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act("%s charges at you, driving you %s!" % (_name(ch), where), ch, None, victim, merc.TO_VICT)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE * 2)
    else:
        helpers.myell(victim, "Help! %s is trying to drive me away!" % ch.name)
        handler_game.act("You charge at %s, but fail to drive %s %s!" % (_name(victim), him, where), ch, None, victim, merc.TO_CHAR)
        handler_game.act(
            "%s charges at %s, but fails to drive %s %s!" % (_name(ch), _name(victim), him, where),
            ch, None, victim, merc.TO_NOTVICT,
        )
        handler_game.act("%s charges at you, but fails to drive you %s!" % (_name(ch), where), ch, None, victim, merc.TO_VICT)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE * 2)
        return
    fight.stop_fighting(ch, True)
    mark = handler_game.AFFECT_DATA(type="drive")
    state.affect(mark).aftype = state.AFT_INVIS
    victim.affect_add(mark)
    handler_ch.move_char(ch, direction, False)
    handler_ch.move_char(victim, direction, False)
    fight.set_fighting(ch, victim)
    helpers.wait_state(ch, merc.PULSE_VIOLENCE * 2)


# --- binds, unbind --------------------------------------------------------------------------


def do_bind(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_bind 9629-9717: a sack over a sleeper's head and a rope
    round its legs: blind, and 5 less dexterity, until it breaks free. KBK
    asks is_affected(ch, AFF_HASTE), a skill of that number: never."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    if ch.is_npc():
        return
    if state.skill(ch, "binds") == 0:
        ch.send("Huh?\n")
        return
    if not arg:
        ch.send("Attempt to bind who?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("You can't do that.\n")
        return
    if victim.position != merc.POS_SLEEPING:
        ch.send("They must be sleeping for you to bind them.\n")
        return
    if victim.is_affected("binds"):
        ch.send("They are already bound.\n")
        return
    if fight.is_safe(victim, ch):  # as KBK: the victim's side
        return
    chance = state.skill(ch, "binds") - 20
    if victim.stat(merc.STAT_DEX) > ch.stat(merc.STAT_DEX):
        chance -= 20
    if game_utils.number_percent() < chance:
        af = handler_game.AFFECT_DATA(
            where=merc.TO_AFFECTS, type="binds", level=ch.level, duration=-1, bitvector=AffectFlag.BLIND,
            modifier=-5, location=merc.APPLY_DEX,
        )
        state.affect(af).aftype = state.AFT_SKILL
        victim.affect_add(af)
        handler_game.act("$n puts a sack over $N's head and ties a rope around his legs tightly.", ch, None, victim, merc.TO_NOTVICT)
        victim.send("You feel someone putting something over your head and legs.")
        handler_game.act("You put a sack over $N's head and tie a rope around his legs tightly.", ch, None, victim, merc.TO_CHAR)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE)
        state.improve(ch, "binds", True, 1)
    else:
        handler_game.act("$n tries to put a sack over $N's head but it rips.", ch, None, victim, merc.TO_NOTVICT)
        victim.send("You feel someone trying to put something over your head and legs.")
        handler_game.act("You try to put a sack over $N's head but it rips.", ch, None, victim, merc.TO_CHAR)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE * 3)
        state.improve(ch, "binds", False, 3)


def do_unbind(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_unbind 9761-9781: break free of the binds, 70 times in
    100."""
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    if not ch.is_affected("binds"):
        ch.send("You are not bound.\n")
        return
    if game_utils.number_percent() > 30:
        handler_game.act("You break free of the bindings on your head and legs.", ch, None, None, merc.TO_CHAR)
        handler_game.act("$n breaks free of the bindings on $s head and legs.", ch, None, None, merc.TO_ROOM)
        ch.affect_strip("binds")
    else:
        handler_game.act("You fail to break free of the bindings on your head and legs.", ch, None, None, merc.TO_CHAR)
        handler_game.act("$n fails to break free of the bindings on $s head and legs.", ch, None, None, merc.TO_ROOM)
    helpers.wait_state(ch, merc.PULSE_VIOLENCE)


# --- blitz ----------------------------------------------------------------------------------


def _saves_dispel(dis_level: int, spell_level: int, duration: int) -> bool:
    """KBK magic.c saves_dispel 304-314 (not stock's: 68 and 20-80, and a
    lasting affect always saves, without a draw)."""
    save = 68 + (spell_level - dis_level) * 5
    if duration == -1:
        return True
    save = max(20, min(save, 80))
    return game_utils.number_percent() < save


def _check_dispel(dis_level: int, victim: Living, name: str) -> bool:
    """KBK magic.c check_dispel 10479-10503: the first of the affects of that
    name that fails its save goes (KBK does not weaken the others)."""
    if not victim.is_affected(name):
        return False
    for af in list(victim.affected):
        if af.type == name and not _saves_dispel(dis_level, af.level, af.duration):
            victim.affect_strip(name)
            msg_off = const.skill_table[name].msg_off if name in const.skill_table else ""
            if msg_off:
                victim.send(msg_off + "\n")
            return True
    return False


def do_blitz(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_blitz 9783-9982: the rager's charge. It pummels the
    victim to the ground, and one time in ten it may strip a protection."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch = ctx.ch
    if state.cabal_down(ch, "rager", True):
        return
    arg = ctx.word()
    chance = state.skill(ch, "blitz")
    if chance == 0:
        ch.send("Blitzing? What's that?\n")
        return
    if ch.is_npc() and ch.is_affected(AffectFlag.CHARM):
        return
    victim = helpers.victim_of(ch, arg)
    if victim is None:
        return
    if victim.position < merc.POS_FIGHTING:
        handler_game.act("You'll have to let $M get back up first.", ch, None, victim, merc.TO_CHAR)
        return
    if victim is ch:
        ch.send("You try to blitz your brains out, but fail.\n")
        return
    if victim.fighting is not ch and ch.fighting is not None:
        ch.send("You must be directly fighting that person to blitz them.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act("But $N is your friend!", ch, None, victim, merc.TO_CHAR)
        return
    chance += helpers.c_div(ch.carry_weight, 200)
    chance -= helpers.c_div(victim.carry_weight, 200)
    chance += (ch.size - victim.size) * 5
    for name in ("protective shield", "wraithform", "fireshield"):
        if victim.is_affected(name):
            chance -= 5
    chance += ch.stat(merc.STAT_STR) + 5
    chance -= victim.stat(merc.STAT_DEX)
    chance -= helpers.c_div(helpers.get_ac(victim, merc.AC_BASH), 20)
    if helpers.off(ch, OffFlag.FAST) or ch.is_affected(AffectFlag.HASTE):
        chance += 10
    if ch.is_affected("bloodthirst"):
        chance += 10
    if ch.is_affected("berserk"):
        chance += 10
    if helpers.off(victim, OffFlag.FAST) or victim.is_affected(AffectFlag.HASTE):
        chance -= 5
    chance += ch.level - victim.level
    if ch.is_pc and victim.is_pc and (victim.fighting is None or ch.fighting is None):
        helpers.myell(victim, "Help! %s is blitzing me!" % state_checks.PERS(ch, victim))
    if victim.is_pc and chance < state.skill(victim, "dodge"):
        chance -= 3 * (state.skill(victim, "dodge") - chance)
    imod = 25
    if ch.is_pc:
        chance += 15
    if game_utils.number_percent() >= chance - 20:
        kbk_fight.damage(ch, victim, 0, "blitz", merc.DAM_BASH, False)
        handler_game.act("You fall over and bite the dust!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n falls flat on $s face, eating a mouthful of dirt.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("You evade $n's blitz, and $e falls flat on $s face.", ch, None, victim, merc.TO_VICT)
        helpers.check_cheap_shot(victim, ch)
        state.improve(ch, "blitz", False, 3)
        ch.position = merc.POS_RESTING
        helpers.wait_state(ch, 2 * merc.PULSE_VIOLENCE)
        return
    handler_game.act("$n pummels you to the ground with excruciating force!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You slam into $N, pummeling $M into the ground!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n pummels $N into the ground with a powerful blitz.", ch, None, victim, merc.TO_NOTVICT)
    kbk_fight.damage(ch, victim, 3 * ch.size + chance, "blitz", merc.DAM_BASH, True)
    state.improve(ch, "blitz", True, 3)
    helpers.wait_state(victim, int(merc.PULSE_VIOLENCE * 1.5))
    helpers.wait_state(ch, 2 * merc.PULSE_VIOLENCE)
    if game_utils.number_percent() <= 90:
        return
    # Each: the affect, the dispel's level, what the room sees.
    for name, level, gone in (
        ("sanctuary", ch.level - 3, "The white aura about $n vanishes!"),
        ("fireshield", ch.level, "The fire around $n vanishes!"),
        ("stone skin", ch.level - 2, "The skin of $n softens into flesh!"),
        ("wraithform", ch.level - 2, "The body of $n fades back into the Prime Material Plane!"),
        ("shroud", ch.level, "The black aura about $n vanishes!"),
    ):
        if victim.is_affected(name) and game_utils.number_percent() < chance - imod and _check_dispel(level, victim, name):
            handler_game.act("$n looks stunned as $s mind wanders from $s spells.", victim, None, None, merc.TO_ROOM)
            handler_game.act("Your head throbs with pain as you lose control over your spells.", victim, None, None, merc.TO_CHAR)
            handler_game.act(gone, victim, None, None, merc.TO_ROOM)
            return


# --- ambush ---------------------------------------------------------------------------------


def _check_chargeset(ch: Living, victim: Living) -> bool:
    """KBK extra.c check_chargeset 3628-3666: the victim's polearm halts a
    charge. As KBK, the level that counts is that of ``ch``'s class."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    chance = state.skill(victim, "charge set")
    if chance == 0 or victim.level < helpers.skill_level(ch, "charge set"):
        return False
    weapon = victim.get_eq("main_hand")
    if weapon is None or weapon.value[0] != "polearm":
        return False
    if not victim.can_see(ch):
        chance -= 30
    if victim.position != merc.POS_FIGHTING and state_checks.IS_AWAKE(victim):
        if game_utils.number_percent() < chance:
            handler_game.act("$n's attack is suddenly halted by the tip of $p!", ch, weapon, victim, merc.TO_VICT)
            handler_game.act("Your attack is suddenly halted by the tip of $p!", ch, weapon, victim, merc.TO_CHAR)
            handler_game.act("$n's attack is suddenly halted by the tip of $p!", ch, weapon, victim, merc.TO_NOTVICT)
            state.improve(victim, "charge set", True, 1)
            kbk_fight.one_hit_new(
                victim, ch, "charge set", kbk_fight.HIT_NOSPECIALS, kbk_fight.HIT_UNBLOCKABLE, kbk_fight.HIT_NOADD, 350, None
            )
            return True
        handler_game.act("Your $p fails to stop $n.", ch, weapon, victim, merc.TO_VICT)
        state.improve(victim, "charge set", False, 2)
    return False


def do_ambush(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_ambush 10260-10336: from camouflage, a round of blows
    that the victim does not see coming (lib/fight.py multiplies its damage).
    A victim in a fight takes the moving ambush skill."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch = ctx.ch
    arg = ctx.word()
    if not arg:
        ch.send("Ambush whom?\n")
        return
    if ch.fighting is not None:
        ch.send("But you're still fighting!\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    camouflage = state.flag(AffectFlag, "camouflage")
    if not (camouflage and ch.is_affected(camouflage)) or victim.can_see(ch):
        ch.send("But they can still see you.\n")
        return
    if victim is ch:
        ch.send("That's just not possible.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if _check_chargeset(ch, victim):
        return
    chance = state.skill(ch, "moving ambush")
    if victim.fighting is not None and (chance < 3 or ch.level < helpers.skill_level(ch, "moving ambush")):
        ch.send("They are moving around too much to ambush.\n")
        return
    if victim.fighting is not None and game_utils.number_percent() >= chance:
        ch.send("You can't quite pin them down for your ambush.\n")
        return
    if ch.is_pc and victim.is_pc and victim.fighting is None:
        helpers.myell(victim, "Help! I've been ambushed by %s!" % state_checks.PERS(ch, victim))
    helpers.wait_state(ch, const.skill_table["ambush"].beats)
    if game_utils.number_percent() < state.skill(ch, "ambush") or (
        state.skill(ch, "ambush") >= 2 and not state_checks.IS_AWAKE(victim)
    ):
        state.improve(ch, "ambush", True, 1)
        kbk_fight.multi_hit(ch, victim, "ambush")
    else:
        state.improve(ch, "ambush", False, 1)
        kbk_fight.damage(ch, victim, 0, "ambush", merc.DAM_NONE, True)


# --- swordplay ------------------------------------------------------------------------------


def _combo_level(ch: Living) -> int:
    """The level of the last combo counter on ``ch`` (KBK walks the list and
    keeps the last one it meets); 0 for none."""
    level = 0
    for af in ch.affected:
        if af.type == COMBO:
            level = af.level
    return level


def _counter(ch: Living, level: int) -> None:
    """KBK's affectCounter: an invisible counter of ``level`` points, for a
    round."""
    state = api.pack_module("kbk/lib/state.py")
    af = handler_game.AFFECT_DATA(type=COMBO, level=level, duration=1)
    state.affect(af).aftype = state.AFT_INVIS
    ch.affect_add(af)


def _skill_affect(name: str, level: int, duration: int, location: int = merc.APPLY_NONE, modifier: int = 0) -> AFFECT_DATA:
    state = api.pack_module("kbk/lib/state.py")
    af = handler_game.AFFECT_DATA(type=name, level=level, duration=duration, location=location, modifier=modifier)
    state.affect(af).aftype = state.AFT_SKILL
    return af


def _shatter(victim: Living, duration: int, modifier: int) -> None:
    """Boneshatter: less dexterity and strength."""
    af = _skill_affect("boneshatter", 51, duration, merc.APPLY_DEX, modifier)
    victim.affect_add(af)
    af.location = merc.APPLY_STR
    victim.affect_add(af)


def _soften(ch: Living, victim: Living, wield: Items | None, modifier: int) -> None:
    """Soften: more damage taken (APPLY_DAM_MOD)."""
    state = api.pack_module("kbk/lib/state.py")
    handler_game.act("You feel frail.", ch, wield, victim, merc.TO_VICT)
    handler_game.act("$N seems more frail.", ch, wield, victim, merc.TO_NOTVICT)
    handler_game.act("$N seems more frail.", ch, wield, victim, merc.TO_CHAR)
    victim.affect_add(_skill_affect("soften", 51, 3, state.APPLY_DAM_MOD, modifier))


def _bones_message(ch: Living, victim: Living, wield: Items | None) -> None:
    handler_game.act("You feel your bones shatter under the force of $n's attack!", ch, wield, victim, merc.TO_VICT)
    handler_game.act("$N's bones shatter under the force of $n's attack!", ch, wield, victim, merc.TO_NOTVICT)
    handler_game.act("$N's bones shatter under the force of your attack!", ch, wield, victim, merc.TO_CHAR)


# KBK check_paladin_combo: at each level, the glow, the strike's line and
# noun, its multiplier and the spell it casts on its bearer.
_COMBOS = {
    5: ("glows softly.", "a powerful slice!", "You slash $N with great force!", 300, "slice", ""),
    10: ("glows faintly.", "a powerful slice!", "You slash $N with great force!", 500, "slice", "cure light"),
    15: ("hums loudly.", "a powerful strike of faith!", "You slash $N with immense force!", 700, "strike of faith", "cure serious"),
    20: ("glows with radiant light.", "a powerful strike of fervor!", "You slash $N with immense force!", 850,
         "strike of fervor", "cure critical"),
    25: ("shines brightly.", "a powerful strike of conviction!", "You slash $N with immense force!", 1000,
         "strike of conviction", "heal"),
    30: ("pulses with power!", "a powerful strike of virtue!", "You slash $N with immense force!", 1200,
         "strike of divine virtue", "rejuvenate"),
}


def check_paladin_combo(ch: Living, victim: Living) -> None:
    """KBK fight.c check_paladin_combo 10407-10606: at 5, 10, ... 30 combo
    points the paladin's sword strikes hard, heals its bearer by a spell
    (rejuvenate does nothing until its spell is here) and may shatter bones
    and soften the victim; past 30 the focus is lost."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    wield = ch.get_eq("main_hand")
    level = _combo_level(ch)
    if not ch.is_affected(COMBO):
        return
    if level in _COMBOS:
        ch.do_say("Raaaagh!!")
        glow, strike, mine, multiplier, noun, spell = _COMBOS[level]
        handler_game.act("$n's $p " + glow, ch, wield, victim, merc.TO_VICT)
        handler_game.act("$n's $p " + glow, ch, wield, victim, merc.TO_NOTVICT)
        handler_game.act("$p " + glow, ch, wield, victim, merc.TO_CHAR)
        handler_game.act("$n delivers " + strike, ch, wield, victim, merc.TO_VICT)
        handler_game.act("$n delivers " + strike, ch, wield, victim, merc.TO_NOTVICT)
        handler_game.act(mine, ch, wield, victim, merc.TO_CHAR)
        kbk_fight.one_hit_new(
            ch, victim, merc.TYPE_UNDEFINED, kbk_fight.HIT_NOSPECIALS, kbk_fight.HIT_UNBLOCKABLE, kbk_fight.HIT_NOADD,
            multiplier, noun,
        )
        if spell:
            handler_magic.obj_cast_spell(spell, 51, ch, ch, wield)
        if level == 15 and game_utils.number_percent() < 50:
            _bones_message(ch, victim, wield)
            _shatter(victim, 7, -5)
        elif level == 20 and game_utils.number_percent() < 50:
            _soften(ch, victim, wield, 10)
        elif level == 25:
            # As KBK: whether the paladin itself is shattered or softened.
            if game_utils.number_percent() < 50 and not ch.is_affected("boneshatter"):
                _bones_message(ch, victim, wield)
                _shatter(victim, 3, -8)
            if game_utils.number_percent() < 50 and not ch.is_affected("soften"):
                _soften(ch, victim, wield, 15)
        elif level == 30:
            if not victim.is_affected("boneshatter"):
                _shatter(victim, 3, -10)
            if not victim.is_affected("soften"):
                _soften(ch, victim, wield, 20)
        ch.affect_strip(COMBO)
        return
    if level > 30:
        handler_game.act(
            "The power running through your veins becomes too much to bare and you lose your focus!", ch, None, None, merc.TO_CHAR
        )
        ch.affect_strip(COMBO)


def _knock_away(victim: Living, weapon: Items) -> None:
    """KBK do_swordplay 10727-10735: the victim's weapon falls (or stays with
    it, if it may not leave it), and a mob that may picks it up."""
    state = api.pack_module("kbk/lib/state.py")
    if state.char(victim).dual_wield == weapon.instance_id:
        state.char(victim).dual_wield = 0
    victim.get(weapon)
    if weapon.extra_flags & (ExtraFlag.NO_DROP | ExtraFlag.INVENTORY):
        victim.put(weapon)
        return
    cast("Room", victim.in_room).put(weapon)  # Room: a fighter is somewhere
    if victim.is_npc() and victim.wait == 0 and victim.can_see_item(weapon):
        handler_item.get_item(victim, weapon, None)


def do_swordplay(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_swordplay 10608-10880: the paladin's techniques with a
    two-handed sword. Each strikes and gains combo points (an invisible
    affect, "paladin combo counter PC"); check_paladin_combo spends them."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch = ctx.ch
    wield = ch.get_eq("main_hand")
    victim = ch.fighting
    argument = ctx.rest.strip()
    if state.skill(ch, "swordplay") < 5:
        ch.send("You are not learned in two-handed swordplay.\n")
        return
    if wield is None or wield.value[0] != "sword" or not wield.weapon_flags & WeaponFlag.TWO_HANDED:
        ch.send("You must be using a two-handed sword to use the paladin techniques.\n")
        return
    if victim is None:
        ch.send("You aren't fighting anyone.\n")
        return
    if not argument:
        ch.send("Which technique (Jab, Slash, Charge, Thrust, Downslash, Doubleslash, Whirl)?\n")
        return
    if game_utils.number_percent() > state.skill(ch, "swordplay"):
        handler_game.act("$n attempts to execute a complex maneuver with $s sword, but botches it and fails.", ch, None, None, merc.TO_ROOM)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE)
        ch.send("You attempt to execute a swordplay maneuver, but botch it.\n")
        return
    state.improve(ch, "swordplay", True, 4)
    victim_wield = victim.get_eq("main_hand") or state.second_weapon(victim)
    level = _combo_level(ch)
    if not ch.is_affected(COMBO):
        _counter(ch, 0)

    def strike(multiplier: int, noun: str, target: Living = victim) -> None:
        kbk_fight.one_hit_new(
            ch, target, merc.TYPE_UNDEFINED, kbk_fight.HIT_NOSPECIALS, kbk_fight.HIT_UNBLOCKABLE, kbk_fight.HIT_NOADD,
            multiplier, noun,
        )

    def gain(points: int, wait: int) -> None:
        ch.affect_strip(COMBO)
        _counter(ch, level + points)
        ch.send("You gain %d combo points!\n" % points)
        check_paladin_combo(ch, victim)
        helpers.wait_state(ch, wait)

    if _prefix(argument, "slash"):
        handler_game.act("Bringing $p around, $n slashes you across the stomach!", ch, wield, victim, merc.TO_VICT)
        handler_game.act("Bringing $p sword around, $n slashes $N across the stomach!", ch, wield, victim, merc.TO_NOTVICT)
        handler_game.act("Bringing $p around, you slash $N across the stomach!", ch, wield, victim, merc.TO_CHAR)
        if game_utils.number_percent() < 20 and not victim.is_affected("crossslice"):
            handler_game.act("$n's slash leaves a deep wound within you!", ch, None, victim, merc.TO_VICT)
            handler_game.act("$n's slash leaves a deep wound within $N!", ch, None, victim, merc.TO_NOTVICT)
            handler_game.act("Your slash leaves a deep wound within $N!", ch, None, victim, merc.TO_CHAR)
            wound = _skill_affect("crossslice", 25, 10)
            wound.where = merc.TO_AFFECTS
            state.affect(wound).name = "bleeding"
            victim.affect_add(wound)
        strike(150, "slash")
        gain(3, merc.PULSE_VIOLENCE)
    elif _prefix(argument, "charge"):
        handler_game.act(
            "Yelling a cry, $n charges towards you and uses $s momentum to deliver a powerful slice!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "Yelling a cry, $n charges towards $N and uses $s momentum to deliver a powerful slice!", ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act(
            "Yelling a cry, you charge towards $N and use your momentum to deliver a powerful slice!", ch, None, victim, merc.TO_CHAR
        )
        if game_utils.number_percent() < 30:
            handler_game.act("$n sees an opening in your defenses and charges into you, sending you flying!", ch, None, victim, merc.TO_VICT)
            handler_game.act("$n charges into $N, sending $S flying!", ch, None, victim, merc.TO_NOTVICT)
            handler_game.act("Seizing a moment of weakness, you charge into $N, sending $M flying!", ch, None, victim, merc.TO_CHAR)
            helpers.wait_state(victim, int(merc.PULSE_VIOLENCE * 1.5))
        strike(170, "charge")
        gain(6, merc.PULSE_VIOLENCE * 2)
    elif _prefix(argument, "thrust"):
        handler_game.act("$n thrusts $p past your defenses and into your flesh!", ch, wield, victim, merc.TO_VICT)
        handler_game.act("$n thrusts $p past $N's defenses and into $S flesh!", ch, wield, victim, merc.TO_NOTVICT)
        handler_game.act("You thrust $p past $N's defenses and into $S flesh!", ch, wield, victim, merc.TO_CHAR)
        if game_utils.number_percent() < 20 and victim_wield is not None and ch.can_see_item(victim_wield):
            if (
                victim_wield.extra_flags & state.flag(ExtraFlag, "no_disarm")
                or victim_wield.extra_flags & ExtraFlag.NO_REMOVE
                or victim.is_affected("spiderhands")
                or (victim.is_affected("unholy affinity") and helpers.affected_obj(victim_wield, "unholy bless"))
            ):
                handler_game.act("$n twists $p gracefully, but cannot disarm you! ", ch, wield, victim, merc.TO_VICT)
                handler_game.act("$n twists $p gracefully, but cannot disarm $N!", ch, wield, victim, merc.TO_NOTVICT)
                handler_game.act("Finding an opening, you twist $p, but cannot disarm $N!", ch, wield, victim, merc.TO_CHAR)
            else:
                handler_game.act("$n twists $p gracefully and disarms you! ", ch, wield, victim, merc.TO_VICT)
                handler_game.act("$n twists $p gracefully and disarms $N!", ch, wield, victim, merc.TO_NOTVICT)
                handler_game.act("Finding an opening, you twist $p and disarm $N!", ch, wield, victim, merc.TO_CHAR)
                _knock_away(victim, victim_wield)
        strike(160, "thrust")
        gain(5, merc.PULSE_VIOLENCE * 2)
    elif _prefix(argument, "downslash"):
        handler_game.act("$n swings $p diagonally across your legs!", ch, wield, victim, merc.TO_VICT)
        handler_game.act("$n swings $p diagonally across $N's legs!", ch, wield, victim, merc.TO_NOTVICT)
        handler_game.act("You swing $p diagonally across $N's legs!", ch, wield, victim, merc.TO_CHAR)
        if game_utils.number_percent() < 20 and not victim.is_affected("hobble"):
            handler_game.act("A shooting pain runs through your thigh and you find yourself limping!", ch, None, victim, merc.TO_VICT)
            handler_game.act("$N's eyes widen as $S thigh begins pouring blood!", ch, None, victim, merc.TO_NOTVICT)
            handler_game.act("$N's eyes widen as $S thigh begins pouring blood!", ch, None, victim, merc.TO_CHAR)
            hobble = _skill_affect("hobble", 51, game_utils.number_range(1, 3))
            hobble.where = merc.TO_AFFECTS
            victim.affect_add(hobble)
            hobble.location = merc.APPLY_DEX
            hobble.modifier = game_utils.number_range(-6, -4)
            victim.affect_add(hobble)
        strike(130, "downslash")
        gain(4, int(merc.PULSE_VIOLENCE * 1.75))
    elif _prefix(argument, "jab"):
        handler_game.act("$n quickly jabs you with $p!", ch, wield, victim, merc.TO_VICT)
        handler_game.act("$n quickly jabs $N with $p!", ch, wield, victim, merc.TO_NOTVICT)
        handler_game.act("You quickly jab $N with $p!", ch, wield, victim, merc.TO_CHAR)
        strike(110, "jab")
        gain(2, merc.PULSE_VIOLENCE)
    elif _prefix(argument, "doubleslash"):
        handler_game.act("$n brings $p around and slashes you across the chest!", ch, wield, victim, merc.TO_VICT)
        handler_game.act("$n brings $p around and slashes $N across the chest!", ch, wield, victim, merc.TO_NOTVICT)
        handler_game.act("You bring $p around and slash $N across the chest!", ch, wield, victim, merc.TO_CHAR)
        strike(150, "slash")
        # KBK tests the pointer, which is never NULL here: the second blow
        # always comes (one_hit_new does nothing to one who has died).
        line = "quickly spins and brings $p around a second time, slamming its flat into $N's head!"
        handler_game.act("$n " + line, ch, wield, victim, merc.TO_VICT)
        handler_game.act("$n " + line, ch, wield, victim, merc.TO_NOTVICT)
        handler_game.act("You quickly spin and bring $p around a second time, slamming its flat into $N's head!", ch, wield, victim, merc.TO_CHAR)
        strike(150, "smash")
        gain(7, merc.PULSE_VIOLENCE * 2)
    elif _prefix(argument, "whirl"):
        lines = (
            "$n slashes you across the chest!",
            "$n's slash catches you in the arm!",
            "$n's slash connects with your stomach!",
            "$n's slash cleaves into your leg!",
        )
        room = cast("Room", ch.in_room)  # Room: a fighter is somewhere
        for number in list(room.people):
            target = instance.characters.get(number)
            if target is None or target.fighting is not ch:
                continue
            handler_game.act("$n whirls and brings $p around, dicing $s enemies!", ch, wield, None, merc.TO_ROOM)
            handler_game.act(lines[game_utils.number_range(1, 4) - 1], ch, wield, target, merc.TO_VICT)
            handler_game.act("You whirl and bring $p around, dicing your enemies!", ch, wield, target, merc.TO_CHAR)
            strike(100, "whirl", target)
            ch.affect_strip(COMBO)
        # As KBK: the old counter goes only when a blow was struck.
        _counter(ch, level + 8)
        ch.send("You gain 8 combo points!\n")
        check_paladin_combo(ch, victim)
        helpers.wait_state(ch, merc.PULSE_VIOLENCE * 2)
    else:
        ch.send("That is not a known swordplay maneuver.\n")


# --- lash -----------------------------------------------------------------------------------


def do_lash(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_lash 10882-10992: a whip or a flail at the legs brings
    the victim down."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "lash")
    if chance == 0:
        ch.send("You don't have the skill to lash people's legs.\n")
        return
    if ch.is_npc() and ch.is_affected(AffectFlag.CHARM):
        return
    weapon = ch.get_eq("main_hand")
    if weapon is None or weapon.value[0] not in ("whip", "flail"):
        chance -= 15
        weapon = state.second_weapon(ch)
    if weapon is None:
        ch.send("You aren't wielding any weapon to lash with.\n")
        return
    if weapon.value[0] not in ("whip", "flail"):
        ch.send("You need to be wielding a whip or flail to lash.\n")
        return
    victim = helpers.victim_of(ch, arg)
    if victim is None:
        return
    if victim.position in (merc.POS_SLEEPING, merc.POS_RESTING):
        handler_game.act("$N isn't on $S feet.", ch, None, victim, merc.TO_CHAR)
        return
    if victim is ch:
        ch.send("You try to lash your feet and look clumsy doing it.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act("But $N is your friend!", ch, None, victim, merc.TO_CHAR)
        return
    if helpers.off(ch, OffFlag.FAST) or ch.is_affected(AffectFlag.HASTE):
        chance += 5
    if helpers.off(victim, OffFlag.FAST) or victim.is_affected(AffectFlag.HASTE):
        chance -= 15
    chance += helpers.c_div(ch.stat(merc.STAT_DEX), 2)
    chance -= helpers.c_div(victim.stat(merc.STAT_DEX), 2)
    if victim.is_affected(AffectFlag.FLYING):
        chance -= game_utils.dice(2, 5)
    if ch.is_pc and ch.guild is not None and ch.guild.name in ("channeler", "necromancer", "elementalist"):
        chance -= 10
    chance += (ch.level - victim.level) * 3
    if ch.is_pc and victim.is_pc and (victim.fighting is None or ch.fighting is None):
        helpers.myell(victim, "Help! %s is lashing me!" % state_checks.PERS(ch, victim))
    if game_utils.number_percent() > chance:
        handler_game.act("$n lashes at $N's legs but misses.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$n lashes at your legs but misses.", ch, None, victim, merc.TO_VICT)
        handler_game.act("You lash at $N's legs but miss.", ch, None, victim, merc.TO_CHAR)
        state.improve(ch, "lash", False, 1)
        helpers.wait_state(ch, const.skill_table["lash"].beats)
        return
    handler_game.act("$n lashes $N's legs, sending $M crashing to the ground.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n lashes your legs, sending you crashing to the ground.", ch, None, victim, merc.TO_VICT)
    handler_game.act("You lash $N's legs, sending $M crashing to the ground.", ch, None, victim, merc.TO_CHAR)
    state.improve(ch, "lash", True, 1)
    helpers.wait_state(victim, 2 * merc.PULSE_VIOLENCE)
    helpers.wait_state(ch, merc.PULSE_VIOLENCE * 2)
    kbk_fight.damage(ch, victim, game_utils.dice(2, 7), "lash", merc.DAM_BASH, True)
    helpers.check_cheap_shot(ch, victim)
    victim.position = merc.POS_RESTING


# KBK interp.c 365, 344-345, 315, 279, 366, 281.
api.register("drive", do_drive, pos=merc.POS_FIGHTING)
api.register("binds", do_bind, pos=merc.POS_STANDING)
api.register("unbind", do_unbind, pos=merc.POS_FIGHTING)
api.register("blitz", do_blitz, pos=merc.POS_FIGHTING)
api.register("ambush", do_ambush, pos=merc.POS_FIGHTING)
api.register("swordplay", do_swordplay, pos=merc.POS_FIGHTING)
api.register("lash", do_lash, pos=merc.POS_FIGHTING)
