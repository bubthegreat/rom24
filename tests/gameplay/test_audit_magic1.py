"""Wave 3, Task 7: function-by-function audit of stock magic.c (the core and
spells acid blast through locate object) and magic2.c.

Each test pins one divergence the audit found, against the stock C under
.superpowers/ref/rom24b6/src/magic.c and magic2.c. The audit table is
docs/superpowers/audits/2026-10-09-magic-audit.md (Part 1).

RNG is pinned by monkeypatching handler_magic.saves_spell / saves_dispel
or game_utils.number_range and number_percent (the stock functions of the
same names).
"""

import pytest
from helpers import _room, make_pc, run, spawn_item, spawn_mob

from rom24 import (
    const,
    fight,
    game_utils,
    handler_game,
    handler_magic,
    instance,
    merc,
)
from rom24.flags import AffectFlag, ContainerFlag, ExtraFlag, ImmFlag, OffFlag, WeaponFlag, WearFlag

CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
VEST = merc.OBJ_VNUM_SCHOOL_VEST
ROOM = 3008  # The Defunct Reception: empty, lit, indoors, not safe
FAR_ROOM = 3005  # The Temple Square


def _gone(*things):
    for thing in things:
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            if thing.instance_id in instance.items:
                thing.extract()
            continue
        if thing.instance_id in instance.characters:
            thing.fighting = None
            thing.extract(True)


def _fight(a, b):
    a.fighting = b
    b.fighting = a
    a.position = b.position = merc.POS_FIGHTING


def _caster(name, level=30, guild="mage", room_vnum=ROOM, spells=()):
    pc = make_pc(name=name, guild=guild, level=level, room_vnum=room_vnum)
    pc.mana = pc.max_mana = 5000
    pc.hit = pc.max_hit = 500
    for spell in spells:
        pc.learned[spell] = 100
    return pc


def _cast(spell, level, ch, vo, target=merc.TARGET_CHAR):
    """Call a spell function the way do_cast does."""
    const.skill_table[spell].spell_fun(spell, level, ch, vo, target)


def _never_saves(monkeypatch):
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)


def _plain_mob(room, level=10):
    mob = spawn_mob(CITYGUARD, room, level=level)
    mob.off_flags = OffFlag(0)
    mob.hit = mob.max_hit = 1000
    return mob


# --- say_spell ---------------------------------------------------------------


@pytest.mark.parametrize(
    "spell, words",
    [
        # f->y, i->u, "re"->candus, b->b, a->a, l->r, l->r
        ("fireball", "yucandusbarr"),
        # a, c->q, i->u, d->e, " ", b, l->r, a, s->g, t->h
        ("acid blast", "aque bragh"),
        # "cu"->judi, "re"->candus, " ", "light"->dies
        ("cure light", "judicandus dies"),
    ],
)
def test_say_spell_scans_syllables_left_to_right(discord, booted_world, spell, words):
    """magic.c say_spell (131-208): walk the name left to right; at each
    point take the FIRST syl_table entry that prefixes the rest, append its
    `new`, and skip its `old`. The port ran str.replace for every entry over
    the whole name, so later entries rewrote earlier output."""
    caster = _caster("Sayer", guild="mage")
    listener = make_pc(name="Hearer", guild="warrior", room_vnum=ROOM)
    try:
        listener.captured.clear()
        handler_magic.say_spell(caster, const.skill_table[spell])
        assert "Sayer utters the words, '%s'.\n" % words in "".join(listener.captured)
        assert discord.drain() == []
    finally:
        _gone(caster, listener)


# --- find_spell ----------------------------------------------------------------


def test_find_spell_skips_a_spell_learned_at_zero(discord, booted_world):
    """magic.c find_spell (72-95): a match counts only when
    `ch->pcdata->learned[sn] > 0`. A spell set to 0 (sset) is skipped, so
    "fire" goes on to fireproof. The port took any key in ch.learned."""
    pc = _caster("Finder")
    pc.learned = {"fireball": 0, "fireproof": 100}
    try:
        assert handler_magic.find_spell(pc, "fire").name == "fireproof"
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- do_cast -------------------------------------------------------------------


def test_do_cast_char_self_accepts_own_name_in_any_case(discord, booted_world):
    """magic.c do_cast TAR_CHAR_SELF (428-437): `!is_name(target_name,
    ch->name)` refuses. is_name is a case-insensitive word-prefix match, so
    `cast 'detect evil' Selfer` works on Selfer. The port tested a
    case-sensitive substring of the lowercased name and refused it."""
    pc = _caster("Selfer", spells=["detect evil"])
    try:
        out = run(pc, "cast 'detect evil' Selfer")
        assert "Your eyes tingle." in out, out
        assert pc.is_affected(AffectFlag.DETECT_EVIL)
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_do_cast_char_self_refusal_text(discord, booted_world):
    """magic.c do_cast TAR_CHAR_SELF (431): "You cannot cast this spell on
    another." The port said "can't"."""
    pc = _caster("Selfrefuser", spells=["detect evil"])
    try:
        out = run(pc, "cast 'detect evil' bob")
        assert out == "You cannot cast this spell on another.\n", out
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_do_cast_obj_char_off_no_arg_uses_fighting_victim(monkeypatch, discord, booted_world):
    """magic.c do_cast TAR_OBJ_CHAR_OFF (456-502): with no argument, victim
    is ch->fighting and target TARGET_CHAR, then the shared sanity block
    sets `vo = victim`. The port set the target but left vo None, so
    `cast curse` in a fight handed the spell a None victim."""
    _never_saves(monkeypatch)
    pc = _caster("Curser", spells=["curse"])
    mob = _plain_mob(_room(ROOM))
    try:
        _fight(pc, mob)
        run(pc, "cast curse")
        assert mob.is_affected(AffectFlag.CURSE)
        assert discord.drain() == []
    finally:
        _gone(mob, pc)


