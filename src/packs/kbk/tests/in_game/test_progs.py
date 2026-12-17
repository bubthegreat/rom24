"""KBK's object, mob and room progs (iprog.c, mprog.c, rprog.c) in a running game."""

import pytest
from helpers import _room, corpse_in_room, pin_range, run, spawn_item, spawn_mob

from rom24 import const, fight, handler_game, instance, merc, prog_triggers
from rom24.flags import AffectFlag, ExitFlag, ImmFlag, RoomFlag

CITYGUARD = 3060


@pytest.fixture
def ch(players):
    ch = players("Kbkprogs")
    ch.alignment = 1000
    return ch


@pytest.fixture
def foe(ch):
    mob = spawn_mob(CITYGUARD, ch.in_room)
    mob.hit = mob.max_hit = 30000
    yield mob
    if mob.instance_id in instance.characters:
        mob.extract(True)


@pytest.fixture
def item(ch):
    """item(vnum, slot=None): one on ch, worn in that slot (a brand is worn as a float)."""
    made = []

    def make(vnum, slot=None):
        obj = spawn_item(vnum, ch)
        if slot:
            ch.raw_equip(obj, slot)
        made.append(obj)
        return obj

    yield make
    for obj in made:
        if obj.instance_id in instance.items:
            obj.extract()


def rolls(monkeypatch, *values, default=50):
    """Each draw (number_range or number_percent) takes the next value; then default."""
    queue = list(values)
    pin_range(monkeypatch, lambda a, b: queue.pop(0) if queue else default)
    return queue


def fight_round(ch, foe):
    ch.fighting, foe.fighting = foe, ch
    ch.position = foe.position = merc.POS_FIGHTING
    for number in ch.inventory[:]:
        if number in instance.items:
            prog_triggers.fire_object("fight", instance.items[number], ch)


def text(ch):
    said = "".join(ch.captured)
    ch.captured.clear()
    return said


# --- the shared golden weapon ------------------------------------------------------


def test_a_golden_weapon_heals(ch, foe, item, monkeypatch):
    for vnum in (9, 4503, 4512):
        assert ("object fight", vnum) in prog_triggers.PROGS.table
    sword = item(4503, "main_hand")
    ch.hit = 100
    rolls(monkeypatch, 7)
    fight_round(ch, foe)
    assert ch.hit == 175 and "Your body warms as your weapon heals you!" in text(ch)
    rolls(monkeypatch, 8)
    fight_round(ch, foe)
    assert ch.hit == 175 and sword.equipped_to


@pytest.mark.parametrize("slot", ["main_hand", "dual_wield"])
def test_a_cabal_leaders_golden_weapon_casts_from_either_hand(ch, foe, item, monkeypatch, slot):
    """KBK iprog.c 553-554: get_eq_char WEAR_WIELD or WEAR_DUAL_WIELD."""
    from rom24 import api

    ch.packs["kbk"].induct = api.pack_module("kbk/lib/cabals_helpers.py").CABAL_LEADER
    item(4503, slot)
    rolls(monkeypatch, 50, 3, 1)  # no healing, then under 4, then the second spell
    fight_round(ch, foe)
    assert "You feel a surge of power as your divine might pulses through your body!" in text(ch)


# --- the tattoos (limbo) -------------------------------------------------------------


def test_detlefs_tattoo_heals_and_enrages(ch, item):
    tattoo = item(57)
    assert run(ch, "invoke tattoo") == "You're not wearing that.\n"
    ch.raw_equip(tattoo, "float")
    ch.hit = 10
    hitroll, damroll = ch.hitroll, ch.damroll
    said = run(ch, "invoke tattoo")
    assert "Your tattoo of the damned blunt glows blue." in said and "You feel MUCH better." in said
    assert ch.hit == min(10 + 50 * 16, ch.max_hit)
    assert "Your pulse races fiercely as you burn with raging fury!" in said
    assert (ch.hitroll, ch.damroll) == (hitroll + 16, damroll + 16) and ch.is_affected("phat blunt")
    assert run(ch, "invoke tattoo") == "You cannot smoke phat blunt too much!\n"


