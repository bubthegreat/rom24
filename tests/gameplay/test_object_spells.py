"""Task 9: object spells and dragon breath.

Root causes fixed:

1. ``Items.affect_add``/``affect_remove`` (src/rom24/handler_item.py) appended a
   blank ``AFFECT_DATA`` and never copied ``paf``'s fields, and called
   ``.intersection()`` on ``item_attribute_names``/``item_restriction_names``,
   which are ``", ".join(...)`` *strings*, not sets. Any spell that gives an
   object a bitvector affect (``bless``, ``curse``, ``invisibility`` cast on
   an item) crashed with an ``AttributeError``/``TypeError``.

2. ``enchant weapon``/``enchant armor`` read ``obj.wear_loc`` and
   ``obj.pIndexData`` (neither attribute exists on the port's ``Items``) and
   called ``state_checks.SET_BIT(obj.extra_flags, ...)`` on an attribute that
   is never initialized -- all crashed with ``AttributeError``. ``bless``,
   ``curse`` and ``remove curse`` had the same ``obj.extra_flags`` problem in
   their object branches.

3. ``effects.py``'s elemental effect helpers (``fire_effect``, ``cold_effect``,
   ``acid_effect``, ``poison_effect``, ``shock_effect``) looped over a room's
   raw ``.inventory`` to "nail objects on the floor", but a room's
   ``.inventory`` holds the ids of *both* people and items. Resolving a
   person's id through ``instance.items[...]`` raised ``KeyError`` whenever
   anyone else was standing in the room -- which is exactly when a dragon's
   breath attack fires.
"""
from rom24 import const, handler_game, handler_magic, instance, merc
from helpers import _room, make_pc, pin_range, spawn_item, spawn_mob, run
from rom24.flags import ExtraFlag


def test_cast_enchant_weapon_raises_hit_and_dam(booted_world, monkeypatch, discord):
    """`cast 'enchant weapon'` adds hitroll/damroll affects on a forced-success roll."""
    pin_range(monkeypatch, lambda a, b: 50)  # win the skill roll and land a plain success
    pc = make_pc(name="Enchanter", guild="mage", level=50, room_vnum=3001)
    pc.learned["enchant weapon"] = 100
    pc.mana = 500
    sword = spawn_item(3022, pc)  # a long sword

    out = run(pc, "cast 'enchant weapon' sword")

    assert discord.drain() == []
    assert "glows" in out.lower(), "enchant weapon did not report a result: %r" % out
    assert any(af.location == merc.APPLY_HITROLL for af in sword.affected), (
        "no hitroll affect added: %r" % sword.affected
    )
    assert any(af.location == merc.APPLY_DAMROLL for af in sword.affected), (
        "no damroll affect added: %r" % sword.affected
    )
    assert sword.extra_flags & ExtraFlag.MAGIC, "enchanted weapon should be flagged magic"


def test_enchant_armor_lowers_ac(booted_world, monkeypatch, discord):
    """`enchant armor` adds a negative (AC-improving) APPLY_AC affect.

    Invoked through the spell table directly (like a mob special would),
    sidestepping the need to know a keyword for a dynamically-found armor
    template.
    """
    pin_range(monkeypatch, lambda a, b: 50)
    pc = make_pc(name="Armorer", guild="mage", level=50, room_vnum=3001)
    armor_vnum = next(
        vnum
        for vnum, tmpl in instance.item_templates.items()
        if getattr(tmpl, "item_type", None) == merc.ITEM_ARMOR
    )
    armor = spawn_item(armor_vnum, pc)

    const.skill_table["enchant armor"].spell_fun(
        "enchant armor", pc.level, pc, armor, merc.TARGET_ITEM
    )

    assert discord.drain() == []
    ac_affects = [af for af in armor.affected if af.location == merc.APPLY_AC]
    assert ac_affects, "no AC affect added: %r" % armor.affected
    assert ac_affects[0].modifier < 0, (
        "AC affect should lower (improve) AC: %r" % ac_affects[0].modifier
    )
    assert armor.extra_flags & ExtraFlag.MAGIC, "enchanted armor should be flagged magic"