# --- obj_cast_spell ------------------------------------------------------------


def test_obj_cast_spell_clears_target_name(monkeypatch, discord, booted_world):
    """magic.c obj_cast_spell (691): `target_name = "";` sets the GLOBAL
    before the spell runs, so a scroll or wand never sees the last cast's
    argument. The port assigned a local variable instead."""
    seen = []
    entry = const.skill_table["farsight"]
    monkeypatch.setitem(
        const.skill_table,
        "farsight",
        entry.model_copy(update={"spell_fun": lambda *a: seen.append(handler_magic.target_name)}),
    )
    pc = _caster("Reciter")
    try:
        handler_magic.target_name = "stale argument"
        handler_magic.obj_cast_spell("farsight", 20, pc, None, None)
        assert seen == [""]
        assert discord.drain() == []
    finally:
        handler_magic.target_name = ""
        _gone(pc)


# --- spells: crashes and wrong targets ---------------------------------------


def test_continual_light_no_argument_makes_a_ball_of_light(discord, booted_world):
    """magic.c spell_continual_light (1431-1461, 1456): with no target_name it
    creates OBJ_VNUM_LIGHT_BALL in the room. The port called a missing
    object_creator.create_object."""
    pc = _caster("Lighter", spells=["continual light"])
    room = _room(ROOM)
    try:
        before = set(room.items)
        out = run(pc, "cast 'continual light'")
        new = [instance.items[i] for i in room.items if i not in before]
        assert [i.vnum for i in new] == [merc.OBJ_VNUM_LIGHT_BALL]
        assert "You twiddle your thumbs and" in out, out
        assert discord.drain() == []
    finally:
        for i in list(room.items):
            if i not in before and i in instance.items:
                instance.items[i].extract()
        _gone(pc)


def test_continual_light_on_a_carried_item_makes_it_glow(discord, booted_world):
    """magic.c spell_continual_light (1435-1453): a target_name glows the
    carried object found by get_obj_carry. The port read the TAR_IGNORE vo
    (always None) instead of target_name, so it never glowed anything."""
    pc = _caster("Glower", spells=["continual light"])
    sword = spawn_item(SWORD, pc)
    sword.extra_flags &= ~ExtraFlag.GLOW
    try:
        out = run(pc, "cast 'continual light' sword")
        assert sword.extra_flags & ExtraFlag.GLOW
        assert "glows with a white light." in out, out
        assert discord.drain() == []
    finally:
        _gone(sword, pc)


@pytest.mark.parametrize("word, sign", [("better", 1), ("WORSE", -1)])
def test_control_weather_reads_target_name(monkeypatch, discord, booted_world, word, sign):
    """magic.c spell_control_weather (1465-1476, 1467): `!str_cmp(target_name,
    "better")` (case-insensitive) moves weather_info.change. The port called
    .lower() on the TAR_IGNORE vo, which is None, and crashed."""
    monkeypatch.setattr(handler_game.weather_info, "change", 0)
    pc = _caster("Weatherer", spells=["control weather"])
    try:
        out = run(pc, "cast 'control weather' %s" % word)
        assert sign * handler_game.weather_info.change > 0
        assert out.endswith("Ok.\n"), out
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_create_water_fills_a_container_already_holding_water(discord, booted_world, monkeypatch):
    """magic.c spell_create_water (1517-1555, 1528): it refuses only when
    `value[2] != LIQ_WATER && value[1] != 0`. The port stores the liquid by
    name ("water"), but compared value[2] with 0, so a part-full water
    container read as "some other liquid". It also appended " water" to the
    name only when the name already held "water" (stock: `!is_name`)."""
    # No rain: stock gives level * 2 then (1533-1536), level * 4 in rain.
    monkeypatch.setattr(handler_game.weather_info, "sky", merc.SKY_CLOUDLESS)
    pc = _caster("Waterer", level=20, spells=["create water"])
    flask = spawn_item(VEST, pc)
    flask.item_type = merc.ITEM_DRINK_CON
    flask.name = "flask"
    flask.value = [100, 5, "water", 0, 0]
    try:
        out = run(pc, "cast 'create water' flask")
        assert "It contains some other liquid." not in out, out
        assert flask.value[1] == 5 + 40  # level 20 * 2 (no rain)
        assert flask.value[2] == "water"
        assert flask.name == "flask water"
        assert discord.drain() == []
    finally:
        _gone(flask, pc)


def test_create_water_keeps_a_name_that_has_water(discord, booted_world):
    """magic.c spell_create_water (1543-1550): `if (!is_name("water",
    obj->name))` appends " water". A name that already has the word keeps
    it. The port appended in exactly that case."""
    pc = _caster("Waterer2", level=20, spells=["create water"])
    flask = spawn_item(VEST, pc)
    flask.item_type = merc.ITEM_DRINK_CON
    flask.name = "flask water"
    flask.value = [100, 0, "milk", 0, 0]
    try:
        run(pc, "cast 'create water' flask")
        assert flask.name == "flask water"
        assert flask.value[2] == "water"
        assert discord.drain() == []
    finally:
        _gone(flask, pc)


