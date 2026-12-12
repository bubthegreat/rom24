"""Task 16: spell-name consistency.

After Task 1, every affect type and spell ``dt`` is a name string (not a
skill_table object or index). Several places still disagreed with that, or
with stock:

- ``spell_dispel_magic`` / ``spell_faerie_fog`` / ``fight.damage`` stripped
  the raw abbreviation ("invis", "mass_invis") instead of resolving it to the
  canonical ``const.skill_table`` name the way stock's ``skill_lookup()``
  does, so the strip never matched a real affect.
- ``fight.damage``'s "over 1200 points" guard compared a spell/skill name
  string against ``TYPE_HIT`` with ``>=``, raising ``TypeError``.
- ``handler_magic.obj_cast_spell``'s bad-sn log used ``%d`` for a name
  string, raising ``TypeError`` instead of logging.
- ``special.spec_cast_adept`` rolled ``random.randint(1, 15)``, which can
  never produce the stock ``number_bits(4)`` value 0 (the "armor" case).
- ``do_recite`` only showed the recite messages when a target argument was
  given; stock always shows them.
"""
from helpers import _room, make_pc, pin_bits, pin_range, run, spawn_item, spawn_mob
from rom24 import const, fight, handler_game, handler_magic, instance, merc, special
from rom24.flags import AffectFlag

MOB_VNUM = 3068  # a cityguard (killable, not protected)
SCROLL_DETECT_EVIL = 7819  # valley of the elves scroll: [10, 'detect evil', ...]


def _invis_affect(level=15, duration=20):
    return handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="invisibility",
        level=level,
        duration=duration,
        location=merc.APPLY_NONE,
        modifier=0,
        bitvector=AffectFlag.INVISIBLE,
    )


def _mass_invis_affect(level=15, duration=24):
    return handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="mass invis",
        level=level,
        duration=duration,
        location=merc.APPLY_NONE,
        modifier=0,
        bitvector=AffectFlag.INVISIBLE,
    )


def test_dispel_magic_removes_invisibility(booted_world, discord, monkeypatch):
    """'invis' must resolve to the canonical 'invisibility' affect type."""
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    monkeypatch.setattr(handler_magic, "saves_dispel", lambda *a, **k: False)
    caster = make_pc(name="Dispelmage", guild="mage", level=30, room_vnum=merc.ROOM_VNUM_SCHOOL)
    caster.learned["dispel magic"] = 100
    caster.mana = 200
    victim = spawn_mob(MOB_VNUM, caster.in_room, level=20)
    victim.affect_add(_invis_affect())
    assert victim.is_affected(AffectFlag.INVISIBLE)
    caster.affected_by |= AffectFlag.DETECT_INVIS  # so caster can target it
    try:
        # Isolate targeting from any other "cityguard guard" left in the
        # shared school room by other tests.
        with monkeypatch.context() as m:
            m.setattr(
                instance,
                "characters",
                {caster.instance_id: caster, victim.instance_id: victim},
            )
            run(caster, "cast 'dispel magic' guard")

        assert discord.drain() == []
        assert not victim.is_affected(AffectFlag.INVISIBLE), "dispel magic did not strip invisibility"
        assert "invisibility" not in [af.type for af in victim.affected]
    finally:
        victim.extract(True)


def test_attacking_while_invisible_strips_invisibility(booted_world, discord):
    """Stock fight.c one_hit()/damage(): an invisible attacker's first hit
    reveals them."""
    attacker = make_pc(name="Sneakhitter", level=50, room_vnum=merc.ROOM_VNUM_SCHOOL)
    attacker.hitroll = 300
    attacker.damroll = 300
    attacker.affect_add(_invis_affect())
    assert attacker.is_affected(AffectFlag.INVISIBLE)
    victim = spawn_mob(MOB_VNUM, attacker.in_room, level=1)

    fight.set_fighting(attacker, victim)
    fight.set_fighting(victim, attacker)
    try:
        for _ in range(30):
            fight.multi_hit(attacker, victim, merc.TYPE_UNDEFINED)
            if not attacker.is_affected(AffectFlag.INVISIBLE):
                break
    finally:
        fight.stop_fighting(attacker, True)
        fight.stop_fighting(victim, True)
        victim.extract(True)

    assert discord.drain() == []
    assert not attacker.is_affected(AffectFlag.INVISIBLE), "attacking never stripped invisibility"
    assert "invisibility" not in [af.type for af in attacker.affected]


