"""The reader of the command audit gate: the command words that the
scenarios' step lines type (moved out of tools/difftest/command_audit.py
in wave 7, Task 6).

``StepLines`` reads the scenario sources statically, as Python ASTs. The
module docstring of tools/difftest/command_audit.py gives the rules: which
step calls count, and how a line gives its word.
"""

from __future__ import annotations

import ast
import re
import string
from typing import TYPE_CHECKING, Literal, TypeGuard, cast

if TYPE_CHECKING:
    import pathlib
    from collections.abc import Callable, Iterable, Iterator

STEP_METHODS = ("cmd", "send", "final")  # tools/difftest/scenario.py Session: (who, line)
SESSION = "s"  # the name a scenario's steps(s) gives the session
ENTRY = "steps"  # tools/difftest/scenario.py load: a scenario's entry
MAX_DEPTH = 60
MAX_ROUNDS = 100  # _reach rounds; the shipped scenarios settle in 6
MEMO = True  # keep search results (see _Search); tests turn it off to show it changes no result
FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)
UNITS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)  # what runs when it is called
ENDS_BLOCK = (ast.Return, ast.Raise, ast.Break, ast.Continue)
COMPREHENSIONS = (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)
EARLY_EXITS = (ast.Return, ast.Raise, ast.Break, ast.Continue)  # what can end a block before its end
LOOP_EXITS = (ast.Return, ast.Raise, ast.Break)  # what can stop a loop before its last element
SAME_SIZE = ("enumerate", "sorted", "reversed", "list", "tuple", "set", "iter", "zip")  # empty when an argument is
PERCENT_RE = re.compile(r"%(\(\w+\))?([-#0 +]*)(\*|\d+)?(?:\.(\*|\d+))?[hlL]?([a-zA-Z%])")

type Function = ast.FunctionDef | ast.AsyncFunctionDef
type Unit = ast.FunctionDef | ast.AsyncFunctionDef | ast.Lambda
type Def = ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef
type Scope = ast.FunctionDef | ast.AsyncFunctionDef | ast.Lambda | ast.Module
type Head = tuple[str, bool]
type Part = tuple[Literal["text"], str] | tuple[Literal["expr"], ast.expr] | tuple[Literal["bad"], ast.AST]
# What can hold a name's value at a point: ("bind", the node that binds it),
# ("param", the function whose parameter it is), or ("last", a loop whose
# target it is, read after the loop).
type Binding = tuple[Literal["bind", "param", "last"], ast.AST]
type State = frozenset[Binding]


class AuditError(Exception):
    """The stock source cannot be read the way this audit expects."""


def command_word(line: str) -> str | None:
    """The word stock's interpret looks up (interp.c 400-413), lowercased,
    or None for an empty line."""
    line = line.lstrip()
    if not line:
        return None
    if not (line[0].isalpha() or line[0].isdigit()):
        return line[0]
    return line.split()[0].lower()


def _cut(text: str) -> Head:
    """The head of a text: (text, closed). A closed head is the text up to
    the end of its first word and the space after it, so nothing glued
    after it can change the word. A line that starts with a character
    that is not a letter or a digit has that one character as its word
    (command_word), so its head closes right after it. An open head is
    the whole text: its word runs to its end (or it is blank), so text
    glued after it joins the word."""
    stripped = text.lstrip()
    if stripped and not (stripped[0].isalpha() or stripped[0].isdigit()):
        return text[: len(text) - len(stripped) + 1], True
    gap = re.search(r"\s", stripped)
    if stripped and gap:
        return text[: len(text) - len(stripped) + gap.start() + 1], True
    return text, False


def _is_session(expr: ast.expr) -> bool:
    """The session receiver: ``s``, or ``self.s``."""
    if isinstance(expr, ast.Name):
        return expr.id == SESSION
    return (
        isinstance(expr, ast.Attribute)
        and expr.attr == SESSION
        and isinstance(expr.value, ast.Name)
        and expr.value.id == "self"
    )


def _step_line(node: ast.AST) -> ast.expr | None:
    """The line a step call types: the line argument of ``s.cmd``,
    ``s.send`` or ``s.final``; None for any other node."""
    if not isinstance(node, ast.Call):
        return None
    func = node.func
    if not (isinstance(func, ast.Attribute) and func.attr in STEP_METHODS and _is_session(func.value)):
        return None
    line = next((kw.value for kw in node.keywords if kw.arg == "line"), None)
    if line is None and len(node.args) >= 2:
        line = node.args[1]
    return line


def _arithmetic(op: ast.operator, a: int, b: int) -> int | None:
    """``a op b`` for ``+``, ``-``, ``*`` and ``//`` (not by zero), else None."""
    if isinstance(op, ast.Add):
        return a + b
    if isinstance(op, ast.Sub):
        return a - b
    if isinstance(op, ast.Mult):
        return a * b
    if isinstance(op, ast.FloorDiv) and b:
        return a // b
    return None


def _assigns(node: ast.AST, name: str) -> TypeGuard[ast.Assign]:
    """True when ``node`` is an assignment to the plain name ``name``."""
    return isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets)


