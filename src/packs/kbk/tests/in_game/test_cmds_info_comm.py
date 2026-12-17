"""KBK's talk, channels, group, quit, save, healer, unread and rename
(commands/cmds_info_comm.py, commands/cmds_info_comm_misc.py)."""

import os

import pytest
from helpers import _room, pin_range, run, spawn_item, spawn_mob

from rom24 import api, const, flags, handler_game, handler_pc, instance, merc, nanny, notes
from rom24.flags import AffectFlag, CommFlag, PlrFlag, RoomFlag

TEMPLE, SCHOOL = 3001, merc.ROOM_VNUM_SCHOOL
HEALER, CABAL_HEALER = 13526, 4500
CITYGUARD = 3060


class _Playing:
    """A descriptor that plays: the channels walk descriptor_list."""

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
    """online(*players): each plays on a descriptor of descriptor_list."""
    monkeypatch.setattr(merc, "descriptor_list", [])

    def put(*players):
        for ch in players:
            ch.desc = _Playing(ch)
            merc.descriptor_list.append(ch.desc)

    return put


def affect(ch, name):
    ch.affect_add(handler_game.AFFECT_DATA(type=name, level=50, duration=5))


# --- the room ------------------------------------------------------------------------


def test_say_is_heard_and_a_gag_stops_it(players, said):
    ch, other = players("Talker"), players("Hearer")
    run(ch, "say hello there")
    assert said(ch) == "You say 'hello there'\n" and said(other) == "Talker says 'hello there'\n"
    run(ch, "' again")
    assert said(ch) == "You say 'again'\n" and "Talker says 'again'" in said(other)
    affect(ch, "gag")
    run(ch, "say muffled")
    assert said(ch) == "You find difficultly talking.\n" and said(other) == ""


def test_garble_draws_a_letter_for_each_letter(players, said, monkeypatch):
    ch, other = players("Garbler"), players("Gheard")
    affect(ch, "garble")
    draws = []
    pin_range(monkeypatch, lambda a, b: draws.append((a, b)) or a)
    run(ch, "say Hi 2u")
    assert "Garbler says 'Aa 2a'" in said(other)
    assert draws == [(65, 90), (97, 122), (97, 122)]


def test_a_deaf_listener_hears_nothing_clear(players, said):
    ch, other = players("Talkdeaf"), players("Deafone")
    affect(other, "deafen")
    run(ch, "say can you hear me")
    assert said(other) == "Talkdeaf says something you can't quite hear.\n"


def test_whisper(players, said):
    ch, other = players("Whisperer"), players("Whearer")
    run(ch, "whisper psst")
    assert said(ch) == "You whisper 'psst'\n" and said(other) == "Whisperer whispers 'psst'\n"
    run(ch, "[ again")
    assert said(ch) == "You whisper 'again'\n" and "Whisperer whispers 'again'" in said(other)
    run(ch, "whisper")
    assert said(ch) == "Whisper what?\n"


def test_emote_and_pmote(players, said):
    ch, other = players("Emoter"), players("Bob")
    run(ch, "emote waves.")
    assert said(ch) == "Emoter waves.\n" and said(other) == "Emoter waves.\n"
    run(ch, ", bows.")
    assert said(ch) == said(other) == "Emoter bows.\n"
    run(ch, "pmote pats Bob's head.")
    assert said(ch) == "Emoter pats Bob's head.\n" and said(other) == "Emoter pats your head.\n"
    affect(ch, "gag")
    run(ch, "emote tries.")
    assert said(ch) == "You find difficultly talking.\n"


# --- to one --------------------------------------------------------------------------


def test_tell_and_reply(players, said):
    ch, other = players("Teller"), players("Told")
    other.in_room.get(other)
    _room(TEMPLE).put(other)
    run(ch, "tell told hi there")
    assert said(ch) == "You tell Told 'hi there'\n" and said(other) == "Teller tells you 'hi there'\n"
    assert other.reply is ch
    run(other, "reply and you")
    assert said(ch) == "Told tells you 'and you'\n" and said(other) == "You tell Teller 'and you'\n"


def test_a_tell_goes_to_one_who_is_afk_and_a_mob_must_be_here(players, said):
    ch, other = players("Afkteller"), players("Afkone")
    other.comm |= CommFlag.AFK
    run(ch, "tell afkone are you there")
    assert said(other) == "Afkteller tells you 'are you there'\n"  # KBK's tell does not ask
    said(ch)
    guard = spawn_mob(CITYGUARD, _room(TEMPLE))
    run(ch, "tell cityguard hi")
    assert said(ch) == "They aren't here.\n"
    guard.extract(True)


