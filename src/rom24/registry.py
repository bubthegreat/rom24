"""What pack and area code registers, and the file each thing came from.

Code registers things with the decorators of rom24.api while its file is
imported. `load` collects them, checks them all, and then puts them into the
live tables in one step. A file that fails leaves nothing behind, and a file
that is loaded again takes the place of its old version.

Two files may not claim one key. One that means to replace another's thing
says `override=True`; it then lies on top, and what it covers comes back when
it goes.
"""

from __future__ import annotations

import importlib.util
import sys
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from collections.abc import Callable, Hashable

ENGINE = "the engine"  # the source of what no file registered

type _Batch = dict[tuple[Kind[Any, Any], Hashable], tuple[Any, bool | None]]


class CollisionError(ValueError):
    """Two things under one key. The text names both sources."""


class Kind[K: Hashable, V]:
    """One kind of thing, around the live table the engine reads.

    ``changed(key, thing)`` is called for each key whose live thing changed;
    the thing is None when the key is gone. ``many``: the table's values are
    lists, and one file may add several things under a key."""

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
        # Who added something under a key, and what; the last is the live one.
        # Only for the keys a file has added to.
        self._layers: dict[K, list[tuple[str, V]]] = {}
        _kinds.append(self)

    def add(self, key: K, thing: V, override: bool | None = False) -> None:
        """Register a thing (with `many`, a list to join the key's list).
        ``override``: True takes the place of another file's, None does so if
        there is one. Outside a load (a test) it goes into the table at once."""
        if _batch is None:
            self._set(key, thing)
            return
        known = _batch.setdefault((self, key), (thing, override))[0]
        if known is thing:
            return
        if not self.many:
            raise CollisionError("%s %r twice" % (self.name, key))
        _batch[self, key] = (known + thing, override)

    def source(self, key: K) -> str | None:
        """The file the live thing is from."""
        layers = self._of(key)
        return layers[-1][0] if layers else None

    def _of(self, key: K) -> list[tuple[str, V]]:
        if key in self._layers:
            return self._layers[key]
        return [(ENGINE, self.table[key])] if key in self.table else []

    def _check(self, source: str, key: K, override: bool | None) -> None:
        below = []
        for other, _thing in self._of(key):
            if other == source:
                break
            below.append(other)
        if below and override is False:
            raise CollisionError("%s %r is %s's already, and it does not say override" % (self.name, key, below[-1]))
        if override and not below:
            raise CollisionError("%s %r overrides nothing" % (self.name, key))

    def _put(self, source: str, key: K, thing: V) -> None:
        layers = self._layers[key] = list(self._of(key))
        place = next((i for i, (other, _thing) in enumerate(layers) if other == source), len(layers))
        layers[place : place + 1] = [(source, thing)]
        self._set(key, layers[-1][1])

    def _drop(self, source: str, key: K) -> None:
        layers = self._layers[key] = [layer for layer in self._layers[key] if layer[0] != source]
        if layers:
            self._set(key, layers[-1][1])
            return
        del self._layers[key]
        if self.table.pop(key, None) is not None and self._changed:
            self._changed(key, None)

    def _set(self, key: K, thing: V) -> None:
        if self.table.get(key) is not thing:
            self.table[key] = thing  # a key keeps its place
            if self._changed:
                self._changed(key, thing)


_kinds: list[Kind[Any, Any]] = []
_batch: _Batch | None = None  # what the file being loaded has registered


def load(path: str, source: str) -> None:
    """Import a file as `source` ("core/commands/do_look.py") and register all
    that it adds, or nothing: whatever is wrong raises first."""
    global _batch
    name = "rom24_pack." + source.removesuffix(".py").replace("/", ".")
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError("no import loader for %s" % path)
    module = importlib.util.module_from_spec(spec)
    old = sys.modules.get(name)
    _batch = batch = {}
    sys.modules[name] = module  # pydantic looks there for the names a class uses
    try:
        spec.loader.exec_module(module)
        for (kind, key), (_thing, override) in batch.items():
            kind._check(source, key, override)
    except BaseException as exc:
        if old is None:
            del sys.modules[name]
        else:
            sys.modules[name] = old
        if isinstance(exc, CollisionError):
            raise CollisionError("%s: %s" % (source, exc)) from None
        raise
    finally:
        _batch = None
    _drop(source, keep=batch)
    for (kind, key), (thing, _override) in batch.items():
        kind._put(source, key, thing)


def unload(source: str) -> None:
    """Take away everything a file registered."""
    _drop(source, keep={})


def _drop(source: str, keep: _Batch) -> None:
    for kind in _kinds:
        for key in [key for key, layers in kind._layers.items() if any(other == source for other, _thing in layers)]:
            if (kind, key) not in keep:
                kind._drop(source, key)


def sources() -> dict[str, dict[str, int]]:
    """Each file that registered something, with how many of each kind."""
    found: dict[str, dict[str, int]] = {}
    for kind in _kinds:
        for layers in kind._layers.values():
            for source, _thing in layers:
                if source != ENGINE:
                    counts = found.setdefault(source, {})
                    counts[kind.name] = counts.get(kind.name, 0) + 1
    return found
