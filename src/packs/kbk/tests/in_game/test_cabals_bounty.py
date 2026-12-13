"""KBK bounty.c and queststore.c (commands/cabals_bounty.py,
commands/cabals_queststore.py, spells/cabals_bounty_spells.py,
hooks/cabals_bounty.py)."""

import os

import pytest
from helpers import pin_range, run, spawn_mob

from rom24 import api, const, handler_magic, instance, merc, settings
from rom24.flags import AffectFlag, ImmFlag

CITYGUARD = 3060
ALTAR = 3054


def kbk(ch):
    return ch.packs["kbk"]


def cast_on(name, ch, target=None, argument="", kind=merc.TARGET_CHAR):
    handler_magic.target_name = argument
    const.skill_table[name].spell_fun(name, ch.level, ch, target, kind if target is not None else merc.TARGET_NONE)


@pytest.fixture(autouse=True)
def clean_book():
    bounty = api.pack_module("kbk/hooks/cabals_bounty.py")
    bounty.write_book([])
    yield
    bounty.write_book([])


@pytest.fixture
def made():
    mobs = []
    yield mobs
    for mob in mobs:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def at_altar(ch):
    ch.in_room.get(ch)
    instance.rooms[instance.instances_by_room[ALTAR][0]].put(ch)


def test_all_are_kbks(booted_world):
    for name in ("web", "informant", "hunters strength", "hire mercenary", "hunters vision"):
        assert const.SPELLS.source(name).startswith("kbk/spells/cabals_bounty_spells"), name


# --- bounty and topbounties ------------------------------------------------------------


def test_bounty_placed_and_listed(players, said):
    ch = players("Bbplacer")
    victim = players("Bbvictim")
    ch.gold = 5000
    run(ch, "bounty bbvictim 2000")
    assert "You have placed a bounty of 2000 gold on Bbvictim's head." in said(ch)
    assert ch.gold == 3000 and kbk(victim).bounty == 2000
    run(ch, "bounty bbvictim 1000")
    said(ch)
    run(ch, "topbounties")
    out = said(ch)
    assert "The Top Ten Most Wanted:" in out and " 1) Bbvictim        3000 gold" in out
    with open(os.path.join(settings.SYSTEM_DIR, "bounties.txt")) as fp:
        assert "Bbplacer places a bounty of 1000 gold on the life of Bbvictim." in fp.read()


def test_bounty_refusals(players, said):
    ch = players("Bbcheap")
    victim = players("Bbother")
    ch.gold = 500
    run(ch, "bounty bbother 999")
    assert "You must place a bounty of at least 1000 gold coins." in said(ch)
    run(ch, "bounty bbother 1000")
    assert "You don't have enough money." in said(ch)
    kbk(ch).cabal = "bounty"
    run(ch, "bounty bbother 1000")
    assert "You can't do that." in said(ch)
    kbk(ch).cabal = ""
    kbk(victim).die_for_good("CON-DIE", 0)
    ch.gold = 5000
    run(ch, "bounty bbother 1000")
    assert "The dead have no part in cabals." in said(ch) and ch.gold == 5000


def test_topbounties_empty(players, said):
    ch = players("Bbempty")
    run(ch, "topbounties")
    assert "No bounties have been recorded." in said(ch)


def test_bounty_claimed_at_a_kill(players, said):
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    hunter = players("Bbhunter")
    prey = players("Bbprey")
    kbk(hunter).cabal = "bounty"
    kbk(prey).bounty = 12000
    hunter.gold = 0
    kbk_fight.raw_kill(hunter, prey)
    out = said(hunter)
    assert "You claim the bounty on Bbprey's life, receiving 12000 gold!" in out
    assert "Wow, what a kill you bagged!" in out
    assert "You receive 3 bounty credits for your kill!" in out  # 12000 / 5000 = 2, to 3
    assert hunter.gold == 12000 and kbk(prey).bounty == 0 and kbk(hunter).bounty_credits == 3


