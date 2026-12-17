"""KBK's update.c: the tick, the objects, the mobs, aggression and the weather
(lib/sys_update.py, hooks/sys_update.py)."""

import pytest
from helpers import corpse_in_room, pin_bits, pin_range, spawn_item, spawn_mob

from rom24 import api, const, handler_game, handler_magic, hooks, instance, interp, merc, state_checks, update
from rom24.flags import AffectFlag

CITYGUARD, SWORD, BAG = 3060, 3022, 3032


@pytest.fixture
def lib(booted_world):
    return api.pack_module("kbk/lib/sys_update.py")


def kbk(thing):
    return thing.packs["kbk"]


def affect(name, level=10, duration=5, owner="", **more):
    af = handler_game.AFFECT_DATA(type=name, level=level, duration=duration, **more)
    kbk(af).owner_name = owner
    return af


def top(a, b):
    """Each draw gives its highest; each percent 100."""
    return b


# --- the engine's decisions -------------------------------------------------------------------


def test_a_tick_is_thirty_seconds(booted_world):
    assert hooks.pulse_length("tick") == 30 * merc.PULSE_PER_SECOND
    assert hooks.pulse_length("area") == merc.PULSE_AREA


def test_a_level_gives_what_stock_gives(players):
    """Owner's order, 2026-12-17: KBK's advance_level (update.c 66-77) gave a
    title and nothing more. Now hit points by the class's own hp_min and
    hp_max, mana, moves, practices and a train, as in stock."""
    for name in const.guild_table:
        ch = players("Updlevel", level=10, guild=name)
        before = [ch.max_hit, ch.max_mana, ch.max_move, ch.practice, ch.train]
        ch.exp = hooks.exp_for_level(ch, 11) - 1
        update.gain_exp(ch, 1)
        assert ch.level == 11 and ch.title.endswith("the %s" % ch.guild.titles[11][0])
        after = [ch.max_hit, ch.max_mana, ch.max_move, ch.practice, ch.train]
        assert all(new > old for new, old in zip(after, before)), name
        assert "You raise a level!!" in "".join(ch.captured)


# --- regeneration -----------------------------------------------------------------------------


def test_hit_gain_is_kbks(lib, players, monkeypatch):
    ch = players("Updhit")
    ch.hit = 1
    pin_range(monkeypatch, top)
    con = ch.stat(merc.STAT_CON)
    base = int(max(3, con - 3 + 50 * 0.95)) + ch.guild.hp_max
    assert lib.hit_gain(ch) == base // 4 * 4  # standing: a quarter; four times at the end
    ch.position = merc.POS_SLEEPING
    assert lib.hit_gain(ch) == base * 4
    ch.affect_add(affect("prevent healing"))
    assert lib.hit_gain(ch) == 0


