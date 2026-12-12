"""rom24.hooks: what a pack may listen to, and the rules it may change."""
import pytest

from helpers import _room, corpse_in_room, make_pc, run, spawn_mob

from rom24 import fight, game_utils, hooks, instance, merc, registry, stock_rng, update

CITYGUARD = 3060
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
        name, function, parameters, body % (parameters + ",") if "%s" in body else body,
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
    told = pack("a/one.py", _event("exp_change_at_death", "victim", "told.append(victim); return {'Hookexp': -5}.get(victim.name)"))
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
        pack("a/one.py", "@api.hook(api.hooks.exp_for_kill)\ndef answer(ch, victim, group_levels, members):\n    return %s\n" % answer)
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
    for parameters, named in (("victim, corpse", "corpse"), ("victim, killer=None", "killer=None"), ("*victims", "victims")):
        with pytest.raises(TypeError, match=r"%s' is no parameter of the hook character_died\(victim, killer\)" % named):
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
        + _event("exp_for_kill", "ch, victim, group_levels, members", "told.append((group_levels, members)); return 3", "xp")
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