def test_bounty_credits_reach_a_rank(players, said):
    bounty = api.pack_module("kbk/hooks/cabals_bounty.py")
    hunter = players("Bbrank")
    kbk(hunter).bounty_credits = 195
    bounty.bounty_credit(hunter, 10)
    out = said(hunter)
    assert "You gain a title within the Bounty Guild, advancing to Veteran Hunter!" in out
    assert "The bounty guildmaster teaches you web." in out
    assert hunter.learned["web"] == 70 and kbk(hunter).extitle == ", Veteran Hunter"


# --- the spells ------------------------------------------------------------------------


def test_web_entangles(players, said, made, monkeypatch):
    ch = players("Bbwebber")
    mob = spawn_mob(CITYGUARD, ch.in_room)
    mob.hit = mob.max_hit = 30000
    mob.move = 100
    made.append(mob)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    pin_range(monkeypatch, lambda low, high: high if (low, high) == (20, 35) else low)
    cast_on("web", ch, mob)
    assert "You release a sticky web at" in said(ch)
    assert mob.move == 50 and mob.is_affected("web")
    paf = next(paf for paf in mob.affected if paf.type == "web")
    assert paf.modifier == -7 and paf.location == merc.APPLY_DEX
    mob.fighting = ch.fighting = None


def test_web_avoided(players, said, made, monkeypatch):
    ch = players("Bbwebmiss")
    mob = spawn_mob(CITYGUARD, ch.in_room)
    made.append(mob)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: True)
    cast_on("web", ch, mob)
    assert "You try to entangle" in said(ch) and not mob.is_affected("web")


def test_informant_reports(players, said, monkeypatch):
    ch = players("Bbspy")
    victim = players("Bbspied")
    kbk(victim).bounty = 1000
    ch.gold = 100
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    pin_range(monkeypatch, lambda low, high: 50)
    cast_on("informant", ch, argument="bbspied")
    out = said(ch)
    assert "An informant whispers to you 'I saw Bbspied in %s.'" % victim.in_room.name in out
    assert "An informant requires 25 gold for his report." in out and ch.gold == 75


def test_informant_finds_nobody(players, said):
    ch = players("Bbspy2")
    cast_on("informant", ch, argument="nobodyatall")
    assert "Your informants are unable to find them." in said(ch)


def test_hunters_strength(players, said):
    ch = players("Bbstrong")
    ch.learned["hunters strength"] = 100
    kbk(ch).bounty_credits = 400
    cast_on("hunters strength", ch)
    assert "newfound strength of a hunter seeking his prey" in said(ch)
    mods = sorted((paf.location, paf.modifier, paf.duration) for paf in ch.affected if paf.type == "hunters strength")
    assert mods == sorted([(merc.APPLY_STR, 5, 40), (merc.APPLY_DAMROLL, 20, 40)])


def test_hunters_vision(players, said):
    ch = players("Bbvision")
    cast_on("hunters vision", ch)
    assert "undeceiving eyes of a hunter" in said(ch)
    assert ch.affected_by & AffectFlag.DETECT_INVIS and ch.affected_by & AffectFlag.DETECT_HIDDEN
    cast_on("hunters vision", ch)
    assert "You already see with the guile of a predator." in said(ch)


def test_hire_mercenary(players, said):
    ch = players("Bbhirer")
    ch.gold = 100
    cast_on("hire mercenary", ch)
    assert "warrior       - 40 gold" in said(ch)
    cast_on("hire mercenary", ch, argument="warrior")
    out = said(ch)
    assert "The mercenary's guild charges you 40 gold for your hired mercenary." in out
    hired = [mob for mob in instance.characters.values() if mob.is_npc() and mob.master == ch.instance_id]
    assert len(hired) == 1 and hired[0].affected_by & AffectFlag.CHARM and ch.gold == 60
    assert ch.is_affected("hire mercenary")
    hired[0].extract(True)


def test_ghost_cannot_use_bounty_powers(players, said):
    ch = players("Bbghost", ghost=True)
    cast_on("hunters vision", ch)
    assert "The dead have no part in cabals." in said(ch) and not ch.is_affected("hunters vision")


