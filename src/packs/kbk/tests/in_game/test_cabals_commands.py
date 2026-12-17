"""KBK morecabal.c's commands (commands/cabals_morecabal*.py)."""

import pytest
from helpers import pin_range, run, spawn_item, spawn_mob

from rom24 import api, fight, handler_game, instance, merc
from rom24.flags import AffectFlag, PlrFlag

CITYGUARD, SWORD = 3060, 3022


def kstate():
    return api.pack_module("kbk/lib/state.py")


def cabals():
    return api.pack_module("kbk/lib/cabals_helpers.py")


def kbk(ch):
    return ch.packs["kbk"]


def gone(*mobs):
    for mob in mobs:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def mods(ch, sn):
    return sorted((paf.location, paf.modifier) for paf in ch.affected if paf.type == sn)


def low(monkeypatch):
    """Each draw gives its lowest: number_percent is 1."""
    pin_range(monkeypatch, lambda a, b: a)


def high(monkeypatch):
    pin_range(monkeypatch, lambda a, b: b)


@pytest.fixture
def no_save(monkeypatch):
    monkeypatch.setattr(
        api.pack_module("kbk/lib/extra_helpers.py"), "myell", lambda ch, text: ch.send("YELL %s\n" % text)
    )


@pytest.fixture
def mobs():
    made = []

    def make(vnum, room):
        mob = spawn_mob(vnum, room)
        made.append(mob)
        return mob

    yield make
    gone(*made)


# --- the Enforcers ---------------------------------------------------------------------


def test_wanted_flags_and_clears_a_criminal(players, said):
    ch, crook = players("Cmwant", level=30), players("Cmcrook", level=30)
    kbk(ch).cabal = "enforcer"
    crime = kstate().flag(PlrFlag, "criminal")
    assert "is now a criminal" in run(ch, "wanted cmcrook yes")
    assert crook.act & crime and kbk(crook).wanteds == 1
    assert "You are now WANTED!!" in said(crook)
    assert "That person is already a criminal." in run(ch, "wanted cmcrook yes")
    assert "is no longer a criminal" in run(ch, "wanted cmcrook no")
    assert not crook.act & crime and kbk(crook).wanteds == 0


def test_wanted_is_for_enforcers(players):
    ch = players("Cmwanno", level=30)
    assert run(ch, "wanted someone yes") == "Huh?\n"


def test_a_ghost_has_no_part_in_cabals(players):
    ch = players("Cmghost", ghost=True, level=30)
    kbk(ch).cabal = "enforcer"
    assert run(ch, "wanted someone yes") == "The dead have no part in cabals.\n"


def test_shackles_bind_a_criminal(players, monkeypatch):
    ch, crook = players("Cmshack", level=30), players("Cmbound", level=30)
    ch.learned["shackles"] = 100
    crook.act |= kstate().flag(PlrFlag, "criminal")
    seen = []
    monkeypatch.setattr(api.pack_module("kbk/lib/fight.py"), "damage", lambda *a: seen.append(a[2:5]))
    high(monkeypatch)
    out = run(ch, "shackles cmbound")
    assert "You clasp barbed shackles onto Cmbound wrists." in out
    assert mods(crook, "bloody shackles") == sorted(
        [(merc.APPLY_DEX, -10), (merc.APPLY_DAMROLL, -5), (merc.APPLY_HITROLL, -5), (29, -2)]
    )
    assert seen == [(30, "bloody shackles", merc.DAM_NONE)]
    assert "They are already bound with shackles." in run(ch, "shackles cmbound")


def test_shackles_only_a_criminal(players):
    ch = players("Cmshak2", level=30)
    players("Cmfree", level=30)
    ch.learned["shackles"] = 100
    assert run(ch, "shackles cmfree") == "You can't do that.\n"


