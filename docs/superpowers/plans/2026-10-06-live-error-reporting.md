# Live Error Reporting Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Contain each runtime failure to the player, tick subsystem, or entity that caused it, and report every swallowed exception plus boot/shutdown/crash-recovery events to a Discord webhook.

**Architecture:** A new `notify` module queues Discord messages and posts them from a daemon thread (deduplicated, rate-safe, stdlib only). A new `boundary` module provides a `guard` context manager that reports and swallows an exception, plus a sliding-window circuit breaker. `comm`, `update`, and `fight` wrap their per-player, per-subsystem, and per-entity work in `guard`. A new `lifecycle` module writes a run marker on boot and removes it on shutdown, so an unclean exit is detected at the next boot.

**Tech Stack:** Python 3.12 stdlib (`urllib.request`, `queue`, `threading`, `signal`, `json`), pytest, uv, kustomize.

**Spec:** `docs/superpowers/specs/2026-10-06-live-error-reporting-design.md`

**Deviations from the spec (small, deliberate):**
- The spec's `guarded(fn, ...) -> bool` is implemented as a `guard(...)` context manager with a `.failed` flag. Reason: the loop bodies being wrapped use `continue`, which a context manager keeps working without restructuring the loops.
- `guard` and the circuit breaker live in a new `src/rom24/boundary.py`, not in `comm.py`. Reason: `update.py` and `fight.py` need `guard`, and importing `comm` from them risks import cycles.
- Boot/shutdown marker logic lives in a new `src/rom24/lifecycle.py`, called from `comm.game_loop`. Reason: `game_loop` cannot run in tests (`boot_db` is not idempotent), so the logic must be testable on its own.
- `report_exception` also takes `entity=`. Spec §1 says entity reports carry the entity; §2's signature omitted it.
- SIGINT (Ctrl-C) gets the same handler as SIGTERM. Otherwise every local Ctrl-C would be reported as a crash at the next boot.
- `game_loop` no longer resets `done = False` before the loop. Otherwise a SIGTERM that arrives during the 30–60 s boot would be ignored.

## Global Constraints

- No new dependencies. Stdlib only.
- Webhook env var: `PYROM_DISCORD_WEBHOOK`. Unset or empty → every notify call is a no-op and no thread starts.
- Environment label env var: `PYROM_ENV`, default `local`.
- Version: `importlib.metadata.version("rom24")`, falling back to `unknown`.
- Discord message limit: 2000 characters.
- Dedup window: 10 minutes (600 s). Queue cap: 100. HTTP timeout: 5 s.
- Circuit breaker: halt when more than 50 errors occur within 10 s.
- Apology text, exact: `Oops — something broke. It's been reported.`
- Login (nanny-state) input is never posted.
- Marker file: `running.marker` in `settings.SYSTEM_DIR`.
- Shutdown flush: at most 2 s.
- Tests never touch the network. Use the fake poster, fake clock, and `tmp_path`.
- The working tree has unrelated dirty files (`bug.txt`, `typo.txt`, `mem.dmp`, `.coverage`, `src/data/players/...`). Commit only the files each task names. Never `git add -A` or `git add .`.
- Run tests with: `uv run pytest <path> -v --no-cov -p no:cacheprovider`.

## Review Focus

Inputs the spec implies but its listed tests do not exercise. Each one has a test in the owning task.

1. **A huge or markdown-heavy exception message** (e.g. a `KeyError` whose repr is 10,000 characters, or a traceback containing a triple backtick) → the post is still at most 2000 characters and the code block stays closed. Test: Task 1, `test_huge_message_stays_under_limit_with_closed_fence`.
2. **A player command containing `@everyone` or `@here`** that raises → the post must not ping the server. Test: Task 2, `test_payload_disables_mentions`.
3. **An exception with no frame inside `rom24` or a pack** (raised entirely from stdlib code) → fingerprinting falls back to the last frame and does not crash. Test: Task 1, `test_fingerprint_falls_back_when_no_frame_is_ours`.
4. **The webhook returns an HTTP error** (Discord rate limit 429, or a revoked webhook 404) → logged as a warning, never raised, and the next report still posts. Test: Task 2, `test_http_error_is_swallowed_and_next_post_works`.
5. **A corrupt or empty marker file** (the pod was killed mid-write) → boot still posts `crash_recovered` with "an unknown time" and boots normally. Test: Task 6, `test_corrupt_marker_still_reports_recovery`.

---

## File Structure

| File | Status | Responsibility |
|---|---|---|
| `src/rom24/notify.py` | Create | Discord formatting, dedup, queue, daemon poster, module-level no-op facade |
| `src/rom24/boundary.py` | Create | `guard` context manager, `CircuitBreaker`, crash-proof `describe(entity)` |
| `src/rom24/lifecycle.py` | Create | Run marker, boot / crash-recovered / shutdown notices |
| `src/rom24/comm.py` | Modify | Command boundary in `process_input`, apology, breaker check, lifecycle calls, `shutdown_reason` |
| `src/rom24/update.py` | Modify | Subsystem guards in `update_handler`; entity guards in `npc_update`, `char_update`, `aggr_update` |
| `src/rom24/fight.py` | Modify | Entity guard in `violence_update` |
| `src/rom24/pyom.py` | Modify | SIGTERM/SIGINT handler |
| `src/packs/core/commands/do_shutdown.py`, `do_reboot.py` | Modify | Set `comm.shutdown_reason` |
| `conftest.py` (repo root) | Modify | Autouse isolation: no real webhook, fresh breaker |
| `tests/conftest.py` | Modify | `discord` spy fixture |
| `tests/test_notify.py` | Create | Notifier tests |
| `tests/test_boundary.py` | Create | Guard and breaker tests |
| `tests/gameplay/test_error_boundaries.py` | Create | Command, subsystem, entity boundary tests |
| `tests/test_lifecycle.py` | Create | Marker, signal, shutdown-reason tests |
| `k8s/base/pyrom-deployment.yaml`, `k8s/overlays/{prod,dev}/pyrom-configmap.yaml`, `DEPLOYMENT.md` | Modify | Webhook Secret, `PYROM_ENV`, docs |

---

### Task 1: Notifier core — formatting and dedup

**Files:**
- Create: `src/rom24/notify.py`
- Modify: `tests/conftest.py` (add the `discord` fixture)
- Test: `tests/test_notify.py`

**Interfaces:**
- Consumes: `rom24.settings.PACKS_DIR`, `rom24.settings.AREAS_DIR`.
- Produces (used by Tasks 2–6):
  - `notify.package_version() -> str`
  - `notify.fingerprint(exc: BaseException) -> str`
  - `class notify.Notifier(webhook: str, *, env="local", version=None, poster=http_post, clock=time.monotonic, start_thread=True)` with methods
    `report_exception(exc, *, ch=None, cmd=None, room=None, subsystem=None, entity=None) -> None`,
    `report_lifecycle(event: str, detail: str = "") -> None`,
    `drain() -> None` (post everything queued on the calling thread),
    and attribute `dropped: int`.
  - `notify.http_post(url: str, payload: dict) -> None` (real poster; Task 2 tests it indirectly).
  - Test fixture `discord` → object with `.posts: list[str]`, `.clock` (has `.advance(seconds)`), `.notifier`, `.drain() -> list[str]`.

In this task the Notifier is used with `start_thread=False`; the thread, `flush`, drop counting, and the module-level facade come in Task 2. Write the whole module now anyway, because the pieces share state. Task 2 adds their tests.

- [ ] **Step 1: Add the `discord` fixture to `tests/conftest.py`**

Append to `tests/conftest.py`:

```python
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
```

- [ ] **Step 2: Write the failing tests**

Create `tests/test_notify.py`:

````python
"""Discord notifier: message format, dedup, delivery safety. No network."""
import pytest

from rom24 import notify


def _raise(exc):
    try:
        raise exc
    except Exception as caught:  # noqa: BLE001
        return caught


class _Ch:
    name = "Bub"


