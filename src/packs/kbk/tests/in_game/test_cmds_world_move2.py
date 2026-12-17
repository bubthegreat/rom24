"""KBK's own movement and woodcraft commands (commands/cmds_world_move2.py)."""

from helpers import _room, pin_range, run, spawn_mob

from rom24 import instance, merc
from rom24.flags import AffectFlag, ExitFlag, ImmFlag

CAMOUFLAGE = AffectFlag(1 << 30)
LION = 2909
AFT_SKILL = 1  # KBK merc.h


def kept(ch, sn):
    """KBK's own fields of ch's affect of sn: its aftype (merc.h AFT_*) and
    the line `affects` shows (affect_list_msg)."""
    [held] = [af.packs["kbk"] for af in ch.affected if af.type == sn]
    return held.aftype, held.affect_list_msg


def ranger(players, name, level=50, **skills):
    ch = players(name, guild="ranger", level=level)
    ch.learned.update(skills)
    return ch


def wild(monkeypatch, ch, sector=merc.SECT_FIELD):
    monkeypatch.setattr(ch.in_room, "sector_type", sector)


def an_exit(ch):
    """The first way out of ch's room: its door number and exit."""
    return next((door, pexit) for door, pexit in enumerate(ch.in_room.exit) if pexit and pexit.to_room)


def low_rolls(monkeypatch):
    pin_range(monkeypatch, lambda a, b: a)


def test_awareness(players, said, monkeypatch):
    ch = ranger(players, "Moveaware", awareness=100)
    low_rolls(monkeypatch)
    run(ch, "awareness")
    assert "You start watching your surroundings more carefully." in said(ch)
    assert kept(ch, "awareness") == (AFT_SKILL, "grants the ability to detect camouflaged") and ch.mana == 990
    run(ch, "awareness")
    assert "You are already alert to the forests." in said(ch)


def test_awareness_fails_on_a_high_roll(players, said, monkeypatch):
    ch = ranger(players, "Moveaware2", awareness=50)
    pin_range(monkeypatch, lambda a, b: b)
    run(ch, "awareness")
    assert "become distracted" in said(ch) and ch.mana == 995 and not ch.is_affected("awareness")


def test_blending_needs_a_forest(players, said, monkeypatch):
    ch = ranger(players, "Moveblend", **{"forest blending": 100})
    wild(monkeypatch, ch, merc.SECT_CITY)
    run(ch, "blending")
    assert "You aren't within a suitable forest environment." in said(ch)
    wild(monkeypatch, ch, merc.SECT_FOREST)
    low_rolls(monkeypatch)
    run(ch, "blending")
    assert "You attempt to blend in with the forests." in said(ch)
    assert kept(ch, "forest blending") == (AFT_SKILL, "camouflaged in your surroundings") and ch.wait == 6


def test_animalcall_brings_a_charmed_lion(players, said, monkeypatch):
    ch = ranger(players, "Movecall", **{"animal call": 100})
    wild(monkeypatch, ch)
    low_rolls(monkeypatch)
    run(ch, "animalcall lion")
    assert "A beast of the wilds responds to your call!" in said(ch)
    lion = next(mob for mob in instance.npcs.values() if mob.vnum == LION and mob.master == ch.instance_id)
    try:
        assert lion.in_room is ch.in_room and lion.affected_by & AffectFlag.CHARM
        assert (lion.max_hit, lion.level, lion.damroll) == (ch.max_hit, 50, 50)
        assert ch.mana == 950 and kept(ch, "animal call") == (AFT_SKILL, "unable to call upon the wilds")
        ch.affect_strip("animal call")
        run(ch, "animalcall wolf")
        assert "You already have an animal you should care for." in said(ch)
    finally:
        lion.extract(True)


def test_animalcall_asks_which(players, said):
    ch = ranger(players, "Movecall2", **{"animal call": 100})
    run(ch, "animalcall")
    assert "Call out for which animal? (Falcon, Bear, Lion, Wolf)" in said(ch)


def test_door_bash_breaks_a_locked_door(players, said, monkeypatch):
    ch = ranger(players, "Movedoor", **{"door bash": 100})
    door, pexit = an_exit(ch)
    monkeypatch.setattr(pexit, "exit_info", ExitFlag.ISDOOR | ExitFlag.CLOSED | ExitFlag.LOCKED)
    monkeypatch.setattr(pexit, "keyword", "door")
    low_rolls(monkeypatch)  # it breaks, and ch keeps its footing (1 < dex)
    run(ch, "door %s" % merc.dir_name[door])
    assert "You slam into the %s door and it cracks open with a deafening sound!" % merc.dir_name[door] in said(ch)
    assert not pexit.exit_info & (ExitFlag.CLOSED | ExitFlag.LOCKED)
    assert ch.wait == 12 and not ch.is_affected("door bash")


