"""Task 8 fix round 1: items 1-17 from the opus review of 932ea33..e8ef321.

Each test reproduces one stock-parity bug the review found and the
implementer missed, pinned against the cited stock C line. See
task-8-round1-findings.md for the full list and
.superpowers/sdd/2026-10-07-parity-wave-2/task-8-report.md's "Fix round 1"
section. Fix round 2 made several of these tests deterministic or bounded;
its "Fix round 2" section lists the RNG/division conversion per file.
"""
import inspect
import random

import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import (
    fight,
    game_utils,
    handler_ch,
    handler_game,
    handler_magic,
    handler_room,
    instance,
    interp,
    merc,
    object_creator,
    special,
    update,
)

MOB_VNUM = 3068  # a cityguard: killable, not protected
FIDO = 3062
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD


@pytest.fixture
def limbo(booted_world):
    return _room(merc.ROOM_VNUM_LIMBO)


def _gone(ch):
    if ch.instance_id in instance.characters:
        ch.extract(True)


# --- 1. spell_gas_breath: number_range(hpch/15+1, 8) could reverse --------------


def test_spell_gas_breath_handles_high_hp_without_crashing(limbo, discord):
    """hpch = max(16, ch.hit); at hpch >= 120 the low bound (hpch/15+1 >= 9)
    exceeds the fixed upper bound of 8, which random.randint raised on."""
    caster = make_pc(name="Gasbreather", room_vnum=merc.ROOM_VNUM_LIMBO, level=50)
    caster.hit = 200
    caster.mana = 1000
    victim = spawn_mob(MOB_VNUM, limbo, level=10)
    try:
        handler_magic.obj_cast_spell("gas breath", caster.level, caster, None, None)
        assert discord.drain() == []
    finally:
        _gone(caster)
        _gone(victim)


# --- 2. spell_heat_metal: number_range(1, item.level) could reverse ------------


def test_spell_heat_metal_handles_a_level_zero_item_without_crashing(
    booted_world, discord, monkeypatch
):
    """A level-0 item made random.randint(1, 0) raise; stock's
    number_range(1, 0) just returns 1."""
    caster = make_pc(name="Heatcaster3", room_vnum=3001, level=30)
    caster.learned["heat metal"] = 100
    caster.mana = 100
    victim = spawn_mob(FIDO, caster.in_room, level=20)
    sword = spawn_item(SWORD, victim)
    victim.equip(sword, to_loc="main_hand")
    sword.level = 0
    sword.flags.no_drop = True  # forces the "can't drop it, YOWCH" branch,
    # which is the one that rolls number_range(1, item.level)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    try:
        run(caster, "cast 'heat metal' fido")
        assert discord.drain() == []
    finally:
        _gone(caster)
        _gone(victim)


# --- 3. handler_room.get_random_room: random.choice on a dict_values ----------


def _open_rooms(count):
    """`count` empty rooms that pass every get_random_room filter as booted
    (no flags, no owner, no clan), lowest vnums first."""
    found = []
    for vnum in sorted(instance.instances_by_room):
        room = instance.rooms.get(instance.instances_by_room[vnum][0])
        if room is None or room.room_flags or room.owner or room.clan or room.people:
            continue
        found.append(room)
        if len(found) == count:
            return found
    raise AssertionError("not enough open rooms in the booted world")


def _draw_vnums(monkeypatch, vnums):
    """Make get_random_room's number_range(0, 65535) draw `vnums` in order.
    Running out fails the test, so a broken filter cannot loop forever."""
    planned = list(vnums)

    def draw(a, b):
        assert (a, b) == (0, 65535)
        assert planned, "get_random_room kept drawing past the planned vnums"
        return planned.pop(0)

    monkeypatch.setattr(handler_room.game_utils, "number_range", draw)


def _pick_after(monkeypatch, ch, rejected, accepted):
    """Draw `rejected` first, then `accepted`; return the room picked."""
    _draw_vnums(monkeypatch, [rejected.vnum, accepted.vnum])
    return handler_room.get_random_room(ch)


