"""Wave 3, Task 6: function-by-function audit of stock fight.c.

Each test pins one divergence the audit found, against the stock C under
.superpowers/ref/rom24b6/src/fight.c. The audit table is
docs/superpowers/audits/2026-10-09-fight-audit.md.

RNG is pinned by monkeypatching game_utils.number_range (stock
number_range / number_percent) or game_utils.number_bits (helpers.pin_bits).
"""
import pytest
from helpers import _room, make_pc, pin_bits, pin_bits_by_caller, run, spawn_item, spawn_mob

from rom24 import (
    const,
    effects,
    fight,
    game_utils,
    handler_game,
    handler_magic,
    instance,
    merc,
)
from rom24.flags import ActFlag, AffectFlag, ExtraFlag, OffFlag, PlrFlag, WeaponFlag

CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
VEST = merc.OBJ_VNUM_SCHOOL_VEST
FIGHT_ROOM = 3008  # The Defunct Reception: empty, lit, not safe; one exit (down)
FAR_ROOM = 3005  # The Temple Square


def _gone(*chars):
    for ch in chars:
        if ch is None or ch.instance_id not in instance.characters:
            continue
        ch.fighting = None
        ch.extract(True)


def _fight(a, b):
    a.fighting = b
    b.fighting = a
    a.position = b.position = merc.POS_FIGHTING


def _plain_mob(room, level=10):
    """A cityguard with no off_flags, so no assist or skill branch fires
    unless a test sets one."""
    mob = spawn_mob(CITYGUARD, room, level=level)
    mob.off_flags = OffFlag(0)
    return mob


# --- violence_update -----------------------------------------------------------


def test_violence_update_walks_char_list_newest_first(monkeypatch, discord, booted_world):
    """fight.c violence_update (67-95): `for (ch = char_list; ...)`. Stock
    char_list is newest first (create_mobile and the nanny prepend), so in
    each round the newer of two fighters swings first."""
    room = _room(FIGHT_ROOM)
    older = _plain_mob(room)
    newer = _plain_mob(room)
    _fight(older, newer)
    order = []
    monkeypatch.setattr(fight, "multi_hit", lambda ch, victim, dt: order.append(ch.instance_id))
    monkeypatch.setattr(fight, "check_assist", lambda ch, victim: None)
    try:
        fight.violence_update()
        ours = [i for i in order if i in (older.instance_id, newer.instance_id)]
        assert ours == [newer.instance_id, older.instance_id]
        assert discord.drain() == []
    finally:
        _gone(older, newer)


# --- check_assist --------------------------------------------------------------


@pytest.mark.parametrize("who", ["self", "busy_member"])
def test_check_assist_only_awake_idle_rch_assist(monkeypatch, discord, booted_world, who):
    """fight.c check_assist (98-181, guard at 106): every branch sits inside
    `if (IS_AWAKE(rch) && rch->fighting == NULL)`. A character that is
    already fighting - the fighter itself, or an autoassisting group member
    busy with another foe - must not get a second round on the victim."""
    room = _room(FIGHT_ROOM)
    pc = make_pc(name="Auditassist%s" % who.capitalize(), room_vnum=FIGHT_ROOM, level=20)
    pc.act |= PlrFlag.AUTOASSIST
    mob = _plain_mob(room)
    _fight(pc, mob)
    member = other = None
    if who == "busy_member":
        member = make_pc(name="Auditassistmember", room_vnum=FIGHT_ROOM, level=20)
        member.act |= PlrFlag.AUTOASSIST
        member.leader = pc.instance_id
        other = _plain_mob(room)
        _fight(member, other)
    calls = []
    monkeypatch.setattr(fight, "multi_hit", lambda ch, victim, dt: calls.append(ch.instance_id))
    try:
        fight.check_assist(pc, mob)
        assert calls == []
        assert discord.drain() == []
    finally:
        _gone(pc, mob, member, other)