def test_invoke_needs_an_invoke_prog(ch, item):
    assert run(ch, "invoke") == "Invoke what?\n"
    item(4503, "main_hand")
    assert run(ch, "invoke sword") == "You can't invoke that.\n"


def test_kats_tattoo_calls_the_banshee(ch, foe, item, monkeypatch):
    item(52, "float")
    rolls(monkeypatch, 95, 100, 100, 100, 50)
    ch.hit = 500
    fight_round(ch, foe)
    said = text(ch)
    assert "A pale banshee fades into existence and enters your body." in said
    assert said.count("Your death coil") == 3 and ch.hit == 450
    rolls(monkeypatch, 50, 97, 60)
    fight_round(ch, foe)
    assert "You feel a sinister force taking you over." in text(ch)
    assert foe.is_affected("plague") and foe.is_affected("poison") and foe.is_affected("haunting")


def test_a_named_blow_asks_no_safety(ch, players, item, monkeypatch):
    """KBK fight.c damage_newer 1486: is_safe only when the blow has no noun.
    The banshee's three "death coil" (iprog.c 984-986) hurt even a newbie."""
    newbie = players("Kbkcoiled")
    newbie.packs["kbk"].newbie, newbie.hit, newbie.max_hit = True, 30000, 30000
    assert fight.is_safe(ch, newbie)
    item(52, "float")
    rolls(monkeypatch, 95, 100, 100, 100, 50)
    fight_round(ch, newbie)
    assert newbie.hit < 30000 and "death coil" in text(ch)


def test_daedelexs_tattoo_hastes_and_blinds(ch, foe, item, monkeypatch):
    item(60, "float")
    said = run(ch, "invoke tattoo")
    assert "keep that in your pants!" in said and ch.is_affected(AffectFlag.HASTE)
    assert run(ch, "invoke tattoo") == "Even Daedelex can't make you any faster!\n"
    rolls(monkeypatch, 95)
    fight_round(ch, foe)
    assert "appears to be blinded." in text(ch) and foe.is_affected(AffectFlag.BLIND)


def test_ormthraks_tattoo_embraces_in_darkness(ch, foe, item, monkeypatch):
    item(41, "float")
    ch.fighting = None
    assert run(ch, "invoke fist") == "Who do you wish to invoke upon?\n"
    assert run(ch, "invoke fist nobody") == "They aren't here.\n"
    assert run(ch, "invoke fist self") == "You cannot invoke that upon yourself.\n"
    said = run(ch, "invoke fist guard")
    assert "You call the power of your lord, Ormthrak, upon" in said
    assert foe.is_affected("shadowstrike") and ch.is_affected("dark embrace") and ch.wait == 24
    assert run(ch, "invoke fist guard") == "You cannot call upon the power of your lord so soon.\n"


def test_zornaths_tattoo_gathers_its_power(ch, foe, item, monkeypatch):
    item(42, "float")
    damroll = ch.damroll
    rolls(monkeypatch, 1)
    fight_round(ch, foe)
    assert "Your body begins shimmering softly" in text(ch) and ch.damroll == damroll + 4
    rolls(monkeypatch, 1)
    fight_round(ch, foe)
    assert "Your body glows softly" in text(ch) and ch.damroll == damroll + 8
    rolls(monkeypatch, 100, 60)
    fight_round(ch, foe)
    assert "The energy stored within you unleashes itself" in text(ch)
    assert not ch.is_affected("omnipotent wrath") and ch.damroll == damroll


def test_tracerahs_tattoo_confuses(ch, foe, item, monkeypatch):
    item(59, "float")
    rolls(monkeypatch, 97)
    fight_round(ch, foe)
    assert "An expression of panic overcomes" in text(ch) and foe.is_affected("confuse")


# --- the Obsidian Palace -----------------------------------------------------------------


def test_infinity_heals_in_a_fight(ch, foe, item, monkeypatch):
    item(28025, "main_hand")
    ch.hit = 100
    rolls(monkeypatch, 50, 39, 5)  # good foe: no reproach; then a fight roll, then infchance 5
    foe.alignment = 1000
    fight_round(ch, foe)
    assert "A warm feeling fills your body." in text(ch) and ch.hit == 225


