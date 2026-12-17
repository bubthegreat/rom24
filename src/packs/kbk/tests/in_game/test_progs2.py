"""The progs of KBK's later areas (KBK iprog.c, mprog.c), and KBK's brand and
strap places to wear things, in a running game."""

import pytest
from helpers import pin_range, run, spawn_item, spawn_mob

from rom24 import api, const, fight, handler_game, instance, loading, merc, prog_triggers
from rom24.flags import AffectFlag

CITYGUARD = 3060
NAMES = """
remove_prog_crystal_tiara wear_prog_crystal_tiara remove_prog_ring_wizardry wear_prog_ring_wizardry
remove_prog_gauntlets_striking wear_prog_gauntlets_striking fight_prog_gauntlets_striking fight_prog_etched_pendant
give_prog_cabal_item fight_prog_cure_critical fight_prog_arcana_sword fight_prog_hair_bracelet fight_prog_blood_bracelet
fight_prog_shredded_wings invoke_prog_deathwalk_statue fight_prog_seraphim_axe fight_prog_orb_dominion
fight_prog_clock_tattoo fight_prog_earthsplitter fight_prog_dispel_shield speech_prog_jade_orb wear_prog_stone_skin
remove_prog_stone_skin wear_prog_quest_reward_channeler_helm wear_prog_quest_reward_channeler_robe
wear_prog_quest_reward_channeler_neck remove_prog_quest_reward_channeler_helm remove_prog_quest_reward_channeler_robe
remove_prog_quest_reward_channeler_neck invoke_prog_quest_reward_channeler_ankh wear_prog_quest_reward_thief_belt
remove_prog_quest_reward_thief_belt wear_prog_quest_reward_thief_boots remove_prog_quest_reward_thief_boots
wear_prog_quest_reward_thief_robe pulse_prog_quest_reward_thief_robe remove_prog_quest_reward_thief_robe
wear_prog_quest_reward_healer_ring remove_prog_quest_reward_healer_ring wear_prog_quest_reward_healer_bracelet
remove_prog_quest_reward_healer_bracelet wear_prog_quest_reward_healer_sleeves remove_prog_quest_reward_healer_sleeves
invoke_prog_quest_reward_healer_statue wear_prog_quest_reward_elementalist_neck remove_prog_quest_reward_elementalist_neck
wear_prog_quest_reward_elementalist_belt remove_prog_quest_reward_elementalist_belt
wear_prog_quest_reward_elementalist_helm remove_prog_quest_reward_elementalist_helm wear_prog_rune_dagger
remove_prog_rune_dagger fight_prog_cloak_embrace remove_prog_cloak_displacement wear_prog_cloak_displacement
invoke_prog_charm_ivory_knowledge invoke_prog_charm_earthen_vitality invoke_prog_charm_dragonbone_strength
greet_prog_outer_guardian greet_prog_inner_guardian death_prog_inner_guardian death_prog_outer_guardian
attack_prog_outer_guardian move_prog_outer_guardian greet_prog_centurion greet_prog_battlefield_soldier
greet_prog_battlefield_paladin greet_prog_battlefield_troll greet_prog_battlefield_goblin fight_prog_warrior_mercenary
fight_prog_thief_mercenary fight_prog_assassin_mercenary pulse_prog_sequestered fight_prog_sequestered
speech_prog_enforcer speech_prog_toller give_prog_toller give_prog_midian_end
""".split()


def test_every_prog_of_the_later_areas_is_written(booted_world):
    assert len(NAMES) == 78
    named = api.pack_module("kbk/hooks/progs_named.py")
    assert [line for line in named.unwritten() if line.split("KBK's ")[1].split()[0] in NAMES] == []
    assert loading.report.failed == {}


@pytest.fixture
def ch(players):
    ch = players("Kbkprogstwo")
    ch.alignment = 1000
    return ch


@pytest.fixture
def foe(ch):
    mob = spawn_mob(CITYGUARD, ch.in_room)
    mob.hit = mob.max_hit = 30000
    yield mob
    if mob.instance_id in instance.characters:
        fight.stop_fighting(mob, True)
        mob.extract(True)


@pytest.fixture
def mobs(ch):
    """mobs(vnum, room=ch's): each is gone after the test."""
    made = []

    def make(vnum, room=None):
        mob = spawn_mob(vnum, room or ch.in_room)
        made.append(mob)
        return mob

    yield make
    for mob in made:
        if mob.instance_id in instance.characters:
            fight.stop_fighting(mob, True)
            mob.extract(True)


@pytest.fixture
def item(ch):
    """item(vnum, slot=None): one on ch, worn in that slot (its wear prog runs)."""
    made = []

    def make(vnum, slot=None, holder=None):
        obj = spawn_item(vnum, holder or ch)
        if slot:
            ch.raw_equip(obj, slot)
        made.append(obj)
        return obj

    yield make
    for obj in made:
        if obj.instance_id in instance.items:
            obj.extract()


def rolls(monkeypatch, *values, default=50):
    """Each draw (number_range, number_percent, dice) takes the next value; then default."""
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


