"""KBK's special procedures of blows and fighters (specials/specials_fighters.py)."""

import pytest
from helpers import pin_bits, spawn_item, spawn_mob

from rom24 import api, const, fight, game_utils, handler_magic, instance, merc, special
from rom24.flags import AffectFlag, ImmFlag

CITYGUARD, STAFF = 3060, 3022


def kstate():
    return api.pack_module("kbk/lib/state.py")


def kfight():
    return api.pack_module("kbk/lib/fight.py")


def helpers():
    return api.pack_module("kbk/lib/specials_helpers.py")


def fighters():
    return api.pack_module("kbk/specials/specials_fighters.py")


@pytest.fixture
def mob(booted_world):
    """mob(ch, spec, level=50): a cityguard by ``ch`` with that special
    procedure, much life and no resistance."""
    made = []

    def make(ch, spec=None, level=50, vnum=CITYGUARD):
        it = spawn_mob(vnum, ch.in_room, level=level)
        it.spec_fun = spec
        it.hit = it.max_hit = 100000
        it.imm_flags = it.res_flags = it.vuln_flags = ImmFlag(0)
        it.affected_by = AffectFlag(0)
        made.append(it)
        return it

    yield make
    for it in list(instance.characters.values()):
        if it.is_npc() and (it in made or it.vnum == 2926):
            it.fighting = None
            it.extract(True)


@pytest.fixture
def casts(monkeypatch):
    """casts(*names): each spell of those names only notes its casts."""

    def watch(*names):
        seen = []
        for name in names:
            row = const.skill_table[name]

            def note(sn, level, ch, victim, target, name=name):
                seen.append((name, sn, level, ch, victim))

            monkeypatch.setitem(const.skill_table, name, row.model_copy(update={"spell_fun": note}))
        return seen

    return watch


@pytest.fixture
def done(monkeypatch):
    """What the specials have mobs do (do_x), say and yell, as (kind, who, text)."""
    seen = []
    monkeypatch.setattr(helpers(), "do", lambda ch, command, argument="": seen.append((command, ch, argument)))
    monkeypatch.setattr(helpers(), "say", lambda ch, text: seen.append(("say", ch, text)))
    monkeypatch.setattr(helpers(), "myell", lambda ch, text: seen.append(("myell", ch, text)))
    return seen


@pytest.fixture
def specs(monkeypatch):
    """specs(*names): those special procedures only note that they ran."""

    def watch(*names):
        seen = []
        for name in names:
            monkeypatch.setitem(special.spec_table, name, lambda ch, name=name: seen.append(name) or True)
        return seen

    return watch


@pytest.fixture
def no_blows(monkeypatch):
    """KBK's blows and damage only note themselves: (kind, ch, victim, dam or dt, noun)."""
    seen = []
    f = kfight()
    monkeypatch.setattr(f, "one_hit_new", lambda ch, v, dt, sp, bl, add, mult, noun: seen.append(("hit", ch, v, dt, mult, noun)))
    monkeypatch.setattr(f, "one_hit", lambda ch, v, dt: seen.append(("hit", ch, v, dt, 1, None)))
    monkeypatch.setattr(f, "damage", lambda ch, v, dam, dt, kind, show=True: seen.append(("damage", ch, v, dam, dt)) or True)
    monkeypatch.setattr(
        f, "damage_new", lambda ch, v, dam, dt, kind, show, bl, add, mult, noun: seen.append(("new", ch, v, dam, noun)) or True
    )
    return seen


def rolls(monkeypatch, *ranges, percent=(), bits=()):
    """Pin the draws: number_range gives ``ranges`` in turn (then its low),
    number_percent ``percent`` (then 50), number_bits ``bits`` (then 0)."""
    queue, pct, bit = list(ranges), list(percent), list(bits)

    def number_range(low, high):
        if low == high or high < low:
            return low
        return queue.pop(0) if queue else low

    monkeypatch.setattr(game_utils, "number_range", number_range)
    monkeypatch.setattr(game_utils, "number_percent", lambda: pct.pop(0) if pct else 50)
    pin_bits(monkeypatch, lambda width: bit.pop(0) if bit else 0)


def fight_each_other(ch, victim):
    ch.fighting = victim
    victim.fighting = ch
    ch.position = victim.position = merc.POS_FIGHTING


def alone(ch, mob, spec_name):
    """``ch`` and a new mob in a room where no one else is, the player the
    newest arrival (the first of the room's people)."""
    room = next(r for r in instance.rooms.values() if not r.people and r.vnum > 3000)
    it = mob(ch, spec_name)
    helpers().move_to(it, room)
    helpers().move_to(ch, room)
    fight_each_other(ch, it)
    return it


