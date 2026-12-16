"""KBK's cabals: the tables and the lookup (lib/cabals_helpers.py), induct
(commands/cabals_induct.py), the cabal channel (cmds_info_comm.py do_cb),
what the stand-ins of other parts now read, and a ghost's leaving
(hooks/cabals.py)."""

import pytest
from helpers import _room, run, spawn_item, spawn_mob

from rom24 import api, const, handler_game, hooks, instance, merc, nanny

PRIEST, GUARDIAN, CODE_OF_HONOR = 4500, 4501, 4502  # knightcastle: the knights' healer, guardian and item
TEMPLE = 3001


def cabals():
    return api.pack_module("kbk/lib/cabals_helpers.py")


class _Playing:
    """A descriptor that plays: the cabal channel walks descriptor_list."""

    def __init__(self, ch):
        self.character, self.original = ch, None
        self.snoop_by = self.showstr_point = None
        self.connected = None
        self._ch = ch

    def is_connected(self, state):
        return state is nanny.con_playing

    def send(self, text):
        self._ch.captured.append(text)

    def __bool__(self):
        return True


@pytest.fixture
def online(monkeypatch):
    monkeypatch.setattr(merc, "descriptor_list", [])

    def put(*players):
        for ch in players:
            ch.desc = _Playing(ch)
            merc.descriptor_list.append(ch.desc)

    return put


@pytest.fixture
def mobs():
    made = []

    def make(vnum, room):
        mob = spawn_mob(vnum, room)
        made.append(mob)
        return mob

    yield make
    for mob in made:
        if mob.instance_id in instance.characters:
            mob.extract(True)


def member(ch, cabal):
    cabals().set_cabal(ch, cabal)
    return ch


# --- the tables and the lookup -----------------------------------------------------------


def test_the_tables_and_the_lookup(players):
    c = cabals()
    assert c.NAMES[1:] == ("ancient", "knight", "arcana", "rager", "outlaw", "empire", "bounty", "sylvan", "enforcer")
    assert c.lookup("kn") == "knight" and c.lookup("x") == "" and c.lookup("") == ""
    assert c.row("knight").long_name == "Knights of Thera" and c.row("knight").item_vnum == CODE_OF_HONOR
    assert c.MESSAGES[c.number("bounty")][1] == "%s has left the watch."
    assert c.RESTRICTIONS[c.number("outlaw")].ethos == c.ETHOS_C
    one, two = players("Lookone"), players("Looktwo")
    assert c.same(one, two)  # KBK's row 0 is not independent: two of no cabal are of one
    member(one, "knight")
    assert c.of(one) == "knight" and not c.same(one, two)


def test_an_object_and_a_mob_read_their_cabal(players, mobs):
    ch = players("Objreader")
    item = spawn_item(CODE_OF_HONOR, ch)
    assert cabals().of(item) == "knight" and cabals().is_cabal_item(item)
    assert cabals().of(mobs(GUARDIAN, ch.in_room)) == "knight"
    item.extract()


def test_a_cabal_is_down_when_another_holds_its_item(players, mobs, said):
    ch = member(players("Knightdown"), "knight")
    guardian = mobs(GUARDIAN, ch.in_room)
    item = spawn_item(CODE_OF_HONOR, guardian)
    assert not cabals().cabal_down(ch, "knight", True) and said(ch) == ""
    thief = mobs(3060, ch.in_room)  # a city guard: no cabal
    guardian.get(item)
    thief.put(item)
    assert cabals().cabal_down(ch, "knight", True)
    assert said(ch) == "You cannot find the Cabal power within you.\n"
    god = member(players("Knightgod", level=55), "knight")
    assert not cabals().cabal_down(god, "knight", True)
    assert said(god) == "Your Cabal has no power but you can do that anyway.\n"
    item.extract()


# --- induct ------------------------------------------------------------------------------


def test_an_immortal_inducts_and_uninducts(players, said):
    god, ch = players("Inductgod", level=58), players("Inductee", guild="paladin")
    ch.alignment = 1000
    run(god, "induct inductee knight")
    assert said(god) == "Inductee has been inducted into the Knights of Thera.\n"
    assert said(ch) == "You have been inducted into the Knights of Thera.\n"
    held = ch.packs["kbk"]
    assert held.cabal == "knight" and held.extitle == ", Knight of Thera"
    assert "AUTO: Inducted into Knight by Inductgod." in held.history
    group = const.group_table["knight"]
    assert "knight" in ch.group_known
    granted = [name for name in group.spells if ch.learned.get(name) == 70]
    assert granted == cabals().group_skills(ch, "knight") and granted
    run(god, "induct inductee none")
    assert said(god) == "They are now homeless!\n" and said(ch) == "You are now homeless!\n"
    assert held.cabal == "" and not any(ch.learned.get(name) for name in granted)
    assert "AUTO: Uninducted from Knight by Inductgod." in held.history
    run(god, "induct inductee none")
    assert said(god) == "They are already not in a cabal.\n"


