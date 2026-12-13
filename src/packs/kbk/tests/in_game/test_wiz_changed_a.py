"""KBK's versions of stock's immortal commands, part one
(commands/wiz_changed_a.py): sockets, outfit, advance, afk, deny, flag,
reboo, reboot, shutdown, set, force and load."""

import os

import pytest
from helpers import run, spawn_item, spawn_mob

from rom24 import api, comm, const, instance, merc, nanny, settings
from rom24.flags import AffectFlag, CommFlag, OffFlag, PlrFlag

CITYGUARD, SWORD = 3060, 3022


def kstate():
    return api.pack_module("kbk/lib/state.py")


class _Desc:
    """A playing connection for sockets and reboot."""

    def __init__(self, character):
        self.character = character
        self.original = None
        self.fileno = 7
        self.address = "10.0.0.9"
        self.host = "far.away"

    def is_connected(self, state):
        return state == nanny.con_playing

    def send(self, text):
        self.character.captured.append(text)


@pytest.fixture
def glog(monkeypatch, tmp_path):
    monkeypatch.setattr(settings, "SYSTEM_DIR", str(tmp_path))
    return tmp_path / "glog.txt"


def test_sockets_hides_the_address_below_60_and_is_for_59(players, said, monkeypatch):
    imm = players("Sockimm", level=60)
    bob = players("Sockbob", level=10)
    monkeypatch.setattr(merc, "descriptor_list", [_Desc(bob)])
    race = const.pc_race_table["human"].who_name
    guild = const.guild_table["warrior"].who_name
    imm.trust = imm.level = 59
    run(imm, "sockets")
    assert said(imm) == "[  7            Playing    0 %5s %s] unknown         Sockbob@unknown\nTotal of 1 user online.\n" % (
        race,
        guild,
    )
    imm.trust = imm.level = 58
    assert run(imm, "sockets") == "Huh?\n"


def test_sockets_line_at_level_60(players, said, monkeypatch):
    imm = players("Sockimp", level=60)
    bob = players("Sockann", level=10)
    monkeypatch.setattr(merc, "descriptor_list", [_Desc(bob)])
    race = const.pc_race_table["human"].who_name
    guild = const.guild_table["warrior"].who_name
    assert run(imm, "sockets") == "[  7            Playing    0 %5s %s] 10.0.0.9        Sockann@far.away\nTotal of 1 user online.\n" % (
        race,
        guild,
    )
    assert run(imm, "sockets nobody") == "No one by that name is connected.\n"


def test_outfit_dresses_any_level_and_waits_80_hours(players, said):
    ch = players("Outfitter", level=45)  # the engine's wear asks for the newbie armor's level (see do_outfit)
    run(ch, "outfit")
    out = said(ch)
    assert out.startswith("You wear a rusted newbie breastplate on your torso.\n")
    assert out.endswith(
        "You have been equipped by the gods.\n"
        "You may buy weapons and instruments one south and one up from the recall pit in Midgaard.\n"
    )
    assert ch.get_eq("body").vnum == 1210
    assert ch.get_eq("collar").vnum == 1213
    assert ch.get_eq("off_hand").vnum == 1220
    carried = sorted(instance.items[i].vnum for i in ch.inventory if instance.items[i].equipped_to is None)
    assert carried == [1205, 1222]
    paf = next(paf for paf in ch.affected if paf.type == "outfit")
    assert paf.duration == 80 and paf.bitvector == AffectFlag.INFRARED
    assert kstate().affect(paf).affect_list_msg == "grants newbie gear"
    assert kstate().affect(paf).aftype == kstate().AFT_SKILL
    assert run(ch, "outfit") == "You cannot yet reequip yourself.\n"


def test_advance_down_starts_again_with_kbks_numbers(players, said):
    imm = players("Advimm", level=60)
    bob = players("Advbob", level=20)
    bob.practice = bob.train = 7
    bob.trust = 0
    run(imm, "advance Advbob 5")
    assert said(imm) == "You lower their level!\n"
    told = said(bob)
    assert told.startswith("**** OOOOHHHHHHHHHH  NNNNOOOO ****\n") and told.endswith("You are now level 5.\n")
    assert bob.level == 5 and bob.perm_hit >= 10
    assert kstate().char(bob).exp_total == 1
    per_level = api.pack_module("kbk/hooks/experience.py").per_level("human", "warrior", 5)
    assert bob.exp == per_level * 5
    run(imm, "advance Advbob 7")
    assert said(imm) == "You raise their level!\n"
    assert said(bob).startswith("**** OOOOHHHHHHHHHH  YYYYEEEESSS ****\n")
    assert run(imm, "advance Advbob 61") == "Level must be 1 to 60.\n"


def test_afk_is_for_immortals_and_tells_wiznet(players, said):
    imm = players("Afkimm", level=52)
    run(imm, "afk")
    assert said(imm) == "AFK set.\n" and imm.comm & CommFlag.AFK
    out = run(imm, "afk")
    assert out.startswith("AFK removed.\n") and not imm.comm & CommFlag.AFK
    mortal = players("Afkmortal", level=51)
    assert run(mortal, "afk") == "Huh?\n"


