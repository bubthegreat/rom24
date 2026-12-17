"""KBK moremagic.c and commune.c (part spells_more): the spells of
spells/spells_more_*.py, commune and supplications
(commands/spells_more_commune.py) and KBK's check_immune
(hooks/spells_more_immune.py)."""

import pytest
from helpers import pin_range, spawn_mob

from rom24 import const, handler_game, handler_magic, instance, merc, object_creator, registry
from rom24.flags import AffectFlag, ContainerFlag, ExitFlag, ImmFlag, PlrFlag, RoomFlag, WearFlag

CITYGUARD = 3060
TEMPLE = 3001
DAM_MOD, SIZE = 28, 31  # KBK APPLY_DAM_MOD, APPLY_SIZE
AFT_SPELL, AFT_MALADY, AFT_COMMUNE, AFT_INVIS = 0, 3, 4, 5
FILES = {
    "spells_more_1.py": (
        "self immolation",
        "shield of bubbles",
        "shield of flames",
        "shield of frost",
        "shield of lightning",
        "shield of wind",
        "shield of dust",
        "hydrolic ram",
        "spontanious combustion",
        "shockwave",
        "static charge",
        "flicker",
        "smoke",
        "nullify sound",
        "displacement",
        "detect illusion",
        "hellfire",
        "pyrotechnics",
        "ball lightning",
        "fatigue",
        "rot",
        "psionic blast",
        "haunting",
    ),
    "spells_more_2.py": (
        "cleanse",
        "cure deafness",
        "remove paralysis",
        "awaken",
        "resist heat",
        "resist cold",
        "resist lightning",
        "resist mental",
        "resist acid",
        "resist negative",
        "resist paralysis",
        "resist weapon",
        "strength of faith",
        "group teleport",
        "duo dimension",
        "fumble",
        "knock",
        "protection",
        "prismatic spray",
        "spire of flames",
        "worldbind",
        "icy shards",
        "sunray",
        "conjure fire elemental",
        "enlarge",
        "reduce",
        "soften",
    ),
    "spells_more_3.py": (
        "shield of purity",
        "shield of redemption",
        "shield of justice",
        "shield of truth",
        "water breathing",
        "mana disruption",
        "mana shield",
        "doublecast",
        "group sanctuary",
        "group recall",
        "group gate",
        "coalesce resistance",
        "bulwark of blades",
        "resurrect",
        "divine transferrance",
        "bastion of elements",
        "maelstrom",
        "shatter armor",
        "vorpal bolt",
        "ward of magnetism",
    ),
    "spells_more_commune.py": ("healing sleep", "righteousness", "blade barrier"),
}


def cast_on(name, ch, target, level=None, kind=merc.TARGET_CHAR):
    const.skill_table[name].spell_fun(name, ch.level if level is None else level, ch, target, kind)


def saves(monkeypatch, *answers):
    """Pin handler_magic.saves_spell: each call takes the next answer."""
    left = list(answers)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: left.pop(0))


def blows(monkeypatch):
    """Record each blow of KBK's damage, damage_new and damage_newer (lib/fight.py)."""
    kbk_fight = registry.module_of("kbk/lib/fight.py")
    seen = []
    monkeypatch.setattr(kbk_fight, "damage", lambda c, v, dam, dt, kind, show=True: seen.append((v, dam, dt, kind)))
    monkeypatch.setattr(
        kbk_fight, "damage_new", lambda c, v, dam, dt, kind, *rest: seen.append((v, dam, rest[-1], kind))
    )
    monkeypatch.setattr(
        kbk_fight, "damage_newer", lambda c, v, dam, dt, kind, *rest: seen.append((v, dam, rest[4], kind))
    )
    return seen


def learned(monkeypatch, sn):
    """``sn`` at 100% for all: a skill that no class of KBK's has below 53."""
    state = registry.module_of("kbk/lib/state.py")
    skill = state.skill
    monkeypatch.setattr(state, "skill", lambda ch, name: 100 if name == sn else skill(ch, name))


def guild_rooms():
    return {vnum for guild in const.guild_table.values() for vnum in guild.guild_rooms}


def mine(ch, sn):
    """``ch``'s affects of ``sn``, oldest first."""
    return [paf for paf in reversed(ch.affected) if paf.type == sn]


@pytest.fixture
def guard(players):
    made = []

    def make(ch):
        mob = spawn_mob(CITYGUARD, ch.in_room)
        mob.hit = mob.max_hit = 30000
        made.append(mob)
        return mob

    yield make
    for mob in made:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def _item(ch, test):
    """An object of KBK's areas that ``test`` likes, given to ``ch``."""
    template = next(t for t in instance.item_templates.values() if test(t))
    obj = object_creator.create_item(template, 1)
    ch.put(obj)
    return obj


def test_every_spell_is_this_parts(booted_world):
    for file, names in FILES.items():
        for name in names:
            assert const.SPELLS.source(name) == "kbk/spells/" + file, name


# --- part 1 -----------------------------------------------------------------------------


def test_self_immolation(players, said):
    ch = players("Smimmolate", guild="elementalist")
    cast_on("self immolation", ch, ch)
    (paf,) = mine(ch, "self immolation")
    assert (paf.level, paf.duration, paf.packs["kbk"].owner_name) == (0, 12, "Smimmolate")
    assert "You suddenly burst into flames!" in said(ch)
    cast_on("self immolation", ch, ch)
    assert "You are already immolating." in said(ch)


