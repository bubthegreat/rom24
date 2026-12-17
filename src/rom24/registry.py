"""What pack and area code registers, and the file each thing came from.

Code registers things with the decorators of rom24.api while its file is
loaded. `change` loads one or more files, works out what would then be live,
checks it, and only then puts it into the live tables. Nothing after the
checks can fail, so a change is made whole or not at all.

Two files may not claim one key. One that means to replace another's thing
says `override=True`; it then lies on top, and what it covers comes back when
it goes.
"""

from __future__ import annotations

import sys
import types
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, cast

if TYPE_CHECKING:
    from collections.abc import Callable, Hashable, Iterable

ENGINE = "the engine"  # the source of what no file registered


class CollisionError(ValueError):
    """Two things under one key. The text names both sources."""


@dataclass(frozen=True)
class Layer[V]:
    """What one file has under a key. ``override``: it takes the place of
    another file's thing (True), must not (False), or may (None)."""

    source: str
    thing: V
    override: bool | None


class Kind[K: Hashable, V]:
    """One kind of thing, around the live table the engine reads.

    ``changed(key, thing)`` is called for each key whose live thing changed;
    the thing is None when the key is gone. It must not raise. ``many``: the
    table's values are lists, and one file may add several things to one."""

    def __init__(
        self,
        name: str,
        table: dict[K, V],
        changed: Callable[[K, V | None], None] | None = None,
        many: bool = False,
    ) -> None:
        self.name = name
        self.table = table
        self.many = many
        self._changed = changed
        # What each key some file has added to holds; the last is the live one.
        self._layers: dict[K, list[Layer[V]]] = {}
        _kinds.append(self)

    def add(self, key: K, thing: V, override: bool | None = False) -> None:
        """Register a thing (with `many`, a list to join the key's list).
        Outside a load (a test) it goes into the table at once."""
        if _batch is None:
            self._show(key, thing)
            return
        known = _batch.get((self, key))
        if known is not None:
            if self.many:
                thing = cast("V", cast("list[object]", known.thing) + cast("list[object]", thing))  # `many` says so
            elif known.thing is not thing:
                raise CollisionError("%s %r twice" % (self.name, key))
            said = (known.override, override)
            override = True if True in said else None if None in said else False
        _batch[self, key] = Layer("", thing, override)

    def source(self, key: K) -> str | None:
        """The file the live thing is from."""
        layers = self.layers(key)
        return layers[-1].source if layers else None

    def layers(self, key: K) -> list[Layer[V]]:
        """The layers behind one key: what each file put there, oldest first.
        When no file added to the key, the engine's own entry in the table is the only layer (none if the key is
        absent).
        """
        if key in self._layers:
            return self._layers[key]
        return [Layer(ENGINE, self.table[key], False)] if key in self.table else []

    def registered(self) -> Iterable[K]:
        """The keys some file has added to."""
        return self._layers.keys()

    def restore(self) -> None:
        """Put back what files registered and something else took out of the table."""
        for key, layers in self._layers.items():
            self._show(key, layers[-1].thing)

    def _put(self, key: K, layers: list[Layer[V]]) -> None:
        if layers:
            self._layers[key] = layers
            self._show(key, layers[-1].thing)
            return
        self._layers.pop(key, None)
        if key in self.table:
            del self.table[key]
            if self._changed:
                self._changed(key, None)

    def _show(self, key: K, thing: V) -> None:
        if self.table.get(key) is not thing:
            self.table[key] = thing  # a key keeps its place
            if self._changed:
                self._changed(key, thing)

    def _order(self, keys: list[K]) -> None:
        """Leave only these keys, in this order."""
        for key in [key for key in self.table if key not in keys]:
            del self.table[key]
        for key in keys:
            self.table[key] = self.table.pop(key)


# What one file registers: the source in each Layer is filled in later.
type _Batch = dict[tuple[Kind[Any, Any], Hashable], Layer[Any]]
type _Layers = dict[tuple[Kind[Any, Any], Hashable], list[Layer[Any]]]

_kinds: list[Kind[Any, Any]] = []
_batch: _Batch | None = None  # what the file being loaded has registered
_loading = ENGINE
# Functions that note a state the files change on their own (the flags), and
# return the function that brings it back.
notes: list[Callable[[], Callable[[], None]]] = []


def loading() -> str:
    """The source being loaded now."""
    return _loading


def load(path: str, source: str) -> None:
    """Load a file as `source` ("core/commands/do_look.py")."""
    change([(path, source)])


def unload(source: str) -> None:
    """Take away everything a file registered."""
    change([], gone=[source])