def spells(monkeypatch):
    """What the progs cast by a spell's code (lib/magic.py cast_spell): (name, level, victim)."""
    cast = []
    magic = api.pack_module("kbk/lib/magic.py")
    monkeypatch.setattr(
        magic, "cast_spell", lambda name, level, ch, victim, target=0: cast.append((name, level, victim))
    )
    return cast


def obj_spells(monkeypatch):
    """What the progs cast through an object (obj_cast_spell): (name, level, victim)."""
    cast = []
    from rom24 import handler_magic

    monkeypatch.setattr(
        handler_magic, "obj_cast_spell", lambda name, level, ch, victim, obj: cast.append((name, level, victim))
    )
    return cast


# --- the brand and the strap ---------------------------------------------------------------


def test_a_tattoo_is_worn_as_a_brand_and_stays(ch, item):
    tattoo = item(52)
    tattoo.level = 1
    assert run(ch, "wear tattoo") == "You wear it.\n"
    assert tattoo.equipped_to == "brand" and ch.get_eq("brand") is tattoo
    assert '<branded>           the name "Maria" written elegantly' in run(ch, "equipment")
    assert run(ch, "remove tattoo") == "You can't remove a tattoo!\n" and tattoo.equipped_to == "brand"
    run(ch, "remove all")
    assert tattoo.equipped_to == "brand"


def test_what_is_strapped_on_counts_its_armor_once(ch, item):
    band = item(15025)
    armor = list(ch.armor)
    # KBK handler.c equip_char 2219-2240: the band's index affect of RES_MAGIC tells.
    assert run(ch, "wear band") == (
        "You wear a circular band of seamless silver.\nYour body feels resistant to magic.\n"
    )
    assert band.equipped_to == "strapped" and "<strapped on back>  (Humming) a circular band of seamless silver" in run(
        ch, "equipment"
    )
    assert ch.armor == [armor[0] - 12, armor[1] - 9, armor[2] - 12, armor[3] - 7]


# --- what one wears: words --------------------------------------------------------------------


@pytest.mark.parametrize(
    "vnum, slot, worn, removed",
    [
        (23231, "head", "You are surrounded by a blue aura.\n", "The blue aura around you fades.\n"),
        (
            23238,
            "left_finger",
            "You attuned to the forces of magic.\n",
            "You feel less attuned to the forces of magic.\n",
        ),
        (
            29711,
            "hands",
            "You feel as if you can strike with far deadlier power than before!\n",
            "Your hands don't feel quite so powerful anymore.\n",
        ),
        (
            27500,
            "main_hand",
            "You feel the power of your magic strengthen.\n",
            "Your feeling of mental fortitude fades away.\n",
        ),
    ],
)
def test_what_one_wears_has_its_words(ch, players, item, vnum, slot, worn, removed):
    watcher = players("Kbkwatcher")
    thing = item(vnum)
    text(ch)
    ch.raw_equip(thing, slot)
    assert text(ch) == worn
    ch.raw_unequip(thing)
    assert text(ch) == removed
    seen = text(watcher)
    assert vnum == 27500 or "Kbkprogstwo" in seen


# --- fight progs of objects ----------------------------------------------------------------------


def test_the_gauntlets_strike_a_series_of_blows(ch, foe, item, monkeypatch):
    item(29711, "hands")
    rolls(monkeypatch, 3, 4, 50, 60, 70)  # three blows, the 5% roll, then each blow's damage
    hit = foe.hit
    fight_round(ch, foe)
    said = text(ch)
    assert "Your hands seem to take on a life of their own" in said and said.count("brutal assault") == 3
    assert foe.hit < hit
    ch.packs["kbk"].cabal = "rager"
    rolls(monkeypatch, 3, 4)
    fight_round(ch, foe)
    assert "brutal assault" not in text(ch)


def test_the_etched_pendant_heals(ch, foe, item, monkeypatch):
    item(11453, "neck")
    ch.hit = 100
    rolls(monkeypatch, 95)
    fight_round(ch, foe)
    assert "writhes upon your chest." in text(ch) and ch.hit == 200


@pytest.mark.parametrize("vnum, slot", [(1226, "main_hand"), (3814, "main_hand"), (11454, "neck")])
def test_a_healing_object_casts_cure_critical(ch, foe, item, monkeypatch, vnum, slot):
    thing = item(vnum, slot)
    cast = obj_spells(monkeypatch)
    rolls(monkeypatch, 7)
    fight_round(ch, foe)
    assert "glows bright blue!" in text(ch) and cast == [("cure critical", thing.level, ch)]
    rolls(monkeypatch, 8)
    fight_round(ch, foe)
    assert len(cast) == 1


def test_the_scimitar_of_dis_casts_faerie_fire(ch, foe, item, monkeypatch):
    item(5857, "main_hand")
    cast = spells(monkeypatch)
    rolls(monkeypatch, 6)
    fight_round(ch, foe)
    assert cast == [("faerie fire", 56, foe)]