def test_door_bash_wants_a_locked_door(players, said, monkeypatch):
    ch = ranger(players, "Movedoor2", **{"door bash": 100})
    door, pexit = an_exit(ch)
    monkeypatch.setattr(pexit, "exit_info", ExitFlag.ISDOOR | ExitFlag.CLOSED)
    run(ch, "door %s" % merc.dir_name[door])
    assert "It's already unlocked, why not just use the knob?" in said(ch)


def test_creep_moves_one_who_is_camouflaged(players, said, monkeypatch):
    ch = ranger(players, "Movecreep", creep=80)
    ch.in_room.get(ch)
    _room(3001).put(ch)
    door, pexit = an_exit(ch)
    run(ch, "creep %s" % merc.dir_name[door])
    assert "You must be blended in with your surroundings to creep." in said(ch)
    ch.affected_by |= CAMOUFLAGE
    run(ch, "creep %s" % merc.dir_name[door])
    assert ch.in_room.instance_id == pexit.to_room
    assert ch.wait == 20 and not ch.is_affected("creep")


def test_acute_vision(players, said, monkeypatch):
    ch = ranger(players, "Moveacute", **{"acute vision": 100})
    low_rolls(monkeypatch)
    run(ch, "acute")
    assert "Your vision sharpens." in said(ch)
    assert kept(ch, "acute vision") == (AFT_SKILL, "grants the ability to detect camouflaged") and ch.mana == 975


def test_shadowgate_steps_to_a_mob(players, said, monkeypatch):
    ch = ranger(players, "Movegate", shadowgate=100)
    there = _room(3001)
    guard = spawn_mob(LION, there, level=5)
    guard.imm_flags &= ~ImmFlag.SUMMON
    rolls = iter([1, 100])  # the skill passes; the guard does not save
    pin_range(monkeypatch, lambda a, b: next(rolls, 50))
    try:
        run(ch, "shadowgate lion")
        assert "You step into the shadowplane and vanish." in said(ch)
        assert ch.in_room is there and ch.mana == 930 and ch.wait == 12
    finally:
        guard.extract(True)


def test_shadowgate_cannot_take_one_to_a_mob_immune_to_summoning(players, said, monkeypatch):
    ch = ranger(players, "Movegate3", shadowgate=100)
    lion = spawn_mob(LION, _room(3001), level=5)  # immune to summoning
    low_rolls(monkeypatch)
    try:
        run(ch, "shadowgate lion")
        assert said(ch) == "You failed.\n" and ch.mana == 1000 and ch.wait == 12
    finally:
        lion.extract(True)


def test_shadowgate_fails_without_skill(players, said):
    ch = ranger(players, "Movegate2")
    run(ch, "shadowgate lion")
    assert said(ch) == "Huh?\n"


def test_camouflage(players, said, monkeypatch):
    ch = ranger(players, "Movecamo", camouflage=100)
    run(ch, "camouflage")
    assert "There is no cover here." in said(ch)
    wild(monkeypatch, ch, merc.SECT_FOREST)
    low_rolls(monkeypatch)
    run(ch, "camouflage")
    assert "You attempt to blend in with your surroundings." in said(ch)
    assert ch.affected_by & CAMOUFLAGE


def test_camp_puts_one_to_sleep(players, said, monkeypatch):
    ch = ranger(players, "Movecamp", camp=100)
    wild(monkeypatch, ch, merc.SECT_HILLS)
    run(ch, "camp")
    assert "You settle down and set up camp." in said(ch)
    assert kept(ch, "camp") == (AFT_SKILL, "increased regeneration") and ch.position == merc.POS_SLEEPING


def test_hometown_is_only_in_its_room(players, said):
    ch = ranger(players, "Movehome")
    run(ch, "hometown")
    assert said(ch) == "You can't do that here.\n"
    ch.in_room.get(ch)
    _room(3008).put(ch)
    ch.alignment, ch.gold = 0, 0
    ch.packs["kbk"].hometown = 1
    run(ch, "hometown")
    cost = 50 * ch.level * ch.level
    assert said(ch) == (
        "Available hometowns to you are: \n"
        "Midgaard           (Current hometown)\n"
        "New Thalos         %d gold.\n"
        "Naiadia            %d gold.\n" % (cost, cost)
    )


