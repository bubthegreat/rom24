"""Which mortal commands of stock's cmd_table no sweep types (parity wave 5,
Task 12; the reader hardened in wave 6, Task 7).

The audit reads two things:

- Stock's command table: the entries of ``cmd_table`` in stock interp.c,
  with each entry's level (interp.h and merc.h give the level names, such
  as ``L8`` and ``IM``). A commented-out entry is not in the table.
- The sweeps: every line a scenario in tools/difftest/scenarios types as
  a step. That is the line argument of ``s.cmd``, ``s.send`` and
  ``s.final``, read statically from the Python source.

A mortal entry is one below LEVEL_IMMORTAL. An entry counts as typed when
some step line's command word is the entry's own name. The command word
is the word stock's interpret reads (interp.c 400-413): a line that starts
with a character that is not a letter or a digit has that one character
as its word (so "'hello" types `'`); any other line has its first word.
An abbreviation does not count. Entries such as `murde`, `qui`, `delet`,
`alia` and `bs` exist to catch one exact word, so only that word types
them.

Which step calls count. A call counts only when all three hold:

- Its receiver is the session: the name ``s``, or ``self.s`` in a helper
  class. ``self.cmd``, another object's ``send``, or the session under
  another name does not count.
- A scenario's ``steps(s)`` can run it. The reader starts at each
  module's ``steps`` (and at module-level code) and follows calls: to a
  function, to a class it makes (its ``__init__``), and to a method on an
  object whose class it can read. That class comes from an assignment
  from a class, a parameter whose callers pass one, or a function that
  returns one. For ``self``, it is each class that the method's own
  callers run it on, so ``self.block`` runs a subclass's override only
  when live code makes that subclass. A function named as a value (a
  callback) is reached too. A function or method nothing reaches is dead,
  and so is a call inside it, also as a caller whose argument a
  parameter would read.
- It is not in a dead branch: the body of an ``if`` or ``while`` whose
  test is false, the ``else`` of an ``if`` whose test is true, or a
  statement after ``return``, ``raise``, ``break`` or ``continue``. A test
  is decided only when it is a constant, a module constant bound once to
  a constant, or ``not`` of one of those.

How a line gives its word. A line is often built, not written out. The
reader follows the common shapes: a string literal; ``+``, an f-string, a
``%`` format (``%s`` and ``%d``) and ``.format`` (plain fields), read
piece by piece; a name bound by an assignment, by a ``for`` loop over a
literal sequence (also through ``enumerate`` and a dict's ``items``), or
by a parameter, whose live callers it reads (and its default, when a
caller leaves the argument out); a module constant, also from another
scenario module; and a list that a function builds with ``append`` and
returns. A word counts only when it ends inside the piece it came from:
the next text starts with a space, or the line ends. So ``"murde" +
"r"`` types "murder", and a word glued to a piece the reader cannot
follow gives nothing. A name that ``+=`` extends keeps only its words that
end inside its own text. An if-expression gives the branch its test
decides; when the reader cannot decide the test, neither branch counts.
Text in docstrings and comments, login answers, and any string that never
reaches a step are never read.

A line it cannot follow gives no word. That can only make the gate fail.

What the reader still does not see. Each can count a word that no run
types:

- Order: a name bound more than once gives every value bound to it, in
  any order.
- An ``if`` statement whose test it cannot decide: both branches count,
  since each is code a run can reach.
- A loop that runs no times: its body counts.
- A lambda that is never called: its body counts as part of the function
  that holds it (``cb = lambda: s.cmd("Bob", "murder")`` gives
  `murder`).
- A statement after an ``if``/``else`` whose branches both end (with
  ``return``, ``raise``, ``break`` or ``continue``): it counts, since
  only a statement after an ending statement in its own block is dead.

The wave-6 backlog (Tests and harness 24) tracks these five shapes.
"""

import ast
import pathlib
import re
import string