def test_induct_refuses(players, said):
    god, ch = players("Refusegod", level=58), players("Refused", guild="paladin")
    mortal = players("Mortaltry")
    run(mortal, "induct refused knight")
    assert said(mortal) == "Huh?\n"
    ch.alignment = -1000
    run(god, "induct refused knight")
    assert said(god) == "That cabal does not accept evil characters.\n" and cabals().of(ch) == ""
    ch.alignment, ch.packs["kbk"].ethos = 0, 1000
    run(god, "induct refused outlaw")
    assert said(god) == "That cabal does not accept lawful characters.\n"
    run(god, "induct refused empire")
    assert said(god) == "Use the EMPIRE command.\n"
    run(god, "induct refused nothing")
    assert said(god) == "No such cabal exists.\n"
    ch.packs["kbk"].die_for_good("CON-DIE", 0)
    run(god, "induct refused bounty")
    assert said(god) == "The dead have no part in cabals.\n" and cabals().of(ch) == ""


def test_a_leader_inducts_into_its_own_cabal_only(players, said):
    leader = member(players("Leadknight", guild="paladin"), "knight")
    leader.packs["kbk"].induct = cabals().CABAL_LEADER
    ch = players("Recruit")
    ch.alignment = 1000
    run(leader, "induct recruit bounty")
    assert said(leader) == "You may only induct into the cabal which you belong.\n"
    run(leader, "induct")
    out = said(leader)
    assert out.startswith("Syntax: induct <char> <cabal name>\nValid Cabals are: ancient, knight,")
    assert out.endswith("sylvan, enforcer.\nThere are 1 people in your cabal.\n")
    run(leader, "induct recruit knight")
    assert cabals().of(ch) == "knight"


# --- the cabal channel ---------------------------------------------------------------------


def test_the_cabal_channel(players, said, online):
    one, two = member(players("Cbone"), "knight"), member(players("Cbtwo"), "knight")
    other, eaves = member(players("Cbother"), "rager"), players("Cbeaves")
    eaves.packs["kbk"].eavesdrop = cabals().number("knight")
    online(one, two, other, eaves)
    run(one, "cb for honor")
    assert said(one) == "[[KNIGHT]] Cbone: for honor\n"
    assert said(two) == said(eaves) == "[[KNIGHT]] Cbone: for honor\n" and said(other) == ""
    run(two, "cb")
    assert said(two) == "Cabal channel is now OFF\n"
    run(one, "cb again")
    assert said(two) == "" and said(eaves) == "[[KNIGHT]] Cbone: again\n"
    run(other, "channels")
    assert "cabal channel  ON\n" in said(other)


def test_a_guardian_announces_a_login(players, said, online, mobs):
    ch, two = member(players("Annone"), "knight"), member(players("Anntwo"), "knight")
    online(ch, two)
    mobs(GUARDIAN, ch.in_room)
    hooks.logged_in(ch)
    assert said(two) == "[[KNIGHT]] the Guardian of Light: The Code of Honor gleams as Annone enters the Castle.\n"


def test_a_ghost_leaves_its_cabal_and_is_off_the_channel(players, said):
    ch = member(players("Ghostknight", guild="paladin"), "knight")
    cabals().give_powers(ch, "knight")
    ch.packs["kbk"].die_for_good("CON-DIE", 0)
    hooks.corpse_made(ch, spawn_item(CODE_OF_HONOR, ch.in_room))
    assert cabals().of(ch) == "" and "You are now homeless!" in said(ch)
    assert not any(ch.learned.get(name) for name in const.group_table["knight"].spells)
    member(ch, "knight")
    run(ch, "cb boo")
    assert said(ch) == "The dead have no part in cabals.\n"


# --- what other parts read -----------------------------------------------------------------


def test_who_shows_a_cabal_and_filters_by_it(players, said, online):
    one, two = member(players("Whoknight"), "knight"), players("Whonone")
    online(one, two)
    out = run(one, "who knight")
    assert "[[KNIGHT]] " in out and "Whonone" not in out
    assert run(two, "who knight") == "You're not a member of that cabal.\n"


