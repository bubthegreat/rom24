"""tools/port_status.py reads KBK's tables of named things."""

import importlib.util
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _tool():
    spec = importlib.util.spec_from_file_location("port_status", os.path.join(HERE, "tools", "port_status.py"))
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    return tool


def test_it_reads_each_table(tmp_path):
    (tmp_path / "interp.c").write_text(
        'const struct cmd_type cmd_table[] =\n{\n {"north", do_north, 0},\n /* {"x", do_x} */\n    // {"element", do_element, 0},\n {"l", do_look, 0},\n {"say", do_say, 0},\n {"look", do_look, 0},\n {"", 0}\n};\n'
    )
    (tmp_path / "const.c").write_text(
        'const struct skill_type skill_table[MAX_SKILL] =\n{\n {"reserved", {1}, {1}, 0, 0},\n'
        ' {"armor", {1, 2}, {1, 1}, spell_armor, TAR_CHAR},\n {"kick", {1}, {1}, spell_null, 0},\n'
        ' {"odd {R name", {1}, {1}, spell_odd, 0}\n};\n'
    )
    (tmp_path / "special.c").write_text(
        'const struct spec_type spec_table[] =\n{\n {"spec_fido", spec_fido},\n {NULL, NULL}\n};\n'
    )
    for name in ("iprog", "mprog", "rprog"):
        (tmp_path / (name + ".c")).write_text(
            'const struct improg_type %s_table[] =\n{\n {"wear_prog", "wear_prog_%s", wear_prog_%s},\n};\n'
            % (name, name, name)
        )
    names = _tool().kbk_names(str(tmp_path))
    assert names == {
        "commands": ["north", "say", "look"],  # KBK's short rows of a command count once, by its longest name
        "spells": ["armor", "odd {R name"],
        "specials": ["spec_fido"],
        "progs": ["wear_prog_iprog", "wear_prog_mprog", "wear_prog_rprog"],
    }


def test_the_table_counts_each_kind():
    text = _tool().markdown(
        {"commands": {"a": "kbk", "b": "missing", "c": "stock"}, "progs": {"p": "no area here names it"}}
    )
    assert "| commands | 3 | 1 | 1 | 1 | 0 |" in text and "| progs | 1 | 0 | 0 | 0 | 1 |" in text
    assert "## Missing commands (1)\n\nb" in text