def test_the_bracelets_dispel_their_foes(ch, foe, item, monkeypatch):
    item(13720, "left_wrist")
    item(13725, "right_wrist")
    cast = spells(monkeypatch)
    foe.alignment = 1000
    rolls(monkeypatch, 9)
    fight_round(ch, foe)
    assert "The blood on your bracelet hisses and steams." in text(ch) and cast == [("dispel good", 60, foe)]
    foe.alignment = -1000
    rolls(monkeypatch, 9)
    fight_round(ch, foe)
    assert "The hair on your bracelet shimmers softly." in text(ch) and cast[1:] == [("dispel evil", 60, foe)]


def test_the_shredded_wings_buffet(ch, foe, item, monkeypatch):
    item(13711, "about_body")
    rolls(monkeypatch, *([3] * ch.level), 7)  # the dice, then the 8% roll
    hit = foe.hit
    fight_round(ch, foe)
    assert "begin to beat with a brutal fury!" in text(ch) and foe.hit < hit and foe.wait == merc.PULSE_VIOLENCE


def test_the_seraphim_axe_concatenates(ch, foe, item, monkeypatch):
    item(10127, "main_hand")
    cast = spells(monkeypatch)
    rolls(monkeypatch, 6)
    fight_round(ch, foe)
    assert cast == [("concatenate", 60, foe)]


def test_a_clock_tattoo_hastes(ch, foe, item, monkeypatch):
    tattoo = item(31058, "float")  # KBK's area marks it Q, a bit KBK has no place for: stock's float
    twinned = item(31059)
    cast = obj_spells(monkeypatch)
    rolls(monkeypatch, 97)
    fight_round(ch, foe)
    assert "The clock tattoo on your skin ticks suddenly faster" in text(ch) and cast == [("haste", tattoo.level, ch)]
    ch.raw_unequip(tattoo)
    ch.raw_equip(twinned, "float")
    rolls(monkeypatch, 93)
    fight_round(ch, foe)
    assert len(cast) == 2
    ch.affected_by |= AffectFlag.HASTE
    rolls(monkeypatch, 100)
    fight_round(ch, foe)
    assert len(cast) == 2


def test_the_orb_of_dominion_heals_and_hurts(ch, foe, item, monkeypatch):
    item(28534, "main_hand")
    cast = obj_spells(monkeypatch)
    rolls(monkeypatch, 7)
    fight_round(ch, foe)
    assert "glows bright blue!" in text(ch) and [name for name, _level, _victim in cast] == ["cure critical"]
    hit = ch.hit
    rolls(monkeypatch, 8, 29, 40)
    fight_round(ch, foe)
    assert "You bow your head in agony" in text(ch) and ch.hit < hit and ch.wait == merc.PULSE_VIOLENCE


@pytest.mark.parametrize("alignment, words", [(0, "shimmering with power"), (-1, "wrapped in a black light")])
def test_the_earthsplitter_splits_the_earth(ch, foe, item, monkeypatch, alignment, words):
    item(8450, "main_hand")
    ch.alignment = alignment
    hit = foe.hit
    rolls(monkeypatch, 95, 150)
    fight_round(ch, foe)
    said = text(ch)
    assert words in said and "earthshattering blow" in said and foe.hit < hit


def test_the_beholders_shield_dispels(ch, foe, item, monkeypatch):
    item(134, "off_hand")
    cast = obj_spells(monkeypatch)
    rolls(monkeypatch, 85)
    fight_round(ch, foe)
    assert "$N shakes off" not in text(ch) and cast == []
    rolls(monkeypatch, 90)
    fight_round(ch, foe)
    assert "face is overcome with a look of painful despair!" in text(ch) and cast == [
        ("dispel magic", ch.level - 2, foe)
    ]


def test_lights_embrace_heals(ch, foe, item, monkeypatch):
    item(29911, "about_body")
    ch.hit = 100
    rolls(monkeypatch, 95)
    fight_round(ch, foe)
    assert "glows with amber light." in text(ch) and ch.hit == 250


# --- invoked, worn for an effect, spoken to -------------------------------------------------------


def test_the_deathwalk_statue_gives_sanctuary_and_may_break(ch, item, monkeypatch):
    statue = item(7667)
    statue.extra_flags = api.ExtraFlag(0)  # off its mob's corpse, and seen
    assert run(ch, "invoke statue protection") == "You're not wearing that.\n"
    ch.raw_equip(statue, "held")
    assert run(ch, "invoke statue") == "Nothing happens.\n"
    rolls(monkeypatch, 25)
    assert run(ch, "invoke statue protection") == "You are surrounded by a white aura.\n"
    assert ch.is_affected(AffectFlag.SANCTUARY) and statue.instance_id in instance.items
    sanctuary = next(af for af in ch.affected if af.type == "sanctuary")
    assert sanctuary.duration == 8 and sanctuary.packs["kbk"].affect_list_msg == "reduces damage taken by 50%"
    assert run(ch, "invoke statue protection") == "Nothing happens.\n"
    ch.affect_strip("sanctuary")
    rolls(monkeypatch, 24)
    assert (
        "explodes into fragments." in run(ch, "invoke statue protection") and statue.instance_id not in instance.items
    )