def test_floating_disc_wears_with_the_wear_message(discord, booted_world):
    """magic.c spell_floating_disc (2774-2795, 2793): wear_obj(ch, disc, TRUE)
    prints "You release $p and it floats next to you." The port equipped
    it with verbose_all off, so the wear lines never printed."""
    pc = _caster("Discer", spells=["floating disc"])
    try:
        out = run(pc, "cast 'floating disc'")
        assert "You create a floating disc.\n" in out, out
        assert "and it floats next to you.\n" in out, out
        assert pc.slots.float is not None
        assert discord.drain() == []
    finally:
        _gone(pc)


def _pin_percent(monkeypatch, value):
    """Pin stock number_percent()."""
    monkeypatch.setattr(game_utils, "number_percent", lambda: value)


def _obj_affect(location, modifier):
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_OBJECT
    af.type = "bless"
    af.level = 10
    af.duration = 5
    af.location = location
    af.modifier = modifier
    af.bitvector = 0
    return af


def test_enchant_armor_counts_object_affects_when_not_enchanted(monkeypatch, discord, booted_world):
    """magic.c spell_enchant_armor (2244-2268): an unenchanted item counts
    its index affects AND then always its own obj->affected. The port
    counted only the index affects, so a non-AC object affect (+20 fail)
    was ignored. Level 20, one hit-roll affect: stock fail 25, roll 10 ->
    "Nothing seemed to happen." The port's fail of 5 enchanted it."""
    pc = _caster("Armorer", spells=["enchant armor"])
    vest = spawn_item(VEST, pc)
    vest.enchanted = False
    vest.extra_flags &= ~ExtraFlag.BLESS
    vest.extra_flags &= ~ExtraFlag.GLOW
    monkeypatch.setattr(instance.item_templates[VEST], "affected", [])
    vest.affected[:] = [_obj_affect(merc.APPLY_HITROLL, 1)]
    _pin_percent(monkeypatch, 10)
    try:
        pc.captured.clear()
        _cast("enchant armor", 20, pc, vest, merc.TARGET_ITEM)
        assert "".join(pc.captured) == "Nothing seemed to happen.\n"
        assert discord.drain() == []
    finally:
        _gone(vest, pc)


def test_enchant_weapon_counts_object_affects_when_not_enchanted(monkeypatch, discord, booted_world):
    """magic.c spell_enchant_weapon (2423-2460): the same two loops as
    enchant armor. Level 20, one AC object affect (+25): stock fail 20, roll
    10 -> "Nothing seemed to happen." The port's fail of 5 enchanted it."""
    pc = _caster("Weaponer", spells=["enchant weapon"])
    sword = spawn_item(SWORD, pc)
    sword.enchanted = False
    sword.extra_flags &= ~ExtraFlag.BLESS
    sword.extra_flags &= ~ExtraFlag.GLOW
    monkeypatch.setattr(instance.item_templates[SWORD], "affected", [])
    sword.affected[:] = [_obj_affect(merc.APPLY_AC, -1)]
    _pin_percent(monkeypatch, 10)
    try:
        pc.captured.clear()
        _cast("enchant weapon", 20, pc, sword, merc.TARGET_ITEM)
        assert "".join(pc.captured) == "Nothing seemed to happen.\n"
        assert discord.drain() == []
    finally:
        _gone(sword, pc)


def test_locate_object_walks_object_list_newest_first(monkeypatch, discord, booted_world):
    """magic.c spell_locate_object (3599-3635, 3628): walks object_list, which is
    newest first (create_object prepends), and capitalises each line
    (`buf[0] = UPPER(buf[0])`). The port walked oldest first and printed
    "one is ..."."""
    _pin_percent(monkeypatch, 1)
    pc = _caster("Locator", spells=["locate object"])
    old = spawn_item(SWORD, _room(ROOM))
    new = spawn_item(SWORD, _room(FAR_ROOM))
    old.name = new.name = "zzlocatething"
    try:
        out = run(pc, "cast 'locate object' zzlocatething")
        assert out.splitlines() == [
            "One is in %s" % _room(FAR_ROOM).name,
            "One is in %s" % _room(ROOM).name,
        ], out
        assert discord.drain() == []
    finally:
        _gone(old, new, pc)


def test_locate_object_immortal_sees_the_room_vnum(monkeypatch, discord, booted_world):
    """magic.c spell_locate_object (3618-3620): an immortal sees
    "one is in %s [Room %d]" with in_room->vnum. The port printed the room's
    instance id. ("[[" / "]]" are the port's colour escapes for "[" / "]".)"""
    _pin_percent(monkeypatch, 1)
    pc = _caster("Immlocator", level=60, spells=["locate object"])
    thing = spawn_item(SWORD, _room(ROOM))
    thing.name = "zzimmlocatething"
    try:
        out = run(pc, "cast 'locate object' zzimmlocatething")
        assert out == "One is in %s [[Room %d]]\n" % (_room(ROOM).name, ROOM), out
        assert discord.drain() == []
    finally:
        _gone(thing, pc)


# --- magic2.c ------------------------------------------------------------------


