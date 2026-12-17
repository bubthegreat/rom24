"""KBK's get, drop, put, give, sacrifice, value and steal (commands/cmds_world_obj1.py)."""

from helpers import pin_range, run, spawn_item, spawn_mob

from rom24 import instance, merc, object_creator
from rom24.flags import ActFlag, AffectFlag, ContainerFlag, ExtraFlag, WeaponFlag

CITYGUARD, SWORD, BAG, PIT, SHOP = 3060, 3022, 3032, 3010, 3035
LEADER = WeaponFlag(1 << 12)
MALEDICTED = ExtraFlag(1 << 31)


def _corpse_of(owner, room):
    corpse = object_creator.create_item(instance.item_templates[merc.OBJ_VNUM_CORPSE_PC], 0)
    corpse.owner = owner
    room.put(corpse)
    return corpse


# --- get and take --------------------------------------------------------------------


def test_get_and_take(players, said):
    ch, other = players("Getter"), players("Getseer")
    sword = spawn_item(SWORD, ch.in_room)
    run(ch, "take sword")
    assert sword.in_living is ch and "You get a polished steel longsword." in said(ch)
    assert "Getter gets a polished steel longsword." in said(other)
    ch.get(sword)
    ch.in_room.put(sword)
    ch.affected_by |= AffectFlag.SNEAK  # KBK: one who sneaks is not seen to get it
    run(ch, "get sword")
    assert sword.in_living is ch and said(other) == ""
    sword.extract()


def test_a_leader_weapon_zaps_who_does_not_own_it(players, said):
    ch = players("Getzap")
    sword = spawn_item(SWORD, ch.in_room)
    sword.value[4] = int(sword.value[4] or 0) | LEADER
    sword.owner = "Someone"
    run(ch, "get sword")
    assert sword.in_room is ch.in_room
    assert "As a polished steel longsword comes into contact with your hands, it zaps you and you drop it." in said(ch)
    sword.extract()


def test_a_players_corpse(players, said):
    ch, owner = players("Getloot"), players("Getowner")
    corpse = _corpse_of("Getowner", ch.in_room)
    sword, bag = spawn_item(SWORD, corpse), spawn_item(BAG, corpse)
    run(ch, "get sword corpse")  # KBK act_obj.c can_loot 88-92: a newbie may not loot another
    assert "You can't loot other players as a newbie." in said(ch) and sword.environment is corpse
    assert ch.packs["kbk"].pause == 5  # KBK can_loot 73: each try at a player's corpse adds 5
    ch.packs["kbk"].newbie = False
    run(ch, "get all corpse")
    assert "Why not try one object at a time?" in said(ch) and ch.inventory == []
    run(ch, "get 1.sword corpse")
    assert "What exactly is it you want to get?" in said(ch)
    run(ch, "get sword corpse")
    assert sword.in_living is ch and "You get a polished steel longsword from the corpse of" in said(ch)
    run(owner, "get all corpse")
    assert bag.in_living is owner
    for thing in (sword, bag, corpse):
        thing.extract()


def test_a_maledicted_corpse_poisons(players, said):
    ch = players("Getpoison")
    ch.packs["kbk"].newbie = False  # KBK is_safe: a newbie is safe from its own harm
    corpse = _corpse_of("Getpoison", ch.in_room)
    corpse.extra_flags |= MALEDICTED
    sword = spawn_item(SWORD, corpse)
    hit = ch.hit
    run(ch, "get sword corpse")
    assert ch.hit < hit and sword.in_living is ch
    assert "The poisonous corpse" in said(ch)  # KBK act_obj.c 177: damage_newer's noun
    sword.extract()
    corpse.extract()


def test_a_maledicted_corpse_spares_a_short_ghost(players):
    """KBK act_obj.c 176: ch->ghost == 0."""
    ch = players("Getghost")
    ch.packs["kbk"].newbie, ch.packs["kbk"].ghost_timer = False, 3
    corpse = _corpse_of("Getghost", ch.in_room)
    corpse.extra_flags |= MALEDICTED
    sword = spawn_item(SWORD, corpse)
    hit = ch.hit
    run(ch, "get sword corpse")
    assert ch.hit == hit and sword.in_living is ch
    sword.extract()
    corpse.extract()