def test_mana_and_move_gain_are_kbks(lib, players, monkeypatch):
    ch = players("Updmana")
    ch.mana = ch.move = 1
    ch.position = merc.POS_SLEEPING
    pin_range(monkeypatch, top)
    wis, intel = ch.stat(merc.STAT_WIS), ch.stat(merc.STAT_INT)
    rate = ch.in_room.mana_rate
    assert lib.mana_gain(ch) == (wis // 2 - 9 + intel * 2 + 50) * 2 * rate // 100 * 2
    dex = ch.stat(merc.STAT_DEX)
    assert lib.move_gain(ch) == (50 + dex) * ch.in_room.heal_rate // 100 * 4
    ch.affect_add(affect("atrophy"))
    assert lib.move_gain(ch) == 0


def test_the_nightwalkers_plane_burns(lib, players, monkeypatch):
    ch = players("Updnight")
    ch.packs["kbk"].newbie = False  # a newbie is safe from the harm it does itself (hooks/sys_fight.py is_safe)
    ch.hit = 500
    monkeypatch.setattr(ch.in_room, "vnum", lib.ROOM_VNUM_NIGHTWALK)
    assert lib.hit_gain(ch) == 0
    assert ch.hit < 500


# --- the harm of each tick --------------------------------------------------------------------


@pytest.mark.parametrize(
    "name, line",
    [
        ("haunting", "You flinch as haunting images flash through your mind!"),
        ("critical strike", "You cough as blood pours from your gaping wound."),
        ("assassinate", "You cough as blood pours from your assassination wounds."),
        ("dicing wounds", "Blood continues to ooze from your diced flesh."),
        ("icelance wound", "A chill runs through your body as the icelance freezes your blood."),
        ("bobbit", "You scream in agony as your wound continues to bleed!"),
        ("vorpal bolt chest", "The electrical burns on your chest pulse painfully."),
        ("impale", "You choke blood as your wound continues to bleed."),
        ("crossslice", "Your gashed stomach continues to bleed."),
        ("insectswarm", "You wave your arms frantically trying to kill all the stinging insects."),
        ("self immolation", "You scream in agony as you continue to burn."),
        ("hellfire", "You scream in agony as the hellfire continues to burn you!"),
    ],
)
def test_an_affect_hurts_each_tick(lib, players, said, monkeypatch, name, line):
    ch = players("Updharm")
    ch.hit = 1000
    ch.affect_add(affect(name, level=5, duration=3))
    pin_range(monkeypatch, top)
    assert lib.tick_harms(ch) == ""
    assert line in said(ch) and ch.hit < 1000
    if name == "haunting":
        assert ch.mana == 950


def test_an_affects_owner_is_a_player_of_just_that_name(players):
    """KBK lookup.c find_char_by_name 51-74: it passes over every mob, and
    compares with strcmp: the case counts. A cloaked one is found."""
    state = api.pack_module("kbk/lib/state.py")
    ch = players("Updowner")
    guard = spawn_mob(CITYGUARD, ch.in_room)
    assert state.by_name("Updowner") is ch and state.by_name("updowner") is None and state.by_name("") is None
    assert state.by_name("UPDOWNER", case=False) is ch  # tracerah.c blizzard_update: str_cmp
    assert state.by_name(state.original_name(guard)) is None
    state.cloak(ch)
    assert state.by_name("Updowner") is ch
    guard.extract(True)


def test_a_tick_hurts_for_the_affects_owner(lib, players, said, monkeypatch):
    ch, owner = players("Updvictim"), players("Updowner")
    ch.affect_add(affect("hellfire", owner="Updowner"))
    ch.hit = 1
    pin_range(monkeypatch, top)
    lib.tick_harms(ch)
    assert ch.position == merc.POS_DEAD or ch.in_room is not owner.in_room  # the owner's kill


def test_poison_hurts_by_its_level(lib, players, said, monkeypatch):
    ch = players("Updpoison")
    ch.hit = 1000
    ch.affect_add(affect("poison", level=40, bitvector=AffectFlag.POISON))
    lib.tick_harms(ch)
    assert "You shiver and suffer." in said(ch) and ch.hit < 1000


def test_rot_takes_constitution_and_at_last_the_life(lib, players, said, monkeypatch):
    ch = players("Updrot")
    ch.hit = 1000
    ch.affect_add(affect("rot", level=50, location=merc.APPLY_CON, modifier=-1))
    rot = state_checks.affect_find(ch.affected, "rot")  # affect_add keeps a copy
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    con = ch.stat(merc.STAT_CON)
    lib.tick_harms(ch)
    assert rot.modifier == -2 and ch.stat(merc.STAT_CON) == con - 1 and ch.hit < 1000
    ch.mod_stat[merc.STAT_CON] = 3 - ch.perm_stat[merc.STAT_CON]
    ch.hit = ch.max_hit
    room = ch.in_room
    assert lib.tick_harms(ch) == "next"
    assert "Your decomposing body gives out on you." in said(ch)
    assert ch.in_room is not room or ch.position == merc.POS_DEAD


def test_dying_bleeds_five(lib, players, monkeypatch):
    ch = players("Updmortal")
    ch.packs["kbk"].newbie = False  # a newbie is safe from the harm it does itself (hooks/sys_fight.py is_safe)
    ch.hit, ch.position = -8, merc.POS_MORTAL
    room = ch.in_room
    lib.tick_harms(ch)
    assert ch.in_room is not room  # 5, past -10: dead, and gone to the temple


def test_a_plague_of_level_one_ends_that_ones_tick_only(lib, players, said, monkeypatch):
    """KBK update.c 1081-1085 returns from char_update, and so skips every
    later character and the autosave: a ruling (2026-12-13) keeps that as
    the end of this one's tick only, as stock's loop would."""
    _later, first = players("Updlater"), players("Updfirst")  # newest first: Updfirst goes first
    first.affect_add(affect("plague", level=1, bitvector=AffectFlag.PLAGUE))
    ticked = []
    monkeypatch.setattr(lib, "character_tick", lambda ch, real=lib.character_tick: ticked.append(ch.name) or real(ch))
    lib.char_update()
    assert "You writhe in agony from the plague." in said(first)
    assert ticked[:2] == ["Updfirst", "Updlater"]  # the later one has its tick


def test_plague_spreads_and_hurts(lib, players, said, monkeypatch):
    ch, near = players("Updplague"), players("Updnear")
    ch.hit = 1000
    ch.affect_add(affect("plague", level=20, bitvector=AffectFlag.PLAGUE))
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    pin_bits(monkeypatch, lambda width: 0)
    assert lib.tick_harms(ch) == ""
    assert "You feel hot and feverish." in said(near) and near.is_affected("plague")
    assert ch.hit < 1000


def test_a_lich_ignores_the_plague(lib, players, said):
    ch = players("Updlich", race="lich")
    ch.affect_add(affect("plague", level=20, bitvector=AffectFlag.PLAGUE))
    lib.tick_harms(ch)
    assert "You ignore the plague completely." in said(ch)


def test_bloodthirst_ends_in_fatigue(lib, players, said):
    ch = players("Updthirst")
    ch.affect_add(affect("bloodthirst", duration=0))
    lib.tick_harms(ch)
    assert "Your thirst for blood has ended." in said(ch)
    assert not ch.is_affected("bloodthirst") and ch.is_affected("fatigue") and ch.is_affected(AffectFlag.SLOW)


# --- the rest of a character's hour ----------------------------------------------------------


def test_affects_do_not_weaken_with_time(lib, players, monkeypatch):
    ch = players("Updfade")
    ch.affect_add(affect("armor", level=10, duration=5))
    af = state_checks.affect_find(ch.affected, "armor")
    pin_range(monkeypatch, lambda a, b: a)
    lib.character_tick(ch)
    assert (af.level, af.duration) == (10, 4)


def test_a_charm_that_ends_turns_on_its_master(lib, players, said, monkeypatch):
    master = players("Updmaster", level=10)
    mob = spawn_mob(CITYGUARD, master.in_room)
    mob.master = master.instance_id
    mob.affect_add(affect("charm person", duration=0, bitvector=AffectFlag.CHARM))
    pin_range(monkeypatch, top)
    lib.character_tick(mob)
    assert "Help! I'm being attacked by" in said(master)
    assert mob.fighting is master
    mob.extract(True)


def test_a_healing_sleep_heals_all_when_it_ends(lib, players):
    ch = players("Updsleep")
    ch.hit, ch.position = 10, merc.POS_SLEEPING
    ch.affect_add(affect("healing sleep", duration=0))
    ch.affect_add(affect("poison", duration=9, bitvector=AffectFlag.POISON))
    lib.character_tick(ch)
    assert ch.position == merc.POS_STANDING and ch.hit == ch.max_hit and not ch.is_affected("poison")


def test_the_adrenaline_and_the_newbie_hours(lib, players, said):
    ch = players("Updnewbie")
    kbk(ch).pause, kbk(ch).newbie = 3, True
    ch.played = 4 * 3600
    lib.character_tick(ch)
    assert kbk(ch).pause == 2 and not kbk(ch).newbie
    assert "You are no longer a newbie." in said(ch)


def test_mana_does_not_fall_past_minus_400(lib, players):
    ch = players("Updfloor")
    ch.mana, ch.move = -900, -900
    lib.character_tick(ch)
    assert ch.mana >= -400 and ch.move >= -400


def test_one_idle_twelve_hours_quits(lib, players, said):
    ch = players("Updidle", level=1)
    ch.timer = 11
    lib.character_tick(ch)
    assert "You disappear into the void." in said(ch)
    assert ch.instance_id not in instance.characters


def test_a_race_has_its_powers_each_tick(lib, players):
    ch = players("Updstorm", race="storm")
    lib.update_race_aff(ch)
    assert ch.affected_by & lib._state().flag(api.AffectFlag, "waterbreathing")
    cloud = players("Updcloud", race="cloud")
    lib.update_race_aff(cloud)
    assert cloud.is_affected(AffectFlag.FLYING)


def test_one_drowns_under_water(lib, players, said, monkeypatch):
    ch = players("Upddrown")
    monkeypatch.setattr(ch.in_room, "sector_type", lib.SECT_UNDERWATER)
    for _ in range(4):  # the affect counts 1, 2, 3; at 3 it tells
        lib.drowning(ch)
    assert "You find yourself lacking air!" in said(ch)
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_CITY)
    lib.drowning(ch)
    assert not ch.is_affected("drowning")