def test_hacksaw_saws_off_shackles(players, monkeypatch):
    ch, bound = players("Cmsaw", level=40), players("Cmsawed", level=40)
    ch.learned["hacksaw"] = 100
    bound.affect_add(handler_game.AFFECT_DATA(type="bloody shackles", duration=5))
    bound.affect_add(handler_game.AFFECT_DATA(type="shackles", duration=5))
    low(monkeypatch)
    assert "You release Cmsawed's legs by sawing off the shackles." in run(ch, "hacksaw cmsawed")
    # As in KBK: "shackles" goes, the "bloody shackles" it tested for stays.
    assert not bound.is_affected("shackles") and bound.is_affected("bloody shackles")
    assert ch.wait == 2 * merc.PULSE_VIOLENCE


# --- the Outlaws ------------------------------------------------------------------------


def test_disperse_sends_the_players_away(players, monkeypatch):
    ch, other = players("Cmdisp", level=30), players("Cmdispo", level=30)
    ch.learned["disperse"] = 100
    target = next(
        room
        for room in instance.rooms.values()
        if room is not ch.in_room and not room.room_flags & api.RoomFlag.NO_RECALL
    )
    monkeypatch.setattr(api.pack_module("kbk/lib/sys_world.py"), "random_room", lambda vch: target)
    low(monkeypatch)
    out = run(ch, "disperse")
    assert "The world spins around you" in out
    assert ch.in_room is target and other.in_room is target
    assert ch.is_affected("disperse") and ch.mana == 1000 - 60
    assert "This power was used too recently." in run(ch, "disperse")


# --- the Sylvan ------------------------------------------------------------------------


def test_chameleon_blends_in_the_wilds(players, monkeypatch):
    ch = players("Cmcham", level=30)
    ch.learned["chameleon"] = 100
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FOREST)
    assert run(ch, "chameleon") == "You change color to blend with your surroundings.\n"
    assert ch.affected_by & (1 << 30)
    assert run(ch, "chameleon") == "You are already camouflaged.\n"
    ch.affected_by &= ~AffectFlag(1 << 30)


def test_chameleon_not_in_town(players, monkeypatch):
    ch = players("Cmcham2", level=30)
    ch.learned["chameleon"] = 100
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_CITY)
    assert "colors of civilization" in run(ch, "chameleon")


def test_insectswarm_swarms_a_foe(players, mobs, monkeypatch, no_save):
    ch = players("Cmswarm", level=30)
    ch.learned["insectswarm"] = 100
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FOREST)
    mob = mobs(CITYGUARD, ch.in_room)
    low(monkeypatch)
    run(ch, "insectswarm guard")
    assert mods(mob, "insectswarm") == [(merc.APPLY_DEX, -3)]
    assert ch.mana == 1000 - 50
    paf = next(paf for paf in mob.affected if paf.type == "insectswarm")
    assert paf.duration == 5 and kstate().affect(paf).owner_name == "Cmswarm"


# --- the Knights ------------------------------------------------------------------------


def test_dragonsword_forges_a_named_weapon(players, monkeypatch):
    ch = players("Cmdsword", level=55)
    ch.learned["dragonsword"] = 100
    pin_range(monkeypatch, lambda a, b: 2 if (a, b) == (0, 6) else a)
    assert "You forge a golden weapon!" in run(ch, "dragonsword")
    sword = next(instance.items[i] for i in ch.inventory if instance.items[i].vnum == 4503)
    assert sword.short_descr == "a heavy claymore of pure gold named 'Divine Wrath'"
    assert ch.is_affected("dragonsword")
    sword.extract()


def test_dragonplate_forges_a_plate(players):
    ch = players("Cmdplate", level=51)
    ch.learned["dragonplate"] = 100
    assert "You forge a golden dragonplate!" in run(ch, "dragonplate")
    plate = next(instance.items[i] for i in ch.inventory if instance.items[i].vnum == 4506)
    assert "You're not up to forging another dragonplate yet." in run(ch, "dragonplate")
    plate.extract()