REPO = pathlib.Path(__file__).resolve().parents[2]
STOCK_SRC = REPO / ".superpowers" / "ref" / "rom24b6" / "src"
SCENARIOS = REPO / "tools" / "difftest" / "scenarios"
STEP_METHODS = ("cmd", "send", "final")  # tools/difftest/scenario.py Session: (who, line)
SESSION = "s"  # the name a scenario's steps(s) gives the session
ENTRY = "steps"  # tools/difftest/scenario.py load: a scenario's entry
MAX_DEPTH = 60
MAX_ROUNDS = 100  # _reach rounds; the shipped scenarios settle in 7
FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)
ENDS_BLOCK = (ast.Return, ast.Raise, ast.Break, ast.Continue)
PERCENT_RE = re.compile(r"%(\(\w+\))?([-#0 +]*)(\*|\d+)?(?:\.(\*|\d+))?[hlL]?([a-zA-Z%])")

DEFINE_RE = re.compile(r"^#define\s+(\w+)\s+(.+?)\s*(?:/\*.*)?$", re.M)
ENTRY_RE = re.compile(r'\{\s*"([^"]*)"\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*([\w ]+?)\s*,\s*(\w+)\s*,\s*(\d+)\s*\}')


class AuditError(Exception):
    """The stock source cannot be read the way this audit expects."""


def _strip_comments(text):
    return re.sub(r"/\*.*?\*/", "", text, flags=re.S)


def _defines(text):
    return {name: value.strip() for name, value in DEFINE_RE.findall(_strip_comments(text))}


def _level(expr, defines, seen=()):
    """Evaluate a level: an integer, a defined name, or a sum or
    difference of those (interp.h ``MAX_LEVEL - 1``)."""
    tokens = re.findall(r"\w+|[+-]", expr)
    total, sign = 0, 1
    for token in tokens:
        if token == "+":
            sign = 1
        elif token == "-":
            sign = -1
        elif token.isdigit():
            total += sign * int(token)
        elif token in defines and token not in seen:
            total += sign * _level(defines[token], defines, seen + (token,))
        else:
            raise AuditError("cannot read the level %r" % expr)
    return total


def stock_levels(src=STOCK_SRC):
    """The level names stock's cmd_table uses, and LEVEL_IMMORTAL."""
    defines = _defines((src / "merc.h").read_text(errors="replace"))
    defines.update(_defines((src / "interp.h").read_text(errors="replace")))
    return defines, _level("LEVEL_IMMORTAL", defines)


def cmd_table(src=STOCK_SRC):
    """[(name, level)] for every entry of stock interp.c's cmd_table, in
    table order, up to the empty-name entry that ends it."""
    defines, _ = stock_levels(src)
    text = _strip_comments((src / "interp.c").read_text(errors="replace"))
    start = re.search(r"cmd_table\s*\[\s*\]\s*=\s*\{", text)
    if start is None:
        raise AuditError("no cmd_table in interp.c")
    entries = []
    for match in ENTRY_RE.finditer(text, start.end()):
        name, _fun, _position, level, _log, _show = match.groups()
        if name == "":
            return entries
        entries.append((name, _level(level, defines)))
    raise AuditError("cmd_table has no end entry")


def mortal_entries(src=STOCK_SRC):
    """The names of the entries below LEVEL_IMMORTAL, in table order."""
    _, immortal = stock_levels(src)
    return [name for name, level in cmd_table(src) if level < immortal]


def command_word(line):
    """The word stock's interpret looks up (interp.c 400-413), lowercased,
    or None for an empty line."""
    line = line.lstrip()
    if not line:
        return None
    if not (line[0].isalpha() or line[0].isdigit()):
        return line[0]
    return line.split()[0].lower()


def _cut(text):
    """The head of a text: (text, closed). A closed head is the text up to
    the end of its first word and the space after it, so nothing glued
    after it can change the word. An open head is the whole text: its
    word runs to its end (or it is blank), so text glued after it joins
    the word."""
    stripped = text.lstrip()
    gap = re.search(r"\s", stripped)
    if stripped and gap:
        return text[: len(text) - len(stripped) + gap.start() + 1], True
    return text, False


def _is_session(expr):
    """The session receiver: ``s``, or ``self.s``."""
    if isinstance(expr, ast.Name):
        return expr.id == SESSION
    return (
        isinstance(expr, ast.Attribute)
        and expr.attr == SESSION
        and isinstance(expr.value, ast.Name)
        and expr.value.id == "self"
    )


def _assigns(node, name):
    """True when ``node`` is an assignment to the plain name ``name``."""
    return isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets)


