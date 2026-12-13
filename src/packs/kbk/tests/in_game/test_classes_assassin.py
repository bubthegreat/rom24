"""KBK's assassin and ranger skills (assassin.c, ranger.c):
commands/classes_assassin.py and commands/classes_ranger.py."""

import pytest
from helpers import pin_range, run, spawn_item, spawn_mob

from rom24 import api, fight, handler_game, instance, merc
from rom24.flags import ActFlag, AffectFlag, ImmFlag, RoomFlag

AS_CITYGUARD, AS_SWORD = 3060, 3022


def as_module():
    return api.pack_module("kbk/commands/classes_assassin.py")


def as_state():
    return api.pack_module("kbk/lib/state.py")


@pytest.fixture
def as_mob():
    """A cityguard by a player, with much life and no flags of its own."""
    made = []

    def make(ch, level=10):
        guard = spawn_mob(AS_CITYGUARD, ch.in_room, level=level)
        guard.hit = guard.max_hit = 100000
        guard.imm_flags = guard.res_flags = guard.vuln_flags = ImmFlag(0)
        guard.affected_by = AffectFlag(0)
        guard.act &= ~(ActFlag.AGGRESSIVE | ActFlag.WARRIOR)
        made.append(guard)
        return guard

    yield make
    for mob in made:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def as_engaged(ch, victim):
    fight.set_fighting(ch, victim)
    fight.set_fighting(victim, ch)


def as_percents(monkeypatch, *rolls):
    """number_percent gives ``rolls`` in turn, then 1; every other draw its
    lowest value."""
    left = list(rolls)

    def roll(a, b):
        if (a, b) == (1, 100):
            return left.pop(0) if left else 1
        return a

    pin_range(monkeypatch, roll)


def as_assassin(players, name, skill, level=50):
    ch = players(name, guild="assassin", level=level)
    ch.learned = {skill: 100}
    return ch


# --- crescent kick, axe kick, scissor kick --------------------------------------------------


