"""KBK's special procedures of casters and great foes
(specials/specials_casters.py)."""

from types import SimpleNamespace

import pytest
from helpers import pin_bits, pin_range, spawn_mob

from rom24 import api, const, instance, merc, special
from rom24.flags import AffectFlag, ImmFlag

CITYGUARD = 3060
SLAYER = 2920


def kstate():
    return api.pack_module("kbk/lib/state.py")


def helpers():
    return api.pack_module("kbk/lib/specials_helpers.py")


@pytest.fixture
def mob(booted_world):
    """mob(ch, spec, level=50, vnum=CITYGUARD): a mob by ``ch`` with that
    special procedure, much life and no resistance."""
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
    for it in made:
        if it.instance_id in instance.characters:
            it.fighting = None
            it.extract(True)
    for it in list(instance.characters.values()):
        if it.is_npc() and it.vnum == SLAYER:
            it.extract(True)


@pytest.fixture
def casts(monkeypatch):
    """casts(*names): each spell of those names only notes its casts, as
    (spell, sn, level, caster, victim)."""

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
    heard = []
    monkeypatch.setattr(helpers(), "myell", lambda ch, text: heard.append((ch, text)))
    return heard


@pytest.fixture
def says(monkeypatch):
    heard = []
    monkeypatch.setattr(helpers(), "say", lambda ch, text: heard.append((ch, text)))
    return heard


@pytest.fixture
def specs(monkeypatch):
    """specs(*names): those specials of the table only note their calls."""

    def watch(*names):
        seen = []
        for name in names:
            monkeypatch.setitem(special.spec_table, name, lambda ch, name=name: seen.append(name) or True)
        return seen

    return watch


def fight_each_other(ch, victim):
    ch.fighting = victim
    victim.fighting = ch
    ch.position = victim.position = merc.POS_FIGHTING


def spec(name):
    return special.spec_table[name]


def rolls(table, default=1):
    """A pin for number_range: ``table`` maps (low, high) to the roll."""
    return lambda low, high: table.get((low, high), default)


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
    pin_range(monkeypatch, rolls({(0, 6): 3}))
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
    helpers().move_to(ch, _other_room(here))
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
    pin_range(monkeypatch, rolls({(0, 8): 7, (0, 9): 2}))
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
    slayer = next(v for v in helpers().people(it.in_room) if v.is_npc() and v.vnum == SLAYER)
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
    first, second = (v for v in helpers().people(it.in_room) if v in (ch, other))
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
    pin_range(monkeypatch, rolls({(0, 8): 4}))
    assert spec("spec_spectre_king")(it) is True
    pin_range(monkeypatch, rolls({(0, 8): 8}))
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
    assert "leaps from %s's claw and hits you!" % it.short_descr in said(ch) or "claw and hits you!" in "".join(ch.captured)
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