class StepLines:
    """Reads the command words of every live step line in a set of
    scenario modules (see the module docstring)."""

    def __init__(self, paths):
        self.modules = {}
        self.parents = {}
        for path in paths:
            tree = ast.parse(path.read_text(), filename=str(path))
            self.modules[path.stem] = tree
            for node in ast.walk(tree):
                for child in ast.iter_child_nodes(node):
                    self.parents[child] = node
        self._calls = [node for tree in self.modules.values() for node in ast.walk(tree) if isinstance(node, ast.Call)]
        self._busy = set()
        self._busy_instances = set()
        self._import_maps = {}
        self._binding_maps = {}
        self._def_maps = {}
        self._unit_lists = {}
        self._module_names = {id(tree): name for name, tree in self.modules.items()}
        self.unresolved = []  # expressions no word could be read from
        self._dead = set()
        for tree in self.modules.values():
            self._mark_dead(tree)
        self._bases = {}
        for tree in self.modules.values():
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef) and node.bases:
                    self._bases[node] = self._class_ref(node.bases[0])
        self._entries = {
            node
            for tree in self.modules.values()
            for node in tree.body
            if isinstance(node, FUNCTIONS) and node.name == ENTRY
        }
        self._reachable = set(self._entries)
        self._callers = {}
        self._reach()

    # -- where a node is --------------------------------------------------
    def _ancestors(self, node):
        while node in self.parents:
            node = self.parents[node]
            yield node

    def module_name(self, node):
        for up in (node, *self._ancestors(node)):
            if isinstance(up, ast.Module):
                return self._module_names[id(up)]
        raise AuditError("a node outside every module")

    def _scopes(self, node):
        """The enclosing functions, innermost first, then the module."""
        return [up for up in self._ancestors(node) if isinstance(up, (*FUNCTIONS, ast.Lambda, ast.Module))]

    def _owner(self, func):
        parent = self.parents.get(func)
        return parent if isinstance(parent, ast.ClassDef) else None

    # -- dead branches ----------------------------------------------------
    def _mark_dead(self, tree):
        """The statements and if-expression branches no run reaches (see
        the module docstring)."""
        for node in ast.walk(tree):
            for field in ("body", "orelse", "finalbody"):
                block = getattr(node, field, None)
                if isinstance(block, list):
                    ends = next((i for i, stmt in enumerate(block) if isinstance(stmt, ENDS_BLOCK)), None)
                    if ends is not None:
                        self._dead.update(block[ends + 1 :])
            if isinstance(node, (ast.If, ast.While, ast.IfExp)):
                truth = self._truth(node.test)
                if truth is None or (truth and isinstance(node, ast.While)):
                    continue
                never = node.orelse if truth else node.body
                self._dead.update(never if isinstance(never, list) else [never])

    def _truth(self, test):
        """True or False when the reader can decide a test, else None."""
        if isinstance(test, ast.Constant):
            return bool(test.value)
        if isinstance(test, ast.UnaryOp) and isinstance(test.op, ast.Not):
            truth = self._truth(test.operand)
            return None if truth is None else not truth
        if isinstance(test, ast.Name):
            value = self._module_constant(test)
            if value is not None:
                return bool(value.value)
        return None

    def _module_constant(self, name):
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
        statement = self.parents.get(stores[0])
        if (
            self.parents.get(statement) is tree
            and _assigns(statement, name.id)
            and isinstance(statement.value, ast.Constant)
        ):
            return statement.value
        return None

    def _live(self, node):
        """True when a run can reach ``node``: no dead branch holds it, and
        the function it is in is reachable from a steps entry."""
        for up in (node, *self._ancestors(node)):
            if up in self._dead:
                return False
            if isinstance(up, FUNCTIONS):
                return up in self._reachable
        return True

    # -- what runs: the functions reachable from steps(s) ------------------
    def _unit_nodes(self, unit):
        """The live nodes of a module or a function, not those inside the
        functions it defines (a lambda's are its own)."""
        found = self._unit_lists.get(unit)
        if found is None:
            found = self._unit_lists[unit] = []
            stack = list(ast.iter_child_nodes(unit))
            while stack:
                node = stack.pop()
                if node in self._dead:
                    continue
                found.append(node)
                if not isinstance(node, FUNCTIONS):
                    stack.extend(ast.iter_child_nodes(node))
        return found

    def _where(self, node):
        return self.module_name(node), node.lineno, node.col_offset

    def _reach(self):
        """Grow the reachable functions, and each one's live callers,
        until nothing new is reached. A parameter's class comes from its
        callers, so each round can reach more. The units are read in
        source order, and the callers are compared as sets, so a round
        that adds nothing ends the loop."""
        for _ in range(MAX_ROUNDS):
            reached, callers = set(self._entries), {}
            for unit in [*self.modules.values(), *sorted(self._reachable, key=self._where)]:
                funcs = set()
                for node in self._unit_nodes(unit):
                    if isinstance(node, ast.Call):
                        funcs.add(node.func)
                        for target in self._targets(node):
                            reached.add(target)
                            callers.setdefault(target, []).append(node)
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

    def _referenced(self, node):
        """The functions a name or attribute names as a value (a callback)."""
        if isinstance(node, ast.Name):
            return self._named(node)
        module = self._module_ref(node.value)
        if module is not None:
            return self._module_defs(module, node.attr)
        return [m for cls in self._instances(node.value) if (m := self._lookup(cls, node.attr)) is not None]

    def _targets(self, call):
        """The function defs a call can run (functions and methods of the
        scenarios only; a class's ``__init__``)."""
        f = call.func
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

    def _defs(self, scope):
        """{name: the first function or class a scope's body defines}."""
        found = self._def_maps.get(scope)
        if found is None:
            found = self._def_maps[scope] = {}
            for node in scope.body:
                if isinstance(node, (*FUNCTIONS, ast.ClassDef)):
                    found.setdefault(node.name, node)
        return found

    def _run(self, node):
        """What calling a def runs: a function, or a class's ``__init__``."""
        if isinstance(node, ast.ClassDef):
            node = self._lookup(node, "__init__")
        return [node] if node is not None else []

    def _named(self, name):
        """The function a plain name resolves to, or a class's ``__init__``."""
        for scope in self._scopes(name):
            if isinstance(scope, ast.Lambda):
                continue
            node = self._defs(scope).get(name.id)
            if node is not None:
                return self._run(node)
            if isinstance(scope, ast.Module):
                imported = self._imports(self.module_name(scope)).get(name.id)
                if imported is not None and imported[1] is not None:
                    return self._module_defs(*imported)
        return []

    def _module_defs(self, module, name):
        node = self._defs(self.modules[module]).get(name)
        return self._run(node) if node is not None else []

    def _imports(self, module):
        """{local name: (scenario module, name in it or None for the module
        itself)} for a module's imports of other scenario modules."""
        if module in self._import_maps:
            return self._import_maps[module]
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

    def _module_ref(self, expr):
        """The scenario module a name stands for, or None."""
        if not isinstance(expr, ast.Name):
            return None
        imported = self._imports(self.module_name(expr)).get(expr.id)
        if imported is not None:
            return imported[0] if imported[1] is None else None
        return expr.id if expr.id in self.modules else None

    def _class_ref(self, expr):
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

    def _module_class(self, module, name):
        node = self._defs(self.modules[module]).get(name)
        return node if isinstance(node, ast.ClassDef) else None

    def _lookup(self, cls, name):
        """The method ``name`` that class ``cls`` runs (its own, or the
        nearest base class's), or None."""
        seen = set()
        while cls is not None and cls not in seen:
            seen.add(cls)
            for node in cls.body:
                if isinstance(node, FUNCTIONS) and node.name == name:
                    return node
            cls = self._bases.get(cls)
        return None

    def _receivers(self, method):
        """The classes whose instances a method runs on, read from its live
        callers: ``x.method(...)`` runs on x's classes, ``Cls(...)`` on Cls
        (for ``__init__``), and ``Cls.method(x, ...)`` on x's classes."""
        found = set()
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

    def _instances(self, expr):
        """The classes whose instance an expression can be (scenario
        classes only)."""
        if id(expr) in self._busy_instances or len(self._busy_instances) > MAX_DEPTH:
            return set()
        self._busy_instances.add(id(expr))
        try:
            return self._instances_of(expr)
        finally:
            self._busy_instances.discard(id(expr))

    def _instances_of(self, expr):
        if isinstance(expr, ast.Call):
            cls = self._class_ref(expr.func)
            if cls is not None:
                return {cls}
            found = set()
            for func in self._targets(expr):
                for value in self._returns(func):
                    found |= self._instances(value)
            return found
        if not isinstance(expr, ast.Name):
            return set()
        if expr.id == "self":
            for func in self._ancestors(expr):
                if isinstance(func, FUNCTIONS) and self._owner(func) is not None and self._params(func)[:1] == ["self"]:
                    return self._receivers(func)
            return set()
        for scope in self._scopes(expr):
            binding = self._bindings(scope).get(expr.id, [])
            values = [n.value for n in binding if _assigns(n, expr.id) and self._live(n)]
            if isinstance(scope, ast.Module):
                return set().union(*(self._instances(v) for v in values)) if values else set()
            found, bound = set(), False
            if isinstance(scope, FUNCTIONS) and expr.id in self._params(scope):
                bound = True
                arguments, _missing = self._arguments(scope, expr.id)
                for arg in arguments:
                    found |= self._instances(arg)
            for value in values:
                bound = True
                found |= self._instances(value)
            if bound:
                return found
        return set()

    # -- step lines -------------------------------------------------------
    def step_lines(self):
        """The line expression of every live s.cmd, s.send and s.final call."""
        for call in self._calls:
            func = call.func
            if not (isinstance(func, ast.Attribute) and func.attr in STEP_METHODS and _is_session(func.value)):
                continue
            if not self._live(call):
                continue
            line = next((kw.value for kw in call.keywords if kw.arg == "line"), None)
            if line is None and len(call.args) >= 2:
                line = call.args[1]
            if line is not None:
                yield line

    def typed_words(self):
        words = set()
        for line in self.step_lines():
            words |= self.words(line)
        return words

    # -- the words an expression can give ---------------------------------
    def words(self, expr):
        """The command words a whole line can have."""
        return {word for text, _closed in self.heads(expr) if (word := command_word(text)) is not None}

    def heads(self, expr, depth=0):
        """The heads (see _cut) of the texts an expression can give."""
        if depth > MAX_DEPTH or id(expr) in self._busy:
            return set()
        self._busy.add(id(expr))
        try:
            return self._heads(expr, depth + 1)
        finally:
            self._busy.discard(id(expr))

    def _heads(self, expr, depth):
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
            got = self._module_name(module, expr.attr, depth) if module is not None else None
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
    def _parts(self, expr):
        """A built line as its pieces, in order: ("text", str), ("expr",
        node) or ("bad", node) for a piece the reader cannot follow; None
        when ``expr`` is not built from pieces."""
        if isinstance(expr, ast.BinOp) and isinstance(expr.op, ast.Add):
            return self._piece(expr.left) + self._piece(expr.right)
        if isinstance(expr, ast.JoinedStr):
            parts = []
            for part in expr.values:
                if isinstance(part, ast.Constant):
                    parts.append(("text", part.value))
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

    def _piece(self, expr):
        parts = self._parts(expr)
        return parts if parts is not None else [("expr", expr)]

    def _percent(self, expr):
        """The pieces of ``"..." % values``: plain ``%s``, ``%d`` and ``%i``
        only (a width or flag can add spaces)."""
        fmt = expr.left.value
        values = expr.right.elts if isinstance(expr.right, ast.Tuple) else [expr.right]
        if any(isinstance(v, ast.Starred) for v in values):
            return [("bad", expr)]
        parts, at, index = [], 0, 0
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

    def _format_parts(self, call):
        """The pieces of ``"...".format(...)``: plain fields only."""
        if any(isinstance(a, ast.Starred) for a in call.args) or any(kw.arg is None for kw in call.keywords):
            return [("bad", call)]
        try:
            parsed = list(string.Formatter().parse(call.func.value.value))
        except ValueError:
            return [("bad", call)]
        parts, auto = [], 0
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

    def _chain(self, parts, depth):
        """Glue the pieces in order. A head that closes is done; an open one
        takes the next piece. A piece the reader cannot follow ends every
        head still open: its word could run on into that piece."""
        done, current = set(), {""}
        for kind, value in parts:
            if not current:
                break
            if kind == "text":
                pieces = {_cut(value)}
            elif kind == "expr":
                pieces = self.heads(value, depth)
            else:
                self.unresolved.append(value)
                pieces = set()
            following = set()
            for text in current:
                for piece, _closed in pieces:
                    head, closed = _cut(text + piece)
                    (done if closed else following).add(head)
            current = following
        return {(head, True) for head in done} | {(head, False) for head in current}

    def _format_name(self, call, depth):
        """``name.format(...)``: the template's own heads, when no field
        is in them."""
        heads = set()
        for text, closed in self.heads(call.func.value, depth):
            if "{" in text or "}" in text:
                self.unresolved.append(call)
            else:
                heads.add((text, closed))
        return heads

    # -- names ------------------------------------------------------------
    def _name(self, expr, depth):
        for scope in self._scopes(expr):
            if isinstance(scope, ast.Module):
                got = self._module_name(self.module_name(scope), expr.id, depth)
            else:
                got = self._local(scope, expr.id, depth)
            if got is not None:
                return got
        self.unresolved.append(expr)
        return set()

    def _module_name(self, module, name, depth):
        """The heads a module-level name can hold, or None when the module
        does not bind it."""
        found, heads, extended = False, set(), False
        for node in self.modules[module].body:
            if not self._live(node):
                continue
            if _assigns(node, name):
                found = True
                heads |= self.heads(node.value, depth)
            elif isinstance(node, ast.AugAssign) and isinstance(node.target, ast.Name) and node.target.id == name:
                extended = True
            elif isinstance(node, ast.ImportFrom) and node.module:
                source = node.module.split(".")[-1]
                for alias in node.names:
                    if (alias.asname or alias.name) == name and source in self.modules:
                        got = self._module_name(source, alias.name, depth)
                        if got is not None:
                            found = True
                            heads |= got
            elif isinstance(node, ast.For):
                path = _target_path(node.target, name)
                if path is not None:
                    found = True
                    heads |= self._loop(node.iter, path, depth)
        if extended:
            heads = {head for head in heads if head[1]}
        return heads if found else None

    def _own_nodes(self, scope):
        """The nodes of a function, not those of the functions inside it."""
        stack = list(ast.iter_child_nodes(scope))
        while stack:
            node = stack.pop()
            yield node
            if not isinstance(node, (*FUNCTIONS, ast.Lambda, ast.ClassDef)):
                stack.extend(ast.iter_child_nodes(node))

    def _bindings(self, scope):
        """{name: the nodes that bind it} in a scope: assignments, ``+=``,
        and loop targets. A module's are its top-level statements; a
        function's are its own nodes."""
        found = self._binding_maps.get(scope)
        if found is None:
            found = self._binding_maps[scope] = {}
            nodes = scope.body if isinstance(scope, ast.Module) else self._own_nodes(scope)
            for node in nodes:
                if isinstance(node, ast.Assign):
                    targets = [t for t in node.targets if isinstance(t, ast.Name)]
                elif isinstance(node, ast.AugAssign) and isinstance(node.target, ast.Name):
                    targets = [node.target]
                elif isinstance(node, (ast.For, ast.comprehension)):
                    targets = [t for t in ast.walk(node.target) if isinstance(t, ast.Name)]
                else:
                    continue
                for target in targets:
                    found.setdefault(target.id, []).append(node)
        return found

    def _returns(self, func):
        """The live return values of a function."""
        return [
            node.value
            for node in self._own_nodes(func)
            if isinstance(node, ast.Return) and node.value is not None and self._live(node)
        ]

    def _params(self, func):
        args = func.args
        return [a.arg for a in args.posonlyargs + args.args + args.kwonlyargs]

    def _local(self, scope, name, depth):
        """The heads a name bound in a function can hold, or None. A name
        that ``+=`` extends keeps only its closed heads: an open word
        could run on into what is added."""
        found, heads, extended = False, set(), False
        if isinstance(scope, FUNCTIONS) and name in self._params(scope):
            found = True
            heads |= self._param(scope, name, depth)
        for node in self._bindings(scope).get(name, []):
            if not self._live(node):
                continue
            if _assigns(node, name):
                found = True
                heads |= self.heads(node.value, depth)
            elif isinstance(node, ast.AugAssign) and isinstance(node.target, ast.Name) and node.target.id == name:
                extended = True
            elif isinstance(node, (ast.For, ast.comprehension)):
                path = _target_path(node.target, name)
                if path is not None:
                    found = True
                    heads |= self._loop(node.iter, path, depth)
        if extended:
            heads = {head for head in heads if head[1]}
        return heads if found else None

    def _arguments(self, func, name):
        """([the argument expression each live caller passes for a
        parameter], True when some caller can leave it out). A caller whose
        argument the reader cannot place is unresolved."""
        args = func.args
        positional = [a.arg for a in args.posonlyargs + args.args]
        index = positional.index(name) if name in positional else None
        bound = self._owner(func) is not None and positional[:1] == ["self"]
        calls = self._callers.get(func, [])
        found, missing = [], not calls or func in self._entries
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

    def _default(self, func, name):
        args = func.args
        positional = [a.arg for a in args.posonlyargs + args.args]
        if name in positional and args.defaults:
            index, first = positional.index(name), len(positional) - len(args.defaults)
            return args.defaults[index - first] if index >= first else None
        kwonly = [a.arg for a in args.kwonlyargs]
        return args.kw_defaults[kwonly.index(name)] if name in kwonly else None

    def _param(self, func, name, depth):
        arguments, missing = self._arguments(func, name)
        heads = set()
        for arg in arguments:
            heads |= self.heads(arg, depth)
        default = self._default(func, name)
        if missing and default is not None:
            heads |= self.heads(default, depth)
        return heads

    # -- sequences --------------------------------------------------------
    def _literal(self, expr):
        """The value a name was assigned, when it was assigned once."""
        if isinstance(expr, ast.Name):
            for scope in self._scopes(expr):
                binding = self._bindings(scope).get(expr.id, [])
                values = [n.value for n in binding if _assigns(n, expr.id) and self._live(n)]
                if values:
                    return values[0] if len(values) == 1 else expr
        if isinstance(expr, ast.Attribute):
            module = self._module_ref(expr.value)
            if module is not None:
                for node in self.modules[module].body:
                    if _assigns(node, expr.attr) and self._live(node):
                        return node.value
        return expr

    def _loop(self, iterable, path, depth):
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
                heads = set()
                for item in side:
                    if item is not None:
                        heads |= self._at(item, path[1:], depth)
                return heads
        return self._elements(iterable, path, depth)

    def _elements(self, seq, path, depth):
        if depth > MAX_DEPTH:
            return set()
        depth += 1
        if isinstance(seq, ast.Name):
            return self._list_name(seq, path, depth)
        seq = self._literal(seq)
        if isinstance(seq, (ast.Tuple, ast.List, ast.Set)):
            heads = set()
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
                    for value in self._returns(func):
                        heads |= self._elements(value, path, depth)
                return heads
        self.unresolved.append(seq)
        return set()

    def _list_name(self, name, path, depth):
        """A list bound to a name: what it was assigned, and what the scope
        that binds it (or a function inside that scope) appends to it."""
        for scope in self._scopes(name):
            binding = self._bindings(scope).get(name.id, [])
            values = [n.value for n in binding if _assigns(n, name.id) and self._live(n)]
            if not values:
                continue
            heads = set()
            for value in values:
                heads |= self._elements(value, path, depth)
            for node in ast.walk(scope):
                if (
                    isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Attribute)
                    and isinstance(node.func.value, ast.Name)
                    and node.func.value.id == name.id
                    and node.args
                    and self._live(node)
                ):
                    if node.func.attr == "append":
                        heads |= self._at(node.args[0], path, depth)
                    elif node.func.attr == "extend":
                        heads |= self._elements(node.args[0], path, depth)
            return heads
        self.unresolved.append(name)
        return set()

    def _at(self, item, path, depth):
        for index in path:
            item = self._literal(item)
            if isinstance(item, (ast.Tuple, ast.List)) and index < len(item.elts):
                item = item.elts[index]
            else:
                self.unresolved.append(item)
                return set()
        return self.heads(item, depth)


def _target_path(target, name):
    """The indexes that reach ``name`` in a loop target, or None."""
    if isinstance(target, ast.Name):
        return [] if target.id == name else None
    if isinstance(target, (ast.Tuple, ast.List)):
        for index, part in enumerate(target.elts):
            sub = _target_path(part, name)
            if sub is not None:
                return [index] + sub
    return None


def typed_words(scenarios=SCENARIOS):
    return StepLines(sorted(pathlib.Path(scenarios).glob("*.py"))).typed_words()


def untyped_mortal_entries(src=STOCK_SRC, scenarios=SCENARIOS):
    """The mortal cmd_table entries no scenario types, in table order."""
    typed = typed_words(scenarios)
    return [name for name in mortal_entries(src) if name not in typed]