def test_the_jade_orb_calls_one_spitting_snake(ch, item):
    orb = item(127)
    run(ch, "say Come my silent killer")
    assert not instance.instances_by_npc.get(113)
    ch.raw_equip(orb, "held")
    assert "blurs into existence before you." in run(ch, "say come my silent killer")
    (number,) = instance.instances_by_npc[113]
    snake = instance.characters[number]
    assert snake.master == ch.instance_id and snake.leader == ch.instance_id and snake.affected_by & AffectFlag.CHARM
    assert "The silent killer shall only serve one soul." in run(ch, "say Come my silent killer")
    snake.extract(True)


def test_the_cockatrices_beak_turns_skin_to_stone(ch, item):
    beak = item(129)
    beak.extra_flags = api.ExtraFlag(0)
    text(ch)
    ch.raw_equip(beak, "held")
    assert (
        text(ch)
        == "As you hold a beak of a fallen cockatrice, you feel your skin harden into pure stone.\nYour skin turns to stone.\n"
    )
    stone = next(af for af in ch.affected if af.type == "stone skin")
    assert stone.duration == -1 and stone.packs["kbk"].affect_list_msg == "reduces damage taken by 20%"
    ch.raw_unequip(beak)
    assert "you feel your hardened skin soften" in text(ch) and not ch.is_affected("stone skin")
    ch.packs["kbk"].cabal = "rager"
    ch.raw_equip(beak, "held")
    assert "The stench of this magical relic disgusts you" in text(ch) and not ch.is_affected("stone skin")


def test_the_cloak_of_displacement(ch, players, item):
    cloak = item(29919)
    ch.raw_equip(cloak, "about_body")
    assert text(ch) == "Your bodily form begins to flicker.\n"
    displacement = next(af for af in ch.affected if af.type == "displacement")
    assert displacement.duration == -1
    ch.raw_unequip(cloak)
    assert text(ch) == "You feel more solid.\n" and not ch.is_affected("displacement")


@pytest.mark.parametrize(
    "vnum, slot, skill",
    [
        (209, "head", "mana conduit"),
        (210, "about_body", "mental clarity"),
        (212, "neck", "mana disruption"),
        (214, "feet", "advanced tripwire"),
        (215, "about_body", "shadowstep"),
        (217, "waist", "plant explosive"),
        (246, "left_finger", None),
        (247, "arms", "divine transferrance"),
        (248, "left_wrist", "greater regeneration"),
        (250, "waist", "hurricane"),
        (251, "head", "shatter armor"),
        (252, "neck", "elemental affinity"),
    ],
)
def test_a_quest_reward_teaches_while_worn(ch, item, vnum, slot, skill):
    reward = item(vnum)
    text(ch)
    ch.raw_equip(reward, slot)
    assert text(ch).startswith("You feel a rush of insight into ")
    if skill:
        assert ch.learned[skill] == 100
    ch.raw_unequip(reward)
    assert text(ch).startswith("You lose your ")
    if skill:
        assert ch.learned[skill] == -2
    else:
        assert "resurrection" not in ch.learned  # KBK has no skill of that name


def test_the_channelers_ankh_displaces(ch, foe, item):
    ankh = item(211, "held")
    said = run(ch, "invoke ankh")
    assert "You feel a strange sensation as you pass between two dimensions" in said
    displacement = next(af for af in ch.affected if af.type == "displacement")
    assert (displacement.duration, displacement.level) == (10, 55)
    assert run(ch, "invoke ankh") == "You are already masking your location.\n"
    ch.fighting = foe
    assert run(ch, "invoke ankh") == "You are fighting, you can't invoke this now!\n"
    ch.fighting = None
    assert ankh.equipped_to


def test_the_healers_statuette_takes_one_to_the_gods(ch, foe, item):
    item(249, "held")
    ch.fighting = foe
    run(ch, "invoke statuette")
    assert ch.in_room.vnum == 1224 and ch.fighting is None
    assert (ch.hit, ch.mana, ch.move, ch.position) == (-2, -100, -100, merc.POS_STUNNED)
    assert ch.is_affected("sacrifice")
    ch.position = merc.POS_STANDING
    assert run(ch, "invoke statuette") == "The gods will not yet grant you shelter.\n"


def test_the_occult_shroud_eats_faerie_dust_and_feeds_on_shadows(ch, item, monkeypatch):
    item(215, "about_body")
    ch.affect_add(handler_game.AFFECT_DATA(type="faerie fire", duration=3))
    ch.affected_by |= AffectFlag.HIDE
    ch.hit = 200
    rolls(monkeypatch, 1, 1, 1)
    prog_triggers.fire_pulses(False)
    assert ch.is_affected("faerie fire")
    prog_triggers.fire_pulses(True)
    said = text(ch)
    assert "The faerie dust on your body is slowly devoured" in said and not ch.is_affected("faerie fire")
    assert "feeds upon the darkness of the shadows" in said and ch.is_affected("shadowfeed")
    assert "You feel healed as the shadows wash over you." in said and ch.hit == 200 + (ch.max_hit - 200) // 4


