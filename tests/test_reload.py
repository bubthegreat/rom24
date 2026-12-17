"""A pack's new version goes into the running game whole, or not at all."""

import json
import os
import shutil

import pytest
from helpers import _room, make_pc, run, spawn_item, spawn_mob

from rom24 import const, hooks, instance, interp, loading, merc, packs, registry, reload, sections, settings
from rom24.reload import ReloadError

CITYGUARD = 3060
BAG = 3032
COMMAND = """
from rom24 import api

@api.command("{name}", pos=api.POS_DEAD)
def do_{name}(ctx):
    ctx.send("{said}")
"""
SECTION = """
from rom24 import api

@api.section("player", "zzpack")
@api.section("mob", "zzpack")
@api.section("object", "zzpack")
class Deeds(api.Section):
    {fields}
    def told(self):
        return "{said} %d" % self.count
"""


@pytest.fixture
def pack(booted_world, tmp_path, monkeypatch):
    """pack(files): write the files of the pack zzpack (None: take one away),
    which is on next to core."""
    (tmp_path / "core").symlink_to(os.path.join(settings.PACKS_DIR, "core"))
    monkeypatch.setattr(settings, "PACKS_DIR", str(tmp_path))
    monkeypatch.setattr(settings, "PACKS", ["zzpack"])
    monkeypatch.setattr(packs, "running", ["core", "zzpack"])
    monkeypatch.setattr(loading, "report", loading.Report())
    folder = tmp_path / "zzpack"
    (folder / "code").mkdir(parents=True)
    manifest = {"name": "zzpack", "version": "1", "depends": ["core"], "code_dirs": ["code"]}
    (folder / "pack.json").write_text(json.dumps(manifest))

    def write(files):
        for path, text in files.items():
            if text is None:
                (folder / path).unlink()
            else:
                (folder / path).write_text(text if isinstance(text, str) else json.dumps(text))

    yield write
    shutil.rmtree(folder / "code")
    (folder / "code").mkdir()
    for table in folder.glob("*_table.json"):
        table.unlink()
    reload.reload("zzpack")


@pytest.fixture
def events(booted_world):
    told = []

    @hooks.hook(hooks.reload_finished)
    def finished(target):
        told.append(target)

    @hooks.hook(hooks.reload_failed)
    def failed(target, error):
        told.append((target, error))

    yield told
    for point in (finished, failed):
        hooks.HOOKS._put(("reload_" + point.__name__, "the engine", point.__name__), [])


def test_new_changed_and_gone(pack, events):
    pack({"code/a.py": COMMAND.format(name="zzone", said="one"), "code/b.py": COMMAND.format(name="zztwo", said="two")})
    assert reload.reload("zzpack") == "zzpack: command 2, command function 2"
    ch = make_pc(name="Reloader")
    order = list(interp.cmd_table)
    assert (run(ch, "zzone"), run(ch, "zztwo")) == ("one\n", "two\n")
    pack(
        {
            "code/a.py": COMMAND.format(name="zzone", said="uno"),
            "code/b.py": None,
            "code/c.py": COMMAND.format(name="zzthree", said="three"),
        }
    )
    assert reload.reload("zzpack") == "zzpack: command 2, command function 2"
    assert run(ch, "zzone") == "uno\n"
    assert run(ch, "zztwo") == "Huh?\n"
    assert run(ch, "zzthree") == "three\n"
    assert list(interp.cmd_table) == [name for name in order if name != "zztwo"] + ["zzthree"]
    assert events == ["zzpack", "zzpack"]
    ch.extract(True)


def test_one_bad_file_changes_nothing(pack, events, discord):
    pack({"code/a.py": COMMAND.format(name="zzone", said="one")})
    reload.reload("zzpack")
    before = (list(interp.cmd_table.items()), registry.sources())
    for bad, why in (
        ("import nothing_like_it\n", "ModuleNotFoundError: No module named"),
        ("def (:\n", "invalid syntax"),
    ):
        pack({"code/a.py": COMMAND.format(name="zzother", said="new"), "code/z.py": bad})
        with pytest.raises(ReloadError, match=why):
            reload.reload("zzpack")
        assert (list(interp.cmd_table.items()), registry.sources()) == before
    assert [target for target, _error in events[1:]] == ["zzpack", "zzpack"]
    assert discord.drain() == []


def test_a_wrong_row_takes_the_code_back(pack):
    elf = dict(const.race_table["elf"].model_dump(mode="json"))
    pack({"code/a.py": COMMAND.format(name="zzone", said="one")})
    reload.reload("zzpack")
    races = dict(const.race_table)
    pack(
        {
            "code/a.py": COMMAND.format(name="zzone", said="uno"),
            "race_table.json": {"zzkin": {**elf, "name": "zzkin", "points": "many"}},
        }
    )
    with pytest.raises(ReloadError, match="row 'zzkin', field 'points'"):
        reload.reload("zzpack")
    ch = make_pc(name="Reloadrow")
    assert run(ch, "zzone") == "one\n"
    assert dict(const.race_table) == races and "zzkin" not in const.pc_race_table
    ch.extract(True)