def test_check_assist_npc_target_walks_char_list_from_room_head(monkeypatch, discord, booted_world):
    """fight.c check_assist (161): the NPC target loop is
    `for (vch = ch->in_room->people; vch; vch = vch->next)`. It follows
    vch->next (char_list), not next_in_room: it starts at the room's first
    person and walks every older character in the world. A group member of
    the victim in another room is a candidate. If it wins the draw, the
    assister screams and calls multi_hit, which does nothing (one_hit
    returns: different room)."""
    room = _room(FIGHT_ROOM)
    far = make_pc(name="Auditassistfar", room_vnum=FAR_ROOM, level=10)  # oldest of ours
    victim = make_pc(name="Auditassistvictim", room_vnum=FIGHT_ROOM, level=10)
    far.leader = victim.instance_id
    ch = _plain_mob(room)
    rch = _plain_mob(room)  # newest: the room's first person
    rch.off_flags |= OffFlag.ASSIST_ALL
    _fight(ch, victim)
    draws = []

    def fake_range(low, high):
        draws.append((low, high))
        # Every number_range(0, number) returns 0, so the last eligible
        # character in the walk is the target.
        return 0

    # The first draw is number_bits(1) (fight.c 156): 1 means "assist".
    monkeypatch.setattr(game_utils, "number_bits", lambda width: 1)
    # can_see's sneak roll (handler.c 2478) for any sneaking character in
    # the walk: 1 is below any chance, so a sneaker stays unseen.
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)
    monkeypatch.setattr(game_utils, "number_range", fake_range)
    victim.captured.clear()
    try:
        fight.check_assist(ch, victim)
        assert "screams and attacks!" in "".join(victim.captured)
        assert rch.fighting is None  # the target was `far`, in another room
        assert discord.drain() == []
    finally:
        _gone(rch, ch, victim, far)


# --- mob_hit -------------------------------------------------------------------


def test_mob_hit_area_attack_walks_char_list_from_room_head(monkeypatch, discord, booted_world):
    """fight.c mob_hit (262-270): the area attack loop is
    `for (vch = ch->in_room->people; vch; vch = vch_next) vch_next = vch->next`
    - char_list order from the room's first person on. An attacker that is
    newer in char_list than the room's first person is never reached."""
    room = _room(FIGHT_ROOM)
    a_old = _plain_mob(room)
    ch = _plain_mob(room)
    victim = _plain_mob(room)
    a_new = _plain_mob(room)  # newest in char_list
    room.get(victim)
    room.put(victim)  # victim is now the room's first person, a_new second
    ch.off_flags |= OffFlag.AREA_ATTACK
    ch.wait = 1  # skip the special-attack roll at the end of mob_hit
    ch.fighting = victim
    a_old.fighting = ch
    a_new.fighting = ch
    hit = []
    monkeypatch.setattr(fight, "one_hit", lambda c, v, dt: hit.append(v.instance_id))
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: high)
    # no extra attacks: mob_hit's second and third attack rolls (fight.c 284, 296)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 100)
    try:
        fight.mob_hit(ch, victim, merc.TYPE_UNDEFINED)
        assert a_old.instance_id in hit
        assert a_new.instance_id not in hit
        assert discord.drain() == []
    finally:
        _gone(a_old, ch, victim, a_new)


def test_mob_hit_unarmed_warrior_does_not_try_disarm(monkeypatch, discord, booted_world):
    """fight.c mob_hit case 2 (337-343): an NPC without OFF_DISARM calls
    do_disarm only if `get_weapon_sn(ch) != gsn_hand_to_hand`. The port's
    get_weapon_sn returns the skill name "hand to hand", so an unarmed
    ACT_WARRIOR mob must not call do_disarm."""
    room = _room(FIGHT_ROOM)
    ch = _plain_mob(room)
    victim = _plain_mob(room)
    ch.act |= ActFlag.WARRIOR
    assert ch.get_eq("main_hand") is None
    ch.wait = 0
    ch.fighting = victim

    def fake_range(low, high):
        if (low, high) == (0, 2):
            return 0  # no mage/cleric cast
        if (low, high) == (0, 8):
            return 2  # the disarm case
        return high

    monkeypatch.setattr(game_utils, "number_range", fake_range)
    # no second or third attack (fight.c 284, 296)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 100)
    monkeypatch.setattr(fight, "one_hit", lambda c, v, dt: None)
    tried = []
    monkeypatch.setattr(ch, "do_disarm", lambda arg: tried.append(arg), raising=False)
    try:
        fight.mob_hit(ch, victim, merc.TYPE_UNDEFINED)
        assert tried == []
        assert discord.drain() == []
    finally:
        _gone(ch, victim)


# --- one_hit -------------------------------------------------------------------