def test_crescent_kick_sends_the_weapon_flying(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Ascres", "crescent kick")
    victim = as_mob(ch)
    sword = spawn_item(AS_SWORD, victim)
    victim.equip(sword, True, False, False, "main_hand")
    as_engaged(ch, victim)
    as_percents(monkeypatch)
    out = run(ch, "crescentkick")
    assert "You begin the fluid motions of the crescent kick." in out
    assert "You strike" in out and "weapon with your heel and send it flying!" in out
    assert victim.hit < victim.max_hit
    assert victim.wait >= 3 * merc.PULSE_VIOLENCE  # the mob stoops for it
    assert ch.wait >= 2 * merc.PULSE_VIOLENCE


def test_crescent_kick_needs_the_skill_and_a_fight(players, as_mob):
    ch = players("Ascres2", guild="assassin")
    ch.learned = {}
    assert run(ch, "crescentkick") == "Huh?\n"
    ch.learned = {"crescent kick": 100}
    as_mob(ch)
    assert run(ch, "crescentkick guard") == "But you aren't engaged in combat with them.\n"


def test_axe_kick_shatters_the_shoulder(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asaxe", "axe kick")
    victim = as_mob(ch)
    as_engaged(ch, victim)
    as_percents(monkeypatch)
    out = run(ch, "axekick")
    assert "You raise your leg high above" in out
    assert "as you shatter" in out and "shoulder blade." in out
    malady = [paf for paf in victim.affected if paf.type == "axe kick"]
    assert sorted(paf.location for paf in malady) == sorted([merc.APPLY_STR, merc.APPLY_DEX])
    assert all(paf.modifier == -(50 // 6) and paf.duration == 50 // 8 for paf in malady)
    assert as_state().affect(malady[0]).aftype == as_state().AFT_MALADY


def test_scissor_kick_brings_the_foe_down(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asscis", "scissor kick")
    victim = as_mob(ch)
    as_engaged(ch, victim)
    as_percents(monkeypatch)
    out = run(ch, "scissorkick")
    assert "You leap towards" in out and "you bring" in out and "to the ground!" in out
    assert victim.wait >= 2 * merc.PULSE_VIOLENCE
    assert ch.wait >= 2 * merc.PULSE_VIOLENCE


def test_scissor_kick_misses_on_a_high_roll(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asscis2", "scissor kick")
    victim = as_mob(ch)
    as_engaged(ch, victim)
    as_percents(monkeypatch, 100)
    out = run(ch, "scissorkick")
    assert "You leap towards" not in out
    assert victim.hit == victim.max_hit


# --- tigerclaw ------------------------------------------------------------------------------


def test_tigerclaw_closes_the_throat(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Astiger", "tigerclaw")
    victim = as_mob(ch)
    as_percents(monkeypatch)
    out = run(ch, "tigerclaw guard")
    assert "You tighten your fist with a knuckle extruding" in out
    assert "temporarily closing" in out and "vocal passage!" in out
    assert victim.is_affected("tigerclaw")
    assert run(ch, "tigerclaw guard") == "Their throat is already constricted.\n"


def test_tigerclaw_needs_an_open_hand(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Astiger2", "tigerclaw")
    as_mob(ch)
    monkeypatch.setattr(as_state(), "count_hands", lambda one: 2)
    assert run(ch, "tigerclaw guard") == "You cannot tigerclaw without an open hand.\n"


# --- bind wounds ----------------------------------------------------------------------------


def test_bindwounds_heals_and_cures_blindness(players, monkeypatch):
    ch = as_assassin(players, "Asbind", "bindwounds", level=40)
    ch.hit = 100
    ch.affect_add(handler_game.AFFECT_DATA(type="blindness", duration=5, bitvector=AffectFlag.BLIND, where=merc.TO_AFFECTS))
    as_percents(monkeypatch)
    out = run(ch, "bindwounds")
    assert "You focus on your injuries and bind your wounds.\nYou feel better.\n" in out
    assert "Your vision returns!" in out
    assert ch.hit == 200 and ch.mana == 1000 - 40
    assert not ch.is_affected("blindness")
    assert ch.is_affected("bindwounds")
    assert run(ch, "bindwounds") == "You can't apply more aid yet.\n"


def test_bindwounds_can_fail(players, monkeypatch):
    ch = as_assassin(players, "Asbind2", "bindwounds", level=40)
    ch.learned["bindwounds"] = 50
    as_percents(monkeypatch, 90)
    assert run(ch, "bindwounds").startswith("You fail to focus on your injuries.\n")
    assert ch.mana == 1000 - 12


# --- vanish ---------------------------------------------------------------------------------


def test_vanish_moves_to_another_room_of_the_area(players, monkeypatch):
    ch = as_assassin(players, "Asvan", "vanish")
    here = ch.in_room
    monkeypatch.setattr(here.in_area.packs["kbk"], "explore", False)
    there = next(
        room for room in instance.rooms.values()
        if room.in_area is here.in_area and room is not here and room.vnum != 1212
        and not room.room_flags & (RoomFlag.PRIVATE | RoomFlag.SOLITARY) and ch.can_see_room(room)
    )
    pin_range(monkeypatch, lambda a, b: there.vnum if (a, b) == (0, 30000) else a)
    out = run(ch, "vanish")
    assert "You slip into the shadows and vanish!" in out
    assert ch.in_room is there
    assert ch.is_affected("vanish") and ch.mana == 1000 - 20
    assert run(ch, "vanish") == "You cannot vanish again so soon.\n"


def test_vanish_fails_in_a_no_vanish_area(players, monkeypatch):
    ch = as_assassin(players, "Asvan2", "vanish")
    monkeypatch.setattr(ch.in_room.in_area, "file_name", "masters.are")
    as_percents(monkeypatch)
    here = ch.in_room
    out = run(ch, "vanish")
    assert out == "You attempt to vanish without trace but fail.\n"
    assert ch.in_room is here and ch.mana == 1000 - 10


# --- endure, heightened awareness -----------------------------------------------------------


def test_endure_helps_against_spells(players, monkeypatch):
    ch = as_assassin(players, "Asend", "endure")
    saves = ch.saving_throw
    as_percents(monkeypatch)
    assert run(ch, "endure") == "You prepare yourself for magical encounters.\n"
    assert ch.saving_throw == saves - 50 // 4
    assert ch.mana == 1000 - 30
    assert run(ch, "endure") == "You are already prepared for magical encounters.\n"


def test_heightened_awareness_sees_the_invisible(players, monkeypatch):
    ch = as_assassin(players, "Asheight", "heightened awareness")
    as_percents(monkeypatch)
    assert run(ch, "heightenedawareness") == "You feel more aware of your surroundings.\n"
    assert ch.affected_by & AffectFlag.DETECT_INVIS and ch.affected_by & AffectFlag.INFRARED
    messages = {as_state().affect(paf).affect_list_msg for paf in ch.affected if paf.type == "heightened awareness"}
    assert messages == {"grants the ability to detect the invisible", "grants dark vision"}


# --- owaza ----------------------------------------------------------------------------------


def test_owaza_goes_off_at_the_next_round(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asowaza", "owaza")
    victim = as_mob(ch)
    as_engaged(ch, victim)
    as_percents(monkeypatch)
    assert "You prepare yourself for a complex manuever." in run(ch, "owaza")
    paf = next(paf for paf in ch.affected if paf.type == "owaza")
    assert as_state().affect(paf).wait == 3 and as_state().affect(paf).owner_name == "Asowaza"
    ch.captured.clear()
    as_module().prelag_skills("violence")
    out = "".join(ch.captured)
    assert "you deliver a powerful shuto strike" in out
    assert "you perform a sukuinage on" in out
    assert "you execute a seiken strike!" in out
    assert "In a swift motion, you throw" in out
    assert not ch.is_affected("owaza")
    assert victim.hit < victim.max_hit


def test_owaza_stops_when_the_foe_turns_away(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asowaza2", "owaza")
    victim, other = as_mob(ch), as_mob(ch)
    victim.fighting = other
    as_percents(monkeypatch)
    ch.captured.clear()
    as_module().check_owaza(ch, victim)
    assert "is not fighting you anymore, and you cannot complete your manuever." in "".join(ch.captured)


# --- assassinate ----------------------------------------------------------------------------


def test_assassinate_kills_at_a_stroke(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asass", "assassinate")
    victim = as_mob(ch)
    as_percents(monkeypatch)
    out = run(ch, "assassinate guard")
    assert "You +++ ASSASSINATE +++" in out
    assert victim.instance_id not in instance.characters or victim.in_room is None


def test_assassinate_wounds_when_the_stroke_fails(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asass2", "assassinate")
    ch.damroll = 10
    victim = as_mob(ch)
    as_percents(monkeypatch, 1, 99)
    run(ch, "assassinate guard")
    bleed = [paf for paf in victim.affected if paf.type == "assassinate"]
    assert len(bleed) == 2
    assert {paf.location for paf in bleed} == {merc.APPLY_CON, 0}
    assert any(as_state().affect(paf).affect_list_msg == "bleeding profusely" for paf in bleed)
    assert victim.max_hit - 20 <= victim.hit < victim.max_hit  # 20, less what armor takes
    assert victim.fighting is ch


def test_assassinate_needs_a_still_target(players, as_mob):
    ch = as_assassin(players, "Asass3", "assassinate")
    victim = as_mob(ch)
    assert run(ch, "assassinate") == "Attempt to assassinate who?\n"
    victim.hit = victim.max_hit - 500
    assert run(ch, "assassinate guard") == "They have too much blood on them right now to locate their strike point.\n"


# --- ranger: serpent strike, clear brush, dragsnare -----------------------------------------


def test_serpent_strike_poisons_and_strengthens_its_venom(players, as_mob, monkeypatch):
    ch = players("Asserp", guild="ranger", level=50)
    ch.learned = {"serpent strike": 100}
    victim = as_mob(ch)
    as_engaged(ch, victim)
    as_percents(monkeypatch)
    out = run(ch, "serpentstrike")
    assert "With the speed of an Anaconda, you penetrate" in out
    assert "You release poison into" in out
    venom = next(paf for paf in victim.affected if paf.type == "poison")
    assert as_state().affect(venom).name == "anaconda venom"
    assert (venom.level, venom.duration, venom.modifier) == (50, 3, -1)
    run(ch, "serpentstrike")
    venom = next(paf for paf in victim.affected if paf.type == "poison")
    assert (venom.level, venom.duration, venom.modifier, venom.location) == (52, 6, -2, merc.APPLY_STR)
    assert victim.affected_by & AffectFlag.POISON


def test_serpent_strike_needs_the_skill(players):
    ch = players("Asserp2", guild="ranger", level=50)
    ch.learned = {}
    assert run(ch, "serpentstrike") == "You don't know how to move with the speed of a serpent.\n"


def as_doors(room):
    open_door = next(door for door in range(4) if room.exit[door])
    closed = next((door for door in range(4) if not room.exit[door]), None)
    return open_door, closed


AS_DIRS = ("north", "east", "south", "west")


def test_clearbrush_checks_then_waits_for_room_affects(players, monkeypatch):
    ch = players("Asbrush", guild="ranger", level=51)
    ch.learned = {"clear brush": 100}
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_INSIDE)
    assert run(ch, "clearbrush north") == "You must be in the wilderness to clear brush.\n"
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FOREST)
    assert run(ch, "clearbrush up") == "Invalid direction.\n"
    open_door, closed = as_doors(ch.in_room)
    assert run(ch, "clearbrush " + AS_DIRS[open_door]) == "That way is already clear!\n"
    if closed is not None:
        assert run(ch, "clearbrush " + AS_DIRS[closed]) == (
            "The clear brush skill does not work yet: it needs KBK's room affects and rooms made in play.\n"
        )


def test_dragsnare_checks_then_waits_for_room_affects(players, monkeypatch):
    ch = players("Assnare", guild="ranger", level=50)
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_INSIDE)
    assert run(ch, "dragsnare north") == "You must be in the wilds to set a dragging snare.\n"
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FIELD)
    open_door, closed = as_doors(ch.in_room)
    assert run(ch, "dragsnare " + AS_DIRS[open_door]) == "The dragsnare skill does not work yet: it needs KBK's room affects.\n"
    if closed is not None:
        assert run(ch, "dragsnare " + AS_DIRS[closed]) == "Alas, you cannot go that way.\n"