def test_a_race_gains_a_field_in_its_class_and_its_row(pack):
    code = "from rom24 import api\n@api.race('zzkin')\nclass Kin(api.PcRace):\n    %s\n"
    row = {**const.race_table["elf"].model_dump(mode="json"), "name": "zzkin"}
    pack({"code/kin.py": code % "def stat_cap(self, stat, prime): return 9", "race_table.json": {"zzkin": row}})
    reload.reload("zzpack")
    ch = make_pc(name="Reloadkin", race="zzkin")
    assert ch.stat(merc.STAT_STR) == 9
    pack(
        {
            "code/kin.py": code % "claws: int\n    def stat_cap(self, stat, prime): return self.claws",
            "race_table.json": {"zzkin": {**row, "claws": 12}},
        }
    )
    reload.reload("zzpack")
    assert ch.race.claws == 12 and ch.stat(merc.STAT_STR) == 12
    ch.extract(True)


def test_live_things_keep_their_pack_data(pack, monkeypatch):
    pack({"code/deeds.py": SECTION.format(fields="count: int = 0", said="old")})
    reload.reload("zzpack")
    ch = make_pc(name="Reloadsec")
    mob, bag = spawn_mob(CITYGUARD, _room(merc.ROOM_VNUM_SCHOOL)), spawn_item(BAG, ch)
    for number, thing in enumerate((ch, mob, bag), 1):
        thing.packs["zzpack"].count = number
    ch.packs["off"] = {"kept": [1]}
    pack({"code/deeds.py": SECTION.format(fields="count: int = 0\n    more: list[str] = ['x']", said="new")})
    reload.reload("zzpack")
    assert [thing.packs["zzpack"].told() for thing in (ch, mob, bag)] == ["new 1", "new 2", "new 3"]
    assert ch.packs["zzpack"].more == ["x"] and ch.packs["off"] == {"kept": [1]}
    assert type(instance.npc_templates[CITYGUARD].packs["zzpack"]) is type(ch.packs["zzpack"])

    # A class that cannot read what is there: the old one stays.
    pack({"code/deeds.py": SECTION.format(fields="count: str = ''", said="bad")})
    with pytest.raises(ReloadError, match="Reloadsec.* cannot keep its data: section 'zzpack', field 'count'"):
        reload.reload("zzpack")
    assert ch.packs["zzpack"].told() == "new 1"
    assert type(ch.packs["zzpack"]) is sections.SECTIONS.table["player", "zzpack"]
    for thing in (mob, bag, ch):
        thing.extract(True) if thing is not bag else thing.extract()


def test_a_file_that_failed_at_boot_is_mended(pack, discord):
    pack({"code/a.py": "import nothing_like_it\n"})
    packs.load_code(packs.code_files(packs.active()[-1]))
    assert list(loading.report.failed) == ["zzpack/code/a.py"]
    assert len(discord.drain()) == 1
    with pytest.raises(ReloadError):
        reload.reload("zzpack")
    assert list(loading.report.failed) == ["zzpack/code/a.py"]
    pack({"code/a.py": COMMAND.format(name="zzone", said="one")})
    reload.reload("zzpack")
    assert loading.report.failed == {}


def test_a_flag_keeps_its_bit(pack, monkeypatch):
    from rom24 import flags

    monkeypatch.setattr(flags, "_names", {family: dict(held) for family, held in flags._names.items()})
    flag = "from rom24 import api\nMARK = api.flag(api.PlrFlag, 'zzmark', 1 << %d)\n"
    pack({"code/flag.py": flag % 41})
    reload.reload("zzpack")
    reload.reload("zzpack")  # the same flag again
    pack({"code/flag.py": flag % 42})
    with pytest.raises(ReloadError, match="zzmark"):
        reload.reload("zzpack")


def test_a_flag_of_a_file_that_failed_is_gone(pack):
    from rom24 import flags

    flag = "from rom24 import api\nMARK = api.flag(api.PlrFlag, 'zzmark', 1 << %d)\n%s\n"
    pack({"code/flag.py": flag % (41, "1 / 0")})
    with pytest.raises(ReloadError):
        reload.reload("zzpack")
    assert "zzmark" not in flags.names(flags.PlrFlag)
    pack({"code/flag.py": flag % (42, "")})
    reload.reload("zzpack")
    assert flags.names(flags.PlrFlag)["zzmark"] == 1 << 42