def test_get_random_room_retries_a_vnum_with_no_room(monkeypatch, booted_world):
    """random.choice(instance.rooms.values()) always raised TypeError
    (dict_values isn't indexable); spell_teleport and do_enter's random
    portals crashed outright. Stock draws vnums until one exists."""
    ch = make_pc(name="Teleportee3", room_vnum=3001, level=10)
    (accepted,) = _open_rooms(1)
    missing = next(v for v in range(65535, 0, -1) if v not in instance.instances_by_room)
    _draw_vnums(monkeypatch, [missing, accepted.vnum])
    try:
        assert handler_room.get_random_room(ch) is accepted
    finally:
        _gone(ch)


def test_get_random_room_skips_a_room_the_char_cannot_see(monkeypatch, booted_world):
    ch = make_pc(name="Teleportee3a", room_vnum=3001, level=10)
    rejected, accepted = _open_rooms(2)
    rejected.room_flags |= merc.ROOM_GODS_ONLY  # can_see_room: mortals can't
    try:
        assert _pick_after(monkeypatch, ch, rejected, accepted) is accepted
    finally:
        rejected.room_flags &= ~merc.ROOM_GODS_ONLY
        _gone(ch)


def test_get_random_room_skips_a_private_room(monkeypatch, booted_world):
    ch = make_pc(name="Teleportee3b", room_vnum=3001, level=10)
    rejected, accepted = _open_rooms(2)
    rejected.owner = "Somebodyelse"  # room_is_private: an owned room
    try:
        assert _pick_after(monkeypatch, ch, rejected, accepted) is accepted
    finally:
        rejected.owner = ""
        _gone(ch)


@pytest.mark.parametrize(
    "flag", [merc.ROOM_PRIVATE, merc.ROOM_SOLITARY, merc.ROOM_SAFE]
)
def test_get_random_room_skips_a_flagged_room(monkeypatch, booted_world, flag):
    """An empty PRIVATE or SOLITARY room is not room_is_private (that needs
    two or one occupants), so only the flag check itself can reject it."""
    ch = make_pc(name="Teleportee3c", room_vnum=3001, level=10)
    rejected, accepted = _open_rooms(2)
    rejected.room_flags |= flag
    try:
        assert _pick_after(monkeypatch, ch, rejected, accepted) is accepted
    finally:
        rejected.room_flags &= ~flag
        _gone(ch)


def test_get_random_room_law_room_rejects_only_a_plain_pc(
    monkeypatch, limbo, booted_world
):
    """Stock: IS_NPC(ch) || IS_SET(ch->act, ACT_AGGRESSIVE) ||
    !IS_SET(room_flags, ROOM_LAW). For a PC that act bit is PLR_AUTOSAC."""
    pc = make_pc(name="Teleportee3d", room_vnum=3001, level=10)
    autosac = make_pc(name="Teleportee3e", room_vnum=3001, level=10)
    autosac.act.set_bit(merc.ACT_AGGRESSIVE)
    npc = spawn_mob(MOB_VNUM, limbo, level=10)
    law_room, accepted = _open_rooms(2)
    law_room.room_flags |= merc.ROOM_LAW
    try:
        assert _pick_after(monkeypatch, pc, law_room, accepted) is accepted
        assert _pick_after(monkeypatch, npc, law_room, accepted) is law_room
        assert _pick_after(monkeypatch, autosac, law_room, accepted) is law_room
    finally:
        law_room.room_flags &= ~merc.ROOM_LAW
        _gone(pc)
        _gone(autosac)
        _gone(npc)


# --- 4. fight.one_hit: poison level branch was inverted ------------------------