def test_nexus_with_no_such_target_fails(discord, booted_world):
    """magic2.c spell_nexus (113-130): get_char_world returning NULL is the
    first failure test, "You failed." The port read victim.in_room before
    that test and crashed."""
    pc = _caster("Nexuser", level=45, spells=["nexus"])
    try:
        out = run(pc, "cast nexus nosuchthing")
        assert out == "You failed.\n", out
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize("spell", ["portal", "nexus"])
def test_portal_spells_extract_the_warp_stone_silently(monkeypatch, discord, booted_world, spell):
    """magic2.c spell_portal (89-93) and spell_nexus (142-146): the held
    warp stone goes through extract_obj, which unequips it with no message.
    The port called ch.unequip first, which printed "You stop using ...".
    The flare line is "It flares brightly and vanishes!" with no trailing
    space."""
    _never_saves(monkeypatch)
    pc = _caster("Stoner" + spell.capitalize(), level=45, spells=[spell])
    mob = _plain_mob(_room(FAR_ROOM), level=5)
    mob.name = "zzportaltarget"
    stone = spawn_item(VEST, pc)
    stone.item_type = merc.ITEM_WARP_STONE
    pc.raw_equip(stone, "held")
    try:
        out = run(pc, "cast %s zzportaltarget" % spell)
        assert "You stop using" not in out, out
        assert "It flares brightly and vanishes!\n" in out, out
        assert stone.instance_id not in instance.items
        assert pc.slots.held is None
        assert discord.drain() == []
    finally:
        for item_id in list(_room(ROOM).items) + list(_room(FAR_ROOM).items):
            item = instance.items.get(item_id)
            if item is not None and item.vnum == merc.OBJ_VNUM_PORTAL:
                item.extract()
        _gone(mob, pc)


# --- dispel magic: discarded REMOVE_BIT ------------------------------------------


def test_dispel_magic_strips_a_permanent_sanctuary_bit(monkeypatch, discord, booted_world):
    """magic.c spell_dispel_magic (2144-2152, 2148): a sanctuary bit with no
    sanctuary affect (a mob's permanent one) is cleared with
    REMOVE_BIT(victim->affected_by, AFF_SANCTUARY), in place. The port called
    state_checks.REMOVE_BIT, which returns a new value, and threw it away,
    so the bit stayed set while the aura "vanished"."""
    _never_saves(monkeypatch)
    monkeypatch.setattr(handler_magic, "saves_dispel", lambda *a, **k: False)
    pc = _caster("Dispeller")
    mob = _plain_mob(_room(ROOM))
    mob.affected_by |= AffectFlag.SANCTUARY
    try:
        _cast("dispel magic", 30, pc, mob)
        assert not mob.is_affected(AffectFlag.SANCTUARY)
        assert discord.drain() == []
    finally:
        _gone(mob, pc)


def test_dispel_magic_permanent_sanctuary_runs_before_shield(monkeypatch, discord, booted_world):
    """magic.c spell_dispel_magic (2137-2160): the permanent-sanctuary block
    (2144-2152) sits right after the sanctuary check_dispel (2137) and before
    shield (2154). So the aura line comes before the shield line, and its
    saves_dispel roll comes before the shield's. The port ran the block after
    the whole check_dispel list."""
    _never_saves(monkeypatch)
    monkeypatch.setattr(handler_magic, "saves_dispel", lambda *a, **k: False)
    pc = _caster("Orderdispeller")
    watcher = make_pc(name="Orderwatcher", room_vnum=ROOM)
    mob = _plain_mob(_room(ROOM))
    mob.affected_by |= AffectFlag.SANCTUARY
    shield = _affect(merc.TO_AFFECTS, merc.APPLY_AC, -20, duration=10)
    shield.type = "shield"
    mob.affect_add(shield)
    try:
        watcher.captured.clear()
        _cast("dispel magic", 30, pc, mob)
        assert watcher.captured == [
            "The white aura around the cityguard's body vanishes.\n",
            "The shield protecting the cityguard vanishes.\n",
        ]
        assert discord.drain() == []
    finally:
        _gone(mob, watcher, pc)


# --- list walks --------------------------------------------------------------------


def _record_damage(monkeypatch, real=False):
    hits = []
    orig = fight.damage

    def spy(ch, victim, dam, dt, dam_type, show):
        hits.append(victim)
        if real:
            return orig(ch, victim, dam, dt, dam_type, show)
        return False

    monkeypatch.setattr(fight, "damage", spy)
    return hits


def _outdoor_rain(monkeypatch, room):
    from rom24 import state_checks

    monkeypatch.setattr(handler_game.weather_info, "sky", merc.SKY_RAINING)
    monkeypatch.setattr(state_checks, "IS_OUTSIDE", lambda ch: True)


def test_earthquake_walks_char_list_newest_first(monkeypatch, discord, booted_world):
    """magic.c spell_earthquake (2196-2213): `for (vch = char_list; ...)`.
    Stock char_list is newest first, so the newer of two mobs is hit first.
    The port walked instance.characters oldest first."""
    hits = _record_damage(monkeypatch)
    room = _room(ROOM)
    pc = _caster("Quaker")
    older = _plain_mob(room)
    newer = _plain_mob(room)
    try:
        _cast("earthquake", 30, pc, None, merc.TARGET_NONE)
        assert [v for v in hits if v in (older, newer)] == [newer, older]
        assert discord.drain() == []
    finally:
        _gone(older, newer, pc)


def test_call_lightning_walks_char_list_newest_first(monkeypatch, discord, booted_world):
    """magic.c spell_call_lightning (926-944): `for (vch = char_list; ...)`,
    newest first. The port walked instance.characters oldest first."""
    hits = _record_damage(monkeypatch)
    room = _room(ROOM)
    _outdoor_rain(monkeypatch, room)
    pc = _caster("Caller")
    older = _plain_mob(room)
    newer = _plain_mob(room)
    try:
        _cast("call lightning", 30, pc, None, merc.TARGET_NONE)
        assert [v for v in hits if v in (older, newer)] == [newer, older]
        assert discord.drain() == []
    finally:
        _gone(older, newer, pc)