def test_dragonarmor_forges_a_helm(players):
    ch = players("Cmdarmor", level=50)
    ch.learned["dragonarmor"] = 100
    assert run(ch, "dragonarmor").startswith("Syntax: dragonarmor <type>")
    assert "You forge a gleaming dragonscale helm from gleaming dragonscales!" in run(ch, "dragonarmor helm")
    helm = next(instance.items[i] for i in ch.inventory if instance.items[i].vnum == 4507)
    assert helm.description == "A gleaming dragonscale helm lies here."
    assert helm.wear_flags == api.WearFlag.HEAD and helm.weight == 15 and helm.timer == 24
    assert helm.value[:4] == [5, 5, 5, 5]
    assert [(paf.location, paf.modifier) for paf in helm.affected] == [
        (merc.APPLY_AC, -6),
        (merc.APPLY_DAMROLL, 5),
        (merc.APPLY_HITROLL, 5),
    ]
    helm.extract()


def test_dragonarmor_unknown_kind(players):
    ch = players("Cmdarm2", level=50)
    ch.learned["dragonarmor"] = 100
    assert "You can't make dragonarmor like that!" in run(ch, "dragonarmor tail")
    assert not ch.is_affected("dragonarmor")


def test_honorable_combat_takes_both_to_the_arena(players, monkeypatch, no_save):
    ch, victim = players("Cmhonor", level=51), players("Cmhonv", level=51)
    ch.learned["honorable combat"] = 100
    monkeypatch.setattr(api.pack_module("kbk/lib/fight.py"), "multi_hit", lambda *a: None)
    low(monkeypatch)
    start = ch.in_room.vnum
    out = run(ch, "honorable cmhonv")
    assert "You call upon the Light to take Cmhonv away to duel to the death!" in out
    assert ch.in_room.vnum == 4510 and victim.in_room.vnum == 4510
    assert kbk(ch).old_room == start and kbk(victim).old_room == start
    assert ch.is_affected("honorable combat") and ch.mana == 800
    assert "YELL Help! Cmhonor is calling me away to duel him!" in "".join(victim.captured)


# --- the Empire -------------------------------------------------------------------------


def test_empire_ranks(players):
    imm, ch, victim = players("Cmimm", level=60), players("Cmlead", level=30), players("Cmsubj", level=30)
    assert run(imm, "empire cmlead leader") == "You can't make them a leader.\n"
    assert run(imm, "empire cmimm immortal") == "Ok.\n"
    assert run(imm, "empire cmlead leader") == "Ok.\n"
    assert kbk(ch).empire == 4
    assert run(ch, "bloodoath cmsubj") == "Ok.\n"
    assert kbk(victim).empire == 1
    assert "Speak the words" in "".join(victim.captured)
    api.pack_module("kbk/commands/cabals_morecabal_empire.py").check_bloodoath(
        victim, "My heart, my soul, my life for the Empire"
    )
    assert kbk(victim).empire == 2 and victim.alignment == -1000 and kbk(victim).ethos == 1000
    assert run(ch, "citizen cmsubj") == "Ok.\n"
    assert kbk(victim).empire == 3 and cabals().of(victim) == "empire"
    assert victim.learned["nightfist"] == 75 and kbk(victim).extitle == ", Citizen of the Empire"
    assert "Inducted into Empire by Cmlead." in kbk(victim).history
    assert run(ch, "anathema cmsubj") == "Ok.\n"
    assert kbk(victim).empire == -1 and cabals().of(victim) == ""
    assert kbk(victim).extitle == ", Anathema to the Empire"
    assert run(ch, "empire cmsubj emperor") == "You can't make them the Emperor.\n"


def test_empire_is_for_its_leaders(players):
    ch = players("Cmnoemp", level=30)
    assert run(ch, "empire x citizen") == "Huh?\n"
    assert run(ch, "citizen") == "Syntax: citizen <character>\n"


