"""Permanent ghosts (hooks/ghosts.py, hooks/aging.py)."""
import os

import pytest
from helpers import _room, corpse_in_room, run, spawn_item, spawn_mob

from rom24 import api, const, fight, handler_pc, hooks, instance, merc, settings
from rom24.flags import ActFlag, AffectFlag

CITYGUARD, SWORD, BAG, ZOMBIE = 3060, 3022, 3032, 2901
HOUR = 3600


def refuses(ch, victim):
    """Why a ghost's rules keep ``ch`` from attacking ``victim``; "": they do not."""
    return api.pack_module("kbk/hooks/ghosts.py").attack_refusal(ch, victim) or ""


def kbk(thing):
    return thing.packs["kbk"]


def tick():
    hooks.pulse("tick")


# --- becoming one --------------------------------------------------------------------


def test_the_last_constitution_makes_a_ghost(players, said, monkeypatch):
    ch, heir = players("Ghostone"), players("Ghostheir")
    ch.perm_stat[merc.STAT_CON], kbk(ch).death_count = 3, 2
    ch.played, ch.gold = 100 * HOUR, 7
    sword, room = spawn_item(SWORD, ch), ch.in_room
    heir.master = ch.instance_id
    guard = spawn_mob(CITYGUARD, room)
    guard.act |= ActFlag.NOALIGN
    fight.damage(guard, ch, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert kbk(ch).ghost == "" and "banshee" in said(ch)  # the third death
    for af in ch.affected[:]:
        ch.affect_remove(af)
    ch.in_room.get(ch)
    room.put(ch)
    corpse = corpse_in_room(room)
    corpse.get(sword)
    corpse.extract()
    ch.put(sword)
    ch.gold = 7
    kbk(ch).ghost_timer = 0  # the short ghost of the last death is over
    fight.damage(guard, ch, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    text = said(ch)
    assert kbk(ch).ghost == "CON-DIE" and ch.perm_stat[merc.STAT_CON] == 2
    assert "Your vitality has faded." in text and "You have died and become a permanent ghost." in text
    assert ch.instance_id in instance.characters and ch.in_room is not room
    assert ch.inventory == [] and (ch.gold, heir.master) == (0, None)
    # The living may loot the body, and the ghost may not.
    corpse = corpse_in_room(room)
    assert sword.in_item is corpse and not kbk(sword).ghostly
    ch.in_room.get(ch)
    room.put(ch)
    run(ch, "get sword corpse")
    assert "That belongs to the living." in said(ch) and sword.in_item is corpse
    run(ch, "sacrifice corpse")
    run(heir, "get sword corpse")
    assert sword.in_living is heir
    corpse.extract()
    guard.extract(True)


def test_years_make_a_ghost(players, said):
    ch, other = players("Ghostold"), players("Ghostyoung")
    for one in (ch, other):
        hooks.logged_in(one)
        assert 2 <= kbk(one).age_mod <= 12  # a human: 2d6
    kbk(ch).age_mod = 8
    ch.perm_stat[merc.STAT_CON] = 18
    assert hooks.age_of(ch) == 18
    ch.played = (80 - 18) * 7 * HOUR - 1  # it dies at 70 + 18 - 8
    assert hooks.age_of(ch) == 79
    said(ch)
    hooks.logged_in(ch)
    assert "Your years are running out." in said(ch)
    run(ch, "score")
    assert "79 years old" in said(ch)
    tick()
    assert kbk(ch).ghost == ""
    ch.played += 1
    tick()
    text = said(ch)
    assert kbk(ch).ghost == "OLD-AGE" and "Your years are over." in text and "permanent ghost" in text
    assert kbk(other).ghost == "" and kbk(ch).ghost_since == ch.played
    corpse_in_room(_room(merc.ROOM_VNUM_SCHOOL)).extract()
    tick()
    assert "Your years" not in said(ch)  # once


@pytest.mark.parametrize(
    "race, hours, age, con, dies",
    [("human", 70, 28, 18, 88), ("elf", 100, 150, 18, 680), ("dwarf", 10, 48, 18, 450), ("lich", 70, 28, 25, 1625), ("centaur", 70, 28, 18, 114)],
)
def test_kbks_years(players, race, hours, age, con, dies):
    """update.c get_age_new, get_death_age_new."""
    import sys

    ch = players("Ghostyears", race=race)
    ch.played, ch.perm_stat[merc.STAT_CON] = hours * HOUR, con
    aging = next(module for name, module in sys.modules.items() if getattr(module, "__file__", "") and module.__file__.endswith("kbk/hooks/aging.py"))
    assert (ch.get_age(), aging.last_year(ch)) == (age, dies)


def test_an_immortal_does_not_age_or_fade(players):
    ch = players("Ghostimm", level=merc.MAX_LEVEL)
    ch.trust = ch.level
    kbk(ch).age_mod, ch.played = 5, 5000 * HOUR
    ch.perm_stat[merc.STAT_CON] = 1
    tick()
    hooks.character_died(ch, ch)
    assert kbk(ch).ghost == ""


# --- what it may not do ----------------------------------------------------------------


AFFAIRS = "You have no part in the affairs of the living.\n"
PASSES = "Your hand passes through the ghost.\n"


@pytest.mark.parametrize(
    "command", ["murder %s", "follow %s", "give sword %s", "give 5 gold %s", "cast armor %s", "cast 'magic missile' %s", "backstab %s", "steal sword %s"]
)
@pytest.mark.parametrize("ghost_first", [True, False])
def test_the_living_and_the_ghosts_are_apart(players, said, command, ghost_first):
    ch, other = players("Ghosta", ghost=ghost_first), players("Ghostb", ghost=not ghost_first)
    ch.clan = other.clan = next(clan for clan in __import__("rom24").tables.clan_table.values() if clan.name and not clan.independent)
    # KBK's cast is a caster's (magic.c do_cast 452): a channeler's armor and magic missile.
    ch.guild = other.guild = const.guild_table["channeler" if "cast" in command else "thief"]
    ch.learned = dict.fromkeys(const.skill_table, 100)
    sword, ch.gold = spawn_item(SWORD, ch), 5  # KBK's give has only gold (act_obj.c do_give)
    theirs = spawn_item(SWORD, other)
    if "backstab" in command:  # KBK's backstab asks for a dagger in hand first
        dagger = spawn_item(3020, ch)
        ch.equip(dagger, True, False, False)
    other.hit = 500
    said(ch)
    run(ch, command % "ghostb")
    assert (AFFAIRS if ghost_first else PASSES) in said(ch)
    assert other.hit == 500 and ch.fighting is None and ch.master is None and ch.gold == 5
    assert sword.in_living is ch and theirs.in_living is other


def test_a_pet_is_its_masters(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    zombie = spawn_mob(ZOMBIE, ghost.in_room)
    zombie.master, zombie.affected_by = ghost.instance_id, zombie.affected_by | AffectFlag.CHARM
    assert refuses(zombie, living) and refuses(living, zombie)
    assert refuses(ghost, zombie) == ""
    zombie.master = living.instance_id
    assert refuses(ghost, zombie) and refuses(living, zombie) == ""
    zombie.master = None
    assert refuses(ghost, zombie) == "" and refuses(zombie, ghost) == ""
    zombie.extract(True)


def test_room_spells_reach_only_ones_own_kind(players, said):
    ghost, living, friend = players("Ghosta", ghost=True), players("Ghostb"), players("Ghostc", ghost=True)
    living.hit = friend.hit = ghost.hit = 500
    # KBK's mass healing heals one's group (magic.c 4300), and a group is of one kind.
    run(friend, "follow ghosta")
    run(ghost, "group ghostc")
    run(living, "follow ghosta")
    run(ghost, "group ghostb")
    assert friend.is_same_group(ghost) and not living.is_same_group(ghost)
    const.skill_table["mass healing"].spell_fun("mass healing", 50, ghost, None, merc.TARGET_NONE)
    assert living.hit == 500 and friend.hit > 500 and ghost.hit > 500
    ghost.hit = 500
    const.skill_table["mass healing"].spell_fun("mass healing", 50, living, None, merc.TARGET_NONE)
    assert living.hit > 500 and ghost.hit == 500


def test_ghosts_do_not_fight_each_other_and_may_group(players, said):
    one, two = players("Ghosta", ghost=True), players("Ghostb", ghost=True)
    run(one, "murder ghostb")  # KBK's kill: "You must MURDER a player."
    assert "nothing left to fight for" in said(one) and one.fighting is None
    run(two, "follow ghosta")
    run(one, "group ghostb")
    assert two.is_same_group(one)


def test_a_fight_of_the_living(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    guard = spawn_mob(CITYGUARD, ghost.in_room)
    guard.hit = guard.max_hit = 30000
    assert refuses(ghost, guard) == ""
    fight.set_fighting(living, guard)
    run(ghost, "kill cityguard")
    assert "That is a fight of the living." in said(ghost) and ghost.fighting is None
    assert hooks.refusal(ghost, "cast", guard)
    fight.stop_fighting(living, True)
    # One that the ghost began is the living's as soon as they join.
    fight.set_fighting(ghost, guard)
    fight.set_fighting(guard, ghost)
    hooks.pulse("violence")
    assert guard.fighting is ghost and kbk(guard).ghosts
    fight.set_fighting(living, guard)
    assert refuses(ghost, guard) == ""
    hooks.pulse("violence")
    assert ghost.fighting is None and guard.fighting is living and not kbk(guard).ghosts
    assert "slips out of your hands" in said(ghost)
    assert refuses(ghost, guard)
    fight.stop_fighting(guard, True)
    fight.stop_fighting(living, True)
    guard.extract(True)


def test_a_thief_finds_nothing_on_a_ghost(players):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    guard = spawn_mob(CITYGUARD, ghost.in_room)
    assert hooks.refusal(guard, "steal", ghost) and hooks.refusal(guard, "steal", living) == ""
    guard.extract(True)


def test_a_new_ghosts_pet_goes(players):
    ch = players("Ghosta")
    kbk(ch).newbie = False  # KBK is_safe: a newbie is safe from its own harm
    pet = spawn_mob(ZOMBIE, ch.in_room)
    pet.master, pet.leader, ch.pet = ch.instance_id, ch.instance_id, pet.instance_id
    pet.affected_by |= AffectFlag.CHARM
    ch.perm_stat[merc.STAT_CON], kbk(ch).death_count = 3, 3
    room = ch.in_room
    fight.damage(ch, ch, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert kbk(ch).ghost and pet.instance_id not in instance.characters and ch.pet is None
    corpse_in_room(room).extract()


def test_an_idle_one_does_not_die_of_age_in_limbo(players):
    ch = players("Ghosta")
    kbk(ch).age_mod, ch.played, ch.was_in_room = 5, 900 * HOUR, _room(merc.ROOM_VNUM_TEMPLE)
    tick()
    assert kbk(ch).ghost == ""
    ch.was_in_room = None
    tick()
    assert kbk(ch).ghost == "OLD-AGE"
    corpse_in_room(_room(merc.ROOM_VNUM_SCHOOL)).extract()


def test_delete_is_no_way_round_the_light(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    for _ in range(2):
        run(ghost, "delete")
        assert said(ghost) == "You are dead already. Type 'go to the light'.\n"
    run(living, "delete")
    assert "Type delete again" in said(living)


def test_cabals(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    guard, relic, room = spawn_mob(CITYGUARD, ghost.in_room), spawn_item(SWORD, ghost.in_room), _room(merc.ROOM_VNUM_TEMPLE)
    kbk(guard).cabal, kbk(relic).cabal, kbk(room).cabal = "knight", 2, "knight"
    try:
        for command in ("kill cityguard", "get sword"):
            run(ghost, command)
            assert said(ghost) == "The dead have no part in cabals.\n"
        assert not ghost.can_see_room(room) and living.can_see_room(room)
        run(living, "get sword")
        assert relic.in_living is living
    finally:
        kbk(room).cabal = ""
        guard.extract(True)


def test_coins_stay_with_the_ghost(players, said):
    ghost = players("Ghosta", ghost=True)
    ghost.gold, guard = 50, spawn_mob(CITYGUARD, ghost.in_room)
    run(ghost, "drop 5 gold")
    run(ghost, "give 5 gold cityguard")
    assert ghost.gold == 50 and "stick to your fingers" in said(ghost)
    guard.act |= ActFlag.CHANGER
    run(ghost, "give 5 gold cityguard")
    assert ghost.gold == 45  # a changer takes it; KBK's give changes no money (act_obj.c do_give)
    guard.extract(True)


def test_it_shows(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    run(living, "look")
    assert "(Ghost) Ghosta" in said(living)
    run(ghost, "say Boo")
    assert "Ghosta says 'Boo'" in said(living)


# --- its death ---------------------------------------------------------------------------


def test_a_ghost_dies_and_loses_all_it_has(players, said):
    ghost, other = players("Ghosta", ghost=True), players("Ghostb")
    sword, bag, inner = spawn_item(SWORD, ghost), spawn_item(BAG, ghost), spawn_item(SWORD, ghost)
    ghost.get(inner)
    bag.put(inner)
    ghost.gold, ghost.exp, con, room = 90, 900000, ghost.perm_stat[merc.STAT_CON], ghost.in_room
    guard = spawn_mob(CITYGUARD, room)
    for _ in range(5):
        ghost.hit = 10
        fight.damage(guard, ghost, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
        assert ghost.in_room.vnum == merc.ROOM_VNUM_TEMPLE and ghost.position == merc.POS_STANDING
        assert ghost.hit == 1 and ghost.fighting is None and guard.fighting is None
    assert ghost.inventory == [] and ghost.gold == 0 and ghost.exp == 900000 and ghost.perm_stat[merc.STAT_CON] == con
    assert not {sword.instance_id, bag.instance_id, inner.instance_id} & set(instance.items)
    assert corpse_in_room(room) is None and "fades like mist" in said(other)
    guard.extract(True)


# --- the light ------------------------------------------------------------------------------


def _saved(ch):
    ch.save(force=True)
    return handler_pc.pfile_dir(ch.name)


def test_go_to_the_light(players, said):
    ghost, living = players("Ghosta", ghost=True), players("Ghostb")
    ghost.played, kbk(ghost).ghost_since = 400 * HOUR, 300 * HOUR
    run(living, "go to the light now")
    assert said(living) == "You see no light.\n"
    run(living, "go zzz")
    assert "You see no light" not in said(living)  # enter
    run(ghost, "go to the light")
    assert "It will take you in 900 hours" in said(ghost) and ghost.instance_id in instance.characters
    spawn_item(SWORD, ghost)
    folder = _saved(ghost)
    run(ghost, "go to the light now")
    assert ghost.instance_id not in instance.characters and not os.path.exists(folder)
    assert os.path.isfile(os.path.join(settings.PLAYER_DIR, "dead", "Ghosta", "player.json"))
    assert hooks.name_denied("ghosta") and not hooks.name_denied("Ghostb")
    with open(os.path.join(settings.SYSTEM_DIR, "permanent_deaths.txt")) as fp:
        line = fp.read()
    assert line.startswith("CON-DIE||[50 Human War]||Ghosta") and "||400||" in line


def test_a_short_life_leaves_its_name_free(players):
    ghost = players("Ghosta", ghost=True)
    ghost.played = 4 * HOUR
    folder = _saved(ghost)
    run(ghost, "go to the light now")
    assert not os.path.exists(folder) and not hooks.name_denied("Ghosta")
    assert not os.path.exists(os.path.join(settings.SYSTEM_DIR, "permanent_deaths.txt"))


@pytest.mark.parametrize("position", [merc.POS_SLEEPING, merc.POS_FIGHTING, merc.POS_STANDING])
def test_the_light_comes_after_1000_hours(players, said, position):
    ghost = players("Ghosta", ghost=True)
    ghost.desc = None if position == merc.POS_SLEEPING else ghost.desc  # it lost its link
    kbk(ghost).ghost_since = 50 * HOUR
    heard = []
    for hours in (800, 900, 901, 989, 990, 998, 999):
        ghost.played = (50 + hours) * HOUR
        tick()
        tick()
        heard.append(said(ghost).count("The light grows brighter"))
    assert heard == [0, 1, 0, 0, 1, 0, 1]
    folder = _saved(ghost)
    guard = spawn_mob(CITYGUARD, ghost.in_room)
    if position == merc.POS_FIGHTING:
        fight.set_fighting(ghost, guard)
        fight.set_fighting(guard, ghost)
    ghost.position = position
    ghost.played = 1050 * HOUR
    tick()
    assert ghost.instance_id not in instance.characters and not os.path.exists(folder) and guard.fighting is None
    guard.extract(True)


def test_the_hours_are_told_and_saved(players, said):
    ghost = players("Ghosta", ghost=True)
    ghost.played, kbk(ghost).ghost_since, kbk(ghost).ghost_warned = 950 * HOUR, 0, 100
    hooks.logged_in(ghost)
    assert "The light will take you in 50 hours." in said(ghost)
    folder = _saved(ghost)
    from rom24 import player_files

    held = player_files.read(os.path.join(folder, "player.json"), player_files.PlayerFile)
    assert {"ghost": "CON-DIE", "ghost_warned": 100}.items() <= held.packs["kbk"].items()


# --- an immortal's word ----------------------------------------------------------------------


def test_the_ghost_command(players, said):
    imm, ch = players("Ghostimm", level=merc.MAX_LEVEL), players("Ghosta")
    imm.trust = imm.level
    ch.perm_stat[merc.STAT_CON] = 2
    sword = spawn_item(SWORD, ch)
    run(imm, "ghost ghosta")
    assert said(imm) == "Syntax: ghost <name> <yes|no>\n"
    run(imm, "ghost ghosta yes")
    assert kbk(ch).ghost == "BY-WORD" and kbk(sword).ghostly
    run(imm, "ghost ghosta yes")
    assert "They are one already." in said(imm)
    run(imm, "ghost ghosta no")
    assert kbk(ch).ghost == "" and ch.inventory == [] and ch.perm_stat[merc.STAT_CON] == 3
    run(ch, "ghost ghosta yes")
    assert kbk(ch).ghost == ""
    # In a fight with a player, and in a group.
    foe = players("Ghostfoe")
    fight.set_fighting(ch, foe)
    fight.set_fighting(foe, ch)
    run(imm, "ghost ghosta yes")
    assert ch.fighting is None and foe.fighting is None
    friend = players("Ghostfriend", ghost=True)
    ch.master = ch.leader = friend.instance_id
    run(imm, "ghost ghosta no")
    assert ch.master is None and not ch.is_same_group(friend)
    higher = players("Ghosthigh", level=merc.MAX_LEVEL)
    higher.trust = imm.trust
    run(imm, "ghost ghosthigh yes")
    assert kbk(higher).ghost == "" and "You failed." in said(imm)




# --- KBK's short ghost (char_data ghost) where KBK reads it --------------------------------


def test_a_short_ghost_counts_as_kbks_ghost(players, said):
    """KBK reads ch->ghost > 0 in can_pk (handler.c 1094), in its progs and
    spells (progs_helpers and spells_magicB_helpers is_ghost) and shows
    "(Ghost)" (act_info.c 362). The pack's permanent ghost counts too."""
    from rom24 import api

    ch, other = players("Shortone"), players("Shorttwo")
    for one in (ch, other):
        kbk(one).newbie = False
    look = api.pack_module("kbk/commands/cmds_info_look.py")
    who = api.pack_module("kbk/commands/cmds_info_who.py")
    magic_b = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    progs = api.pack_module("kbk/lib/progs_helpers.py")
    assert look.can_pk(ch, other) and who.can_pk(ch, other) and magic_b.can_pk(ch, other)
    kbk(other).ghost_timer = 5
    assert not look.can_pk(ch, other) and not who.can_pk(ch, other) and not magic_b.can_pk(ch, other)
    assert not api.pack_module("kbk/commands/cmds_world_move2.py").can_pk(ch, other)
    assert progs.is_ghost(other) and magic_b.is_ghost(other) and not progs.is_ghost(ch)
    assert "(Ghost) " in hooks.marks(other)
    said(ch)
    ch.do_look("auto")
    assert "(Ghost) " in said(ch)


def test_the_outer_guardian_ends_a_short_ghost(players, monkeypatch):
    """KBK mprog.c 210-215: "Ghosts aren't allowed in here!", 3/4 of its
    health, and ch->ghost = 0."""
    from rom24 import api

    ch = players("Shortraid")
    kbk(ch).ghost_timer = 6
    mob = spawn_mob(CITYGUARD, ch.in_room)
    said_lines = []
    progs = api.pack_module("kbk/lib/progs_helpers.py")
    monkeypatch.setattr(progs, "command", lambda who, name, arg: said_lines.append((name, arg)))
    from types import SimpleNamespace

    api.pack_module("kbk/progs/progs2_shared.py").attack_prog_outer_guardian(SimpleNamespace(mob=mob, actor=ch))
    assert ("say", "Ghosts aren't allowed in here!") in said_lines
    assert kbk(ch).ghost_timer == 0 and ch.hit == int(ch.max_hit * 0.75)
    mob.extract(True)
