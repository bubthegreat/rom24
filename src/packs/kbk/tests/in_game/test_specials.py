"""KBK's special procedures (specials/), the spells and the command of
special.c (spells/specials_spells.py, commands/specials_ram.py) and their
shared code (lib/specials_helpers.py)."""

from types import SimpleNamespace

import pytest
from helpers import pin_bits, pin_range, run, spawn_item, spawn_mob

from rom24 import api, const, fight, game_utils, handler_magic, hooks, instance, merc, special
from rom24.flags import AffectFlag, ImmFlag

CITYGUARD, STAFF = 3060, 3022
SLAYER = 2920
NIGHTMARE = 2926  # spec_ishmael's phantasmal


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
    """mob(ch, spec, level=50, vnum=CITYGUARD): a mob by ``ch`` with that
    special procedure, much life and no resistance. It, and the slayers and
    nightmares the specials call, are gone after the test."""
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
        if it.is_npc() and (it in made or it.vnum in (SLAYER, NIGHTMARE)):
            it.fighting = None
            it.extract(True)


@pytest.fixture
def casts(monkeypatch):
    """casts(*names): each spell of those names only notes its casts, in a
    list of (spell, sn, level, caster, victim) that it returns."""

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
def yells(monkeypatch):
    """The yells that the game makes (do_myell), as (who, text)."""
    heard = []
    monkeypatch.setattr(api.pack_module("kbk/lib/extra_helpers.py"), "myell", lambda ch, text: heard.append((ch, text)))
    return heard


@pytest.fixture
def says(monkeypatch):
    """What mobs say (do_say), as (who, text)."""
    heard = []
    monkeypatch.setattr(helpers(), "say", lambda ch, text: heard.append((ch, text)))
    return heard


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
def done(monkeypatch):
    """What the specials have mobs do (do_x), say and yell, as (kind, who, text)."""
    seen = []
    monkeypatch.setattr(
        api.pack_module("kbk/lib/state.py"), "do", lambda ch, command, argument="": seen.append((command, ch, argument))
    )
    monkeypatch.setattr(helpers(), "say", lambda ch, text: seen.append(("say", ch, text)))
    monkeypatch.setattr(
        api.pack_module("kbk/lib/extra_helpers.py"), "myell", lambda ch, text: seen.append(("myell", ch, text))
    )
    return seen