def test_exception_post_has_title_fields_and_traceback(discord):
    exc = _raise(KeyError("pit"))
    discord.notifier.report_exception(
        exc, ch=_Ch(), cmd="get all pit", room=3001, subsystem="command"
    )
    [post] = discord.drain()
    assert post.startswith("🔴 **KeyError: 'pit'**")
    for field in ("env=test", "version=9.9.9", "player=Bub", "cmd=get all pit",
                  "room=3001", "subsystem=command"):
        assert field in post
    assert "```py\n" in post and post.endswith("\n```")
    assert "Traceback (most recent call last)" in post


def test_absent_fields_are_omitted(discord):
    discord.notifier.report_exception(_raise(ValueError("x")), subsystem="npc_update")
    [post] = discord.drain()
    assert "player=" not in post and "cmd=" not in post and "room=" not in post
    assert "subsystem=npc_update" in post


def test_same_fingerprint_inside_window_posts_once_then_counts(discord):
    def boom():
        raise RuntimeError("same line")

    for _ in range(4):
        discord.notifier.report_exception(_raise_from(boom))
    assert len(discord.drain()) == 1

    discord.clock.advance(notify.DEDUP_WINDOW + 1)
    discord.notifier.report_exception(_raise_from(boom))
    posts = discord.drain()
    assert len(posts) == 2
    assert "(×3 since last report)" in posts[1]


def _raise_from(fn):
    try:
        fn()
    except Exception as caught:  # noqa: BLE001
        return caught


def test_different_fingerprints_both_post(discord):
    discord.notifier.report_exception(_raise(KeyError("a")))
    discord.notifier.report_exception(_raise(ValueError("b")))
    assert len(discord.drain()) == 2


def test_long_traceback_keeps_the_innermost_frames(discord):
    def recurse(n):
        if n == 0:
            raise RuntimeError("deepest")
        recurse(n - 1)

    exc = _raise_from(lambda: recurse(200))
    discord.notifier.report_exception(exc)
    [post] = discord.drain()
    assert len(post) <= notify.DISCORD_LIMIT
    assert "RuntimeError: deepest" in post.split("```py")[1]  # tail kept
    assert "…" in post  # head trimmed


def test_huge_message_stays_under_limit_with_closed_fence(discord):
    # Review Focus 1: giant repr plus a triple backtick inside the traceback.
    exc = _raise(KeyError("```" + "x" * 10_000))
    discord.notifier.report_exception(exc, cmd="say " + "y" * 5000)
    [post] = discord.drain()
    assert len(post) <= notify.DISCORD_LIMIT
    assert post.endswith("\n```")
    assert post.count("```") == 2  # only our own fence: open + close


def test_fingerprint_prefers_the_deepest_frame_in_our_code(discord):
    # The KeyError is raised inside rom24/notify.py (unknown lifecycle event),
    # below a frame in this test file; the rom24 frame must win.
    exc = _raise_from(lambda: discord.notifier.report_lifecycle("no-such-event"))
    assert notify.fingerprint(exc).startswith("KeyError@notify.py:")


def test_fingerprint_falls_back_when_no_frame_is_ours():
    # Review Focus 3: every frame is stdlib (json), none in rom24 or packs.
    import json

    exc = _raise_from(lambda: json.loads("{not json"))
    fp = notify.fingerprint(exc)
    assert fp.startswith("JSONDecodeError@")
    assert ":" in fp


def test_lifecycle_lines(discord):
    discord.notifier.report_lifecycle("boot", "port 1337, 49 areas, boot 4.2 s")
    discord.notifier.report_lifecycle("shutdown", "SIGTERM")
    discord.notifier.report_lifecycle("crash_recovered", "previous run started 2026-10-06T12:00:00Z")
    assert discord.drain() == [
        "🟢 pyrom 9.9.9 (test) ready — port 1337, 49 areas, boot 4.2 s",
        "⚪ pyrom 9.9.9 (test) shutting down — SIGTERM",
        "🟠 pyrom 9.9.9 (test) recovered from an unclean exit — previous run started 2026-10-06T12:00:00Z",
    ]


def test_package_version_is_a_string():
    assert isinstance(notify.package_version(), str)
````

- [ ] **Step 3: Run the tests to verify they fail**

Run: `uv run pytest tests/test_notify.py -v --no-cov -p no:cacheprovider`
Expected: FAIL / ERROR with `ImportError: cannot import name 'notify' from 'rom24'`.

- [ ] **Step 4: Write `src/rom24/notify.py`**

````python
"""Discord webhook notifier for swallowed exceptions and server lifecycle events.

Off unless PYROM_DISCORD_WEBHOOK is set: every public call is then a no-op and
no thread starts. When on, reports are queued and posted by a daemon thread, so
the game loop never waits on the network. Repeats of the same failure inside
DEDUP_WINDOW are counted instead of posted.
"""
import importlib.metadata
import json
import logging
import os
import queue
import threading
import time
import traceback
import urllib.request

from rom24 import settings

logger = logging.getLogger(__name__)

WEBHOOK_ENV = "PYROM_DISCORD_WEBHOOK"
ENV_NAME_ENV = "PYROM_ENV"
DISCORD_LIMIT = 2000
HEADROOM = 100  # room for the "reports dropped" line added at send time
DEDUP_WINDOW = 600.0
QUEUE_MAX = 100
POST_TIMEOUT = 5
USER_AGENT = "DiscordBot (https://github.com/bubthegreat/rom24, 1.0)"
FENCE_OPEN = "```py\n"
FENCE_CLOSE = "\n```"

LIFECYCLE = {
    "boot": ("🟢", "ready"),
    "shutdown": ("⚪", "shutting down"),
    "crash_recovered": ("🟠", "recovered from an unclean exit"),
}

_OUR_DIRS = tuple(
    os.path.abspath(d) + os.sep
    for d in (os.path.dirname(__file__), settings.PACKS_DIR, settings.AREAS_DIR)
)


def package_version():
    try:
        return importlib.metadata.version("rom24")
    except importlib.metadata.PackageNotFoundError:
        return "unknown"


def http_post(url, payload):
    """POST one JSON payload to the webhook. Raises on any HTTP or network error."""
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json", "User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(request, timeout=POST_TIMEOUT):
        pass


def fingerprint(exc):
    """Exception type + file:line of the deepest frame in our code (else the last frame)."""
    frames = traceback.extract_tb(exc.__traceback__)
    ours = [f for f in frames if os.path.abspath(f.filename).startswith(_OUR_DIRS)]
    picked = ours or frames
    if picked:
        frame = picked[-1]
        where = "%s:%d" % (os.path.basename(frame.filename), frame.lineno)
    else:
        where = "?"
    return "%s@%s" % (type(exc).__name__, where)


def _defence(text):
    return text.replace("```", "ˋˋˋ")


def _clip(text, limit):
    text = str(text)
    return text if len(text) <= limit else text[: limit - 1] + "…"