def test_the_pit_takes_the_timer_back(players, said):
    ch = players("Getpit")
    pit = spawn_item(PIT, ch.in_room)
    sword = spawn_item(SWORD, pit)
    sword.timer = 150
    run(ch, "get sword pit")
    assert sword.in_living is ch and sword.timer == 0
    sword.extract()
    pit.extract()


# --- drop --------------------------------------------------------------------------


def test_drop(players, said):
    ch, other = players("Dropper"), players("Dropseer")
    sword = spawn_item(SWORD, ch)
    run(ch, "drop sword")
    assert sword.in_room is ch.in_room and "You drop a polished steel longsword." in said(ch)
    assert "Dropper drops a polished steel longsword." in said(other)
    sword.extract()


def test_drop_gold_only(players, said):
    ch, other = players("Dropgold"), players("Dropsee")
    ch.gold, ch.silver = 20, 20
    run(ch, "drop 5 coins")
    assert "Sorry, you can't do that." in said(ch) and ch.gold == 20
    run(ch, "drop 5 gold")
    assert ch.gold == 15 and "OK." in said(ch) and "Dropgold drops some gold." in said(other)
    run(ch, "drop 3 gold")
    piles = [instance.items[n] for n in ch.in_room.items if instance.items[n].item_type == merc.ITEM_MONEY]
    assert len(piles) == 1 and piles[0].value[1] == 8
    piles[0].extract()


def test_sneaking_gold_drop_is_seen_by_immortals(players, said):
    ch, mortal, imm = players("Dropsneak"), players("Dropmort"), players("Dropimm", level=merc.MAX_LEVEL)
    ch.gold = 5
    ch.affected_by |= AffectFlag.SNEAK
    run(ch, "drop 5 gold")
    assert said(mortal) == "" and "IMM: Dropsneak drops some gold." in said(imm)
    for n in ch.in_room.items[:]:
        if instance.items[n].item_type == merc.ITEM_MONEY:
            instance.items[n].extract()


# --- put ---------------------------------------------------------------------------


def test_put(players, said):
    ch = players("Putter")
    bag, sword = spawn_item(BAG, ch), spawn_item(SWORD, ch)
    run(ch, "put sword in bag")
    assert sword.in_item is bag and "You put a polished steel longsword in a bag." in said(ch)
    sword.extract()
    bag.extract()


def test_a_limited_thing_will_not_go_in(players, said):
    ch = players("Putlimit")
    bag, sword = spawn_item(BAG, ch), spawn_item(SWORD, ch)
    template = instance.item_templates[SWORD]
    old = template.packs["kbk"].limit
    template.packs["kbk"].limit = 3
    try:
        run(ch, "put sword bag")
        assert "That item is too powerful to be contained." in said(ch) and sword.in_living is ch
        run(ch, "put all bag")
        assert sword.in_living is ch
    finally:
        template.packs["kbk"].limit = old
    sword.extract()
    bag.extract()


def test_put_in_the_pit_gives_a_timer(players, monkeypatch, said):
    ch = players("Putpit")
    pit, sword = spawn_item(PIT, ch.in_room), spawn_item(SWORD, ch)
    pin_range(monkeypatch, lambda a, b: 123)
    run(ch, "put sword pit")
    assert sword.in_item is pit and sword.timer == 123
    sword.extract()
    pit.extract()


# --- give --------------------------------------------------------------------------


def test_give(players, said):
    ch, other = players("Giver"), players("Givee")
    sword = spawn_item(SWORD, ch)
    run(ch, "give sword givee")
    assert sword.in_living is other and "You give a polished steel longsword to Givee." in said(ch)
    assert "Giver gives you a polished steel longsword." in said(other)
    ch.gold, ch.silver = 10, 10
    run(ch, "give 5 silver givee")
    assert "Sorry, you can't do that." in said(ch) and ch.silver == 10
    run(ch, "give 4 coins givee")
    assert (ch.gold, other.gold) == (6, 4) and "You give Givee 4 gold." in said(ch)
    assert "Giver gives you 4 gold." in said(other)
    sword.extract()


# --- sacrifice and junk ------------------------------------------------------------


def test_sacrifice_gives_nothing(players, said):
    ch, other = players("Saccer"), players("Sacseer")
    sword = spawn_item(SWORD, ch.in_room)
    gold, silver = ch.gold, ch.silver
    run(ch, "junk sword")
    assert sword.instance_id not in instance.items and (ch.gold, ch.silver) == (gold, silver)
    assert "You sacrifice a polished steel longsword to the gods." in said(ch)
    assert "Saccer sacrifices a polished steel longsword to the gods." in said(other)
    run(ch, "sacrifice")
    assert "The gods appreciate your offer and may accept it later." in said(ch)