def test_the_drowned_die_without_a_cry(lib, players, said, monkeypatch):
    """KBK update.c 879: raw_kill_new(ch, ch, FALSE, TRUE), no death cry."""
    ch = players("Updgone")
    here = ch.in_room
    kbk(ch).newbie = False
    monkeypatch.setattr(ch.in_room, "sector_type", lib.SECT_UNDERWATER)
    cried = []
    monkeypatch.setattr("rom24.fight.death_cry", cried.append)
    for _ in range(12):
        if kbk(ch).ghost_timer == 0:
            ch.hit = 30000  # the water's own blows do not kill it first
            lib.drowning(ch)
    assert "Peace fills your mind as the struggle to breathe ends..." in said(ch)
    assert kbk(ch).ghost_timer == 8 and cried == []
    corpse_in_room(here).extract()


def test_quest_credits_do_not_go_below_nothing(lib, players):
    ch = players("Updcredits")
    kbk(ch).quest_credits = 3
    lib.gain_quest_credits(ch, -10)
    assert kbk(ch).quest_credits == 0


def test_a_resurrection_with_no_corpse_fails(lib, players, said):
    ch = players("Updresurrect")
    lib.resurrect(ch, affect("resurrect"))
    assert "The corpse is no longer here. You cannot resurrect it." in said(ch)