@pytest.mark.parametrize(
    "name, kind, seen",
    [
        ("shield of bubbles", merc.DAM_DROWNING, "A protective shield of bubbles envelops you."),
        ("shield of flames", merc.DAM_FIRE, "A shield of flames flares into existence around you."),
        ("shield of frost", merc.DAM_COLD, "forms a shield of frost about you."),
        ("shield of lightning", merc.DAM_LIGHTNING, "A shield of lightning crackles into existence around you."),
        ("shield of wind", 22, "Strong winds coalesce about you in a shield of wind."),
        ("shield of dust", 21, "forming a shield of dust around you."),
    ],
)
def test_elemental_shields(players, said, name, kind, seen):
    ch = players("Smshield", guild="elementalist")
    other = players("Smshielded")
    assert other.check_immune(kind) != merc.IS_IMMUNE
    cast_on(name, ch, other)
    first, second = mine(other, name)
    assert (first.location, first.modifier, first.duration) == (DAM_MOD, -3, 18)
    assert first.packs["kbk"].affect_list_msg.startswith("grants immunity to")
    assert (second.location, second.packs["kbk"].affect_list_msg) == (0, "reduces damage taken by 3%")
    assert seen in said(other)
    assert other.check_immune(kind) == merc.IS_IMMUNE
    cast_on(name, ch, other)
    assert "Smshielded is already surrounded by a %s." % name in said(ch)