def test_a_cabals_healer_heals_its_own_for_half(players, said, mobs):
    ch = member(players("Healknight"), "knight")
    healer = mobs(PRIEST, ch.in_room)
    run(ch, "heal")
    assert "Hail, friend." in said(ch)
    ch.gold, ch.mana, ch.max_mana = 1000, 10, 1000
    run(ch, "heal mana")
    assert ch.gold == 800 and healer is not None


def test_quit_in_ones_own_cabal_but_not_with_its_item(players, said):
    ch = member(players("Quitknight", level=20), "knight")
    room = _room(TEMPLE)
    ch.in_room.get(ch)
    room.put(ch)
    item = spawn_item(CODE_OF_HONOR, ch)
    run(ch, "quit")
    assert said(ch) == "You cannot quit with cabal items in your inventory!\n" and ch.instance_id in instance.characters
    item.extract()


def test_a_rager_and_a_caster_do_not_group(players, said):
    rager, mage = member(players("Grouprager"), "rager"), players("Groupmage", guild="channeler")
    mage.master = rager.instance_id
    run(rager, "group groupmage")
    assert said(rager) == "Ragers and mages are incompatible as groupmates.\n"


def test_a_rager_prays_for_recall(players, said):
    ch = member(players("Recallrager", level=20), "rager")
    ch.packs["kbk"].newbie = False
    run(ch, "recall")
    assert said(ch).startswith("You pray to the Immortal of Ragers and recall!\n")
    assert ch.in_room.vnum == 3054 and ch.is_affected("recall")
    run(ch, "recall")
    assert said(ch) == "You have already been granted recall by your Immortal recently.\n"


def test_a_guardian_reports_its_items_and_where_they_are(players, said, mobs):
    ch = member(players("Askknight"), "knight")
    guardian = mobs(GUARDIAN, ch.in_room)
    item = spawn_item(CODE_OF_HONOR, guardian)
    run(ch, "say which items do you have?")
    assert "The Guardian of Light says 'I hold the Code of Honor.'" in said(ch)
    run(ch, "say where is it?")
    assert "The Guardian of Light says 'The Code of Honor is carried by the Guardian of Light.'" in said(ch)
    # ch->carrying and object_list have the newest first (extra.c 3973, 4024).
    sword = spawn_item(5701, guardian)  # the ragers' item, newer
    copy = spawn_item(CODE_OF_HONOR, ch)
    run(ch, "say which items?")
    assert "says 'I hold %s, and the Code of Honor.'" % sword.short_descr in said(ch)
    run(ch, "say where is it?")
    assert "says 'The Code of Honor is carried by Askknight.'" in said(ch)
    outsider = players("Askother")
    run(outsider, "say which items?")
    assert "I hold" not in said(outsider)
    for one in (item, sword, copy):
        one.extract()


def test_a_member_in_a_cloak_counts_once(players, tmp_path, monkeypatch):
    """KBK cabal_members counts a player once, whatever name a cloak shows."""
    import json

    from rom24 import settings

    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path))
    ch = member(players("Countcloak"), "sylvan")
    folder = tmp_path / "c" / "countcloak"
    folder.mkdir(parents=True)
    (folder / "player.json").write_text(json.dumps({"name": "Countcloak", "packs": {"kbk": {"cabal": "sylvan"}}}))
    assert cabals().members("sylvan") == 1
    api.pack_module("kbk/lib/state.py").cloak(ch)
    assert ch.name == "cloaked figure" and cabals().members("sylvan") == 1


def test_saying_the_bloodoath_finishes_it(players, said):
    ch = players("Oathsayer")
    ch.packs["kbk"].empire = 1  # EMPIRE_PBLOOD: asked to bloodoath
    run(ch, "say My heart, my soul, my life for the Empire")
    assert ch.packs["kbk"].empire == 2 and "The bloodoath is finalized." in said(ch)


def test_an_ancient_sees_who_speaks_in_a_cloak(players, said):
    speaker, ancient = players("Cloakspeak"), member(players("Ancientear"), "ancient")
    speaker.affect_add(handler_game.AFFECT_DATA(type="cloak", level=50, duration=5))
    run(speaker, "say hush")
    assert said(ancient) == "A Cloakspeak [[Cloakspeak]] says 'hush'\n"


def test_a_cabals_item_is_the_newest(players):
    """KBK walks object_list, whose first is the newest (db.c create_object)."""
    from helpers import spawn_item

    ch = players("Cabtwoitems")
    vnum = cabals().row("ancient").item_vnum
    old, new = spawn_item(vnum, ch), spawn_item(vnum, ch)
    assert cabals().item("ancient") is new
    new.extract()
    assert cabals().item("ancient") is old
    old.extract()
