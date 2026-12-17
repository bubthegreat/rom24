"""KBK fight.c's rules of a fight and of a death (lib/sys_fight.py,
hooks/sys_fight.py): who may attack whom, who joins, what a kill gives, the
corpse, the short ghost, the arena, the log of player kills, the unholy bless
and the lich's elixir."""

import pytest
from helpers import corpse_in_room, pin_bits, pin_range, run, spawn_item, spawn_mob

from rom24 import api, fight, handler_game, hooks, instance, merc
from rom24.flags import AffectFlag, ExtraFlag, PlrFlag

CITYGUARD, SWORD = 3060, 3022


def kbk(thing):
    return thing.packs["kbk"]


def lib():
    return api.pack_module("kbk/lib/sys_fight.py")


def affect(ch, name, **more):
    ch.affect_add(handler_game.AFFECT_DATA(where=merc.TO_AFFECTS, type=name, duration=10, level=50, **more))


@pytest.fixture
def two(players):
    """Two players of level 50 who are no newbies, in one room."""
    a, b = players("Sysa"), players("Sysb")
    for one in (a, b):
        kbk(one).newbie = False
    return a, b


@pytest.fixture
def mobs(two):
    made = []

    def make(level=None):
        mob = spawn_mob(CITYGUARD, two[0].in_room, level)
        made.append(mob)
        return mob

    yield make
    for mob in made:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def kill(ch, victim):
    victim.hit = 1
    fight.damage(ch, victim, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)


# --- who may attack whom ---------------------------------------------------------------------------


def test_players_fight_with_no_clan_but_a_newbie_is_safe(two, said):
    a, b = two
    assert not fight.is_safe(a, b)  # stock asks for a clan
    kbk(b).newbie = True
    assert fight.is_safe(a, b)
    assert "Sysb is too young for you to harm." in said(a) and "You are too young for Sysa to harm." in said(b)
    kbk(b).newbie, kbk(a).newbie = False, True
    assert fight.is_safe(a, b) and "You are too young to harm Sysb. Type newbie to change this." in said(a)
    kbk(a).newbie, a.level = False, 9  # under MIN_LEVEL_TO_PK
    assert fight.is_safe(a, b) and "The gods protect Sysb from you." in said(a)


def test_a_link_dead_player_and_one_stuck_in_time(two, said):
    a, b = two
    desc, b.desc = b.desc, None
    try:
        assert fight.is_safe(a, b) and said(a) == "The gods protect Sysb from you.\n"
    finally:
        b.desc = desc
    affect(b, "timestop")
    assert fight.is_safe(a, b) and "Sysb is stuck in time and the gods protect it." in said(a)


def test_mobs_fight_no_mobs_of_their_own(mobs):
    one, other = mobs(), mobs()
    assert fight.is_safe(one, other)
    kbk(one).hunting = other.instance_id
    assert not fight.is_safe(one, other)


def test_is_safe_spell_spares_a_newbie_and_one_of_no_cabal(two):
    a, b = two
    assert fight.is_safe_spell(a, b, False)  # neither is in a cabal
    kbk(a).cabal = kbk(b).cabal = "arcana"
    assert not fight.is_safe_spell(a, b, False)
    kbk(b).newbie = True
    assert fight.is_safe_spell(a, b, False)


def test_an_attack_makes_no_killer_and_a_charmed_mob_keeps_its_master(two, mobs):
    a, b = two
    fight.check_killer(a, b)
    assert not a.act & PlrFlag.KILLER
    pet = mobs()
    pet.master, pet.leader, pet.affected_by = a.instance_id, a.instance_id, pet.affected_by | AffectFlag.CHARM
    fight.check_killer(pet, b)
    assert pet.master == a.instance_id  # stock: it leaves its master


# --- who joins, and a fight's start -------------------------------------------------------------


def test_a_charmed_mob_joins_its_groups_fight(two, mobs, monkeypatch):
    leader, pet, foe = mobs(), mobs(), mobs()
    pet.leader, pet.master, pet.affected_by = leader.instance_id, leader.instance_id, pet.affected_by | AffectFlag.CHARM
    blows = []
    monkeypatch.setattr(fight, "multi_hit", lambda ch, victim, dt: blows.append((ch, victim)))
    fight.check_assist(leader, foe)
    assert (pet, foe) in blows  # stock: a mob's charmed one joins no mob's fight


