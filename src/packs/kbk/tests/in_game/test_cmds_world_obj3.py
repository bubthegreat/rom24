"""KBK's own object commands (commands/cmds_world_obj3.py)."""

from helpers import pin_range, run, spawn_item, spawn_mob

from rom24 import api, instance, merc, object_creator

CITYGUARD, SWORD, HEAD = 3060, 3022, 12


def corpse(dest, whose="the cityguard"):
    body = object_creator.create_item(instance.item_templates[merc.OBJ_VNUM_CORPSE_NPC], 0)
    body.short_descr = "the corpse of %s" % whose
    dest.put(body)
    return body


def in_room(room, short):
    return [instance.items[i] for i in room.items if instance.items[i].short_descr == short]


DAGGER, SHIELD, STAFF = 3020, 3097, 3028


def test_dual_says_kbks_words(players):
    """KBK act_obj.c do_dual 1952-1979 and dual_obj 4660-4705."""
    ch = players("Dualone")
    assert run(ch, "dual") == "Dual wield what?\n"
    assert run(ch, "dual sword") == "You do not have that item.\n"
    spawn_item(SHIELD, ch)
    assert run(ch, "dual shield") == "You can't dual wield that.\n"
    staff = spawn_item(STAFF, ch)
    assert run(ch, "dual staff") == "You can't dual wield a two-handed weapon.\n"
    assert not staff.equipped_to


def test_dual_wields_a_second_weapon_whose_affects_count(players):
    """KBK dual_obj 4706-4762: the second weapon goes on beside the first
    when either weighs under 20, or the first outweighs 3/4 of it; its
    affects count (equip_char); the skill line follows."""
    from rom24 import handler_game

    ch = players("Dualtwo")
    ch.learned.update({"sword": 90, "dagger": 60})
    sword, dagger = spawn_item(SWORD, ch), spawn_item(DAGGER, ch)
    sword.weight, dagger.weight = 25, 10
    ch.equip(sword, to_loc="main_hand")
    dagger.affected.append(
        handler_game.AFFECT_DATA(
            where=merc.TO_OBJECT,
            type=-1,
            level=1,
            duration=-1,
            location=merc.APPLY_HITROLL,
            modifier=4,
        )
    )
    dagger.enchanted = True
    hitroll = ch.hitroll
    name = dagger.short_descr
    assert run(ch, "dual dagger") == "You dual wield %s.\nYour skill with %s is adequate.\n" % (name, name)
    assert ch.get_eq("dual_wield") is dagger and ch.hitroll == hitroll + 4
    assert api.pack_module("kbk/lib/state.py").second_weapon(ch) is dagger
    assert "<dual wielded>      " in run(ch, "equipment")
    assert run(ch, "drop dagger") == "You do not have that item.\n"
    assert run(ch, "remove dagger") == "You stop using %s.\n" % name
    assert ch.get_eq("dual_wield") is None and ch.hitroll == hitroll


def test_dual_weighs_the_two_weapons(players):
    """KBK dual_obj 4706-4766: a second weapon of 20 or more that outweighs
    the first by a third does not go with it, but KBK weighs the two only
    when the second hand was full, and after it has freed it (its bug,
    copied); one too heavy for one's strength is refused."""
    ch = players("Dualheavy")
    sword, other, shield = spawn_item(SWORD, ch), spawn_item(SWORD, ch), spawn_item(SHIELD, ch)
    sword.weight, other.weight = 20, 30
    ch.equip(sword, to_loc="main_hand")
    ch.equip(shield, to_loc="off_hand")
    assert run(ch, "dual sword") == "You stop using %s.\nIt is too heavy to wield with your primary weapon.\n" % (
        shield.short_descr,
    )
    assert ch.get_eq("off_hand") is None and ch.get_eq("dual_wield") is None
    ch.perm_stat[merc.STAT_STR] = 3
    assert run(ch, "dual sword") == "It is too heavy for you to wield.\n"
    assert ch.get_eq("dual_wield") is None


def test_dual_frees_the_second_hand(players):
    """KBK dual_obj 4706: with both hands full, the shield goes
    (remove_offhand_obj); without a first weapon, the second goes on alone
    (4808)."""
    ch = players("Dualshield")
    sword, shield, dagger = spawn_item(SWORD, ch), spawn_item(SHIELD, ch), spawn_item(DAGGER, ch)
    ch.equip(sword, to_loc="main_hand")
    ch.equip(shield, to_loc="off_hand")
    out = run(ch, "dual dagger")
    assert out.startswith("You stop using %s.\nYou dual wield %s.\n" % (shield.short_descr, dagger.short_descr))
    assert ch.get_eq("off_hand") is None and ch.get_eq("dual_wield") is dagger
    alone = players("Dualalone")
    knife = spawn_item(DAGGER, alone)
    assert run(alone, "dual dagger").startswith("You dual wield %s.\n" % knife.short_descr)
    assert alone.get_eq("dual_wield") is knife and alone.get_eq("main_hand") is None