class StepLines:
    """Reads the command words of every live step line in a set of
    scenario modules (see the module docstring)."""

    def __init__(self, paths: Iterable[pathlib.Path]) -> None:
        self.modules: dict[str, ast.Module] = {}
        self.parents: dict[ast.AST, ast.AST] = {}
        for path in paths:
            tree = ast.parse(path.read_text(), filename=str(path))
            self.modules[path.stem] = tree
            for node in ast.walk(tree):
                for child in ast.iter_child_nodes(node):
                    self.parents[child] = node
        self._calls: list[ast.Call] = [
            node for tree in self.modules.values() for node in ast.walk(tree) if isinstance(node, ast.Call)
        ]
        self._text_search: _Search[Head] = _Search()  # heads, and the += and list reads inside them
        self._class_search: _Search[ast.ClassDef] = _Search()  # _instances
        self._import_maps: dict[str, dict[str, tuple[str, str | None]]] = {}
        self._flows: dict[tuple[ast.AST, str], _Flow] = {}
        self._truths: dict[ast.expr, bool | None] = {}
        self._runs_memo: dict[ast.AST, bool] = {}
        self._busy_proof: set[int] = set()
        self._name_sets: dict[ast.AST, set[str]] = {}
        self._def_maps: dict[ast.AST, dict[str, Def]] = {}
        self._unit_lists: dict[ast.AST, list[ast.AST]] = {}
        self._module_names: dict[int, str] = {id(tree): name for name, tree in self.modules.items()}
        self.unresolved: list[ast.AST] = []  # expressions no word could be read from
        self._dead: set[ast.AST] = set()
        for tree in self.modules.values():
            self._mark_dead(tree)
        self._after_exit: set[ast.AST] = set()
        for tree in self.modules.values():
            self._mark_after_exit(tree)
        self._bases: dict[ast.ClassDef, ast.ClassDef | None] = {}
        for tree in self.modules.values():
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef) and node.bases:
                    self._bases[node] = self._class_ref(node.bases[0])
        self._entries: set[Function] = {
            node
            for tree in self.modules.values()
            for node in tree.body
            if isinstance(node, FUNCTIONS) and node.name == ENTRY
        }
        self._reachable: set[Unit] = set(self._entries)
        self._callers: dict[Unit, list[ast.Call]] = {}
        self._reach()

    # -- where a node is --------------------------------------------------
    def _ancestors(self, node: ast.AST) -> Iterator[ast.AST]:
        while node in self.parents:
            node = self.parents[node]
            yield node

    def module_name(self, node: ast.AST) -> str:
        """The name of the scenario module that holds the node. Raises AuditError if it is in none."""
        for up in (node, *self._ancestors(node)):
            if isinstance(up, ast.Module):
                return self._module_names[id(up)]
        raise AuditError("a node outside every module")

    def _scopes(self, node: ast.AST) -> list[Scope]:
        """The enclosing functions, innermost first, then the module."""
        return [up for up in self._ancestors(node) if isinstance(up, (*FUNCTIONS, ast.Lambda, ast.Module))]

    def _owner(self, func: Unit) -> ast.ClassDef | None:
        parent = self.parents.get(func)
        return parent if isinstance(parent, ast.ClassDef) else None

    # -- dead branches ----------------------------------------------------
    def _mark_dead(self, tree: ast.Module) -> None:
        """The statements and if-expression branches no run reaches (see
        the module docstring)."""
        for node in ast.walk(tree):
            for field in ("body", "orelse", "finalbody"):
                block = getattr(node, field, None)
                if isinstance(block, list):
                    ends = next((i for i, stmt in enumerate(block) if self._ends(stmt)), None)
                    if ends is not None:
                        self._dead.update(block[ends + 1 :])
            if isinstance(node, (ast.If, ast.While, ast.IfExp)):
                truth = self._truth(node.test)
                if truth is None or (truth and isinstance(node, ast.While)):
                    continue
                never = node.orelse if truth else node.body
                self._dead.update(never if isinstance(never, list) else [never])

    def _ends(self, stmt: ast.stmt) -> bool:
        """True when a statement always ends its block: ``return``,
        ``raise``, ``break`` or ``continue``, or an ``if`` whose live
        branches all end. An ``if`` with no ``else`` does not end it."""
        if isinstance(stmt, ENDS_BLOCK):
            return True
        if not isinstance(stmt, ast.If):
            return False
        truth = self._truth(stmt.test)
        branches = [stmt.body, stmt.orelse] if truth is None else [stmt.body if truth else stmt.orelse]
        return all(any(self._ends(inner) for inner in branch) for branch in branches)

    def _mark_after_exit(self, tree: ast.Module) -> None:
        """The statements a run can skip because one before them in their
        block can end it early (see _may_end)."""
        for node in ast.walk(tree):
            blocks = [getattr(node, field, None) for field in ("body", "orelse", "finalbody")]
            for block in blocks:
                if isinstance(block, list):
                    ends = next((i for i, stmt in enumerate(block) if self._may_end(stmt, EARLY_EXITS)), None)
                    if ends is not None:
                        self._after_exit.update(block[ends + 1 :])

    def _may_end(self, stmt: ast.stmt, exits: tuple[type[ast.stmt], ...]) -> bool:
        """True when a live statement can end its block early through one
        of ``exits``: it is one, or holds one the reader cannot rule out
        (an ``if`` whose test it cannot decide, a ``with``, a ``try``, a
        ``match``). Inside a loop's body, ``break`` and ``continue`` end
        only that loop; ``return`` and ``raise`` end every block. A
        ``while True`` loop with no ``break`` never leaves, so it ends its
        block too."""
        if stmt in self._dead:
            return False
        if isinstance(stmt, exits):
            return True
        if isinstance(stmt, ast.If):
            truth = self._truth(stmt.test)
            branches = [stmt.body, stmt.orelse] if truth is None else [stmt.body if truth else stmt.orelse]
            return any(self._may_end(inner, exits) for branch in branches for inner in branch)
        if isinstance(stmt, (ast.With, ast.AsyncWith)):
            return any(self._may_end(inner, exits) for inner in stmt.body)
        if isinstance(stmt, (ast.Try, ast.TryStar)):
            blocks = [stmt.body, stmt.orelse, stmt.finalbody, *(handler.body for handler in stmt.handlers)]
            return any(self._may_end(inner, exits) for block in blocks for inner in block)
        if isinstance(stmt, ast.Match):
            return any(self._may_end(inner, exits) for case in stmt.cases for inner in case.body)
        if isinstance(stmt, (ast.For, ast.AsyncFor, ast.While)):
            if (
                isinstance(stmt, ast.While)
                and self._truth(stmt.test) is True
                and not any(self._may_end(inner, (ast.Break,)) for inner in stmt.body)
            ):
                return True
            outer = tuple(kind for kind in exits if kind not in (ast.Break, ast.Continue))
            return any(self._may_end(inner, outer) for inner in stmt.body) or any(
                self._may_end(inner, exits) for inner in stmt.orelse
            )
        return False

    def _exits_early(self, loop: ast.For | ast.AsyncFor) -> bool:
        """True when a loop can stop before its last element: a ``break``,
        ``return`` or ``raise`` in its body that the reader cannot rule
        out."""
        return any(self._may_end(stmt, LOOP_EXITS) for stmt in loop.body)

    def _truth(self, test: ast.expr) -> bool | None:
        """True or False when the reader can decide a test, else None."""
        if test not in self._truths:
            self._truths[test] = self._decide(test)
        return self._truths[test]

    def _decide(self, test: ast.expr) -> bool | None:
        if isinstance(test, ast.Constant):
            return bool(test.value)
        if isinstance(test, ast.UnaryOp) and isinstance(test.op, ast.Not):
            truth = self._decide(test.operand)
            return None if truth is None else not truth
        if isinstance(test, ast.Name):
            value = self._module_constant(test)
            if value is not None:
                return bool(value.value)
        return None

    def _module_constant(self, name: ast.Name) -> ast.Constant | None:
        """The constant a module-level name is bound to, when the module
        binds that name once (an assignment of a constant) and no
        function around ``name`` takes it as a parameter."""
        for scope in self._scopes(name):
            if isinstance(scope, (*FUNCTIONS, ast.Lambda)):
                args = scope.args
                if name.id in [a.arg for a in args.posonlyargs + args.args + args.kwonlyargs]:
                    return None
        tree = self.modules[self.module_name(name)]
        stores = [
            node
            for node in ast.walk(tree)
            if (isinstance(node, ast.Name) and node.id == name.id and not isinstance(node.ctx, ast.Load))
            or (isinstance(node, (ast.Global, ast.Nonlocal)) and name.id in node.names)
        ]
        if len(stores) != 1:
            return None
        statement = cast("ast.AST", self.parents.get(stores[0]))  # a Name or Global in a module has a parent
        if (
            self.parents.get(statement) is tree
            and _assigns(statement, name.id)
            and isinstance(statement.value, ast.Constant)
        ):
            return statement.value
        return None

    def _may(self, node: ast.AST) -> bool:
        """True when a run can reach ``node``: no dead branch holds it, and
        the function or lambda it is in is reachable from a steps entry."""
        for up in (node, *self._ancestors(node)):
            if up in self._dead:
                return False
            if isinstance(up, UNITS):
                return up in self._reachable
        return True

    def _live(self, node: ast.AST) -> bool:
        """True when ``node`` runs each time the function or lambda that
        holds it runs: _may holds, and no part a run can skip holds it
        (see _conditional)."""
        child: ast.AST | None = None
        for up in (node, *self._ancestors(node)):
            if up in self._dead or (child is not None and self._conditional(up, child)):
                return False
            if isinstance(up, UNITS):
                return up in self._reachable
            child = up
        return True

    def _conditional(self, parent: ast.AST, child: ast.AST) -> bool:
        """True when ``child`` is a part of ``parent`` that a run can skip:
        a branch of an ``if`` or an if-expression whose test the reader
        cannot decide, a part of ``and``/``or`` after the first, the body
        of a ``for`` loop the reader cannot see run (see _runs) or of a
        ``while`` loop whose test is not a constant true, an ``except``
        handler, a ``match`` case, a comprehension's element, conditions
        and later loops, an ``assert`` message; and a statement after one
        that can end its block early (see _may_end)."""
        if child in self._after_exit:
            return True
        if isinstance(parent, (ast.If, ast.IfExp)):
            return child is not parent.test and self._truth(parent.test) is None
        if isinstance(parent, ast.BoolOp):
            return child is not parent.values[0]
        if isinstance(parent, (ast.For, ast.AsyncFor)):
            return any(child is stmt for stmt in parent.body) and not self._runs(parent)
        if isinstance(parent, ast.While):
            return any(child is stmt for stmt in parent.body) and self._truth(parent.test) is not True
        if isinstance(parent, (ast.Try, ast.TryStar)):
            return any(child is handler for handler in parent.handlers)
        if isinstance(parent, ast.Match):
            return child is not parent.subject
        if isinstance(parent, COMPREHENSIONS):
            return child is not parent.generators[0]
        if isinstance(parent, ast.comprehension):
            return any(child is test for test in parent.ifs)
        if isinstance(parent, ast.Assert):
            return child is parent.msg
        return False

    # -- what runs: the functions reachable from steps(s) ------------------
    def _unit_nodes(self, unit: ast.Module | Unit) -> list[ast.AST]:
        """The live nodes of a module, a function or a lambda (see _live),
        not those inside the functions and lambdas it defines."""
        found: list[ast.AST] | None
        found = self._unit_lists.get(unit)
        if found is None:
            found = self._unit_lists[unit] = []
            stack = list(ast.iter_child_nodes(unit))
            while stack:
                node = stack.pop()
                if node in self._dead:
                    continue
                found.append(node)
                if not isinstance(node, UNITS):
                    stack.extend(child for child in ast.iter_child_nodes(node) if not self._conditional(node, child))
        return found

    def _where(self, node: Unit) -> tuple[str, int, int]:
        return self.module_name(node), node.lineno, node.col_offset

    def _reach(self) -> None:
        """Grow the reachable functions and lambdas, and each one's live
        callers, until nothing new is reached. A parameter's class comes
        from its callers, so each round can reach more. The units are read
        in source order, and the callers are compared as sets, so a round
        that adds nothing ends the loop. Which loops run depends on what
        is reached, so each round reads the units afresh."""
        for _ in range(MAX_ROUNDS):
            self._unit_lists.clear()
            self._runs_memo.clear()
            self._text_search.forget()
            self._class_search.forget()
            reached: set[Unit] = set(self._entries)
            callers: dict[Unit, list[ast.Call]] = {}
            for unit in [*self.modules.values(), *sorted(self._reachable, key=self._where)]:
                funcs = set()
                for node in self._unit_nodes(unit):
                    if isinstance(node, ast.Call):
                        funcs.add(node.func)
                        for target in self._targets(node):
                            reached.add(target)
                            callers.setdefault(target, []).append(node)
                    elif isinstance(node, ast.Lambda) and self._passed(node):
                        reached.add(node)
                for node in self._unit_nodes(unit):
                    if (
                        isinstance(node, (ast.Name, ast.Attribute))
                        and isinstance(node.ctx, ast.Load)
                        and node not in funcs
                    ):
                        reached.update(self._referenced(node))
            reached |= self._reachable
            settled = {target: set(calls) for target, calls in callers.items()}
            if reached == self._reachable and settled == {t: set(c) for t, c in self._callers.items()}:
                return
            self._reachable, self._callers = reached, callers
        raise AuditError("the reachable functions did not settle in %d rounds" % MAX_ROUNDS)

    def _passed(self, lam: ast.Lambda) -> bool:
        """True when a lambda is called or passed on where it is made. It
        is not when its value is dropped (a bare statement or an if test),
        or bound to plain names: then it runs when a name is called or
        passed (see _named)."""
        node: ast.AST = lam
        parent = self.parents[node]
        while isinstance(parent, (ast.BoolOp, ast.IfExp)):
            if isinstance(parent, ast.IfExp) and node is parent.test:
                return False
            node, parent = parent, self.parents[parent]
        if isinstance(parent, ast.Expr):
            return False
        return not (isinstance(parent, ast.Assign) and all(isinstance(t, ast.Name) for t in parent.targets))

    def _referenced(self, node: ast.Name | ast.Attribute) -> list[Unit]:
        """The functions a name or attribute names as a value (a callback)."""
        if isinstance(node, ast.Name):
            return self._named(node)
        module = self._module_ref(node.value)
        if module is not None:
            return self._module_defs(module, node.attr)
        return [m for cls in self._instances(node.value) if (m := self._lookup(cls, node.attr)) is not None]

    def _targets(self, call: ast.Call) -> list[Unit]:
        """The function defs and lambdas a call can run (functions and
        methods of the scenarios only; a class's ``__init__``)."""
        f = call.func
        if isinstance(f, ast.Lambda):
            return [f]
        if isinstance(f, ast.Name):
            return self._named(f)
        if not isinstance(f, ast.Attribute):
            return []
        module = self._module_ref(f.value)
        if module is not None:
            return self._module_defs(module, f.attr)
        cls = self._class_ref(f.value)
        if cls is not None:
            method = self._lookup(cls, f.attr)
            return [method] if method is not None else []
        return [m for cls in self._instances(f.value) if (m := self._lookup(cls, f.attr)) is not None]

    def _defs(self, scope: ast.Module | Function | ast.ClassDef) -> dict[str, Def]:
        """{name: the first function or class a scope's body defines}."""
        found: dict[str, Def] | None
        found = self._def_maps.get(scope)
        if found is None:
            found = self._def_maps[scope] = {}
            for node in scope.body:
                if isinstance(node, (*FUNCTIONS, ast.ClassDef)):
                    found.setdefault(node.name, node)
        return found

    def _run(self, node: Def | None) -> list[Unit]:
        """What calling a def runs: a function, or a class's ``__init__``."""
        if isinstance(node, ast.ClassDef):
            node = self._lookup(node, "__init__")
        return [node] if node is not None else []

    def _named(self, name: ast.Name) -> list[Unit]:
        """The function a plain name resolves to, a class's ``__init__``,
        or the lambdas a live assignment binds to it."""
        for scope in self._scopes(name):
            if isinstance(scope, ast.Lambda):
                continue
            node = self._defs(scope).get(name.id)
            if node is not None:
                return self._run(node)
            one = self._one(self._reaching(scope, name.id, name) or frozenset(), name.id)
            bound: list[Unit] = []
            if one is not None and _assigns(one[1], name.id) and self._may(one[1]):
                bound = list(_lambdas(one[1].value))
            if bound:
                return bound
            if isinstance(scope, ast.Module):
                imported = self._imports(self.module_name(scope)).get(name.id)
                if imported is not None and imported[1] is not None:
                    return self._module_defs(*imported)
        return []

    def _module_defs(self, module: str, name: str | None) -> list[Unit]:
        node = self._defs(self.modules[module]).get(cast("str", name))  # callers pass a name, never None
        return self._run(node) if node is not None else []

    def _imports(self, module: str) -> dict[str, tuple[str, str | None]]:
        """{local name: (scenario module, name in it or None for the module
        itself)} for a module's imports of other scenario modules."""
        if module in self._import_maps:
            return self._import_maps[module]
        found: dict[str, tuple[str, str | None]]
        found = self._import_maps[module] = {}
        for node in self.modules[module].body:
            if isinstance(node, ast.ImportFrom):
                source = node.module.split(".")[-1] if node.module else None
                for alias in node.names:
                    local = alias.asname or alias.name
                    if source in self.modules:
                        found[local] = (source, alias.name)
                    elif alias.name in self.modules:
                        found[local] = (alias.name, None)
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    stem = alias.name.split(".")[-1]
                    if alias.asname and stem in self.modules:
                        found[alias.asname] = (stem, None)
        return found

    def _module_ref(self, expr: ast.expr) -> str | None:
        """The scenario module a name stands for, or None."""
        if not isinstance(expr, ast.Name):
            return None
        imported = self._imports(self.module_name(expr)).get(expr.id)
        if imported is not None:
            return imported[0] if imported[1] is None else None
        return expr.id if expr.id in self.modules else None

    def _class_ref(self, expr: ast.expr) -> ast.ClassDef | None:
        """The class a name or ``module.Name`` stands for, or None."""
        if isinstance(expr, ast.Name):
            for scope in self._scopes(expr):
                if isinstance(scope, ast.Lambda):
                    continue
                node = self._defs(scope).get(expr.id)
                if node is not None:
                    return node if isinstance(node, ast.ClassDef) else None
                if isinstance(scope, ast.Module):
                    imported = self._imports(self.module_name(scope)).get(expr.id)
                    if imported is not None and imported[1] is not None:
                        return self._module_class(*imported)
            return None
        if isinstance(expr, ast.Attribute):
            module = self._module_ref(expr.value)
            if module is not None:
                return self._module_class(module, expr.attr)
        return None

    def _module_class(self, module: str, name: str | None) -> ast.ClassDef | None:
        node = self._defs(self.modules[module]).get(cast("str", name))  # callers pass a name, never None
        return node if isinstance(node, ast.ClassDef) else None

    def _lookup(self, cls: ast.ClassDef | None, name: str) -> Function | None:
        """The method ``name`` that class ``cls`` runs (its own, or the
        nearest base class's), or None."""
        seen: set[ast.ClassDef] = set()
        while cls is not None and cls not in seen:
            seen.add(cls)
            for node in cls.body:
                if isinstance(node, FUNCTIONS) and node.name == name:
                    return node
            cls = self._bases.get(cls)
        return None

    def _receivers(self, method: Function) -> set[ast.ClassDef]:
        """The classes whose instances a method runs on, read from its live
        callers: ``x.method(...)`` runs on x's classes, ``Cls(...)`` on Cls
        (for ``__init__``), and ``Cls.method(x, ...)`` on x's classes."""
        found: set[ast.ClassDef] = set()
        for call in self._callers.get(method, []):
            f = call.func
            if isinstance(f, ast.Attribute):
                if self._class_ref(f.value) is not None:
                    if call.args:
                        found |= self._instances(call.args[0])
                else:
                    found |= self._instances(f.value)
            made = self._class_ref(f)
            if made is not None:
                found.add(made)
        return found

    def _instances(self, expr: ast.expr) -> set[ast.ClassDef]:
        """The classes whose instance an expression can be (scenario
        classes only)."""
        search = self._class_search
        return search.run(id(expr), len(search.busy), lambda: self._instances_of(expr))

    def _instances_of(self, expr: ast.expr) -> set[ast.ClassDef]:
        if isinstance(expr, ast.Call):
            cls = self._class_ref(expr.func)
            if cls is not None:
                return {cls}
            found: set[ast.ClassDef] = set()
            for func in self._targets(expr):
                returns = self._returns(func)
                if len(returns) == 1:
                    found |= self._instances(returns[0])
            return found
        if not isinstance(expr, ast.Name):
            return set()
        if expr.id == "self":
            for func in self._ancestors(expr):
                if isinstance(func, FUNCTIONS) and self._owner(func) is not None and self._params(func)[:1] == ["self"]:
                    return self._receivers(func)
            return set()
        for scope in self._scopes(expr):
            reaching = self._reaching(scope, expr.id, expr)
            if reaching is not None:
                one = self._one(reaching, expr.id)
                return self._binding_instances(one, expr.id) if one is not None else set()
        return set()

    def _binding_instances(self, binding: Binding, name: str) -> set[ast.ClassDef]:
        """The classes one binding gives ``name``: a parameter's from its
        callers' arguments, an assignment's from its value."""
        kind, node = binding
        found: set[ast.ClassDef] = set()
        if kind == "param":
            arguments, _missing = self._arguments(cast("Unit", node), name)  # a "param" binding holds its function
            for arg in arguments:
                found |= self._instances(arg)
        elif kind == "bind" and _assigns(node, name):
            found = self._instances(node.value)
        return found

    # -- step lines -------------------------------------------------------
    def step_lines(self) -> Iterator[ast.expr]:
        """The line expression of every live s.cmd, s.send and s.final call."""
        for call in self._calls:
            line = _step_line(call)
            if line is not None and self._live(call):
                yield line

    def typed_words(self) -> set[str]:
        """The words of the live step lines."""
        words: set[str] = set()
        for line in self.step_lines():
            words |= self.words(line)
        return words

    # -- loops that run ---------------------------------------------------
    def _runs(self, loop: ast.For | ast.AsyncFor) -> bool:
        """True when the reader can see that a ``for`` loop's iterable is
        not empty (see _nonempty), so its body runs."""
        if loop not in self._runs_memo:
            self._runs_memo[loop] = self._nonempty(loop.iter)
        return self._runs_memo[loop]

    def _nonempty(self, expr: ast.expr) -> bool:
        """True when every value ``expr`` can have is a non-empty sequence:
        a non-empty literal; a name whose every binding is one (a
        parameter through its callers and default; ``+=`` on a list), or a
        list with a live append; ``enumerate``, ``sorted`` and the like of
        one, or a dict's ``items``; a function that returns one; a range of
        known positive numbers; an if-expression whose test the reader can
        decide (also ``name is None``, from the name's values), or both of
        its branches; ``+`` with one."""
        if id(expr) in self._busy_proof:
            return False
        self._busy_proof.add(id(expr))
        try:
            return self._nonempty_of(expr)
        finally:
            self._busy_proof.discard(id(expr))

    def _nonempty_of(self, expr: ast.expr) -> bool:
        if isinstance(expr, (ast.Tuple, ast.List, ast.Set)):
            return any(not isinstance(item, ast.Starred) or self._nonempty(item.value) for item in expr.elts)
        if isinstance(expr, ast.Dict):
            return any(key is not None or self._nonempty(value) for key, value in zip(expr.keys, expr.values))
        if isinstance(expr, ast.Constant):
            return isinstance(expr.value, (str, bytes)) and bool(expr.value)
        if isinstance(expr, ast.IfExp):
            truth = self._truth(expr.test)
            if truth is None:
                truth = self._is_none(expr.test)
            if truth is not None:
                return self._nonempty(expr.body if truth else expr.orelse)
            return self._nonempty(expr.body) and self._nonempty(expr.orelse)
        if isinstance(expr, ast.BinOp) and isinstance(expr.op, ast.Add):
            return self._nonempty(expr.left) or self._nonempty(expr.right)
        if isinstance(expr, (ast.Name, ast.Attribute)):
            reaching, name = self._reaching_at(expr)
            if reaching and all(self._binding_nonempty(binding, name) for binding in _ordered(reaching)):
                return True
            return isinstance(expr, ast.Name) and self._appended(expr)
        if isinstance(expr, ast.Call):
            return self._nonempty_call(expr)
        return False

    def _nonempty_call(self, call: ast.Call) -> bool:
        f = call.func
        if isinstance(f, ast.Name) and f.id == "range" and not call.keywords:
            bounds = [self._ints(arg) for arg in call.args]
            if len(bounds) == 1 and bounds[0] is not None:
                return min(bounds[0]) > 0
            if len(bounds) == 2 and bounds[0] is not None and bounds[1] is not None:
                return max(bounds[0]) < min(bounds[1])
            return False
        if isinstance(f, ast.Name) and f.id in SAME_SIZE and call.args:
            return all(self._nonempty(arg) for arg in call.args)
        if isinstance(f, ast.Attribute) and f.attr in ("items", "keys", "values") and not call.args:
            return self._nonempty(f.value)
        if isinstance(f, ast.Attribute) and f.attr == "fromkeys" and call.args:
            return self._nonempty(call.args[0])
        targets = self._targets(call)
        return bool(targets) and all(
            (returns := self._returns(func)) and all(self._nonempty(value) for value in returns) for func in targets
        )

    def _binding_nonempty(self, binding: Binding, name: str) -> bool:
        """True when one binding gives ``name`` only non-empty values."""
        kind, node = binding
        if kind == "bind" and isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Add):
            if self._nonempty(node.value):
                return True
            if id(node) in self._busy_proof:
                return False
            self._busy_proof.add(id(node))
            try:
                before = _ordered(self._before(node, name))
                return bool(before) and all(self._binding_nonempty(b, name) for b in before)
            finally:
                self._busy_proof.discard(id(node))
        values = self._binding_values(binding, name)
        return bool(values) and all(self._nonempty(value) for value in values or ())

    def _appended(self, name: ast.Name) -> bool:
        """True when the scope that binds ``name`` (or a function inside
        it) has a live ``append`` or ``insert`` on it, or an ``extend``
        with a non-empty value."""
        for scope in self._scopes(name):
            if name.id not in self._local_names(scope):
                continue
            for node in ast.walk(scope):
                if (
                    isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Attribute)
                    and isinstance(node.func.value, ast.Name)
                    and node.func.value.id == name.id
                    and node.args
                    and self._may(node)
                    and (
                        node.func.attr in ("append", "insert")
                        or (node.func.attr == "extend" and self._nonempty(node.args[0]))
                    )
                ):
                    return True
            return False
        return False

    def _ints(self, expr: ast.expr) -> set[int] | None:
        """Every number ``expr`` can be, or None when the reader cannot
        list them: an int literal, a name whose every value is one, or
        ``+``, ``-``, ``*`` or ``//`` of those."""
        if isinstance(expr, ast.Constant):
            value = expr.value
            return {value} if isinstance(value, int) and not isinstance(value, bool) else None
        if isinstance(expr, ast.UnaryOp) and isinstance(expr.op, ast.USub):
            inner = self._ints(expr.operand)
            return None if inner is None else {-number for number in inner}
        if isinstance(expr, ast.BinOp):
            left, right = self._ints(expr.left), self._ints(expr.right)
            if left is None or right is None:
                return None
            results: set[int] = set()
            for a in left:
                for b in right:
                    result = _arithmetic(expr.op, a, b)
                    if result is None:
                        return None
                    results.add(result)
            return results
        if isinstance(expr, (ast.Name, ast.Attribute)) and id(expr) not in self._busy_proof:
            self._busy_proof.add(id(expr))
            try:
                values = self._values(expr)
                found: set[int] = set()
                for value in values or ():
                    numbers = self._ints(value)
                    if numbers is None:
                        return None
                    found |= numbers
                return found if values else None
            finally:
                self._busy_proof.discard(id(expr))
        return None

    def _is_none(self, test: ast.expr) -> bool | None:
        """``name is None`` or ``name is not None``, decided from every
        value the name can have, or None."""
        if not (
            isinstance(test, ast.Compare)
            and len(test.ops) == 1
            and isinstance(test.ops[0], (ast.Is, ast.IsNot))
            and isinstance(test.comparators[0], ast.Constant)
            and test.comparators[0].value is None
            and isinstance(test.left, (ast.Name, ast.Attribute))
        ):
            return None
        values = self._values(test.left)
        if not values:
            return None
        nones = [isinstance(value, ast.Constant) and value.value is None for value in values]
        literal = (ast.Constant, ast.List, ast.Tuple, ast.Dict, ast.Set, ast.JoinedStr)
        if all(nones):
            is_none = True
        elif not any(nones) and all(isinstance(value, literal) for value in values):
            is_none = False
        else:
            return None
        return is_none if isinstance(test.ops[0], ast.Is) else not is_none

    def _values(self, expr: ast.Name | ast.Attribute) -> list[ast.expr] | None:
        """Every expression a name (or a scenario module's name) can hold
        at ``expr``, or None when the reader cannot list them all."""
        reaching, name = self._reaching_at(expr)
        if reaching is None:
            return None
        values: list[ast.expr] = []
        for binding in _ordered(reaching):
            got = self._binding_values(binding, name)
            if got is None:
                return None
            values += got
        return values

    def _binding_values(self, binding: Binding, name: str) -> list[ast.expr] | None:
        """The expressions one binding can give ``name``: an assignment's
        value, a parameter's arguments (and its default when a caller
        leaves it out), a loop target's elements of a literal sequence;
        None for any other binding."""
        kind, node = binding
        if kind == "bind" and _assigns(node, name):
            return [node.value]
        if kind == "param":
            func = cast("Unit", node)  # a "param" binding holds its function
            calls = self._callers.get(func, [])
            if any(isinstance(arg, ast.Starred) for call in calls for arg in call.args) or any(
                keyword.arg is None for call in calls for keyword in call.keywords
            ):
                return None
            arguments, missing = self._arguments(func, name)
            default = self._default(func, name)
            if missing and default is None:
                return None
            return [*arguments, default] if missing and default is not None else arguments
        if kind == "bind" and isinstance(node, (ast.For, ast.AsyncFor)):
            path = _target_path(node.target, name)
            seq = self._literal(node.iter)
            if path is None or not isinstance(seq, (ast.Tuple, ast.List)):
                return None
            items: list[ast.expr] = []
            for item in seq.elts:
                for index in path:
                    item = self._literal(item)
                    if not isinstance(item, (ast.Tuple, ast.List)) or index >= len(item.elts):
                        return None
                    item = item.elts[index]
                if isinstance(item, ast.Starred):
                    return None
                items.append(item)
            return items
        return None

    def _reaching_at(self, expr: ast.Name | ast.Attribute) -> tuple[State | None, str]:
        """(the bindings that reach a name or a scenario module's name,
        the name), or (None, "") when the reader cannot place it."""
        if isinstance(expr, ast.Name):
            for scope in self._scopes(expr):
                reaching = self._reaching(scope, expr.id, expr)
                if reaching is not None:
                    return reaching, expr.id
            return None, ""
        module = self._module_ref(expr.value)
        if module is None:
            return None, ""
        return self._reaching(self.modules[module], expr.attr, None), expr.attr

    # -- the words an expression can give ---------------------------------
    def words(self, expr: ast.expr) -> set[str]:
        """The command words a whole line can have."""
        return {word for text, _closed in self.heads(expr) if (word := command_word(text)) is not None}

    def heads(self, expr: ast.expr, depth: int = 0) -> set[Head]:
        """The heads (see _cut) of the texts an expression can give."""
        return self._text_search.run(id(expr), depth, lambda: self._heads(expr, depth + 1))

    def _heads(self, expr: ast.expr, depth: int) -> set[Head]:
        parts = self._parts(expr)
        if parts is not None:
            return self._chain(parts, depth)
        if isinstance(expr, ast.Constant):
            if isinstance(expr.value, str):
                return {_cut(expr.value)}
            if isinstance(expr.value, int) and not isinstance(expr.value, bool):
                return {_cut(str(expr.value))}
        if isinstance(expr, ast.IfExp):
            truth = self._truth(expr.test)
            if truth is not None:
                return self.heads(expr.body if truth else expr.orelse, depth)
        if isinstance(expr, ast.Name):
            return self._name(expr, depth)
        if isinstance(expr, ast.Attribute):
            module = self._module_ref(expr.value)
            got = self._held(self.modules[module], expr.attr, depth, None) if module is not None else None
            if got is not None:
                return got
        if isinstance(expr, ast.Subscript) and isinstance(expr.slice, ast.Constant):
            seq = self._literal(expr.value)
            index = expr.slice.value
            if (
                isinstance(seq, (ast.Tuple, ast.List))
                and isinstance(index, int)
                and -len(seq.elts) <= index < len(seq.elts)
            ):
                return self.heads(seq.elts[index], depth)
        if isinstance(expr, ast.Call) and isinstance(expr.func, ast.Attribute) and expr.func.attr == "format":
            return self._format_name(expr, depth)
        self.unresolved.append(expr)
        return set()

    # -- a line built from pieces -----------------------------------------
    def _parts(self, expr: ast.expr) -> list[Part] | None:
        """A built line as its pieces, in order: ("text", str), ("expr",
        node) or ("bad", node) for a piece the reader cannot follow; None
        when ``expr`` is not built from pieces."""
        if isinstance(expr, ast.BinOp) and isinstance(expr.op, ast.Add):
            return self._piece(expr.left) + self._piece(expr.right)
        if isinstance(expr, ast.JoinedStr):
            parts: list[Part] = []
            for part in expr.values:
                if isinstance(part, ast.Constant):
                    parts.append(("text", cast("str", part.value)))  # an f-string's text pieces are str
                elif (
                    isinstance(part, ast.FormattedValue)
                    and part.conversion in (-1, ord("s"))
                    and part.format_spec is None
                ):
                    parts.append(("expr", part.value))
                else:
                    parts.append(("bad", part))
            return parts
        if (
            isinstance(expr, ast.BinOp)
            and isinstance(expr.op, ast.Mod)
            and isinstance(expr.left, ast.Constant)
            and isinstance(expr.left.value, str)
        ):
            return self._percent(expr)
        if (
            isinstance(expr, ast.Call)
            and isinstance(expr.func, ast.Attribute)
            and expr.func.attr == "format"
            and isinstance(expr.func.value, ast.Constant)
            and isinstance(expr.func.value.value, str)
        ):
            return self._format_parts(expr)
        return None

    def _piece(self, expr: ast.expr) -> list[Part]:
        parts = self._parts(expr)
        return parts if parts is not None else [("expr", expr)]

    def _percent(self, expr: ast.BinOp) -> list[Part]:
        """The pieces of ``"..." % values``: plain ``%s``, ``%d`` and ``%i``
        only (a width or flag can add spaces)."""
        fmt = cast("str", cast("ast.Constant", expr.left).value)  # _parts checked: a str constant
        values = expr.right.elts if isinstance(expr.right, ast.Tuple) else [expr.right]
        if any(isinstance(v, ast.Starred) for v in values):
            return [("bad", expr)]
        parts: list[Part] = []
        at, index = 0, 0
        for match in PERCENT_RE.finditer(fmt):
            parts.append(("text", fmt[at : match.start()]))
            at = match.end()
            key, flags, width, precision, conversion = match.groups()
            plain = not (key or flags or width or precision)
            if conversion == "%" and plain:
                parts.append(("text", "%"))
                continue
            if not plain or conversion not in "sdi" or index >= len(values):
                parts.append(("bad", expr))
                return parts
            parts.append(("expr", values[index]))
            index += 1
        parts.append(("text", fmt[at:]))
        return parts

    def _format_parts(self, call: ast.Call) -> list[Part]:
        """The pieces of ``"...".format(...)``: plain fields only."""
        if any(isinstance(a, ast.Starred) for a in call.args) or any(kw.arg is None for kw in call.keywords):
            return [("bad", call)]
        try:
            # _parts checked: the template is a str constant.
            parsed = list(
                string.Formatter().parse(
                    cast("str", cast("ast.Constant", cast("ast.Attribute", call.func).value).value)
                )
            )
        except ValueError:
            return [("bad", call)]
        parts: list[Part] = []
        auto = 0
        for literal, field, spec, conversion in parsed:
            parts.append(("text", literal))
            if field is None:
                continue
            value = None
            if field == "":
                value = call.args[auto] if auto < len(call.args) else None
                auto += 1
            elif field.isdigit():
                value = call.args[int(field)] if int(field) < len(call.args) else None
            elif field.isidentifier():
                value = next((kw.value for kw in call.keywords if kw.arg == field), None)
            if value is None or spec or conversion not in (None, "s"):
                parts.append(("bad", call))
                return parts
            parts.append(("expr", value))
        return parts

    def _chain(self, parts: list[Part], depth: int) -> set[Head]:
        """Glue the pieces in order. A head that closes is done; an open one
        takes the next piece. A piece the reader cannot follow ends every
        head still open: its word could run on into that piece."""
        done, current = set(), {""}
        for kind, value in parts:
            if not current:
                break
            if kind == "text":
                pieces = {_cut(cast("str", value))}  # a "text" part holds a str
            elif kind == "expr":
                pieces = self.heads(cast("ast.expr", value), depth)  # an "expr" part holds an expression
            else:
                self.unresolved.append(cast("ast.AST", value))  # a "bad" part holds a node
                pieces = set()
            following: set[str] = set()
            for text in current:
                for piece, _closed in pieces:
                    head, closed = _cut(text + piece)
                    (done if closed else following).add(head)
            current = following
        return {(head, True) for head in done} | {(head, False) for head in current}

    def _format_name(self, call: ast.Call, depth: int) -> set[Head]:
        """``name.format(...)``: the template's own heads, when no field
        is in them."""
        heads: set[Head] = set()
        for text, closed in self.heads(cast("ast.Attribute", call.func).value, depth):  # _heads checked
            if "{" in text or "}" in text:
                self.unresolved.append(call)
            else:
                heads.add((text, closed))
        return heads

    # -- names ------------------------------------------------------------
    def _name(self, expr: ast.Name, depth: int) -> set[Head]:
        for scope in self._scopes(expr):
            got = self._held(scope, expr.id, depth, expr)
            if got is not None:
                return got
        self.unresolved.append(expr)
        return set()

    def _held(self, scope: Scope, name: str, depth: int, use: ast.AST | None) -> set[Head] | None:
        """The heads ``name`` can hold at ``use``, or None when ``scope``
        does not bind it. It reads the one binding that reaches ``use``
        (see _one)."""
        reaching = self._reaching(scope, name, use)
        if reaching is None:
            return None
        one = self._one(reaching, name)
        return self._binding_heads(one, name, depth) if one is not None else set()

    def _one(self, reaching: State, name: str) -> Binding | None:
        """The binding to read ``name`` from: the only one that reaches the
        read, or the first when every one assigns the same constant; else
        None. Several bindings reach a read only through paths a run picks
        one of, and each one can give values from many runs (every caller,
        every element), so no mix of them is safe: a word common to them
        all can still be one that no run types."""
        bindings = _ordered(reaching)
        if len(bindings) == 1:
            return bindings[0]
        constants = {
            (type(node.value.value), node.value.value)
            for _kind, node in bindings
            if _assigns(node, name) and isinstance(node.value, ast.Constant)
        }
        everyone = all(_assigns(node, name) and isinstance(node.value, ast.Constant) for _kind, node in bindings)
        return bindings[0] if bindings and everyone and len(constants) == 1 else None

    def _binding_heads(self, binding: Binding, name: str, depth: int) -> set[Head]:
        """The heads one binding gives ``name``. A ``+=`` keeps only the
        closed heads of what it extends: an open word could run on into
        what is added. A binding the reader cannot follow gives none."""
        kind, node = binding
        if kind == "param":
            return self._param(cast("Unit", node), name, depth)  # a "param" binding holds its function
        if kind == "last":
            return set()
        if _assigns(node, name):
            return self.heads(node.value, depth)
        if isinstance(node, (ast.For, ast.AsyncFor, ast.comprehension)):
            if isinstance(node, (ast.For, ast.AsyncFor)) and self._exits_early(node):
                return set()  # a run can stop before the later elements
            path = _target_path(node.target, name)
            return self._loop(node.iter, path, depth) if path is not None else set()
        if isinstance(node, ast.AugAssign):
            search = self._text_search
            if not search.enter(id(node)):
                return set()
            try:
                before = self._one(self._before(node, name), name)
                heads = self._binding_heads(before, name, depth) if before is not None else set()
                return {head for head in heads if head[1]}
            finally:
                search.leave(id(node))
        if isinstance(node, ast.ImportFrom) and node.module:
            source = node.module.split(".")[-1]
            for alias in node.names:
                if (alias.asname or alias.name) == name and source in self.modules:
                    return self._held(self.modules[source], alias.name, depth, None) or set()
        return set()

    def _before(self, node: ast.AugAssign, name: str) -> State:
        """The bindings a ``+=`` on ``name`` extends."""
        flow = self._flow(self._scopes(node)[0], name)
        return frozenset(flow.uses.get(node, ()))

    def _reaching(self, scope: Scope, name: str, use: ast.AST | None) -> State | None:
        """The bindings of ``name`` in ``scope`` that can hold its value at
        ``use``, read in statement order (see _Flow), or None when the
        scope does not bind the name. A function reads a module name as the
        module's code leaves it (``use`` None is such a read). A nested
        function or lambda reads a name of the function around it when it
        runs, so any binding can reach it, and a loop target as the
        element the loop ended on."""
        made = self._comprehension(use, name, scope)
        if made is not None:
            return frozenset({("bind", made)})
        if name not in self._local_names(scope):
            return None
        flow = self._flow(scope, name)
        if use is not None and use in flow.uses:
            return frozenset(flow.uses[use])
        if isinstance(scope, ast.Module):
            return flow.end or frozenset()
        entry: State = frozenset({("param", scope)}) if name in self._params(scope) else frozenset()
        return entry | _last(frozenset(flow.made))

    def _flow(self, scope: Scope, name: str) -> _Flow:
        found = self._flows.get((scope, name))
        if found is None:
            found = self._flows[(scope, name)] = _Flow(name, self._dead, self._truth)
            entry: State = frozenset()
            if not isinstance(scope, ast.Module) and name in self._params(scope):
                entry = frozenset({("param", scope)})
            if isinstance(scope, ast.Lambda):
                found.end = found.expr(scope.body, entry)
            else:
                found.end = found.block(scope.body, entry)
        return found

    def _local_names(self, scope: Scope) -> set[str]:
        """The names a scope binds, dead code included: Python makes each
        one local to it. A comprehension's targets are its own."""
        found: set[str] | None
        found = self._name_sets.get(scope)
        if found is None:
            found = self._name_sets[scope] = set() if isinstance(scope, ast.Module) else set(self._params(scope))
            stack = [scope.body] if isinstance(scope, ast.Lambda) else list(ast.iter_child_nodes(scope))
            while stack:
                node = stack.pop()
                if isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Load):
                    found.add(node.id)
                elif isinstance(node, (*FUNCTIONS, ast.ClassDef)):
                    found.add(node.name)
                    continue
                elif isinstance(node, ast.Lambda):
                    continue
                elif isinstance(node, (ast.Import, ast.ImportFrom)):
                    found.update(alias.asname or alias.name.split(".")[0] for alias in node.names)
                elif isinstance(node, (ast.ExceptHandler, ast.MatchAs, ast.MatchStar)) and node.name:
                    found.add(node.name)
                elif isinstance(node, ast.MatchMapping) and node.rest:
                    found.add(node.rest)
                elif isinstance(node, ast.comprehension):
                    stack.extend([node.iter, *node.ifs])
                    continue
                stack.extend(ast.iter_child_nodes(node))
        return found

    def _comprehension(self, use: ast.AST | None, name: str, scope: Scope) -> ast.comprehension | None:
        """The comprehension generator that binds ``name`` around ``use``,
        or None. A comprehension's first iterable is read outside it."""
        if use is None:
            return None
        child: ast.AST = use
        iter_of: ast.comprehension | None = None
        for up in self._ancestors(use):
            if up is scope:
                return None
            if isinstance(up, ast.comprehension):
                iter_of = up if child is up.iter else None
            else:
                if isinstance(up, COMPREHENSIONS) and iter_of is not up.generators[0]:
                    for generator in up.generators:
                        if _target_path(generator.target, name) is not None:
                            return generator
                iter_of = None
            child = up
        return None

    def _own_nodes(self, scope: Scope) -> Iterator[ast.AST]:
        """The nodes of a function, not those of the functions inside it."""
        stack = list(ast.iter_child_nodes(scope))
        while stack:
            node = stack.pop()
            yield node
            if not isinstance(node, (*FUNCTIONS, ast.Lambda, ast.ClassDef)):
                stack.extend(ast.iter_child_nodes(node))

    def _returns(self, func: Unit) -> list[ast.expr]:
        """The live return values of a function, or a lambda's body."""
        if isinstance(func, ast.Lambda):
            return [func.body]
        return [
            node.value
            for node in self._own_nodes(func)
            if isinstance(node, ast.Return) and node.value is not None and self._may(node)
        ]

    def _params(self, func: Unit) -> list[str]:
        args = func.args
        return [a.arg for a in args.posonlyargs + args.args + args.kwonlyargs]

    def _arguments(self, func: Unit, name: str) -> tuple[list[ast.expr], bool]:
        """([the argument expression each live caller passes for a
        parameter], True when some caller can leave it out). A caller whose
        argument the reader cannot place is unresolved."""
        args = func.args
        positional = [a.arg for a in args.posonlyargs + args.args]
        index = positional.index(name) if name in positional else None
        bound = self._owner(func) is not None and positional[:1] == ["self"]
        calls = self._callers.get(func, [])
        found: list[ast.expr] = []
        missing = not calls or func in self._entries
        for call in calls:
            arg = next((kw.value for kw in call.keywords if kw.arg == name), None)
            if arg is None and index is not None:
                unbound = isinstance(call.func, ast.Attribute) and self._class_ref(call.func.value) is not None
                at = index - 1 if bound and not unbound else index
                if any(isinstance(a, ast.Starred) for a in call.args[: at + 1]):
                    self.unresolved.append(call)
                    continue
                if 0 <= at < len(call.args):
                    arg = call.args[at]
            if arg is not None:
                found.append(arg)
            elif any(kw.arg is None for kw in call.keywords):
                self.unresolved.append(call)
            else:
                missing = True
        return found, missing

    def _default(self, func: Unit, name: str) -> ast.expr | None:
        args = func.args
        positional = [a.arg for a in args.posonlyargs + args.args]
        if name in positional and args.defaults:
            index, first = positional.index(name), len(positional) - len(args.defaults)
            return args.defaults[index - first] if index >= first else None
        kwonly = [a.arg for a in args.kwonlyargs]
        return args.kw_defaults[kwonly.index(name)] if name in kwonly else None

    def _param(self, func: Unit, name: str, depth: int) -> set[Head]:
        arguments, missing = self._arguments(func, name)
        heads: set[Head] = set()
        for arg in arguments:
            heads |= self.heads(arg, depth)
        default = self._default(func, name)
        if missing and default is not None:
            heads |= self.heads(default, depth)
        return heads

    # -- sequences --------------------------------------------------------
    def _literal(self, expr: ast.expr) -> ast.expr:
        """The value a name holds, when the one binding that reaches it is
        an assignment; else the expression itself."""
        reaching: State | None = None
        name = ""
        if isinstance(expr, ast.Name):
            reaching = next(
                (got for scope in self._scopes(expr) if (got := self._reaching(scope, expr.id, expr)) is not None),
                None,
            )
            name = expr.id
        elif isinstance(expr, ast.Attribute) and (module := self._module_ref(expr.value)) is not None:
            reaching = self._reaching(self.modules[module], expr.attr, None)
            name = expr.attr
        if reaching is not None and len(reaching) == 1:
            ((_kind, node),) = reaching
            if _assigns(node, name):
                return node.value
        return expr

    def _loop(self, iterable: ast.expr, path: list[int], depth: int) -> set[Head]:
        """The heads of the loop target part at ``path`` (indexes into a
        tuple target) over ``iterable``."""
        if isinstance(iterable, ast.Call) and isinstance(iterable.func, ast.Name) and iterable.func.id == "enumerate":
            if path and path[0] == 1 and iterable.args:
                return self._elements(iterable.args[0], path[1:], depth)
            return set()
        if (
            isinstance(iterable, ast.Call)
            and isinstance(iterable.func, ast.Attribute)
            and iterable.func.attr == "items"
        ):
            table = self._literal(iterable.func.value)
            if isinstance(table, ast.Dict) and path:
                side = table.keys if path[0] == 0 else table.values
                heads: set[Head] = set()
                for item in side:
                    if item is not None:
                        heads |= self._at(item, path[1:], depth)
                return heads
        return self._elements(iterable, path, depth)

    def _elements(self, seq: ast.expr, path: list[int], depth: int) -> set[Head]:
        if not self._text_search.fits(depth):
            return set()
        depth += 1
        if isinstance(seq, ast.Name):
            return self._list_name(seq, path, depth)
        seq = self._literal(seq)
        if isinstance(seq, (ast.Tuple, ast.List, ast.Set)):
            heads: set[Head] = set()
            for item in seq.elts:
                heads |= self._at(item, path, depth)
            return heads
        if isinstance(seq, ast.BinOp) and isinstance(seq.op, ast.Add):
            return self._elements(seq.left, path, depth) | self._elements(seq.right, path, depth)
        if isinstance(seq, ast.Call):
            targets = self._targets(seq)
            if targets:
                heads = set()
                for func in targets:
                    returns = self._returns(func)
                    if len(returns) == 1:
                        heads |= self._elements(returns[0], path, depth)
                return heads
        self.unresolved.append(seq)
        return set()

    def _list_name(self, name: ast.Name, path: list[int], depth: int) -> set[Head]:
        """A list bound to a name: what it was assigned, and what the scope
        that binds it (or a function inside that scope) appends to it."""
        for scope in self._scopes(name):
            reaching = self._reaching(scope, name.id, name)
            if reaching is None:
                continue
            one = self._one(reaching, name.id)
            heads: set[Head] = self._binding_elements(one, name.id, path, depth) if one is not None else set()
            for node in ast.walk(scope):
                if (
                    isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Attribute)
                    and isinstance(node.func.value, ast.Name)
                    and node.func.value.id == name.id
                    and node.args
                    and self._may(node)
                ):
                    if node.func.attr == "append":
                        heads |= self._at(node.args[0], path, depth)
                    elif node.func.attr == "extend":
                        heads |= self._elements(node.args[0], path, depth)
            return heads
        self.unresolved.append(name)
        return set()

    def _binding_elements(self, binding: Binding, name: str, path: list[int], depth: int) -> set[Head]:
        """The heads of the elements one binding gives a list name: an
        assignment's value, or what a ``+=`` adds to the list it extends."""
        kind, node = binding
        if kind == "bind" and _assigns(node, name):
            return self._elements(node.value, path, depth)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Add) and self._text_search.enter(id(node)):
            try:
                one = self._one(self._before(node, name), name)
                before: set[Head] = self._binding_elements(one, name, path, depth) if one is not None else set()
                return before | self._elements(node.value, path, depth)
            finally:
                self._text_search.leave(id(node))
        return set()

    def _at(self, item: ast.expr, path: list[int], depth: int) -> set[Head]:
        for index in path:
            item = self._literal(item)
            if isinstance(item, (ast.Tuple, ast.List)) and index < len(item.elts):
                item = item.elts[index]
            else:
                self.unresolved.append(item)
                return set()
        return self.heads(item, depth)


