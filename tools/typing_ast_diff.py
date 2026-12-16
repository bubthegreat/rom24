"""Wave 7, Task 2: report which files changed at runtime, not just in typing.

``strip`` removes every typing-only construct from a parsed module. Two
sources that differ only in typing then dump to the same text.

Usage: ``uv run python -m tools.typing_ast_diff BASE [HEAD]``. It lists each
changed ``.py`` file under ``src`` and ``tools`` whose runtime code changed.
With no HEAD, the new side is the working tree. Git is only read.
"""

from __future__ import annotations

import ast
import copy
import subprocess
import sys
from pathlib import Path
from typing import override

REPO = Path(__file__).resolve().parent.parent

_TYPING_MODULES = frozenset({"typing", "typing_extensions", "collections.abc"})
_TYPING_SOURCES = frozenset({"typing", "typing_extensions"})
_FIELD_BASES = frozenset({"NamedTuple", "TypedDict", "BaseModel"})
_TYPEVAR_CALLS = frozenset({"TypeVar", "ParamSpec", "TypeVarTuple", "NewType"})
_SCOPES = ("src/", "tools/")


def _name_of(node: ast.expr) -> str | None:
    """Return the final name of ``Name`` or ``Attribute`` nodes, else None."""
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


def _makes_fields(node: ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    """True for a class whose annotated names are runtime fields."""
    if not isinstance(node, ast.ClassDef):
        return False
    for deco in node.decorator_list:
        target = deco.func if isinstance(deco, ast.Call) else deco
        if _name_of(target) == "dataclass":
            return True
    return any(_name_of(base) in _FIELD_BASES for base in node.bases)


def _is_docstring(stmt: ast.stmt) -> bool:
    return isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant) and isinstance(stmt.value.value, str)


def _scan(tree: ast.Module) -> tuple[dict[str, str], set[str], set[str]]:
    """Find how this module binds typing names.

    Returns (names imported from typing, aliases of the typing module, names
    that the module rebinds itself: parameters, assignments, defs, classes).
    """
    from_typing: dict[str, str] = {}
    modules: set[str] = set()
    rebound: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            is_typing = node.level == 0 and node.module in _TYPING_SOURCES
            for alias in node.names:
                local = alias.asname or alias.name
                if is_typing:
                    from_typing[local] = alias.name
                else:
                    rebound.add(local)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in _TYPING_SOURCES:
                    modules.add(alias.asname or alias.name)
                else:
                    rebound.add(alias.asname or alias.name.split(".")[0])
        elif isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
            rebound.add(node.id)
        elif isinstance(node, ast.arg):
            rebound.add(node.arg)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            rebound.add(node.name)
    return from_typing, modules, rebound


