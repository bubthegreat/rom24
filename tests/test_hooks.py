"""rom24.hooks: what a pack may listen to, and the rules it may change."""

import pytest
from helpers import _room, corpse_in_room, make_pc, run, spawn_mob

from rom24 import fight, game_utils, hooks, instance, merc, registry, state_checks, stock_rng, update
from rom24.flags import AffectFlag

CITYGUARD, SWORD = 3060, 3022
HEAD = "from rom24 import api\ntold = []\n"


@pytest.fixture
def pack(booted_world, tmp_path):
    """pack(source, text): load a pack file. Gives back its `told` list."""
    sources = []

    def load(source, text):
        path = tmp_path / source.replace("/", "_")
        path.write_text(HEAD + text)
        registry.load(str(path), source)
        sources.append(source)
        import sys

        return sys.modules[registry._module_name(source)].told

    yield load
    registry.change([], gone=sources)


def _event(name, parameters, body="told.append((%s))", function="listen"):
    return "@api.hook(api.hooks.%s)\ndef %s(%s):\n    %s\n" % (
        name,
        function,
        parameters,
        body % (parameters + ",") if "%s" in body else body,
    )


def test_every_listener_hears_an_event_though_one_raises(pack, discord):
    died = _event("character_died", "victim, killer")
    first = pack("a/one.py", died + _event("character_died", "victim, killer", "told.append('too')", "listen_too"))
    pack("a/two.py", _event("character_died", "victim, killer", "raise RuntimeError('no ears')"))
    third = pack("b/three.py", died)
    hooks.character_died("victim", "killer")
    assert sorted(first, key=str) == [("victim", "killer"), "too"]
    assert third == [("victim", "killer")]
    (post,) = discord.drain()
    assert "RuntimeError: no ears" in post and "subsystem=hook character_died (a/two.py)" in post
    registry.unload("a/one.py")
    hooks.character_died("another", "killer")
    assert len(first) == 2 and len(third) == 2
    discord.drain()


def test_a_decision_is_the_packs_or_else_stocks(pack, discord):
    ch = make_pc(name="Hookexp", level=10)
    ch.level, ch.exp = 10, ch.exp_per_level(ch.points) * 10 + 300
    stock = -150  # 2 * -300 / 3 + 50
    assert hooks.exp_change_at_death(ch) == stock
    told = pack(
        "a/one.py",
        _event("exp_change_at_death", "victim", "told.append(victim); return {'Hookexp': -5}.get(victim.name)"),
    )
    assert hooks.exp_change_at_death(ch) == -5 and told == [ch]
    ch.name = "Other"  # the handler passes
    assert hooks.exp_change_at_death(ch) == stock
    pack("a/one.py", _event("exp_change_at_death", "victim", "raise RuntimeError('cannot say')"))
    assert hooks.exp_change_at_death(ch) == stock
    assert "cannot say" in "".join(discord.drain())
    pack("a/one.py", _event("exp_change_at_death", "victim", "return 0"))
    assert hooks.exp_change_at_death(ch) == 0  # an answer, not a pass
    ch.extract(True)


def test_an_answer_of_the_wrong_type_is_none(pack, discord):
    """A float in a character's experience would spoil every later save."""
    for answer in ("2.5", "'many'", "True"):
        pack(
            "a/one.py",
            "@api.hook(api.hooks.exp_for_kill)\ndef answer(ch, victim, group_levels, members):\n    return %s\n"
            % answer,
        )
        ch, mob = make_pc(name="Hookfloat", level=5), spawn_mob(CITYGUARD, _room(merc.ROOM_VNUM_SCHOOL), level=5)
        assert type(hooks.exp_for_kill(ch, mob, 5, 1)) is int
        ch.extract(True)
        mob.extract(True)
    assert "the answer must be of type int, not 2.5" in discord.drain()[0]


def test_one_file_takes_a_decision(pack):
    answer = "@api.hook(api.hooks.exp_for_kill%s)\ndef answer(ch, victim, group_levels, members):\n    return %d\n"
    pack("a/one.py", answer % ("", 1))
    with pytest.raises(registry.CollisionError, match=r"b/two.py: hook \('exp_for_kill',\) is a/one.py's already"):
        pack("b/two.py", answer % ("", 2))
    pack("b/two.py", answer % (", override=True", 2))
    assert hooks.exp_for_kill(None, None, 1, 1) == 2
    registry.unload("b/two.py")
    assert hooks.exp_for_kill(None, None, 1, 1) == 1