class Notifier:
    def __init__(
        self,
        webhook,
        *,
        env="local",
        version=None,
        poster=http_post,
        clock=time.monotonic,
        start_thread=True,
    ):
        self.webhook = webhook
        self.env = env
        self.version = version or package_version()
        self.dropped = 0
        self._poster = poster
        self._clock = clock
        self._queue = queue.Queue(maxsize=QUEUE_MAX)
        self._seen = {}  # fingerprint -> [last_posted_at, suppressed_count]
        self._lock = threading.Lock()
        self._thread = None
        if start_thread:
            self._thread = threading.Thread(target=self._worker, name="notify", daemon=True)
            self._thread.start()

    # -- reporting (game thread) ------------------------------------------

    def report_exception(self, exc, *, ch=None, cmd=None, room=None, subsystem=None, entity=None):
        fp = fingerprint(exc)
        now = self._clock()
        seen = self._seen.get(fp)
        if seen and now - seen[0] < DEDUP_WINDOW:
            seen[1] += 1
            return
        repeats = seen[1] if seen else 0
        self._seen[fp] = [now, 0]
        self._enqueue(
            self.format_exception(
                exc, repeats=repeats, ch=ch, cmd=cmd, room=room,
                subsystem=subsystem, entity=entity,
            )
        )

    def report_lifecycle(self, event, detail=""):
        icon, words = LIFECYCLE[event]
        text = "%s pyrom %s (%s) %s" % (icon, self.version, self.env, words)
        if detail:
            text += " — " + detail
        self._enqueue(_clip(text, DISCORD_LIMIT - HEADROOM))

    def format_exception(self, exc, *, repeats=0, ch=None, cmd=None, room=None, subsystem=None, entity=None):
        title = "🔴 **%s: %s**" % (type(exc).__name__, _clip(exc, 200))
        if repeats:
            title += " (×%d since last report)" % repeats
        fields = [
            ("env", self.env),
            ("version", self.version),
            ("player", getattr(ch, "name", None)),
            ("cmd", cmd),
            ("room", room),
            ("subsystem", subsystem),
            ("entity", entity),
        ]
        meta = " · ".join(
            "%s=%s" % (key, _clip(value, 120)) for key, value in fields if value not in (None, "")
        )
        # Player text and exception messages may contain ``` - neutralize it so
        # the only code fence in the message is ours.
        title, meta = _defence(title), _defence(meta)
        tb = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))
        tb = _defence(tb.rstrip("\n"))
        budget = DISCORD_LIMIT - HEADROOM - len(title) - len(meta) - len(FENCE_OPEN) - len(FENCE_CLOSE) - 2
        if len(tb) > budget:
            tb = "…" + tb[-(budget - 1):]
        return "%s\n%s\n%s%s%s" % (title, meta, FENCE_OPEN, tb, FENCE_CLOSE)

    def _enqueue(self, content):
        try:
            self._queue.put_nowait(content)
        except queue.Full:
            with self._lock:
                self.dropped += 1

    # -- delivery (worker thread, or caller via drain) ---------------------

    def _send_one(self, content):
        with self._lock:
            dropped, self.dropped = self.dropped, 0
        if dropped:
            content = "⚠ %d reports dropped (queue full)\n%s" % (dropped, content)
        payload = {"content": content, "allowed_mentions": {"parse": []}}
        try:
            self._poster(self.webhook, payload)
        except Exception as exc:  # noqa: BLE001 - never let delivery hurt the game
            logger.warning("Discord notify failed: %s", exc)

    def _worker(self):
        while True:
            content = self._queue.get()
            try:
                self._send_one(content)
            finally:
                self._queue.task_done()

    def drain(self):
        """Post everything queued, on the calling thread."""
        while True:
            try:
                content = self._queue.get_nowait()
            except queue.Empty:
                return
            try:
                self._send_one(content)
            finally:
                self._queue.task_done()

    def flush(self, timeout):
        """Wait until the queue is empty. Return False if `timeout` seconds pass first."""
        if self._thread is None:
            self.drain()
            return True
        deadline = time.monotonic() + timeout
        while self._queue.unfinished_tasks:
            if time.monotonic() >= deadline:
                return False
            time.sleep(0.05)
        return True


# -- module facade: no-op unless a webhook is configured -------------------

_notifier = None
_configured = False


def configure(webhook=None, **kwargs):
    """Build the module notifier. webhook=None reads PYROM_DISCORD_WEBHOOK; empty disables."""
    global _notifier, _configured
    if webhook is None:
        webhook = os.environ.get(WEBHOOK_ENV, "")
    kwargs.setdefault("env", os.environ.get(ENV_NAME_ENV, "local"))
    _notifier = Notifier(webhook, **kwargs) if webhook else None
    _configured = True
    return _notifier


def reset():
    """Forget the module notifier; the next call re-reads the environment."""
    global _notifier, _configured
    _notifier = None
    _configured = False


def _get():
    if not _configured:
        configure()
    return _notifier


def report_exception(exc, **context):
    notifier = _get()
    if notifier:
        notifier.report_exception(exc, **context)


def report_lifecycle(event, detail=""):
    notifier = _get()
    if notifier:
        notifier.report_lifecycle(event, detail)


def flush(timeout):
    notifier = _get()
    return notifier.flush(timeout) if notifier else True
````

- [ ] **Step 5: Run the tests to verify they pass**

Run: `uv run pytest tests/test_notify.py -v --no-cov -p no:cacheprovider`
Expected: all 10 tests PASS.

- [ ] **Step 6: Commit**

```bash
git add src/rom24/notify.py tests/test_notify.py tests/conftest.py
git commit -m "Add Discord notifier: exception/lifecycle formatting and dedup"
```

---

### Task 2: Notifier delivery — no-op default, queue, thread, failures

**Files:**
- Modify: `conftest.py` (repo root: autouse isolation fixture)
- Test: `tests/test_notify.py` (append)

**Interfaces:**
- Consumes: everything Task 1 produced.
- Produces: autouse fixture `_isolate_reporting` in the root `conftest.py`. Every test runs with `PYROM_DISCORD_WEBHOOK` unset and a fresh notifier. Task 3 extends it to also reset `boundary.breaker`.

- [ ] **Step 1: Add the autouse isolation fixture to the repo-root `conftest.py`**

Append to `/home/bub/Development/rom24/conftest.py`:

```python
@pytest.fixture(autouse=True)
def _isolate_reporting(monkeypatch):
    """No test may post to a real Discord webhook, even if the shell exports one."""
    from rom24 import notify

    monkeypatch.delenv(notify.WEBHOOK_ENV, raising=False)
    notify.reset()
    yield
    notify.reset()
```

- [ ] **Step 2: Write the failing tests**

Append to `tests/test_notify.py`:

```python
import threading
import urllib.error


def test_unset_webhook_is_a_noop_and_starts_no_thread():
    before = {t.name for t in threading.enumerate()}
    notify.report_exception(_raise(KeyError("x")))
    notify.report_lifecycle("boot")
    assert notify.flush(0.1) is True
    assert notify._get() is None
    assert "notify" not in {t.name for t in threading.enumerate()} - before


def test_empty_webhook_is_a_noop(monkeypatch):
    monkeypatch.setenv(notify.WEBHOOK_ENV, "")
    notify.reset()
    assert notify._get() is None


def test_module_facade_routes_to_configured_notifier(discord):
    notify.report_exception(_raise(KeyError("via facade")), subsystem="x")
    notify.report_lifecycle("shutdown", "test")
    assert len(discord.drain()) == 2


def test_payload_disables_mentions(discord):
    # Review Focus 2: a player's "@everyone" must not ping the server.
    discord.notifier.report_exception(_raise(KeyError("k")), cmd="say @everyone hi")
    discord.drain()
    assert discord.payloads[0]["allowed_mentions"] == {"parse": []}
    assert "@everyone" in discord.payloads[0]["content"]


def test_full_queue_drops_without_blocking_and_reports_the_count(discord):
    for i in range(notify.QUEUE_MAX + 5):
        discord.notifier.report_lifecycle("boot", str(i))
    assert discord.notifier.dropped == 5
    posts = discord.drain()
    assert len(posts) == notify.QUEUE_MAX
    assert posts[0].startswith("⚠ 5 reports dropped (queue full)\n")
    assert not posts[1].startswith("⚠")


def test_http_error_is_swallowed_and_next_post_works(discord, caplog):
    # Review Focus 4: Discord answers 429; delivery logs and moves on.
    calls = []

    def flaky(url, payload):
        calls.append(payload)
        if len(calls) == 1:
            raise urllib.error.HTTPError(url, 429, "Too Many Requests", {}, None)

    discord.notifier._poster = flaky
    discord.notifier.report_lifecycle("boot", "one")
    discord.notifier.report_lifecycle("boot", "two")
    discord.notifier.drain()
    assert len(calls) == 2
    assert "Discord notify failed" in caplog.text


def test_thread_delivers_and_flush_waits():
    posted = []
    done = threading.Event()

    def poster(url, payload):
        posted.append(payload["content"])
        done.set()

    n = notify.Notifier("https://discord.invalid/hook", poster=poster, version="1", env="t")
    n.report_lifecycle("boot", "threaded")
    assert n.flush(2) is True
    assert done.is_set()
    assert posted == ["🟢 pyrom 1 (t) ready — threaded"]


def test_flush_gives_up_after_timeout():
    release = threading.Event()

    def slow(url, payload):
        release.wait(5)

    n = notify.Notifier("https://discord.invalid/hook", poster=slow, version="1")
    n.report_lifecycle("boot")
    try:
        assert n.flush(0.2) is False
    finally:
        release.set()
```