def test_one_hit_poisoned_weapon_without_a_poison_affect_does_not_crash(
    monkeypatch, booted_world
):
    """A poison-flagged weapon with no poison AFFECT_DATA on it (the
    common case right after it's made/enchanted) hit `poison.level` on
    None. Stock: no affect -> use wield->level; an affect -> use its own
    level."""
    room = _room(merc.ROOM_VNUM_LIMBO)
    ch = make_pc(name="Poisonwielder", room_vnum=merc.ROOM_VNUM_LIMBO, level=20)
    victim = make_pc(name="Poisonvictim", room_vnum=merc.ROOM_VNUM_LIMBO, level=20)
    sword = spawn_item(SWORD, ch)
    ch.equip(sword, to_loc="main_hand")
    sword.flags.poison = True
    sword.level = 32  # so af.level == 32 * 3 // 4 == 24, distinct from any default
    fight.set_fighting(ch, victim)
    fight.set_fighting(victim, ch)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)

    calls = {"n": 0}
    real_randint = fight.random.randint

    def fake_randint(a, b):
        calls["n"] += 1
        if calls["n"] == 1:
            return 19  # diceroll 19 always hits, regardless of thac0/AC
        return real_randint(a, b)

    monkeypatch.setattr(fight.random, "randint", fake_randint)

    try:
        fight.one_hit(ch, victim, merc.TYPE_UNDEFINED)

        poison_affect = next(
            (a for a in victim.affected if a.type == "poison"), None
        )
        assert poison_affect is not None, "the hit must have poisoned the victim"
        assert poison_affect.level == sword.level * 3 // 4, (
            "no poison AFFECT_DATA exists on the weapon, so stock uses "
            "wield->level (32), not a crash on poison.level"
        )
    finally:
        fight.stop_fighting(ch, True)
        _gone(ch)
        _gone(victim)


# --- 5. fight.damage: wimpy flee used randint(0, 4) instead of number_bits(2) --