def test_nightfist_fills_one_with_might(players, monkeypatch):
    ch = players("Cmnight", level=30)
    ch.learned["nightfist"] = 100
    low(monkeypatch)
    assert "Your pulse races as you are filled with unholy might!" in run(ch, "nightfist")
    assert mods(ch, "nightfist") == sorted([(merc.APPLY_HITROLL, 10), (merc.APPLY_DAMROLL, 10), (merc.APPLY_SAVES, -5)])
    assert ch.mana == 1000 - 80


def test_pay_the_centurions(players, mobs):
    ch = players("Cmpay", level=30)
    assert run(ch, "pay") == "You don't need to pay to pass through here.\n"
    mobs(8102, ch.in_room)
    ch.gold = 1000
    assert run(ch, "pay") == "You must pay 600 gold coins to pass.\n"
    assert run(ch, "pay 100") == "You must pay 600 gold coins to pass.\n"
    assert "An Imperial Centurion motions that you can leave." in run(ch, "pay 600")
    assert ch.gold == 400 and kbk(ch).empire_pay == 600


def test_centurions_block_the_road(players, monkeypatch):
    ch = players("Cmcent", level=30)
    ch.learned["centurions"] = 100
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_CITY)
    monkeypatch.setattr(ch.in_room, "room_flags", ch.in_room.room_flags & ~api.RoomFlag.LAW)
    low(monkeypatch)
    out = run(ch, "centurions")
    assert out.count("An Imperial Centurion now follows you.") == 2
    mine = [m for m in instance.characters.values() if m.is_npc() and m.leader == ch.instance_id]
    assert len(mine) == 2 and all(m.level == 33 and m.affected_by & AffectFlag.CHARM for m in mine)
    assert ch.mana == 900 and ch.is_affected("centurions")
    out = run(ch, "centurions release")
    assert out.count("has been relieved of his duty.") == 2 and "You can call centurions again." in out


def test_devour_eats_a_corpse(players, monkeypatch):
    ch = players("Cmdevour", level=40)
    ch.learned["devour"] = 100
    ch.hit = 100
    corpse = spawn_item(SWORD, ch.in_room)
    corpse.item_type = merc.ITEM_CORPSE_NPC
    corpse.name, corpse.short_descr, corpse.level = "corpse rat", "the corpse of a rat", 5
    low(monkeypatch)
    assert "You thrash in a flurry of blood as you devour the corpse of a rat." in run(ch, "devour corpse")
    assert ch.hit == 100 + 40 + 10
    assert corpse.description == "The bloodless, mutilated corpse of a rat is here."
    assert run(ch, "devour corpse") == "You cannot devour that corpse.\n"
    corpse.extract()


def test_shove_turns_the_foes(players, mobs, monkeypatch, no_save):
    ch, victim = players("Cmshove", level=40), players("Cmshoved", level=40)
    ch.learned["shove"] = 100
    mob = mobs(CITYGUARD, ch.in_room)
    monkeypatch.setattr(fight, "is_safe", lambda *a: False)
    fight.set_fighting(ch, mob)
    fight.set_fighting(mob, ch)
    low(monkeypatch)
    assert "You shove Cmshoved in front of you to take your blows!" in run(ch, "shove cmshoved")
    assert mob.fighting is victim and ch.fighting is None
    victim.fighting = None


def test_imperial_training_focus(players):
    ch = players("Cmimper", level=50)
    ch.learned["imperial training"] = 100
    assert "focused on nothing" in run(ch, "imperial")
    assert run(ch, "imperial offense") == "You now focus your training on offense.\n"
    assert "focused on offense" in run(ch, "imperial")
    assert run(ch, "imperial defense") == "You are already focused in your training.\n"
    assert run(ch, "imperial none") == "You no longer focus on offense or defense.\n"
    assert not ch.is_affected("imperial training")