def test_spells_that_a_pack_hid_stay_hidden(pack, tmp_path, discord):
    """The old version stays: also when the reload that fails is core's."""
    path = tmp_path / "zzpack" / "pack.json"
    manifest = json.loads(path.read_text())
    path.write_text(json.dumps({**manifest, "replaces": ["skills"]}))
    pack({"skill_order.json": ["sword", "armor"]})
    reload.reload("zzpack")
    assert list(const.skill_table) == ["sword", "armor"]
    pack({"race_table.json": {"elf": {}}})
    with pytest.raises(ReloadError, match="key 'elf' defined by both"):
        reload.reload("core")
    assert list(const.skill_table) == ["sword", "armor"]
    pack({"race_table.json": {}})
    reload.reload("core")
    assert list(const.skill_table) == ["sword", "armor"]
    path.write_text(json.dumps(manifest))
    pack({"skill_order.json": None})


@pytest.mark.parametrize("what, table, field", [("race", "race_table", "_race"), ("class", "guild_table", "_guild")])
def test_a_class_or_a_race_in_use_cannot_go(pack, what, table, field):
    row = getattr(const, table)["elf" if what == "race" else "mage"].model_dump(mode="json")
    pack({table + ".json": {"zzkin": {**row, "name": "zzkin"}}})
    reload.reload("zzpack")
    ch = make_pc(name="Reloadkin")
    setattr(ch, field, "zzkin")
    pack({table + ".json": {}})
    with pytest.raises(ReloadError, match="the %s 'zzkin' is gone, and Reloadkin has it" % what):
        reload.reload("zzpack")
    assert "zzkin" in getattr(const, table)
    ch.extract(True)


def test_other_packs_take_a_restart(pack, tmp_path, monkeypatch):
    path = tmp_path / "zzpack" / "pack.json"
    manifest = json.loads(path.read_text())
    (tmp_path / "zzother").mkdir()
    (tmp_path / "zzother" / "pack.json").write_text(json.dumps({"name": "zzother", "version": "1"}))
    path.write_text(json.dumps({**manifest, "depends": ["core", "zzother"]}))
    with pytest.raises(
        ReloadError,
        match="runs with the packs core, zzpack, and their files now ask for core, zzother, zzpack; that takes a restart",
    ):
        reload.reload("zzpack")
    (tmp_path / "zzpack" / "areas").mkdir()
    path.write_text(json.dumps({**manifest, "replaces": ["areas"]}))
    with pytest.raises(ReloadError, match="their files now ask for other areas; that takes a restart"):
        reload.reload("core")
    path.write_text(json.dumps(manifest))
    (tmp_path / "zzpack" / "areas").rmdir()


def test_a_file_that_exits_does_not_end_the_game(pack):
    pack({"code/a.py": "import sys\nsys.exit('bye')\n"})
    with pytest.raises(ReloadError, match="SystemExit: bye"):
        reload.reload("zzpack")


def test_core_again(booted_world, discord, monkeypatch):
    """Every command, spell and table, with a fight going on."""
    monkeypatch.setattr(loading, "report", loading.Report())
    commands, skills = list(interp.cmd_table), list(const.skill_table)
    abbreviations = {
        name[:n]: interp.find_command(name[:n], 60).name
        for name in commands
        for n in range(1, len(name) + 1)
        if interp.find_command(name[:n], 60)
    }
    ch = make_pc(name="Reloadcore", level=40, guild="mage")
    mob = spawn_mob(CITYGUARD, ch.in_room, level=1)
    mob.max_hit = mob.hit = 30000
    mob.name = "reloadguard"
    run(ch, "kill reloadguard")
    old = interp.cmd_table["look"]
    assert "command %d," % len(commands) in reload.reload("core")
    assert interp.cmd_table["look"] is not old
    assert (list(interp.cmd_table), list(const.skill_table)) == (commands, skills)
    assert abbreviations == {a: interp.find_command(a, 60).name for a in abbreviations}
    assert ch.fighting is mob
    assert ch.in_room.name in run(ch, "look")
    ch.learned["magic missile"] = 100
    ch.mana = 1000
    assert "magic missile" in run(ch, "cast 'magic missile' reloadguard")
    assert type(const.race_table["human"]).__name__ == "Human"
    assert discord.drain() == []
    mob.extract(True)
    ch.extract(True)


# --- the command --------------------------------------------------------------------