def test_a_short_ghost_joins_no_fight(two, mobs, monkeypatch):
    a, b = two
    foe = mobs()
    b.leader, b.act = a.instance_id, b.act | PlrFlag.AUTOASSIST
    kbk(b).ghost_timer = 3
    blows = []
    monkeypatch.setattr(fight, "multi_hit", lambda ch, victim, dt: blows.append(ch))
    fight.check_assist(a, foe)
    assert b not in blows
    kbk(b).ghost_timer = 0
    fight.check_assist(a, foe)
    assert b in blows


def test_a_fight_loses_a_trip_wire_and_makes_both_pause(two, said):
    a, b = two
    affect(b, "tripwire")
    affect(a, "resurrect")
    fight.set_fighting(a, b)
    assert "You lost your trip wire in the frey.\n" in said(b) and not b.is_affected("tripwire")
    assert "You lose your focus and the resurrection fails!\n" in said(a) and not a.is_affected("resurrect")
    assert kbk(a).pause == kbk(b).pause == 10
    a.fighting = None


def test_whom_one_fought(two, mobs, monkeypatch):
    a, b = two
    monkeypatch.setattr(merc, "current_time", 1000)
    guard = mobs()
    guard.fighting, a.fighting = a, b
    lib().last_fought(guard)
    lib().last_fought(a)
    assert kbk(guard).last_fought == a.instance_id
    assert (kbk(a).last_fight_name, kbk(b).last_fight_name) == ("Sysb", "Sysa") and kbk(a).last_fight_time == 1000
    guard.fighting = a.fighting = None


def test_two_players_remember_their_fight(two, mobs, monkeypatch):
    """KBK extra.c update_pc_last_fight 602-614: only two different players."""
    a, b = two
    guard = mobs()
    monkeypatch.setattr(merc, "current_time", 1000)
    for one, other in ((a, guard), (guard, a), (a, a)):
        lib().update_pc_last_fight(one, other)
    assert (kbk(a).last_fight_name, kbk(a).last_fight_time) == ("", 0)
    lib().update_pc_last_fight(a, b)
    assert (kbk(a).last_fight_name, kbk(b).last_fight_name) == ("Sysb", "Sysa")
    assert kbk(a).last_fight_time == kbk(b).last_fight_time == 1000


# --- what a kill gives ---------------------------------------------------------------------------


def test_one_far_from_the_leader_gets_nothing_and_a_mob_gives_its_credits(two, mobs, said):
    a, b = two
    b.level, b.leader, b.exp = 30, a.instance_id, 5000
    guard = mobs()
    kbk(guard).quest_credits = 7
    lib().group_gain(a, guard)
    assert "You are too low for this group.\n" in said(b) and b.exp == 5000
    text = said(a)
    assert "You receive" in text and "You find an extra 7 quest credits in your possession!" in text
    assert kbk(a).quest_credits == 7


# --- the corpse ------------------------------------------------------------------------------------


def test_a_mobs_corpse_holds_kbks_coins(two, mobs, monkeypatch):
    a, _b = two
    guard = mobs(level=20)
    guard.gold, guard.silver = 99, 9
    room = guard.in_room
    pin_range(monkeypatch, lambda low, high: high)
    lib().make_corpse(guard, a)
    corpse = corpse_in_room(room)
    coins = [
        instance.items[number] for number in corpse.inventory if instance.items[number].item_type == merc.ITEM_MONEY
    ]
    assert [coin.value[1] for coin in coins] == [10 * 20 + 10] and corpse.timer == 8
    corpse.extract()


def test_a_players_corpse_is_its_own_and_an_owned_thing_follows_it(two, said, monkeypatch):
    _a, b = two
    b.gold = 40
    owned, other = spawn_item(SWORD, b), spawn_item(SWORD, b)
    owned.owner = "Sysb"
    other.extra_flags |= ExtraFlag.ROT_DEATH
    pin_range(monkeypatch, lambda low, high: high)
    lib().make_corpse(b, b)
    corpse = corpse_in_room(b.in_room)
    assert corpse.owner == "Sysb" and corpse.timer == 35 and b.gold == 0
    assert owned.in_living is b and other.in_item is corpse and other.timer == 2
    assert "pulses brightly beside you as you collapse, following you through death itself." in said(b)
    corpse.extract()