def test_the_ivory_charm_teaches_five_skills(ch, item, monkeypatch):
    names = [name for name, place in sorted(const.skill_order.items(), key=lambda pair: pair[1]) if place][:6]
    ch.learned = dict.fromkeys(names, 50) | {names[5]: 100}
    charm = item(258, "held")
    numbers = [const.skill_order[name] for name in names[:5]]
    rolls(monkeypatch, numbers[0], numbers[0], const.skill_order[names[5]], *numbers[1:], 5, 1, 2, 3, 4)
    said = run(ch, "invoke charm")
    assert said.count("You have learned") == 5 and "explodes into tiny fragments of ivory." in said
    assert [ch.learned[name] for name in names] == [55, 51, 52, 53, 54, 100]
    assert charm.instance_id not in instance.items


def test_the_ivory_charm_needs_five_skills_to_teach(ch, item):
    ch.learned = {}
    item(258, "held")
    assert (
        run(ch, "invoke charm") == "You are already too knowledgeable enough in your craft to make use of this charm.\n"
    )


def test_the_earthen_and_dragonbone_charms(ch, item):
    item(259, "held")
    max_hit = ch.max_hit
    assert "You will be more healthy until your next death." in run(ch, "invoke earthen")
    assert ch.max_hit == max_hit + int(max_hit * 0.15)
    item(260, "held")
    assert "The might of the dragon-kind strengthens your arms." in run(ch, "invoke dragonbone")
    might = next(af for af in ch.affected if af.type == "dragon might")
    assert might.duration == -1 and might.packs["kbk"].affect_list_msg == "grants invariable strength"


# --- the cabals' guardians and items ----------------------------------------------------------

KNIGHT_INNER, KNIGHT_OUTER, CODE_OF_HONOR = 4501, 4503, 4502
EMPIRE_INNER, EMPIRE_OUTER, IMPERIAL_CODEX = 8103, 8101, 8101


def commands(monkeypatch, *real):
    """What the progs have characters do (progs_helpers.command): (who, name,
    argument). Those named in ``real`` run as well."""
    done = []
    helpers = api.pack_module("kbk/lib/progs_helpers.py")
    run_it = helpers.command

    def command(who, name, argument):
        done.append((who, name, argument))
        if name in real:
            run_it(who, name, argument)

    monkeypatch.setattr(helpers, "command", command)
    return done


def test_an_outer_guardian_greets_its_own(ch, mobs, monkeypatch):
    templar = mobs(KNIGHT_OUTER)
    done = commands(monkeypatch)
    prog_triggers.fire_greet(templar, ch, ch.in_room)
    assert done == []
    ch.packs["kbk"].cabal = "knight"
    prog_triggers.fire_greet(templar, ch, ch.in_room)
    assert done == [(templar, "say", "Greetings, brother Knight.")]


def test_an_outer_guardian_cries_out_when_attacked(ch, players, mobs, monkeypatch):
    templar = mobs(KNIGHT_OUTER)
    done = commands(monkeypatch)
    fight.set_fighting(ch, templar)
    assert done == [(templar, "cb", "Intruder! Intruder! Kbkprogstwo is raiding the cabal!")]
    fight.stop_fighting(ch, True)
    ghost = players("Kbkghosttwo", ghost=True)
    ghost.hit = 10
    fight.set_fighting(ghost, templar)
    assert done[1:] == [
        (templar, "say", "Ghosts aren't allowed in here!"),
        (templar, "cb", "Intruder! Intruder! Kbkghosttwo is raiding the cabal!"),
    ]
    assert ghost.hit == 750
    fight.stop_fighting(ghost, True)


def test_an_inner_guardian_attacks_one_not_of_its_cabal(ch, mobs, monkeypatch):
    guardian = mobs(KNIGHT_INNER)
    done = commands(monkeypatch)
    ch.packs["kbk"].cabal = "knight"
    prog_triggers.fire_greet(guardian, ch, ch.in_room)
    assert done == [] and ch.fighting is None
    ch.packs["kbk"].cabal = ""
    prog_triggers.fire_greet(guardian, ch, ch.in_room)
    assert done == [(guardian, "cb", "Intruder! Intruder! Kbkprogstwo is raiding the cabal!")]
    assert guardian.fighting is ch and ch.fighting is guardian


def _room_with_exit(door):
    for room in instance.rooms.values():
        pexit = room.exit[door]
        if (
            not room.people
            and not room.room_flags & (api.RoomFlag.SAFE | api.RoomFlag.LAW)
            and pexit is not None
            and pexit.to_room is not None
            and not pexit.exit_info & api.ExitFlag.CLOSED
            and not instance.rooms[pexit.to_room].is_private()
            and room.sector_type != merc.SECT_AIR
            and instance.rooms[pexit.to_room].sector_type not in (merc.SECT_AIR, merc.SECT_WATER_NOSWIM)
            and room.sector_type != merc.SECT_WATER_NOSWIM
            and ("entry", instance.rooms[pexit.to_room].vnum) not in prog_triggers.PROGS.table
        ):
            return room
    raise AssertionError("no such room")