def test_a_handler_must_fit_its_hook(pack):
    for parameters, named in (
        ("victim, corpse", "corpse"),
        ("victim, killer=None", "killer=None"),
        ("*victims", "victims"),
    ):
        with pytest.raises(
            TypeError, match=r"%s' is no parameter of the hook character_died\(victim, killer\)" % named
        ):
            pack("a/one.py", "@api.hook(api.hooks.character_died)\ndef wrong(%s):\n    pass\n" % parameters)
    with pytest.raises(TypeError, match="is no hook of rom24.hooks"):
        pack("a/one.py", "@api.hook(api.damage if hasattr(api, 'damage') else print)\ndef wrong(x):\n    pass\n")
    with pytest.raises(AttributeError, match="character_dies"):
        pack("a/one.py", "@api.hook(api.hooks.character_dies)\ndef wrong(x):\n    pass\n")
    assert "a/one.py" not in registry.sources()


def test_the_stock_rules(booted_world):
    """Asking the hook gives what the engine's rule gives, and draws the same."""
    ch = make_pc(name="Hookrule", level=20)
    mob = spawn_mob(CITYGUARD, _room(merc.ROOM_VNUM_SCHOOL))
    for level in range(5, 40):
        mob.level = level
        stock_rng.srandom(level)
        ch.alignment = 0  # a kill moves it, and it counts
        want, after = fight.xp_compute(ch, mob, 20), stock_rng.random()
        stock_rng.srandom(level)
        ch.alignment = 0  # a kill moves it, and it counts
        assert (hooks.exp_for_kill(ch, mob, 20, 1), stock_rng.random()) == (want, after)
    start = ch.exp_per_level(ch.points) * 20
    for above, want in ((-1, 0), (0, 0), (1, 50), (75, 0), (76, 0), (300, -150)):
        ch.exp = start + above
        assert hooks.exp_change_at_death(ch) == want, above
    ch.extract(True)
    mob.extract(True)


# --- where the engine calls them -------------------------------------------------