def test_sacrifice_a_corpse_leaves_its_contents(players, said):
    ch = players("Saccorpse")
    guard = spawn_mob(CITYGUARD, ch.in_room)
    corpse = object_creator.create_item(instance.item_templates[merc.OBJ_VNUM_CORPSE_NPC], 0)
    ch.in_room.put(corpse)
    sword = spawn_item(SWORD, corpse)
    run(ch, "sacrifice corpse")
    assert corpse.instance_id not in instance.items and sword.in_room is ch.in_room
    pc = _corpse_of("Saccorpse", ch.in_room)
    run(ch, "sacrifice corpse")
    assert "The gods wouldn't like that." in said(ch) and pc.instance_id in instance.items
    for thing in (sword, pc):
        thing.extract()
    guard.extract(True)


# --- value -------------------------------------------------------------------------


def test_value_in_gold(players, said):
    from rom24 import shop_utils

    ch = players("Valuer", room_vnum=SHOP)
    sword = spawn_item(SWORD, ch)
    keeper = shop_utils.find_keeper(ch)
    said(ch)
    cost = shop_utils.get_cost(keeper, sword, False)
    run(ch, "value sword")
    text = said(ch)
    if cost > 0:
        assert "tells you 'I'll give you %d gold coins for a polished steel longsword.'" % (cost // 100) in text
    else:
        assert "looks uninterested in a polished steel longsword." in text
    sword.extract()


# --- steal -------------------------------------------------------------------------


def _thief(players, name):
    ch = players(name, guild="thief")
    ch.learned["steal"] = 100
    return ch


def test_steal_needs_the_skill(players, said):
    ch, _other = players("Stealnot"), players("Stealmark")
    run(ch, "steal coins stealmark")
    assert "Huh?" in said(ch)


def test_steal_gold(players, monkeypatch, said):
    ch = _thief(players, "Stealgold")
    mark = spawn_mob(CITYGUARD, ch.in_room)
    mark.level = ch.level
    mark.gold = 600
    mark.position = merc.POS_SLEEPING
    pin_range(monkeypatch, lambda a, b: 1 if (a, b) == (1, 100) else 30)
    run(ch, "steal gold guard")
    # 600 * 30 / 60
    assert "Bingo!  You got 300 gold coins." in said(ch) and mark.gold == 300
    mark.extract(True)


def test_steal_a_thing_and_fail(players, monkeypatch, said):
    ch = _thief(players, "Stealthing")
    mark = spawn_mob(CITYGUARD, ch.in_room)
    mark.level = ch.level
    sword = spawn_item(SWORD, mark)
    mark.position = merc.POS_SLEEPING
    pin_range(monkeypatch, lambda a, b: 1 if (a, b) == (1, 100) else 0)
    run(ch, "steal sword guard")
    assert sword.in_living is ch and "Got it!" in said(ch)
    # A failure: the victim awake, the roll high; it yells and fights.
    other = spawn_item(SWORD, mark)
    mark.position = merc.POS_STANDING
    ch.affected_by |= AffectFlag.SNEAK
    pin_range(monkeypatch, lambda a, b: 100 if (a, b) == (1, 100) else 2)
    run(ch, "steal sword guard")
    text = said(ch)
    assert "Oops." in text and not ch.affected_by & AffectFlag.SNEAK
    assert mark.fighting is ch
    ch.fighting = mark.fighting = None
    mark.position = ch.position = merc.POS_STANDING
    for thing in (sword, other):
        thing.extract()
    mark.extract(True)


def test_steal_from_a_cabal_guard(players, said):
    ch = _thief(players, "Stealguard")
    mark = spawn_mob(CITYGUARD, ch.in_room)
    mark.act |= ActFlag(1 << 3)
    run(ch, "steal gold guard")
    assert "You can't do that." in said(ch)
    mark.extract(True)


def test_closed_container(players, said):
    ch = players("Getclosed")
    bag = spawn_item(BAG, ch.in_room)
    bag.value[1] = int(bag.value[1] or 0) | ContainerFlag.CLOSED
    run(ch, "get all bag")
    assert "The bag is closed." in said(ch)
    bag.extract()
