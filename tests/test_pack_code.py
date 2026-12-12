"""A content pack can ship its own command code, loaded from its folder."""
import json
import os

import pytest

CMD_SRC = '''
from rom24 import interp, merc


def do_zzztest(ch, argument):
    ch.send("zzztest ran\\n")


interp.register_command(
    interp.cmd_type("zzztest", do_zzztest, merc.POS_DEAD, 0, merc.LOG_NORMAL, 1)
)
'''


def test_pack_ships_a_command(booted_world, tmp_path):
    from rom24 import packs, interp

    root = str(tmp_path)
    pack = os.path.join(root, "zzcmdpack")
    os.makedirs(os.path.join(pack, "commands"))
    with open(os.path.join(pack, "pack.json"), "w") as fp:
        json.dump({"name": "zzcmdpack", "version": "1.0.0", "code_dirs": ["commands"]}, fp)
    with open(os.path.join(pack, "commands", "do_zzztest.py"), "w") as fp:
        fp.write(CMD_SRC)

    assert "zzztest" not in interp.cmd_table
    packs.load_pack_code(root)
    assert "zzztest" in interp.cmd_table, "pack command did not self-register"


def test_a_missing_code_dir_is_skipped(booted_world, tmp_path):
    # A pack that names a code directory it does not have must not stop the
    # load.
    from rom24 import packs

    root = str(tmp_path)
    pack = os.path.join(root, "coreish")
    os.makedirs(pack)
    with open(os.path.join(pack, "pack.json"), "w") as fp:
        json.dump(
            {"name": "coreish", "version": "1.0.0", "code_dirs": ["no_such_dir"]}, fp
        )
    packs.load_pack_code(root)  # must not raise


# --- wave-6 backlog Robustness 2: a pack file that fails to import ---------
#
# packs.load_pack_code skips a file that raises on import, so a command can
# vanish from the game. Two guards: every .py under src/packs must compile
# (a syntax error fails the suite), and at boot a file that still fails is
# reported through boundary (Discord), once per file.


def _uncompilable(root):
    """Each .py file under root that does not compile, as "path: error".
    compile() writes no bytecode, so nothing lands in the tree."""
    failures = []
    for folder, _dirs, files in os.walk(root):
        for name in sorted(files):
            if not name.endswith(".py"):
                continue
            path = os.path.join(folder, name)
            with open(path, "rb") as fp:
                source = fp.read()
            try:
                compile(source, path, "exec", dont_inherit=True)
            except (SyntaxError, ValueError) as exc:
                failures.append("%s: %s" % (path, exc))
    return failures


def _pack_files(root):
    return [
        os.path.join(folder, name)
        for folder, _dirs, files in os.walk(root)
        for name in files
        if name.endswith(".py")
    ]


def test_every_pack_file_compiles():
    from rom24 import settings

    # The core pack alone ships about 300 command and spell files.
    assert len(_pack_files(settings.PACKS_DIR)) > 250
    assert _uncompilable(settings.PACKS_DIR) == []


def test_the_compile_check_names_a_file_with_a_syntax_error(tmp_path):
    (tmp_path / "commands").mkdir()
    (tmp_path / "commands" / "do_fine.py").write_text("x = 1\n")
    (tmp_path / "commands" / "do_broken.py").write_text("def do_broken(ch, argument:\n")
    (failure,) = _uncompilable(str(tmp_path))
    assert failure.startswith(str(tmp_path / "commands" / "do_broken.py") + ": ")


GOOD_SRC = '''
from rom24 import interp, merc


def do_zzzgood(ch, argument):
    ch.send("zzzgood ran\\n")


interp.register_command(
    interp.cmd_type("zzzgood", do_zzzgood, merc.POS_DEAD, 0, merc.LOG_NORMAL, 1)
)
'''


