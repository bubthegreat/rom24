"""Which mortal commands of stock's cmd_table no sweep types (parity wave 5,
Task 12).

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

A step line is often built, not written out. The reader follows the
common shapes: a string literal; a ``%`` format, an f-string, ``+`` or
``.format`` whose text starts the line (or whose first value does); a
name bound by an assignment, by a ``for`` loop over a literal sequence
(also through ``enumerate`` and a dict's ``items``), or by a parameter,
whose callers it then reads; a module constant, also from another
scenario module; and a list that a function builds with ``append`` and
returns. Text in docstrings and comments, login answers, and any string
that never reaches a step are never read.

A line it cannot follow gives no word. That can only make the gate fail.
But a line it does read can still count a command that no step types,
so the gate can pass falsely. These shapes do that:

- A glued line: ``"murde" + "r"`` types "murder", but the reader takes
  the left part and counts `murde`.
- Dead code: a step call in a branch that never runs, or in a function
  nothing calls, still counts.
- Any receiver: every ``.cmd``, ``.send`` or ``.final`` call with a line
  counts, not only a Session's.
- An if-expression: both branches count, though a run types only one.

No scenario uses these shapes today. Hardening the reader is a wave-6
item (docs/superpowers/plans/2026-10-13-parity-wave-6-backlog.md).
"""

import ast
import pathlib
import re

REPO = pathlib.Path(__file__).resolve().parents[2]
STOCK_SRC = REPO / ".superpowers" / "ref" / "rom24b6" / "src"
SCENARIOS = REPO / "tools" / "difftest" / "scenarios"
STEP_METHODS = ("cmd", "send", "final")  # tools/difftest/scenario.py Session: (who, line)
MAX_DEPTH = 60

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