- [ ] **Step 3: Run the tests**

Run: `uv run pytest tests/test_notify.py -v --no-cov -p no:cacheprovider`
Expected: all PASS. Task 1's module already contains this behavior. If a test fails, the bug is in `notify.py`. Fix the module, not the test.

- [ ] **Step 4: Run the whole suite to confirm the autouse fixture breaks nothing**

Run: `uv run pytest tests src/areas -q --no-cov -p no:cacheprovider`
Expected: all PASS (91 existing + new).

- [ ] **Step 5: Commit**

```bash
git add conftest.py tests/test_notify.py
git commit -m "Test notifier delivery; isolate every test from real webhooks"
```

---

### Task 3: `boundary` — guard, circuit breaker, describe

**Files:**
- Create: `src/rom24/boundary.py`
- Modify: `conftest.py` (repo root: extend `_isolate_reporting`)
- Test: `tests/test_boundary.py`

**Interfaces:**
- Consumes: `notify.report_exception(exc, *, ch, cmd, room, subsystem, entity)`.
- Produces (used by Tasks 4–5):
  - `boundary.HALT_ERRORS = 50`, `boundary.HALT_WINDOW = 10.0`
  - `class boundary.CircuitBreaker(limit=HALT_ERRORS, window=HALT_WINDOW, clock=time.monotonic)` with `record() -> bool`, `tripped: bool`.
  - `boundary.breaker` — the module-wide `CircuitBreaker` every `guard` records into.
  - `boundary.describe(entity) -> str | None`
  - `class boundary.guard(subsystem: str, *, ch=None, cmd=None, room=None, entity=None)` — context manager. Swallows any `Exception` raised in its block, reports it, records it with `breaker`, and sets `.failed = True`. `KeyboardInterrupt`, `SystemExit`, and other non-`Exception` errors pass through.

- [ ] **Step 1: Write the failing tests**

Create `tests/test_boundary.py`:

```python
"""Error boundaries: swallow, report, and count failures."""
import pytest

from rom24 import boundary


class _Clock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


def test_guard_swallows_reports_and_flags(discord):
    with boundary.guard("npc_update", room=3001) as g:
        raise RuntimeError("spec_fun broke")
    assert g.failed is True
    [post] = discord.drain()
    assert "RuntimeError: spec_fun broke" in post
    assert "subsystem=npc_update" in post and "room=3001" in post


def test_guard_without_error_is_silent(discord):
    with boundary.guard("npc_update") as g:
        pass
    assert g.failed is False
    assert discord.drain() == []


def test_guard_lets_continue_work_inside_loops(discord):
    seen = []
    for i in range(3):
        with boundary.guard("loop"):
            if i == 0:
                continue
            if i == 1:
                raise ValueError("one")
            seen.append(i)
    assert seen == [2]


def test_guard_does_not_swallow_keyboard_interrupt():
    with pytest.raises(KeyboardInterrupt):
        with boundary.guard("loop"):
            raise KeyboardInterrupt


def test_guard_survives_a_failing_notifier(monkeypatch):
    def broken(exc, **context):
        raise OSError("notify down")

    monkeypatch.setattr(boundary.notify, "report_exception", broken)
    with boundary.guard("loop") as g:
        raise RuntimeError("x")
    assert g.failed is True


def test_guard_records_into_the_breaker():
    with boundary.guard("loop"):
        raise RuntimeError("x")
    assert len(boundary.breaker._times) == 1


def test_breaker_trips_on_more_than_limit_inside_window():
    clock = _Clock()
    b = boundary.CircuitBreaker(limit=50, window=10.0, clock=clock)
    for _ in range(50):
        clock.now += 0.1
        assert b.record() is False
    clock.now += 0.1
    assert b.record() is True
    assert b.tripped is True


def test_breaker_ignores_errors_spread_over_time():
    clock = _Clock()
    b = boundary.CircuitBreaker(limit=50, window=10.0, clock=clock)
    for _ in range(500):
        clock.now += 1.0  # one error per second: never more than 11 in a window
        b.record()
    assert b.tripped is False


def test_describe_entity():
    class Mob:
        short_descr = "the cityguard"
        vnum = 3060

    class Pc:
        short_descr = ""
        name = "Bub"
        vnum = None

    assert boundary.describe(Mob()) == "the cityguard (vnum 3060)"
    assert boundary.describe(Pc()) == "Bub"
    assert boundary.describe(None) is None


def test_describe_never_raises():
    class Extracted:
        @property
        def short_descr(self):
            raise RuntimeError("gone")  # getattr() defaults only cover AttributeError

    assert boundary.describe(Extracted()) == "<Extracted>"
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/test_boundary.py -v --no-cov -p no:cacheprovider`
Expected: ERROR with `ImportError: cannot import name 'boundary' from 'rom24'`.

- [ ] **Step 3: Write `src/rom24/boundary.py`**

```python
"""Error boundaries: contain one failure to the player, subsystem, or entity that caused it.

Use ``guard`` around one unit of work. If the block raises, the exception is
logged, reported through ``notify``, counted by the circuit breaker, and
swallowed, so the caller moves on to the next unit:

    for npc in npcs:
        with boundary.guard("npc_update", entity=npc):
            ...  # `continue` still works in here

The game loop halts only when ``breaker`` trips: more than HALT_ERRORS errors
inside HALT_WINDOW seconds, which means a hot loop.
"""
import collections
import logging
import time

from rom24 import notify

logger = logging.getLogger(__name__)

HALT_ERRORS = 50
HALT_WINDOW = 10.0


class CircuitBreaker:
    """Trips when more than `limit` errors land inside `window` seconds."""

    def __init__(self, limit=HALT_ERRORS, window=HALT_WINDOW, clock=time.monotonic):
        self.limit = limit
        self.window = window
        self.tripped = False
        self._clock = clock
        self._times = collections.deque()

    def record(self):
        now = self._clock()
        self._times.append(now)
        while self._times and now - self._times[0] > self.window:
            self._times.popleft()
        if len(self._times) > self.limit:
            self.tripped = True
        return self.tripped


breaker = CircuitBreaker()


def describe(entity):
    """Short, crash-proof label for a mob, player, or item: 'name (vnum N)'."""
    if entity is None:
        return None
    try:
        name = (
            getattr(entity, "short_descr", None)
            or getattr(entity, "name", None)
            or type(entity).__name__
        )
        vnum = getattr(entity, "vnum", None)
        return "%s (vnum %s)" % (name, vnum) if vnum else str(name)
    except Exception:  # noqa: BLE001 - a half-extracted entity must not break reporting
        return "<%s>" % type(entity).__name__


class guard:
    """Context manager that reports and swallows any Exception raised in its block."""

    def __init__(self, subsystem, *, ch=None, cmd=None, room=None, entity=None):
        self.subsystem = subsystem
        self.ch = ch
        self.cmd = cmd
        self.room = room
        self.entity = entity
        self.failed = False

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        if exc is None or not isinstance(exc, Exception):
            return False
        self.failed = True
        logger.error(
            "Exception in %s caught - continuing.", self.subsystem, exc_info=(exc_type, exc, tb)
        )
        try:
            notify.report_exception(
                exc,
                ch=self.ch,
                cmd=self.cmd,
                room=self.room,
                subsystem=self.subsystem,
                entity=describe(self.entity),
            )
        except Exception:  # noqa: BLE001 - reporting must never take the game down
            logger.warning("Could not report exception from %s.", self.subsystem, exc_info=True)
        breaker.record()
        return True
```

- [ ] **Step 4: Extend the root `_isolate_reporting` fixture to give every test a fresh breaker**

In `/home/bub/Development/rom24/conftest.py`, replace the `_isolate_reporting` fixture from Task 2 with:

```python
@pytest.fixture(autouse=True)
def _isolate_reporting(monkeypatch):
    """No test may post to a real Discord webhook, even if the shell exports one,
    and no test inherits another test's circuit-breaker count."""
    from rom24 import boundary, notify

    monkeypatch.delenv(notify.WEBHOOK_ENV, raising=False)
    monkeypatch.setattr(boundary, "breaker", boundary.CircuitBreaker())
    notify.reset()
    yield
    notify.reset()
```

- [ ] **Step 5: Run the tests to verify they pass**

Run: `uv run pytest tests/test_boundary.py tests/test_notify.py -v --no-cov -p no:cacheprovider`
Expected: all PASS.

- [ ] **Step 6: Commit**

```bash
git add src/rom24/boundary.py tests/test_boundary.py conftest.py
git commit -m "Add error boundary guard and sliding-window circuit breaker"
```

---

### Task 4: Command boundary and circuit-breaker halt in `comm`

**Files:**
- Modify: `src/rom24/comm.py` (imports; `process_input` at lines 22-29; `game_loop` at lines 240-269)
- Test: `tests/gameplay/test_error_boundaries.py`

**Interfaces:**
- Consumes: `boundary.guard`, `boundary.breaker`, `boundary.HALT_ERRORS`, `boundary.HALT_WINDOW`.
- Produces (used by Task 6):
  - `comm.APOLOGY = "Oops — something broke. It's been reported.\n"`
  - `comm.LOGIN_REDACTED = "<login input redacted>"`
  - `comm.shutdown_reason: str | None` (module global, default `None`)
  - `comm.check_breaker() -> None` — sets `done = True` and the halt reason if the breaker tripped.

- [ ] **Step 1: Write the failing tests**

Create `tests/gameplay/test_error_boundaries.py`:

```python
"""Error boundaries in the live loop: one failure must not hurt anyone else."""
from types import MethodType

import pytest

from helpers import make_pc
from rom24 import api, boundary, comm, interp, living, merc, nanny


class _LiveDesc:
    """Descriptor stand-in that process_input can drive: one queued input line."""

    def __init__(self, ch, line, state=nanny.con_playing):
        self.active = True
        self.command_list = [line]
        self.cmd_ready = True
        self.character = ch
        self.original = None
        self.snoop_by = None
        self.sent = []
        self.connected = MethodType(state, self)

    def is_connected(self, state):
        return self.connected == MethodType(state, self)

    def get_command(self):
        cmd = self.command_list.pop(0) if self.command_list else None
        self.cmd_ready = bool(self.command_list)
        return cmd

    def send(self, text):
        self.sent.append(text)


@pytest.fixture
def temp_commands(booted_world):
    """Register xboomx (raises) and xpingx (answers pong); remove them afterwards."""

    def do_xboomx(ctx):
        raise RuntimeError("boom")

    def do_xpingx(ctx):
        ctx.ch.send("pong")

    api.register("xboomx", do_xboomx, pos=merc.POS_DEAD)
    api.register("xpingx", do_xpingx, pos=merc.POS_DEAD)
    yield
    for name in ("xboomx", "xpingx"):
        interp.cmd_table.pop(name, None)
        if hasattr(living.Living, "do_" + name):
            delattr(living.Living, "do_" + name)


def test_raising_command_apologizes_reports_and_spares_other_players(
    temp_commands, discord, monkeypatch
):
    boomer = make_pc(name="Boomer")
    pinger = make_pc(name="Pinger")
    d1 = _LiveDesc(boomer, "xboomx now")
    d2 = _LiveDesc(pinger, "xpingx")
    monkeypatch.setattr(merc, "descriptor_list", [d1, d2])

    comm.process_input()

    assert d1.sent == [comm.APOLOGY]
    assert "pong" in "".join(pinger.captured)
    [post] = discord.drain()
    assert "RuntimeError: boom" in post
    assert "player=Boomer" in post
    assert "cmd=xboomx now" in post
    assert "room=%d" % merc.ROOM_VNUM_SCHOOL in post
    assert "subsystem=command" in post


def test_login_input_is_never_posted(discord, monkeypatch, booted_world):
    def con_boom(self):
        self.get_command()
        raise RuntimeError("login broke")

    d = _LiveDesc(make_pc(name="Newbie"), "hunter2", state=con_boom)
    monkeypatch.setattr(merc, "descriptor_list", [d])

    comm.process_input()

    assert d.sent == [comm.APOLOGY]
    [post] = discord.drain()
    assert "hunter2" not in post
    assert "cmd=" + comm.LOGIN_REDACTED in post
    assert "player=" not in post


def test_check_breaker_halts_with_reason(monkeypatch):
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    for _ in range(boundary.HALT_ERRORS + 1):
        boundary.breaker.record()

    comm.check_breaker()

    assert comm.done is True
    assert comm.shutdown_reason.startswith("halt: more than 50 errors")


def test_check_breaker_does_nothing_when_healthy(monkeypatch):
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    comm.check_breaker()
    assert comm.done is False
    assert comm.shutdown_reason is None
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/gameplay/test_error_boundaries.py -v --no-cov -p no:cacheprovider`
Expected: FAIL. The raising command propagates `RuntimeError: boom` out of `process_input`, and `comm.APOLOGY` / `comm.check_breaker` do not exist yet.

- [ ] **Step 3: Implement in `src/rom24/comm.py`**

Add to the imports (after `from rom24 import instance`):

```python
from rom24 import boundary
```

Replace the `done = False` global and `process_input` (lines 19-29) with:

```python
done = False
shutdown_reason = None

APOLOGY = "Oops — something broke. It's been reported.\n"
LOGIN_REDACTED = "<login input redacted>"


def process_input():
    for d in merc.descriptor_list:
        if d.active and d.cmd_ready and d.connected:
            _process_descriptor(d)


def _process_descriptor(d):
    """Run one queued input line. A failure reaches only this descriptor."""
    playing = d.is_connected(nanny.con_playing)
    ch = handler_ch.CH(d) if playing else None
    if playing:
        cmd = d.command_list[0] if d.command_list else None
        room = ch.in_room.vnum if ch and ch.in_room else None
    else:
        cmd, room = LOGIN_REDACTED, None  # never post login input (passwords)
    with boundary.guard("command", ch=ch, cmd=cmd, room=room) as g:
        d.connected()
        if d.is_connected(nanny.con_playing):
            ch = handler_ch.CH(d)
            if ch:
                ch.timer = 0
    if g.failed:
        d.send(APOLOGY)


def check_breaker():
    """Halt the loop if errors are arriving fast enough to mean a hot loop."""
    global done, shutdown_reason
    if boundary.breaker.tripped and not done:
        shutdown_reason = "halt: more than %d errors in %d s" % (
            boundary.HALT_ERRORS,
            boundary.HALT_WINDOW,
        )
        logger.critical("Circuit breaker tripped (%s); halting.", shutdown_reason)
        done = True
```

Replace the loop at the end of `game_loop` (from `done = False` through the end of the function) with:

```python
    while not done:
        with boundary.guard("game_loop"):
            server.poll()
            process_input()
            update_handler()
        check_breaker()
```

Also change `global done` at the top of `game_loop` to `global done, shutdown_reason`. Delete the old `done = False` and `errors = 0` lines inside `game_loop`. A SIGTERM during boot must not be undone (see plan header).

- [ ] **Step 4: Run the tests to verify they pass**

Run: `uv run pytest tests/gameplay/test_error_boundaries.py -v --no-cov -p no:cacheprovider`
Expected: 4 PASS.

- [ ] **Step 5: Run the whole suite**

Run: `uv run pytest tests src/areas -q --no-cov -p no:cacheprovider`
Expected: all PASS.

- [ ] **Step 6: Commit**

```bash
git add src/rom24/comm.py tests/gameplay/test_error_boundaries.py
git commit -m "Contain command failures per player; halt only on error bursts"
```

---

### Task 5: Tick and entity boundaries in `update` and `fight`

**Files:**
- Modify: `src/rom24/update.py` (`npc_update` ~line 270, `char_update` ~line 452, `aggr_update` ~line 781, `update_handler` ~line 858)
- Modify: `src/rom24/fight.py` (`violence_update` lines 24-44)
- Test: `tests/gameplay/test_error_boundaries.py` (append)