def test_a_beheaded_ones_head_falls(two, said, monkeypatch):
    a, b = two
    affect(b, "decapitate")
    b.parts |= api.PartFlag.HEAD
    pin_bits(monkeypatch, lambda width: 0)
    fight.death_cry(b)
    assert "Sysb's severed head plops on the ground." in said(a)
    head = next(
        instance.items[number]
        for number in a.in_room.items
        if instance.items[number].vnum == merc.OBJ_VNUM_SEVERED_HEAD
    )
    head.extract()


# --- the death ---------------------------------------------------------------------------------------


def test_a_short_ghost_after_a_death(two, mobs, said):
    a, b = two
    guard = mobs()
    kill(guard, b)
    assert kbk(b).ghost_timer == 8 and kbk(b).ghost == ""
    said(b)
    b.in_room.get(b)
    a.in_room.put(b)
    assert fight.is_safe(a, b) and "The gods protect Sysb from you." in said(a)
    assert "The gods protect you from Sysa." in said(b)
    assert fight.is_safe(guard, b)  # nor may a mob hurt it
    hooks.pulse("tick")
    assert kbk(b).ghost_timer == 7
    lines = []
    while kbk(b).ghost_timer:
        lib().ghost_tick(b)
        lines.append(said(b))
    assert lines[2] == "You start to regain your material form.\n"
    assert lines[-1] == "Your body regains it's material form.\n"
    assert not fight.is_safe(a, b)
    corpse_in_room(guard.in_room).extract()


def test_quest_credits_are_saved_at_once(two, mobs, monkeypatch):
    """KBK update.c gain_quest_credits 79-90 ends in save_char_obj, for a
    mob's credits (fight.c 4445) and for a player's death (4265)."""
    a, b = two
    saved = []
    monkeypatch.setattr(a, "save", lambda logout=False, force=False: saved.append(kbk(a).quest_credits))
    guard = mobs()
    kbk(guard).quest_credits = 7
    kill(a, guard)
    assert saved and saved[-1] == kbk(a).quest_credits > 0
    had = kbk(a).quest_credits
    saved.clear()
    kill(a, b)
    assert saved[-1] == kbk(a).quest_credits == had + 5
    for _ in range(2):
        corpse_in_room(a.in_room).extract()


def _cast(sn, ch, victim, kind=merc.TARGET_CHAR):
    from rom24 import const

    const.skill_table[sn].spell_fun(sn, 60, ch, victim, kind)


def _takes_a_cabal_item(ch, _victim):
    item = spawn_item(4502, ch.in_room)
    run(ch, "sacrifice code")
    item.extract()


def _sits_on_graeliks_throne(ch, _victim):
    throne = spawn_item(27, ch.in_room)
    run(ch, "sit throne")
    throne.extract()


@pytest.mark.parametrize(
    "deed, dead",
    [
        (_takes_a_cabal_item, 0),  # KBK act_obj.c 2134-2140
        (_sits_on_graeliks_throne, 0),  # KBK act_move.c 1801
        (lambda a, b: _cast("power word fear", a, b), 1),  # KBK magic.c 9339
        (lambda a, b: _cast("deathspell", a, None, merc.TARGET_NONE), 1),  # KBK magic.c 8326
    ],
    ids=["cabal item", "throne", "fear", "deathspell"],
)
def test_a_death_without_a_blow_is_kbks_too(two, said, monkeypatch, deed, dead):
    """Each of them is KBK's raw_kill (fight.c 4362): the dead wakes at its
    recall, fed, as a short ghost."""
    from rom24 import handler_magic

    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    one, here = two[dead], two[0].in_room
    two[1].level = 12
    deed(*two)
    assert kbk(one).ghost_timer == 8 and one.in_room.vnum == 3054 and one.condition[merc.COND_HUNGER] == 48
    corpse_in_room(here).extract()


def test_the_arena(two, mobs, said, monkeypatch):
    a, b = two
    wiz = api.pack_module("kbk/commands/wiz_world.py")
    monkeypatch.setitem(wiz._arena, "on", True)
    echoed = []
    monkeypatch.setattr(wiz, "arena_echo", echoed.append)
    affect(b, "poison")
    kill(a, b)
    assert b.in_room.vnum == 26000 and b.hit == b.max_hit and kbk(b).ghost_timer == 1
    assert not b.is_affected("poison") and corpse_in_room(a.in_room) is None
    assert echoed == ["Sysb is killed by Sysa!"] and "You receive a trophy of the kill of Sysb." in said(a)
    assert "You have died and turned into an invincible ghost a few seconds.\n" in said(b)
    trophy = next(instance.items[number] for number in a.inventory if instance.items[number].vnum == 26010)
    assert trophy.short_descr == "a trophy of the kill of Sysb"
    trophy.extract()