def test_an_immortals_tell_names_the_true_name(players, said):
    god, other = players("Godteller", level=60), players("Mortal")
    run(god, "tell mortal hello")
    assert said(god) == "You tell Mortal 'hello'\n" and said(other) == "Godteller tells you 'hello'\n"


def test_a_shocked_one_cannot_hear_a_tell(players, said):
    ch, other = players("Shocker"), players("Shocked")
    affect(other, "shock sphere")
    run(ch, "tell shocked hi")
    assert said(ch) == "It can't hear you.\n" and said(other) == ""


# --- the area and the world ----------------------------------------------------------


def test_yell_in_the_area(players, said, online):
    ch, near, far = players("Yeller"), players("Near"), players("Far")
    far.in_room.get(far)
    _room(TEMPLE).put(far)
    online(ch, near, far)
    run(ch, "yell help")
    assert said(ch) == "You yell 'help'\n" and said(near) == "Yeller yells 'help'\n" and said(far) == ""
    affect(ch, "tigerclaw")
    run(ch, "yell help")
    assert said(ch) == "Your throat constricts too painfully.\n"


def test_auction_question_answer_in_the_area(players, said, online):
    ch, near = players("Seller"), players("Buyer")
    online(ch, near)
    run(ch, "auction a sword")
    assert said(ch) == "You auction 'a sword'\n" and said(near) == "Seller auctions 'a sword'\n"
    run(ch, "question why")
    assert said(ch) == "You question 'why'\n" and said(near) == "Seller questions 'why'\n"
    run(ch, "answer because")
    assert said(near) == "Seller answers 'because'\n"
    run(near, "auction")
    assert said(near) == "Auction channel is now OFF.\n" and near.comm & CommFlag.NOAUCTION
    run(ch, "auction again")
    assert said(near) == ""
    near.in_room.get(near)
    _room(TEMPLE).put(near)
    run(ch, "question far")
    assert said(near) == ""  # another area


def test_globaltalk(players, said, online):
    ch, far = players("Globaler"), players("Globfar")
    far.in_room.get(far)
    _room(TEMPLE).put(far)
    online(ch, far)
    run(ch, "globaltalk hello world")
    assert said(ch) == "(GLOBAL) Globaler: hello world\n" and said(far) == "(GLOBAL) Globaler: hello world\n"
    run(far, "gl")
    assert said(far) == "Global talk channel is now OFF.\n"
    run(ch, "gl again")
    assert said(far) == ""


def test_globaltalk_tells_an_immortal_who_is_under_a_disguise(players, said, online):
    """KBK act_comm.c do_globaltalk 235-238."""
    ch, god, mortal = players("Globdisg"), players("Globgod", level=53), players("Globmort")
    online(ch, god, mortal)
    ch.true_name = ch.name
    ch.name = "the cityguard"
    run(ch, "globaltalk hi")
    assert said(god) == "(GLOBAL) the cityguard (Globdisg): hi\n"
    assert said(mortal) == "(GLOBAL) the cityguard: hi\n"
    ch.name = ch.true_name


def test_pray_reaches_the_gods(players, said, online):
    ch, god, mortal = players("Prayer", level=10), players("Hearinggod", level=53), players("Nogod", level=52)
    online(ch, god, mortal)
    run(ch, "pray save me")
    assert said(ch) == "You pray to the heavens!\n" and ch.wait == 10
    heard = said(god)
    assert heard.endswith(" : Prayer [[%d]] is PRAYing for: save me\n" % ch.in_room.vnum) and said(mortal) == ""


def test_immtalk(players, said):
    mortal, god, hero = players("Immmortal", level=40), players("Immgod", level=58), players("Immhero", level=51)
    run(mortal, "immtalk hi")
    assert said(mortal) == "Huh?\n"
    hero.act |= flags.lookup(PlrFlag, "heroimm")
    run(god, ": all hear this")
    line = said(god)
    assert line.startswith("[[IMM]] Immgod (") and line.endswith("): all hear this\n")
    assert said(hero) == line and said(mortal) == ""
    run(god, "immtalk 55 only the high")
    assert "[[55]]: only the high" in said(god) and said(hero) == ""
    run(hero, "immtalk from a hero")
    assert "[[IMM]] Immhero (" in said(god)