def test_infinity_frees_its_wielder_and_reproaches(ch, foe, item, monkeypatch):
    item(28025, "main_hand")
    ch.affect_add(handler_game.AFFECT_DATA(type="hold person", duration=3))
    foe.alignment = 0
    rolls(monkeypatch, 4)
    fight_round(ch, foe)
    said = text(ch)
    assert "Paralyse my wielder? I think not." in said and not ch.is_affected("hold person")
    assert "Wouldn't you rather be fighting evil?" in said


def test_infinity_shortens_its_wielders_lag(ch, item, monkeypatch):
    item(28025, "main_hand")
    ch.wait = 40
    rolls(monkeypatch, 49)
    prog_triggers.fire_pulses(False)
    assert ch.wait == merc.PULSE_VIOLENCE


def test_infinity_strikes_at_evil_where_it_arrives(ch, item, monkeypatch):
    item(28025, "main_hand")
    vnum = _quiet_room()
    evil = spawn_mob(CITYGUARD, _room(vnum))
    evil.alignment = -1000
    rolls(monkeypatch, 61)
    hit = []
    monkeypatch.setattr(fight, "multi_hit", lambda a, b, dt: hit.append((a, b)))
    _walk_into(ch, vnum)
    evil.extract(True)
    assert "calls out to you to strike a blow against evil!" in text(ch) and hit == [(ch, evil)]


def test_a_palace_key_takes_all_on(ch, players, item):
    other = players("Kbkfriend")
    hall = _room(28009)
    for person in (ch, other):
        person.in_room.get(person)
        hall.put(person)
    key = spawn_item(28000, hall)
    natives = [instance.characters[number] for number in hall.people if instance.characters[number].is_npc()]
    run(ch, "get soul")
    for mob in natives:  # Be'lal went too: back to his hall
        mob.in_room.get(mob)
        hall.put(mob)
    assert ch.in_room.vnum == 28010 and other.in_room.vnum == 28010
    assert "You scramble onto the platform" in text(other)
    assert key.instance_id not in instance.items


def test_the_arch_dukes_swords(ch, foe, item, monkeypatch):
    sword = item(28010, "main_hand")
    rolls(monkeypatch, 10, 100)
    fight_round(ch, foe)
    assert "deep into" in text(ch) and foe.hit < 30000
    ch.get(sword)
    item(28018, "main_hand")
    ch.hit = 100
    rolls(monkeypatch, 15, 100)
    fight_round(ch, foe)
    assert "siphons the life from" in text(ch)


def test_the_princes_blade_changes_form(ch, item, monkeypatch):
    blade = item(28026)
    run(ch, "say My vengeance is inexorable")
    assert blade.value[0] == "dagger" and blade.short_descr == "the flaming talon of the Obsidian Prince"
    assert "twists and contorts into a talon!" in text(ch)
    blade.value[0] = "staff"
    run(ch, "say my vengeance is inexorable!")
    assert blade.value[0] == "exotic" and "deadly weapon" in text(ch)


def test_the_princes_crown(ch, foe, item, monkeypatch):
    item(28027, "head")
    ch.hit = 100
    rolls(monkeypatch, 79, 14)
    fight_round(ch, foe)
    assert "blood red light" in text(ch) and ch.hit == 225
    ch.raw_equip(spawn_item(28026, ch), "main_hand")
    rolls(monkeypatch, 75)
    run(ch, "say Suffer!")
    assert "Your wrath crushes" in text(ch) and foe.is_affected("stun") and foe.position == merc.POS_SLEEPING


def test_the_gloves_the_talon_and_the_bracer(ch, foe, item, monkeypatch):
    item(28014, "hands")
    ch.mana = 10
    rolls(monkeypatch, 91, 80, 60)  # UMIN rolls again when the sum is under the maximum (iprog.c 1334)
    fight_round(ch, foe)
    assert "a surge of mental strength!" in text(ch) and ch.mana == 70


