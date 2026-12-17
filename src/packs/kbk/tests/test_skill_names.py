"""Each affect or skill that the pack's code asks for by name is KBK's.

KBK's C asks by a number (``gsn_trip_wire``) that const.c ties to a row
("tripwire"). Here the name itself is asked, and a wrong one is simply never
found: no error, and the rule is silently off. This reads the code.
"""

import ast
import json
import pathlib

PACK = pathlib.Path(__file__).parents[1]
# Each function to the place of the name among its arguments.
ASKS = {
    "is_affected": 0,
    "affect_strip": 0,
    "init_affect": 0,
    "get_skill": 0,
    "check_improve": 0,
    "new_affect": 0,
    "skill_beats": 0,
    "skill": 1,
    "improve": 1,
    "skill_level": 1,
    "learned": 1,
    "is_affected_obj": 1,
    "affect_find": 1,
    "is_affected_room": 1,
    "check_dispel": 2,
}
# KBK's C asks for these too, and no row of its skill_table has them
# (skill_lookup gives -1, or the gsn stays 0): never true there, nor here.
NEVER = {"bolo toss", "dew", "incandescense", "riot"}


def wrong_names(root, known):
    found = []
    for path in sorted(root.rglob("*.py")):
        if {"tests", "tools"} & set(path.relative_to(root).parts):
            continue
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            names = []
            if isinstance(node, ast.Call):
                name = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "")
                names = node.args[ASKS[name] : ASKS[name] + 1] if name in ASKS else []
            elif isinstance(node, ast.Compare) and isinstance(node.left, ast.Attribute) and node.left.attr == "type":
                names = [one for other in node.comparators for one in getattr(other, "elts", [other])]
            found += [
                "%s:%d: no skill %r" % (path.relative_to(root), node.lineno, one.value)
                for one in names
                if isinstance(one, ast.Constant) and isinstance(one.value, str) and one.value not in known
            ]
    return found


def test_each_skill_asked_for_is_in_kbks_table():
    known = set(json.loads((PACK / "skill_order.json").read_text(encoding="utf-8")))
    assert wrong_names(PACK, known | NEVER) == []
    assert not NEVER & known


def test_a_wrong_name_is_found(tmp_path):
    (tmp_path / "a.py").write_text(
        "if ch.is_affected('trip wire') or paf.type == 'cloak form' or state.skill(ch, 'peek'):\n    pass\n"
    )
    assert sorted(wrong_names(tmp_path, {"peek"})) == ["a.py:1: no skill 'cloak form'", "a.py:1: no skill 'trip wire'"]