def spec(name):
    return special.spec_table[name]


def text(ch):
    out = "".join(ch.captured)
    ch.captured.clear()
    return out


# --- flurry, pincer, drum ----------------------------------------------------------------------


def test_flurry_hits_and_misses(players, mob, no_blows, monkeypatch):
    ch = players("Spflurry")
    it = mob(ch, "spec_flurry")
    fight_each_other(ch, it)
    rolls(monkeypatch, 5, percent=[10, 50, 90, 50, 50, 50])
    assert spec("spec_flurry")(it) is True
    assert [blow[0] for blow in no_blows] == ["hit", "damage", "hit", "hit", "hit"]
    assert no_blows[0][3] == "flurry" and no_blows[1][3] == 0
    assert it.wait == 3 * merc.PULSE_VIOLENCE
    assert "begins a wild flurry of attacks!" in text(ch)


def test_flurry_holds_back_past_30(players, mob, no_blows, monkeypatch):
    ch = players("Spflurry2")
    it = mob(ch, "spec_flurry")
    fight_each_other(ch, it)
    rolls(monkeypatch, percent=[31])
    assert spec("spec_flurry")(it) is True and no_blows == []
    it.fighting = None
    ch.fighting = None
    it.position = merc.POS_STANDING
    assert spec("spec_flurry")(it) is False


def test_pincer_two_blows(players, mob, no_blows, monkeypatch):
    ch = players("Sppincer")
    it = mob(ch, "spec_pincer")
    fight_each_other(ch, it)
    rolls(monkeypatch, percent=[10, 50, 50])
    assert spec("spec_pincer")(it) is True
    assert [b[3] for b in no_blows] == ["pincer", "pincer"]
    assert "pincers his between his axes!" in text(ch)


def test_drum_ends_with_a_hard_pincer(players, mob, no_blows, monkeypatch):
    ch = players("Spdrum")
    it = mob(ch, "spec_drum")
    fight_each_other(ch, it)
    rolls(monkeypatch, 3, percent=[10, 96, 50, 50])
    assert spec("spec_drum")(it) is True
    assert [b[0] for b in no_blows] == ["damage", "hit", "hit", "hit"]
    assert no_blows[-1][3:5] == ("pincer", 150)
    assert "drums at you with" in text(ch)


def test_rager_lothar_cire_tara_call_the_others(players, mob, specs, done, monkeypatch):
    ch = players("Sprager")
    it = mob(ch, "spec_rager")
    fight_each_other(ch, it)
    seen = specs("spec_flurry", "spec_pincer", "spec_goodie", "spec_drum")
    rolls(monkeypatch, 2, percent=[1])
    assert spec("spec_rager")(it) is True
    assert spec("spec_lothar")(it) is True
    assert spec("spec_cire")(it) is True
    assert spec("spec_tara")(it) is True
    assert seen == ["spec_pincer", "spec_goodie", "spec_flurry", "spec_goodie", "spec_drum", "spec_flurry"]
    assert done == [("yell", it, "With the power of Infinity I will destroy you, Obsidian Prince!")]


def test_goodie_slays_the_saintly(players, mob, monkeypatch):
    ch = players("Spgoodie")
    it = mob(ch, "spec_goodie")
    fight_each_other(ch, it)
    died = []
    monkeypatch.setattr(helpers(), "raw_kill", lambda killer, victim: died.append((killer, victim)))
    ch.alignment = 999
    assert spec("spec_goodie")(it) is True and died == []
    ch.alignment = 1000
    assert spec("spec_goodie")(it) is True and died == [(it, ch)]
    assert "calls the wrath of an Immortal onto you." in text(ch)


def test_templar_and_omegus_use_skills(players, mob, done, specs, monkeypatch):
    ch = players("Sptemplar")
    it = mob(ch, "spec_templar")
    fight_each_other(ch, it)
    seen = specs("spec_drum")
    rolls(monkeypatch, 1, 5, 1, 4)
    assert spec("spec_templar")(it) is True
    assert spec("spec_templar")(it) is True
    assert spec("spec_omegus")(it) is True
    assert spec("spec_omegus")(it) is True
    assert [d[0] for d in done] == ["bash", "shove"] and done[1][2] == "Sptemplar"
    assert seen == ["spec_drum"]


