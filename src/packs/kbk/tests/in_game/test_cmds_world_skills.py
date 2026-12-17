"""KBK's skill commands and db/update commands (commands/cmds_world_skills.py,
commands/cmds_world_db.py)."""

import json
import os

import pytest
from helpers import pin_range, run, spawn_mob

from rom24 import api, const, fight, hooks, instance, merc, update
from rom24.flags import ActFlag

CITYGUARD = 3060


def gone(*mobs):
    for mob in mobs:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


# --- groups, ginfo ---------------------------------------------------------------------


def test_groups_and_ginfo_say_nothing(players):
    """KBK skills.c 569: do_groups has no body."""
    ch = players("Skgroups")
    assert run(ch, "groups") == ""
    assert run(ch, "ginfo") == ""


# --- skills -----------------------------------------------------------------------------


def test_skills_shows_every_level_and_filters_by_name(players):
    ch = players("Skskills", guild="thief", level=30)
    ch.learned = {"gag": 75, "plant explosive": 40}
    out = run(ch, "skills")
    level_gag = ch.guild.level_of(const.skill_table["gag"])
    assert "Level %2d: gag                 75%%" % level_gag in out
    assert "plant explosive    n/a" in out  # above one's level, still shown (KBK has no fAll test)
    out = run(ch, "skills plant")
    assert "plant explosive" in out and "gag" not in out
    assert run(ch, "skills zzz") == "You don't know any skill matching 'zzz'.\n"
    assert run(ch, "skills 70") == "Levels must be between 1 and %d.\n" % merc.LEVEL_HERO


# --- spells -----------------------------------------------------------------------------


def test_spells_only_for_a_caster(players):
    ch = players("Skspellw", guild="warrior")
    assert run(ch, "spells") == "Your class knows no spells.\n"


def test_spells_lists_a_casters_spells_with_mana(players):
    ch = players("Skspellc", guild="channeler", level=50)
    ch.learned = {"armor": 80, "cure light": 80}
    out = run(ch, "spells")
    assert "Level  1: armor               %3d mana  " % max(const.skill_table["armor"].min_mana, 1) in out
    assert "cure light" not in out  # communed, not cast
    assert run(ch, "spells 1 x") == "Arguments must be numerical or all.\n"


# --- gain -------------------------------------------------------------------------------


def test_gain_converts_and_reverts(players, said):
    ch = players("Skgain", room_vnum=merc.ROOM_VNUM_TEMPLE)
    assert run(ch, "gain") == "You can't do that here.\n"
    trainer = spawn_mob(CITYGUARD, ch.in_room)
    trainer.act |= ActFlag.TRAIN
    said(ch)
    run(ch, "gain")
    assert "Use gain convert to convert 10 practices into 1 train." in said(ch)
    ch.practice, ch.train = 12, 0
    assert "helps you apply your practice to training" in run(ch, "gain convert")
    assert (ch.practice, ch.train) == (2, 1)
    assert "helps you apply your training to skills practices." in run(ch, "gain revert")
    assert (ch.practice, ch.train) == (12, 0)
    assert "tells you 'You do not have the training" in run(ch, "gain revert")
    assert "tells you 'I do not understand...'" in run(ch, "gain list")
    gone(trainer)


# --- call -------------------------------------------------------------------------------


def test_call_a_non_power_is_refused_to_a_mortal(players):
    ch = players("Skcallm", guild="channeler", level=50)
    ch.learned = {"armor": 90}
    assert run(ch, "call armor") == "You can't call that.\n"
    assert run(ch, "call") == "Call which what where?\n"


def test_an_immortal_calls_any_spell(players, monkeypatch):
    ch = players("Skcalli", guild="channeler", level=60)
    ch.learned = {"armor": 100}
    pin_range(monkeypatch, lambda a, b: a)
    mana = ch.mana
    run(ch, "call armor")
    assert ch.is_affected("armor") and ch.mana < mana


def _skill_kinds():
    """Each KBK skill's ctype (kbk_skills.json, which the converter makes)."""
    with open(os.path.join(os.path.dirname(__file__), "..", "..", "kbk_skills.json"), encoding="utf-8") as fp:
        return {name: row["ctype"] for name, row in json.load(fp).items()}


