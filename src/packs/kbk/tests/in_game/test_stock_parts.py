"""KBK's commands that run stock's with a part of their own before or after
it, or with an answer of KBK's to a hook (hooks/commands.py)."""

import os

import pytest
from helpers import _room, run, spawn_item, spawn_mob

from rom24 import api, const, handler_game, hooks, instance, merc, nanny, settings
from rom24.flags import PlrFlag, RoomFlag

SWORD, CITYGUARD = 3022, 3060


def kstate():
    return api.pack_module("kbk/lib/state.py")


@pytest.fixture
def imm(players):
    return players("Partimm", level=60)


def test_weather_tells_the_moon(players, monkeypatch):
    ch = players("Skyward")
    monkeypatch.setattr(ch.in_room, "room_flags", ch.in_room.room_flags | RoomFlag.INDOORS)
    assert run(ch, "weather") == "You can't see the weather indoors.\n"
    monkeypatch.setattr(ch.in_room, "room_flags", ch.in_room.room_flags & ~RoomFlag.INDOORS)
    monkeypatch.setattr(handler_game.time_info, "day", 14)
    assert run(ch, "weather").endswith("A full moon will be in the night sky.\n")
    monkeypatch.setattr(handler_game.time_info, "day", 33)
    assert run(ch, "weather").startswith("The sky is ") and "moon" not in run(ch, "weather")


def test_a_mob_has_no_description_to_write(players):
    guard = spawn_mob(CITYGUARD, _room(3001))
    before = guard.description
    try:
        guard.do_description("tall")
        assert guard.description == before
    finally:
        guard.extract(True)
    ch = players("Writer")
    assert run(ch, "description Tall.") == "Your description is:\nTall.\n"


def test_set_and_load_are_in_the_gods_log(imm, monkeypatch, tmp_path):
    monkeypatch.setattr(settings, "SYSTEM_DIR", str(tmp_path))
    assert run(imm, "set").startswith("Syntax:\n  set mob/char   <name>")
    assert run(imm, "set nothing 5").startswith("Syntax:\n  set mob/char   <name>")
    run(imm, "set char partimm gold 5")
    assert imm.gold == 5
    assert run(imm, "load thing") == "Syntax:\n  load mob <vnum>\n  load obj <vnum> <level>\n"
    run(imm, "load obj %d" % SWORD)
    assert [instance.items[number].vnum for number in imm.inventory] == [SWORD]
    assert (tmp_path / "glog.txt").read_text() == (
        "SET: Partimm is setting .\nSET: Partimm is setting nothing 5.\nSET: Partimm is setting .\n"
        "SET: Partimm is setting char partimm gold 5.\n"
        "LOAD: Partimm is loading thing.\nLOAD: Partimm is loading .\nLOAD: Partimm is loading obj 3022.\n"
    )


def test_deny_writes_history_and_puts_the_file_among_the_dead(imm, players, monkeypatch, tmp_path):
    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path))
    high = players("Highone", level=60)
    assert run(imm, "deny highone") == "You failed.\n" and not high.act & PlrFlag.DENY
    assert run(imm, "deny") == "Deny whom?\n"
    low = players("Lowone")
    kstate().char(low).pause = 5
    assert run(imm, "deny lowone").startswith("OK.\n")
    assert "You are denied access!\n" in low.captured
    assert kstate().char(low).pause == 0
    assert "AUTO: Denied by Partimm.\n" in kstate().char(low).history
    assert low.instance_id not in instance.characters
    kept = tmp_path / "dead" / "Lowone"
    assert kept.is_dir() and not os.path.exists(tmp_path / "l" / "Lowone")


def test_peace_makes_a_mob_forget(imm):
    guard = spawn_mob(CITYGUARD, imm.in_room)
    kstate().char(guard).last_fought = imm.instance_id
    try:
        assert run(imm, "peace") == "Ok.\n"
        assert not kstate().char(guard).last_fought
    finally:
        guard.extract(True)


def test_wiznet_s_is_status(imm):
    assert run(imm, "wiznet s").startswith("Wiznet status:\n")
    assert run(imm, "wiznet sh").startswith("Wiznet options available to you are:\n\n[[52]] on ")


def test_a_rager_uses_no_magic_items(players):
    ch = players("Ragepart")
    kstate().char(ch).cabal = "rager"
    for command, what in (("zap", "wands"), ("quaff", "potions"), ("recite", "scrolls")):
        assert run(ch, command) == "You are a Rager, you don't use such things as %s!\n" % what
    ch.raw_equip(spawn_item(SWORD, ch), "held")
    assert run(ch, "brandish") == "You are a Rager, you don't use such things as staves!\n"
    ch.position = merc.POS_SLEEPING  # what one asleep is told comes first
    assert run(ch, "zap") == "In your dreams, or what?\n"
    ch.position = merc.POS_STANDING
    ch.affect_add(api.pack_module("kbk/lib/sys_handler.py").init_affect("timestop", 50, 1))
    assert run(ch, "zap").startswith("Time has frozen for you")  # the affects' refusals come before