def test_call_lightning_survives_killing_a_mob(monkeypatch, discord, booted_world):
    """magic.c spell_call_lightning (926-928): stock saves vch_next before
    damage(), so a kill does not break the walk. The port iterated the live
    instance.characters dict, and a kill (extract) changed its size mid-walk
    (RuntimeError)."""
    _never_saves(monkeypatch)
    hits = _record_damage(monkeypatch, real=True)
    room = _room(ROOM)
    _outdoor_rain(monkeypatch, room)
    pc = _caster("Killcaller", level=40)
    older = _plain_mob(room, level=1)
    newer = _plain_mob(room, level=1)
    older.hit = newer.hit = 1
    try:
        _cast("call lightning", 40, pc, None, merc.TARGET_NONE)
        assert newer in hits and older in hits
        assert older.instance_id not in instance.characters
        assert newer.instance_id not in instance.characters
        assert discord.drain() == []
    finally:
        _gone(older, newer, pc)


# --- identify ------------------------------------------------------------------


def _ident_item(pc, vnum, item_type, name, value, weight=20, cost=100, level=5):
    item = spawn_item(vnum, pc)
    item.item_type = item_type
    item.name = name
    item.value = list(value)
    item.weight = weight
    item.cost = cost
    item.level = level
    item.extra_flags = ExtraFlag(0)
    item.wear_flags = WearFlag.TAKE
    item.enchanted = True  # no index affects unless a case asks
    item.affected[:] = []
    return item


def _affect(where, location, modifier, duration=-1, bitvector=0):
    af = handler_game.AFFECT_DATA()
    af.where = where
    af.type = "bless"
    af.level = 10
    af.duration = duration
    af.location = location
    af.modifier = modifier
    af.bitvector = bitvector
    return af


def test_identify_scroll(discord, booted_world):
    """magic.c spell_identify (3234-3283): the header is "Object '%s' is
    type %s, extra flags %s." then "Weight is %d, value is %d, level is %d.",
    and a scroll lists " '<spell>'" for each set slot. The port printed a
    different header, and `0 <= value < MAX_SKILL` on a spell NAME raised
    TypeError for every scroll, potion and pill."""
    pc = _caster("Identifier")
    scroll = _ident_item(pc, VEST, merc.ITEM_SCROLL, "scroll test", [15, "cancellation", "", "", ""])
    scroll.extra_flags = ExtraFlag.MAGIC | ExtraFlag.GLOW
    try:
        pc.captured.clear()
        _cast("identify", 30, pc, scroll, merc.TARGET_ITEM)
        assert "".join(pc.captured) == (
            "Object 'scroll test' is type scroll, extra flags glow magic.\n"
            "Weight is 2, value is 100, level is 5.\n"
            "Level 15 spells of: 'cancellation'.\n"
        )
        assert discord.drain() == []
    finally:
        _gone(scroll, pc)


def test_identify_weapon_and_affects(monkeypatch, discord, booted_world):
    """magic.c spell_identify (3320-3449): "Weapon type is spear/staff." for
    WEAPON_SPEAR (the port's "staff"), "Weapons flags: %s" from
    weapon_bit_name, then the index affects (when not enchanted) as "Affects
    %s by %d.", then the object's own affects with ", %d hours." and their
    TO_WEAPON / TO_AFFECTS / TO_IMMUNE bit lines (3429-3431). The port
    printed "spear//staff" with no period or newline, listed the object's
    affects first, never printed durations, and *_bit_name (affect, weapon,
    imm) returned a leading space (stock handler.c returns buf+1)."""
    pc = _caster("Weaponidentifier")
    staff = _ident_item(
        pc, SWORD, merc.ITEM_WEAPON, "staff test", ["staff", 2, 5, "slash", 0], weight=50, cost=10, level=1
    )
    staff.new_format = True
    staff.weapon_flags = WeaponFlag.FLAMING | WeaponFlag.TWO_HANDED
    staff.enchanted = False
    monkeypatch.setattr(
        instance.item_templates[SWORD],
        "affected",
        [_affect(merc.TO_AFFECTS, merc.APPLY_STR, 2, bitvector=AffectFlag.SANCTUARY)],
    )
    staff.affected.append(_affect(merc.TO_WEAPON, merc.APPLY_HITROLL, 3, duration=5, bitvector=WeaponFlag.SHARP))
    staff.affected.append(_affect(merc.TO_IMMUNE, merc.APPLY_DAMROLL, 1, bitvector=ImmFlag.FIRE | ImmFlag.COLD))
    try:
        pc.captured.clear()
        _cast("identify", 30, pc, staff, merc.TARGET_ITEM)
        assert "".join(pc.captured) == (
            "Object 'staff test' is type weapon, extra flags none.\n"
            "Weight is 5, value is 10, level is 1.\n"
            "Weapon type is spear/staff.\n"
            "Damage is 2d5 (average 6).\n"
            "Weapons flags: flaming two-handed\n"
            "Affects strength by 2.\n"
            "Adds sanctuary affect.\n"
            "Affects hit roll by 3, 5 hours.\n"
            "Adds sharp weapon flags.\n"
            "Affects damage roll by 1.\n"
            "Adds immunity to fire cold.\n"
        )
        assert discord.drain() == []
    finally:
        _gone(staff, pc)