def test_an_outer_guardian_bars_its_cabals_way(ch, mobs):
    room = _room_with_exit(merc.DIR_NORTH)
    ch.in_room.get(ch)
    room.put(ch)
    mobs(KNIGHT_OUTER, room)
    assert "moves to block you." in run(ch, "north") and ch.in_room is room
    ch.packs["kbk"].cabal = "knight"
    assert "steps aside to allow you to pass." in run(ch, "north") and ch.in_room is not room


def test_a_cabal_item_goes_only_to_a_guardian_of_its_giver(ch, mobs, item, monkeypatch):
    guardian = mobs(KNIGHT_INNER)
    code = item(CODE_OF_HONOR)
    done = commands(monkeypatch, "say")
    ch.packs["kbk"].cabal = "outlaw"
    assert "I want nothing from the likes of you." in run(ch, "give code guardian")
    assert code.instance_id in ch.inventory
    ch.packs["kbk"].cabal = "knight"
    assert run(ch, "give code guardian") == "You feel a shudder in your Cabal power!\n"
    assert code.instance_id in guardian.inventory
    assert done[-1] == (guardian, "cb", "Kbkprogstwo has given me the Code of Honor.")
    cityguard = mobs(CITYGUARD)
    guardian.get(code)
    ch.put(code)
    assert run(ch, "give code cityguard") == "" and code.instance_id in ch.inventory and cityguard.inventory == []


def test_a_fallen_outer_guardian_sends_its_killers_item_home(ch, mobs, item, monkeypatch):
    knight_guardian = mobs(KNIGHT_INNER)
    empire_guardian, champion = mobs(EMPIRE_INNER), mobs(EMPIRE_OUTER)
    code = item(CODE_OF_HONOR, holder=empire_guardian)
    commands(monkeypatch)
    ch.packs["kbk"].cabal = "knight"
    assert prog_triggers.fire_death(champion, ch, ch.in_room) is False
    said = text(ch)
    assert "You are rewarded 3 quest credits for this retrieval!" in said and ch.packs["kbk"].quest_credits == 3
    assert "returns to the Guardian of Light!" in said and "You feel a shudder in your Cabal power!" in said
    assert code.instance_id in knight_guardian.inventory


def test_a_fallen_inner_guardian_lets_go_of_the_cabal_items(ch, mobs, item, monkeypatch):
    knight_guardian = mobs(KNIGHT_INNER)
    empire_guardian = mobs(EMPIRE_INNER)
    codex = item(IMPERIAL_CODEX, holder=empire_guardian)
    code = item(CODE_OF_HONOR, holder=empire_guardian)
    commands(monkeypatch)
    assert prog_triggers.fire_death(empire_guardian, ch, ch.in_room) is False
    said = text(ch)
    assert code.instance_id in knight_guardian.inventory and "returns to the Guardian of Light!" in said
    assert codex.instance_id in ch.inventory and codex.timer == 21 and "appears in your hands!" in said


# --- the mobs of the later areas ------------------------------------------------------------------


@pytest.mark.parametrize(
    "vnum, murdered",
    [(23100, (-1,)), (23101, (-1,)), (10113, (-1,)), (23102, (1,)), (23103, (0, 1))],
)
def test_a_battlefield_soldier_murders_its_foes(ch, mobs, monkeypatch, vnum, murdered):
    soldier = mobs(vnum)
    done = commands(monkeypatch)
    for alignment in (-1, 0, 1):
        ch.alignment = alignment
        prog_triggers.fire_greet(soldier, ch, ch.in_room)
    assert done == [(soldier, "murder", ch.name)] * len(murdered)


def test_a_centurion_attacks_an_anathema(ch, mobs, monkeypatch):
    centurion = mobs(8102)
    done = commands(monkeypatch)
    prog_triggers.fire_greet(centurion, ch, ch.in_room)
    assert done == []
    ch.packs["kbk"].empire = -1
    prog_triggers.fire_greet(centurion, ch, ch.in_room)
    assert "An Imperial Centurion is infuriated at the sight of you and attacks!" in text(ch)
    assert done == [
        (centurion, "ccb", "empire The anathema Kbkprogstwo is here!"),
        (centurion, "murder", "Kbkprogstwo"),
    ]


def test_the_warrior_mercenary_drums_and_shatters(ch, mobs, monkeypatch):
    warrior = mobs(8805)
    blows = []
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    monkeypatch.setattr(kbk_fight, "one_hit_new", lambda mob, victim, dt, *rest: blows.append((dt, rest[-2])))
    rolls(monkeypatch, 14, 3, 3, 3, 1)  # the drum; the loop draws at each test: 3 blows, then 1 stops it
    prog_triggers.fire_fight(warrior, ch)
    assert "drums at you with" in text(ch) and blows == [("drum", 130)] * 3 + [("drum", 175)]
    blows.clear()
    ch.affect_add(handler_game.AFFECT_DATA(type="boneshatter", duration=2))
    rolls(monkeypatch, 15, 7, 45)
    prog_triggers.fire_fight(warrior, ch)
    assert "bone-shattering blow, striking you." in text(ch) and blows == [("boneshatter", 200)]
    assert [af.location for af in ch.affected if af.type == "boneshatter" and af.modifier == -8] == [
        merc.APPLY_DEX,
        merc.APPLY_STR,
    ]