def test_transfer_all_tells_of_each_too_high(imm, players, monkeypatch):
    class Playing:
        def __init__(self, ch):
            self.character = ch

        def is_connected(self, state):
            return state is nanny.con_playing

    low, high = players("Trlow"), players("Trhigh", level=60)
    low.in_room.get(low)
    _room(3005).put(low)
    monkeypatch.setattr(merc, "descriptor_list", [Playing(ch) for ch in (imm, high, low)])
    assert run(imm, "transfer all") == (
        "They are too high for you to mess with.\nTrlow arrives from a puff of smoke.\nOk.\n"
    )
    assert low.in_room is imm.in_room
    assert run(imm, "transfer partimm") == "They are too high for you to mess with.\n"


def test_what_is_not_ordered(players):
    ch = players("Orderer")
    assert run(ch, "order all remove sword") == "Don't do that!\n"
    assert run(ch, "order all mob kill") == "That will NOT be done.\n" == run(ch, "order all delete me")
    assert run(ch, "order all bash") == "" and run(ch, "order all") == "Order whom to do what?\n"
    assert run(ch, "order all smile") == "You have no followers here.\n"


def _affect(ch, name):
    ch.affect_add(api.pack_module("kbk/lib/sys_handler.py").init_affect(name, 50, 5))


def test_who_cannot_wake(players):
    ch, other = players("Sleeper"), players("Wakerone")
    _affect(ch, "pummel")
    ch.position = merc.POS_SLEEPING
    for command in ("stand", "rest", "sit"):
        assert run(ch, command) == "You can't wake up!\n" and ch.position == merc.POS_SLEEPING
    _affect(other, "blackjack")  # KBK asks of the waker
    ch.sex = merc.SEX_MALE
    assert run(other, "wake sleeper") == "You can't wake him!\n"
    other.affect_strip("blackjack")
    ch.captured.clear()
    run(other, "wake sleeper")
    assert "".join(ch.captured) == "Wakerone wakes you.\nYou can't wake up!\n"


def test_no_one_gets_up_out_of_the_sleep_spell(players):
    """KBK act_move.c do_stand 1490, do_rest 1622, do_sit 1772: AFF_SLEEP."""
    from rom24.flags import AffectFlag

    ch = players("Sleepspell")
    ch.affect_add(handler_game.AFFECT_DATA(type="sleep", duration=5, level=50, bitvector=AffectFlag.SLEEP))
    ch.position = merc.POS_SLEEPING
    for command in ("stand", "rest", "sit", "wake"):
        assert run(ch, command) == "You can't wake up!\n" and ch.position == merc.POS_SLEEPING


def test_the_libram_finds_a_spell_by_its_start(players, monkeypatch):
    """KBK act_obj.c recite_libram_conjuration asks skill_lookup, which takes
    a prefix: "cure blind", "charm" and "invis" are spells too."""
    from rom24 import api, game_utils

    lib = api.pack_module("kbk/areas/legion/progs2.py")
    ch = players("Libramist")
    scroll = spawn_item(lib.LIBRAM, ch)
    for word, name in (("cure blind", "cure blindness"), ("charm", "charm person"), ("invis", "invisibility")):
        monkeypatch.setattr(
            game_utils,
            "number_range",
            lambda low, high, at=lib._LIBRAM.index(word): at if (low, high) == (0, 53) else low,
        )
        monkeypatch.setattr(game_utils, "number_percent", lambda: 50)
        ch.learned["scrolls"] = 0
        run(ch, "recite %s" % scroll.name.split()[0])
        assert scroll.value[1] == name
    scroll.extract()


def test_the_emperors_throne_burns_another(players, monkeypatch):
    hurt = []
    monkeypatch.setattr("rom24.fight.damage", lambda ch, victim, dam, *rest: hurt.append((ch, victim, dam)))
    ch = players("Pretender", level=50)
    throne = spawn_item(8102, ch.in_room)
    try:
        for command in ("rest", "sit", "sleep"):
            run(ch, command + " throne")
            assert hurt.pop() == (ch, ch, 10000) and not ch.on and ch.position == merc.POS_STANDING
        kstate().char(ch).empire = api.pack_module("kbk/lib/cabals_helpers.py").EMPIRE_EMPEROR
        run(ch, "rest throne")
        assert hurt == [] and ch.on == throne.instance_id
    finally:
        throne.extract()


