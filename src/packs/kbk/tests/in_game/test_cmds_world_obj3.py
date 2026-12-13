"""KBK's own object commands (commands/cmds_world_obj3.py)."""
from helpers import pin_range, run, spawn_item, spawn_mob

from rom24 import instance, merc, object_creator, state_checks

CITYGUARD, SWORD, HEAD = 3060, 3022, 12


def corpse(dest, whose="the cityguard"):
    body = object_creator.create_item(instance.item_templates[merc.OBJ_VNUM_CORPSE_NPC], 0)
    body.short_descr = "the corpse of %s" % whose
    dest.put(body)
    return body


def in_room(room, short):
    return [instance.items[i] for i in room.items if instance.items[i].short_descr == short]


def test_dual_finds_the_weapon_and_says_it_does_not_work_yet(players):
    ch = players("Dualone")
    assert run(ch, "dual") == "Dual wield what?\n"
    assert run(ch, "dual sword") == "You do not have that item.\n"
    sword = spawn_item(SWORD, ch)
    assert "Dual wielding does not work yet" in run(ch, "dual sword")
    assert not sword.equipped_to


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
    assert ch.mana == 975 and state_checks.is_affected(ch, "skin")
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
    assert state_checks.is_affected(ch, "trophy")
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
    assert sorted((af.location, af.modifier) for af in staff.affected) == sorted([(merc.APPLY_HITROLL, 13), (merc.APPLY_DAMROLL, 13)])