def test_a_power_with_no_code_yet_is_a_stub(players, monkeypatch):
    ch = players("Skcalls", guild="channeler", level=60)
    # A power of KBK's that no part has written yet: the first in the table,
    # or, when every one is written, the first power made unwritten here.
    powers = [name for name, kind in _skill_kinds().items() if kind == "power" and name in const.skill_table]
    unwritten = [name for name in powers if const.skill_table[name].spell_fun is const.SPELL_FUN_NULL]
    name = unwritten[0] if unwritten else powers[0]
    if not unwritten:
        monkeypatch.setitem(
            const.skill_table, name, const.skill_table[name].model_copy(update={"spell_fun": const.SPELL_FUN_NULL})
        )
    ch.learned = {name: 100}
    assert run(ch, "call '%s'" % name) == "That power does not work here yet.\n"


# --- plant explosive -------------------------------------------------------------------


def test_plant_explosive_hides_a_bomb(players, monkeypatch):
    ch, victim = players("Skplanter", guild="thief"), players("Skplanted")
    victim.packs["kbk"].newbie = False
    ch.learned = {"plant explosive": 100}
    monkeypatch.setattr(fight, "is_safe", lambda ch, victim: False)
    assert run(ch, "plantexplosive skplanted") == "You must specify a timer for the explosive.\n"
    assert run(ch, "plantexplosive skplanted 0") == "You can't set a timer that is less than at least an hour!\n"
    rolls = iter([50, 1, 2, 3])  # the chance, then the three words
    pin_range(monkeypatch, lambda a, b: next(rolls))
    out = run(ch, "plantexplosive skplanted 5")
    assert out == "You have successfully planted an explosive among Skplanted's belongings!\n"
    bomb = instance.items[victim.inventory[-1]]
    assert bomb.vnum == 218 and bomb.short_descr == "a black iron whip" and bomb.timer == 5
    assert bomb.name == "iron whip" and bomb.owner == "Skplanter"
    [held] = [af.packs["kbk"] for af in ch.affected if af.type == "plant explosive"]
    assert (held.aftype, held.affect_list_msg) == (
        2,
        "prevents planting of explosives",
    )  # KBK skills.c 1279-1282: AFT_POWER
    assert run(ch, "plantexplosive skplanted 5") == "You have not yet crafted another explosive to plant.\n"
    bomb.extract()


def test_plant_explosive_spares_a_newbie_and_a_short_ghost(players, monkeypatch):
    """KBK skills.c 1263: isNewbie(victim) || victim->ghost != 0."""
    ch, victim = players("Skplantg", guild="thief"), players("Skplantgv")
    ch.learned = {"plant explosive": 100}
    monkeypatch.setattr(fight, "is_safe", lambda ch, victim: False)
    victim.packs["kbk"].newbie, victim.packs["kbk"].ghost_timer = False, 4
    refused = "You cannot plant explosives on those who cannot defend themselves.\n"
    assert run(ch, "plantexplosive skplantgv 5") == refused
    victim.packs["kbk"].ghost_timer, victim.packs["kbk"].newbie = 0, True
    assert run(ch, "plantexplosive skplantgv 5") == refused and not victim.inventory


def test_plant_explosive_can_fail_unseen(players, monkeypatch):
    ch, victim = players("Skplantf", guild="thief"), players("Skplantv")
    victim.packs["kbk"].newbie = False
    ch.learned = {"plant explosive": 100}
    monkeypatch.setattr(fight, "is_safe", lambda ch, victim: False)
    pin_range(monkeypatch, lambda a, b: 90)
    assert run(ch, "plantexplosive skplantv 3") == "You failed to plant the explosive, but remained uncaught.\n"
    assert ch.is_affected("plant explosive")


def test_plant_explosive_not_on_a_mob(players, monkeypatch):
    ch = players("Skplantm", guild="thief")
    ch.learned = {"plant explosive": 100}
    mob = spawn_mob(CITYGUARD, ch.in_room)
    monkeypatch.setattr(fight, "is_safe", lambda ch, victim: False)
    assert run(ch, "plantexplosive guard 3") == "They are too wary for you to plant an explosive on.\n"
    gone(mob)


# --- disguise, undisguise ---------------------------------------------------------------