def test_builder_channel(players, said):
    ch, other = players("Buildone"), players("Buildtwo")
    run(ch, "builder hi")
    assert said(ch) == "Huh?\n"
    ch.comm |= flags.lookup(CommFlag, "builder")
    other.comm |= flags.lookup(CommFlag, "builder")
    run(ch, "bd new area")
    assert said(ch) == said(other) == "[[BUILDER]] Buildone: new area\n"


def test_the_cabal_channel_needs_a_cabal_and_allcabals_switches(players, said):
    ch, god = players("Cabalist"), players("Cabalgod", level=55)
    run(ch, "cb hello")
    assert said(ch) == "You aren't in a cabal.\n"  # test_cabals.py has the channel itself
    run(god, "allcabals")
    assert said(god) == "You will now hear all Cabal channels.\n" and god.comm & flags.lookup(CommFlag, "all_cabals")
    run(god, "allcabals")
    assert said(god) == "You will no longer hear all Cabal channels.\n"


def test_channels(players, said):
    ch = players("Chanone", level=10)
    ch.comm |= CommFlag.NOQUESTION
    run(ch, "channels")
    assert said(ch) == (
        "CHANNEL        STATUS\n---------------------\nauction        ON\nQ/A            OFF\n"
        "tells          ON\nglobal talk    ON\nquiet mode     OFF\n"
    )


# --- the group -----------------------------------------------------------------------


def test_group_list_join_and_alignment(players, said):
    leader, follower = players("Leader"), players("Follower")
    follower.master = leader.instance_id
    leader.hit, leader.max_hit = 50, 100
    run(leader, "group follower")
    assert said(leader) == "Follower joins your group.\n" and follower.leader == leader.instance_id
    run(leader, "group")
    text = said(leader)
    assert text == (
        "Leader's group:\n[[50 War]] Follower         100%hp 100%mana 100%mv     0 xp\n"
        "[[50 War]] Leader            50%hp 100%mana 100%mv     0 xp\n"
    )
    run(leader, "group follower")
    assert said(leader) == "You remove Follower from your group.\n"
    leader.alignment, follower.alignment = -1000, 1000
    run(leader, "group follower")
    assert said(leader) == "That person is too pure to group with you.\n"


def test_who_group_shows_whom_one_may_group_with(players, monkeypatch):
    """KBK switched it off ("Who group disabled."). It shows those that
    `group` would take (alignment; a Rager and a caster) and that are within
    the 8 levels at which a group shares its experience."""
    who = players("Grpwho", level=20)
    there = [who, players("Grpnear", level=28), players("Grpfar", level=29), players("Grpevil", level=20)]
    there.append(players("Grpmage", level=20, guild="necromancer"))
    who.alignment, there[3].alignment, there[4].alignment = 1000, -1000, 0
    who.packs["kbk"].cabal = "rager"

    class Link:
        def __init__(self, ch):
            self.character, self.original = ch, None

        def is_connected(self, state):
            return True

    monkeypatch.setattr(merc, "descriptor_list", [Link(ch) for ch in there])
    told = run(who, "who group")
    assert "Grpwho" in told and "Grpnear" in told and "Players found: 2\n" in told
    assert not any(name in told for name in ("Grpfar", "Grpevil", "Grpmage"))


def test_gtell_reaches_the_group(players, said):
    leader, member, other = players("Gleader"), players("Gmember"), players("Gother")
    member.leader = leader.instance_id
    run(member, "gtell onward")
    assert said(member) == "You tell the group 'onward'\n" and said(leader) == "Gmember tells the group 'onward'\n"
    assert said(other) == ""
    run(leader, "; ok")
    assert said(member) == "Gleader tells the group 'ok'\n"


def test_split_reads_the_second_word(players, said):
    ch, member = players("Splitter"), players("Splitee")
    member.leader = ch.instance_id
    ch.gold, member.gold = 100, 0
    run(ch, "split 30")
    assert said(ch) == "You hand out zero coins, but no one notices.\n"
    run(ch, "split gold 31")
    assert said(ch) == "You split 31 gold coins. Your share is 16 gold.\n"
    assert said(member) == "Splitter splits 31 gold coins. Your share is 15 gold.\n"
    assert (ch.gold, member.gold) == (85, 15)