def test_bounty_hunter_places_a_bounty(players, mob, specs, monkeypatch):
    ch = players("Spbounty")
    it = mob(ch, "spec_bounty_hunter")
    fight_each_other(ch, it)
    seen = specs("spec_drum", "spec_flurry")
    rolls(monkeypatch, percent=[6, 50, 29])
    assert spec("spec_bounty_hunter")(it) is True
    assert kstate().char(ch).bounty == 500 and seen == ["spec_flurry"]
    assert "places a bounty of 500 gold on your head!" in text(ch)


# --- the destructor -------------------------------------------------------------------------------


def test_destructor_picks_a_move(players, mob, specs, monkeypatch):
    ch = players("Spdestr")
    it = mob(ch, "spec_destructor")
    fight_each_other(ch, it)
    seen = specs("spec_blitz", "spec_destructorcombo", "spec_destructorrage")
    rolls(monkeypatch, 0, 1, 2, percent=[59, 60, 84])
    assert all(spec("spec_destructor")(it) for _ in range(3))
    assert seen == ["spec_blitz", "spec_destructorrage"]


def test_destructorrage_strikes_and_is_struck_back(players, mob, no_blows, monkeypatch):
    ch = players("Sprage")
    it = alone(ch, mob, "spec_destructorrage")
    kstate().char(it).cabal = "rager"
    rolls(monkeypatch, 61, 62, 110, percent=[59])
    assert spec("spec_destructorrage")(it) is True
    assert [(b[1], b[3], b[4]) for b in no_blows] == [
        (it, 61, "berserker fury"), (it, 62, "berserker fury"), (ch, 110, "reprisal"),
    ]
    assert "begins attacking you in a berserker rage!" in text(ch)


def test_blitz_slams_the_first_one_here(players, mob, no_blows, monkeypatch):
    ch = players("Spblitz")
    it = alone(ch, mob, "spec_blitz")
    kstate().char(it).cabal = "rager"
    rolls(monkeypatch, percent=[50])
    assert spec("spec_blitz")(it) is True
    assert no_blows[0][0] == "damage" and no_blows[0][4] == "blitz"
    assert ch.wait == merc.PULSE_VIOLENCE and it.wait == 2 * merc.PULSE_VIOLENCE
    assert "pummels you to the ground with excruciating force!" in text(ch)


def test_destructorcombo_goes_as_far_as_its_roll(players, mob, no_blows, monkeypatch):
    ch = players("Spcombo")
    it = alone(ch, mob, "spec_destructorcombo")
    kstate().char(it).cabal = "rager"
    rolls(monkeypatch, 50, 50, 50, percent=[50])
    assert spec("spec_destructorcombo")(it) is True
    assert [b[4] for b in no_blows] == ["charge", "kick", "throw"]
    assert ch.wait == 3
    assert "Recovering, you land solidly on your feet" in text(ch)


# --- the Obsidian Palace and others -------------------------------------------------------------


def test_agamemnon_disembowels(players, mob, no_blows, done, monkeypatch):
    ch = players("Spagam")
    it = mob(ch, "spec_agamemnon")
    fight_each_other(ch, it)
    rolls(monkeypatch, 200, percent=[50, 60, 60, 80])
    assert spec("spec_agamemnon")(it) is True
    assert no_blows[0][3:] == (200, "disembowelment")
    assert sum(1 for paf in ch.affected if paf.type == "impale" and paf.modifier == -4) == 2
    assert "disembowels you with a sharp pincer" in text(ch)


def test_agamemnon_pincers(players, mob, no_blows, done, monkeypatch):
    ch = players("Spagam2")
    it = mob(ch, "spec_agamemnon")
    fight_each_other(ch, it)
    rolls(monkeypatch, 150, 200, percent=[1, 60, 59])
    assert spec("spec_agamemnon")(it) is True
    assert [b[4] for b in no_blows] == ["left pincer", "right pincer"] and ch.wait == 2 * merc.PULSE_VIOLENCE
    assert done[0][0] == "zecho"


def test_meph_burns_away_fire_shields_and_casts(players, mob, no_blows, casts, done, monkeypatch):
    ch = players("Spmeph")
    it = mob(ch, "spec_meph")
    fight_each_other(ch, it)
    helpers().affect(ch, "fireshield", level=50, duration=5)
    seen = casts("spire of flames")
    rolls(monkeypatch, 2)
    assert spec("spec_meph")(it) is True
    assert not ch.is_affected("fireshield") and seen[0][0] == "spire of flames" and done == [("say", it, "Burn!")]
    rolls(monkeypatch, 4, 250)
    assert spec("spec_meph")(it) is False
    assert no_blows[0][3:] == (250, "flames of the apocalypse") and ch.is_affected("incinerate")