def change(files: Iterable[tuple[str, str]], gone: Iterable[str] = ()) -> Callable[[], None]:
    """Load each (path, source) and take away the sources in ``gone``, all in
    one step. Whatever is wrong raises before anything is changed. Returns a
    function that undoes the change, for a caller whose own next step fails."""
    modules = {_module_name(source): sys.modules.get(_module_name(source)) for source in gone}
    batches: dict[str, _Batch] = {}
    back = [note() for note in notes]
    try:
        for path, source in files:
            modules.setdefault(_module_name(source), sys.modules.get(_module_name(source)))
            batches[source] = _read(path, source)
        new = _plan(batches, {*batches, *gone})
    except BaseException:
        _put_back(modules)
        for bring_back in back:
            bring_back()
        raise
    old: _Layers = {(kind, key): list(kind.layers(key)) for kind, key in new}
    orders = {kind: list(kind.table) for kind, _key in new}
    for source in gone:
        if source not in batches:
            sys.modules.pop(_module_name(source), None)
    for (kind, key), layers in new.items():
        kind._put(key, layers)

    def undo() -> None:
        _put_back(modules)
        for bring_back in back:
            bring_back()
        for (kind, key), layers in old.items():
            kind._put(key, layers)
        for kind, order in orders.items():
            kind._order(order)

    return undo


def _module_name(source: str) -> str:
    return "rom24_pack." + source.removesuffix(".py").replace("/", ".")


def module_of(source: str) -> types.ModuleType:
    """The module of a loaded file ("mypack/lib/helpers.py"), as it is now: after
    a reload, the new one. LookupError when no such file is loaded."""
    found = sys.modules.get(_module_name(source))
    if found is None:
        raise LookupError("no file %r is loaded (is its pack on, and its folder in code_dirs?)" % source)
    return found


def _put_back(modules: dict[str, types.ModuleType | None]) -> None:
    for name, module in modules.items():
        if module is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = module


def _read(path: str, source: str) -> _Batch:
    """Run a file and give what it registers."""
    global _batch, _loading
    # Compiled from the text each time: Python's bytecode cache would miss a
    # second edit in the same second (and the 320 files take 0.1 s).
    with open(path, encoding="utf-8") as fp:
        code = compile(fp.read(), path, "exec", dont_inherit=True)
    module = types.ModuleType(_module_name(source))
    module.__file__ = path
    batch: _Batch = {}
    sys.modules[module.__name__] = module  # pydantic looks there for the names a class uses
    _batch, _loading = batch, source
    try:
        exec(code, module.__dict__)  # noqa: S102 pack code is trusted code (spec, "Non-goals")
    except CollisionError as exc:
        raise CollisionError("%s: %s" % (source, exc)) from None
    finally:
        _batch, _loading = None, ENGINE
    return batch


def _plan(batches: dict[str, _Batch], changing: set[str]) -> _Layers:
    """The layers of each key the change touches, as they will be. Checks them."""
    touched: dict[tuple[Kind[Any, Any], Hashable], None] = {}
    for kind in _kinds:
        for key, layers in kind._layers.items():
            if any(layer.source in changing for layer in layers):
                touched[kind, key] = None
    for batch in batches.values():
        touched.update(dict.fromkeys(batch))
    plan: _Layers = {}
    for kind, key in touched:
        new = {
            source: Layer(source, batch[kind, key].thing, batch[kind, key].override)
            for source, batch in batches.items()
            if (kind, key) in batch
        }
        layers: list[Layer[Any]] = []
        place = None  # where a thing goes that moved here from another file
        for layer in kind.layers(key):
            if layer.source not in changing:
                layers.append(layer)
            elif layer.source in new:
                layers.append(new.pop(layer.source))
            elif place is None:
                place = len(layers)
        place = len(layers) if place is None else place
        layers[place:place] = new.values()
        for number, layer in enumerate(layers):
            if layer.source not in batches:
                continue
            if number and layer.override is False:
                raise CollisionError(
                    "%s: %s %r is %s's already, and it does not say override"
                    % (layer.source, kind.name, key, layers[number - 1].source)
                )
            if not number and layer.override:
                raise CollisionError("%s: %s %r overrides nothing" % (layer.source, kind.name, key))
        plan[kind, key] = layers
    return plan


def overrides() -> list[str]:
    """Each thing that lies over another's, as the load report tells it."""
    return [
        "%s %r: %s" % (kind.name, key, " over ".join(layer.source for layer in reversed(layers)))
        for kind in _kinds
        for key, layers in kind._layers.items()
        if len(layers) > 1
    ]


def files_of(owner: str) -> list[str]:
    """The sources of a pack ("core"), without those of its areas, or of an
    area ("areas/midgaard", "mypack/areas/limbo")."""
    return [
        source for source in sources() if source.startswith(owner + "/") and not source.startswith(owner + "/areas/")
    ]


def sources() -> dict[str, dict[str, int]]:
    """Each file that registered something, with how many of each kind."""
    found: dict[str, dict[str, int]] = {}
    for kind in _kinds:
        for layers in kind._layers.values():
            for layer in layers:
                if layer.source != ENGINE:
                    counts = found.setdefault(layer.source, {})
                    counts[kind.name] = counts.get(kind.name, 0) + 1
    return found