**Interfaces:**
- Consumes: `boundary.guard`.
- Produces: no new names. Behavior: each tick subsystem, and each entity inside the hot loops, fails alone.

Note for the implementer: `npc_update` currently skips every mob without `ACT_UPDATE_ALWAYS`. The check `instance.area_templates[npc.in_room.area]` is always truthy, where ROM C checks `area->empty`. This is a known, separate bug. Do **not** fix it in this task. The spec_fun test below sets `ACT_UPDATE_ALWAYS` so the mob gets past that check.

- [ ] **Step 1: Write the failing tests**

Append to `tests/gameplay/test_error_boundaries.py`:

```python
from helpers import spawn_mob, _room
from rom24 import fight, hotfix, instance, update


@pytest.fixture
def one_pulse(monkeypatch):
    """Arrange for update_handler to run exactly one pulse with npc + violence due."""
    monkeypatch.setattr(update, "previous_pulse", update.get_precise_time() - merc.MILLISECONDS_PER_PULSE - 1)
    monkeypatch.setattr(update, "pulse_area", 999)
    monkeypatch.setattr(update, "pulse_npc", 1)
    monkeypatch.setattr(update, "pulse_violence", 1)
    monkeypatch.setattr(update, "pulse_point", 999)
    monkeypatch.setattr(hotfix, "poll_files", lambda: None)
    monkeypatch.setattr(update, "aggr_update", lambda: None)


def test_failing_subsystem_does_not_stop_the_next(one_pulse, discord, monkeypatch):
    calls = []

    def broken_npc_update():
        raise RuntimeError("npc tick broke")

    monkeypatch.setattr(update, "npc_update", broken_npc_update)
    monkeypatch.setattr(fight, "violence_update", lambda: calls.append("violence"))

    update.update_handler()

    assert calls == ["violence"]
    [post] = discord.drain()
    assert "RuntimeError: npc tick broke" in post
    assert "subsystem=npc_update" in post


def test_raising_spec_fun_does_not_stop_other_mobs(booted_world, discord, monkeypatch):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    broken = spawn_mob(3068, room)
    healthy = spawn_mob(3068, room)
    ran = []

    def spec_boom(mob):
        raise RuntimeError("spec_fun broke")

    def spec_ok(mob):
        ran.append(mob)
        return True  # "handled": npc_update skips the rest of this mob's tick

    for mob, fn in ((broken, spec_boom), (healthy, spec_ok)):
        mob.spec_fun = fn
        mob.act.set_bit(merc.ACT_UPDATE_ALWAYS)
    # Only these two mobs tick, in this order: broken first.
    monkeypatch.setattr(
        instance, "characters", {broken.instance_id: broken, healthy.instance_id: healthy}
    )

    update.npc_update()

    assert ran == [healthy]
    [post] = discord.drain()
    assert "subsystem=npc_update" in post
    assert "entity=" in post
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/gameplay/test_error_boundaries.py -v --no-cov -p no:cacheprovider -k "subsystem or spec_fun"`
Expected: both FAIL with `RuntimeError` propagating out of `update_handler` / `npc_update`.

- [ ] **Step 3: Add the import to `update.py` and `fight.py`**

In `src/rom24/update.py`, add after `from rom24 import instance` (line 19):

```python
from rom24 import boundary
```

In `src/rom24/fight.py`, add after `from rom24 import instance` (line 19):

```python
from rom24 import boundary
```

- [ ] **Step 4: Guard each subsystem in `update_handler`**

Replace the body of the `while current_time >= previous_pulse + merc.MILLISECONDS_PER_PULSE:` loop, from `pulse_area -= 1` to the final `aggr_update()`, with:

```python
        previous_pulse += merc.MILLISECONDS_PER_PULSE

        pulse_area -= 1
        pulse_npc -= 1
        pulse_violence -= 1
        pulse_point -= 1

        for ch in instance.characters.values():
            if ch.daze > 0:
                ch.daze -= 1
            if ch.wait > 0:
                ch.wait -= 1

        if pulse_area <= 0:
            pulse_area = merc.PULSE_AREA
            with boundary.guard("area_update"):
                db.area_update()
            with boundary.guard("instance_number_save"):
                instance_number_save()  # Piggyback on area updates to save the instance number.

        if pulse_npc <= 0:
            pulse_npc = merc.PULSE_MOBILE
            with boundary.guard("npc_update"):
                npc_update()
        if pulse_violence <= 0:
            with boundary.guard("poll_files"):
                hotfix.poll_files()
            pulse_violence = merc.PULSE_VIOLENCE
            with boundary.guard("violence_update"):
                fight.violence_update()
        if pulse_point <= 0:
            pulse_point = merc.PULSE_TICK
            with boundary.guard("wiznet_tick"):
                handler_game.wiznet("TICK!", None, None, merc.WIZ_TICKS, 0, 0)
            # weather_update  ( )
            with boundary.guard("char_update"):
                char_update()
            with boundary.guard("item_update"):
                item_update()
        with boundary.guard("aggr_update"):
            aggr_update()
```

Keep the `previous_pulse += ...` line exactly once. It is shown above only for orientation. Do not duplicate it.

- [ ] **Step 5: Guard each mob in `npc_update`**

Change the loop header and indent the whole existing body one level (4 spaces) under a guard. The body is every line from `if not npc.is_npc() or npc.in_room is None ...` through the final `handler_ch.move_char(npc, door, False)`. Lines inside it are unchanged except for the extra indent. Its `continue` statements keep working inside `with`:

```python
    for npc in list(instance.characters.values()):
        with boundary.guard("npc_update", entity=npc):
            if not npc.is_npc() or npc.in_room is None or npc.is_affected(merc.AFF_CHARM):
                continue

            # Random-tick progs fire each update for any mob that registered one.
            prog_triggers.fire_random(npc)
            # ... every remaining line of the original body, indented one more level ...
                handler_ch.move_char(npc, door, False)
```

(The last line was at 12 spaces and is now at 16.)

- [ ] **Step 6: Guard each character in `char_update`, plus autosave and autoquit**

Change the main loop so the lookup happens inside the guard. A character extracted earlier in the same tick then fails alone (a `KeyError`) instead of aborting the tick for everyone:

```python
    for character_id in id_list:
        with boundary.guard("char_update", entity=instance.characters.get(character_id)):
            ch = instance.characters[character_id]
            if ch.timer > 30:
                ch_quit.append(ch)
            # ... every remaining line of the original loop body, indented one more level,
            # through the final:
            #     fight.damage(ch, ch, 1, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
```

The original body runs from `if ch.timer > 30:` through the `elif ch.position == merc.POS_MORTAL:` branch's `fight.damage(...)` line. Indent all of it one level. Do not change any line.

Then replace the autosave and autoquit loops that follow with:

```python
    for ch in instance.characters.values():
        if not ch.is_npc() and ch.desc and save_number == 28:
            with boundary.guard("autosave", entity=ch):
                ch.save()
    for ch in ch_quit[:]:
        with boundary.guard("autoquit", entity=ch):
            ch.do_quit("")
```

- [ ] **Step 7: Guard each player in `aggr_update`**

Indent the body of `for wch in instance.characters.values():` one level under a guard. The body is everything from the first `if (wch.is_npc() ...` through `fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)`:

```python
def aggr_update():
    for wch in instance.characters.values():
        with boundary.guard("aggr_update", entity=wch):
            if (
                wch.is_npc()
                or wch.level >= merc.LEVEL_IMMORTAL
                or wch.in_room is None
                or wch.in_area.empty
            ):
                continue
            # ... every remaining line of the original body, indented one more level,
            # through:
                fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
```

- [ ] **Step 8: Guard each fighter in `fight.violence_update`**

Replace `violence_update` (`src/rom24/fight.py` lines 24-44) with:

```python
def violence_update():
    ch_list = [ch_id for ch_id in instance.characters.keys()]
    for character in ch_list:
        ch = instance.characters.get(character, None)
        if ch:
            with boundary.guard("violence_update", entity=ch):
                if not ch.fighting or not ch.in_room:
                    continue
                victim = ch.fighting
                if ch.is_awake() and ch.in_room == victim.in_room:
                    multi_hit(ch, victim, TYPE_UNDEFINED)
                else:
                    stop_fighting(ch, False)
                if not ch.fighting:
                    continue
                victim = ch.fighting
                #
                # * Fun for the whole family!
                # */
                check_assist(ch, victim)
    ch_list = None
    return
```

- [ ] **Step 9: Check that the indentation edits compiled and nothing else moved**

Run: `uv run python -c "import rom24.update, rom24.fight" && git diff --stat src/rom24/update.py src/rom24/fight.py && git diff -w src/rom24/update.py src/rom24/fight.py`
Expected: the import succeeds. The whitespace-insensitive diff (`-w`) shows only added `with boundary.guard(...)` lines, the import lines, the rewritten `update_handler` block, the moved `ch = ...` lookup in `char_update`, and the autosave/autoquit guards. No other logic lines should differ.

- [ ] **Step 10: Run the tests**

Run: `uv run pytest tests/gameplay/test_error_boundaries.py -v --no-cov -p no:cacheprovider`
Expected: 6 PASS.

Run: `uv run pytest tests src/areas -q --no-cov -p no:cacheprovider`
Expected: all PASS.

- [ ] **Step 11: Commit**

```bash
git add src/rom24/update.py src/rom24/fight.py tests/gameplay/test_error_boundaries.py
git commit -m "Contain tick failures per subsystem and per entity"
```

---

### Task 6: Lifecycle — run marker, signals, shutdown reason

**Files:**
- Create: `src/rom24/lifecycle.py`
- Modify: `src/rom24/comm.py` (`game_loop`: boot and post-loop calls)
- Modify: `src/rom24/pyom.py` (signal handler)
- Modify: `src/packs/core/commands/do_shutdown.py`, `src/packs/core/commands/do_reboot.py`
- Test: `tests/test_lifecycle.py`

**Interfaces:**
- Consumes: `notify.report_lifecycle`, `notify.flush`, `notify.package_version`, `comm.done`, `comm.shutdown_reason`.
- Produces:
  - `lifecycle.MARKER_NAME = "running.marker"`, `lifecycle.SHUTDOWN_FLUSH_SECONDS = 2`
  - `lifecycle.marker_path() -> str`
  - `lifecycle.on_boot(path, *, port, area_count, boot_seconds, now=time.time) -> None`
  - `lifecycle.on_shutdown(path, reason) -> None`
  - `pyom.on_signal(signum, frame) -> None`

- [ ] **Step 1: Write the failing tests**

Create `tests/test_lifecycle.py`:

```python
"""Boot / shutdown notices, the run marker, and shutdown reasons."""
import json
import signal

import pytest

from rom24 import comm, lifecycle, merc


def _boot(path):
    lifecycle.on_boot(str(path), port=1337, area_count=49, boot_seconds=4.24, now=lambda: 0)


def test_clean_boot_writes_marker_and_posts_ready(tmp_path, discord):
    marker = tmp_path / "running.marker"
    _boot(marker)
    data = json.loads(marker.read_text())
    assert data["started"] == "1970-01-01T00:00:00Z"
    assert data["version"] and data["pid"]
    assert discord.drain() == ["🟢 pyrom 9.9.9 (test) ready — port 1337, 49 areas, boot 4.2 s"]


def test_stale_marker_reports_recovery_first(tmp_path, discord):
    marker = tmp_path / "running.marker"
    marker.write_text(json.dumps({"started": "2026-10-06T12:00:00Z"}))
    _boot(marker)
    posts = discord.drain()
    assert posts[0] == (
        "🟠 pyrom 9.9.9 (test) recovered from an unclean exit"
        " — previous run started 2026-10-06T12:00:00Z"
    )
    assert posts[1].startswith("🟢")


def test_corrupt_marker_still_reports_recovery(tmp_path, discord):
    # Review Focus 5: pod killed mid-write leaves a truncated marker.
    marker = tmp_path / "running.marker"
    marker.write_text('{"started": "2026-')
    _boot(marker)
    posts = discord.drain()
    assert posts[0].endswith("previous run started at an unknown time")
    assert json.loads(marker.read_text())["started"] == "1970-01-01T00:00:00Z"


def test_unwritable_marker_does_not_stop_boot(tmp_path, discord):
    marker = tmp_path / "no-such-dir" / "running.marker"
    _boot(marker)
    assert discord.drain()[0].startswith("🟢")


def test_shutdown_removes_marker_and_posts_reason(tmp_path, discord):
    marker = tmp_path / "running.marker"
    marker.write_text("{}")
    lifecycle.on_shutdown(str(marker), "SIGTERM")
    assert not marker.exists()
    assert discord.posts == ["⚪ pyrom 9.9.9 (test) shutting down — SIGTERM"]


def test_shutdown_without_marker_is_fine(tmp_path, discord):
    lifecycle.on_shutdown(str(tmp_path / "running.marker"), "loop exited")
    assert discord.posts[0].endswith("— loop exited")


def test_marker_lives_in_system_dir():
    from rom24 import settings

    assert lifecycle.marker_path().startswith(settings.SYSTEM_DIR)


@pytest.mark.parametrize("signum, name", [(signal.SIGTERM, "SIGTERM"), (signal.SIGINT, "SIGINT")])
def test_signal_handler_stops_the_loop_with_reason(monkeypatch, signum, name):
    from rom24 import pyom

    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    pyom.on_signal(signum, None)
    assert comm.done is True
    assert comm.shutdown_reason == name


@pytest.mark.parametrize("command", ["shutdown", "reboot"])
def test_shutdown_commands_record_who(booted_world, monkeypatch, command):
    from helpers import make_pc, run

    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    monkeypatch.setattr(merc, "descriptor_list", [])
    imm = make_pc(name="Admin", level=60)
    run(imm, command)
    assert comm.done is True
    assert comm.shutdown_reason == "%s by Admin" % command
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `uv run pytest tests/test_lifecycle.py -v --no-cov -p no:cacheprovider`
Expected: ERROR with `ImportError: cannot import name 'lifecycle' from 'rom24'`.

- [ ] **Step 3: Write `src/rom24/lifecycle.py`**

```python
"""Server lifecycle notices: boot, shutdown, and recovery from an unclean exit.

A marker file in SYSTEM_DIR is written at boot and removed at clean shutdown.
If it is still there at the next boot, the previous run crashed or was killed
(OOM, SIGKILL), and we say so.
"""
import json
import logging
import os
import time

from rom24 import notify, settings

logger = logging.getLogger(__name__)

MARKER_NAME = "running.marker"
SHUTDOWN_FLUSH_SECONDS = 2


def marker_path():
    return os.path.join(settings.SYSTEM_DIR, MARKER_NAME)


def on_boot(path, *, port, area_count, boot_seconds, now=time.time):
    previous = _read_marker(path)
    if previous is not None:
        started = previous.get("started") or "at an unknown time"
        notify.report_lifecycle("crash_recovered", "previous run started %s" % started)
    marker = {
        "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now())),
        "pid": os.getpid(),
        "version": notify.package_version(),
    }
    try:
        with open(path, "w") as fp:
            json.dump(marker, fp)
    except OSError as exc:
        logger.warning("Could not write run marker %s: %s", path, exc)
    notify.report_lifecycle(
        "boot", "port %d, %d areas, boot %.1f s" % (port, area_count, boot_seconds)
    )


def on_shutdown(path, reason):
    try:
        os.remove(path)
    except FileNotFoundError:
        pass
    except OSError as exc:
        logger.warning("Could not remove run marker %s: %s", path, exc)
    notify.report_lifecycle("shutdown", reason)
    if not notify.flush(SHUTDOWN_FLUSH_SECONDS):
        logger.warning("Shutdown notices may not have been delivered.")