class StepLines:
    """Reads the command words of every step line in a set of scenario
    modules (see the module docstring)."""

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
        self._classes = {}
        for tree in self.modules.values():
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    self._classes.setdefault(node.name, node)
        self._busy = set()
        self.unresolved = []  # expressions no word could be read from

    # -- where a node is --------------------------------------------------
    def _ancestors(self, node):
        while node in self.parents:
            node = self.parents[node]
            yield node

    def module_name(self, node):
        for up in self._ancestors(node):
            if isinstance(up, ast.Module):
                return next(name for name, tree in self.modules.items() if tree is up)
        return next(name for name, tree in self.modules.items() if tree is node)

    def _scopes(self, node):
        """The enclosing functions, innermost first, then the module."""
        return [up for up in self._ancestors(node) if isinstance(up, (ast.FunctionDef, ast.Lambda, ast.Module))]

    # -- step lines -------------------------------------------------------
    def step_lines(self):
        """The line expression of every s.cmd, s.send and s.final call."""
        for call in self._calls:
            func = call.func
            if isinstance(func, ast.Attribute) and func.attr in STEP_METHODS:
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
    def words(self, expr, depth=0):
        if depth > MAX_DEPTH or id(expr) in self._busy:
            return set()
        self._busy.add(id(expr))
        try:
            return self._words(expr, depth + 1)
        finally:
            self._busy.discard(id(expr))

    def _words(self, expr, depth):
        if isinstance(expr, ast.Constant):
            word = command_word(expr.value) if isinstance(expr.value, str) else None
            return {word} if word else set()
        if isinstance(expr, ast.JoinedStr):
            text = ""
            for part in expr.values:
                if isinstance(part, ast.Constant):
                    text += part.value
                elif text.strip():
                    break
                else:
                    return self.words(part.value, depth)
            return self._head(text, expr)
        if isinstance(expr, ast.BinOp) and isinstance(expr.op, ast.Mod) and isinstance(expr.left, ast.Constant):
            fmt = expr.left.value
            if isinstance(fmt, str) and re.match(r"\s*%[sd]", fmt):
                first = expr.right.elts[0] if isinstance(expr.right, ast.Tuple) else expr.right
                return self.words(first, depth)
            return self._head(fmt.split("%", 1)[0], expr) if isinstance(fmt, str) else set()
        if isinstance(expr, ast.BinOp) and isinstance(expr.op, ast.Add):
            return self.words(expr.left, depth)
        if isinstance(expr, ast.Call) and isinstance(expr.func, ast.Attribute) and expr.func.attr == "format":
            return self._format(expr, depth)
        if isinstance(expr, ast.IfExp):
            return self.words(expr.body, depth) | self.words(expr.orelse, depth)
        if isinstance(expr, ast.Name):
            return self._name(expr, depth)
        if isinstance(expr, ast.Attribute) and isinstance(expr.value, ast.Name) and expr.value.id in self.modules:
            got = self._module_name(expr.value.id, expr.attr, depth)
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
                return self.words(seq.elts[index], depth)
        self.unresolved.append(expr)
        return set()

    def _head(self, text, expr):
        """The word of a line whose first ``text`` is known: only when the
        word ends inside it."""
        text = text.lstrip()
        if text and not (text[0].isalpha() or text[0].isdigit()):
            return {text[0]}
        if re.search(r"\s", text):
            return {command_word(text)}
        self.unresolved.append(expr)
        return set()

    def _format(self, expr, depth):
        template = expr.func.value
        if isinstance(template, ast.Constant) and isinstance(template.value, str):
            field = re.match(r"\s*\{([^}!:]*)", template.value)
            if field is None:
                return self.words(template, depth)
            key = field.group(1)
            if key.isdigit() or key == "":
                index = int(key) if key else 0
                if index < len(expr.args):
                    return self.words(expr.args[index], depth)
            for kw in expr.keywords:
                if kw.arg == key:
                    return self.words(kw.value, depth)
            self.unresolved.append(expr)
            return set()
        # name.format(...): the template's own text, unless it starts with
        # a field
        words = self.words(template, depth)
        return {word for word in words if word != "{"}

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
        """The words a module-level name can hold, or None when the module
        does not bind it."""
        found, words = False, set()
        for node in self.modules[module].body:
            if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
                found = True
                words |= self.words(node.value, depth)
            elif isinstance(node, ast.ImportFrom) and node.module:
                source = node.module.split(".")[-1]
                for alias in node.names:
                    if (alias.asname or alias.name) == name and source in self.modules:
                        got = self._module_name(source, alias.name, depth)
                        if got is not None:
                            found = True
                            words |= got
            elif isinstance(node, ast.For):
                path = _target_path(node.target, name)
                if path is not None:
                    found = True
                    words |= self._loop(node.iter, path, depth)
        return words if found else None

    def _own_nodes(self, scope):
        """The nodes of a function, not those of the functions inside it."""
        stack = list(ast.iter_child_nodes(scope))
        while stack:
            node = stack.pop()
            yield node
            if not isinstance(node, (ast.FunctionDef, ast.Lambda, ast.ClassDef)):
                stack.extend(ast.iter_child_nodes(node))

    def _local(self, scope, name, depth):
        """The words a name bound in a function can hold, or None."""
        found, words = False, set()
        if isinstance(scope, ast.FunctionDef):
            args = scope.args
            if name in [a.arg for a in args.posonlyargs + args.args + args.kwonlyargs]:
                found = True
                words |= self._param(scope, name, depth)
        for node in self._own_nodes(scope):
            if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
                found = True
                words |= self.words(node.value, depth)
            elif isinstance(node, (ast.For, ast.comprehension)):
                path = _target_path(node.target, name)
                if path is not None:
                    found = True
                    words |= self._loop(node.iter, path, depth)
        return words if found else None

    def _param(self, func, name, depth):
        args = func.args
        positional = [a.arg for a in args.posonlyargs + args.args]
        index = positional.index(name) if name in positional else None
        words = set()
        if index is not None and args.defaults:
            first = len(positional) - len(args.defaults)
            if index >= first:
                words |= self.words(args.defaults[index - first], depth)
        for call in self._callers(func):
            arg = next((kw.value for kw in call.keywords if kw.arg == name), None)
            if arg is None and index is not None:
                bound = isinstance(call.func, ast.Attribute) and positional[:1] == ["self"]
                at = index - 1 if bound else index
                if 0 <= at < len(call.args) and not any(isinstance(a, ast.Starred) for a in call.args[: at + 1]):
                    arg = call.args[at]
            if arg is not None:
                words |= self.words(arg, depth)
        return words

    # -- calls ------------------------------------------------------------
    def _owner(self, func):
        parent = self.parents.get(func)
        return parent if isinstance(parent, ast.ClassDef) else None

    def _finds(self, class_name, method, owner):
        """True when ``method`` looked up on class ``class_name`` is the
        one defined in ``owner``."""
        cls, seen = self._classes.get(class_name), set()
        while cls is not None and cls.name not in seen:
            seen.add(cls.name)
            if any(isinstance(n, ast.FunctionDef) and n.name == method for n in cls.body):
                return cls is owner
            bases = [b.id if isinstance(b, ast.Name) else getattr(b, "attr", None) for b in cls.bases]
            cls = self._classes.get(bases[0]) if bases else None
        return False

    def _callers(self, func):
        owner = self._owner(func)
        module = self.module_name(func)
        for call in self._calls:
            f = call.func
            if owner is None:
                if isinstance(f, ast.Name) and f.id == func.name and self.module_name(call) == module:
                    yield call
                elif (
                    isinstance(f, ast.Attribute)
                    and f.attr == func.name
                    and isinstance(f.value, ast.Name)
                    and f.value.id == module
                ):
                    yield call
                continue
            if not (isinstance(f, ast.Attribute) and f.attr == func.name and isinstance(f.value, ast.Name)):
                continue
            if f.value.id == "self":
                cls = next((up for up in self._ancestors(call) if isinstance(up, ast.ClassDef)), None)
                if cls is not None and self._finds(cls.name, func.name, owner):
                    yield call
                continue
            made = self._literal(f.value)
            if isinstance(made, ast.Call):
                maker = made.func
                name = maker.id if isinstance(maker, ast.Name) else getattr(maker, "attr", None)
                if name and self._finds(name, func.name, owner):
                    yield call

    def _callees(self, call):
        """The function defs a call can run (functions and methods of the
        scenarios only)."""
        f = call.func
        if isinstance(f, ast.Name):
            for scope in self._scopes(call):
                body = scope.body if not isinstance(scope, ast.Lambda) else []
                defs = [n for n in body if isinstance(n, ast.FunctionDef) and n.name == f.id]
                if defs:
                    return defs
            return []
        if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id in self.modules:
            return [n for n in self.modules[f.value.id].body if isinstance(n, ast.FunctionDef) and n.name == f.attr]
        return []

    # -- sequences --------------------------------------------------------
    def _literal(self, expr):
        """The value a name was assigned, when it was assigned once."""
        if isinstance(expr, ast.Name):
            for scope in self._scopes(expr):
                nodes = scope.body if isinstance(scope, ast.Module) else list(self._own_nodes(scope))
                values = [
                    n.value
                    for n in nodes
                    if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == expr.id for t in n.targets)
                ]
                if values:
                    return values[0] if len(values) == 1 else expr
        if isinstance(expr, ast.Attribute) and isinstance(expr.value, ast.Name) and expr.value.id in self.modules:
            for node in self.modules[expr.value.id].body:
                if isinstance(node, ast.Assign) and any(
                    isinstance(t, ast.Name) and t.id == expr.attr for t in node.targets
                ):
                    return node.value
        return expr

    def _loop(self, iterable, path, depth):
        """The words of the loop target part at ``path`` (indexes into a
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
                words = set()
                for item in side:
                    words |= self._at(item, path[1:], depth)
                return words
        return self._elements(iterable, path, depth)

    def _elements(self, seq, path, depth):
        if depth > MAX_DEPTH:
            return set()
        depth += 1
        if isinstance(seq, ast.Name):
            return self._list_name(seq, path, depth)
        seq = self._literal(seq)
        if isinstance(seq, (ast.Tuple, ast.List, ast.Set)):
            words = set()
            for item in seq.elts:
                words |= self._at(item, path, depth)
            return words
        if isinstance(seq, ast.BinOp) and isinstance(seq.op, ast.Add):
            return self._elements(seq.left, path, depth) | self._elements(seq.right, path, depth)
        if isinstance(seq, ast.Call):
            callees = self._callees(seq)
            if callees:
                words = set()
                for func in callees:
                    for node in self._own_nodes(func):
                        if isinstance(node, ast.Return) and node.value is not None:
                            words |= self._elements(node.value, path, depth)
                return words
        self.unresolved.append(seq)
        return set()

    def _list_name(self, name, path, depth):
        """A list bound to a name: what it was assigned, and what the scope
        that binds it (or a function inside that scope) appends to it."""
        for scope in self._scopes(name):
            nodes = scope.body if isinstance(scope, ast.Module) else list(self._own_nodes(scope))
            values = [
                n.value
                for n in nodes
                if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name.id for t in n.targets)
            ]
            if not values:
                continue
            words = set()
            for value in values:
                words |= self._elements(value, path, depth)
            for node in ast.walk(scope):
                if (
                    isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Attribute)
                    and isinstance(node.func.value, ast.Name)
                    and node.func.value.id == name.id
                    and node.args
                ):
                    if node.func.attr == "append":
                        words |= self._at(node.args[0], path, depth)
                    elif node.func.attr == "extend":
                        words |= self._elements(node.args[0], path, depth)
            return words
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
        return self.words(item, depth)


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