@pytest.mark.parametrize(
    "flag, dam_type",
    [
        ("vampiric", merc.DAM_NEGATIVE),
        ("flaming", merc.DAM_FIRE),
        ("frost", merc.DAM_COLD),
        ("shocking", merc.DAM_LIGHTNING),
    ],
)
def test_one_hit_weapon_flags_fire_without_poison(monkeypatch, discord, booted_world, flag, dam_type):
    """fight.c one_hit (589-667): the vampiric, flaming, frost and shocking
    blocks each sit beside the poison block, not inside it. A flaming sword
    that is not also poisoned still burns."""
    room = _room(FIGHT_ROOM)
    pc = make_pc(name="Auditweapon%s" % flag.capitalize(), room_vnum=FIGHT_ROOM, level=30)
    mob = _plain_mob(room)
    sword = spawn_item(SWORD, pc)
    pc.equip(sword, to_loc="main_hand")
    sword.weapon_flags = WeaponFlag[flag.upper()]
    _fight(pc, mob)
    dealt = []

    def fake_damage(ch, victim, dam, dt, dtype, show):
        dealt.append(dtype)
        return True

    monkeypatch.setattr(fight, "damage", fake_damage)
    for name in ("fire_effect", "cold_effect", "shock_effect"):
        monkeypatch.setattr(effects, name, lambda *a, **k: None)
    # diceroll 19 always hits; every other draw takes its low end.
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: low)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)
    monkeypatch.setattr(game_utils, "number_bits", lambda width: 19)  # the d20 (fight.c 499): a hit
    try:
        fight.one_hit(pc, mob, merc.TYPE_UNDEFINED)
        assert dam_type in dealt
        assert discord.drain() == []
    finally:
        _gone(pc, mob)


def test_one_hit_skill_dt_unarmed_uses_own_dam_type(monkeypatch, discord, booted_world):
    """fight.c one_hit (426-435): for dt < TYPE_HIT (a skill such as
    backstab) with no weapon, dam_type is attack_table[ch->dam_type].damage,
    not DAM_BASH."""
    room = _room(FIGHT_ROOM)
    ch = _plain_mob(room)
    victim = _plain_mob(room)
    slash = next(i for i, a in const.attack_table.items() if a.damage == merc.DAM_SLASH)
    ch.dam_type = slash
    assert ch.get_eq("main_hand") is None
    dealt = []
    monkeypatch.setattr(
        fight, "damage", lambda c, v, dam, dt, dtype, show: dealt.append(dtype) or False
    )
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: low)
    pin_bits(monkeypatch, lambda width: 0)  # the d20 (fight.c 499) is 0: a miss
    try:
        fight.one_hit(ch, victim, "backstab")
        assert dealt == [merc.DAM_SLASH]
        assert discord.drain() == []
    finally:
        _gone(ch, victim)


# --- check_killer --------------------------------------------------------------


def test_check_killer_sets_plr_killer_once(monkeypatch, discord, booted_world):
    """fight.c check_killer (1251): `SET_BIT(ch->act, PLR_KILLER)` sets the
    flag in place. The port's state_checks.SET_BIT returns a new value, and
    the result was thrown away, so the flag never stuck: every attack on a
    clan PC printed the KILLER line again (twice per kill: once from
    do_kill, once from damage)."""
    attacker = make_pc(name="Auditkiller", room_vnum=FIGHT_ROOM, level=20)
    victim = make_pc(name="Auditkillee", room_vnum=FIGHT_ROOM, level=20)
    attacker.clan = "rom"
    victim.clan = "rom"
    victim.hit = victim.max_hit = 1000
    # Every swing misses: the d20 (fight.c 499) is 0. Every other roll takes
    # its low end, the percent rolls (second and third attack, dodge) too.
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: low)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)
    pin_bits_by_caller(monkeypatch, {"swing_missed": 0})  # the d20 (fight.c 499) is 0: a miss
    banner = "*** You are now a KILLER!! ***"
    try:
        out = run(attacker, "kill Auditkillee")
        assert attacker.act & PlrFlag.KILLER
        assert out.count(banner) == 1
        # A second fight: already a KILLER, so no new banner.
        fight.stop_fighting(attacker, True)
        attacker.wait = 0
        out = run(attacker, "kill Auditkillee")
        assert banner not in out
        assert attacker.act & PlrFlag.KILLER
        assert discord.drain() == []
    finally:
        _gone(attacker, victim)


# --- death_cry -----------------------------------------------------------------