def test_a_kill_and_a_death(pack, discord):
    told = pack(
        "a/one.py",
        _event("character_died", "victim, killer", "told.append((victim, killer, victim.in_room.vnum))")
        + _event(
            "exp_for_kill", "ch, victim, group_levels, members", "told.append((group_levels, members)); return 3", "xp"
        )
        + _event("exp_change_at_death", "victim", "told.append(victim.name); return -1", "loss"),
    )
    ch = make_pc(name="Hookkill", level=20)
    mob = spawn_mob(CITYGUARD, ch.in_room, level=1)
    ch.exp = 50000
    vnum, before = ch.in_room.vnum, ch.exp
    fight.damage(ch, mob, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert told == [(20, 1), (mob, ch, vnum)]
    assert ch.exp == before + 3
    del told[:]
    killer = spawn_mob(CITYGUARD, ch.in_room, level=40)
    ch.exp = 50000
    fight.damage(killer, ch, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert told == ["Hookkill", (ch, killer, vnum)]
    assert ch.exp == 49999
    killer.extract(True)
    ch.extract(True)


@pytest.mark.parametrize("how", ["kill", "slay"])
def test_a_handler_may_take_the_victim_away(pack, discord, how):
    told = pack("a/one.py", _event("character_died", "victim, killer", "told.append(killer); victim.extract(True)"))
    ch = make_pc(name="Hooktake", level=merc.MAX_LEVEL)
    mob = spawn_mob(CITYGUARD, ch.in_room, level=1)
    mob.name = "takenmob"
    if how == "kill":
        assert fight.damage(ch, mob, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False) is True
    else:
        run(ch, "slay takenmob")
    assert told == [ch]
    assert mob.instance_id not in instance.characters and not corpse_in_room(ch.in_room)
    assert discord.drain() == []
    ch.extract(True)


def test_a_login_and_a_quit(pack, discord):
    from rom24 import handler_pc

    told = pack(
        "a/one.py",
        _event("logged_out", "ch", "told.append(ch.name); ch.gold = 321"),
    )
    ch = make_pc(name="Hookquit")
    ch.desc = None
    run(ch, "quit")
    assert told == ["Hookquit"]
    # What a listener changes is in the last save.
    assert handler_pc.Pc.load("Hookquit").gold == 321


def test_each_pulse(pack, monkeypatch):
    told = pack("a/one.py", _event("pulse", "kind", "told.append(kind)"))
    monkeypatch.setattr(instance, "characters", {})
    for name in ("pulse_area", "pulse_npc", "pulse_violence", "pulse_point", "pulse_music"):
        monkeypatch.setattr(update, name, 1)
    update.pulse_once()
    assert told == ["area", "mobile", "violence", "tick"]
    update.pulse_once()
    assert len(told) == 4


# --- armor, misses, carry limits and level costs -----------------------------------


def _answer(name, parameters, body):
    return "@api.hook(api.hooks.%s)\ndef answer(%s):\n    %s\n" % (name, parameters, body)


def test_the_stock_rules_of_armor_weight_and_levels(booted_world):
    from types import SimpleNamespace

    from rom24 import const, handler_item

    ch = make_pc(name="Hookarmor", level=10)
    assert hooks.exp_for_level(ch, 5) == ch.exp_per_level(ch.points) * 5
    assert hooks.armor_cut(ch, 40, merc.DAM_SLASH) == 40
    assert [hooks.armor_times(slot) for slot in ("body", "head", "feet", "left_finger", "main_hand")] == [3, 2, 1, 0, 0]
    armor = SimpleNamespace(item_type=merc.ITEM_ARMOR, equipped_to="body", value=[4, 5, 6, 7])
    assert handler_item.Items.apply_ac(armor, 1) == 15  # ty: ignore[invalid-argument-type]
    strength, dex = ch.stat(merc.STAT_STR), ch.stat(merc.STAT_DEX)
    assert hooks.carry_weight(ch) == const.str_app[strength].carry * 10 + 10 * 25
    assert hooks.carry_count(ch) == merc.MAX_WEAR + 2 * dex + 10
    assert hooks.wield_weight(ch) == const.str_app[strength].wield * 10
    ch.silver, ch.gold = 25, 13  # merc.h get_carry_weight: silver / 10 + gold * 2 / 5
    assert hooks.carried_weight(ch) == state_checks.get_carry_weight(ch) == ch.carry_weight + 2 + 5
    ch.extract(True)


def test_a_pack_changes_what_armor_takes_and_whether_a_blow_lands(pack):
    pack("a/one.py", _answer("armor_cut", "victim, dam, dam_type", "return dam // 2"))
    ch = make_pc(name="Hookcut", level=50)
    mob = spawn_mob(CITYGUARD, ch.in_room)
    mob.hit = mob.max_hit = 5000
    fight.damage(ch, mob, 40, merc.TYPE_HIT, merc.DAM_SLASH, False)
    assert mob.hit == 5000 - 20  # stock's own cut takes 40 to 37 after the pack's
    pack("a/two.py", _answer("swing_missed", "ch, victim, dt, dam_type, skill", "return True"))
    for _ in range(20):
        fight.one_hit(ch, mob, merc.TYPE_UNDEFINED)
    assert mob.hit == 5000 - 20
    ch.extract(True)
    mob.extract(True)


def test_a_pack_changes_the_armor_of_a_slot(pack):
    from types import SimpleNamespace

    from rom24 import handler_item

    pack("a/one.py", _answer("armor_times", "slot", "return 5 if slot == 'left_finger' else None"))
    ring = SimpleNamespace(item_type=merc.ITEM_ARMOR, equipped_to="left_finger", value=[4, 5, 6, 7])
    assert handler_item.Items.apply_ac(ring, 2) == 30  # ty: ignore[invalid-argument-type]
    ring.equipped_to = "body"
    assert handler_item.Items.apply_ac(ring, 2) == 18  # ty: ignore[invalid-argument-type]


def test_a_pack_changes_what_a_level_costs(pack):
    pack("a/one.py", _answer("exp_for_level", "ch, level", "return 100 * level"))
    ch = make_pc(name="Hooklevel", level=10)
    ch.exp = 1050
    assert "1050 experience (50 exp to level)" in run(ch, "worth")
    update.gain_exp(ch, 100)
    assert (ch.level, ch.exp) == (11, 1150)
    ch.exp = 1150
    update.gain_exp(ch, -5000)
    assert ch.exp == 100  # no lower than level 1's
    ch.extract(True)


def test_a_pack_changes_what_one_carries_and_wields(pack):
    from helpers import spawn_item

    pack(
        "a/one.py",
        _answer("carry_weight", "ch", "return 7")
        + _answer("carry_count", "ch", "return 3")
        + _answer("wield_weight", "ch", "return 0"),
    )
    ch = make_pc(name="Hookcarry", level=10)
    assert (ch.can_carry_w(), ch.can_carry_n()) == (7, 3)
    pack("a/three.py", _answer("carried_weight", "ch", "return 99"))
    assert state_checks.get_carry_weight(ch) == 99
    spawn_item(SWORD, ch)
    assert "too heavy for you to wield" in run(ch, "wield sword")
    ch.level = merc.LEVEL_IMMORTAL
    assert (ch.can_carry_w(), ch.can_carry_n()) == (10000000, 1000)
    ch.extract(True)


def test_the_stock_weight_of_coins_and_a_pack_that_changes_it(pack):
    """Stock handler.c create_money: one coin weighs what its object does;
    a pile, gold / 5 and silver / 20."""
    from rom24 import object_creator

    one = instance.item_templates[merc.OBJ_VNUM_GOLD_ONE].weight
    assert [object_creator.create_money(*coins).weight for coins in ((1, 0), (50, 0), (0, 70), (12, 45))] == [
        one,
        10,
        3,
        2 + 2,
    ]
    assert hooks.money_weight(50, 0) == 10
    pack("a/one.py", _answer("money_weight", "gold, silver", "return gold // 300"))
    assert [object_creator.create_money(*coins).weight for coins in ((1, 0), (900, 0), (0, 70))] == [0, 3, 0]


def test_a_pack_says_what_a_too_heavy_weapon_does(pack):
    from helpers import spawn_item

    from rom24 import handler_game

    told = pack("a/one.py", _answer("weapon_too_heavy", "ch, weapon", "told.append(weapon.vnum); return True"))
    ch = make_pc(name="Hookheavy", level=10)
    sword = spawn_item(SWORD, ch)
    sword.level = 1
    run(ch, "wield sword")
    assert ch.slots.main_hand is sword
    pack("a/two.py", _answer("wield_weight", "ch", "return 0"))
    ch.affect_modify(handler_game.AFFECT_DATA(location=merc.APPLY_STR, modifier=0), True)
    assert told == [SWORD] and ch.slots.main_hand is sword  # the pack kept it
    ch.extract(True)


def test_a_pack_says_how_low_experience_goes(pack):
    pack("a/one.py", _answer("lowest_exp", "ch", "return -500"))
    ch = make_pc(name="Hooklow", level=10)
    ch.exp = 100
    update.gain_exp(ch, -1000)
    assert ch.exp == -500
    ch.extract(True)


def test_the_stock_floor_and_drop(booted_world):
    from helpers import spawn_item

    ch = make_pc(name="Hookdrop", level=10)
    assert hooks.lowest_exp(ch) == hooks.exp_for_level(ch, 1)
    sword = spawn_item(SWORD, ch)
    assert hooks.weapon_too_heavy(ch, sword) is True
    assert sword.in_room is ch.in_room
    ch.extract(True)


def test_a_pack_says_who_saves_and_what_a_dispel_does(pack, monkeypatch):
    from helpers import pin_range

    from rom24 import handler_game, handler_magic

    ch = make_pc(name="Hooksave", level=10)
    ch.affect_add(handler_game.AFFECT_DATA(type="armor", level=20, duration=5, location=merc.APPLY_AC, modifier=-20))
    # Stock: 50 + (10 - 10) * 5 = 50, a warrior keeps it; a roll of 49 saves.
    pin_range(monkeypatch, lambda a, b: 49)
    assert handler_magic.saves_spell(10, ch, merc.DAM_FIRE) is True
    # Stock dispel: 50 + (20 - 10) * 5 = 100, kept at 95; the armor holds and loses a level.
    assert handler_magic.check_dispel(10, ch, "armor") is False
    assert [af.level for af in ch.affected] == [19]
    told = pack(
        "a/one.py",
        _answer("saving_throw", "level, victim, dam_type", "told.append(level); return False")
        + _answer("dispel_save", "dis_level, spell_level, duration", "told.append(spell_level); return True"),
    )
    assert handler_magic.saves_spell(10, ch, merc.DAM_FIRE) is False
    assert handler_magic.saves_dispel(10, 20, 5) is True
    # Stock's check_dispel asks the pack's dispel_save.
    assert handler_magic.check_dispel(10, ch, "armor") is False and told == [10, 20, 19]
    pack("a/two.py", _answer("dispel", "dis_level, victim, sn", "victim.affect_strip(sn); return True"))
    assert handler_magic.check_dispel(10, ch, "armor") is True and ch.affected == []
    ch.extract(True)


def test_a_pack_says_a_skill_learning_affects_and_private_rooms(pack):
    from rom24 import handler_game, handler_magic
    from rom24.flags import RoomFlag

    ch = make_pc(name="Hookskill", level=10)
    ch.learned["kick"] = 40
    assert ch.get_skill("kick") == ch.stock_get_skill("kick") == 40
    room = ch.in_room
    was = room.room_flags
    room.room_flags |= RoomFlag.SOLITARY
    assert room.is_private() is True  # stock: one is here
    told = pack(
        "a/one.py",
        _answer("skill_of", "ch, sn", "return 77")
        + _answer("improve_skill", "ch, sn, success, multiplier", "told.append((sn, success)); return True")
        + _answer("joined_duration", "old, new", "return old.duration")
        + _answer("room_private", "room", "return False")
        + "@api.hook(api.hooks.affect_refused)\ndef no_blessing(ch, paf):\n    return paf.type == 'bless'\n"
        + "@api.hook(api.hooks.refusal)\ndef no_invoking(ch, deed, target):\n"
        + "    return 'Not here.' if deed == 'invoke' else None\n",
    )
    try:
        assert ch.get_skill("kick") == 77
        ch.check_improve("kick", True, 1)
        assert told == [("kick", True)] and ch.learned["kick"] == 40
        ch.affect_add(handler_game.AFFECT_DATA(type="bless", level=10, duration=5))
        assert ch.affected == []
        ch.affect_join(handler_game.AFFECT_DATA(type="armor", level=10, duration=5))
        ch.affect_join(handler_game.AFFECT_DATA(type="armor", level=10, duration=9))
        assert [af.duration for af in ch.affected] == [5]
        assert room.is_private() is False
        ch.affect_strip("armor")
        ch.captured.clear()
        handler_magic.obj_cast_spell("armor", 10, ch, ch, None)
        assert ch.affected == [] and "Not here.\n" in ch.captured
    finally:
        room.room_flags = was
        ch.extract(True)


def test_a_pack_hears_what_one_puts_on_and_takes_off(pack):
    """hooks.put_on and hooks.taken_off: at Living.raw_equip and
    raw_unequip, after the armor, before the affects."""
    from helpers import spawn_item

    ch = make_pc(name="Hookwear", level=10)
    told = pack(
        "a/one.py",
        _event("put_on", "ch, obj, slot", "told.append(('on', obj, slot, obj.equipped_to, ch.hitroll))")
        + _event("taken_off", "ch, obj, slot", "told.append(('off', obj, slot, obj.equipped_to, ch.hitroll))", "off"),
    )
    sword = spawn_item(SWORD, ch)
    before = ch.hitroll
    ch.raw_equip(sword, "main_hand")
    ch.raw_unequip(sword)
    assert told == [("on", sword, "main_hand", "main_hand", before), ("off", sword, "main_hand", None, ch.hitroll)]
    ch.extract(True)


def test_a_pack_hears_when_an_affect_leaves_a_character(pack):
    """hooks.character_affect_ended: at Living.affect_remove, after its
    changes are undone."""
    from rom24 import handler_game

    ch = make_pc(name="Hookaff", level=10)
    told = pack(
        "a/one.py",
        _event("character_affect_ended", "ch, paf", "told.append((paf.type, ch.hitroll, paf in ch.affected))"),
    )
    before = ch.hitroll
    paf = handler_game.AFFECT_DATA(
        type="bless", where=merc.TO_AFFECTS, duration=5, location=merc.APPLY_HITROLL, modifier=3
    )
    ch.affect_add(paf)
    ch.affect_strip("bless")
    assert told == [("bless", before, False)]
    ch.extract(True)


def _a_leader(name):
    """A player, its charmed pet and a player who follows it."""
    master = make_pc(name=name, level=10)
    pet = spawn_mob(CITYGUARD, master.in_room)
    pet.master, master.pet = master.instance_id, pet.instance_id
    pet.affected_by |= AffectFlag.CHARM
    friend = make_pc(name=name + "f", level=10)
    friend.master = friend.leader = master.instance_id
    return master, pet, friend


def test_followers_at_extract_is_the_one_hook_of_a_leader_who_goes(pack):
    """followers_at_extract alone says what happens to the pet and the
    followers of one who leaves the game (there is no master_gone). Stock:
    the pet fades, and the followers stop following. A pack's answer is
    all of it."""
    assert not hasattr(hooks, "master_gone")
    master, pet, friend = _a_leader("Leadone")
    master.extract(True)
    assert pet.instance_id not in instance.characters and friend.master is None
    told = pack(
        "a/one.py", _answer("followers_at_extract", "ch, pulled", "told.append((ch.name, pulled)); return True")
    )
    master, pet, friend = _a_leader("Leadtwo")
    master.extract(True)
    assert told == [("Leadtwo", True)]
    assert pet.instance_id in instance.characters and friend.master == master.instance_id
    for one in (pet, friend):
        one.master = one.leader = None
        one.extract(True)


def test_the_stock_lag(booted_world):
    """Stock merc.h WAIT_STATE and DAZE_STATE 1841-1842: the longer of the two."""
    ch = make_pc(name="Hooklag")
    assert hooks.wait_pulses(ch, 12, "shout") == 12 and hooks.daze_pulses(ch, 24, "trip") == 24
    state_checks.WAIT_STATE(ch, 12, "shout")
    state_checks.WAIT_STATE(ch, 4)
    state_checks.DAZE_STATE(ch, 24, "trip")
    state_checks.DAZE_STATE(ch, 8)
    assert (ch.wait, ch.daze) == (12, 24)
    ch.extract(True)


def test_a_pack_changes_the_lag_of_one_command_or_of_all(pack, monkeypatch):
    """The pack hears what makes one wait: a skill's, a spell's or a command's
    name, so it may change one stock command and leave the rest."""
    told = pack(
        "a/one.py",
        _answer(
            "wait_pulses",
            "ch, pulses, what",
            "told.append((what, pulses)); return {'shout': 2, 'pick lock': 0}.get(what)",
        ),
    )
    pack("a/two.py", _answer("daze_pulses", "ch, pulses, what", "return pulses * 2"))
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)
    ch = make_pc(name="Hooklag", level=20)
    for command, what, pulses, wait in (
        ("shout hello", "shout", 12, 2),
        ("pick north", "pick lock", 12, 0),
        ("recall", None, 0, 0),
    ):
        ch.wait = 0
        told.clear()
        run(ch, command)
        assert told == ([(what, pulses)] if what else []) and ch.wait == wait
    state_checks.DAZE_STATE(ch, 8, "trip")
    assert ch.daze == 16
    ch.extract(True)


def test_each_stock_lag_says_what_makes_one_wait():
    """A pack can change the lag of one stock command only when the command
    names it: each call in the engine and in core gives ``what``, and none
    sets ch.wait or ch.daze by itself."""
    import ast
    import pathlib

    root = pathlib.Path(__file__).parents[1] / "src"
    files = [*(root / "rom24").rglob("*.py"), *(root / "packs" / "core").rglob("*.py")]
    nameless, calls = [], 0
    for path in files:
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            where = "%s:%d" % (path.relative_to(root), getattr(node, "lineno", 0))
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                owner = getattr(node.func.value, "id", "")
                wants = {
                    ("state_checks", "WAIT_STATE"): 3,
                    ("state_checks", "DAZE_STATE"): 3,
                    ("ctx", "wait"): 2,
                    ("ctx", "daze"): 3,
                }.get((owner, node.func.attr))
                if wants:
                    calls += 1
                    if len(node.args) < wants:
                        nameless.append(where)
            if "commands" in path.parts and isinstance(node, ast.Assign | ast.AugAssign):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                if any(isinstance(one, ast.Attribute) and one.attr in ("wait", "daze") for one in targets):
                    nameless.append(where)
    assert nameless == [] and calls > 30