def test_a_short_ghost_does_not_drown(lib, players, monkeypatch):
    """KBK update.c 842: ch->ghost == 0 is asked before one drowns."""
    ch = players("Upddrownghost")
    kbk(ch).ghost_timer = 5
    monkeypatch.setattr(ch.in_room, "sector_type", lib.SECT_UNDERWATER)
    for _ in range(4):
        lib.drowning(ch)
    assert not ch.is_affected("drowning")


def test_the_end_of_a_newbie_ends_its_short_ghost(lib, players, said):
    """KBK update.c 1362-1369: the newbie hours end, and ch->ghost is 0."""
    ch = players("Updnewghost")
    kbk(ch).newbie, kbk(ch).ghost_timer = True, 6
    ch.played = 4 * 3600
    lib.character_tick(ch)
    assert not kbk(ch).newbie and kbk(ch).ghost_timer == 0


def test_a_short_ghost_is_spared_the_explosive(lib, players, said):
    """KBK update.c 1466: obj->carried_by->ghost == 0, else the gods protect."""
    ch = players("Updghostboom")
    kbk(ch).newbie, kbk(ch).ghost_timer = False, 4
    bomb = spawn_item(lib.OBJ_VNUM_THIEF_PLANT_EXPLOSIVE, ch)
    bomb.timer = 1
    ch.hit = 1000
    lib.object_tick(bomb)
    assert "The gods protect you from harm." in said(ch) and ch.hit == 1000


