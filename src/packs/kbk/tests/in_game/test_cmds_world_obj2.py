"""KBK's shop, magic item, food and wear commands (commands/cmds_world_obj2.py)."""

import pytest
from helpers import pin_range, run, spawn_item, spawn_mob

from rom24 import handler_game, instance, merc
from rom24.flags import ActFlag, AffectFlag, ExtraFlag, WeaponFlag

GROCER, CITYGUARD = 3002, 3060
BREAD, WATER_CUP, FOUNTAIN, DAGGER, SWORD = 3011, 3102, 3135, 3020, 3021
POTION_ARMOR, SCROLL_RECALL, WAND_MISSILE = 3089, 3042, 3044
SCEPTRE, LIBRAM, HORN, DRAUGHT, ELIXIR = 29750, 29806, 13739, 31109, 200
BANE = 13718


@pytest.fixture
def shop(players, monkeypatch):
    """A player with 1000 gold before an open grocer."""
    monkeypatch.setattr(handler_game.time_info, "hour", 12)
    ch = players("Obj2buyer")
    ch.gold, ch.silver = 1000, 0
    keeper = spawn_mob(GROCER, ch.in_room)
    for number in keeper.inventory[:]:
        instance.items[number].extract()
    yield ch, keeper
    keeper.extract(True)


def no_haggle(monkeypatch):
    pin_range(monkeypatch, lambda a, b: b)


# --- shops ---------------------------------------------------------------------------------


def test_buy_takes_gold_only_and_the_keeper_keeps_none(shop, monkeypatch):
    ch, keeper = shop
    bread = spawn_item(BREAD, keeper)
    wealth = keeper.gold, keeper.silver
    no_haggle(monkeypatch)
    cost = bread.cost * instance.npc_templates[GROCER].pShop.profit_buy // 100
    text = run(ch, "buy bread")
    assert "You buy a loaf of bread for %d gold." % cost in text or "for %d gold." % cost in text
    assert bread.in_living is ch and ch.gold == 1000 - cost and (keeper.gold, keeper.silver) == wealth


def test_buy_zero_is_get_real_and_many_says_so(shop, monkeypatch):
    ch, keeper = shop
    spawn_item(BREAD, keeper)
    assert "'Get real!" in run(ch, "buy 0*bread")
    ch.gold = 0
    ch.silver = 10**6  # silver does not count in KBK
    assert "You can't afford to buy" in run(ch, "buy bread")


def test_list_shows_kbk_lines_and_sell_buys_nothing(shop):
    ch, keeper = shop
    bread = spawn_item(BREAD, keeper)
    spawn_item(BREAD, keeper)
    text = run(ch, "list")
    assert "[[Lv Price Qty]] Item" in text and " 2 ]] " + bread.short_descr in text
    held = spawn_item(BREAD, ch)
    assert "I don't want to buy anything from the likes of you." in run(ch, "sell bread")
    assert held.in_living is ch
    assert "Sell what?" in run(ch, "sell")


# --- staves, wands, potions and scrolls ----------------------------------------------------


def _hold(ch, vnum, **changes):
    item = spawn_item(vnum, ch)
    for key, value in changes.items():
        setattr(item, key, value)
    ch.equip(item, True, False, False, "held")
    assert item.equipped_to == "held"
    return item


def test_brandish_casts_on_the_room_and_spends_a_charge(players, monkeypatch):
    ch = players("Obj2staff")
    staff = _hold(ch, WAND_MISSILE, item_type=merc.ITEM_STAFF, value=[20, 5, 5, "armor", 0], level=1)
    pin_range(monkeypatch, lambda a, b: a)
    text = run(ch, "brandish")
    assert "You brandish" in text and ch.is_affected("armor") and staff.value[2] == 4


def test_brandish_a_phylactery_invokes_it(players, monkeypatch):
    ch = players("Obj2phyl")
    staff = _hold(ch, WAND_MISSILE, item_type=merc.ITEM_STAFF, value=[20, 5, 5, "armor", 1], level=1)
    text = run(ch, "brandish")
    assert "You invoke" in text and ch.is_affected("armor") and staff.value[2] == 5