def test_graeliks_throne_is_his(players):
    ch = players("Graelik")
    throne = spawn_item(27, ch.in_room)
    try:
        assert run(ch, "sit throne") == "You sit on %s and rest.\n" % throne.short_descr
        ch.position = merc.POS_SLEEPING
        assert run(ch, "sit throne") == ""  # KBK's act does not reach one asleep
        assert ch.position == merc.POS_SITTING and ch.on == throne.instance_id
        assert run(ch, "sit") == "You are already sitting down.\n"
    finally:
        throne.extract()


def test_the_price_of_a_spell(players, monkeypatch):
    """KBK magic.c do_cast 532-575, commune.c 225-298: the one price, and what
    the rings and a garbled prayer change."""
    ch = players("Pricer", guild="channeler")
    armor = const.skill_table["armor"]
    monkeypatch.setattr(ch, "stat", lambda which: 25)
    least = armor.min_mana
    assert hooks.mana_cost(ch, armor) == 43 * least // 50
    cast = api.pack_module("kbk/commands/spells_magicA.py")._mana
    commune = api.pack_module("kbk/commands/spells_more_commune.py")._mana
    assert cast(ch, armor) == commune(ch, armor) == hooks.mana_cost(ch, armor)
    _affect(ch, "garble")
    assert commune(ch, armor) == 43 * 2 * least // 50 and cast(ch, armor) == 43 * least // 50
    monkeypatch.setattr(ch, "level", ch.guild.level_of(armor) - 2)
    assert hooks.mana_cost(ch, armor) == 43 and commune(ch, armor) == 50  # KBK cuts no prayer's 50


def test_recall_is_to_ones_hometown(players):
    towns = api.pack_module("kbk/lib/creation_helpers.py").HOMETOWNS
    ch = players("Townie")
    kstate().char(ch).hometown = 1
    assert hooks.recall_room(ch) == towns[1].recall and kstate().recall_room(ch).vnum == towns[1].recall
    kstate().char(ch).hometown = len(towns)
    assert hooks.recall_room(ch) == merc.ROOM_VNUM_TEMPLE


def test_kill_is_of_mobs_and_steals_a_kill(players):
    """KBK fight.c do_kill 5637-5686: a player must be murdered (oneself
    too), and any mob may be killed, whoever fights it."""
    ch, other = players("Killer"), players("Firstone")
    assert run(ch, "kill firstone") == "You must MURDER a player.\n" == run(ch, "kill killer")
    assert run(ch, "murde firstone") == "If you want to MURDER, spell it out.\n"
    guard = spawn_mob(CITYGUARD, ch.in_room)
    guard.hit = guard.max_hit = 30000
    try:
        guard.fighting = other
        run(ch, "kill cityguard")
        assert ch.fighting is guard
    finally:
        ch.fighting = guard.fighting = other.fighting = None
        guard.extract(True)


def test_potions_and_scrolls_wait_for_the_end_of_a_fight(players):
    """KBK act_obj.c do_quaff 2199-2207, do_recite 2302: not in a fight; a
    potion asks no level, and takes a round."""
    ch, other = players("Drinker", level=5), players("Foe")
    potion = spawn_item(200, ch)  # of level 50
    ch.fighting = other
    assert run(ch, "quaff elixir") == "You're too busy fighting to quaff.\n"
    ch.fighting = None
    run(ch, "quaff elixir")
    assert potion.instance_id not in instance.items and ch.wait == merc.PULSE_VIOLENCE
    (elixir,) = [paf for paf in ch.affected if paf.type == "lich elixir affect"]
    assert (elixir.level, elixir.modifier) == (59, 8)


def test_a_rager_may_brandish_what_answers_for_itself(players):
    """KBK act_obj.c do_brandish 2368-2388: the sceptre and the horn come
    before the Rager's refusal."""
    ch = players("Ragehorn")
    kstate().char(ch).cabal = "rager"
    horn = spawn_item(13739, ch)
    horn.value[1] = 2
    ch.raw_equip(horn, "held")
    assert "blow a resounding call but nothing happens" in run(ch, "brandish") and horn.value[1] == 1


def test_the_libram_writes_itself_new_spells(players, monkeypatch):
    ch = players("Librarian")
    libram = spawn_item(29806, ch)
    cast = []
    monkeypatch.setattr("rom24.handler_magic.obj_cast_spell", lambda *spell: cast.append(spell))
    monkeypatch.setattr("rom24.game_utils.number_percent", lambda: 10)
    sword = spawn_item(SWORD, ch)
    run(ch, "recite libram sword")
    assert [spell[2:] for spell in cast] == [(ch, None, sword)] * 3
    assert libram.in_living is ch and 44 <= libram.value[0] <= 56 and libram.value[1]
    monkeypatch.setattr("rom24.game_utils.number_percent", lambda: 100)
    cast.clear()
    assert "You mispronounce a syllable.\n" in run(ch, "recite libram") and cast == [] and libram.in_living is ch