def test_hometown_moves_one_for_gold(players, said):
    """KBK act_move.c do_hometown 2936-3011: 50 gold a level squared; a town
    one's alignment and ethos allow; the word may be the start of its name."""
    ch = ranger(players, "Movehomer")
    ch.in_room.get(ch)
    _room(3008).put(ch)
    ch.alignment, ch.gold = 0, 0
    ch.packs["kbk"].hometown = 1
    cost = 50 * ch.level * ch.level
    run(ch, "hometown new")
    assert said(ch) == "You don't have enough money.\n"
    ch.gold = cost + 7
    run(ch, "hometown mid")
    assert said(ch) == "That is your current hometown already.\n"
    run(ch, "hometown arkham")
    assert said(ch) == "You cannot live there.\n"
    run(ch, "hometown nowhere")
    assert said(ch) == "You cannot live there.\n"  # KBK hometown_lookup gives 0, where none may live
    run(ch, "hometown new")
    assert said(ch) == "Your hometown is now New Thalos.\n"
    assert ch.packs["kbk"].hometown == 2 and ch.gold == 7


def test_cloak_and_uncloak(players, said, monkeypatch):
    ch = ranger(players, "Movecloak", level=51, cloak=100)
    hit = ch.max_hit
    low_rolls(monkeypatch)
    run(ch, "cloak")
    assert "You cloak your presence." in said(ch)
    assert ch.affected_by & AffectFlag.SNEAK and ch.max_hit == hit + 51 * 5
    run(ch, "cloak")
    assert "You throw your cloak to the side, exposing yourself." in said(ch)
    assert not ch.is_affected("cloak") and ch.max_hit == hit


def test_a_cloak_hides_the_name_and_the_file_keeps_it(players, said, monkeypatch):
    """KBK act_move.c do_cloak 3394-3460: the cloaked one is "cloaked
    figure", called so by others; its own name (original_name) stays, and
    is the name of its file (save.c 104, 132)."""
    from rom24 import api

    ch = ranger(players, "Movecloakn", level=51, cloak=100)
    other = players("Movewatch")
    low_rolls(monkeypatch)
    run(ch, "cloak")
    assert ch.name == "cloaked figure" and ch.true_name == "Movecloakn"
    assert api.pack_module("kbk/lib/state.py").original_name(ch) == "Movecloakn"
    assert ch.packs["kbk"].cloaked == 1
    assert other.get_char_room("cloaked") is ch and other.get_char_room("movecloakn") is None
    run(ch, "cloak")
    assert ch.name == "Movecloakn" and ch.packs["kbk"].cloaked == 0
    assert other.get_char_room("movecloakn") is ch


def test_a_cloaked_one_logs_in_cloaked(players, said, monkeypatch):
    """KBK save.c 456 writes no affect of the cloak; it writes cloaked
    (IsCloaked) and the true name. comm.c 2499-2537 cloaks again at the
    login, without a roll."""
    from rom24 import handler_pc, hooks

    ch = ranger(players, "Movecloakl", level=51, cloak=100)
    hit = ch.max_hit
    low_rolls(monkeypatch)
    run(ch, "cloak")
    ch.save()
    room = ch.in_room
    ch.extract(True)
    back = handler_pc.Pc.load("Movecloakl")
    try:
        assert back.name == "Movecloakl" and back.packs["kbk"].cloaked == 1
        room.put(back)
        back.captured = []
        monkeypatch.setattr(back, "send", back.captured.append)
        pin_range(monkeypatch, lambda a, b: b)  # no roll: a failed one would not cloak
        hooks.entering(back)  # comm.c 2499-2537: before the room (hooks/creation.py)
        assert "You cloak your presence.\n" in back.captured
        assert back.name == "cloaked figure" and back.true_name == "Movecloakl"
        assert back.max_hit == hit + 51 * 5
        assert len([paf for paf in back.affected if paf.type == "cloak"]) == 6
    finally:
        back.extract(True)
        handler_pc.retire_pfile("Movecloakl")


def test_death_throws_the_cloak_aside(players, said, monkeypatch):
    """KBK fight.c raw_kill_new 3990: do_cloak(victim, "auto")."""
    from rom24 import api

    ch = ranger(players, "Movecloakd", level=51, cloak=100)
    killer = players("Movekiller")
    low_rolls(monkeypatch)
    run(ch, "cloak")
    said(ch)
    api.pack_module("kbk/lib/fight.py").raw_kill(killer, ch)
    assert ch.name == "Movecloakd" and not ch.is_affected("cloak") and ch.packs["kbk"].cloaked == 0
    assert "You throw your cloak" not in said(ch)