def test_deny_writes_history_and_keeps_the_file_among_the_dead(players, said):
    imm = players("Denyimm", level=60)
    bob = players("Denybob", level=10)
    bob.save(force=True)
    run(imm, "deny Denybob")
    assert said(imm).startswith("OK.\n")
    assert bob.instance_id not in instance.characters
    dead = os.path.join(settings.PLAYER_DIR, "dead", "Denybob")
    assert os.path.isdir(dead)
    with open(os.path.join(dead, "player.json"), encoding="utf-8") as fp:
        text = fp.read()
    assert "AUTO: Denied by Denyimm." in text and "Added by AUTO" in text


def test_flag_reads_a_fourth_word_and_tells_each_change(players, said):
    imm = players("Flagimm", level=60)
    bob = players("Flagbob", level=10)
    # "+" is the fourth word, which KBK drops: holylight toggles.
    run(imm, "flag char Flagbob plr + holylight")
    assert said(imm) == "You set that flag.\n" and bob.act & PlrFlag.HOLYLIGHT
    run(imm, "flag char Flagbob plr x - holylight")
    assert said(imm) == "You removed that flag.\n" and not bob.act & PlrFlag.HOLYLIGHT
    assert run(imm, "flag char Flagbob aff x sanctuary") == "That's not an acceptable flag.\n"
    assert run(imm, "flag char Flagbob off x bash") == "OFF can't be set on PCs.\n"
    said(imm)
    run(imm, "flag char Flagbob plr x = nosummon")
    assert said(imm) == "You set that flag.\n"
    assert bob.act & PlrFlag.NPC == 0 and bob.act & PlrFlag.NOSUMMON


def test_flag_sets_a_mobs_off_flags_and_an_objects_restricts(players, said):
    imm = players("Flagger", level=60)
    guard = spawn_mob(CITYGUARD, imm.in_room)
    try:
        guard.off_flags &= ~OffFlag.BASH
        run(imm, "flag mob cityguard off x + bash")
        assert said(imm) == "You set that flag.\n" and guard.off_flags & OffFlag.BASH
    finally:
        guard.extract(True)
    sword = spawn_item(SWORD, imm)
    sword.packs["kbk"].restrict = []
    run(imm, "flag obj sword restricts x + human_only AP_only")
    assert said(imm) == "You set that flag.\nYou set that flag.\n"
    assert sword.packs["kbk"].restrict == ["human", "anti_paladin"]
    assert run(imm, "flag obj sword weaponflags x + flaming") == "You set that flag.\n"
    assert run(imm, "flag obj sword extra x + glow") == "That's not an acceptable flag.\n"
    assert run(imm, "flag thing sword wear x take").startswith("Syntax:\n  flag mob")


def test_reboo_and_reboot(players, said, monkeypatch):
    imm = players("Rebootimm", level=60)
    assert run(imm, "reboo") == (
        "If you want to REBOOT, spell it out.\nUse: 'reboot nosave',if you don't want players saved at reboot.\n"
    )
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    closed = []
    monkeypatch.setattr(comm, "close_socket", lambda d: closed.append(d))
    desc = _Desc(imm)
    monkeypatch.setattr(merc, "descriptor_list", [desc])
    imm.affected_by = AffectFlag(0)
    out = run(imm, "reboot nosave")
    assert "Rebooting now!" in out
    assert comm.done is True and comm.shutdown_reason == "reboot by Rebootimm"
    assert closed == [desc]


def test_shutdown_says_shutting_down(players, said, monkeypatch, tmp_path):
    imm = players("Shutimm", level=60)
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    monkeypatch.setattr(comm, "close_socket", lambda d: None)
    monkeypatch.setattr(merc, "descriptor_list", [_Desc(imm)])
    monkeypatch.setattr(settings, "SHUTDOWN_FILE", str(tmp_path / "shutdown.txt"))
    assert "Shutting down now!" in run(imm, "shutdown")
    assert (tmp_path / "shutdown.txt").read_text().endswith("Shutimm: Shutting down now!\n")
    assert comm.done is True


def test_set_and_load_go_in_the_gods_log(players, said, glog):
    imm = players("Setimm", level=60)
    assert run(imm, "set").startswith("Syntax:\n  set mob/char   <name> <field> <value>\n")
    run(imm, "load obj 3022")
    assert glog.read_text() == "SET: Setimm is setting .\nLOAD: Setimm is loading obj 3022.\n"
    assert any(instance.items[i].vnum == SWORD for i in imm.inventory)


def test_force_refuses_a_mobs_command(players, said):
    imm = players("Forceimm", level=60)
    players("Forcebob", level=10)
    assert run(imm, "force Forcebob mob echo hi") == "That will NOT be done.\n"
    assert run(imm, "force Forcebob delete") == "That will NOT be done.\n"
    assert run(imm, "force Forcebob mobile") != "That will NOT be done.\n"
