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
_TYPEVAR_CALLS = frozenset({"TypeVar", "ParamSpec", "TypeVarTuple", "NewType"})
_SCOPES = ("src/", "tools/")


def _name_of(node: ast.expr) -> str | None:
    """Return the final name of ``Name`` or ``Attribute`` nodes, else None."""
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


def _is_docstring(stmt: ast.stmt) -> bool:
    return isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant) and isinstance(stmt.value.value, str)


class _Stripper(ast.NodeTransformer):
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
        self.generic_visit(node)
        if not node.body:
            node.body = [ast.Pass()]
        return node

    @override
    def visit_ClassDef(self, node: ast.ClassDef) -> ast.AST:
        return self._scope(node)

    def _function(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> ast.AST:
        node.returns = None
        node.decorator_list = [d for d in node.decorator_list if _name_of(d) != "override"]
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
        if node.value is None:
            return None
        assign = ast.Assign(targets=[node.target], value=node.value)
        return self.visit_Assign(ast.copy_location(assign, node))

    @override
    def visit_Assign(self, node: ast.Assign) -> ast.AST | None:
        value = node.value
        if isinstance(value, ast.Call) and _name_of(value.func) in _TYPEVAR_CALLS:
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
        if _name_of(node.test) == "TYPE_CHECKING" and not node.orelse:
            return None
        self.generic_visit(node)
        if not node.body:
            node.body = [ast.Pass()]
        return node

    @override
    def visit_Call(self, node: ast.Call) -> ast.AST:
        self.generic_visit(node)
        if _name_of(node.func) == "cast" and len(node.args) == 2 and not node.keywords:
            return node.args[1]
        return node


def strip(tree: ast.Module) -> ast.Module:
    """Return a copy of ``tree`` with every typing-only construct removed."""
    result = _Stripper().visit(copy.deepcopy(tree))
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
    """The ``.py`` files under src/ and tools/ that differ between the two sides."""
    args = ["diff", "--name-only", "--no-renames", base]
    if head is not None:
        args.append(head)
    done = _git(*args)
    if done.returncode != 0:
        raise SystemExit(done.stderr.strip() or "git diff failed")
    return sorted(line for line in done.stdout.splitlines() if line.endswith(".py") and line.startswith(_SCOPES))


def main(argv: list[str]) -> int:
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