def test_baalzebub_gouges_an_eye(players, mob, no_blows, monkeypatch):
    ch = players("Spbaal")
    it = mob(ch, "spec_baalzebub")
    fight_each_other(ch, it)
    rolls(monkeypatch, 0, percent=[50])
    assert spec("spec_baalzebub")(it) is True
    assert ch.is_affected(AffectFlag.BLIND) and no_blows[0][3:] == ("gouge", 120, "eye gouge")
    assert spec("spec_baalzebub")(it) is False  # the blind are left alone
    assert "You are blinded." in text(ch)


def test_obsidian_prince_counts_down_and_kills(players, mob, done, monkeypatch):
    ch = players("Spprince")
    it = alone(ch, mob, "spec_obsidian_prince")
    died = []
    monkeypatch.setattr(helpers(), "raw_kill", lambda killer, victim: died.append(victim))
    monkeypatch.setitem(fighters().TIMER, "obsidian prince", 46)
    assert spec("spec_obsidian_prince")(it) is True
    assert done == [("say", it, "The time of my ascension approaches!")]
    monkeypatch.setitem(fighters().TIMER, "obsidian prince", 2)
    assert spec("spec_obsidian_prince")(it) is True
    assert died == [ch] and fighters().TIMER["obsidian prince"] == 50
    assert "You feel your mind begin to disintegrate under the torments of Hell." in text(ch)


def test_golden_knight_jabs_and_casts(players, mob, no_blows, casts, monkeypatch):
    ch = players("Spgolden")
    it = mob(ch, "spec_golden_knight")
    fight_each_other(ch, it)
    seen = casts("ray of truth")
    rolls(monkeypatch, 1, 2, percent=[51, 50, 10, 50])
    assert spec("spec_golden_knight")(it) is True
    assert no_blows[0][3:] == (100, "dragonsword")
    assert spec("spec_golden_knight")(it) is True
    assert seen[0][0] == "ray of truth"
    assert "jabs viciously at you with his sword!" in text(ch)


def test_ishmael_brings_nightmares(players, mob, monkeypatch):
    ch = players("Spishmael")
    it = mob(ch, "spec_ishmael")
    fight_each_other(ch, it)
    hit = []
    monkeypatch.setattr(fight, "multi_hit", lambda a, v, dt: hit.append((a, v)))
    rolls(monkeypatch)
    assert spec("spec_ishmael")(it) is True
    nightmare = next(m for m in instance.characters.values() if m.is_npc() and m.vnum == 2926)
    assert nightmare.max_hit == 3500 and hit == [(nightmare, ch)]
    assert "Your worst nightmare steps from the shadows to confront you." in text(ch)
    assert spec("spec_ishmael")(it) is True and len(hit) == 1  # one is here already


# --- the other fighters ------------------------------------------------------------------------


def test_ranger_bearcharges_and_heals(players, mob, no_blows, monkeypatch):
    ch = players("Spranger")
    it = mob(ch, "spec_ranger")
    fight_each_other(ch, it)
    rolls(monkeypatch, 0, percent=[20])
    assert spec("spec_ranger")(it) is False  # nothing wielded
    sword = spawn_item(STAFF, it)
    monkeypatch.setattr(it, "get_eq", lambda where: sword if where == "main_hand" else None)
    it.hit = 1000
    rolls(monkeypatch, 2, percent=[20])
    assert spec("spec_ranger")(it) is True and it.hit == 1300
    assert "applies herbs to himself." in text(ch)
    rolls(monkeypatch, 1, 90, percent=[20])
    assert spec("spec_ranger")(it) is True and no_blows[-1][3:] == (90, "serpent strike")
    rolls(monkeypatch, 0, 60, percent=[20])
    assert spec("spec_ranger")(it) is True and no_blows[-1][3:] == (60, "bearcharge")
    assert ch.wait == 2 * merc.PULSE_VIOLENCE


def test_master_warrior_battle_cry_and_words(players, mob, done, monkeypatch):
    ch = players("Spmaster")
    it = mob(ch, "spec_master_warrior")
    fight_each_other(ch, it)
    rolls(monkeypatch, 4)
    assert spec("spec_master_warrior")(it) is True
    assert [paf.location for paf in it.affected if paf.type == "berserk"] == [merc.APPLY_DAMROLL, merc.APPLY_HITROLL]
    assert "lets out a savage battle cry!" in text(ch)
    rolls(monkeypatch, 5, 1)
    assert spec("spec_master_warrior")(it) is True and done == [("say", it, "Your form is pathetic.")]
    rolls(monkeypatch, 0)
    assert spec("spec_master_warrior")(it) is True and it.is_affected("reserved")


