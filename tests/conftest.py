"""Command-lookup fixtures for the tests/ suite.

The session-scoped ``booted_world`` fixture these depend on is defined in the
repo-root ``conftest.py`` so it is shared with the per-area tests too (the world
boots exactly once per session — ``boot_db`` is not idempotent).
"""

import pytest


@pytest.fixture
def command(booted_world):
    """Look up a command's function by its registered name.

    Commands live in packs/core and are loaded by file path, so they are not
    importable as ``rom24.commands.<name>``. They register into
    ``interp.cmd_table`` by name, which is how tests reach them.
    """
    from rom24 import interp

    return lambda name: interp.cmd_table[name].do_fun


@pytest.fixture
def command_source(booted_world):
    """Return the full source file text of a command (for marker regression checks).

    A command's do_fun is api._command_shim's ctx-shim closure: `inspect.
    getsourcefile` on it always resolves to api.py, where the shim itself
    is defined, never the command's real file in src/packs/core/commands.
    The shim closes over the real function (its one freevar, "func");
    pull that back out through the closure cell and resolve the real
    file from THAT instead. (tools/stock_audit/function_inventory.py
    takes another way past this shim: it reads the shim's __name__,
    copied from the real function, and finds that name in its AST scan.)
    """
    import inspect

    from rom24 import interp

    def _unwrap(fn):
        freevars = fn.__code__.co_freevars
        if fn.__closure__ and "func" in freevars:
            return fn.__closure__[freevars.index("func")].cell_contents
        return fn

    def _get(name):
        fn = _unwrap(interp.cmd_table[name].do_fun)
        with open(inspect.getsourcefile(fn)) as fp:
            return fp.read()

    return _get


class _FakeClock:
    """Monotonic clock the test moves by hand."""

    def __init__(self, start=1000.0):
        self.now = start

    def __call__(self):
        return self.now

    def advance(self, seconds):
        self.now += seconds


class _DiscordSpy:
    """Captures what the notifier would post to Discord. No network."""

    def __init__(self):
        self.posts = []
        self.payloads = []
        self.clock = _FakeClock()
        self.notifier = None

    def __call__(self, url, payload):
        self.payloads.append(payload)
        self.posts.append(payload["content"])

    def drain(self):
        self.notifier.drain()
        return self.posts


@pytest.fixture
def discord():
    """Route notify through a fake poster with a fake clock; no thread, no network."""
    from rom24 import notify

    spy = _DiscordSpy()
    spy.notifier = notify.configure(
        webhook="https://discord.invalid/hook",
        poster=spy,
        clock=spy.clock,
        env="test",
        version="9.9.9",
        start_thread=False,
    )
    yield spy
    notify.reset()