def test_death_cry_does_not_move_the_dying_char(monkeypatch, discord, booted_world):
    """fight.c death_cry (1640-1653): stock only sets ch->in_room to each
    neighbour room for the act() and sets it back. It never calls
    char_to_room, so a plague carrier does not spread plague to the
    neighbours (char_to_room's plague spread), and the dying character
    keeps its place in its room's people list."""
    room = _room(FIGHT_ROOM)
    down = instance.rooms[room.exit[merc.DIR_DOWN].to_room]
    neighbour = make_pc(name="Auditcryneighbour", room_vnum=down.vnum, level=10)
    mob = _plain_mob(room)
    witness = make_pc(name="Auditcrywitness", room_vnum=FIGHT_ROOM, level=10)  # room head
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = "plague"
    af.level = 20
    af.duration = 5
    af.location = merc.APPLY_STR
    af.modifier = -5
    af.bitvector = AffectFlag.PLAGUE
    mob.affect_add(af)
    # number_bits(4) == 8: the plain death cry. Any number_bits(6) (plague
    # spread) rolls 0, and every save fails.
    pin_bits_by_caller(monkeypatch, {"death_cry": 8})  # every other caller rolls 0
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    people_before = list(room.people)
    try:
        fight.death_cry(mob)
        assert "You hear something's death cry." in "".join(neighbour.captured)
        assert not neighbour.is_affected(AffectFlag.PLAGUE)
        assert list(room.people) == people_before
        assert discord.drain() == []
    finally:
        _gone(neighbour, mob, witness)


# --- disarm / do_disarm ----------------------------------------------------------


def test_disarm_unarmed_victim_is_silent(discord, booted_world):
    """fight.c disarm (2091-2092): `if ((obj = get_eq_char(victim,
    WEAR_WIELD)) == NULL) return;` - no message."""
    ch = make_pc(name="Auditdisarmer", room_vnum=FIGHT_ROOM, level=20)
    victim = make_pc(name="Auditdisarmee", room_vnum=FIGHT_ROOM, level=20)
    ch.captured.clear()
    try:
        fight.disarm(ch, victim)
        assert ch.captured == []
        assert discord.drain() == []
    finally:
        _gone(ch, victim)


def test_do_disarm_armed_npc_without_off_disarm(monkeypatch, discord, booted_world):
    """fight.c do_disarm (2989-2994): the refusal is
    `get_eq_char(ch,WEAR_WIELD) == NULL && (hth == 0 || (IS_NPC(ch) &&
    !OFF_DISARM))`. An ARMED mob without OFF_DISARM (mob_hit sends warriors
    and thieves here) still gets to try."""
    room = _room(FIGHT_ROOM)
    ch = _plain_mob(room, level=50)
    ch.act |= ActFlag.WARRIOR
    ch_sword = spawn_item(SWORD, ch)
    ch.equip(ch_sword, to_loc="main_hand")
    victim = make_pc(name="Auditdisarmvictim", room_vnum=FIGHT_ROOM, level=5)
    v_sword = spawn_item(SWORD, victim)
    victim.equip(v_sword, to_loc="main_hand")
    _fight(ch, victim)
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: low)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)  # the disarm roll (fight.c 3032)
    victim.captured.clear()
    try:
        ch.do_disarm("")
        assert "DISARMS you" in "".join(victim.captured)
        assert victim.equipped["main_hand"] is None
        assert discord.drain() == []
    finally:
        # The disarmed sword lands in the room; take both swords out.
        for item in (ch_sword, v_sword):
            if item.instance_id in instance.items:
                item.extract()
        _gone(ch, victim)


# --- group_gain ----------------------------------------------------------------


def test_group_gain_zaps_worn_gear_in_carrying_order(monkeypatch, discord, booted_world):
    """fight.c group_gain (1756-1771): the zap loop walks ch->carrying
    (newest first) and skips unworn objects. Two zapped items go out in
    carrying order, not in wear-slot order."""
    room = _room(FIGHT_ROOM)
    pc = make_pc(name="Auditzapper", room_vnum=FIGHT_ROOM, level=20)
    victim = _plain_mob(room, level=20)
    vest = spawn_item(VEST, pc)  # older: body slot comes first in slot order
    pc.equip(vest, to_loc="body")
    sword = spawn_item(SWORD, pc)  # newer: first in ch->carrying
    pc.equip(sword, to_loc="main_hand")
    vest.extra_flags |= ExtraFlag.ANTI_EVIL
    sword.extra_flags |= ExtraFlag.ANTI_EVIL
    pc.alignment = -1000
    victim.alignment = -1000
    pc.captured.clear()
    try:
        fight.group_gain(pc, victim)
        out = "".join(pc.captured)
        first = out.index("You are zapped by %s" % sword.short_descr)
        second = out.index("You are zapped by %s" % vest.short_descr)
        assert first < second
        assert discord.drain() == []
    finally:
        for item in (sword, vest):
            if item.instance_id in instance.items:
                item.extract()
        _gone(pc, victim)