def _lambdas(value: ast.expr) -> list[ast.Lambda]:
    """The lambda an assigned value is. A lambda that is one part of an
    ``or``/``and`` or one branch of an if-expression is not: a run can
    get another part."""
    return [value] if isinstance(value, ast.Lambda) else []


def _target_path(target: ast.expr, name: str) -> list[int] | None:
    """The indexes that reach ``name`` in a loop target, or None."""
    if isinstance(target, ast.Name):
        return [] if target.id == name else None
    if isinstance(target, (ast.Tuple, ast.List)):
        for index, part in enumerate(target.elts):
            sub = _target_path(part, name)
            if sub is not None:
                return [index] + sub
    return None


def _ordered(state: State) -> list[Binding]:
    """A state's bindings in source order, parameters first, so the reader
    always reads them in the same order."""

    def where(binding: Binding) -> tuple[bool, int, int, str]:
        kind, node = binding
        spot = node.target if isinstance(node, ast.comprehension) else node
        return (kind != "param", int(getattr(spot, "lineno", 0)), int(getattr(spot, "col_offset", 0)), kind)

    return sorted(state, key=where)


def _merge(*states: State | None) -> State | None:
    """Where paths meet: the union of the states of the paths that get
    there, or None when no path does."""
    going = [state for state in states if state is not None]
    return frozenset(binding for state in going for binding in state) if going else None