def test_order_and_release(players, said):
    ch = players("Master")
    pet = spawn_mob(CITYGUARD, ch.in_room)
    pet.master, pet.leader = ch.instance_id, ch.instance_id
    pet.affected_by |= AffectFlag.CHARM
    run(ch, "order all remove sword")
    assert said(ch) == "Don't do that!\n"
    run(ch, "order cityguard bash")
    assert said(ch) == ""
    run(ch, "order cityguard sit")
    assert said(ch).endswith("Ok.\n") and pet.position == merc.POS_SITTING
    run(ch, "release cityguard")
    assert pet.instance_id not in instance.characters


# --- switches, quit and save ---------------------------------------------------------


def test_notransfer_and_evaluate(players, said):
    ch = players("Switcher")
    run(ch, "notransfer")
    assert said(ch) == "You no longer accept transfered objects.\n" and ch.act & flags.lookup(PlrFlag, "no_transfer")
    run(ch, "notransfer")
    assert said(ch) == "You now accept transfered objects.\n"
    run(ch, "evaluate")
    assert said(ch) == "You now attempt to evaluate your opponent's wounds.\n" and ch.act & flags.lookup(
        PlrFlag, "evaluation"
    )


def test_quit_needs_the_law(players, said):
    ch = players("Quitter", level=20)
    ch.in_room.get(ch)
    room = _room(3054) if not _room(3054).room_flags & RoomFlag.LAW else _room(3700)
    room.put(ch)
    run(ch, "quit")
    assert said(ch) == "You don't feel safe enough to quit here.\n" and ch.instance_id in instance.characters


def test_quit_in_a_lawful_room(players, said, monkeypatch):
    ch = players("Quitlaw", level=5)
    ch.in_room.get(ch)
    _room(TEMPLE).put(ch)
    limited = spawn_item(next(vnum for vnum, item in instance.item_templates.items() if item.packs["kbk"].limit), ch)
    saved = []
    monkeypatch.setattr(handler_pc.Pc, "save", lambda self, logout=False, force=False: saved.append(self.name))
    run(ch, "quit")
    assert "Alas, all good things must come to an end.\n" in "".join(ch.captured)
    assert saved == ["Quitlaw"] and ch.instance_id not in instance.characters
    assert limited.instance_id not in instance.items  # under level 10


@pytest.fixture
def quitter(players):
    ch = players("Quitauto", level=5)
    ch.in_room.get(ch)
    _room(TEMPLE).put(ch)
    return ch


def test_no_quit_while_the_adrenaline_runs(quitter, said, monkeypatch):
    """KBK act_comm.c 1782-1805: the arena, and the rounds after a blow
    (ch->pause). An immortal is told, and quits."""
    quitter.packs["kbk"].pause = 1
    run(quitter, "quit")
    assert (
        said(quitter) == "Your adrenaline is gushing too much to quit!\n" and quitter.instance_id in instance.characters
    )
    monkeypatch.setattr(api.pack_module("kbk/lib/sys_fight.py"), "arena_on", lambda: True)
    run(quitter, "quit")
    assert said(quitter) == "You can't quit now, the Arena is running!\n" and quitter.instance_id in instance.characters
    monkeypatch.undo()
    quitter.level = quitter.trust = merc.MAX_LEVEL
    run(quitter, "quit")
    told = "".join(quitter.captured)
    assert told.startswith("Your adrenaline is gushing") and "Alas, all good things" in told
    assert quitter.instance_id not in instance.characters


def test_an_automatic_quit_is_kbks_too(quitter, players, said):
    """KBK do_quit_new with autoq (an idler, a denied one): nothing stops it,
    a cabal's item and, under level 10, the limited things stay behind."""
    other = players("Quitseen")
    other.in_room.get(other)
    _room(TEMPLE).put(other)
    cabal = spawn_item(api.pack_module("kbk/lib/cabals_helpers.py").row("ancient").item_vnum, quitter)
    limited = spawn_item(
        next(vnum for vnum, item in instance.item_templates.items() if item.packs["kbk"].limit), quitter
    )
    quitter.packs["kbk"].pause = 5
    quitter.position = merc.POS_FIGHTING
    said(other)
    quitter.do_quit("")
    assert quitter.instance_id not in instance.characters
    assert "Quitauto has left the realm.\n" in said(other)
    assert cabal.instance_id not in instance.items and limited.instance_id not in instance.items