def test_the_thief_mercenary_circles_or_trips(ch, mobs, monkeypatch):
    thief = mobs(8806)
    blows = []
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    monkeypatch.setattr(kbk_fight, "one_hit_new", lambda mob, victim, dt, *rest: blows.append((dt, rest[-2])))
    done = commands(monkeypatch)
    rolls(monkeypatch, 34)
    prog_triggers.fire_fight(thief, ch)
    assert "circles around you to land a deadly strike!" in text(ch) and blows == [("circle", 200)]
    rolls(monkeypatch, 35, 29)
    prog_triggers.fire_fight(thief, ch)
    assert done == [(thief, "trip", "")]


def test_the_assassin_mercenary_throws(ch, mobs, monkeypatch):
    assassin = mobs(8807)
    assassin.fighting, ch.fighting = ch, assassin
    hit = ch.hit
    rolls(monkeypatch, 90, 15)
    prog_triggers.fire_fight(assassin, ch)
    assert "grabs you and throws you to the ground with stunning force!" in text(ch)
    assert ch.hit < hit and ch.wait == 2 * merc.PULSE_VIOLENCE
    ch.affect_add(handler_game.AFFECT_DATA(type="protective shield", duration=2))
    rolls(monkeypatch, 90)
    prog_triggers.fire_fight(assassin, ch)
    assert "throw seems to slide around you." in text(ch)
    fight.stop_fighting(ch, True)


def test_a_sequestered_demon_hunts_its_quarry(ch, players, mobs, monkeypatch):
    room = _room_with_exit(merc.DIR_NORTH)
    revenant = mobs(200, room)
    struck = []
    monkeypatch.setattr(fight, "multi_hit", lambda mob, victim, dt: struck.append(victim))
    prog_triggers.fire_mob_pulse(revenant)
    assert revenant.instance_id not in instance.characters  # it hunts nobody: it fades
    devil = mobs(202, room)
    devil.packs["kbk"].hunting = ch.instance_id
    rolls(monkeypatch, 50)
    prog_triggers.fire_mob_pulse(devil)
    assert devil.in_room is ch.in_room and struck == [ch] and "appears in a flash of black light." in text(ch)
    ghost = players("Kbkquarry", ghost=True)
    devil.packs["kbk"].hunting = ghost.instance_id
    prog_triggers.fire_mob_pulse(devil)
    assert devil.instance_id not in instance.characters


def test_the_sequestered_demons_strike(ch, mobs, monkeypatch):
    cast = spells(monkeypatch)
    apparition, devil = mobs(201), mobs(202)
    apparition.fighting, ch.fighting = ch, apparition
    rolls(monkeypatch, 50)
    prog_triggers.fire_fight(apparition, ch)
    assert cast == [("vampiric touch", 70, ch)]
    from rom24 import handler_magic

    monkeypatch.setattr(handler_magic, "saves_spell", lambda level, victim, dam_type: False)
    devil.fighting, ch.fighting = ch, devil
    rolls(monkeypatch, 50)
    prog_triggers.fire_fight(devil, ch)
    assert "Your muscles stop responding as the terror of the Abyss strikes you!" in text(ch) and ch.is_affected(
        "hold person"
    )
    revenant = mobs(200)
    revenant.fighting, ch.fighting = ch, revenant
    hit = ch.hit
    rolls(monkeypatch, 50)
    prog_triggers.fire_fight(revenant, ch)
    assert "rakes its bony claw across your face!" in text(ch) and ch.hit <= hit
    for mob in (apparition, devil, revenant):
        mob.fighting = None
    ch.fighting = None


def test_the_enforcer_takes_his_own_to_a_city(ch, mobs):
    mobs(4521)
    run(ch, "say take me to arkham")
    assert ch.in_room.vnum != 768
    ch.packs["kbk"].cabal = "enforcer"
    said = run(ch, "say take me to arkham")
    assert "you step through it." in said and ch.in_room.vnum == 768 and ch.wait == merc.PULSE_VIOLENCE


# --- the Timekeeper's people ----------------------------------------------------------------------


def test_toller_tells_his_story_and_reads_the_journal(ch, mobs, item):
    toller = mobs(31013)
    assert "I am Toller." in run(ch, "say hello")
    assert "Thirty years we were close" in run(ch, "say midian")
    assert "Then bring me Elia's journal." in run(ch, "say help")
    journal = item(31001)
    said = run(ch, "give journal toller")
    assert "I am the friend Midian does not know he is running from" in said
    assert journal.instance_id in ch.inventory and journal.instance_id not in toller.inventory
    watch = item(31056)
    assert (
        "No -- this is not what I asked of you." in run(ch, "give watch toller") and watch.instance_id in ch.inventory
    )