@pytest.mark.parametrize(
    "item_type, value, expected",
    [
        (merc.ITEM_WAND, [4, 10, 7, "magic missile", 0], "Has 7 charges of level 4 'magic missile'.\n"),
        (merc.ITEM_DRINK_CON, [10, 5, "water", 0, 0], "It holds clear-colored water.\n"),
        # cont_bit_name spells CONT_CLOSEABLE "closable" (handler.c 2872).
        (
            merc.ITEM_CONTAINER,
            [100, ContainerFlag.CLOSEABLE | ContainerFlag.CLOSED, 0, 10, 50],
            "Capacity: 100#  Maximum weight: 10#  flags: closable closed\nWeight multiplier: 50%\n",
        ),
        (merc.ITEM_ARMOR, [1, 2, 3, 4, 0], "Armor class is 1 pierce, 2 bash, 3 slash, and 4 vs. magic.\n"),
    ],
)
def test_identify_type_lines(discord, booted_world, item_type, value, expected):
    """magic.c spell_identify (3285-3300, 3308-3316): the wand line is
    " '<spell>'" (the port printed "' <spell>'"), the container's weight
    multiplier is "%d%%" -> "50%" (the port's .format printed "50%%"), and
    its flags come from cont_bit_name, which returns buf+1 (handler.c
    2866-2878; the port kept a leading space)."""
    pc = _caster("Typeidentifier")
    item = _ident_item(pc, VEST, item_type, "thing", value)
    try:
        pc.captured.clear()
        _cast("identify", 30, pc, item, merc.TARGET_ITEM)
        out = "".join(pc.captured)
        assert (
            out
            == ("Object 'thing' is type %s, extra flags none.\nWeight is 2, value is 100, level is 5.\n" % item_type)
            + expected
        )
        assert discord.drain() == []
    finally:
        _gone(item, pc)


# --- message text ------------------------------------------------------------
# Each case drives one spell and checks its stock lines exactly. The port's
# copies carried a stray space before the newline ("You are blinded! "), a
# missing period, or a respelled word ("existence" for stock "existance").


def _pc(name, **kw):
    pc = _caster(name, **kw)
    pc.hit = pc.max_hit = 30000
    return pc


def _out(*pcs):
    return ["".join(pc.captured) for pc in pcs]


def _clear(*pcs):
    for pc in pcs:
        pc.captured.clear()


def _msg_blindness(monkeypatch):
    c, v = _pc("Mcaster"), _pc("Mvictim")
    _clear(c, v)
    _cast("blindness", 20, c, v)
    return [c, v], {v: ["You are blinded!\n"]}


def _msg_call_lightning(monkeypatch):
    _outdoor_rain(monkeypatch, _room(ROOM))
    c, o = _pc("Mcaster"), _pc("Mobserver")
    _clear(c, o)
    _cast("call lightning", 20, c, None, merc.TARGET_NONE)
    return [c, o], {
        c: ["Mota's lightning strikes your foes!\n"],
        o: ["Mcaster calls Mota's lightning to strike its foes!\n"],
    }


def _msg_chain_lightning_npc(monkeypatch):
    room = _room(ROOM)
    m = _plain_mob(room, level=12)
    m.name = "zzzapper"
    v, p = _pc("Mvictim"), _pc("Mbystander")
    # After the first strike the mob fights v; it may only arc to v's group.
    p.leader = v.instance_id
    _clear(v, p)
    _cast("chain lightning", 12, m, v)
    return [m, v, p], {
        v: ["A lightning bolt leaps from the cityguard's hand and hits you!\n", "The bolt arcs to Mbystander!\n"],
        p: ["The bolt hits you!\n"],
    }


def _msg_chain_lightning_self(monkeypatch):
    c, v, o = _pc("Mcaster"), _pc("Mvictim"), _pc("Mobserver")
    _clear(c, v, o)
    _cast("chain lightning", 10, c, v)
    return [c, v, o], {
        v: ["A lightning bolt leaps from Mcaster's hand and hits you!\n"],
        o: ["The bolt arcs to Mcaster...whoops!\n"],
        c: ["You are struck by your own lightning!\n"],
    }


def _msg_charm_person(monkeypatch):
    c = _pc("Mcaster")
    _clear(c)
    _cast("charm person", 20, c, c)
    return [c], {c: ["You like yourself even better!\n"]}


def _msg_cure(spell):
    def run_case(monkeypatch):
        c = _pc("Mcaster")
        _clear(c)
        _cast(spell, 20, c, c)
        return [c], {c: ["You feel better!\n"]}

    return run_case


def _msg_demonfire_good(monkeypatch):
    c = _pc("Mcaster")
    c.alignment = 1000
    _clear(c)
    _cast("demonfire", 20, c, c)
    return [c], {c: ["The demons turn upon you!\n"]}


def _msg_demonfire_evil(monkeypatch):
    c, v, o = _pc("Mcaster"), _pc("Mvictim"), _pc("Mobserver")
    c.alignment = -1000
    _clear(c, v, o)
    _cast("demonfire", 20, c, v)
    return [c, v, o], {
        c: ["You conjure forth the demons of hell!\n"],
        v: ["Mcaster has assailed you with the demons of Hell!\n"],
        o: ["Mcaster calls forth the demons of Hell upon Mvictim!\n"],
    }


def _msg_earthquake(monkeypatch):
    c = _pc("Mcaster")
    _clear(c)
    _cast("earthquake", 20, c, None, merc.TARGET_NONE)
    return [c], {c: ["The earth trembles beneath your feet!\n"]}