def test_the_sceptre_of_the_dead_transfixes_the_undead(players, monkeypatch):
    ch = players("Obj2scept")
    _hold(ch, SCEPTRE)
    mob = spawn_mob(CITYGUARD, ch.in_room)
    mob.act |= ActFlag.UNDEAD
    pin_range(monkeypatch, lambda a, b: a)
    run(ch, "brandish")
    assert "is transfixed by the power of the unholy sceptre of the dead" in "".join(ch.captured)
    mob.extract(True)


def test_the_horn_of_valere_without_bane_does_nothing(players):
    ch = players("Obj2horn")
    horn = _hold(ch, HORN)
    text = run(ch, "brandish")
    assert "You raise" in text and "nothing happens" in text and "crumbles to dust" in text
    assert horn.instance_id not in instance.items


def test_zap_a_wand_at_a_mob(players, monkeypatch):
    ch = players("Obj2zap")
    wand = _hold(ch, WAND_MISSILE)
    mob = spawn_mob(CITYGUARD, ch.in_room)
    pin_range(monkeypatch, lambda a, b: a)
    text = run(ch, "zap guard")
    assert "You zap" in text and wand.value[2] == 9
    fight_over(ch, mob)


def fight_over(ch, mob):
    ch.fighting = None
    if mob.instance_id in instance.characters:
        mob.fighting = None
        mob.extract(True)


def test_zap_a_restricted_wand(players):
    ch = players("Obj2restr", guild="warrior")
    wand = _hold(ch, WAND_MISSILE)
    wand.packs["kbk"].restrict = ["mage"]
    assert "This wand was not meant for your use." in run(ch, "zap self")


def test_quaff_casts_and_not_in_a_fight(players):
    ch = players("Obj2quaff")
    spawn_item(POTION_ARMOR, ch)
    text = run(ch, "quaff armor")
    assert "You quaff" in text and ch.is_affected("armor") and ch.wait == merc.PULSE_VIOLENCE
    spawn_item(POTION_ARMOR, ch)
    mob = spawn_mob(CITYGUARD, ch.in_room)
    ch.fighting = mob
    assert "You're too busy fighting to quaff." in run(ch, "quaff armor")
    fight_over(ch, mob)


def test_the_divers_draught_and_the_lich_elixir(players):
    ch = players("Obj2draught")
    spawn_item(DRAUGHT, ch)
    assert "The next breath tastes of pondwater." in run(ch, "quaff draught")
    assert ch.is_affected("water breathing") and ch.affected_by & AffectFlag.SWIM
    spawn_item(ELIXIR, ch)
    run(ch, "quaff elixir")
    elixir = next(af for af in ch.affected if af.type == "lich elixir affect")
    assert (elixir.level, elixir.modifier, elixir.duration) == (59, 8, -1)


def test_recite_a_scroll(players, monkeypatch):
    ch = players("Obj2recite")
    scroll = spawn_item(SCROLL_RECALL, ch)
    pin_range(monkeypatch, lambda a, b: b)  # 100: a syllable is lost
    text = run(ch, "recite recall")
    assert "You recite" in text and "You mispronounce a syllable." in text
    assert scroll.instance_id not in instance.items


def test_the_libram_writes_itself_new_words(players, monkeypatch):
    ch = players("Obj2libram")
    libram = spawn_item(LIBRAM, ch)
    ch.get_skill = lambda name: 100
    rolls = {(0, 53): 1, (44, 56): 50, (1, 100): 50}
    pin_range(monkeypatch, lambda a, b: rolls[(a, b)])
    text = run(ch, "recite libram")
    assert "new words appear on the page" in text and libram.instance_id in instance.items
    assert libram.value[:4] == [50, "armor", "", ""]


# --- food and drink --------------------------------------------------------------------------