class _Stripper(ast.NodeTransformer):
    def __init__(self, tree: ast.Module) -> None:
        self._from_typing, self._modules, self._rebound = _scan(tree)
        self._field_class: list[bool] = [False]

    def _is_typing(self, node: ast.expr, name: str) -> bool:
        """True when ``node`` is the typing object ``name`` (not a lookalike)."""
        if isinstance(node, ast.Name):
            return self._from_typing.get(node.id) == name and node.id not in self._rebound
        if isinstance(node, ast.Attribute):
            return (
                node.attr == name
                and isinstance(node.value, ast.Name)
                and node.value.id in self._modules
                and node.value.id not in self._rebound
            )
        return False

    def _body(self, node: ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef) -> None:
        if node.body and _is_docstring(node.body[0]):
            node.body = node.body[1:]

    @override
    def visit_Module(self, node: ast.Module) -> ast.AST:
        self._body(node)
        self.generic_visit(node)
        return node

    def _scope(self, node: ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef) -> ast.AST:
        self._body(node)
        self._field_class.append(_makes_fields(node))
        self.generic_visit(node)
        self._field_class.pop()
        if not node.body:
            node.body = [ast.Pass()]
        return node

    @override
    def visit_ClassDef(self, node: ast.ClassDef) -> ast.AST:
        return self._scope(node)

    def _function(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> ast.AST:
        node.returns = None
        node.decorator_list = [d for d in node.decorator_list if not self._is_typing(d, "override")]
        return self._scope(node)

    @override
    def visit_FunctionDef(self, node: ast.FunctionDef) -> ast.AST:
        return self._function(node)

    @override
    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> ast.AST:
        return self._function(node)

    @override
    def visit_arg(self, node: ast.arg) -> ast.AST:
        node.annotation = None
        return node

    @override
    def visit_AnnAssign(self, node: ast.AnnAssign) -> ast.AST | None:
        if self._field_class[-1]:
            # A field of a dataclass, NamedTuple, TypedDict or pydantic model:
            # adding it changes the runtime class, so keep it in the dump.
            node.annotation = ast.Constant(value=None)
            return node
        if node.value is None:
            return None
        assign = ast.Assign(targets=[node.target], value=node.value)
        return self.visit_Assign(ast.copy_location(assign, node))

    @override
    def visit_Assign(self, node: ast.Assign) -> ast.AST | None:
        value = node.value
        if isinstance(value, ast.Call) and any(self._is_typing(value.func, n) for n in _TYPEVAR_CALLS):
            return None
        self.generic_visit(node)
        return node

    @override
    def visit_TypeAlias(self, node: ast.AST) -> ast.AST | None:
        return None

    @override
    def visit_ImportFrom(self, node: ast.ImportFrom) -> ast.AST | None:
        if node.level == 0 and node.module in _TYPING_MODULES:
            return None
        if node.level == 0 and node.module == "__future__":
            names = [a for a in node.names if a.name != "annotations"]
            if not names:
                return None
            node.names = names
        return node

    @override
    def visit_Import(self, node: ast.Import) -> ast.AST | None:
        names = [a for a in node.names if a.name not in _TYPING_MODULES]
        if not names:
            return None
        node.names = names
        return node

    @override
    def visit_If(self, node: ast.If) -> ast.AST | None:
        if self._is_typing(node.test, "TYPE_CHECKING") and not node.orelse:
            return None
        self.generic_visit(node)
        if not node.body:
            node.body = [ast.Pass()]
        return node

    @override
    def visit_Call(self, node: ast.Call) -> ast.AST:
        self.generic_visit(node)
        if self._is_typing(node.func, "cast") and len(node.args) == 2 and not node.keywords:
            return node.args[1]
        return node


def strip(tree: ast.Module) -> ast.Module:
    """Return a copy of ``tree`` with every typing-only construct removed."""
    result = _Stripper(tree).visit(copy.deepcopy(tree))
    if not isinstance(result, ast.Module):
        raise TypeError("strip: the visitor must return a module")
    return ast.fix_missing_locations(result)


def runtime_changed(old_src: str | None, new_src: str | None) -> bool:
    """True when the runtime code differs. ``None`` means the file is absent."""
    if old_src is None or new_src is None:
        return (old_src is None) != (new_src is None)
    old_dump = ast.dump(strip(ast.parse(old_src)))
    new_dump = ast.dump(strip(ast.parse(new_src)))
    return old_dump != new_dump


def _git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, check=False)


def _show(rev: str, path: str) -> str | None:
    done = _git("show", f"{rev}:{path}")
    return done.stdout if done.returncode == 0 else None


def _read_disk(path: str) -> str | None:
    full = REPO / path
    return full.read_text(encoding="utf-8") if full.is_file() else None


def changed_files(base: str, head: str | None) -> list[str]:
    """The ``.py`` files under src/ and tools/ that differ between the two sides.

    With no HEAD (the working tree), an untracked file that git does not
    ignore counts too: it is new on the working-tree side.
    """
    args = ["diff", "--name-only", "--no-renames", base]
    if head is not None:
        args.append(head)
    done = _git(*args)
    if done.returncode != 0:
        raise SystemExit(done.stderr.strip() or "git diff failed")
    names = set(done.stdout.splitlines())
    if head is None:
        names.update(_git("ls-files", "--others", "--exclude-standard").stdout.splitlines())
    return sorted(line for line in names if line.endswith(".py") and line.startswith(_SCOPES))


def main(argv: list[str]) -> int:
    """Command line: print each changed .py file whose runtime code changed between BASE and HEAD (or the working tree).
    Gives 2 on bad usage.
    """
    if not 1 <= len(argv) <= 2:
        print("usage: python -m tools.typing_ast_diff BASE [HEAD]", file=sys.stderr)
        return 2
    base = argv[0]
    head = argv[1] if len(argv) == 2 else None
    for path in changed_files(base, head):
        old = _show(base, path)
        new = _show(head, path) if head is not None else _read_disk(path)
        if not runtime_changed(old, new):
            continue
        kind = "added" if old is None else "deleted" if new is None else "changed"
        print(f"{path}: {kind}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