def test_disguise_takes_the_name_of_the_dead(players):
    """KBK skills.c do_disguise 1613-1649: one takes the name of whom the
    corpse was (corpse_of, fight.c 3675), and keeps one's own for the file.
    KBK checks no skill. The affect's end gives the name back (handler.c
    affect_remove 1590)."""
    ch = players("Skdisg", guild="thief")
    other = players("Skdisgw")
    assert run(ch, "disguise") == "You must specify a target.\n"
    assert run(ch, "disguise nothinghere") == "That isn't here.\n"
    mob = spawn_mob(CITYGUARD, ch.in_room)
    who = mob.short_descr
    fight.raw_kill(mob)
    assert (
        run(ch, "disguise corpse")
        == "Using the corpse and its belongings, you cleverly disguise yourself as %s!\n" % who
    )
    assert ch.name == who and ch.true_name == "Skdisg"
    assert other.get_char_room(who.split()[-1]) is ch
    state = api.pack_module("kbk/lib/state.py")
    disguise = next(paf for paf in ch.affected if paf.type == "disguise")
    timer = next(paf for paf in ch.affected if paf.type == "disguise timer")
    assert (disguise.duration, timer.duration) == (ch.level, ch.level // 10)
    assert state.affect(disguise).affect_list_msg == "disguised as %s" % who
    assert state.affect(timer).affect_list_msg == "prevents usage of disguise"
    assert state.affect(disguise).aftype == state.AFT_SKILL
    assert run(ch, "disguise corpse") == "You have not yet readied yourself to craft a disguise.\n"
    ch.affect_strip("disguise timer")
    assert run(ch, "disguise corpse") == "You are already disguised!\n"
    ch.affect_strip("disguise")
    assert ch.name == "Skdisg"


def test_a_disguise_as_a_thing_that_is_no_corpse(players):
    """KBK's bug, copied: disguise takes any object here, and one that is no
    corpse was nobody: its corpse_of is "none" (db.c 2991)."""
    from helpers import spawn_item

    ch = players("Skdisgn", guild="thief")
    spawn_item(3022, ch)
    assert run(ch, "disguise sword") == "Using the corpse and its belongings, you cleverly disguise yourself as none!\n"
    assert ch.name == "none" and ch.true_name == "Skdisgn"
    ch.affect_strip("disguise")
    assert ch.name == "Skdisgn"


def test_undisguise_tosses_the_disguise(players):
    from rom24 import handler_game

    ch = players("Skundisg", guild="thief", level=60)
    assert run(ch, "undisguise") == "Huh?\n"
    ch.learned = {"disguise": 75}
    assert run(ch, "undisguise") == "You aren't wearing a disguise!\n"
    ch.affect_add(handler_game.AFFECT_DATA(type="disguise", level=60, duration=5))
    assert run(ch, "undisguise") == "You toss your disguise aside.\n"
    assert not ch.is_affected("disguise")


# --- gag --------------------------------------------------------------------------------


def test_gag_needs_a_sleeper(players, monkeypatch):
    ch = players("Skgager", guild="thief")
    assert run(ch, "gag") == "You do not know where to start.\n"
    ch.learned = {"gag": 100}
    assert run(ch, "gag") == "Gag who?\n"
    assert run(ch, "gag skgager") == "Kinky.\n"
    mob = spawn_mob(CITYGUARD, ch.in_room)
    monkeypatch.setattr(fight, "is_safe", lambda ch, victim: False)
    assert run(ch, "gag guard") == "But they are still awake!\n"
    gone(mob)


def test_gag_slides_a_gag_in(players, monkeypatch):
    ch, victim = players("Skgagger", guild="thief"), players("Skgagged")
    ch.learned = {"gag": 100}
    victim.position = merc.POS_SLEEPING
    monkeypatch.setattr(fight, "is_safe", lambda ch, victim: False)
    pin_range(monkeypatch, lambda a, b: a)  # the roll 1, the duration 0
    out = run(ch, "gag skgagged")
    assert out == "Skgagged wakes and stands up.\nYou deftly slide a gag into Skgagged's mouth.\n"
    assert victim.is_affected("gag") and victim.position == merc.POS_STANDING  # woken by it
    assert victim.affected[0].packs["kbk"].aftype == 1  # KBK skills.c do_gag: AFT_SKILL


def test_a_failed_gag_falls_off(players, monkeypatch):
    ch, victim = players("Skgagf", guild="thief"), players("Skgagw")
    ch.learned = {"gag": 100}
    victim.position = merc.POS_SLEEPING
    monkeypatch.setattr(fight, "is_safe", lambda ch, victim: False)
    pin_range(monkeypatch, lambda a, b: b)  # the roll 100
    out = run(ch, "gag skgagw")
    assert "You tie a gag around Skgagw's mouth, but it falls off." in out
    assert not victim.is_affected("gag")
    ch.fighting = victim.fighting = None


# --- specialize -------------------------------------------------------------------------


def test_specialize_lists_and_takes_a_weapon(players):
    """KBK skills.c do_specialize 741-835: one's count of specializations
    (pcdata->special); 80% in the weapon's skill; staff counts as spear and
    whip as flail; the weapon's "ws" group is learned."""
    from rom24.flags import PlrFlag

    ch = players("Skspec", guild="warrior", level=30)
    held = ch.packs["kbk"]
    assert run(ch, "specialize") == "You have no specializations available.\n"
    held.special = 2
    assert run(ch, "specialize") == (
        "You can currently specialize in: sword dagger spear mace axe flail whip polearm staff hand to hand \n"
    )
    assert run(ch, "specialize bow") == "You can't specialize in that.\n"
    ch.learned["spear"], ch.learned["sword"] = 85, 60
    assert run(ch, "specialize sword") == "You do not feel knowledgable enough in that weapon to specialize in it.\n"
    assert run(ch, "specialize spear") == "You are now specialized in spear.\n"
    assert held.warrior_specs[0] == 3 and held.special == 1
    assert "ws spear" in ch.group_known and ch.learned.get("impale", 0) > 0
    ch.learned["staff"] = 90
    assert run(ch, "specialize staff") == "You are already specialized in that.\n"
    assert "spear" not in run(ch, "specialize") and "staff" not in run(ch, "specialize")
    held.warrior_specs = [1, 2, 3, 4, 5, 6, 7, 8]
    ch.learned["hand to hand"] = 90
    assert run(ch, "specialize hand") == "You cannot specialize anymore!\n"
    ch.act |= PlrFlag(1 << 10)  # KBK PLR_BETRAYER (K)
    assert run(ch, "specialize") == "You don't feel ready to specialize.\n"


# --- memory, vlist, tickforce -----------------------------------------------------------


def test_memory_is_for_level_60(players):
    assert run(players("Skmemlow", level=55), "memory") == "Huh?\n"
    out = run(players("Skmem", level=60), "memory")
    assert "Areas   %5d\n" % len(instance.areas) in out and "Shops" in out
    # KBK db.c 3903-3909: its database (sqlite, which KBK still calls MySQL), and the prince's timer.
    timer = api.pack_module("kbk/specials/specials_fighters.py").TIMER["obsidian prince"]
    assert out.endswith("MySQL Connection Active: YES\nObsidian Prince Timer  : %d\n" % timer)


def test_vlist_lists_the_areas_by_vnum(players):
    out = run(players("Skvlist", level=60), "vlist")
    assert out.startswith("[Num] [Area Name                  ] (lvnum-uvnum) [Filename  ]\n")
    areas = list(instance.areas.values())
    first = min((a for a in areas if a.min_vnum > 0), key=lambda a: a.min_vnum)
    line = "[%3d] %-29.29s (%-5d-%5d) %-12.12s\n" % (
        areas.index(first),
        first.name,
        first.min_vnum,
        first.max_vnum,
        first.file_name,
    )
    assert out.splitlines(keepends=True)[1] == line


def test_tickforce_runs_a_tick(players, monkeypatch):
    ran = []
    for name in ("weather_update", "char_update", "item_update"):
        monkeypatch.setattr(update, name, lambda name=name: ran.append(name))
    monkeypatch.setattr(hooks, "pulse", lambda kind: ran.append(kind))
    run(players("Sktick", level=60), "tickforce")
    assert ran == ["weather_update", "char_update", "item_update", "tick"]


@pytest.mark.parametrize("name", ["areas", "dump"])
def test_areas_and_dump_stay_cores(booted_world, name):
    from rom24 import interp

    assert [layer.source for layer in interp.COMMANDS.layers(name)] == ["core/commands/do_%s.py" % name]