def test_a_players_kill_is_logged(two, players, said):
    a, b = two
    god = players("Sysgod", level=60)
    room = a.in_room.name
    kill(a, b)
    assert (kbk(a).kills, kbk(b).killed) == ([1, 0, 1, 0], [1, 0])  # Sysb was neutral
    assert run(god, "pktrack") == "Syntax: pktrack <wins/losses/all/date/location> <value>\n"
    assert run(god, "pktrack nope Sysa") == "Invalid option.\n"
    found = run(god, "pktrack wins Sysa")
    assert found.startswith("  1) Sysa killed Sysb at %s on " % room) and found == run(god, "pktrack losses sys%")
    assert run(god, "pktrack wins Sysb") == "No results found.\n"
    corpse_in_room(a.in_room).extract()


def test_a_kill_by_a_mob_counts_for_the_dead(two, mobs):
    _a, b = two
    kill(mobs(), b)
    assert kbk(b).killed == [0, 1]
    corpse_in_room(b.in_room).extract() if corpse_in_room(b.in_room) else None


def test_an_unholy_weapon_steals_a_soul(two, said):
    handler = api.pack_module("kbk/lib/sys_handler.py")
    a, b = two
    sword = spawn_item(SWORD, a)
    for location, modifier in (
        (merc.APPLY_HITROLL, 1),
        (merc.APPLY_DAMROLL, 1),
        (merc.APPLY_HIT, 50),
        (merc.APPLY_MANA, 50),
    ):
        sword.affect_add(
            handler.init_affect("unholy bless", 50, -1, location=location, modifier=modifier, where=merc.TO_OBJECT)
        )
    a.equip(sword, True, False, False, "main_hand")
    hit = a.max_hit
    kill(a, b)
    assert "writhes in your grip and you feel a new energy enter your body as you steal Sysb's soul." in said(a)
    mods = {paf.location: paf.modifier for paf in sword.affected if paf.type == "unholy bless"}
    assert mods == {merc.APPLY_HIT: 100, merc.APPLY_MANA: 100, merc.APPLY_HITROLL: 2, merc.APPLY_DAMROLL: 2}
    assert a.max_hit == hit + 50 and sword.equipped_to == "main_hand"
    assert b.is_affected("unholy guard")
    assert not lib().check_unholy_new(a, b, sword)  # guarded
    corpse_in_room(a.in_room).extract()
    a.unequip(sword, silent=True)
    sword.extract()


# --- the lich's elixir ------------------------------------------------------------------------------------


@pytest.mark.parametrize("level", [59, 60])
def test_the_lichs_elixir(two, said, level):
    a, _b = two
    room = a.in_room
    a.affect_add(
        handler_game.AFFECT_DATA(
            where=merc.TO_AFFECTS, type="lich elixir affect", duration=-1, location=30, modifier=8, level=level
        )
    )
    lines = []
    for _round in range(7):
        lib().lich_elixir(a)
        lines.append(said(a))
    assert lines[0] == "You feel the elixir eating at your internal organs.\n" and lines[1] == ""
    assert not a.is_affected("lich elixir affect")
    if level == 59:
        assert "Chunks of skin fall from your body" in lines[6] and a.race.name == "lich"
        assert a.learned["vampiric touch"] == 1 and kbk(a).ghost_timer == 10
    else:
        assert "your body falls to the ground, the power leaving you." in lines[6] and kbk(a).ghost == "OLD-AGE"
        corpse_in_room(room).extract()


def test_a_cabals_guard_throws_out_a_short_ghost(two, mobs, said):
    a, _b = two
    guard = mobs()
    guard.act |= api.pack_module("kbk/lib/state.py").flag(api.ActFlag, "inner_guardian")
    room = a.in_room
    kbk(a).ghost_timer = 5
    assert api.pack_module("kbk/lib/fight.py").guard_throws_out(a, guard)
    assert a.in_room is not room and kbk(a).ghost_timer == 1
    assert "growls with rage and throws you out of the room!" in said(a)