def test_hydrolic_ram_knocks_down(players, guard, monkeypatch, said):
    ch = players("Smram", guild="elementalist")
    ch.learned["hydrolic ram"] = 100
    mob = guard(ch)
    seen = blows(monkeypatch)
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("hydrolic ram", ch, mob)
    assert seen == [(mob, 50 * 1 * 3 // 3 + 50, "hydrolic ram", merc.DAM_DROWNING)]
    assert "Your hydrolic ram blasts" in said(ch) and mob.wait == merc.PULSE_VIOLENCE


def test_spontanious_combustion(players, guard, monkeypatch, said):
    ch = players("Smcombust", guild="elementalist")
    mob = guard(ch)
    seen = blows(monkeypatch)
    pin_range(monkeypatch, lambda low, high: high)
    saves(monkeypatch, True)
    cast_on("spontanious combustion", ch, mob)
    assert seen == [(mob, (500 + 150) // 2, "spontanious combustion", merc.DAM_FIRE)]


def test_shockwave_knocks_down_all_but_the_group(players, guard, monkeypatch, said):
    ch = players("Smshock", guild="elementalist")
    mob = guard(ch)
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("shockwave", ch, None, kind=merc.TARGET_NONE)
    assert "You stomp your foot" in said(ch)
    assert mob.fighting is ch and ch.fighting is mob
    assert mob.wait == 3 * merc.PULSE_VIOLENCE and ch.wait == 2 * merc.PULSE_VIOLENCE


def test_static_charge(players, monkeypatch, said):
    ch = players("Smstatic", guild="elementalist")
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("static charge", ch, ch)
    (paf,) = mine(ch, "static charge")
    assert paf.duration == 5 and "You charge yourself with static electricity!" in said(ch)
    cast_on("static charge", ch, ch)
    assert "You are already fully charged!" in said(ch)


def test_flicker_to_a_room_of_the_same_area(players, monkeypatch, said):
    ch = players("Smflicker", guild="elementalist")
    learned(monkeypatch, "flicker")
    here = ch.in_room
    unwelcome = RoomFlag.PRIVATE | RoomFlag.NO_RECALL | RoomFlag.SOLITARY
    there = next(
        room
        for room in instance.rooms.values()
        if room.area == here.area
        and room is not here
        and not room.room_flags & unwelcome
        and room.vnum != 1212
        and ch.can_see_room(room)
        and room.vnum not in guild_rooms()
    )
    pin_range(monkeypatch, lambda low, high: 1 if (low, high) == (1, 100) else there.vnum)
    cast_on("flicker", ch, ch)
    assert ch.in_room is there
    assert "You begin to flicker and suddenly find yourself somewhere else!" in said(ch)
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("flicker", ch, ch)
    assert ch.in_room is there and "You begin to flicker but nothing happens." in said(ch)


def test_smoke_blinds_but_not_a_lich(players, monkeypatch, said):
    ch = players("Smsmoke", guild="elementalist")
    other = players("Smsmoked")
    saves(monkeypatch, False, False)
    cast_on("smoke", ch, other)
    (paf,) = mine(other, "smoke")
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_HITROLL, -4, 1)
    assert other.is_affected(AffectFlag.BLIND) and "The smoke gets in your eyes and blinds you!" in said(other)
    cast_on("smoke", ch, other)
    assert "They are already blind." in said(ch)
    lich = players("Smlich", race="lich")
    cast_on("smoke", ch, lich)
    assert not lich.is_affected("smoke") and "The smoke doesn't seem to affect you." in said(lich)


def test_nullify_sound(players, monkeypatch, said):
    ch = players("Smnullify", guild="elementalist")
    other = players("Smnullified")
    saves(monkeypatch, False)
    cast_on("nullify sound", ch, other)
    assert mine(other, "nullify sound")[0].duration == 3
    assert "The world suddenly grows very silent!" in said(other)
    cast_on("nullify sound", ch, ch)
    assert "That would not be wise." in said(ch)


def test_displacement_on_oneself_only(players, said):
    ch = players("Smdisplace", guild="elementalist")
    other = players("Smdisplaced")
    cast_on("displacement", ch, other)
    assert "You can only cast this spell on yourself." in said(ch)
    cast_on("displacement", ch, ch)
    assert mine(ch, "displacement")[0].duration == 10
    assert "Your body begins to flicker with translucency." in said(ch)


def test_detect_illusion_lasts_half_on_another(players, said):
    ch = players("Smillusion", guild="elementalist")
    other = players("Smillusioned")
    cast_on("detect illusion", ch, other)
    assert mine(other, "detect illusion")[0].duration == 50 // 3 // 2
    assert "Your eyes gleam" in said(other)


def _slain(players, guard, name):
    """A player of ``name`` that a guard kills where it stands: its corpse
    holds its sword, and it is KBK's short ghost (8 ticks)."""
    from rom24 import fight

    victim = players(name)
    victim.packs["kbk"].newbie = False
    sword = object_creator.create_item(instance.item_templates[3022], 0)
    victim.put(sword)
    room = victim.in_room
    mob = guard(victim)
    victim.hit = 1
    fight.damage(mob, victim, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    mob.fighting = None
    mob.extract(True)
    corpse = next(instance.items[n] for n in room.items if instance.items[n].vnum == merc.OBJ_VNUM_CORPSE_PC)
    return victim, corpse, sword


def test_resurrect_raises_a_short_ghost_into_its_corpse(players, guard, said):
    """KBK moremagic.c spell_resurrect 2582-2642 lays the ritual (an hour)
    and a timer of 60; at its end update.c resurrect 2434-2511 brings the
    ghost to the priest, in its body, with what the corpse held and a
    quarter of its points. The corpse is gone."""
    ch = players("Smraiser", guild="healer")
    victim, corpse, sword = _slain(players, guard, "Smraised")
    assert victim.in_room is not ch.in_room and victim.packs["kbk"].ghost_timer == 8
    victim.affect_add(handler_game.AFFECT_DATA(where=merc.TO_AFFECTS, type="armor", duration=10, level=50))
    said(ch), said(victim)
    handler_magic.target_name = "corpse"
    cast_on("resurrect", ch, None, kind=merc.TARGET_NONE)
    assert "You begin a ritual to bring Smraised back from the dead." in said(ch)
    assert "You feel a gentle tug at your soul..." in said(victim)
    (ritual,) = mine(ch, "resurrect")
    (timer,) = mine(ch, "resurrect timer")
    assert (ritual.duration, ritual.packs["kbk"].aftype, ritual.packs["kbk"].owner_name) == (1, AFT_COMMUNE, "Smraised")
    assert (timer.duration, timer.packs["kbk"].affect_list_msg) == (60, "prevents usage of resurrect")
    sys_update = registry.module_of("kbk/lib/sys_update.py")
    sys_update._affects_pass(ch)
    assert victim.packs["kbk"].ghost_timer == 8 and victim.in_room is not ch.in_room
    sys_update._affects_pass(ch)
    assert victim.in_room is ch.in_room and victim.packs["kbk"].ghost_timer == 0
    assert "You have been resurrected by Smraiser!" in said(victim)
    assert "Return to us the life of Smraised!" in said(ch)
    assert sword.in_living is victim and corpse.instance_id not in instance.items
    assert (victim.hit, victim.mana, victim.move) == (victim.max_hit // 4, victim.max_mana // 4, victim.max_move // 4)
    assert not mine(victim, "armor") and not mine(ch, "resurrect") and mine(ch, "resurrect timer")
    cast_on("resurrect", ch, None, kind=merc.TARGET_NONE)
    assert "You are not yet able to resurrect the dead." in said(ch)


def test_resurrect_refuses_who_cannot_come_back(players, guard, said):
    """KBK moremagic.c spell_resurrect 2590-2619: no corpse; one's own; a
    ghost too near its body; one not a ghost."""
    ch = players("Smraiser", guild="healer")
    handler_magic.target_name = "corpse"
    cast_on("resurrect", ch, None, kind=merc.TARGET_NONE)
    assert "That corpse is not here." in said(ch)
    victim, corpse, _ = _slain(players, guard, "Smraised")
    corpse.in_room.get(corpse)
    ch.in_room.put(corpse)
    victim.packs["kbk"].ghost_timer = 1
    cast_on("resurrect", ch, None, kind=merc.TARGET_NONE)
    assert "Their connection to the afterlife grows too tenuous." in said(ch)
    victim.packs["kbk"].ghost_timer = 0
    cast_on("resurrect", ch, None, kind=merc.TARGET_NONE)
    assert "They have no connection to the afterlife." in said(ch)
    corpse.owner = "Smraiser"
    cast_on("resurrect", ch, None, kind=merc.TARGET_NONE)
    assert "Resurrect yourself?" in said(ch)
    corpse.timer = 1
    cast_on("resurrect", ch, None, kind=merc.TARGET_NONE)
    assert "That corpse will decay long before the ritual is complete." in said(ch)
    assert not mine(ch, "resurrect")
    corpse.extract()


def test_a_resurrection_is_broken_off(players, guard, said):
    """KBK update.c resurrect 2441-2460: the priest who sits, is stunned, or
    whose corpse is gone does not raise the ghost."""
    ch = players("Smraiser", guild="healer")
    victim, corpse, _ = _slain(players, guard, "Smraised")
    corpse.in_room.get(corpse)
    ch.in_room.put(corpse)
    sys_update = registry.module_of("kbk/lib/sys_update.py")
    handler_magic.target_name = "corpse"
    for upset, line in (
        (lambda: setattr(ch, "position", merc.POS_SITTING), "Your resurrection has been interrupted!"),
        (lambda: ch.affect_add(handler_game.AFFECT_DATA(type="power word stun", duration=5)), "You are in no position"),
        (lambda: ch.in_room.get(corpse), "The corpse is no longer here. You cannot resurrect it."),
    ):
        ch.affect_strip("resurrect timer")
        cast_on("resurrect", ch, None, kind=merc.TARGET_NONE)
        upset()
        said(ch)
        sys_update._affects_pass(ch)
        sys_update._affects_pass(ch)
        assert line in said(ch) and victim.in_room is not ch.in_room
        ch.position = merc.POS_STANDING
        ch.affect_strip("power word stun")
    corpse.extract()


def test_hellfire_burns(players, guard, monkeypatch, said):
    ch = players("Smhellfire", guild="anti-paladin")
    mob = guard(ch)
    seen = blows(monkeypatch)
    pin_range(monkeypatch, lambda low, high: high)
    saves(monkeypatch, True)
    cast_on("hellfire", ch, mob)
    assert seen == [(mob, 320 + 100 - 200, "hellfire", merc.DAM_FIRE)]
    (paf,) = mine(mob, "hellfire")
    assert (paf.duration, paf.packs["kbk"].owner_name) == (4, "Smhellfire")
    assert "is consumed by hellish flames." in said(ch)


def test_pyrotechnics_spare_the_group(players, guard, monkeypatch, said):
    ch = players("Smpyro", guild="elementalist")
    mob = guard(ch)
    seen = blows(monkeypatch)
    pin_range(monkeypatch, lambda low, high: high)
    saves(monkeypatch, *[False] * len(ch.in_room.people))
    cast_on("pyrotechnics", ch, None, kind=merc.TARGET_NONE)
    # KBK's is_safe spares no shopkeeper (sys_fight.py): the room's smith is struck too.
    assert [blow for blow in seen if blow[0] is mob] == [(mob, 150 + 100 + 130, "pyrotechnics", merc.DAM_FIRE)]
    assert ch.wait == 2 * merc.PULSE_VIOLENCE


def test_ball_lightning(players, guard, monkeypatch, said):
    ch = players("Smball", guild="elementalist")
    mob = guard(ch)
    seen = blows(monkeypatch)
    pin_range(monkeypatch, lambda low, high: high)
    saves(monkeypatch, True)
    cast_on("ball lightning", ch, mob)
    assert seen == [(mob, int((225 + 20) * 0.66), "ball of lightning", merc.DAM_LIGHTNING)]
    assert "Your ball of lightning slams directly into" in said(ch)
    cast_on("ball lightning", ch, ch)
    assert "Logic prevails" in said(ch)


def test_fatigue_takes_moves(players, guard, monkeypatch, said):
    ch = players("Smfatigue", guild="healer")
    mob = guard(ch)
    mob.move = 1000
    seen = blows(monkeypatch)
    pin_range(monkeypatch, lambda low, high: low)
    saves(monkeypatch, False)
    cast_on("fatigue", ch, mob)
    assert seen == [(mob, 100, "fatigue", merc.DAM_MENTAL)] and mob.move == 1000 - 50


def test_rot(players, monkeypatch, said):
    ch = players("Smrot", guild="necromancer")
    other = players("Smrotted")
    saves(monkeypatch, False)
    cast_on("rot", ch, other)
    (paf,) = mine(other, "rot")
    con = other.stat(merc.STAT_CON) + 1  # before the rot took one
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_CON, -1, con * 6 // 5)
    assert paf.packs["kbk"].aftype == AFT_MALADY and "You feel your body begin to decompose." in said(other)


def test_psionic_blast(players, guard, monkeypatch, said):
    ch = players("Smpsi", guild="channeler")
    mob = guard(ch)
    seen = blows(monkeypatch)
    pin_range(monkeypatch, lambda low, high: low)
    saves(monkeypatch, False, False)
    cast_on("psionic blast", ch, mob)
    assert seen == [(mob, 6 + 25, "psionic blast", merc.DAM_MENTAL)]
    assert mine(ch, "psionic blast")[0].duration == 10 and mob.wait == 3 * merc.PULSE_VIOLENCE
    cast_on("psionic blast", ch, mob)
    assert "Your mind hasn't regained strength enough to assault minds." in said(ch)


def test_haunting(players, monkeypatch, said):
    ch = players("Smhaunt", guild="anti-paladin")
    other = players("Smhaunted")
    seen = blows(monkeypatch)
    pin_range(monkeypatch, lambda low, high: low)
    saves(monkeypatch, False)
    cast_on("haunting", ch, other)
    assert seen == [(other, 16, "haunting", merc.DAM_MENTAL)]
    first, second = mine(other, "haunting")
    assert (first.location, second.location, second.modifier) == (0, merc.APPLY_SAVES, 15)
    assert "plagues your mind with haunting images!" in said(other)


# --- part 2 -----------------------------------------------------------------------------


def test_cleanse_cures_poison(players, monkeypatch, said):
    ch = players("Smcleanse", guild="healer")
    other = players("Smcleansed")
    other.affect_add(handler_game.AFFECT_DATA(type="poison", level=10, duration=5))
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("cleanse", ch, other)
    assert not other.is_affected("poison") and "Smcleansed looks less ill." in said(ch)


@pytest.mark.parametrize(
    "name, malady, back",
    [
        ("cure deafness", "deafen", "Your hearing returns!"),
        ("remove paralysis", "hold person", "The feeling in your body returns!"),
    ],
)
def test_dispelling_cures(players, monkeypatch, said, name, malady, back):
    ch = players("Smcure", guild="healer")
    other = players("Smcured")
    cast_on(name, ch, other)
    assert "doesn't appear to be" in said(ch)
    other.affect_add(handler_game.AFFECT_DATA(type=malady, level=10, duration=5))
    pin_range(monkeypatch, lambda low, high: low)  # under the save: it holds
    cast_on(name, ch, other)
    assert "You failed." in said(ch)
    pin_range(monkeypatch, lambda low, high: high)
    cast_on(name, ch, other)
    assert not other.is_affected(malady) and back in said(other)


def test_awaken(players, monkeypatch, said):
    ch = players("Smawaken", guild="healer")
    other = players("Smawakened")
    cast_on("awaken", ch, other)
    assert "Smawakened is already awake." in said(ch)
    other.position = merc.POS_SLEEPING
    cast_on("awaken", ch, other)
    assert "They don't seem to be in deep sleep." in said(ch)
    other.affect_add(handler_game.AFFECT_DATA(type="blackjack", level=10, duration=5))
    pin_range(monkeypatch, lambda low, high: high)  # past the save
    cast_on("awaken", ch, other)
    assert "You suddenly awaken." in said(other) and other.position == merc.POS_STANDING


@pytest.mark.parametrize(
    "name, bits, word",
    [
        ("resist heat", ImmFlag.FIRE, "heat"),
        ("resist cold", ImmFlag.COLD, "cold"),
        ("resist lightning", ImmFlag.LIGHTNING, "lightning"),
        ("resist mental", ImmFlag.MENTAL, "mental attacks"),
        ("resist acid", ImmFlag.ACID, "acid"),
        ("resist negative", ImmFlag.NEGATIVE, "negative damage"),
        ("resist paralysis", ImmFlag.MAGIC, "paralysis"),
        ("resist weapon", ImmFlag.WEAPON | ImmFlag.BASH | ImmFlag.SLASH | ImmFlag.PIERCE, "weapons"),
    ],
)
def test_resists(players, said, name, bits, word):
    ch = players("Smresist", guild="healer")
    cast_on(name, ch, ch)
    (paf,) = mine(ch, name)
    assert (paf.where, paf.bitvector, paf.duration, paf.packs["kbk"].aftype) == (merc.TO_RESIST, bits, 14, AFT_COMMUNE)
    assert ch.res_flags & bits == bits and "You feel resistant to %s." % word in said(ch)
    cast_on(name, ch, ch)
    assert "You are already resisting %s." % word in said(ch)


def test_strength_of_faith(players, said):
    ch = players("Smfaith", guild="paladin")
    cast_on("strength of faith", ch, ch)
    (paf,) = mine(ch, "strength of faith")
    assert (paf.bitvector, paf.duration) == (ImmFlag.HOLY, 100) and ch.res_flags & ImmFlag.HOLY
    cast_on("strength of faith", ch, ch)
    assert "You are as sure of your faith as you will ever get." in said(ch)


def test_group_teleport_takes_the_group(players, monkeypatch, said):
    ch = players("Smteleport", guild="healer")
    friend = players("Smteleported")
    friend.leader = ch.instance_id
    temple = instance.rooms[instance.instances_by_room[TEMPLE][0]]
    magic = registry.module_of("kbk/lib/magic.py")

    def teleport(name, level, caster, vo, target):
        caster.in_room.get(caster)
        temple.put(caster)

    monkeypatch.setattr(magic, "cast_spell", teleport)
    cast_on("group teleport", ch, ch)
    assert friend.in_room is temple and "You have been teleported!" in said(friend)


def test_duo_dimension(players, said):
    ch = players("Smduo", guild="channeler")
    cast_on("duo dimension", ch, ch)
    assert mine(ch, "duo dimension")[0].duration == 10
    assert "You lose a dimension and disappear from view." in said(ch)


def test_fumble_loses_the_weapon(players, monkeypatch, said):
    ch = players("Smfumble", guild="channeler")
    other = players("Smfumbled")
    weapon = _item(other, lambda t: t.item_type == merc.ITEM_WEAPON and not t.extra_flags)
    other.equip(weapon, to_loc="main_hand")
    assert other.get_eq("main_hand") is weapon
    saves(monkeypatch, False)
    cast_on("fumble", ch, other)
    assert other.get_eq("main_hand") is None and weapon.instance_id in other.inventory
    assert "You fumble and lose hold of" in said(other)


def test_knock_unlocks_a_container(players, said):
    ch = players("Smknock", guild="channeler")
    box = _item(ch, lambda t: t.item_type == merc.ITEM_CONTAINER)
    box.value[1] = ContainerFlag.CLOSED | ContainerFlag.LOCKED
    box.value[2] = 1
    handler_magic.target_name = box.name.split()[0]
    cast_on("knock", ch, None, kind=merc.TARGET_NONE)
    assert "*Click*" in said(ch) and not box.value[1] & ContainerFlag.LOCKED
    handler_magic.target_name = ""
    cast_on("knock", ch, None, kind=merc.TARGET_NONE)
    assert "What would you like to try to unlock?" in said(ch)


def test_protection_is_kbks_affect_of_sn_0(players, said):
    ch = players("Smprotect", guild="druid")
    cast_on("protection", ch, ch)
    (paf,) = mine(ch, "reserved")
    assert paf.duration == 24 and paf.packs["kbk"].aftype == AFT_COMMUNE and "You feel protected." in said(ch)
    cast_on("protection", ch, ch)
    assert "You are already protected." in said(ch)


@pytest.mark.parametrize("beam, colour, hit", [(1, "red", 100), (8, "violet", 400), (6, "blue", None)])
def test_prismatic_spray(players, guard, monkeypatch, said, beam, colour, hit):
    ch = players("Smprism", guild="channeler")
    mob = guard(ch)
    seen = blows(monkeypatch)
    cast_on("prismatic spray", ch, mob)
    assert seen == [] and said(ch) == ""  # only in a fight
    ch.fighting = mob
    pin_range(monkeypatch, lambda low, high: beam if (low, high) == (1, 8) else low)
    saves(monkeypatch, False)
    cast_on("prismatic spray", ch, mob)
    assert "A %s beam of light hits" % colour in said(ch)
    if hit is None:
        (paf,) = mine(mob, "prismatic spray")
        assert (paf.location, paf.modifier) == (merc.APPLY_SAVING_PETRI, 60)
        assert seen == [(mob, 50, "prismatic spray", merc.DAM_OTHER)]
    else:
        assert seen == [(mob, hit, "prismatic spray", merc.DAM_OTHER)]


def test_spire_of_flames(players, guard, monkeypatch, said):
    ch = players("Smspire", guild="elementalist")
    learned(monkeypatch, "spire of flames")
    mob = guard(ch)
    seen = blows(monkeypatch)
    pin_range(monkeypatch, lambda low, high: low)
    saves(monkeypatch, False)
    cast_on("spire of flames", ch, mob)
    assert seen == [(mob, int((100 + 10) * 1.2), "spire of flames", merc.DAM_FIRE)]


def test_worldbind_stops_commune(players, monkeypatch, said):
    ch = players("Smbind", guild="channeler")
    other = players("Smbound", guild="healer")
    saves(monkeypatch, False)
    cast_on("worldbind", ch, other)
    assert mine(other, "worldbind")[0].duration == 3
    assert "severs your ties to the spiritual world!" in said(other)
    other.do_commune("righteousness")
    assert "Your prayers go unanswered." in said(other)


def test_icy_shards_six_times(players, guard, monkeypatch, said):
    ch = players("Smshards", guild="elementalist")
    mob = guard(ch)
    seen = blows(monkeypatch)
    pin_range(monkeypatch, lambda low, high: low)
    saves(monkeypatch, False)
    cast_on("icy shards", ch, mob)
    dams = [dam for _v, dam, _dt, _k in seen]
    assert dams == [25, 20, 16, 13, 11, 9]


def test_sunray_by_the_sun(players, guard, monkeypatch, said):
    ch = players("Smsun", guild="druid")
    mob = guard(ch)
    seen = blows(monkeypatch)
    monkeypatch.setattr(handler_game.weather_info, "sunlight", merc.SUN_LIGHT)
    monkeypatch.setattr(handler_game.weather_info, "sky", merc.SKY_CLOUDLESS)
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FIELD)
    pin_range(monkeypatch, lambda low, high: high)
    cast_on("sunray", ch, mob)
    assert seen == [(mob, int(150 * 1.7), "sunray", merc.DAM_LIGHT)]
    assert mob.is_affected(AffectFlag.BLIND) and mine(mob, "sunray")[0].modifier == -6
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_INSIDE)
    cast_on("sunray", ch, mob)
    assert "You can't see the sun" in said(ch)


def test_conjure_fire_elemental_needs_a_target(players, said):
    ch = players("Smconjure", guild="elementalist")
    handler_magic.target_name = ""
    cast_on("conjure fire elemental", ch, None, kind=merc.TARGET_NONE)
    assert "You must provide a target for the fire elemental." in said(ch)
    handler_magic.target_name = "nobodyhere"
    cast_on("conjure fire elemental", ch, None, kind=merc.TARGET_NONE)
    assert "They aren't here." in said(ch)


def test_enlarge_and_reduce(players, said):
    ch = players("Smsize", guild="channeler")
    size = ch.size
    cast_on("enlarge", ch, ch)
    grow, frail = mine(ch, "enlarge")
    assert (grow.location, grow.modifier, frail.location, frail.modifier) == (SIZE, 1, DAM_MOD, 20)
    assert frail.packs["kbk"].aftype == AFT_INVIS and ch.size == size + 1
    assert "Your entire body and gear rapidly grow in size" in said(ch)
    cast_on("reduce", ch, ch)
    assert not ch.is_affected("enlarge") and ch.size == size and "You shrink down to your normal size." in said(ch)
    other = players("Smsized")
    other.size = merc.SIZE_MEDIUM
    cast_on("reduce", ch, other)
    assert "You can only use this spell on groupmates." in said(ch)


def test_soften(players, monkeypatch, said):
    ch = players("Smsoften", guild="channeler")
    learned(monkeypatch, "soften")
    other = players("Smsoftened")
    pin_range(monkeypatch, lambda low, high: low)
    cast_on("soften", ch, other)
    (paf,) = mine(other, "soften")
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_AC, 3000, 7)
    assert "Your skin softens around you." in said(other)


# --- part 3 -----------------------------------------------------------------------------


@pytest.mark.parametrize("name", ["shield of purity", "shield of redemption", "shield of justice", "shield of truth"])
def test_holy_shields(players, said, name):
    ch = players("Smholy", guild="paladin")
    cast_on(name, ch, ch)
    assert "You must be wearing a shield" in said(ch)
    shield = _item(ch, lambda t: t.wear_flags & WearFlag.SHIELD)
    ch.equip(shield, to_loc="off_hand")
    cast_on(name, ch, ch)
    (paf,) = mine(ch, name)
    assert (paf.duration, paf.packs["kbk"].aftype) == (6, AFT_COMMUNE)
    assert "Your god" in said(ch)
    cast_on("shield of purity", ch, ch)
    assert "Your god already guides your shield." in said(ch)


def test_water_breathing(players, said):
    ch = players("Smwater", guild="druid")
    other = players("Smwatered")
    cast_on("water breathing", ch, other)
    assert "You cannot commune this supplication on another." in said(ch)
    cast_on("water breathing", ch, ch)
    paf = mine(ch, "water breathing")[0]
    assert (paf.duration, paf.packs["kbk"].aftype) == (9, AFT_COMMUNE)
    assert "You feel able to breathe water as you would air." in said(ch)


def test_mana_disruption(players, monkeypatch, said):
    ch = players("Smdisrupt", guild="channeler")
    other = players("Smdisrupted")
    seen = blows(monkeypatch)
    handler_magic.target_name = "smdisrupted 100"
    cast_on("mana disruption", ch, None, kind=merc.TARGET_NONE)
    assert (ch.mana, other.mana) == (900, 925)
    assert seen == [(other, 75, "mana disruption", 20)]
    handler_magic.target_name = "smdisrupted"
    cast_on("mana disruption", ch, None, kind=merc.TARGET_NONE)
    assert "How much mana will you channel?" in said(ch)


def test_mana_shield(players, said):
    ch = players("Smmanashield", guild="channeler")
    cast_on("mana shield", ch, ch)
    assert mine(ch, "mana shield")[0].duration == 10 and "You use your mana as a shield" in said(ch)


def test_doublecast_casts_twice(players, monkeypatch, said):
    ch = players("Smdouble", guild="channeler")
    state = registry.module_of("kbk/lib/state.py")
    calls = []
    monkeypatch.setattr(state, "do", lambda who, command, argument="": calls.append((command, argument)))
    handler_magic.target_name = "'magic missile' bob armor self"
    cast_on("doublecast", ch, None, kind=merc.TARGET_NONE)
    assert calls == [("cast", "'magic missile' bob"), ("cast", "'armor' self")]
    handler_magic.target_name = "armor"
    cast_on("doublecast", ch, None, kind=merc.TARGET_NONE)
    assert "Cast the first spell on whom?" in said(ch)


@pytest.mark.parametrize("name, spell", [("group sanctuary", "sanctuary"), ("group recall", "word of recall")])
def test_group_spells(players, monkeypatch, name, spell):
    ch = players("Smgroup", guild="healer")
    friend = players("Smgrouped")
    friend.leader = ch.instance_id
    players("Smstranger")
    magic = registry.module_of("kbk/lib/magic.py")
    calls = []
    monkeypatch.setattr(magic, "cast_spell", lambda sn, level, c, vo, target: calls.append((sn, vo.name)))
    cast_on(name, ch, ch)
    assert sorted(calls) == sorted([(spell, "Smgroup"), (spell, "Smgrouped")])


def test_group_gate(players, monkeypatch, said):
    ch = players("Smgate", guild="healer")
    friend = players("Smgated")
    friend.leader = ch.instance_id
    far = players("Smfar")
    far.act &= ~PlrFlag.NOSUMMON
    here = ch.in_room
    temple = next(
        room
        for room in instance.rooms.values()
        if room is not here and not room.room_flags and not room.packs["kbk"].cabal and room.vnum not in guild_rooms()
    )
    far.in_room.get(far)
    temple.put(far)
    saves(monkeypatch, False)
    handler_magic.target_name = "smfar"
    cast_on("group gate", ch, None, kind=merc.TARGET_NONE)
    assert ch.in_room is temple and friend.in_room is temple
    assert "massive tear in space explodes into the room and consumes you!" in said(friend)


def test_coalesce_resistance(players, said):
    ch = players("Smcoalesce", guild="healer")
    cast_on("coalesce resistance", ch, ch)
    assert len(mine(ch, "coalesce resistance")) == 8
    assert ch.res_flags & (ImmFlag.FIRE | ImmFlag.MAGIC | ImmFlag.WEAPON)
    assert "your god grants you their favor" in said(ch)


def test_bulwark_of_blades(players, said):
    ch = players("Smbulwark", guild="healer")
    cast_on("bulwark of blades", ch, ch)
    assert mine(ch, "bulwark of blades")[0].duration == 6
    assert "Blades fade into existence" in said(ch)


def test_divine_transferrance(players, said):
    ch = players("Smbond", guild="healer")
    other = players("Smbonded")
    cast_on("divine transferrance", ch, other)
    (given,) = mine(other, "divine transferrer")
    assert (given.duration, given.packs["kbk"].owner_name, given.packs["kbk"].name) == (
        5,
        "Smbond",
        "divine transferrance",
    )
    assert mine(ch, "divine transferree")[0].packs["kbk"].owner_name == "Smbonded"
    assert mine(ch, "divine transferrance timer")[0].duration == 10
    cast_on("divine transferrance", ch, other)
    assert "You are unable to form a bond yet." in said(ch)


def test_bastion_of_elements(players, said):
    ch = players("Smbastion", guild="elementalist")
    other = players("Smbastioned")
    other.affect_add(handler_game.AFFECT_DATA(type="shield of wind", duration=5))
    cast_on("bastion of elements", ch, other)
    assert mine(other, "bastion of elements")[0].modifier == -18
    for sn in ("shield of flames", "shield of frost", "shield of lightning", "shield of dust", "shield of bubbles"):
        assert mine(other, sn)[0].duration == 8, sn
    assert "Smbastioned is already surrounded by a shield of wind." in said(ch)
    assert other.check_immune(merc.DAM_FIRE) == merc.IS_IMMUNE


def test_maelstrom_makes_the_elements_hurt(players, monkeypatch, said):
    ch = players("Smmaelstrom", guild="elementalist")
    other = players("Smmaelstromed")
    other.res_flags |= ImmFlag.FIRE
    saves(monkeypatch, False)
    cast_on("maelstrom", ch, other)
    assert mine(other, "maelstrom")[0].packs["kbk"].aftype == AFT_MALADY
    assert other.check_immune(merc.DAM_FIRE) == merc.IS_VULNERABLE
    assert other.check_immune(merc.DAM_SLASH) == merc.IS_NORMAL


def test_shatter_armor(players, monkeypatch, said):
    ch = players("Smshatter", guild="channeler")
    other = players("Smshattered")
    other.armor = [-200, -200, -200, -200]
    seen = blows(monkeypatch)
    saves(monkeypatch, False)
    cast_on("shatter armor", ch, other)
    shattered = mine(other, "shatter armor")[0].modifier
    assert shattered > 0 and seen == [(other, shattered // 4, "the shattered armor fragments", merc.DAM_PIERCE)]


def test_hurricane_blows_out_the_others(players, monkeypatch, said):
    ch = players("Smhurricane", guild="elementalist")
    victim = players("Smhurricaned")
    other = players("Smblown")
    seen = blows(monkeypatch)
    here = ch.in_room
    door = next(
        door
        for door, ex in enumerate(here.exit)
        if ex is not None and ex.to_room and not ex.exit_info & ExitFlag.CLOSED and other.can_see_room(ex.to_room)
    )
    pin_range(monkeypatch, lambda low, high: door if (low, high) == (0, 5) else low)
    cast_on("hurricane", ch, victim)
    assert seen == [(victim, 100, "hurricane", 22)]
    assert other.in_room is not here and victim.in_room is here
    assert "You are violently blown out of the room by the billowing winds!" in said(other)


def test_vorpal_bolt_burns_the_arms(players, monkeypatch, said):
    ch = players("Smvorpal", guild="channeler")
    other = players("Smvorpaled")
    seen = blows(monkeypatch)
    pin_range(monkeypatch, lambda low, high: 2 if (low, high) == (0, 3) else low)
    cast_on("vorpal bolt", ch, other)
    assert seen == [(other, 200, "vorpal bolt", merc.DAM_LIGHTNING)]
    hit, strength = mine(other, "vorpal bolt arm")
    assert (hit.location, strength.location, strength.modifier) == (merc.APPLY_HITROLL, merc.APPLY_STR, -6)
    assert "You yell out in agony as the bolt penetrates through your arms!" in said(other)


def test_ward_of_magnetism(players, said):
    ch = players("Smward", guild="elementalist")
    cast_on("ward of magnetism", ch, ch)
    assert mine(ch, "ward of magnetism")[0].duration == 10 and "a strange pull" in said(ch)


# --- commune.c ---------------------------------------------------------------------------


def test_healing_sleep(players, said):
    ch = players("Smsleep", guild="healer")
    other = players("Smslept")
    cast_on("healing sleep", ch, other)
    assert "You may only commune this supplication on group members." in said(ch)
    other.leader = ch.instance_id
    cast_on("healing sleep", ch, other)
    assert other.position == merc.POS_SLEEPING and other.is_affected(AffectFlag.SLEEP)
    assert "puts you into a deep healing sleep." in said(other)


def test_righteousness(players, said):
    ch = players("Smright", guild="paladin")
    cast_on("righteousness", ch, ch)
    assert ch.imm_flags & ImmFlag.HOLY and mine(ch, "righteousness")[0].duration == 8
    assert "You feel righteous." in said(ch)
    cast_on("righteousness", ch, ch)
    assert "You're already feeling righteous." in said(ch)


def test_blade_barrier(players, guard, monkeypatch, said):
    ch = players("Smblades", guild="healer")
    mob = guard(ch)
    seen = blows(monkeypatch)
    pin_range(monkeypatch, lambda low, high: low)
    saves(monkeypatch, *([False] * 4))
    cast_on("blade barrier", ch, mob)
    assert [dam for _v, dam, _dt, _k in seen] == [50, 42, 35, 29, 24]
    assert "Your blade barrier fades away." in said(ch)


def test_commune_a_supplication(players, said):
    ch = players("Smpriest", guild="paladin")
    ch.learned["righteousness"] = 100
    ch.do_commune("righteousness")
    out = said(ch)
    assert "You close your eyes and concentrate for a moment." in out and "You feel righteous." in out
    assert ch.is_affected("righteousness") and ch.mana < 1000


def test_commune_is_for_priests_and_supplications(players, said):
    caster = players("Smcaster", guild="channeler")
    caster.do_commune("righteousness")
    assert "You aren't in touch well enough with the gods to commune prayers." in said(caster)
    ch = players("Smpriest", guild="paladin")
    ch.do_commune("")
    assert "Commune which what where?" in said(ch)
    ch.do_commune("righteousness")
    assert "You don't know any prayers of that name." in said(ch)
    ch.learned["psionic blast"] = 100
    ch.do_commune("psionic blast")
    assert "You can't commune that." in said(ch)


def test_supplications(players, said):
    ch = players("Smsupps", guild="healer")
    ch.learned["blade barrier"] = 100
    ch.learned["healing sleep"] = 100
    ch.do_supps("")
    out = said(ch)
    assert "Level 37: blade barrier" in out and "Level 45: healing sleep" in out
    caster = players("Smnosupps", guild="channeler")
    caster.do_supps("")
    assert "Your class knows no prayers." in said(caster)