@pytest.mark.parametrize("ghost", ["killer", "prey"])
def test_bloodthirst_and_baal_pass_a_short_ghost_by(lib, players, said, monkeypatch, ghost):
    """KBK update.c 1793 and 1814: (wch->ghost > 0) || (vch->ghost > 0): continue."""
    ch, victim = players("Updghostblood"), players("Updghostprey")
    victim.alignment = 1000
    kbk(ch if ghost == "killer" else victim).ghost_timer = 3
    ch.affect_add(affect("bloodthirst"))
    ch.affect_add(affect("darkshout", modifier=lib.DARKSHOUT_BAAL))
    murders = []
    progs = api.pack_module("kbk/lib/progs_helpers.py")
    monkeypatch.setattr(progs, "command", lambda who, name, arg: murders.append((who, name, arg)))
    lib.aggr_update()
    killed = [arg for who, _, arg in murders if who is ch]
    assert "Updghostprey" not in killed and (ghost == "prey" or killed == [])


# --- objects ----------------------------------------------------------------------------------


def _corpse(kind, room):
    vnum = merc.OBJ_VNUM_CORPSE_NPC if kind == "npc" else merc.OBJ_VNUM_CORPSE_PC
    corpse = spawn_item(vnum, room)
    corpse.timer = 1
    return corpse


def test_a_mobs_corpse_spills_what_it_held(lib, players, said):
    ch = players("Updspill")
    corpse = _corpse("npc", ch.in_room)
    sword = spawn_item(SWORD, corpse)
    lib.object_tick(corpse)
    assert "The contents of" in said(ch) and sword.environment is ch.in_room
    assert corpse.instance_id not in instance.items


def test_a_players_corpse_goes_to_the_pit(lib, players):
    ch = players("Updpit")
    pit = next((item for item in instance.items.values() if item.vnum == lib.OBJ_VNUM_PIT), None)
    if pit is None:
        pit = spawn_item(lib.OBJ_VNUM_PIT, ch.in_room)
    corpse = _corpse("pc", ch.in_room)
    sword = spawn_item(SWORD, corpse)
    lib.object_tick(corpse)
    assert sword.environment is pit


def test_a_planted_explosive_goes_off(lib, players, said, monkeypatch):
    ch = players("Updboom")
    kbk(ch).newbie = False
    bomb = spawn_item(lib.OBJ_VNUM_THIEF_PLANT_EXPLOSIVE, ch)
    bomb.timer, bomb.level = 1, 10
    pin_range(monkeypatch, top)
    ch.hit = 1000
    lib.object_tick(bomb)
    assert "suddenly ignites and explodes into a million fragments!" in said(ch)
    assert ch.hit < 1000 and bomb.instance_id not in instance.items


def test_a_newbie_is_spared_the_explosive(lib, players, said):
    ch = players("Updspared")
    kbk(ch).newbie = True
    bomb = spawn_item(lib.OBJ_VNUM_THIEF_PLANT_EXPLOSIVE, ch)
    bomb.timer = 1
    lib.object_tick(bomb)
    assert "The gods protect you from harm." in said(ch)


def test_a_cabal_item_waits_for_its_guardian(lib, players):
    ch = players("Updcabal")
    vnum = api.pack_module("kbk/lib/cabals_helpers.py").CABALS[1].item_vnum
    if vnum not in instance.item_templates:
        pytest.skip("the cabal's item is in no area here")
    item = spawn_item(vnum, ch.in_room)
    item.timer = 1
    lib.object_tick(item)
    assert item.instance_id in instance.items and item.timer in (0, 15)


# --- mobs ------------------------------------------------------------------------------------