def test_a_pack_file_that_fails_to_import_is_reported_once_per_file(
    booted_world, tmp_path, discord, caplog, monkeypatch
):
    """A file that raises on import is still skipped, and the others still
    load. Each failure goes through boundary.guard, the path every other
    contained failure takes to Discord: one report per file, which names
    the file. Two syntax errors in two files are two reports (notify
    fingerprints a SyntaxError by its own file and line)."""
    from rom24 import boundary, interp, living, packs

    # interp.cmd_type binds do_zzzgood onto Living; both are put back.
    monkeypatch.setattr(interp, "cmd_table", interp.cmd_table.copy())
    monkeypatch.setattr(living.Living, "do_zzzgood", None, raising=False)
    tripped = []
    monkeypatch.setattr(boundary.breaker, "record", lambda: tripped.append(1))
    root = str(tmp_path)
    pack = os.path.join(root, "zzbadpack")
    os.makedirs(os.path.join(pack, "commands"))
    with open(os.path.join(pack, "pack.json"), "w") as fp:
        json.dump({"name": "zzbadpack", "version": "1.0.0", "code_dirs": ["commands"]}, fp)
    files = {
        "do_aaa_syntax.py": "def do_aaa(ch, argument:\n",
        "do_bbb_syntax.py": "x = (\n",
        "do_ccc_raises.py": "raise RuntimeError('zzbadpack import failed')\n",
        "do_zzzgood.py": GOOD_SRC,
    }
    for name, source in files.items():
        with open(os.path.join(pack, "commands", name), "w") as fp:
            fp.write(source)

    packs.load_pack_code(root)

    assert "zzzgood" in interp.cmd_table, "a good file after the bad ones still loads"
    posts = discord.drain()
    assert len(posts) == 3, posts
    for name in ("do_aaa_syntax.py", "do_bbb_syntax.py", "do_ccc_raises.py"):
        where = "zzbadpack/commands/%s" % name
        assert sum(where in post for post in posts) == 1, (name, posts)
        assert caplog.text.count("Exception in load_pack_code %s caught" % where) == 1
    assert sum(post.startswith("🔴 **SyntaxError") for post in posts) == 2
    assert "RuntimeError: zzbadpack import failed" in "".join(posts)
    # One bad file is contained to that file: it does not count toward
    # the halt breaker (boundary.guard trips=False).
    assert tripped == []


# --- a pack's flags (platform step 1) --------------------------------------


def _flag_pack(tmp_path, files):
    pack = tmp_path / "zzflagpack"
    (pack / "commands").mkdir(parents=True)
    (pack / "pack.json").write_text(
        json.dumps({"name": "zzflagpack", "version": "1.0.0", "code_dirs": ["commands"]})
    )
    for name, source in files.items():
        (pack / "commands" / name).write_text(source)
    return str(tmp_path)


def test_a_pack_adds_a_flag_through_api(booted_world, tmp_path, monkeypatch):
    import copy

    from rom24 import flags, packs

    monkeypatch.setattr(flags, "_names", copy.deepcopy(flags._names))
    source = 'from rom24 import api\nCAMOUFLAGE = api.flag(api.AffectFlag, "camouflage", 1 << 30)\n'
    packs.load_pack_code(_flag_pack(tmp_path, {"aff.py": source}))
    assert flags.names(flags.AffectFlag)["camouflage"] == 1 << 30


def test_a_pack_flag_that_clashes_stops_the_boot(booted_world, tmp_path, discord):
    """Any other broken pack file is skipped. A clashing flag is not: a game
    that ran on would save wrong bits into player files."""
    from rom24 import flags, packs

    source = 'from rom24 import api\napi.flag(api.AffectFlag, "waterbreathing", 1 << 27)\n'
    root = _flag_pack(tmp_path, {"aa_broken.py": "raise RuntimeError('skipped')\n", "aff.py": source})
    with pytest.raises(flags.FlagError, match="waterbreathing.*swim"):
        packs.load_pack_code(root)
    discord.drain()