# --- the quest store -------------------------------------------------------------------


def test_redeem_away_from_the_altar(players, said):
    ch = players("Qsaway")
    run(ch, "redeem list")
    assert "You must be at the altar in Midgaard to access the Quest Store." in said(ch)


def test_redeem_list(players, said):
    ch = players("Qslist")
    at_altar(ch)
    run(ch, "redeem list")
    out = said(ch)
    # %-24s, a space, KBK's pad (its count of digits finds one step only, so
    # never more than 1: no pad), %5d
    assert "KBK Quest Store" in out and "%-24s  2500 credits    " % '"warrior set boots"' in out
    assert "%-24s   250 credits" % '"pill of recall"' in out


def test_redeem_boost(players, said):
    ch = players("Qsboost")
    at_altar(ch)
    kbk(ch).quest_credits = 1500
    before = ch.max_hit
    run(ch, "redeem hp boost")
    out = said(ch)
    assert "You cast your quest credits into the wind and pray for divine assistance!" in out
    assert "As your prayers are answered, you feel infused with newfound vigor." in out
    assert ch.max_hit == before + 10 and kbk(ch).quest_credits == 500


def test_redeem_not_enough(players, said):
    ch = players("Qspoor")
    at_altar(ch)
    run(ch, "redeem attack modifier")
    assert "You do not have enough quest credits to purchase that." in said(ch)


def test_redeem_set_item_and_its_class(players, said):
    ch = players("Qsthief", guild="thief")
    at_altar(ch)
    kbk(ch).quest_credits = 5000
    run(ch, "redeem warrior set boots")
    assert "Your class cannot buy this." in said(ch)
    run(ch, "redeem thief set boots")
    assert "A pair of boots flashes into your hands in a bolt of energy!" in said(ch)
    boots = [instance.items[i] for i in ch.inventory if instance.items[i].vnum == 214]
    assert len(boots) == 1 and boots[0].owner == ch.name
    run(ch, "redeem thief set boots")
    out = said(ch)
    assert "You can only carry one of those." in out and "You are refunded your quest credits." in out
    assert kbk(ch).quest_credits == 2500


def test_redeem_vuln_with_nothing_to_strip(players, said):
    """KBK's refund looks for a keyword that is not there: no refund."""
    ch = players("Qsvuln")
    at_altar(ch)
    kbk(ch).quest_credits = 5000
    ch.vuln_flags = ImmFlag(0)
    run(ch, "redeem remove fire vuln")
    out = said(ch)
    assert "You are already not vulnerable to fire." in out
    assert "less vulnerable to fire." in out and kbk(ch).quest_credits == 0


def test_redeem_resist(players, said):
    ch = players("Qsresist")
    at_altar(ch)
    kbk(ch).quest_credits = 7500
    run(ch, "redeem add slash resistance")
    assert "your body feels resistant to slashing attacks." in said(ch)
    assert ch.res_flags & ImmFlag.SLASH


def test_redeem_pill(players, said):
    ch = players("Qspill", ghost=True)  # a ghost may still redeem: quests are not a cabal
    at_altar(ch)
    kbk(ch).quest_credits = 250
    run(ch, "redeem pill of recall")
    assert "A pill into your hands in a bolt of energy!" in said(ch)
    assert any(instance.items[i].vnum == 202 for i in ch.inventory)


def test_redeeminfo(players, said):
    ch = players("Qsinfo")
    at_altar(ch)
    run(ch, "redeeminfo warrior set boots")
    out = said(ch)
    assert "KEYWORD: warrior set boots   PRICE: 2500 quest credits" in out
    assert "     Warrior [X]    " in out and "       Thief [ ]    " in out and "Bard" not in out
    assert "** This item is an integral piece of the Victory (Warrior) set. **" in out
    assert "Grant the March skill." in out
    run(ch, "redeeminfo nothing")
    assert "That is not a valid redeemable reward." in said(ch)
