"""Each rule of KBK's C is written once in the pack (src/packs/AGENTS.md).

Two functions with the same body are two copies of one rule, and copies
drift: one is mended and the other stays wrong. A helper that more than one
file needs goes in lib/, where its subject is, and is reached with
``api.pack_module``. This test only reads the files; it needs no game.
"""

import ast
import pathlib
from collections import defaultdict

PACK = pathlib.Path(__file__).parents[1]
# A body of fewer nodes of syntax is shorter than the call that would share it:
# the accessors (``return api.pack_module(...)``), ``return cast("Room", ch.in_room)``.
SMALL = 9
# What a prog's context holds, typed: a cast, as the accessors are.
TYPED = {"_who"}


def _nodes(body):
    return sum(not isinstance(node, ast.expr_context) for statement in body for node in ast.walk(statement))


def _shape(function):
    """The body without its docstring, its parameters and locals numbered in
    the order they come, so that other names for them hide no copy."""
    body = function.body
    if isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
        body = body[1:]
    if _nodes(body) < SMALL:
        return None
    arguments = function.args
    own = [a.arg for a in arguments.posonlyargs + arguments.args + arguments.kwonlyargs]
    for statement in body:
        own += [n.id for n in ast.walk(statement) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)]
    numbers = {name: "#%d" % at for at, name in enumerate(dict.fromkeys(own))}

    class Number(ast.NodeTransformer):
        def visit_Name(self, node):  # noqa: N802 ast's name for it
            return ast.Name(numbers.get(node.id, node.id), node.ctx)

    return "\n".join(ast.dump(Number().visit(statement)) for statement in body)


def _registered(function):
    return any(ast.unparse(decorator).startswith("api.") for decorator in function.decorator_list)


def copies(root):
    """The places of each group of top-level functions with one body. A
    registered one (``@api.command``, ``@api.spell``...) may be a row like
    another."""
    found = defaultdict(list)
    for path in sorted(root.rglob("*.py")):
        name = path.relative_to(root)
        if {"tests", "tools"} & set(name.parts):
            continue
        for node in ast.parse(path.read_text(encoding="utf-8")).body:
            if isinstance(node, ast.FunctionDef) and node.name not in TYPED and not _registered(node):
                shape = _shape(node)
                if shape is not None:
                    found[shape].append("%s:%d %s" % (name, node.lineno, node.name))
    return [places for places in found.values() if len(places) > 1]


def test_no_two_functions_have_one_body():
    again = copies(PACK)
    assert not again, "Keep one, in lib/:\n" + "\n".join(" = ".join(places) for places in again)


def test_a_copy_with_other_names_is_found(tmp_path):
    rule = "def {0}({1}, limit):\n    '''{0}.'''\n    for {2} in {1}.people[:]:\n        if {2}.level > limit:\n            {2}.send('No.')\n"
    (tmp_path / "one.py").write_text(rule.format("refuse", "room", "ch"))
    (tmp_path / "two.py").write_text(
        rule.format("_turn_away", "here", "vch") + "\n\ndef _state():\n    return pack_module('x')\n"
    )
    (tmp_path / "three.py").write_text("def _state():\n    return pack_module('x')\n")
    assert copies(tmp_path) == [["one.py:1 refuse", "two.py:1 _turn_away"]]