def _last(state: State, loop: ast.AST | None = None) -> State:
    """A state read after a loop (``loop``, or any loop when None): the
    loop's target holds the element the loop ended on."""
    return frozenset(
        ("last", node)
        if kind == "bind" and isinstance(node, (ast.For, ast.AsyncFor)) and loop in (None, node)
        else (kind, node)
        for kind, node in state
    )


class _Search[T]:
    """One kind of recursive search of the reader (the heads of a text, or
    the classes of an instance). It knows the nodes it is inside now: a
    path back to one of them is a cycle, and gives nothing. It stops past
    MAX_DEPTH. Either stop is a cut.

    It keeps the result of each node it finishes, and reuses it only when
    searching that node again would give the same result: no cut
    happened inside it, none of the nodes it went through is one the
    search is inside now (that would cut it), and its depth still fits
    under MAX_DEPTH. So keeping results changes no answer; it only stops
    the reader from walking the same paths again (the search is
    exponential in principle). What a search reads changes from one
    _reach round to the next, so each round forgets the kept results."""

    def __init__(self) -> None:
        self.busy: set[int] = set()
        self.trail: list[int] = []  # every node entered, in order
        self.cuts = 0
        self.deepest = 0
        self.kept: dict[int, tuple[frozenset[T], frozenset[int], int]] = {}  # node: (result, went through, height)

    def forget(self) -> None:
        self.kept.clear()
        self.trail.clear()

    def fits(self, depth: int) -> bool:
        """True when ``depth`` is within MAX_DEPTH; past it is a cut."""
        self.deepest = max(self.deepest, depth)
        if depth > MAX_DEPTH:
            self.cuts += 1
            return False
        return True

    def enter(self, key: int) -> bool:
        """Enter a node; False (a cut) when the search is inside it now."""
        if key in self.busy:
            self.cuts += 1
            return False
        self.busy.add(key)
        self.trail.append(key)
        return True

    def leave(self, key: int) -> None:
        self.busy.discard(key)

    def run(self, key: int, depth: int, compute: Callable[[], set[T]]) -> set[T]:
        """``compute()`` for the node ``key`` at ``depth``, or its kept
        result when that is the same."""
        kept = self.kept.get(key) if MEMO else None
        if kept is not None and key not in self.busy:
            result, through, height = kept
            if depth + height <= MAX_DEPTH and through.isdisjoint(self.busy):
                self.trail.extend(through)
                self.deepest = max(self.deepest, depth + height)
                return set(result)
        if not self.fits(depth) or not self.enter(key):
            return set()
        start, cuts, outer = len(self.trail) - 1, self.cuts, self.deepest
        self.deepest = depth
        try:
            result = compute()
        finally:
            self.leave(key)
        if MEMO and self.cuts == cuts:
            self.kept[key] = (frozenset(result), frozenset(self.trail[start:]), self.deepest - depth)
        self.deepest = max(outer, self.deepest)
        return result