def test_a_shopkeeper_gains_gold_only(lib, booted_world, monkeypatch):
    keeper = next(ch for ch in instance.characters.values() if ch.is_npc() and ch.pShop)
    keeper.gold, keeper.silver, keeper.wealth = 0, 0, 10_000_000
    monkeypatch.setattr(keeper.in_area, "empty", False)
    pin_range(monkeypatch, top)
    pin_bits(monkeypatch, lambda width: 1)
    monkeypatch.setattr(hooks, "special_may_run", lambda mob: False)
    lib.mobile_tick(keeper)
    assert (keeper.gold, keeper.silver) == (40, 0)


def test_a_mob_of_a_weapons_art_uses_it(lib, players, monkeypatch):
    ch = players("Updart")
    mob = spawn_mob(CITYGUARD, ch.in_room)
    kbk(mob).specs = ["hth_spec"]
    mob.fighting, mob.position, mob.wait = ch, merc.POS_FIGHTING, 0
    used = []
    names = list(const.group_table.values())[27].spells
    pin_range(monkeypatch, lambda a, b: 1 if (a, b) == (0, 4) else b)
    monkeypatch.setattr(interp.cmd_table[names[1]], "do_fun", lambda who, arg: used.append((who, arg)))
    lib.mobile_tick(mob)
    assert used == [(mob, "")]
    mob.fighting = None
    mob.extract(True)


# --- aggression and tracking ------------------------------------------------------------------


def test_bloodthirst_murders(lib, players, said, monkeypatch):
    ch, _victim = players("Updblood"), players("Updprey")
    ch.affect_add(affect("bloodthirst"))
    murders = []
    progs = api.pack_module("kbk/lib/progs_helpers.py")
    monkeypatch.setattr(progs, "command", lambda who, name, arg: murders.append((who, name, arg)))
    lib.aggr_update()
    assert "MORE BLOOD! MORE BLOOD! MOOORE BLOOOOOOD!!!" in said(ch)
    assert (ch, "murder", "Updprey") in murders


def test_baal_murders_the_good(lib, players, said, monkeypatch):
    ch, victim = players("Updbaal"), players("Updgood")
    victim.alignment = 1000
    ch.affect_add(affect("darkshout", modifier=lib.DARKSHOUT_BAAL))
    murders = []
    progs = api.pack_module("kbk/lib/progs_helpers.py")
    monkeypatch.setattr(progs, "command", lambda who, name, arg: murders.append((who, name, arg)))
    lib.aggr_update()
    assert "The unholy will of Baal reaches out and attacks Updgood!" in said(ch)
    assert (ch, "murder", "Updgood") in murders


def test_a_mob_remembers_its_foe(lib, players, said, monkeypatch):
    ch = players("Updfoe", level=10)
    mob = spawn_mob(CITYGUARD, ch.in_room)
    kbk(mob).last_fought = ch.instance_id
    yells = []
    monkeypatch.setattr(api.pack_module("kbk/lib/extra_helpers.py"), "myell", lambda who, text: yells.append(text))
    lib.track_update()
    assert yells == ["Updfoe, now you die!"] and mob.fighting is ch
    mob.fighting = None
    ch.fighting = None
    mob.extract(True)


def test_the_mobs_track_each_fifth_mobile_pulse(lib, booted_world, monkeypatch):
    calls = []
    monkeypatch.setattr(lib, "track_update", lambda: calls.append(1))
    for _ in range(10):
        hooks.pulse("mobile")
    assert len(calls) == 2


# --- weather ----------------------------------------------------------------------------------


def test_the_sun_sets_at_eighteen_and_a_month_is_28_days(lib, booted_world, monkeypatch):
    time_info = handler_game.time_info
    monkeypatch.setattr(time_info, "hour", 17)
    monkeypatch.setattr(time_info, "day", 27)
    monkeypatch.setattr(time_info, "month", 3)
    lib.weather_update()
    assert handler_game.weather_info.sunlight == merc.SUN_SET
    monkeypatch.setattr(time_info, "hour", 23)
    lib.weather_update()
    assert (time_info.day, time_info.month) == (0, 4)
    assert lib._moon(15) == "A full moon rises in the night sky.\n"