def _read_marker(path):
    """The previous run's marker data, {} if unreadable, or None if there is none."""
    if not os.path.exists(path):
        return None
    try:
        with open(path) as fp:
            data = json.load(fp)
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}
```

Note: when the marker is corrupt, `previous` is `{}`, so `previous.get("started")` is `None` and the text becomes "previous run started at an unknown time". The test expects exactly that.

- [ ] **Step 4: Wire lifecycle into `comm.game_loop`**

In `src/rom24/comm.py`, add to the imports:

```python
from rom24 import lifecycle
```

In `game_loop`, after the line `logger.info("Pyom is ready to rock on port %d", server.port)`, add:

```python
    lifecycle.on_boot(
        lifecycle.marker_path(),
        port=server.port,
        area_count=len(instance.area_templates),
        boot_seconds=boot_time - startup_time,
    )
```

After the `while not done:` loop (end of `game_loop`), add:

```python
    lifecycle.on_shutdown(lifecycle.marker_path(), shutdown_reason or "game loop exited")
```

- [ ] **Step 5: Add the signal handler to `src/rom24/pyom.py`**

Add `import signal` to the imports and `from rom24 import comm` after the existing `from rom24.comm import ...` line. Then add above `def pyom():`:

```python
def on_signal(signum, frame):
    """Stop the game loop cleanly; game_loop posts the shutdown notice on exit."""
    comm.done = True
    comm.shutdown_reason = signal.Signals(signum).name
```

In `pyom()`, before `game_loop(server)`:

```python
    signal.signal(signal.SIGTERM, on_signal)
    signal.signal(signal.SIGINT, on_signal)
```

- [ ] **Step 6: Record who shut down or rebooted**

In `src/packs/core/commands/do_shutdown.py`, in `do_shutdown`, immediately after `comm.done = True` add:

```python
    comm.shutdown_reason = "shutdown by %s" % ch.name
```

In `src/packs/core/commands/do_reboot.py`, in `do_reboot`, immediately after `comm.done = True` add:

```python
    comm.shutdown_reason = "reboot by %s" % ch.name
```

- [ ] **Step 7: Run the tests to verify they pass**

Run: `uv run pytest tests/test_lifecycle.py -v --no-cov -p no:cacheprovider`
Expected: 11 PASS. If the shutdown/reboot tests fail on a level or position check, print the command output with `print(run(imm, command))` and confirm `make_pc(level=60)` meets the command's registered level. Do not lower the command's level.

- [ ] **Step 8: Run the whole suite**

Run: `uv run pytest tests src/areas -q --no-cov -p no:cacheprovider`
Expected: all PASS.

- [ ] **Step 9: Live check against a local fake webhook**

In terminal 1, start a listener that prints whatever is posted:

```bash
uv run python -c "
import http.server, json
class H(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        body = self.rfile.read(int(self.headers['Content-Length']))
        print(json.loads(body)['content'], flush=True)
        self.send_response(204); self.end_headers()
http.server.HTTPServer(('127.0.0.1', 8765), H).serve_forever()
"
```

In terminal 2, use a throwaway system dir so the real one is untouched:

```bash
PYROM_SYSTEM_DIR=$(mktemp -d) PYROM_ENV=local PYROM_DISCORD_WEBHOOK=http://127.0.0.1:8765/ uv run rom24
```

Wait for "ready to rock", then press Ctrl-C.
Expected in terminal 1: `🟢 pyrom 0.0.1a3 (local) ready — port 1337, … areas, boot … s`, then `⚪ pyrom 0.0.1a3 (local) shutting down — SIGINT`.

Then start it again with the same `PYROM_SYSTEM_DIR`, and stop it with `kill -9 <pid>` instead. Start it a third time.
Expected: `🟠 … recovered from an unclean exit — previous run started …`, then `🟢 … ready …`.

- [ ] **Step 10: Commit**

```bash
git add src/rom24/lifecycle.py src/rom24/comm.py src/rom24/pyom.py \
  src/packs/core/commands/do_shutdown.py src/packs/core/commands/do_reboot.py \
  tests/test_lifecycle.py
git commit -m "Post boot, shutdown, and crash-recovery notices; handle SIGTERM"
```

---

### Task 7: Deployment wiring — webhook Secret and environment label

**Files:**
- Modify: `k8s/base/pyrom-deployment.yaml` (container `env:` list, after `PYROM_LOG_LEVEL`)
- Modify: `k8s/overlays/prod/pyrom-configmap.yaml`, `k8s/overlays/dev/pyrom-configmap.yaml`
- Modify: `DEPLOYMENT.md` (new section)

**Interfaces:**
- Consumes: env var names `PYROM_DISCORD_WEBHOOK`, `PYROM_ENV` from Task 1.
- Produces: nothing in code.

- [ ] **Step 1: Add the env vars to the base deployment**

In `k8s/base/pyrom-deployment.yaml`, after the `PYROM_LOG_LEVEL` entry, add:

```yaml
            - name: PYROM_ENV
              valueFrom:
                configMapKeyRef:
                  name: pyrom-config
                  key: PYROM_ENV
                  optional: true
            # Discord webhook for error + lifecycle notices. The Secret is created
            # out of band per namespace (see DEPLOYMENT.md). optional: the pod
            # still starts without it, and notify is then a no-op.
            - name: PYROM_DISCORD_WEBHOOK
              valueFrom:
                secretKeyRef:
                  name: pyrom-discord
                  key: webhook-url
                  optional: true
```

- [ ] **Step 2: Label each environment**

In `k8s/overlays/prod/pyrom-configmap.yaml`, under `data:`, add:

```yaml
  PYROM_ENV: "prod"
```

In `k8s/overlays/dev/pyrom-configmap.yaml`, under `data:`, add:

```yaml
  PYROM_ENV: "dev"
```

- [ ] **Step 3: Verify the manifests render**

Run: `kubectl kustomize k8s/overlays/prod | grep -A6 'PYROM_ENV\|PYROM_DISCORD_WEBHOOK'` and the same for `k8s/overlays/dev`.
Expected: both env entries appear. The rendered ConfigMap has `PYROM_ENV: prod` (resp. `dev`). If `kubectl` is not installed, use `uvx --from kustomize ...` only if it exists. Otherwise report the step as skipped. Do not guess.

- [ ] **Step 4: Document it in `DEPLOYMENT.md`**

Append:

```markdown
## Discord error and lifecycle notices

The server posts swallowed exceptions and boot / shutdown / crash-recovery
notices to a Discord webhook. It is off unless the webhook is configured.

Create the webhook in Discord (Channel settings → Integrations → Webhooks), then
store its URL as a Secret in each namespace. Never commit the URL.

    kubectl -n pyrom-prod create secret generic pyrom-discord \
      --from-literal=webhook-url='https://discord.com/api/webhooks/...'
    kubectl -n pyrom-dev create secret generic pyrom-discord \
      --from-literal=webhook-url='https://discord.com/api/webhooks/...'
    kubectl -n pyrom-prod rollout restart deployment/pyrom

Each environment can point at its own channel. `PYROM_ENV` (from the overlay
ConfigMap) labels every message `prod` or `dev`.

What gets posted:
- Each new exception the game loop contains (player, command, room or
  subsystem/entity, traceback). Repeats of the same failure within 10 minutes
  are counted and summarized, not reposted.
- `ready` at boot, `shutting down` with the reason (SIGTERM, `shutdown by X`,
  circuit-breaker halt), and `recovered from an unclean exit` when the previous
  run crashed or was killed.

Login input is never posted. Player-typed `@everyone` / `@here` cannot ping.
```

- [ ] **Step 5: Commit**

```bash
git add k8s/base/pyrom-deployment.yaml k8s/overlays/prod/pyrom-configmap.yaml \
  k8s/overlays/dev/pyrom-configmap.yaml DEPLOYMENT.md
git commit -m "Wire Discord webhook Secret and PYROM_ENV into k8s; document setup"
```

---

## Final verification

- [ ] Run `uv run pytest tests src/areas -q -p no:cacheprovider` (with coverage, as CI does). Expected: all PASS. `notify.py`, `boundary.py`, and `lifecycle.py` show high coverage.
- [ ] Run the type check the CI runs: `uv run ty check src`. Expected: no new errors in the touched files.
- [ ] Confirm that `git status` shows no stray changes in the files this plan touched, and that no `running.marker` was written under `src/data/system`.