class _Flow:
    """The bindings of one name that reach each read of it in one scope,
    in statement order. A state is the set of bindings that can hold the
    name's value at a point; None is a point no path reaches (after a
    return, raise, break or continue). Where the branches of an ``if``
    meet, the state is the union of theirs. A loop's body can run any
    number of times, so its state at the top grows until it settles.
    Dead statements never run."""

    def __init__(self, name: str, dead: set[ast.AST], truth: Callable[[ast.expr], bool | None]) -> None:
        self.name = name
        self.dead = dead
        self.truth = truth
        self.uses: dict[ast.AST, set[Binding]] = {}  # a read of the name (or a += on it): what reaches it
        self.made: set[Binding] = set()  # every binding the scope's code makes
        self.loops: list[tuple[list[State], list[State]]] = []  # (break states, continue states)
        self.end: State | None = None

    def bind(self, node: ast.AST) -> State:
        binding: Binding = ("bind", node)
        self.made.add(binding)
        return frozenset({binding})

    def binds(self, target: ast.expr) -> bool:
        """True when an assignment or loop target binds the name."""
        return any(
            isinstance(part, ast.Name) and part.id == self.name and isinstance(part.ctx, ast.Store)
            for part in ast.walk(target)
        )

    def block(self, stmts: list[ast.stmt], state: State | None) -> State | None:
        for stmt in stmts:
            if state is None:
                return None
            if stmt not in self.dead:
                state = self.stmt(stmt, state)
        return state

    def stmt(self, stmt: ast.stmt, state: State) -> State | None:
        if isinstance(stmt, (ast.Return, ast.Raise)):
            self.expr(stmt, state)
            return None
        if isinstance(stmt, (ast.Break, ast.Continue)):
            if self.loops:
                self.loops[-1][isinstance(stmt, ast.Continue)].append(state)
            return None
        if isinstance(stmt, ast.If):
            state = self.expr(stmt.test, state)
            truth = self.truth(stmt.test)
            if truth is None:
                return _merge(self.block(stmt.body, state), self.block(stmt.orelse, state))
            return self.block(stmt.body if truth else stmt.orelse, state)
        if isinstance(stmt, (ast.For, ast.AsyncFor)):
            state = self.expr(stmt.iter, state)
            return self.loop(stmt, state, self.bind(stmt) if self.binds(stmt.target) else None, None)
        if isinstance(stmt, ast.While):
            return self.loop(stmt, state, None, stmt.test)
        if isinstance(stmt, (ast.Try, ast.TryStar)):
            return self.attempt(stmt, state)
        if isinstance(stmt, (ast.With, ast.AsyncWith)):
            for item in stmt.items:
                state = self.expr(item.context_expr, state)
                if item.optional_vars is not None:
                    state = self.target(item.optional_vars, state, stmt)
            return self.block(stmt.body, state)
        if isinstance(stmt, ast.Match):
            return self.match(stmt, state)
        if isinstance(stmt, (*FUNCTIONS, ast.ClassDef)):
            for part in _made_with(stmt):
                state = self.expr(part, state)
            return self.bind(stmt) if stmt.name == self.name else state
        if isinstance(stmt, (ast.Import, ast.ImportFrom)):
            names = [alias.asname or alias.name.split(".")[0] for alias in stmt.names]
            return self.bind(stmt) if self.name in names else state
        if isinstance(stmt, ast.Assign):
            state = self.expr(stmt.value, state)
            for target in stmt.targets:
                state = self.target(target, state, stmt)
            return state
        if isinstance(stmt, ast.AnnAssign):
            if stmt.value is None:
                return state
            return self.target(stmt.target, self.expr(stmt.value, state), stmt)
        if isinstance(stmt, ast.AugAssign):
            state = self.expr(stmt.value, state)
            if isinstance(stmt.target, ast.Name) and stmt.target.id == self.name:
                self.uses.setdefault(stmt, set()).update(state)
                return self.bind(stmt)
            return self.expr(stmt.target, state)
        if isinstance(stmt, ast.Delete):
            state = self.expr(stmt, state)
            return frozenset() if any(isinstance(t, ast.Name) and t.id == self.name for t in stmt.targets) else state
        return self.expr(stmt, state)

    def target(self, target: ast.expr, state: State, stmt: ast.stmt) -> State:
        """An assignment target: binding the name, or reading it inside a
        subscript or an attribute target."""
        if isinstance(target, ast.Name):
            return self.bind(stmt) if target.id == self.name else state
        if isinstance(target, (ast.Tuple, ast.List)):
            for part in target.elts:
                state = self.target(part, state, stmt)
            return state
        if isinstance(target, ast.Starred):
            return self.target(target.value, state, stmt)
        return self.expr(target, state)

    def loop(
        self, stmt: ast.For | ast.AsyncFor | ast.While, state: State, target: State | None, test: ast.expr | None
    ) -> State | None:
        """A ``for`` (binding ``target``) or ``while`` (testing ``test``)
        loop: the body runs any number of times, and a ``break`` leaves it.
        ``while True`` leaves only by a ``break``."""
        breaks: list[State] = []
        continues: list[State] = []
        head = state
        while True:
            if test is not None:
                self.expr(test, head)
            self.loops.append((breaks, continues))
            out = self.block(stmt.body, target if target is not None else head)
            self.loops.pop()
            grown = _merge(head, out, *continues) or head
            if grown == head:
                break
            head = grown
        done = None if test is not None and self.truth(test) else self.block(stmt.orelse, _last(head, stmt))
        return _merge(done, *(_last(left, stmt) for left in breaks))

    def attempt(self, stmt: ast.Try | ast.TryStar, state: State) -> State | None:
        """A ``try``: a handler can start at any point of the body, so it
        starts with any binding the body makes; ``finally`` runs after
        every path."""
        body = self.block(stmt.body, state)
        nodes = {id(node) for part in stmt.body for node in ast.walk(part)}
        inside = state | _last(frozenset(binding for binding in self.made if id(binding[1]) in nodes))
        outs = [self.block(stmt.orelse, body) if body is not None else None]
        for handler in stmt.handlers:
            entry = self.expr(handler.type, inside) if handler.type is not None else inside
            outs.append(self.block(handler.body, self.bind(handler) if handler.name == self.name else entry))
        out = _merge(*outs)
        if not stmt.finalbody:
            return out
        final = self.block(stmt.finalbody, _merge(out, inside))
        return final if out is not None else None

    def match(self, stmt: ast.Match, state: State) -> State | None:
        state = self.expr(stmt.subject, state)
        outs: list[State | None] = [state]  # no case matches
        for case in stmt.cases:
            names = {n.name for n in ast.walk(case.pattern) if isinstance(n, (ast.MatchAs, ast.MatchStar))}
            names |= {n.rest for n in ast.walk(case.pattern) if isinstance(n, ast.MatchMapping)}
            entry = self.bind(stmt) if self.name in names else state
            if case.guard is not None:
                entry = self.expr(case.guard, entry)
            outs.append(self.block(case.body, entry))
        return _merge(*outs)

    def expr(self, node: ast.AST, state: State) -> State:
        """Record the reads of the name in an expression: not in a nested
        lambda's body, nor in a comprehension that binds the name itself
        (a comprehension's first iterable is read outside it). A walrus
        that binds the name binds it after the expression."""
        stack = [node]
        walrus: ast.NamedExpr | None = None
        while stack:
            part = stack.pop()
            if isinstance(part, ast.Name):
                if part.id == self.name and isinstance(part.ctx, ast.Load):
                    self.uses.setdefault(part, set()).update(state)
                continue
            if isinstance(part, ast.NamedExpr) and isinstance(part.target, ast.Name) and part.target.id == self.name:
                walrus = part
            if isinstance(part, ast.Lambda):
                stack.extend(_made_with(part))
            elif isinstance(part, COMPREHENSIONS) and any(self.binds(g.target) for g in part.generators):
                stack.append(part.generators[0].iter)
            else:
                stack.extend(ast.iter_child_nodes(part))
        return self.bind(walrus) if walrus is not None else state


def _made_with(node: Unit | ast.ClassDef) -> list[ast.expr]:
    """What runs where a function, lambda or class is made (its
    decorators, defaults and bases), not its body."""
    if isinstance(node, ast.ClassDef):
        return [*node.decorator_list, *node.bases, *(keyword.value for keyword in node.keywords)]
    defaults = [*node.args.defaults, *(d for d in node.args.kw_defaults if d is not None)]
    return defaults if isinstance(node, ast.Lambda) else [*node.decorator_list, *defaults]