def test_the_command(pack, discord):
    imm = make_pc(name="Reloadimm", level=merc.MAX_LEVEL)
    pack({"code/a.py": COMMAND.format(name="zzone", said="one")})
    assert run(imm, "reload zzpack") == "Reloaded zzpack: command 1, command function 1.\n"
    assert run(imm, "reload zzgone") == (
        "Not reloaded; the old version stays.\nno pack that is on and no area has the name 'zzgone'; the packs are: core, zzpack\n"
    )
    pack({"code/a.py": "1 / 0\n"})
    assert run(imm, "reload zzpack") == "Not reloaded; the old version stays.\nZeroDivisionError: division by zero\n"
    told = run(imm, "reload")
    assert told.startswith("Loaded:\n") and "\n  zzpack: command 1, command function 1\n" in told
    imm.extract(True)
    mortal = make_pc(name="Reloadmort", level=50)
    assert run(mortal, "reload zzpack") == "Huh?\n"
    mortal.extract(True)


def test_a_name_that_is_no_pack_or_area_logs_no_error(booted_world, caplog):
    """'reload <typo>' is a refusal told to the immortal, not a fault of the
    game: it writes no ERROR and no traceback in the log (tools/exercise.py
    ran 'reload 5'). A pack file that fails to load still logs its error."""
    import logging

    imm = make_pc(name="Reloadtypo", level=merc.MAX_LEVEL)
    with caplog.at_level(logging.DEBUG, logger="rom24.reload"):
        told = run(imm, "reload zznothing")
    assert "no pack that is on and no area has the name 'zznothing'" in told
    assert [r for r in caplog.records if r.levelno >= logging.ERROR or r.exc_info] == []
    assert any("zznothing" in r.getMessage() for r in caplog.records)
    imm.extract(True)


def test_a_long_load_report_is_paged_not_overflowed(booted_world, monkeypatch, discord):
    """'reload' alone shows the load report. KBK's runs past stock's 32000
    characters of output (comm.OUTPUT_CAP), and sent whole it closed the
    immortal's link with "Buffer overflow. Closing." (tools/exercise.py on
    kbk). It goes through the pager, as stock's long lists do."""
    from rom24 import comm, nanny
    from rom24.miniboa.telnet import TelnetClient

    class _Sock:
        def __init__(self):
            self.sent = []

        def fileno(self):
            return 91

        def send(self, data):
            self.sent.append(bytes(data))
            return len(data)

        def close(self):
            pass

    monkeypatch.setattr(merc, "descriptor_list", [])
    report = "".join("  zzpack: thing %05d has no code yet\n" % i for i in range(2000))
    monkeypatch.setattr(loading.report, "text", lambda: report)
    imm = make_pc(name="Reloadlong", level=merc.MAX_LEVEL)
    imm.lines = merc.PAGELEN  # a new player's (make_pc turns paging off)
    d = TelnetClient(_Sock(), ("127.0.0.1", 4091))
    comm.init_descriptor(d)
    d.send_buffer = ""
    d.character = imm
    imm.desc = d
    imm.send = d.send
    d.set_connected(nanny.con_playing)
    try:
        d.command_list.append("reload")
        d.cmd_ready = True
        comm.process_input()
        d.socket_send()
        out = b"".join(d.sock.sent).decode("cp1252")
        assert not getattr(d, "overflowed", False)
        assert d in merc.descriptor_list
        assert "thing 00000" in out and "[Hit Return to continue]" in out
        assert "thing 01999" not in out
    finally:
        imm.desc = None
        imm.extract(True)


def test_a_long_load_report_with_paging_off_is_cut_not_overflowed(booted_world, monkeypatch, discord):
    """With paging off (`scroll 0`) the pager sends text whole, as stock's
    does, and KBK's load report closed the immortal's link with "Buffer
    overflow. Closing." (tools/exercise.py on kbk). 'reload' is the port's
    own tool: it sends what fits and says how to see the rest."""
    from rom24 import comm, nanny
    from rom24.miniboa.telnet import TelnetClient

    class _Sock:
        def __init__(self):
            self.sent = []

        def fileno(self):
            return 91

        def send(self, data):
            self.sent.append(bytes(data))
            return len(data)

        def close(self):
            pass

    monkeypatch.setattr(merc, "descriptor_list", [])
    report = "".join("  zzpack: thing %05d has no code yet\n" % i for i in range(2000))
    monkeypatch.setattr(loading.report, "text", lambda: report)
    imm = make_pc(name="Reloadlong", level=merc.MAX_LEVEL)
    imm.lines = 0  # scroll 0
    d = TelnetClient(_Sock(), ("127.0.0.1", 4091))
    comm.init_descriptor(d)
    d.send_buffer = ""
    d.character = imm
    imm.desc = d
    imm.send = d.send
    d.set_connected(nanny.con_playing)
    try:
        d.command_list.append("reload")
        d.cmd_ready = True
        comm.process_input()
        d.socket_send()
        out = b"".join(d.sock.sent).decode("cp1252")
        assert not getattr(d, "overflowed", False)
        assert d in merc.descriptor_list
        assert "thing 00000" in out and "thing 01999" not in out
        assert "scroll" in out.lower()
    finally:
        imm.desc = None
        imm.extract(True)
