"""Each name a file of the pack reads from another pack file is there.

api.pack_module gives a module that the type checker knows nothing of, so a
function that moved to another file, or got another name, is found only when
a player runs the line. This reads the code instead.
"""

from __future__ import annotations

import ast
import pathlib

PACK = pathlib.Path(__file__).parents[1]
type Env = dict[str, set[str]]  # a name in the code to the pack files it may stand for


def _trees() -> dict[str, ast.Module]:
    """The files of this pack, and of core, whose commands it wraps."""
    return {
        "%s/%s" % (pack.name, path.relative_to(pack).as_posix()): ast.parse(path.read_text(encoding="utf-8"))
        for pack in (PACK, PACK.parent / "core")
        for path in sorted(pack.rglob("*.py"))
        if not {"tests", "tools"} & set(path.relative_to(pack).parts)
    }


def _names(tree: ast.Module) -> set[str]:
    """What a module has: what its top level defines, assigns or imports."""
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef | ast.ClassDef):
            found.add(node.name)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            found.add(node.id)
        elif isinstance(node, ast.Import | ast.ImportFrom):
            found.update((one.asname or one.name).split(".")[0] for one in node.names)
    return found


def _target(node: ast.expr, env: Env, accessors: Env) -> set[str]:
    """The pack files an expression stands for: api.pack_module("..."), an
    accessor's call (_state()), or a name that holds one."""
    if isinstance(node, ast.Name):
        return env.get(node.id, set())
    if isinstance(node, ast.Call):
        name = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "")
        if name in ("pack_module", "module_of") and node.args and isinstance(node.args[0], ast.Constant):
            return {str(node.args[0].value)}
        if isinstance(node.func, ast.Name) and not node.args:
            return accessors.get(node.func.id, set())
    return set()


def _accessors(tree: ast.Module) -> Env:
    """def _state(): return api.pack_module("kbk/lib/state.py")"""
    return {
        node.name: found
        for node in tree.body
        if isinstance(node, ast.FunctionDef)
        for last in node.body[-1:]
        if isinstance(last, ast.Return) and last.value is not None and (found := _target(last.value, {}, {}))
    }


def _held(function: ast.FunctionDef, given: Env, accessors: Env) -> Env:
    env = {name: set(files) for name, files in given.items()}
    for node in ast.walk(function):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            files = _target(node.value, env, accessors)
            if files:
                env.setdefault(node.targets[0].id, set()).update(files)
    return env


def missing(trees: dict[str, ast.Module]) -> tuple[list[str], int]:
    """Each read of a name that its file has not, and how many reads there are."""
    names = {file: _names(tree) for file, tree in trees.items()}
    accessors = {file: _accessors(tree) for file, tree in trees.items()}
    functions = {
        (file, node.name): node
        for file, tree in trees.items()
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef)
    }
    given: dict[tuple[str, str], Env] = {key: {} for key in functions}
    changed = True
    while changed:  # a module handed on as an argument, from call to call
        changed = False
        for (file, name), function in functions.items():
            env = _held(function, given[file, name], accessors[file])
            for node in ast.walk(function):
                if not isinstance(node, ast.Call):
                    continue
                if isinstance(node.func, ast.Name):
                    called = [(file, node.func.id)]
                elif isinstance(node.func, ast.Attribute):
                    called = [(one, node.func.attr) for one in _target(node.func.value, env, accessors[file])]
                else:
                    continue
                for key in called:
                    if key not in functions:
                        continue
                    parameters = [one.arg for one in functions[key].args.args + functions[key].args.kwonlyargs]
                    passed = [
                        *zip(parameters, node.args, strict=False),
                        *((one.arg, one.value) for one in node.keywords if one.arg),
                    ]
                    for parameter, value in passed:
                        held = given[key].setdefault(parameter, set())
                        files = _target(value, env, accessors[file]) - held
                        if files:
                            held.update(files)
                            changed = True
    told: set[str] = set()
    reads = 0
    for (file, name), function in functions.items():
        env = _held(function, given[file, name], accessors[file])
        for node in ast.walk(function):
            if isinstance(node, ast.Attribute):
                for target in _target(node.value, env, accessors[file]):
                    reads += 1
                    if target not in names:
                        told.add("%s:%d: there is no %s" % (file, node.lineno, target))
                    elif node.attr not in names[target] and not node.attr.startswith("__"):
                        told.add("%s:%d: %s has no %s" % (file, node.lineno, target, node.attr))
    return sorted(told), reads


def test_each_name_read_from_another_pack_file_is_there() -> None:
    told, reads = missing(_trees())
    assert told == [] and reads > 4000


def test_a_module_handed_on_is_followed() -> None:
    """lib/sys_world.py gives lib/fight.py to a helper as an argument."""
    trees = {
        "kbk/lib/a.py": ast.parse("def there(): pass\n"),
        "kbk/b.py": ast.parse(
            "def f():\n    lib = api.pack_module('kbk/lib/a.py')\n    g(1, lib)\n\n\ndef g(x, mod):\n    mod.there()\n    mod.gone()\n"
        ),
    }
    assert missing(trees) == (["kbk/b.py:8: kbk/lib/a.py has no gone"], 2)