def test_a_shield_takes_the_hand_of_the_second_weapon(players):
    """KBK wear_obj 1827-1856: hands full, a shield frees the second hand
    (remove_offhand_obj): the second weapon goes."""
    ch = players("Dualwear")
    sword, dagger, shield = spawn_item(SWORD, ch), spawn_item(DAGGER, ch), spawn_item(SHIELD, ch)
    ch.equip(sword, to_loc="main_hand")
    ch.raw_equip(dagger, "dual_wield")
    assert run(ch, "wear shield") == "You stop using %s.\nYou wear %s as a shield.\n" % (
        dagger.short_descr,
        shield.short_descr,
    )
    assert ch.get_eq("dual_wield") is None and ch.get_eq("off_hand") is shield
    ch.unequip(shield, silent=True)
    ch.raw_equip(dagger, "dual_wield")
    assert run(ch, "wear all") == ""  # wear all frees no hand
    assert ch.get_eq("off_hand") is None


def test_request_a_good_mob_gives(players, monkeypatch):
    ch = players("Requester")
    ch.alignment = 1000
    mob = spawn_mob(CITYGUARD, ch.in_room, level=1)
    mob.alignment = 1000
    sword = spawn_item(SWORD, mob)
    sword.level = 0
    text = run(ch, "request sword cityguard")
    assert "gives you" in text and "You stop and contemplate the goodness" in text
    assert sword.in_living is ch and ch.wait == merc.PULSE_VIOLENCE * 6
    mob.extract(True)


def test_one_who_requests_a_cabals_item_is_smitten(players):
    """KBK act_obj.c do_request 3129-3135: isCabalItem, then raw_kill(ch, ch)."""
    ch = players("Requestcab")
    ch.alignment, ch.packs["kbk"].newbie = 1000, False
    mob = spawn_mob(CITYGUARD, ch.in_room, level=1)
    mob.alignment = 1000
    banner = spawn_item(4502, mob)  # the knights' item (tables.c cabal_table)
    banner.level, banner.extra_flags = 0, 0
    here = ch.in_room
    assert "A bolt from the heavens comes down and smites you!\n" in run(
        ch, "request %s cityguard" % banner.name.split()[0]
    )
    assert banner.in_living is mob and ch.in_room is not here  # dead: it wakes at its recall
    mob.extract(True)


def test_request_of_an_evil_mob_is_refused(players):
    ch = players("Requestbad")
    ch.alignment = 1000
    mob = spawn_mob(CITYGUARD, ch.in_room, level=1)
    mob.alignment = -1000
    spawn_item(SWORD, mob)
    assert "You dare to ask for my belongings!" in run(ch, "request sword cityguard")
    ch.fighting = None
    mob.extract(True)


def test_demand_a_weak_mob_caves_in(players, monkeypatch):
    ch = players("Demander", guild="anti-paladin")
    ch.learned["demand"] = 100
    mob = spawn_mob(CITYGUARD, ch.in_room, level=1)
    mob.alignment = 0
    sword = spawn_item(SWORD, mob)
    sword.level = 0
    pin_range(monkeypatch, lambda a, b: a)
    text = run(ch, "demand sword cityguard")
    assert "shivers in fright and caves in to your bully tactics" in text
    assert sword.in_living is ch and (ch.mana, ch.hit) == (970, 970)
    mob.extract(True)


def test_demand_without_the_skill(players):
    ch = players("Demandnot")
    assert run(ch, "demand sword cityguard") == "You are hardly intimidating enough to demand off others.\n"


def test_embalm_a_corpse(players, monkeypatch):
    ch = players("Embalmer", guild="necromancer")
    ch.learned["embalm"] = 100
    body = corpse(ch.in_room)
    timer = body.timer
    pin_range(monkeypatch, lambda a, b: a)
    assert "You succeed in embalming the corpse of the cityguard." in run(ch, "embalm corpse")
    assert body.value[4] == 1 and body.timer == timer + 25
    assert run(ch, "embalm corpse") == "That corpse has already been embalmed.\n"
    body.extract()


def test_butcher_makes_a_steak(players, monkeypatch):
    ch = players("Butcherer", level=53)
    ch.learned["butcher"] = 100
    body = corpse(ch.in_room)
    sword = spawn_item(SWORD, body)
    pin_range(monkeypatch, lambda a, b: a)
    assert "You butcher the corpse of the cityguard." in run(ch, "butcher corpse")
    steaks = in_room(ch.in_room, "a steak of the cityguard")
    assert len(steaks) == 1 and steaks[0].description == "a steak of the cityguard is here."
    assert sword.in_room is ch.in_room and body.instance_id not in instance.items
    for thing in steaks + [sword]:
        thing.extract()