@pytest.fixture
def no_blows(monkeypatch):
    """KBK's blows and damage only note themselves: (kind, ch, victim, dam or dt, noun)."""
    seen = []
    f = kfight()
    monkeypatch.setattr(
        f, "one_hit_new", lambda ch, v, dt, sp, bl, add, mult, noun: seen.append(("hit", ch, v, dt, mult, noun))
    )
    monkeypatch.setattr(f, "one_hit", lambda ch, v, dt: seen.append(("hit", ch, v, dt, 1, None)))
    monkeypatch.setattr(
        f, "damage", lambda ch, v, dam, dt, kind, show=True: seen.append(("damage", ch, v, dam, dt)) or True
    )
    monkeypatch.setattr(
        f,
        "damage_new",
        lambda ch, v, dam, dt, kind, show, bl, add, mult, noun: seen.append(("new", ch, v, dam, noun)) or True,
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


def rolls_by(table, default=1):
    """A pin for number_range: ``table`` maps (low, high) to the roll."""
    return lambda low, high: table.get((low, high), default)


def fight_each_other(ch, victim):
    ch.fighting = victim
    victim.fighting = ch
    ch.position = victim.position = merc.POS_FIGHTING


def alone(ch, mob, spec_name):
    """``ch`` and a new mob in a room where no one else is, the player the
    newest arrival (the first of the room's people)."""
    room = next(r for r in instance.rooms.values() if not r.people and r.vnum > 3000)
    it = mob(ch, spec_name)
    kstate().move(it, room)
    kstate().move(ch, room)
    fight_each_other(ch, it)
    return it


def spec(name):
    return special.spec_table[name]


def text(ch):
    out = "".join(ch.captured)
    ch.captured.clear()
    return out


# --- when a special procedure runs, and the stock ones KBK changed -----------------------------


def test_a_mob_that_waits_does_not_run_its_special(players, mob):
    """KBK update.c 580: the special procedure runs only while the mob does
    not wait."""
    guard = mob(players("Specwait"))
    assert hooks.special_may_run(guard) is True
    guard.wait = 2
    assert hooks.special_may_run(guard) is False


def test_dragon_breath_is_cast_through_the_table(players, mob, casts, monkeypatch):
    ch = players("Specdragon")
    dragon = mob(ch, "spec_breath_fire")
    fight_each_other(ch, dragon)
    seen = casts("fire breath")
    pin_bits(monkeypatch, lambda width: 0)
    assert spec("spec_breath_fire")(dragon) is True
    assert seen == [("fire breath", "fire breath", 50, dragon, ch)]


def test_cast_cleric_blinds_where_stock_curses(players, mob, casts, monkeypatch):
    """KBK special.c 674: number_bits(4) 5 is blindness (stock: curse)."""
    ch = players("Speccleric")
    cleric = mob(ch, "spec_cast_cleric")
    fight_each_other(ch, cleric)
    seen = casts("blindness", "curse")
    rolls = iter([0, 5])  # the pick of the victim, then the spell
    pin_bits(monkeypatch, lambda width: next(rolls))
    assert spec("spec_cast_cleric")(cleric) is True
    assert seen == [("blindness", "blindness", 50, cleric, ch)]


def test_cast_mage_and_undead_have_kbks_lists(players, mob, casts, monkeypatch):
    ch = players("Specmage")
    mage = mob(ch, "spec_cast_mage")
    fight_each_other(ch, mage)
    seen = casts("fire and ice", "harm")
    rolls = iter([0, 8, 0, 15])
    pin_bits(monkeypatch, lambda width: next(rolls))
    assert spec("spec_cast_mage")(mage) is True
    mage.spec_fun = "spec_cast_undead"
    assert spec("spec_cast_undead")(mage) is True
    assert [cast[0] for cast in seen] == ["fire and ice", "harm"]


def test_cast_adept_nods_at_a_young_player(players, mob, casts, monkeypatch, said):
    ch = players("Specadept", level=5)
    adept = mob(ch, "spec_cast_adept")
    seen = casts("bless")
    rolls = iter([0, 1])
    pin_bits(monkeypatch, lambda width: next(rolls))
    assert spec("spec_cast_adept")(adept) is True
    assert seen == [("bless", "bless", 50, adept, ch)]
    assert "the cityguard closes his eyes for a moment and nods at you" in said(ch).lower()


def test_the_guard_and_executioner_go_for_a_criminal(players, mob, said, yells):
    ch = players("Speccrim")
    guard = mob(ch, "spec_guard")
    heard = yells
    assert spec("spec_guard")(guard) is False
    ch.act |= kstate().flag(api.PlrFlag, "criminal")
    assert spec("spec_guard")(guard) is True
    assert heard == [(guard, "Speccrim is a criminal!  PROTECT THE INNOCENT!!")]
    assert guard.fighting is ch
    other = mob(ch, "spec_executioner")
    assert spec("spec_executioner")(other) is True
    assert heard[-1] == (other, "Speccrim is a criminal!  PROTECT THE INNOCENT!  MORE BLOOOOD!!!")


def test_spec_poison_bites_by_kbks_odds(players, mob, casts, monkeypatch, said):
    ch = players("Specpoison")
    snake = mob(ch, "spec_poison")
    fight_each_other(ch, snake)
    seen = casts("poison")
    pin_range(monkeypatch, lambda low, high: 70 if low == 60 else 71)
    assert spec("spec_poison")(snake) is False  # 71 > 70
    pin_range(monkeypatch, lambda low, high: 70)
    assert spec("spec_poison")(snake) is True
    assert "bites you!" in said(ch)
    assert seen and seen[0][0] == "poison"


def test_spec_thief_takes_gold_and_no_silver(players, mob, monkeypatch):
    ch = players("Specthief")
    thief = mob(ch, "spec_thief", level=20)
    ch.gold, ch.silver = 1000, 1000
    pin_bits(monkeypatch, lambda width: 0)
    pin_range(monkeypatch, lambda low, high: 10 if high == 20 else 1)
    ch.position = merc.POS_SLEEPING
    assert spec("spec_thief")(thief) is True
    assert ch.gold == 1000 - 1000 * 10 // 100 and ch.silver == 1000


def test_spec_troll_does_nothing_as_in_kbk(players, mob):
    """KBK's spec_troll returns FALSE before all else."""
    ch = players("Spectroll")
    troll = mob(ch, "spec_troll")
    fight_each_other(ch, troll)
    assert spec("spec_troll")(troll) is False


# --- the spells and the command of special.c ---------------------------------------------------


def test_the_spells_have_code_under_their_rows(booted_world):
    for name in ("flame scorch", "unholy fire", "acid spit"):
        assert callable(const.skill_table[name].spell_fun)
    assert const.skill_table["acid spit"].msg_off == "The acid in your eyes washes out."


def test_acid_spit_burns_and_blinds(players, mob, said, monkeypatch):
    ch = players("Specspit")
    troll = mob(ch)
    pin_range(monkeypatch, lambda low, high: high)  # no save (100), 4d5 is 20
    const.skill_table["acid spit"].spell_fun("acid spit", 50, troll, ch, merc.TARGET_CHAR)
    out = said(ch)
    assert "spits out a spray of burning acid!" in out
    assert "You are blinded by the searing acid!" in out
    assert ch.is_affected(AffectFlag.BLIND)
    paf = next(paf for paf in ch.affected if paf.type == "acid spit")
    assert (paf.duration, paf.location, paf.modifier) == (1, merc.APPLY_HITROLL, -2)
    assert kstate().affect(paf).aftype == kstate().AFT_MALADY


def test_acid_spit_saved_does_no_harm(players, mob, monkeypatch):
    ch = players("Specspit")
    troll = mob(ch)
    pin_range(monkeypatch, lambda low, high: low)  # saved
    hit = ch.hit
    const.skill_table["acid spit"].spell_fun("acid spit", 50, troll, ch, merc.TARGET_CHAR)
    assert ch.hit == hit and not ch.is_affected(AffectFlag.BLIND)


def test_flame_scorch_burns_all_but_the_caster_and_shatters_bones(players, mob, said, monkeypatch):
    ch = players("Specscorch")
    hydra = mob(ch)
    pin_range(monkeypatch, lambda low, high: high)  # no save; 12 dice of 12
    hit = ch.hit
    const.skill_table["flame scorch"].spell_fun("flame scorch", 50, hydra, None, merc.TARGET_NONE)
    assert "strafes the room in a crossfire of searing blue-green fire!" in said(ch)
    assert ch.hit < hit
    assert hydra.hit == hydra.max_hit


def test_unholy_fire_spares_those_of_the_casters_cabal(players, mob, said, monkeypatch):
    """KBK: vch->cabal == ch->cabal is spared; with no cabals, everyone is."""
    ch = players("Specunholy")
    angel = mob(ch)
    pin_range(monkeypatch, lambda low, high: high)
    hit = ch.hit
    const.skill_table["unholy fire"].spell_fun("unholy fire", 60, angel, None, merc.TARGET_CHAR)
    assert "Black flames erupt from the ground to engulf the room!" in said(ch)
    assert ch.hit == hit
    kstate().char(ch).cabal = "rager"
    const.skill_table["unholy fire"].spell_fun("unholy fire", 60, angel, None, merc.TARGET_CHAR)
    assert ch.hit < hit


def test_ram_needs_the_skill_and_slams(players, mob, said, monkeypatch):
    ch = players("Specram")
    target = mob(ch)
    target.sex = merc.SEX_MALE  # $M: "him"
    assert run(ch, "ram") == "Huh?\n"
    ch.learned["ram"] = 75
    assert run(ch, "ram") == "You aren't fighting anyone.\n"
    pin_range(monkeypatch, lambda low, high: 1)  # does not evade; 4 dice of 1
    out = run(ch, "ram cityguard")
    assert "You slam your goat head into the cityguard, sending him sprawling!" in out
    assert "Your ramming" in out and target.hit < target.max_hit
    assert ch.wait == 2 * merc.PULSE_VIOLENCE and target.wait == 2 * merc.PULSE_VIOLENCE


def test_ram_misses_when_evaded(players, mob, monkeypatch):
    ch = players("Specram")
    ch.learned["ram"] = 75
    target = mob(ch)
    pin_range(monkeypatch, lambda low, high: 100)
    out = run(ch, "ram cityguard")
    assert "You bring your goat's head around violently but miss." in out
    assert target.hit == target.max_hit and target.wait == 0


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
    it.sex = merc.SEX_MALE  # $s: "his", whatever sex the guard was made with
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
    monkeypatch.setattr(
        api.pack_module("kbk/lib/fight.py"), "raw_kill", lambda killer, victim: died.append((killer, victim))
    )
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
        (it, 61, "berserker fury"),
        (it, 62, "berserker fury"),
        (ch, 110, "reprisal"),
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
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = players("Spmeph")
    it = mob(ch, "spec_meph")
    fight_each_other(ch, it)
    ch.affect_add(handler.init_affect("fireshield", 50, 5))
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
    monkeypatch.setattr(api.pack_module("kbk/lib/fight.py"), "raw_kill", lambda killer, victim: died.append(victim))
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


# --- the law and the bishops ----------------------------------------------------------------


def test_enforcer_leaves_a_criminal_leader_and_attacks_a_criminal(players, mob, said, yells):
    ch = players("Spcenf")
    guard = mob(ch, "spec_enforcer")
    guard.leader = ch.instance_id
    guard.affected_by |= AffectFlag.CHARM
    ch.act |= kstate().flag(api.PlrFlag, "criminal")
    assert spec("spec_enforcer")(guard) is True
    assert "Guards will not follow a CRIMINAL!" in said(ch)
    assert not guard.affected_by & AffectFlag.CHARM
    assert yells == [(guard, "Spcenf is a criminal!  PROTECT THE INNOCENT!!")]
    assert guard.fighting is ch


def test_bishop_with_the_sceptre_speaks_and_else_casts_as_a_cleric(players, mob, says, specs, monkeypatch):
    ch = players("Spcbish")
    bishop = mob(ch, "spec_bishop")
    fight_each_other(ch, bishop)
    seen = specs("spec_cast_cleric")
    assert spec("spec_bishop")(bishop) is True and seen == ["spec_cast_cleric"]
    bishop.get_eq = lambda where: SimpleNamespace(vnum=23263) if where == "held" else None
    pin_bits(monkeypatch, lambda width: 0)
    pin_range(monkeypatch, lambda low, high: 10)
    assert spec("spec_bishop")(bishop) is True
    assert says == [(bishop, "I am the wrath of god")]


def test_godfather_picks_a_player_and_casts_nothing(players, mob, monkeypatch):
    """gsn_revolt is never given a skill in KBK: "reserved" does nothing."""
    ch = players("Spcgod")
    boss = mob(ch, "spec_godfather")
    pin_bits(monkeypatch, lambda width: 0)
    fight_each_other(ch, boss)
    hit = ch.hit
    assert spec("spec_godfather")(boss) is True
    assert ch.hit == hit
    ch.fighting = None
    assert spec("spec_godfather")(boss) is False


# --- spell pickers ----------------------------------------------------------------------------


def test_preserver_casts_firestream_at_63(players, mob, casts, monkeypatch):
    ch = players("Spcpres")
    it = mob(ch, "spec_preserver")
    fight_each_other(ch, it)
    seen = casts("firestream")
    pin_bits(monkeypatch, lambda width: 0)
    pin_range(monkeypatch, rolls_by({(0, 6): 3}))
    assert spec("spec_preserver")(it) is True
    assert seen == [("firestream", "firestream", 63, it, ch)]


def test_fallen_angel_burns_with_no_victim(players, mob, casts, says, monkeypatch):
    ch = players("Spcangel")
    it = mob(ch, "spec_fallen_angel")
    fight_each_other(ch, it)
    seen = casts("unholy fire")
    pin_range(monkeypatch, lambda low, high: 5)
    assert spec("spec_fallen_angel")(it) is True
    assert says == [(it, "Burn in Hell!")]
    assert seen == [("unholy fire", "unholy fire", 60, it, None)]
    pin_range(monkeypatch, lambda low, high: 50)
    assert spec("spec_fallen_angel")(it) is False


def _other_room(room):
    return next(r for r in instance.rooms.values() if r is not room and r.area == room.area)


def test_darokin_summons_the_one_it_fought(players, mob, yells, monkeypatch, said):
    ch = players("Spcdaro")
    it = mob(ch, "spec_darokin")
    here = it.in_room
    kstate().move(ch, _other_room(here))
    kstate().char(it).last_fought = ch.instance_id
    pin_range(monkeypatch, lambda low, high: 7 if high == 8 else 100)
    assert spec("spec_darokin")(it) is True
    assert ch.in_room is here
    assert "has summoned you!" in said(ch)
    assert yells == [(ch, "Help! I'm being summoned by %s!" % it.short_descr)]


def test_darokin_in_a_fight_casts(players, mob, casts, monkeypatch):
    ch = players("Spcdaro2")
    it = mob(ch, "spec_darokin")
    fight_each_other(ch, it)
    seen = casts("fireball")
    pin_bits(monkeypatch, lambda width: 0)
    pin_range(monkeypatch, rolls_by({(0, 8): 7, (0, 9): 2}))
    assert spec("spec_darokin")(it) is True
    assert seen == [("fireball", "fireball", 50, it, ch)]


def test_bane_casts_or_calls_a_slayer(players, mob, casts, monkeypatch, said):
    ch = players("Spcbane")
    it = mob(ch, "spec_bane")
    fight_each_other(ch, it)
    seen = casts("fireball")
    pin_bits(monkeypatch, lambda width: 0)
    pin_range(monkeypatch, lambda low, high: 45)
    assert spec("spec_bane")(it) is True
    assert seen == [("fireball", "fireball", 50, it, ch)]
    pin_range(monkeypatch, lambda low, high: 60)
    assert spec("spec_bane")(it) is True
    assert "a dark figure materialises beside" in said(ch)
    slayer = next(v for v in kstate().people(it.in_room) if v.is_npc() and v.vnum == SLAYER)
    assert slayer.master == it.instance_id and slayer.affected_by & AffectFlag.CHARM
    assert spec("spec_bane")(it) is False  # one slayer is enough


def test_rakshasas_pick_a_foe_and_do_nothing_more(players, mob, monkeypatch):
    ch = players("Spcraks")
    it = mob(ch)
    fight_each_other(ch, it)
    for name in ("spec_rakshasa", "spec_rakshasa_royal", "spec_rakshasa_lich"):
        pin_bits(monkeypatch, lambda width: 0)
        assert spec(name)(it) is True
        pin_bits(monkeypatch, lambda width: 1)
        assert spec(name)(it) is False


def test_room_throw_never_throws(players, mob, monkeypatch):
    ch = players("Spcthrow")
    it = mob(ch, "spec_room_throw")
    fight_each_other(ch, it)
    drawn = []
    pin_bits(monkeypatch, lambda width: drawn.append(width) or 0)
    assert spec("spec_room_throw")(it) is False
    assert drawn == [2] and ch.in_room is it.in_room


def test_beholder_turns_three_eyes(players, mob, casts, monkeypatch, said):
    ch, other = players("Spcbeh"), players("Spcbeh2")
    it = mob(ch, "spec_beholder")
    fight_each_other(ch, it)
    other.fighting = it
    seen = casts("blindness", "harm", "fireball")
    pin_range(monkeypatch, lambda low, high: 1)
    bits = iter([0, 2, 0, 7])
    pin_bits(monkeypatch, lambda width: next(bits))
    assert spec("spec_beholder")(it) is True
    first, second = (v for v in kstate().people(it.in_room) if v in (ch, other))
    assert seen == [
        ("blindness", "blindness", 50, it, first),
        ("harm", "blindness", 50, it, second),  # KBK tells it the first eye's sn
        ("fireball", "fireball", 50, it, first),
    ]
    assert "turns one of it's eyestalks upon" in said(other) + said(ch)


def test_deathknight_says_die_and_falls_back_to_room_throw(players, mob, casts, says, monkeypatch):
    ch = players("Spcdk")
    it = mob(ch, "spec_deathknight")
    fight_each_other(ch, it)
    seen = casts("power word kill")
    pin_bits(monkeypatch, lambda width: 0)
    pin_range(monkeypatch, lambda low, high: 0)
    assert spec("spec_deathknight")(it) is True
    assert says == [(it, "Die!")] and seen == [("power word kill", "power word kill", 50, it, ch)]
    pin_bits(monkeypatch, lambda width: 1)
    assert spec("spec_deathknight")(it) is False


def test_spectre_king_casts_cone_of_cold(players, mob, casts, monkeypatch):
    ch = players("Spcspk")
    it = mob(ch, "spec_spectre_king")
    fight_each_other(ch, it)
    seen = casts("cone of cold", "frost breath")
    pin_bits(monkeypatch, lambda width: 0)
    pin_range(monkeypatch, rolls_by({(0, 8): 4}))
    assert spec("spec_spectre_king")(it) is True
    pin_range(monkeypatch, rolls_by({(0, 8): 8}))
    assert spec("spec_spectre_king")(it) is True
    assert [c[0] for c in seen] == ["cone of cold", "frost breath"]


def test_hydra_slips_away_or_scorches(players, mob, casts, monkeypatch, said):
    ch = players("Spchyd")
    it = mob(ch, "spec_hydra")
    fight_each_other(ch, it)
    seen = casts("flame scorch")
    pin_range(monkeypatch, lambda low, high: 1 if high == 100 else 2)
    assert spec("spec_hydra")(it) is True
    assert "The hydra's heads swing around and rise up above you." in said(ch)
    assert seen == [("flame scorch", "flame scorch", 50, it, ch)]
    it.fighting, it.position = None, merc.POS_STANDING
    ch.fighting = None
    pin_range(monkeypatch, lambda low, high: 50)
    assert spec("spec_hydra")(it) is True
    assert "slips back to where it came" in said(ch)
    assert it.instance_id not in instance.characters


def test_valere_knight_fades_away(players, mob, said, monkeypatch):
    ch = players("Spcval")
    it = mob(ch, "spec_valere_knight")
    pin_range(monkeypatch, lambda low, high: 95)
    assert spec("spec_valere_knight")(it) is True
    assert "slowly fades away once again" in said(ch)
    assert it.instance_id not in instance.characters


def test_valere_knight_strikes_the_lord_of_darkness(players, mob, says, monkeypatch):
    ch = players("Spcval2")
    it = mob(ch, "spec_valere_knight")
    bane = mob(ch)
    vnum, bane.vnum = bane.vnum, 13718
    fight_each_other(it, bane)
    pin_range(monkeypatch, lambda low, high: 1 if high == 100 else 0)
    assert spec("spec_valere_knight")(it) is True
    bane.vnum = vnum  # its own again, for its extraction
    assert says == [(it, "Pay for your evil against my people Lord of Darkness!")]


def test_bone_demon_flails_and_explodes(players, mob, said, monkeypatch):
    ch = players("Spcbone")
    it = mob(ch, "spec_bone_demon")
    fight_each_other(ch, it)
    pin_bits(monkeypatch, lambda width: 0)
    pin_range(monkeypatch, lambda low, high: 1)
    hit = ch.hit
    assert spec("spec_bone_demon")(it) is True
    assert "$n's arms reach out and flail across your body!".replace("$n's", "") in said(ch)
    assert ch.hit < hit
    it.hit = 100
    pin_range(monkeypatch, lambda low, high: 7 if high == 7 else 1)
    assert spec("spec_bone_demon")(it) is True
    assert "explodes into shards of shattered bone!" in said(ch)
    assert it.instance_id not in instance.characters


def test_drannor_wraith_sinks_away(players, mob, said, monkeypatch):
    ch = players("Spcwraith")
    it = mob(ch, "spec_drannor_wraith")
    pin_range(monkeypatch, lambda low, high: 50)
    assert spec("spec_drannor_wraith")(it) is True
    assert "slowly sinks into the ground with a long sad sigh." in said(ch)


# --- Arkham's legion --------------------------------------------------------------------------


def test_necromancer_speaks_a_word_of_death(players, mob, casts, yells, monkeypatch):
    ch = players("Spcnec")
    it = mob(ch, "spec_necromancer", vnum=29723)
    seen = casts("power word kill")
    pin_bits(monkeypatch, lambda width: 0)
    assert spec("spec_necromancer")(it) is True
    assert seen == [("power word kill", "power word kill", 48, it, ch)]
    assert yells == [(ch, "Help! %s is casting on me!" % it.short_descr)]


def test_necromancer_in_a_fight_casts_by_level(players, mob, casts, monkeypatch):
    ch = players("Spcnec2")
    it = mob(ch, "spec_necromancer", level=20)
    fight_each_other(ch, it)
    seen = casts("blindness")
    pin_bits(monkeypatch, lambda width: 0)
    picks = iter([4, 1])  # fireball is above level 20, then blindness
    pin_range(monkeypatch, lambda low, high: next(picks))
    assert spec("spec_necromancer")(it) is True
    assert seen == [("blindness", "blindness", 20, it, ch)]


def test_demonologist_calls_a_slayer(players, mob, said, monkeypatch):
    ch = players("Spcdemo")
    it = mob(ch, "spec_demonologist")
    fight_each_other(ch, it)
    pin_bits(monkeypatch, lambda width: 0)
    pin_range(monkeypatch, lambda low, high: 7)
    assert spec("spec_demonologist")(it) is True
    out = said(ch)
    assert "calls forth a demonic servant!" in out and "A gate opens up and" in out


def test_demonologist_runes_raise_the_fireball(players, mob, casts, monkeypatch, said):
    ch = players("Spcdemo2")
    it = mob(ch, "spec_demonologist")
    fight_each_other(ch, it)
    seen = casts("fireball")
    pin_bits(monkeypatch, lambda width: 0)
    pin_range(monkeypatch, lambda low, high: 4 if high == 10 else 66)
    assert spec("spec_demonologist")(it) is True
    assert seen == [("fireball", "fireball", 54, it, ch)]
    assert "red runes etched into the floor explode!" in said(ch)


def test_legionlord_wakes_and_burns(players, mob, says, said, monkeypatch):
    ch = players("Spclegion")
    it = mob(ch, "spec_legionlord")
    it.position = merc.POS_SLEEPING
    pin_range(monkeypatch, lambda low, high: 1)
    hit = ch.hit
    assert spec("spec_legionlord")(it) is True
    assert "shudders and slowly rises to" in said(ch)
    assert says == [(it, "Time to die puny mortal!")] and ch.hit < hit


def test_legionlord_in_a_fight_breathes(players, mob, specs, monkeypatch):
    ch = players("Spclegion2")
    it = mob(ch, "spec_legionlord")
    fight_each_other(ch, it)
    seen = specs("spec_breath_acid")
    pin_range(monkeypatch, lambda low, high: 3)
    assert spec("spec_legionlord")(it) is True and seen == ["spec_breath_acid"]


# --- the dragons ------------------------------------------------------------------------------


def test_red_dragon_lightning_from_its_claw(players, mob, said, monkeypatch):
    ch = players("Spcred")
    it = mob(ch, "spec_red_dragon")
    fight_each_other(ch, it)
    pin_bits(monkeypatch, lambda width: 0)
    pin_range(monkeypatch, lambda low, high: low if high != 100 else 100)
    hit = ch.hit
    assert spec("spec_red_dragon")(it) is True
    assert "leaps from %s's claw and hits you!" % it.short_descr in said(ch) or "claw and hits you!" in "".join(
        ch.captured
    )
    assert ch.hit < hit


def test_dragons_beat_their_wings(players, mob, said, monkeypatch):
    ch = players("Spcwing")
    for name in ("spec_red_dragon", "spec_black_dragon", "spec_gold_dragon"):
        it = mob(ch, name)
        fight_each_other(ch, it)
        pin_range(monkeypatch, lambda low, high: 4 if high == 5 else 1)
        hit = ch.hit
        assert spec(name)(it) is True
        assert "spreads" in said(ch) and ch.hit < hit
        ch.fighting = None
        it.extract(True)


def test_black_dragon_word_of_power(players, mob, casts, said, monkeypatch):
    ch = players("Spcblack")
    it = mob(ch, "spec_black_dragon")
    fight_each_other(ch, it)
    seen = casts("poison", "blindness")
    pin_range(monkeypatch, lambda low, high: 0 if high == 5 else 1)
    assert spec("spec_black_dragon")(it) is True
    assert "hisses out a word of draconic power!" in said(ch)
    assert [c[0] for c in seen if c[4] is ch] == ["poison", "blindness"]


def test_gold_dragon_blast_of_light(players, mob, said, monkeypatch):
    ch = players("Spcgold")
    it = mob(ch, "spec_gold_dragon")
    fight_each_other(ch, it)
    pin_bits(monkeypatch, lambda width: 0)
    pin_range(monkeypatch, lambda low, high: 0 if high == 5 else 1)
    hit = ch.hit
    assert spec("spec_gold_dragon")(it) is True
    assert "points a talon at you and unleashes a blast of light!" in said(ch) and ch.hit < hit


# --- the later casters ------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("name", "roll", "spell", "level"),
    [
        ("spec_warder", 6, "flamestrike", 50),
        ("spec_warder", 8, "windwall", 50),
        ("spec_seneschal", 2, "crushing hand", 50),
        ("spec_outlaw", 1, "ball lightning", 50),
        ("spec_sage", 7, "dispel magic", 50),
        ("spec_sage", 8, "divine aid", 50),
        ("spec_familiar", 4, "dispel magic", 50),
        ("spec_stalker", 1, "windwall", 50),
        ("spec_phantom", 1, "weaken", 50),
        ("spec_grand_assassin", 2, "haunting", 50),
        ("spec_cast_cold", 2, "icy shards", 50),
        ("spec_necruvian", 0, "nova", 51),
        ("spec_elthian", 7, "colour spray", 50),
    ],
)
def test_later_casters_cast_their_spell(players, mob, casts, monkeypatch, name, roll, spell, level):
    ch = players("Spclate")
    it = mob(ch, name)
    fight_each_other(ch, it)
    seen = casts(spell)
    pin_range(monkeypatch, lambda low, high: 2 if high == 100 else roll)
    assert spec(name)(it) is True
    assert seen == [(spell, spell, level, it, ch)]
    pin_range(monkeypatch, lambda low, high: 99 if high == 100 else roll)
    assert spec(name)(it) is False  # the odds


def test_spitting_snake_spits_acid(players, mob, casts, said, monkeypatch):
    ch = players("Spcsnake")
    it = mob(ch, "spec_spitting_snake")
    fight_each_other(ch, it)
    seen = casts("acid spit")
    pin_range(monkeypatch, lambda low, high: 61)
    assert spec("spec_spitting_snake")(it) is True
    assert "The cityguard hisses loudly towards Spcsnake!" in said(ch)  # TO_ROOM: $N named
    assert seen == [("acid spit", "acid spit", 55, it, ch)]
    pin_range(monkeypatch, lambda low, high: 60)
    assert spec("spec_spitting_snake")(it) is False
