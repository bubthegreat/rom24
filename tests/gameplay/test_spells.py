"""Tier 2: spellcasting — mana cost, damage, healing, mana gate.

98 spells, previously zero behavior tests. Casting is subject to a random skill
roll, so the effect-based checks retry a few times; the mana-cost and mana-gate
checks are deterministic (they hold whether or not the roll succeeds).
"""
from helpers import make_pc, run, spawn_mob

from rom24 import const, fight, instance, merc
from rom24.flags import PlrFlag


def test_cast_deducts_mana(booted_world):
    """Casting a known spell spends mana (success or failure both cost)."""
    pc = make_pc(name="Manaburner", level=30, room_vnum=3001)
    pc.learned["armor"] = 100
    pc.mana = 100
    before = pc.mana
    run(pc, "cast armor")
    assert pc.mana < before, "cast spent no mana (%d -> %d)" % (before, pc.mana)


def test_cast_without_mana_refused(booted_world):
    """Casting with no mana is refused, not silently dropped."""
    pc = make_pc(name="Drained", level=30, room_vnum=3001)
    pc.learned["armor"] = 100
    pc.mana = 0
    out = run(pc, "cast armor")
    assert "enough mana" in out.lower(), "no-mana cast not refused: %r" % out


def test_offensive_spell_damages(booted_world):
    """An attack spell lowers the target's hit points."""
    pc = make_pc(name="Missiler", level=40, room_vnum=3005)
    room = pc.in_room
    victim = spawn_mob(3068, room)
    # Combat tests share room 3005; give this victim a unique keyword so the
    # cast resolves to it and not a leftover cityguard from another test.
    victim.name = "spelltarget"
    victim.hit = victim.max_hit = 300
    pc.learned["magic missile"] = 100
    for _ in range(6):
        pc.mana = 100
        run(pc, "cast 'magic missile' spelltarget")
        if victim.hit < 300:
            break
    assert victim.hit < 300, "magic missile never damaged the target"


def test_summon_message_has_no_trailing_space(booted_world):
    """Task 10 carry-in 10: stock magic.c spell_summon sends
    "$n has summoned you!" (no trailing space) to the victim; the port had
    a trailing space before the newline."""
    pc = make_pc(name="Summonercaster", level=40, room_vnum=3001)
    victim = make_pc(name="Summonedtarget", level=10, room_vnum=3005)
    # Stock clear_char defaults PLR_NOSUMMON on; the victim must opt in to
    # being summoned, same as a player who has toggled it off.
    victim.act &= ~PlrFlag.NOSUMMON
    pc.learned["summon"] = 100
    heard = ""
    for _ in range(8):
        pc.mana = 100
        start = len(victim.captured)
        run(pc, "cast 'summon' summonedtarget")
        heard = "".join(victim.captured[start:])
        if "summoned you" in heard:
            break
        # A failed cast roll leaves the victim where it was; put it back
        # in its own room so the next attempt can summon it again.
        if victim.in_room.vnum != 3005:
            from helpers import _room
            victim.in_room.get(victim)
            _room(3005).put(victim)
    assert "summoned you" in heard, "summon never reached the victim: %r" % heard
    assert "summoned you!\n" in heard, "trailing space before the newline: %r" % heard
    assert "summoned you! \n" not in heard


# --- Task 10 brief item 4: the five untested ".get-skip" loop sites --------
#
# holy word, chain lightning, fire/frost/gas breath all loop over a room's
# people and look each one up with `instance.characters.get(vch_id)`,
# skipping (`continue`) a stale id instead of crashing when it is already
# gone -- stock has no equivalent, since a live CHAR_DATA list can never
# hold a dangling pointer. These tests force exactly that: an id still
# present in the loop's already-fetched people list/snapshot, but removed
# from ``instance.characters`` by an earlier iteration's own
# ``fight.damage`` call, during the SAME loop pass.


def _gone(ch):
    if ch.instance_id in instance.characters:
        ch.extract(True)


def test_holy_word_survives_a_mid_loop_extraction(booted_world, discord, monkeypatch):
    room_vnum = merc.ROOM_VNUM_LIMBO
    ch = make_pc(name="Holycaster4", level=50, room_vnum=room_vnum)
    ch.alignment = 1000  # good: buffs itself, no fight.damage call
    victim1 = make_pc(name="Holyevilone", level=20, room_vnum=room_vnum)
    victim1.alignment = -1000  # evil: opposite alignment, gets struck down
    victim2 = make_pc(name="Holyeviltwo", level=20, room_vnum=room_vnum)
    victim2.alignment = -1000
    monkeypatch.setattr(fight, "is_safe_spell", lambda a, b, *r: False)

    def damage_stub(ch_, victim_, dam, dt, dam_type, show):
        if victim2.instance_id in instance.characters:
            victim2.extract(True)

    monkeypatch.setattr(fight, "damage", damage_stub)
    try:
        const.skill_table["holy word"].spell_fun(
            "holy word", ch.level, ch, None, merc.TARGET_NONE
        )

        assert victim2.instance_id not in instance.characters
        assert discord.drain() == []
    finally:
        _gone(ch)
        _gone(victim1)
        _gone(victim2)