def test_the_belt_of_the_fire_demon(ch, foe, item, monkeypatch):
    item(28016, "waist")
    rolls(monkeypatch, 5, 200, 100)
    fight_round(ch, foe)
    assert "inferno roars out of" in text(ch) and foe.hit < 30000


def test_the_devil_shield_devours_a_weapon(ch, foe, item, monkeypatch):
    item(28028, "off_hand")
    weapon = spawn_item(3022, foe)
    foe.raw_equip(weapon, "main_hand")
    weapon.level = 10
    rolls(monkeypatch, 95, 50, 4)
    fight_round(ch, foe)
    assert "shifts into a gaping maw and devours" in text(ch) and weapon.instance_id not in instance.items


def test_elthian_sends_the_brave_on(ch):
    hall = _room(28008)
    elthian = next(instance.characters[number] for number in hall.people if instance.characters[number].is_npc())
    ch.in_room.get(ch)
    hall.put(ch)
    prog_triggers.fire_greet(elthian, ch, hall)
    assert "Greetings, Kbkprogs." in text(ch)
    ch.packs["kbk"].ghost_timer = 5
    run(ch, "say yes")
    assert ch.in_room.vnum == 28009 and ch.packs["kbk"].ghost_timer == 0  # KBK mprog.c 477: ch->ghost = 0