def test_marshall_punishes_a_criminal(players, mob, casts, specs, monkeypatch):
    ch = players("Spmarshall")
    it = mob(ch, "spec_marshall")
    fight_each_other(ch, it)
    seen = casts("hand of vengeance")
    drums = specs("spec_drum")
    rolls(monkeypatch, percent=[50])
    assert spec("spec_marshall")(it) is True and drums == ["spec_drum"] and seen == []
    ch.act |= kstate().flag(api.PlrFlag, "criminal")
    rolls(monkeypatch, percent=[50])
    assert spec("spec_marshall")(it) is True and seen[0][0] == "hand of vengeance"
    assert "points at you and says, 'Defend the Protectorate!" in text(ch)
    ch.fighting = None  # it fights, but no one here fights it: KBK would hang
    assert spec("spec_marshall")(it) is False


def test_monk_and_chimera(players, mob, done, casts, monkeypatch):
    ch = players("Spmonk")
    it = mob(ch, "spec_monk")
    fight_each_other(ch, it)
    seen = casts("fire breath")
    rolls(monkeypatch, 1, 1, 0)
    assert spec("spec_monk")(it) is True
    assert spec("spec_chimera")(it) is True
    assert spec("spec_chimera")(it) is True
    assert [d[0] for d in done] == ["throw", "ram"] and done[1][2] == "Spmonk"
    assert seen and seen[0][4] is ch
    assert "dragon head opens it's giant maw." in text(ch)


def test_titan_crushes(players, mob, no_blows, monkeypatch):
    ch = players("Sptitan")
    it = mob(ch, "spec_titan")
    fight_each_other(ch, it)
    rolls(monkeypatch, 1, percent=[50, 100])
    monkeypatch.setattr(handler_magic, "saves_spell", lambda level, victim, kind: False)
    assert spec("spec_titan")(it) is True
    assert no_blows[0][4] == "crush" and it.wait == 24 and ch.wait == 12
    assert "grabs hold of you and slams you to the ground!" in text(ch)


def test_titan_yells_out_of_a_fight(players, mob, done, monkeypatch):
    ch = players("Sptitan2")
    it = mob(ch, "spec_titan")
    rolls(monkeypatch, 3, percent=[5])
    assert spec("spec_titan")(it) is True and it.is_affected("trophy")
    assert done == [("yell", it, "I shall crush you like twigs and feast on your corpses mortal fools!")]
    assert spec("spec_titan")(it) is False


def test_cockatrice_petrifies(players, mob, monkeypatch):
    ch = players("Spcock")
    it = mob(ch, "spec_cockatrice")
    fight_each_other(ch, it)
    rolls(monkeypatch, percent=[24])
    assert spec("spec_cockatrice")(it) is True
    paf = next(paf for paf in ch.affected if paf.type == "hold person")
    assert kstate().affect(paf).name == "petrification" and paf.duration == 0
    assert "petrifies you with its piercing gaze!" in text(ch)


def test_practice_dummy_heals_whole(players, mob):
    it = mob(players("Spdummy"), "spec_practice_dummy")
    assert spec("spec_practice_dummy")(it) is False
    it.hit = 5
    assert spec("spec_practice_dummy")(it) is True and it.hit == it.max_hit


def test_healer_mercenary_casts_on_its_master(players, mob, casts, monkeypatch):
    ch = players("Sphealer")
    it = mob(ch, "spec_healer_mercenary")
    it.master = ch.instance_id
    seen = casts("fly", "heal", "cure critical")
    rolls(monkeypatch, 0, percent=[39])
    assert spec("spec_healer_mercenary")(it) is True and seen[0][0] == "fly"
    ch.affected_by |= AffectFlag.FLYING
    rolls(monkeypatch, 0, percent=[39])
    assert spec("spec_healer_mercenary")(it) is False  # a heal, but its master is well
    ch.hit = 100
    rolls(monkeypatch, 4, percent=[39])
    assert spec("spec_healer_mercenary")(it) is True and seen[-1][0] == "cure critical"
    assert "eyes for a moment and nods at you." in text(ch)


def test_elemental_casts_its_element(players, mob, casts, monkeypatch):
    ch = players("Spelem")
    it = mob(ch, "spec_elemental", vnum=2904)
    fight_each_other(ch, it)
    seen = casts("windwall")
    rolls(monkeypatch, percent=[65])
    assert spec("spec_elemental")(it) is False
    assert seen[0][0] == "windwall" and it.wait == const.skill_table["windwall"].beats