def test_enchant_armor_destroyed_returns_without_falling_into_disenchant(
    booted_world, monkeypatch, discord
):
    """The "item destroyed" branch must return immediately.

    Stock (magic.c ~2284-2290) does `extract_obj(obj); return;`. The port's
    `obj.extract()` had no `return`, so execution fell through into the
    "item disenchanted" check and kept operating on the already-extracted
    object (removing its affects, sending a second "glows brightly" message)
    -- unlike `spell_enchant_weapon.py`, which already has the `return`.
    """
    pin_range(monkeypatch, lambda a, b: 1)  # land in the destroy branch
    pc = make_pc(name="Unlucky", guild="mage", level=50, room_vnum=3001)
    armor_vnum = next(
        vnum
        for vnum, tmpl in instance.item_templates.items()
        if getattr(tmpl, "item_type", None) == merc.ITEM_ARMOR
    )
    armor = spawn_item(armor_vnum, pc)
    # Give it an existing AC bonus so `fail` is pushed well above the
    # destroy/disenchant thresholds regardless of caster level.
    armor.enchanted = True
    bonus = handler_game.AFFECT_DATA()
    bonus.location = merc.APPLY_AC
    bonus.modifier = 5
    armor.affected.append(bonus)
    start = len(pc.captured)

    const.skill_table["enchant armor"].spell_fun(
        "enchant armor", pc.level, pc, armor, merc.TARGET_ITEM
    )

    assert discord.drain() == []
    out = "".join(pc.captured[start:]).lower()
    assert "evaporates" in out, "destroy message was not sent: %r" % out
    assert "glows brightly" not in out, (
        "fell through into the disenchant branch after destroying the item: %r" % out
    )


def test_cast_remove_curse_clears_nodrop_and_noremove(booted_world, monkeypatch, discord):
    """`cast 'remove curse'` clears NODROP/NOREMOVE on a cursed inventory item."""
    pin_range(monkeypatch, lambda a, b: 50)  # win the skill roll and the dispel check
    pc = make_pc(name="Uncurser", guild="cleric", level=50, room_vnum=3001)
    pc.learned["remove curse"] = 100
    pc.mana = 100
    bag = spawn_item(3032, pc)
    bag.extra_flags |= ExtraFlag.NO_DROP
    bag.extra_flags |= ExtraFlag.NO_REMOVE

    out = run(pc, "cast 'remove curse' bag")

    assert discord.drain() == []
    assert not bag.extra_flags & ExtraFlag.NO_DROP, "no_drop was not cleared: %r" % out
    assert not bag.extra_flags & ExtraFlag.NO_REMOVE, "no_remove was not cleared: %r" % out


def test_cast_bless_item_sets_bless_flag(booted_world, monkeypatch, discord):
    """`cast bless <item>` sets the BLESS flag on a carried item."""
    pin_range(monkeypatch, lambda a, b: 50)  # win the skill roll
    pc = make_pc(name="Blesser", guild="cleric", level=50, room_vnum=3001)
    pc.learned["bless"] = 100
    pc.mana = 100
    bag = spawn_item(3032, pc)

    out = run(pc, "cast bless bag")

    assert discord.drain() == []
    assert bag.extra_flags & ExtraFlag.BLESS, "bless did not set the BLESS flag: %r" % out


def test_cast_bless_evil_item_without_curse_affect_clears_evil(
    booted_world, monkeypatch, discord
):
    """`bless` on an EVIL item with no matching "curse" affect still clears EVIL.

    Stock (magic.c ~783-801) ties the "glows pale blue" / clear-EVIL outcome
    to `!saves_dispel(...)` succeeding; `paf` only gates whether
    `affect_remove_obj` runs. The port nested that outcome inside `if paf:`
    and fell into the "too powerful" message whenever no curse affect was
    found, even when the dispel attempt itself succeeded.
    """
    pin_range(monkeypatch, lambda a, b: 50)  # win the skill roll
    monkeypatch.setattr(handler_magic, "saves_dispel", lambda *a, **kw: False)  # dispel succeeds
    pc = make_pc(name="Purifier", guild="cleric", level=50, room_vnum=3001)
    pc.learned["bless"] = 100
    pc.mana = 100
    bag = spawn_item(3032, pc)
    bag.extra_flags |= ExtraFlag.EVIL  # no matching "curse" affect in bag.affected

    out = run(pc, "cast bless bag")

    assert discord.drain() == []
    assert not bag.extra_flags & ExtraFlag.EVIL, "EVIL was not cleared: %r" % out
    assert "pale blue" in out.lower(), "expected the pale-blue message: %r" % out