def test_save(players, said, monkeypatch):
    ch = players("Saver")
    saved = []
    monkeypatch.setattr(handler_pc.Pc, "save", lambda self, logout=False, force=False: saved.append(self.name))
    run(ch, "save")
    assert said(ch) == "Saving. Remember that KBK has automatic saving.\n" and saved == ["Saver"]
    assert ch.wait == merc.PULSE_VIOLENCE


# --- the healer ----------------------------------------------------------------------


def test_the_healer(players, said, monkeypatch):
    ch = players("Patient")
    healer = spawn_mob(HEALER, ch.in_room)
    run(ch, "heal")
    text = said(ch)
    assert (
        "I offer you the following supplications: " in text
        and "  Restoration :  Restoration            700 gold\n" in text
    )
    ch.gold = 10
    run(ch, "heal light")
    assert "I'm afraid you don't have enough gold for that." in said(ch)
    ch.gold, ch.mana, ch.max_mana = 1000, 10, 1000
    pin_range(monkeypatch, lambda a, b: a)
    run(ch, "heal mana")
    assert said(ch).endswith("A warm glow passes through you.\n")
    assert ch.gold == 600 and ch.mana == 10 + 4 + healer.level // 3
    ch.hit, ch.max_hit = 10, 1000
    run(ch, "heal light")
    assert ch.gold == 550 and ch.hit > 10
    run(ch, "heal nothing")
    assert "I don't offer that blessing." in said(ch)
    if not getattr(const.skill_table.get("restoration"), "spell_fun", None):
        run(ch, "heal restoration")
        assert "that spell is not here" in said(ch) and ch.gold == 550
    healer.extract(True)


def test_a_cabals_healer_turns_one_away(players, said):
    ch = players("Intruder")
    healer = spawn_mob(CABAL_HEALER, ch.in_room)
    run(ch, "heal")
    assert "I do not heal intruders in my cabal!" in said(ch)
    healer.extract(True)


# --- unread and rename ---------------------------------------------------------------


def test_unread(players, said, monkeypatch):
    ch = players("Reader")
    monkeypatch.setitem(notes.boards, notes.NOTE_NOTE, [])
    monkeypatch.setitem(notes.boards, notes.NOTE_CHANGES, [])
    run(ch, "unread")
    assert said(ch) == "You have no unread notes.\n"
    for to in ("all", "reader", "nobody"):
        notes.boards[notes.NOTE_NOTE].append(notes.Note(notes.NOTE_NOTE, sender="Writer", to_list=to, date_stamp=10))
    notes.boards[notes.NOTE_CHANGES].append(notes.Note(notes.NOTE_CHANGES, sender="Imm", to_list="all", date_stamp=10))
    run(ch, "unread")
    assert said(ch) == "\nYou have 2 new notes waiting.\n\nThere is 1 change waiting to be read.\n"


def test_rename(players, said, online, monkeypatch, tmp_path):
    god, victim = players("Renamer", level=60), players("Oldname")
    monkeypatch.setattr("rom24.settings.PLAYER_DIR", str(tmp_path))
    online(god, victim)
    run(god, "renam")
    assert "type rename in full" in said(god)
    run(god, "rename oldname")
    assert said(god) == "Rename to what new name?\n"
    run(god, "rename oldname x1")
    assert said(god) == "That new name is illegal..\n"
    victim.save(force=True)
    assert os.path.isdir(handler_pc.pfile_dir("Oldname"))
    run(god, "rename oldname newname")
    assert said(god) == "Character renamed.\n" and victim.name == "Newname"
    assert said(victim) == "Renamer has renamed you to Newname!\n"
    assert os.path.isdir(handler_pc.pfile_dir("Newname")) and not os.path.isdir(handler_pc.pfile_dir("Oldname"))


def test_an_immortals_tell_finds_one_by_its_own_name(players, said):
    """KBK act_comm.c do_tell 1121: by original_name for an immortal, by the
    name it shows for a mortal."""
    from rom24 import api

    god, mortal, other = players("Tellgod", level=60), players("Tellmort"), players("Tellcloak")
    api.pack_module("kbk/lib/state.py").cloak(other)
    run(god, "tell tellcloak hello")
    assert said(god) == "You tell Tellcloak 'hello'\n"
    run(mortal, "tell tellcloak hello")
    assert said(mortal) == "They aren't here.\n"
    run(god, "tell cloaked hello")
    assert said(god) == "They aren't here.\n"