def test_gas_breath_survives_a_mid_loop_extraction(booted_world, discord, monkeypatch):
    room_vnum = merc.ROOM_VNUM_LIMBO
    ch = make_pc(name="Gasbreather4", level=50, room_vnum=room_vnum)
    target1 = make_pc(name="Gastargetone", level=20, room_vnum=room_vnum)
    target2 = make_pc(name="Gastargettwo", level=20, room_vnum=room_vnum)
    monkeypatch.setattr(
        fight, "is_safe_spell", lambda a, b, *r: b is a  # safe only against self
    )

    def damage_stub(ch_, victim_, dam, dt, dam_type, show):
        if target2.instance_id in instance.characters:
            target2.extract(True)

    monkeypatch.setattr(fight, "damage", damage_stub)
    try:
        const.skill_table["gas breath"].spell_fun(
            "gas breath", ch.level, ch, None, merc.TARGET_NONE
        )

        assert target2.instance_id not in instance.characters
        assert discord.drain() == []
    finally:
        _gone(ch)
        _gone(target1)
        _gone(target2)


def test_fire_breath_survives_a_mid_loop_extraction(booted_world, discord, monkeypatch):
    room_vnum = merc.ROOM_VNUM_LIMBO
    ch = make_pc(name="Firebreather4", level=50, room_vnum=room_vnum)
    victim = make_pc(name="Firevictim4", level=20, room_vnum=room_vnum)
    bystander = make_pc(name="Firebystander4", level=20, room_vnum=room_vnum)
    monkeypatch.setattr(
        fight, "is_safe_spell", lambda a, b, *r: b is a  # safe only against self
    )

    def damage_stub(ch_, victim_, dam, dt, dam_type, show):
        if bystander.instance_id in instance.characters:
            bystander.extract(True)

    monkeypatch.setattr(fight, "damage", damage_stub)
    try:
        const.skill_table["fire breath"].spell_fun(
            "fire breath", ch.level, ch, victim, merc.TARGET_CHAR
        )

        assert bystander.instance_id not in instance.characters
        assert discord.drain() == []
    finally:
        _gone(ch)
        _gone(victim)
        _gone(bystander)


def test_frost_breath_survives_a_mid_loop_extraction(booted_world, discord, monkeypatch):
    room_vnum = merc.ROOM_VNUM_LIMBO
    ch = make_pc(name="Frostbreather4", level=50, room_vnum=room_vnum)
    victim = make_pc(name="Frostvictim4", level=20, room_vnum=room_vnum)
    bystander = make_pc(name="Frostbystander4", level=20, room_vnum=room_vnum)
    monkeypatch.setattr(
        fight, "is_safe_spell", lambda a, b, *r: b is a  # safe only against self
    )

    def damage_stub(ch_, victim_, dam, dt, dam_type, show):
        if bystander.instance_id in instance.characters:
            bystander.extract(True)

    monkeypatch.setattr(fight, "damage", damage_stub)
    try:
        const.skill_table["frost breath"].spell_fun(
            "frost breath", ch.level, ch, victim, merc.TARGET_CHAR
        )

        assert bystander.instance_id not in instance.characters
        assert discord.drain() == []
    finally:
        _gone(ch)
        _gone(victim)
        _gone(bystander)


def test_chain_lightning_survives_a_mid_loop_extraction(
    booted_world, discord, monkeypatch
):
    """Chain lightning's pre-loop initial strike happens before the
    while-loop's `for ... in ch.in_room.people:` snapshot is even taken,
    so extracting a bystander on THAT call would remove it from the room
    before the snapshot -- never exercising the ".get-skip" line. The
    extraction must instead happen on the loop's own first real hit
    (the second ``fight.damage`` call overall), for a THIRD character
    processed right after it in the same snapshot."""
    room_vnum = merc.ROOM_VNUM_LIMBO
    ch = make_pc(name="Chaincaster4", level=50, room_vnum=room_vnum)
    victim = make_pc(name="Chainvictim4", level=20, room_vnum=room_vnum)
    target_a = make_pc(name="Chaintargeta4", level=20, room_vnum=room_vnum)
    target_b = make_pc(name="Chaintargetb4", level=20, room_vnum=room_vnum)
    monkeypatch.setattr(
        fight, "is_safe_spell", lambda a, b, *r: b is a  # safe only against self
    )

    calls = {"n": 0}

    def damage_stub(ch_, victim_, dam, dt, dam_type, show):
        calls["n"] += 1
        if calls["n"] == 2 and target_b.instance_id in instance.characters:
            target_b.extract(True)

    monkeypatch.setattr(fight, "damage", damage_stub)
    try:
        const.skill_table["chain lightning"].spell_fun(
            "chain lightning", 30, ch, victim, merc.TARGET_CHAR
        )

        assert target_b.instance_id not in instance.characters
        assert discord.drain() == []
    finally:
        _gone(ch)
        _gone(victim)
        _gone(target_a)
        if target_b.instance_id in instance.characters:
            _gone(target_b)


def test_heal_restores_hp(booted_world):
    """The heal spell raises the caster's hit points."""
    pc = make_pc(name="Mender", level=40, room_vnum=3001)
    pc.learned["heal"] = 100
    pc.max_hit = 200
    for _ in range(6):
        pc.hit = 1
        pc.mana = 100
        run(pc, "cast heal")
        if pc.hit > 1:
            break
    assert pc.hit > 1, "heal never restored any hit points"