def test_cast_invis_item_in_inventory_makes_it_invisible(booted_world, monkeypatch, discord):
    """`cast invis <item in inventory>` makes the item invisible, no swallowed exception.

    Before the Items.affect_add fix this crashed: adding a real bitvector
    affect (ITEM_INVIS) to an object called `.intersection()` on a
    comma-joined display string.
    """
    pin_range(monkeypatch, lambda a, b: 50)  # win the skill roll
    pc = make_pc(name="Vanisher", guild="mage", level=50, room_vnum=3001)
    pc.learned["invisibility"] = 100
    pc.mana = 100
    bag = spawn_item(3032, pc)

    out = run(pc, "cast invis bag")

    assert discord.drain() == []
    assert bag.extra_flags & ExtraFlag.INVIS, "invis did not set the INVIS flag: %r" % out


def test_dragon_fire_breath_damages_player_without_crashing(booted_world, monkeypatch, discord):
    """A dragon's fire breath hits a player and may burn their gear, with no exception.

    Before the effects.py fix, fire_effect's TARGET_ROOM branch iterated the
    room's raw `.inventory` (person ids and item ids mixed together) and blew
    up with a KeyError the moment it hit a person's id while "nailing objects
    on the floor" -- i.e. every time anyone stood in the room with the dragon.
    """
    pin_range(monkeypatch, lambda a, b: a)  # deterministic, always non-zero damage
    room = _room(3001)
    dragon = spawn_mob(3068, room, level=60)
    dragon.position = merc.POS_FIGHTING
    dragon.hit = 500

    pc = make_pc(name="Breathed", level=30, room_vnum=3001)
    pc.position = merc.POS_FIGHTING
    pc.hit = pc.max_hit = 300
    pc.fighting = dragon
    gear = spawn_item(3032, pc)  # something on the player that might burn
    floor_item = spawn_item(3032, room)  # something on the floor that might burn
    before_hp = pc.hit

    const.skill_table["fire breath"].spell_fun(
        "fire breath", dragon.level, dragon, pc, merc.TARGET_CHAR
    )

    assert discord.drain() == []
    assert pc.hit < before_hp, "fire breath did not damage the player"


def test_dragon_fire_breath_burns_a_carried_item_to_destruction(
    booted_world, monkeypatch, discord
):
    """Task 10 brief item 5: the item-burn OUTCOME, not just "doesn't
    crash". effects.fire_effect's TARGET_ITEM branch extracts (destroys)
    a flammable item on a successful burn roll. The test above uses
    ``randint(a, b) -> a``, which always lands the 0..4 "skip burn" roll
    on 0 (burn_proof/no_purge/``random.randint(0,4)==0`` all `return`
    early), so an item never actually burns there. Force every
    probability gate to the OTHER side here and assert the item is gone."""
    pin_range(monkeypatch, lambda a, b: max(a, 1))
    room = _room(3001)
    dragon = spawn_mob(3068, room, level=60)
    dragon.position = merc.POS_FIGHTING
    dragon.hit = 500

    pc = make_pc(name="Burnedgear9", level=30, room_vnum=3001)
    pc.position = merc.POS_FIGHTING
    pc.hit = pc.max_hit = 300
    pc.fighting = dragon
    gear = spawn_item(3032, pc)  # a plain container: the ITEM_CONTAINER burn branch

    const.skill_table["fire breath"].spell_fun(
        "fire breath", dragon.level, dragon, pc, merc.TARGET_CHAR
    )

    assert gear.instance_id not in instance.items, "the flammable item did not burn away"
    assert gear.instance_id not in pc.inventory
    assert discord.drain() == []