def test_skin_makes_a_sack_once_a_day(players, monkeypatch):
    ch = players("Skinner", guild="ranger")
    ch.learned["skin"] = 100
    body = corpse(ch)
    pin_range(monkeypatch, lambda a, b: a)
    assert "You skin the corpse of the cityguard and make a new rangers sack!" in run(ch, "skin corpse")
    sack = instance.items[ch.items[0]]
    assert sack.short_descr == "a sack made from the skin of the cityguard"
    assert ch.mana == 975
    assert [af.packs["kbk"].aftype for af in ch.affected if af.type == "skin"] == [1]  # KBK act_obj.c 966 AFT_SKILL
    assert body.instance_id not in instance.items
    corpse(ch)
    assert run(ch, "skin corpse") == "You do not feel up to fashioning a new skin yet.\n"


def test_trophy_makes_a_poncho(players, monkeypatch):
    ch = players("Trophier")
    ch.learned["trophy"] = 100
    head = spawn_item(HEAD, ch)
    head.short_descr = "the head of the cityguard"
    pin_range(monkeypatch, lambda a, b: a)
    assert "You make a bloody trophy from the head of the cityguard." in run(ch, "trophy head")
    poncho = instance.items[ch.items[0]]
    assert poncho.short_descr == "a poncho from the carcass of the cityguard"
    assert (poncho.timer, poncho.level, ch.mana) == (58, 50, 970)
    assert [af.packs["kbk"].aftype for af in ch.affected if af.type == "trophy"] == [2]  # KBK act_obj.c 3441 AFT_POWER
    spawn_item(SWORD, ch)
    assert run(ch, "trophy sword") == "You don't feel up to making a new trophy yet.\n"


def test_ranger_staff(players, monkeypatch):
    ch = players("Staffer", level=53)
    assert run(ch, "ranger staff") == "Huh?\n"
    ch.learned["ranger staff"] = 100
    # number_percent 10 (< 50), then number_range(0, 3) gives 2: level 51
    pin_range(monkeypatch, lambda a, b: 10 if (a, b) == (1, 100) else 2)
    assert "You fashion a ranger staff!" in run(ch, "ranger staff")
    staff = instance.items[ch.items[0]]
    assert (staff.value[1], staff.value[2], staff.level) == (6, 9, 53)
    assert sorted((af.location, af.modifier) for af in staff.affected) == sorted(
        [(merc.APPLY_HITROLL, 13), (merc.APPLY_DAMROLL, 13)]
    )
    assert {af.packs["kbk"].aftype for af in staff.affected} == {1}  # KBK act_obj.c 4175 AFT_SKILL


def test_a_mob_wears_its_second_weapon_from_its_reset(booted_world):
    """KBK db.c reset_room 'E' with WEAR_DUAL_WIELD (18): the converter
    names the pack's place, and the reset puts the weapon there. The
    cityguards of Midgaard's room 3014 dual wield (vnum 3350)."""
    room = instance.rooms[instance.instances_by_room[3014][0]]
    guards = [instance.characters[i] for i in room.people if getattr(instance.characters[i], "vnum", 0) == CITYGUARD]
    assert guards and all(guard.get_eq("dual_wield") is not None for guard in guards)
    assert {guard.get_eq("dual_wield").vnum for guard in guards} == {3350}


def test_kbks_equip_char_zaps_by_kbks_alignment_and_restriction(players):
    """KBK handler.c equip_char 2170-2177: anti-evil zaps one of alignment
    -1 (KBK's IS_EVIL: under 0; stock's is under -349), and a restricted
    thing (is_restricted, here another's own) zaps too; the thing falls."""
    from rom24.flags import ExtraFlag

    ch = players("Dualzap")
    ch.alignment = -1
    sword = spawn_item(SWORD, ch)
    sword.extra_flags |= ExtraFlag.ANTI_EVIL
    name = sword.short_descr
    # KBK's wield_obj tells of one's skill with it after the zap too.
    assert run(ch, "wield sword") == (
        "You wield %s.\nYou are zapped by %s and drop it.\nYou don't even know which end is up on %s.\n"
        % (name, name, name)
    )
    assert sword.in_room is ch.in_room
    ring = spawn_item(244, ch)
    ring.owner = "Someoneelse"
    ch.alignment = 0
    assert "You are zapped by %s and drop it.\n" % ring.short_descr in run(ch, "wear ring")
    assert ring.in_room is ch.in_room


def test_another_ones_unholy_bless_sears_the_hand(players):
    """KBK handler.c equip_char 2188-2203: an unholy-blessed weapon of
    another's sears the hand that takes it, and falls."""
    from rom24 import handler_game

    ch = players("Dualsear")
    sword = spawn_item(SWORD, ch)
    bless = handler_game.AFFECT_DATA(where=merc.TO_OBJECT, type="unholy bless", level=50, duration=-1)
    bless.packs["kbk"].owner_name = "Someoneelse"
    sword.affect_add(bless)
    told = run(ch, "wield sword")
    assert "Your hand is seared by the unholy energy surrounding %s, and you drop it!\n" % sword.short_descr in told
    assert sword.in_room is ch.in_room
    bless.packs["kbk"].owner_name = "Dualsear"