def _enchant_case(spell, vnum, level, result, expected_char, expected_room):
    def run_case(monkeypatch):
        c, o = _pc("Mcaster"), _pc("Mobserver")
        item = spawn_item(vnum, c)
        item.enchanted = True
        item.affected[:] = []
        item.extra_flags &= ~ExtraFlag.BLESS
        item.extra_flags &= ~ExtraFlag.GLOW
        _pin_percent(monkeypatch, result)
        _clear(c, o)
        _cast(spell, level, c, item, merc.TARGET_ITEM)
        return [c, o, item], {c: [expected_char], o: [expected_room]}

    return run_case


def _msg_energy_drain(monkeypatch):
    c, v = _pc("Mcaster"), _pc("Mvictim")
    _clear(c, v)
    _cast("energy drain", 20, c, v)
    return [c, v], {v: ["You feel your life slipping away!\n"], c: ["Wow....what a rush!\n"]}


def _msg_faerie_fog(monkeypatch):
    c, h, o = _pc("Mcaster"), _pc("Mhider"), _pc("Mobserver")
    h.affected_by |= AffectFlag.HIDE
    _clear(c, h, o)
    _cast("faerie fog", 20, c, None, merc.TARGET_NONE)
    return [c, h, o], {h: ["You are revealed!\n"], o: ["Mhider is revealed!\n"]}


def _msg_frenzy(monkeypatch):
    c, o = _pc("Mcaster"), _pc("Mobserver")
    _clear(c, o)
    _cast("frenzy", 20, c, c)
    return [c, o], {
        c: ["You are filled with holy wrath!\n"],
        o: ["Mcaster gets a wild look in its eyes!\n"],
    }


def _msg_giant_strength(monkeypatch):
    c = _pc("Mcaster")
    _clear(c)
    _cast("giant strength", 20, c, c)
    _cast("giant strength", 20, c, c)
    return [c], {c: ["Your muscles surge with heightened power!\n", "You are already as strong as you can get!\n"]}


def _msg_haste(monkeypatch):
    c = _pc("Mcaster")
    _clear(c)
    _cast("haste", 20, c, c)
    _cast("haste", 20, c, c)
    return [c], {c: ["You can't move any faster!\n"]}


def _heat_metal_site(vnum, worn_slot, no_drop, no_remove, who, line):
    """One heat metal branch: the victim carries one item. Every
    number_range returns its top, so the item passes the level roll and worn
    armor passes the dex roll (weight/10 < 2 * dex)."""

    def run_case(monkeypatch):
        monkeypatch.setattr(game_utils, "number_range", lambda a, b: max(a, b))
        c, v, o = _pc("Mcaster", level=50), _pc("Mvictim"), _pc("Mobserver")
        item = spawn_item(vnum, v)
        item.level = 1
        item.extra_flags &= ~ExtraFlag.NON_METAL
        item.extra_flags &= ~ExtraFlag.BURN_PROOF
        item.extra_flags = item.extra_flags | ExtraFlag.NO_DROP if no_drop else item.extra_flags & ~ExtraFlag.NO_DROP
        item.extra_flags = (
            item.extra_flags | ExtraFlag.NO_REMOVE if no_remove else item.extra_flags & ~ExtraFlag.NO_REMOVE
        )
        item.weapon_flags = 0
        if worn_slot:
            v.raw_equip(item, worn_slot)
        _clear(c, v, o)
        _cast("heat metal", 50, c, v)
        return [c, v, o, item], {{"victim": v, "observer": o}[who]: [line]}

    return run_case


def _msg_holy_word(monkeypatch):
    room = _room(ROOM)
    m = _plain_mob(room, level=20)
    m.alignment = -1000
    v, o = _pc("Mvictim"), _pc("Mobserver")
    v.alignment = 1000
    o.alignment = -1000
    _clear(v, o)
    _cast("holy word", 20, m, None, merc.TARGET_NONE)
    return [m, v, o], {
        o: ["The cityguard utters a word of divine power!\n"],
        v: ["You are struck down!\n"],
    }


def _msg_holy_word_neutral(monkeypatch):
    # A neutral caster strikes anyone not neutral: curse at level/2 and
    # dice(level, 4) (3211-3219).
    m = _plain_mob(_room(ROOM), level=20)
    m.alignment = 0
    v = _pc("Mvictim")
    v.alignment = 1000
    _clear(v)
    _cast("holy word", 20, m, None, merc.TARGET_NONE)
    return [m, v], {v: ["You are struck down!\n"]}


def _msg_know_alignment(monkeypatch):
    c, v = _pc("Mcaster"), _pc("Mvictim")
    v.alignment = -1000
    _clear(c)
    _cast("know alignment", 20, c, v)
    return [c, v], {c: ["Mvictim is the embodiment of pure evil!.\n"]}