def test_damage_wimpy_flee_uses_number_bits_two(monkeypatch, booted_world):
    room = _room(merc.ROOM_VNUM_LIMBO)
    ch = make_pc(name="Wimpslapper", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    victim = spawn_mob(MOB_VNUM, room, level=10)
    victim.act.set_bit(merc.ACT_WIMPY)
    victim.max_hit = 100
    victim.hit = 25  # 25 - 10 (dam below) == 15, which is < max_hit // 5 (20)
    victim.wait = 0
    monkeypatch.setattr(fight.random, "getrandbits", lambda bits: 0)

    real_randint = fight.random.randint

    def guarded(a, b):
        if (a, b) == (0, 4):
            raise AssertionError(
                "wimpy flee must roll via getrandbits(2), not randint(0, 4)"
            )
        return real_randint(a, b)

    monkeypatch.setattr(fight.random, "randint", guarded)

    flee_calls = {"n": 0}
    real_do_flee = victim.do_flee

    def spy_do_flee(arg):
        flee_calls["n"] += 1
        return real_do_flee(arg)

    monkeypatch.setattr(victim, "do_flee", spy_do_flee)

    try:
        fight.damage(ch, victim, 10, "bash", merc.DAM_BASH, False)
        # The cityguard has no imm/res/vuln flag for DAM_BASH, so stock
        # handler.c check_immune leaves the 10 alone (Task 14 fixed the
        # port's IS_VULNERABLE default); 25 - 10 == 15, below max_hit // 5
        # (20).
        assert victim.hit == 15
        assert flee_calls["n"] == 1, (
            "getrandbits(2) == 0 must trigger the wimpy flee branch"
        )
    finally:
        fight.stop_fighting(ch, True)
        _gone(ch)
        _gone(victim)


# --- 6. update.char_update: plague spread used randint(0, 4) ------------------


def test_char_update_plague_spread_uses_number_bits_four(
    monkeypatch, discord, booted_world
):
    host = make_pc(name="Plaguehost6", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    host.max_hit = host.hit = 1000
    victim = make_pc(name="Plaguetarget6", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    plague = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="plague",
        level=20,
        duration=10,
        location=merc.APPLY_STR,
        modifier=-5,
        bitvector=merc.AFF_PLAGUE,
    )
    host.affect_add(plague)
    real_characters = instance.characters
    monkeypatch.setattr(
        instance,
        "characters",
        {host.instance_id: host, victim.instance_id: victim},
    )
    monkeypatch.setattr(update, "save_number", 0)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    # char_update's generic affect-decay ("spell strength fades with time")
    # legitimately rolls number_range(0, 4) == 0 for every affect with
    # positive duration (update.c:713). Pin every (0, 4) draw to 4: the
    # plague does not decay, and the old randint(0, 4) == 0 spread roll
    # can never pass, so a regression to it fails every run instead of
    # passing by luck.
    real_randint = update.random.randint
    monkeypatch.setattr(
        update.random,
        "randint",
        lambda a, b: 4 if (a, b) == (0, 4) else real_randint(a, b),
    )
    monkeypatch.setattr(update.random, "getrandbits", lambda bits: 0)

    try:
        update.char_update()

        assert discord.drain() == []
        assert victim.is_affected(merc.AFF_PLAGUE)
    finally:
        # Restore the real instance.characters first, so extract() removes
        # the two characters from it and not just from the stand-in dict.
        monkeypatch.setattr(instance, "characters", real_characters)
        _gone(host)
        _gone(victim)


# --- 7. environment.Room.spread_plague used randint(0, 5) ----------------------


def test_spread_plague_uses_number_bits_six(monkeypatch, booted_world):
    from rom24 import environment, handler_game

    room = _room(merc.ROOM_VNUM_LIMBO)
    host = make_pc(name="Plaguecarrier7", room_vnum=merc.ROOM_VNUM_LIMBO, level=20)
    victim = make_pc(name="Plaguetarget7", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    plague = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="plague",
        level=20,
        duration=5,
        location=merc.APPLY_STR,
        modifier=-5,
        bitvector=merc.AFF_PLAGUE,
    )
    host.affect_add(plague)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    monkeypatch.setattr(environment.random, "getrandbits", lambda bits: 0)

    real_randint = environment.random.randint

    def guarded(a, b):
        if (a, b) == (0, 5):
            raise AssertionError(
                "spread_plague must roll via getrandbits(6), not randint(0, 5)"
            )
        return real_randint(a, b)

    monkeypatch.setattr(environment.random, "randint", guarded)

    try:
        room.spread_plague(host)
        assert victim.is_affected(merc.AFF_PLAGUE)
    finally:
        _gone(host)
        _gone(victim)


# --- 8. do_kick used ctx.rand(1, 99) instead of number_percent (1..100) -------


def test_do_kick_number_percent_uses_the_full_1_100_range(monkeypatch, booted_world):
    ch = make_pc(name="Kickertester", room_vnum=3001, level=10)
    victim = spawn_mob(MOB_VNUM, ch.in_room, level=10)
    victim.max_hit = victim.hit = 1000
    ch.learned["kick"] = 100
    fight.set_fighting(ch, victim)
    fight.set_fighting(victim, ch)
    # Always draw the requested upper bound. A skill of 100 beats every
    # possible roll from the old ctx.rand(1, 99) (max 99), so it always
    # "hit"; the fixed ctx.rand(1, 100) can draw 100, and skill(100) >
    # roll(100) is False, so it must miss.
    monkeypatch.setattr(game_utils.random, "randint", lambda a, b: b)

    try:
        run(ch, "kick")
        assert victim.hit == 1000, (
            "skill(100) > roll must be False once the roll can reach 100"
        )
    finally:
        fight.stop_fighting(ch, True)
        _gone(ch)
        _gone(victim)


# --- 9. special.py reservoir sampling: count++ only ran on a hit --------------


def test_spec_troll_member_counts_every_qualifying_candidate(limbo, monkeypatch):
    ch = spawn_mob(MOB_VNUM, limbo, level=50)
    # Stock reads the index group (special.c 145, vch->pIndexData->group):
    # 2102 "an ogre gang member" has GROUP_VNUM_OGRES in its index.
    ogres = [spawn_mob(2102, limbo, level=10) for _ in range(3)]

    calls = []

    def spy_number_range(a, b):
        # Draw the upper bound. Stock number_range(0, 0) is always 0, so
        # the first candidate is picked and no later one is.
        calls.append((a, b))
        return b

    monkeypatch.setattr(special.game_utils, "number_range", spy_number_range)
    attacked = []
    monkeypatch.setattr(
        special.fight, "multi_hit", lambda ch, victim, dt: attacked.append(victim)
    )

    try:
        assert special.spec_troll_member(ch) is True
        # char_to_room prepends, so the newest ogre is the first candidate.
        assert attacked == [ogres[-1]]
        # three reservoir rolls, then the 7-message pick (0..6)
        assert calls == [(0, 0), (0, 1), (0, 2), (0, 6)], (
            "count must increment for every qualifying candidate, not "
            "only the ones the roll happens to pick"
        )
    finally:
        _gone(ch)
        for ogre in ogres:
            _gone(ogre)


def test_spec_patrolman_counts_every_qualifying_candidate(limbo, monkeypatch):
    ch = spawn_mob(MOB_VNUM, limbo, level=50)
    fighters = [spawn_mob(MOB_VNUM, limbo, level=10) for _ in range(3)]
    partners = [spawn_mob(MOB_VNUM, limbo, level=10) for _ in range(3)]
    for a, b in zip(fighters, partners):
        a.fighting = b
        b.fighting = a

    calls = []

    def spy_number_range(a, b):
        # Draw the upper bound; see the troll test above.
        calls.append((a, b))
        return b

    monkeypatch.setattr(special.game_utils, "number_range", spy_number_range)
    monkeypatch.setattr(special.fight, "multi_hit", lambda ch, victim, dt: None)

    try:
        special.spec_patrolman(ch)
        # Each of the 3 fighting pairs contributes both of its members as
        # a qualifying candidate (vch.fighting is not None for each), so
        # 6 candidates total.
        assert calls == [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5)], (
            "count must increment for every qualifying candidate, not "
            "only the ones the roll happens to pick"
        )
    finally:
        for a in fighters:
            a.fighting = None
        for b in partners:
            b.fighting = None
        _gone(ch)
        for a in fighters:
            _gone(a)
        for b in partners:
            _gone(b)


# --- 10. do_pose used a "band" formula that didn't match stock at all --------


def _registered_pose_table():
    """The pose_table of the do_pose the pack loader registered. Importing
    packs.core.commands.do_pose would run that file a second time and
    re-register "pose" for the rest of the session. The api shim closes over
    the real command function, whose globals hold the table."""
    shim = interp.cmd_table["pose"].do_fun
    do_pose = inspect.getclosurevars(shim).nonlocals["func"]
    return do_pose.__globals__["pose_table"]


def test_do_pose_uses_min_level_and_pose_table_size_minus_one(
    monkeypatch, booted_world
):
    registered = interp.cmd_table["pose"]
    pose_table = _registered_pose_table()

    # level=10 is chosen to discriminate the fix from the old "band"
    # formula: fixed -> min(10, 16) == 10; old band math (LEVEL_HERO(51)
    # // len(poses)(17) == 3) -> min(10, 51) // 3 == 3. Different index.
    pc = make_pc(name="Poseur10", room_vnum=3001, level=10, guild="mage")
    # Always draw the requested upper bound (number_range(0, level)'s
    # "level" arg).
    monkeypatch.setattr(game_utils.random, "randint", lambda a, b: b)
    poses = pose_table["to_ch"]["mage"]
    try:
        out = run(pc, "pose")
        assert poses[10] in out, "level=10 must clamp to index 10, not 3"
        assert len(poses) == 17
        assert interp.cmd_table["pose"] is registered, "pose was re-registered"
    finally:
        _gone(pc)


# --- 11. update.advance_level: number_range(2, (2*INT+WIS)/5) could reverse ---


def test_advance_level_handles_minimum_stats_without_crashing(booted_world):
    ch = make_pc(name="Dimwit11", room_vnum=3001, level=1, guild="warrior")
    for stat in (merc.STAT_INT, merc.STAT_WIS, merc.STAT_CON, merc.STAT_DEX):
        ch.perm_stat[stat] = -100  # ch.stat() clamps this to the floor, 3
    base_mana = ch.max_mana
    try:
        update.advance_level(ch, True)
        # (2*3 + 3) // 5 == 1 < 2, which made random.randint(2, 1) raise;
        # number_range(2, 1) returns 2 outright. The *9//10 then max(2, ..)
        # clamp means the final gain is >= 2 either way; not crashing is
        # the point.
        assert ch.max_mana >= base_mana + 2
    finally:
        _gone(ch)


# --- 12. game_utils.dice: missing stock's size == 0 / size == 1 shortcuts ----


def _forbid_draws(monkeypatch):
    """Make any random draw fail the test, so "without drawing" is checked,
    not just the returned value."""

    def no_draw(*args):
        raise AssertionError("must not draw: %r" % (args,))

    monkeypatch.setattr(game_utils.random, "randint", no_draw)
    monkeypatch.setattr(game_utils.random, "getrandbits", no_draw)


def test_dice_size_zero_returns_zero_without_drawing(monkeypatch):
    _forbid_draws(monkeypatch)
    assert game_utils.dice(5, 0) == 0


def test_dice_size_one_returns_number_without_drawing(monkeypatch):
    _forbid_draws(monkeypatch)
    assert game_utils.dice(7, 1) == 7


def test_number_range_returns_the_low_bound_for_a_reversed_range(monkeypatch):
    _forbid_draws(monkeypatch)
    assert game_utils.number_range(5, 2) == 5


def test_number_range_returns_zero_for_zero_zero(monkeypatch):
    _forbid_draws(monkeypatch)
    assert game_utils.number_range(0, 0) == 0


# --- 13. handler_ch.show_char_to_char_1: condition percent floored -----------


def test_show_char_to_char_1_condition_percent_truncates_toward_zero(booted_world):
    ch = make_pc(name="Looker13", room_vnum=3001, level=10)
    victim = make_pc(name="Barelyalive13", room_vnum=3001, level=10)
    # 100 * -1 == -100; c_div(-100, 150) truncates to 0 ("awful condition"),
    # but -100 // 150 floors to -1 ("bleeding to death").
    victim.hit = -1
    victim.max_hit = 150
    try:
        handler_ch.show_char_to_char_1(victim, ch)
        out = "".join(ch.captured).lower()
        assert "awful condition" in out
        assert "bleeding to death" not in out
    finally:
        _gone(ch)
        _gone(victim)


# --- 14. object_creator: (size - SIZE_MEDIUM) // 2 CON adjustment floored ----


def test_create_mobile_con_adjustment_truncates_toward_zero(booted_world):
    # create_mobile sets every perm_stat[i] = min(25, 11 + level//4), adds
    # class-based bonuses (e.g. +2 CON for ACT_WARRIOR), and only then adds
    # the size-based CON adjustment -- all of which are identical between
    # the two creations below except the adjustment itself, so comparing
    # the two npcs' CON directly sidesteps needing to replicate that whole
    # pipeline by hand.
    template = instance.npc_templates[MOB_VNUM]
    orig_size = template.size
    npc_medium = npc_small = None
    try:
        template.size = merc.SIZE_MEDIUM  # 2 - SIZE_MEDIUM(2) == 0
        npc_medium = object_creator.create_mobile(template)

        template.size = merc.SIZE_SMALL  # 1 - SIZE_MEDIUM(2) == -1
        npc_small = object_creator.create_mobile(template)

        # c_div(-1, 2) == 0 (truncate toward zero), so SIZE_SMALL's CON
        # must equal SIZE_MEDIUM's; floor (-1 // 2 == -1) would make it
        # one full point lower.
        assert npc_small.perm_stat[merc.STAT_CON] == npc_medium.perm_stat[merc.STAT_CON]
    finally:
        template.size = orig_size
        if npc_medium is not None:
            _gone(npc_medium)
        if npc_small is not None:
            _gone(npc_small)


# --- 15. spell_ray_of_truth: (align + 1000) // 3 floored while align < -1000 --


def test_spell_ray_of_truth_align_truncates_toward_zero(monkeypatch, booted_world):
    # An NPC victim: a PC victim trips fight.is_safe's "join a clan if you
    # want to kill players" guard, which has nothing to do with this
    # formula and would just block the cast before it is reached.
    room = _room(merc.ROOM_VNUM_LIMBO)
    caster = make_pc(name="Truthcaster15", room_vnum=merc.ROOM_VNUM_LIMBO, level=50)
    victim = spawn_mob(MOB_VNUM, room, level=50)
    victim.alignment = -1000

    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    monkeypatch.setattr(game_utils, "dice", lambda n, s: 10000)

    calls = []

    def fake_damage(ch, vic, dam, sn, dam_type, show):
        calls.append(dam)
        return True

    monkeypatch.setattr(fight, "damage", fake_damage)

    try:
        handler_magic.obj_cast_spell("ray of truth", caster.level, caster, victim, None)
        # align = victim.alignment(-1000) - 350 == -1350 < -1000, so
        # align = -1000 + c_div(align + 1000, 3) == -1000 + c_div(-350, 3).
        # c_div truncates to -116 (align == -1116); floor gives -117
        # (align == -1117). dam = 10000 * align * align // 1000000 differs:
        # 10000 * 1116**2 // 1000000 == 12454 (fixed) vs
        # 10000 * 1117**2 // 1000000 == 12476 (buggy floor). calls[0] is
        # this spell's own damage call; calls[1] (if any) is the
        # blindness spell_fun's own, unrelated damage call at the end.
        assert calls[0] == 12454
    finally:
        _gone(caster)
        _gone(victim)


# --- 16. handler_ch.move_char: move /= 2 left ch.move a float ----------------


def test_move_char_keeps_move_points_as_int(booted_world):
    pc = make_pc(name="Walkertyped16", room_vnum=3001, level=10)
    try:
        run(pc, "south")
        assert isinstance(pc.move, int), (
            "movement_loss average must floor-divide to an int, not a "
            "Python float from `/`"
        )
    finally:
        _gone(pc)


# --- 17. object_creator old-format branch: max_hit *= 0.9 left a float -------


def test_create_mobile_old_format_max_hit_is_int(booted_world, monkeypatch):
    """Task 10 carry-in 14: a separate, pre-existing bug further down this
    same old-format branch (`for i in merc.MAX_STATS:`, where MAX_STATS is
    a plain int, not `range(merc.MAX_STATS)`) used to crash before
    create_mobile returned, so this test caught the TypeError and dug the
    half-built npc out of instance.characters by hand. That branch is
    fixed now (object_creator.py), so create_mobile runs end to end and
    returns the npc directly, same as every other create_mobile test."""
    template = instance.npc_templates[MOB_VNUM]
    monkeypatch.setattr(template, "new_format", False)
    npc = object_creator.create_mobile(template)
    try:
        assert isinstance(npc.max_hit, int), (
            "mob->max_hit *= .9 truncates toward zero on assignment in "
            "stock (an int field); plain `*= 0.9` leaves a Python float"
        )
    finally:
        _gone(npc)


# --- 20 (systematic second pass): do_berserk's hp_percent floored -----------


def test_do_berserk_hp_percent_truncates_toward_zero(monkeypatch, booted_world):
    """do_berserk has no guard keeping ch.hit non-negative (only
    ch.mana >= 50), so `100 * ch.hit // ch.max_hit` could floor instead of
    truncate toward zero, same as the comm.py/handler_ch.py/do_score.py
    sites Task 8 already fixed. Found during the required systematic
    second pass, not in task-8-round1-findings.md's numbered list.

    hit=-1, max_hit=150: 100*-1 == -100. c_div(-100, 150) truncates to 0;
    floor (-100 // 150) gives -1. chance = skill(10) + 25 -
    c_div(hp_percent, 2): fixed -> 10+25-0 == 35; buggy (floor throughout)
    -> hp_percent=-1, chance=10+25-(-1//2)=10+25-(-1)==36. Pinning the
    roll to exactly 35 makes `roll < chance` False only when chance==35
    (fixed): the berserk must fail.
    """
    ch = make_pc(name="Berserktester20", room_vnum=3001, level=50)
    ch.learned["berserk"] = 10
    ch.mana = 100
    ch.max_hit = 150
    ch.hit = -1
    ch.position = merc.POS_STANDING  # not POS_FIGHTING, so no +10 to chance
    monkeypatch.setattr(random, "randint", lambda a, b: 35)
    try:
        run(ch, "berserk")
        assert "nothing happens" in "".join(ch.captured).lower(), (
            "chance must be 35 (fixed), not 36 (buggy floor), so roll=35 "
            "must fail (35 < 35 is False)"
        )
    finally:
        _gone(ch)