def test_faerie_fog_strips_mass_invis(booted_world, discord, monkeypatch):
    """'mass_invis' (underscore) never matched the canonical 'mass invis'."""
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    caster = make_pc(name="Fogmage", guild="mage", level=30, room_vnum=merc.ROOM_VNUM_SCHOOL)
    caster.learned["faerie fog"] = 100
    caster.mana = 200
    target = make_pc(name="Fogged", room_vnum=merc.ROOM_VNUM_SCHOOL)
    target.affect_add(_mass_invis_affect())
    assert target.is_affected(AffectFlag.INVISIBLE)

    run(caster, "cast 'faerie fog'")

    assert discord.drain() == []
    assert not target.is_affected(AffectFlag.INVISIBLE), "faerie fog did not strip mass invis"
    assert "mass invis" not in [af.type for af in target.affected]
    assert "you are revealed" in "".join(target.captured).lower()


def test_damage_over_1200_with_spell_dt_does_not_raise():
    """Stock's over-1200 cheat guard only applies to weapon hits (dt is an
    int >= TYPE_HIT); a spell/skill name dt must not raise."""
    pc = make_pc(name="Fireballer", level=50)
    victim = spawn_mob(MOB_VNUM, pc.in_room, level=50)
    victim.hit = victim.max_hit = 5000

    try:
        result = fight.damage(pc, victim, 1300, "fireball", merc.DAM_FIRE, False)
    finally:
        victim.extract(True)

    assert result is not None  # did not raise


def test_obj_cast_spell_unknown_sn_is_silent_not_raises(capsys):
    """An item that names an unknown spell must not crash with %d on a name
    string. Stock loads an unknown spell as skill_lookup's -1, and
    obj_cast_spell returns silently at `sn <= 0` (magic.c 587-588)."""
    pc = make_pc(name="Badscroll", level=10)

    handler_magic.obj_cast_spell("not a real spell", 10, pc, pc, None)

    out = capsys.readouterr().out
    assert "bad sn" not in out


def test_spec_cast_adept_can_cast_armor_with_pinned_randomness(booted_world, monkeypatch):
    """random.randint(1, 15) can never roll the stock number_bits(4) value 0
    (the armor case). Pin number_range to always return the low end of its
    range, and number_bits (special.c 486 and 494) to 0: the armor case."""
    pin_range(monkeypatch, lambda a, b: a)
    pin_bits(monkeypatch, lambda width: 0)
    limbo = _room(merc.ROOM_VNUM_LIMBO)
    adept = spawn_mob(MOB_VNUM, limbo, level=30)
    newbie = make_pc(name="Armortarget", room_vnum=merc.ROOM_VNUM_LIMBO, level=5)

    try:
        # Isolate victim selection from any other low-level PC left in the
        # shared Limbo room by other tests.
        with monkeypatch.context() as m:
            m.setattr(
                instance,
                "characters",
                {adept.instance_id: adept, newbie.instance_id: newbie},
            )
            assert special.spec_cast_adept(adept) is True

        assert [af.type for af in newbie.affected] == ["armor"]
    finally:
        adept.extract(True)


def test_recite_without_target_shows_messages(booted_world, discord):
    """Stock do_recite always shows the recite messages, even with no
    target argument."""
    pc = make_pc(name="Selfreciter", guild="cleric", level=30, room_vnum=merc.ROOM_VNUM_SCHOOL)
    pc.learned["scrolls"] = 100
    spawn_item(SCROLL_DETECT_EVIL, pc)

    out = run(pc, "recite scroll")

    assert discord.drain() == []
    assert "you recite" in out.lower(), "recite showed no self message: %r" % out


def test_find_spell_prefers_learned_castable_spell(booted_world):
    """handler_magic.find_spell must prefer a learned, castable spell over
    an earlier same-prefix spell the PC has not learned (stock magic.c
    find_spell)."""
    pc = make_pc(name="Detective", guild="mage", level=10)
    pc.learned = {"detect invis": 100}

    sn = handler_magic.find_spell(pc, "detect")

    assert sn is not None
    assert sn.name == "detect invis"


def test_find_spell_falls_back_to_first_prefix_match(booted_world):
    """With nothing learnable, find_spell still returns the first matching
    spell as a fallback (stock magic.c find_spell), not None."""
    pc = make_pc(name="Detectiveless", guild="mage", level=5)
    pc.learned = {}

    sn = handler_magic.find_spell(pc, "detect")

    assert sn is not None
    assert sn.name == "detect evil"