MESSAGE_CASES = {
    "blindness": _msg_blindness,
    "call lightning": _msg_call_lightning,
    "chain lightning npc caster": _msg_chain_lightning_npc,
    "chain lightning self hit": _msg_chain_lightning_self,
    "charm person": _msg_charm_person,
    "cure light": _msg_cure("cure light"),
    "cure serious": _msg_cure("cure serious"),
    "cure critical": _msg_cure("cure critical"),
    "demonfire good caster": _msg_demonfire_good,
    "demonfire evil caster": _msg_demonfire_evil,
    "earthquake": _msg_earthquake,
    "enchant armor destroyed": _enchant_case(
        "enchant armor",
        VEST,
        1,
        1,
        "A sub issue vest flares blindingly... and evaporates!\n",
        "A sub issue vest flares blindingly... and evaporates!\n",
    ),
    "enchant armor exceptional": _enchant_case(
        "enchant armor",
        VEST,
        1,
        100,
        "A sub issue vest glows a brillant gold!\n",
        "A sub issue vest glows a brillant gold!\n",
    ),
    "enchant weapon destroyed": _enchant_case(
        "enchant weapon",
        SWORD,
        10,
        1,
        "A sub issue sword shivers violently and explodes!\n",
        "A sub issue sword shivers violently and explodeds!\n",
    ),
    "enchant weapon exceptional": _enchant_case(
        "enchant weapon",
        SWORD,
        10,
        100,
        "A sub issue sword glows a brillant blue!\n",
        "A sub issue sword glows a brillant blue!\n",
    ),
    "energy drain": _msg_energy_drain,
    "faerie fog": _msg_faerie_fog,
    "frenzy": _msg_frenzy,
    "giant strength": _msg_giant_strength,
    "haste": _msg_haste,
    "heat metal 3065 worn armor dropped": _heat_metal_site(
        VEST, "body", False, False, "observer", "Mvictim yelps and throws a sub issue vest to the ground!\n"
    ),
    "heat metal 3076 worn armor stuck": _heat_metal_site(
        VEST, "body", False, True, "victim", "Your skin is seared by a sub issue vest!\n"
    ),
    "heat metal 3087 carried armor dropped": _heat_metal_site(
        VEST, None, False, False, "observer", "Mvictim yelps and throws a sub issue vest to the ground!\n"
    ),
    "heat metal 3098 carried armor stuck": _heat_metal_site(
        VEST, None, True, False, "victim", "Your skin is seared by a sub issue vest!\n"
    ),
    "heat metal 3117 worn weapon dropped": _heat_metal_site(
        SWORD, "main_hand", False, False, "victim", "You throw your red-hot weapon to the ground!\n"
    ),
    "heat metal 3126 worn weapon stuck": _heat_metal_site(
        SWORD, "main_hand", False, True, "victim", "Your weapon sears your flesh!\n"
    ),
    "heat metal 3136 carried weapon dropped": _heat_metal_site(
        SWORD, None, False, False, "observer", "Mvictim throws a burning hot a sub issue sword to the ground!\n"
    ),
    "heat metal 3147 carried weapon stuck": _heat_metal_site(
        SWORD, None, True, False, "victim", "Your skin is seared by a sub issue sword!\n"
    ),
    "holy word": _msg_holy_word,
    "holy word neutral caster": _msg_holy_word_neutral,
    "know alignment": _msg_know_alignment,
}


@pytest.mark.parametrize("case", list(MESSAGE_CASES))
def test_spell_message_text_matches_stock(monkeypatch, discord, booted_world, case):
    """Stock magic.c message text, line for line:
    blindness 870; call lightning 922-923; chain lightning 1217, 1240-1241,
    1264-1265; charm person 1322; cure critical/light/serious 1591, 1630,
    1668; demonfire 1763, 1770-1774; earthquake 2193; enchant armor
    2286-2287, 2352-2353; enchant weapon 2479-2480, 2545-2546; energy drain
    2650-2651; faerie fog 2767-2768; frenzy 2876-2877; giant strength 2939,
    2953; haste 2984; heat metal 3065, 3076, 3087, 3098, 3117, 3126, 3136,
    3147; holy word 3183, 3205, 3216; know alignment 3551."""
    _never_saves(monkeypatch)
    things, expected = MESSAGE_CASES[case](monkeypatch)
    try:
        for pc, lines in expected.items():
            out = "".join(pc.captured)
            for line in lines:
                assert line in out.splitlines(keepends=True), (case, pc.name, line, out)
        assert discord.drain() == []
    finally:
        _gone(*things)


DISPEL_CASES = [
    ("blindness", "Mvictim is no longer blinded.\n"),
    ("chill touch", "Mvictim looks warmer.\n"),
    ("faerie fire", "Mvictim's outline fades.\n"),
    ("fly", "Mvictim falls to the ground!\n"),
    ("haste", "Mvictim is no longer moving so quickly.\n"),
    ("invisibility", "Mvictim fades into existance.\n"),
    ("mass invis", "Mvictim fades into existance.\n"),
    ("shield", "The shield protecting Mvictim vanishes.\n"),
]


@pytest.mark.parametrize("dispel", ["cancellation", "dispel magic"])
@pytest.mark.parametrize("spell, line", DISPEL_CASES)
def test_dispel_room_messages_match_stock(monkeypatch, discord, booted_world, dispel, spell, line):
    """magic.c spell_cancellation (1043-1151) and spell_dispel_magic
    (2037-2156): the room line for each stripped spell. The port dropped the
    period on several, put a space after "ground!", and wrote "existence"
    where stock says "existance"."""
    _never_saves(monkeypatch)
    monkeypatch.setattr(handler_magic, "saves_dispel", lambda *a, **k: False)
    c, v, o = _pc("Mcaster"), _pc("Mvictim"), _pc("Mobserver")
    v.affect_add(_affect(merc.TO_AFFECTS, merc.APPLY_NONE, 0, duration=10))
    v.affected[-1].type = spell
    try:
        _clear(o)
        _cast(dispel, 30, c, v)
        assert line in "".join(o.captured).splitlines(keepends=True), "".join(o.captured)
        assert discord.drain() == []
    finally:
        _gone(c, v, o)