def test_the_obsidian_prince_escapes(ch):
    ch.in_room.get(ch)
    _room(_quiet_room()).put(ch)
    prince = spawn_mob(28011, ch.in_room)
    crown = spawn_item(28027, prince)
    prince.hit = 1
    fight.damage(ch, prince, 100, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    said = text(ch)
    assert prince.instance_id not in instance.characters
    assert crown.in_living is ch and ch.in_room.vnum == 3005
    assert "Upon the Throne of the Obsidian Prince you find the Obsidian Prince's items of power!" in said
    assert "You step through the shimmering portal" in said


# --- the skills' objects and mobs -----------------------------------------------------------


def test_a_rangers_staff_heals(ch, foe, item, monkeypatch):
    item(2963, "main_hand")
    ch.hit = 100
    rolls(monkeypatch, 7)
    fight_round(ch, foe)
    assert "Your ranger's staff glows blue!" in text(ch) and ch.hit == 175


def test_the_warriors_boots_teach_march(ch):
    ch.level = 60
    boots = spawn_item(2966, ch)
    run(ch, "wear boots")
    assert ch.learned["march"] == 100 and "insight into the March skill" in text(ch)
    run(ch, "remove boots")
    assert ch.learned["march"] == -2 and "You lose your ability to March!" in text(ch)
    boots.extract()


def test_victory_takes_the_form_called(ch):
    ch.level = 60
    weapon = spawn_item(2999, ch)
    run(ch, "wield victory")
    assert "empowered by the spirit of Victory" in text(ch)
    run(ch, "say Victory to the axe!")
    assert weapon.value[0] == "axe" and weapon.condition == 92 and weapon.weight == 11
    assert "has taken the form of an axe!" in text(ch)
    run(ch, "remove victory")
    assert "The spirit of Victory leaves you" in text(ch)
    weapon.extract()


def test_the_warriors_plate_and_gauntlets_at_a_tick(ch, item, monkeypatch):
    item(2968, "body")
    item(2967, "hands")
    rolls(monkeypatch, 29, 29, 2)
    prog_triggers.fire_pulses(False)
    assert not ch.is_affected("valiant wrath")
    prog_triggers.fire_pulses(True)
    assert ch.is_affected("valiant wrath") and ch.is_affected("spiderhands")
    run(ch, "remove gauntlets")
    assert not ch.is_affected("spiderhands") and "your weapon is freed" in text(ch)
    run(ch, "remove chest")
    assert not ch.is_affected("valiant wrath")


@pytest.fixture
def lich(ch):
    ch.race = const.race_table["lich"]
    return ch


def test_a_phylactery_is_for_a_lich_who_holds_it(ch, item):
    stone = item(2988)
    assert run(ch, "invoke phylactery") == "You're not wearing that.\n"
    ch.raw_equip(stone, "held")
    assert run(ch, "invoke phylactery") == "The purpose of this phylactery escapes you.\n"


def test_the_amethyst_heals_and_wears(lich, item):
    stone = item(2988, "held")
    stone.condition = 2
    lich.hit = 10
    said = run(lich, "invoke phylactery")
    assert "You raise" in said and lich.hit >= 860 and stone.condition == 1 and lich.wait == 24
    lich.wait = 0
    said = run(lich, "invoke phylactery")
    assert "crumbles into dust in your hands" in said and stone.instance_id not in instance.items


def test_the_sights_resistances_and_shields(lich, item):
    for vnum, check in (
        (2980, lambda: lich.res_flags & ImmFlag.COLD),
        (2992, lambda: lich.is_affected(AffectFlag.DETECT_HIDDEN)),
        (2974, lambda: lich.imm_flags & ImmFlag.HOLY),
        (2975, lambda: lich.is_affected("stone skin")),
        (2990, lambda: lich.is_affected("giant strength")),
        (2998, lambda: lich.is_affected("soul channel")),
        (2977, lambda: lich.is_affected("shield of dust")),
    ):
        stone = item(vnum, "held")
        run(lich, "invoke phylactery")
        assert check(), vnum
        lich.get(stone)
        stone.extract()
    said = run(lich, "affects")
    assert "soul channel" in said


def test_the_black_diamond_channels_more_each_time(lich, item):
    stone = item(2998, "held")
    stone.condition = 10
    run(lich, "invoke phylactery")
    run(lich, "invoke phylactery")
    run(lich, "invoke phylactery")
    af = next(af for af in lich.affected if af.type == "soul channel")
    assert (af.level, af.modifier) == (3, -48)


def test_the_bloodstone_rots_a_foe(lich, foe, item, monkeypatch):
    item(2973, "held")
    monkeypatch.setattr(fight, "multi_hit", lambda a, b, dt: None)
    assert run(lich, "invoke phylactery") == "Invoke it upon who?\n"
    run(lich, "invoke phylactery guard")
    assert foe.is_affected("rot")


def test_the_rainbow_moonstone_banishes_a_servitor(lich, item):
    item(2997, "held")
    zombie = spawn_mob(2901, lich.in_room)
    assert "only be invoked on servitors" in run(lich, "invoke phylactery zombie")
    zombie.master = lich.instance_id
    said = run(lich, "invoke phylactery zombie")
    assert "is blown away into particles!" in said and zombie.instance_id not in instance.characters


def test_the_black_sapphire_curses_the_area(lich, players, item, monkeypatch):
    other = players("Kbkcursed", level=10)

    class Playing:
        def __init__(self, character):
            self.character = character

        def is_connected(self, state):
            return True

    monkeypatch.setattr(merc, "descriptor_list", [Playing(lich), Playing(other)])
    item(2969, "held")
    run(lich, "invoke phylactery")
    assert other.is_affected(AffectFlag.CURSE) and "You feel unclean." in text(other)
    assert not lich.is_affected(AffectFlag.CURSE)


def test_the_animated_armor_rescues_its_master(ch, foe, monkeypatch):
    armor = spawn_mob(2917, ch.in_room)
    armor.master = ch.instance_id
    foe.fighting, ch.fighting = ch, foe
    armor.fighting, armor.position = foe, merc.POS_FIGHTING
    rescued = []
    monkeypatch.setattr(
        "rom24.interp.cmd_table",
        {**__import__("rom24.interp", fromlist=["cmd_table"]).cmd_table},
    )
    from rom24 import interp

    real = interp.cmd_table["rescue"]
    monkeypatch.setitem(
        interp.cmd_table, "rescue", type(real)("rescue", lambda who, arg: rescued.append((who, arg)), 0, 0, 0, 0)
    )
    rolls(monkeypatch, 49, 3)
    prog_triggers.fire_fight(armor, foe)
    assert rescued == [(armor, "Kbkprogs")] and "Begone!" in text(ch)
    armor.extract(True)


def test_the_animated_weapon_strikes_as_its_kind(ch, foe, monkeypatch):
    weapon = spawn_mob(2918, ch.in_room)
    weapon.material, weapon.damroll = "axe", 10
    weapon.master, weapon.affected_by = (
        ch.instance_id,
        weapon.affected_by | AffectFlag.CHARM,
    )  # KBK is_safe: mobs fight mobs only so
    weapon.fighting, weapon.position = foe, merc.POS_FIGHTING
    rolls(monkeypatch, 75, default=5)
    prog_triggers.fire_fight(weapon, foe)
    assert foe.is_affected("critical strike") and foe.hit < 30000
    weapon.extract(True)


def test_a_mob_fight_prog_runs_each_round(ch, foe, monkeypatch):
    heard = []
    monkeypatch.setitem(
        prog_triggers.PROGS.table, ("fight", CITYGUARD), [(None, lambda ctx: heard.append((ctx.mob, ctx.victim)))]
    )
    foe.fighting, foe.position = ch, merc.POS_FIGHTING
    ch.fighting, ch.position = foe, merc.POS_FIGHTING
    monkeypatch.setattr(fight, "multi_hit", lambda a, b, dt: None)
    fight.violence_update()
    assert heard == [(foe, ch)]
    foe.wait = 5
    fight.violence_update()
    assert heard == [(foe, ch)]


# --- the rooms --------------------------------------------------------------------------------


def _quiet_room():
    """A room where nobody is, one may fight, and an open way leads in."""
    for room in instance.rooms.values():
        if room.people or room.room_flags & (RoomFlag.SAFE | RoomFlag.LAW) or room.vnum in prog_triggers_rooms():
            continue
        for door, pexit in enumerate(room.exit):
            if pexit is None or pexit.to_room is None or pexit.exit_info & ExitFlag.CLOSED:
                continue
            back = instance.rooms[pexit.to_room].exit[merc.rev_dir[door]]
            if back is not None and back.to_room == room.instance_id and not back.exit_info & ExitFlag.CLOSED:
                return room.vnum
    raise AssertionError("no quiet room")


def prog_triggers_rooms():
    return {vnum for key, vnum in prog_triggers.PROGS.table if key == "entry"}


def _walk_into(ch, vnum):
    """Put ch next to the room and walk it in."""
    room = _room(vnum)
    for door, pexit in enumerate(room.exit):
        if pexit is None or pexit.to_room is None:
            continue
        back = instance.rooms[pexit.to_room].exit[merc.rev_dir[door]]
        if back is not None and back.to_room == room.instance_id and not back.exit_info & ExitFlag.CLOSED:
            ch.in_room.get(ch)
            instance.rooms[pexit.to_room].put(ch)
            text(ch)
            run(ch, merc.dir_name[merc.rev_dir[door]])
            return
    raise AssertionError("no open way into %d" % vnum)


def test_the_noon_door(ch, monkeypatch):
    door = _room(31050).exit[merc.DIR_NORTH]
    monkeypatch.setattr(handler_game.time_info, "hour", 11)
    _walk_into(ch, 31050)
    assert "opens only when the sun stands at its highest" in text(ch) and door.exit_info & ExitFlag.CLOSED
    monkeypatch.setattr(handler_game.time_info, "hour", 12)
    _walk_into(ch, 31050)
    assert "the noon light pours through" in text(ch) and not door.exit_info & ExitFlag.CLOSED
    door.exit_info |= ExitFlag.CLOSED


def test_the_secret_switch(ch, monkeypatch):
    down = _room(31046).exit[merc.DIR_DOWN]
    _walk_into(ch, 31039)
    assert "a sealed way, opening at last" in text(ch)
    assert not down.exit_info & (ExitFlag.CLOSED | ExitFlag.LOCKED)
    down.exit_info |= ExitFlag.CLOSED | ExitFlag.LOCKED
    _room(31047).exit[merc.DIR_UP].exit_info |= ExitFlag.CLOSED | ExitFlag.LOCKED


def test_the_threshold_leads_by_the_hour(ch, monkeypatch):
    monkeypatch.setattr(handler_game.time_info, "hour", 1)
    _walk_into(ch, 31068)
    assert "a cold vault of wheeling stars" in text(ch)
    assert _room(31068).exit[merc.DIR_NORTH].to_room_vnum == 31069
    monkeypatch.setattr(handler_game.time_info, "hour", 22)
    _walk_into(ch, 31068)
    assert _room(31068).exit[merc.DIR_NORTH].to_room_vnum == 31075


def test_the_falls_of_esiraen(ch):
    room = _room(27517)
    ch.packs["kbk"].newbie = True
    ch.in_room.get(ch)
    room.put(ch)  # KBK char_to_room runs the room's entry prog (hooks/remainder_handler.py)
    assert text(ch) == "" and ch.in_room is room  # KBK rprog.c 92: isNewbie
    ch.packs["kbk"].newbie = False
    room.get(ch)
    room.put(ch)
    assert "fallen from impossible heights" in text(ch)
    assert ch.packs["kbk"].ghost_timer == 8 and ch.in_room is _room(
        3054
    )  # KBK raw_kill_new: a short ghost at its recall
    corpse_in_room(room).extract()
    ch.packs["kbk"].ghost_timer, ch.level, ch.trust = 0, merc.LEVEL_IMMORTAL, merc.LEVEL_IMMORTAL
    ch.in_room.get(ch)
    room.put(ch)
    assert text(ch) == "" and ch.in_room is room


def test_who_falls_looks_once(ch):
    """KBK rprog.c 100: raw_kill_new's fLook is FALSE here, because the walk
    that led under the falls looks about by itself."""
    ch.packs["kbk"].newbie = False
    ch.affected_by |= AffectFlag.FLYING
    _walk_into(ch, 27515)
    text(ch)
    run(ch, "down")
    assert ch.in_room is _room(3054)
    assert text(ch).count(_room(3054).name) == 1
    corpse_in_room(_room(27517)).extract()


def test_a_death_by_raw_kill_is_told_to_the_immortals(ch, foe, monkeypatch):
    """KBK fight.c raw_kill_new 4139-4150: "X died to Y at Z [room N]", for a
    mob and for a player, by one's true name."""
    from rom24 import api
    from rom24.flags import WizFlag

    heard = []
    monkeypatch.setattr(handler_game, "wiznet", lambda line, *rest: heard.append((line, rest[2])))
    raw_kill = api.pack_module("kbk/lib/fight.py").raw_kill
    room = ch.in_room
    where = "at %s [[room %d]]" % (room.name, room.vnum)
    raw_kill(ch, foe)
    assert ("%s died to Kbkprogs %s" % (foe.short_descr, where), WizFlag.MOBDEATHS) in heard
    corpse_in_room(room).extract()
    heard.clear()
    ch.true_name, ch.name = ch.name, "cloaked figure"
    raw_kill(ch, ch)
    assert ("Kbkprogs died to Kbkprogs %s" % where, WizFlag.DEATHS) in heard
    corpse_in_room(room).extract()


def test_a_prog_affect_is_owned_by_ones_true_name(ch, foe, item, monkeypatch):
    """KBK iprog.c 1007-1026: ch->original_name, so the owner is found while
    cloaked too."""
    ch.true_name, ch.name = ch.name, "cloaked figure"
    obj = item(52, "float")
    ch.fighting, foe.fighting = foe, ch
    monkeypatch.setattr("rom24.game_utils.number_percent", lambda: 97)
    prog_triggers.fire_object("fight", obj, ch)
    owned = {af.type: af.packs["kbk"].owner_name for af in foe.affected if af.type in ("plague", "poison", "haunting")}
    assert owned == dict.fromkeys(("plague", "poison", "haunting"), "Kbkprogs")
    ch.fighting = foe.fighting = None


def test_a_prog_affect_keeps_kbks_fields_in_its_section(players):
    """lib/sys_handler.init_affect: KBK's fields go where `affects` and the
    player file read them, the affect's KBK section (sections.py Affect)."""
    from rom24 import api

    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = players("Progaffect")
    ch.affect_add(handler.init_affect("armor", duration=5, aftype=2, name="strange", owner="Someone", msg="glows"))
    [af] = ch.affected
    held = af.packs["kbk"]
    assert (held.aftype, held.name, held.owner_name, held.affect_list_msg) == (2, "strange", "Someone", "glows")