def test_drink_from_a_fountain(players):
    ch = players("Obj2drink")
    fountain = spawn_item(FOUNTAIN, ch.in_room)
    ch.condition[merc.COND_THIRST] = 0
    text = run(ch, "drink")
    assert "You drink water from" in text and ch.condition[merc.COND_THIRST] > 0
    fountain.extract()


def test_no_drink_in_a_fight(players):
    ch = players("Obj2drink2")
    spawn_item(WATER_CUP, ch)
    mob = spawn_mob(CITYGUARD, ch.in_room)
    ch.fighting = mob
    assert "You're too busy fighting to drink anything." in run(ch, "drink cup")
    fight_over(ch, mob)


def test_eat_feeds_three_times(players):
    ch = players("Obj2eat")
    bread = spawn_item(BREAD, ch)
    ch.condition[merc.COND_HUNGER] = 0
    text = run(ch, "eat bread")
    assert "You eat" in text and "You are no longer hungry." in text
    assert ch.condition[merc.COND_HUNGER] == 3 * bread.value[1]


def test_envenom_a_dagger(players, monkeypatch):
    ch = players("Obj2venom")
    dagger = spawn_item(DAGGER, ch)
    ch.get_skill = lambda name: 100
    pin_range(monkeypatch, lambda a, b: 50)
    assert "You coat" in run(ch, "envenom dagger")
    assert dagger.weapon_flags & WeaponFlag.POISON
    venom = [af for af in dagger.affected if af.type == "poison"]
    assert [(af.location, af.modifier, af.level, af.duration) for af in venom] == [
        (merc.APPLY_HITROLL, 5, 37, 6),
        (merc.APPLY_DAMROLL, 5, 37, 6),
        (merc.APPLY_NONE, 0, 37, 6),  # newest first, as KBK's affect_to_obj
    ]
    assert {af.packs["kbk"].aftype for af in venom} == {1}  # KBK act_obj.c 1150: AFT_SKILL


def test_poisoned_food_is_a_spells_poison(players):
    """KBK act_obj.c do_eat 1565-1576: the poison's aftype is AFT_SPELL."""
    ch = players("Obj2eatpois")
    bread = spawn_item(BREAD, ch)
    bread.value[3] = 1
    assert "You choke and gag." in run(ch, "eat bread")
    poison = next(af for af in ch.affected if af.type == "poison")
    assert poison.packs["kbk"].aftype == 0


# --- what one wears ---------------------------------------------------------------------------


def test_wear_all_leaves_the_weapons(players):
    ch = players("Obj2wear")
    sword = spawn_item(SWORD, ch)
    run(ch, "wear all")
    assert not sword.equipped_to and "Wear or hold what?" in run(ch, "wear")


def test_hold_a_wand(players):
    ch = players("Obj2hold")
    wand = spawn_item(WAND_MISSILE, ch)
    run(ch, "hold wand")
    assert wand.equipped_to == "held"


def test_a_charmed_mob_wears_nothing(players):
    ch = players("Obj2charm")
    mob = spawn_mob(CITYGUARD, ch.in_room)
    mob.affected_by |= AffectFlag.CHARM
    said = []
    mob.send = said.append
    mob.interpret("wear all")
    assert "A mob wearing eq? Ha!\n" in said
    mob.extract(True)


def test_remove_and_an_immortal_takes_off_what_sticks(players):
    ch = players("Obj2remove", level=60)
    wand = spawn_item(WAND_MISSILE, ch)
    run(ch, "hold wand")
    wand.extra_flags |= ExtraFlag.NO_REMOVE
    text = run(ch, "remove wand")
    assert "You can't remove" in text and "You stop using" in text and not wand.equipped_to
    mortal = players("Obj2remove2")
    other = spawn_item(WAND_MISSILE, mortal)
    run(mortal, "hold wand")
    other.extra_flags |= ExtraFlag.NO_REMOVE
    assert "You can't remove" in run(mortal, "remove all") and other.equipped_to == "held"