def _box(ch, item, pieces=None):
    from rom24 import object_creator

    box = item(31000)
    for vnum in pieces if pieces is not None else (31010, 31016, 31026, 31030, 31036, 31047, 31048):
        box.put(object_creator.create_item(instance.item_templates[vnum], 0))
    return box


@pytest.mark.parametrize("watch", [False, True])
def test_midian_ends_his_flight(ch, mobs, item, monkeypatch, watch):
    midian = mobs(31000)
    stranger = item(31001)
    assert "This is not the vessel." in run(ch, "give journal midian") and stranger.instance_id in midian.inventory
    box = _box(ch, item, pieces=(31010,))
    assert "The work is not whole." in run(ch, "give box midian") and box.instance_id in ch.inventory
    box.extract()
    box = _box(ch, item)
    if watch:
        item(31056)
    ch.played = 400 * 3600
    con, strength = ch.perm_stat[merc.STAT_CON], ch.perm_stat[merc.STAT_STR]
    monkeypatch.setattr(type(ch), "get_max_train", lambda self, stat: 25)
    said = run(ch, "give box midian")
    assert box.instance_id not in instance.items
    held = {instance.items[number].vnum for number in ch.inventory}
    if watch:
        assert "It was Toller, all along." in said and "a twinned clock settles warm upon your skin." in said
        assert ch.played == 300 * 3600 and {31059, 31060} <= held and 31056 not in held
        assert (ch.perm_stat[merc.STAT_CON], ch.perm_stat[merc.STAT_STR]) == (con + 2, strength + 1)
    else:
        assert "Midian is simply, mercifully gone." in said and "a small clock settles warm upon your skin." in said
        assert ch.played == 350 * 3600 and 31058 in held
        assert (ch.perm_stat[merc.STAT_CON], ch.perm_stat[merc.STAT_STR]) == (con + 2, strength)
    for number in ch.inventory[:]:
        if instance.items[number].vnum in (31058, 31059, 31060):
            instance.items[number].extract()


# --- where the cabal items are -----------------------------------------------------------------


def test_the_cabal_items_are_saved_and_come_back(booted_world, monkeypatch, tmp_path):
    """KBK act_obj.c save_cabal_items 4065-4081 writes, for each cabal item
    in the game, its cabal and the vnum of the guardian that holds it (0:
    any other place); db.c load_cabal_items 2094-2120, at the boot, makes
    each again and gives it to the last mob of that vnum, or to the last
    guardian of its cabal (char_list: the oldest). One that nobody can take
    KBK leaves nowhere; here it is not made."""
    from rom24 import object_creator, settings

    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    monkeypatch.setattr(settings, "SYSTEM_DIR", str(tmp_path))
    temple = instance.rooms[instance.instances_by_room[3001][0]]
    guardian = spawn_mob(3800, temple)  # the Ancients' inner guardian
    guarded = object_creator.create_item(instance.item_templates[3801], 0)
    guardian.put(guarded)
    loose = object_creator.create_item(instance.item_templates[4502], 0)
    temple.put(loose)
    cabals.save_cabal_items()
    text = (tmp_path / "citems.txt").read_text()
    assert text.endswith("-1") and "1 3800\n" in text and "2 0\n" in text
    guarded.extract()
    loose.extract()
    (tmp_path / "citems.txt").write_text("1 3800\n2 0\n-1")
    before = {vnum: sum(1 for item in instance.items.values() if item.vnum == vnum) for vnum in (3801, 4502)}
    cabals.load_cabal_items()
    holders = [ch for ch in instance.characters.values() if ch.is_npc() and ch.vnum == 3800]
    oldest = holders[0]
    assert any(instance.items[i].vnum == 3801 for i in oldest.inventory)
    knights = [
        ch
        for ch in instance.characters.values()
        if ch.is_npc() and cabals.of(ch) == "knight" and api.pack_module("kbk/lib/state.py").cabal_guard(ch)
    ]
    after = sum(1 for item in instance.items.values() if item.vnum == 4502)
    assert after == before[4502] + (1 if knights else 0)
    for ch in [guardian, *holders]:
        for number in list(ch.inventory):
            if instance.items[number].vnum in (3801, 4502):
                instance.items[number].extract()
    for ch in knights:
        for number in list(ch.inventory):
            if instance.items[number].vnum == 4502:
                instance.items[number].extract()
    guardian.extract(True)


def test_the_boot_brings_the_cabal_items_back(booted_world, monkeypatch):
    """KBK db.c boot_db 1079: load_cabal_items after the first area update."""
    told = []
    helpers = api.pack_module("kbk/lib/cabals_helpers.py")
    monkeypatch.setattr(helpers, "load_cabal_items", lambda: told.append("loaded"))
    api.pack_module("kbk/hooks/cabals.py").cabal_items_back(4000, 1, 0.1)
    assert told == ["loaded"]
