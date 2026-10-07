# Live Error Reporting — Design Spec

Date: 2026-10-06
Status: Approved (brainstorm), pending written-spec review

## Context

The port is live on the homelab (`0.0.1-alpha3`) and people play it. The goal
right now is a stable, fun live game. Three facts about the current game loop
work against that goal:

1. **The whole loop shares one try/except** (`comm.py` `game_loop`). An
   exception in one player's command aborts input processing for every other
   player in that pulse, and skips `update_handler` for that iteration.
2. **A lifetime error counter halts the server.** `errors` never resets. After
   50 exceptions over the whole uptime, `done = True` and the server stops. k8s
   restarts the pod, which disconnects everyone.
3. **Failures are silent.** The player gets no response. The only trace is a
   `logger.exception` line in the pod log, which nobody watches.

There is also no per-entity isolation in the tick. One mob with a broken
spec_fun aborts `npc_update` at that mob, every tick, so every mob after it in
iteration order never acts.

## Goals

- One failure affects only the player or entity that caused it.
- The server halts only on a real hot loop, never on accumulated errors.
- Every swallowed exception reaches a Discord channel with enough context to
  write a regression test.
- Boot, shutdown, and crash recovery are visible in the same channel.
- The player whose command failed is told so.

## Non-goals

- Fixing the bugs these boundaries surface. Each one becomes its own
  `tests/gameplay/test_*.py` regression test plus a fix, per the existing
  workflow.
- Saving players on SIGTERM, echoing a restart notice, or changing the k8s
  grace period. Considered and declined for this spec.
- Posting in-game `bug`/`typo` reports, logins, deaths, or other player
  activity to Discord.
- GitHub issue creation, log shipping, or metrics.

## §1 Error boundaries

A single helper holds the try/report/continue logic so the boundaries do not
repeat it:

```python
def guarded(fn, *args, context=None, **kwargs):
    """Run fn. Return True if it finished, False if it raised (after reporting)."""
```

`context` is a dict of report fields (`ch`, `cmd`, `room`, `subsystem`). On an
exception, `guarded` calls `notify.report_exception(exc, **context)`, records
the error with the circuit breaker (unless the boundary contains the failure
to one player or one entity; see **Circuit breaker**), and returns `False`.
Callers that need to react (the command boundary sends the apology) check the
return value.

> **Amended 2026-10-06 after final review.** The helper shipped as the context
> manager `boundary.guard(subsystem, *, ch, cmd, room, entity, trips=True)`
> (`g.failed` replaces the `False` return value). It takes a keyword-only
> `trips` flag. With `trips=False` it still logs, reports, and swallows the
> exception, but it does not record it with the circuit breaker.

**Command boundary (`comm.process_input`).** Each descriptor's
`d.connected()` call runs inside its own boundary. On an exception:

- report it with the character (if any), the raw command line, and the room
  vnum;
- send the apology to that descriptor:
  `Oops — something broke. It's been reported.`;
- continue with the next descriptor.

**Tick boundary (`update.update_handler`).** Each subsystem call runs inside its
own boundary: `db.area_update`, `instance_number_save`, `npc_update`,
`hotfix.poll_files`, `fight.violence_update`, `char_update`, `item_update`,
`aggr_update`. A failure in one does not skip the others in the same pulse.

**Entity boundary.** The per-entity loop bodies inside `npc_update`,
`fight.violence_update`, `char_update`, and `aggr_update` run inside a boundary
per entity. The report carries the entity (name and vnum) and the subsystem.

**Circuit breaker.** The lifetime `errors > 50` check is replaced by a sliding
window: the server halts only when more than 50 errors occur within 10 seconds.
That pattern means a hot loop, where restarting is correct. On trip it sets
`comm.done = True` and `comm.shutdown_reason = "halt: >50 errors in 10 s"`, so
the post-loop `shutdown` event (§3) carries the reason. Thresholds are module
constants.

Only failures that are not contained count toward the breaker. The subsystem
boundaries in `update_handler` and the `game_loop` boundary record to it. The
command boundary, the prompt/output boundary (`comm.process_output`), and the
entity boundaries (`npc_update`, `char_update`, `autosave`, `autoquit`, `aggr_update`,
`violence_update`) do not record to it (`trips=False`). Otherwise one player
pasting 60 copies of a failing command, a stuck login state, or one broken
spec_fun shared by 21 mobs would halt the server for everyone, which breaks
both Goals: "One failure affects only the player or entity that caused it" and
"The server halts only on a real hot loop".

> **Amended 2026-10-06 after final review.** The original text counted every
> boundary toward the breaker. The final review found that contained failures
> could then halt the live server, so contained boundaries no longer count.

## §2 Discord notifier (`src/rom24/notify.py`)

**Configuration.**

- `PYROM_DISCORD_WEBHOOK` — the webhook URL. When unset, every public call is a
  no-op and no thread starts. This covers tests, local dev, and CI.
- `PYROM_ENV` — a label for the environment (`prod`, `dev`, …). Default `local`.
- Version comes from `importlib.metadata.version("rom24")`.
- In k8s, the webhook URL comes from a Secret referenced by the deployment.
  Both the prod and dev overlays set it; each can point at its own channel.
  The Secret itself is created out of band and never committed.

**Public API.**

```python
report_exception(exc, *, ch=None, cmd=None, room=None, subsystem=None)
report_lifecycle(event, detail="")   # event: boot | shutdown | crash_recovered
flush(timeout)                        # drain the queue, waiting at most `timeout` seconds
```

**Delivery.**

- Calls build a payload and put it on a bounded `queue.Queue` (max 100).
- A daemon thread posts each payload with `urllib.request` (stdlib, 5 s
  timeout). No new dependency.
- The game loop never blocks. When the queue is full, the payload is dropped
  and a drop counter goes up. The next successful post includes the drop count.
- Delivery failures log at WARNING and are never re-raised. The notifier never
  reports its own failures to Discord.
- The poster is injectable so tests can swap in a fake.

**Dedup.**

- Fingerprint = exception type + `file:line` of the deepest traceback frame
  inside `rom24` or pack code.
- The first time a fingerprint is seen, it posts in full.
- Repeats within 10 minutes are counted, not posted. The next post for that
  fingerprint says `(×N since last report)`.

**Message format.**

- Exception: title `ExcType: message`. Fields: env, version, player,
  command line, room vnum, subsystem. Traceback in a code block, trimmed to fit
  Discord's 2000-character limit, keeping the tail (the innermost frames).
- Lifecycle: one line, e.g.
  `🟢 pyrom 0.0.1a3 (prod) ready on :1337 — 49 areas, boot 4.2 s`.

**Privacy.** The command line is posted as typed, with one exception: input
received while a descriptor is in a login/creation (nanny) state is never
posted. This keeps passwords out of Discord.

## §3 Lifecycle

**Boot** (`comm.game_loop`, after `db.boot_db()` and before polling starts):

1. If `SYSTEM_DIR/running.marker` exists, the previous run did not exit
   cleanly (crash, OOM kill, SIGKILL). Post `crash_recovered` with the start
   time recorded in the marker.
2. Write a new marker containing start time, version, and pid.
3. Post `boot` with version, env, port, area count, and boot time.

**SIGTERM** (`pyom.py`): install a handler that only sets `comm.done = True` and
`comm.shutdown_reason = "SIGTERM"`. No other work runs in the signal handler.

**After the loop exits** (every exit path: SIGTERM, `shutdown`/`reboot`
commands, circuit-breaker halt):

1. Delete the marker.
2. Post `shutdown` with the reason (`SIGTERM`, `shutdown by <name>`,
   `reboot by <name>`, or the circuit-breaker halt reason).
3. `notify.flush(timeout=2)`, which fits inside the existing 5 s
   `terminationGracePeriodSeconds`.

`do_shutdown` and `do_reboot` keep their current behavior. They only also set
`comm.shutdown_reason`.

## §4 Testing

No real network anywhere. Fake poster, fake clock, `tmp_path` for the marker.

**`tests/test_notify.py`**

- Webhook unset → every call is a no-op; no thread starts.
- Fake poster receives the payload: fields present, traceback trimmed to the
  limit with the tail kept, nanny-state input redacted.
- Same fingerprint inside the window posts once; the next post carries `×N`.
- Full queue drops without blocking and the drop count appears on the next
  post. A poster that raises never propagates.

**`tests/gameplay/test_error_boundaries.py`** (existing harness)

- A temporarily registered command that raises: that player gets the apology;
  a second player's command in the same pulse still runs; `report_exception`
  receives the player, command, and room.
- A monkeypatched `npc_update` that raises does not stop `violence_update` in
  the same pulse.
- A raising spec_fun on one mob does not stop another mob's spec_fun in the
  same `npc_update`.
- Circuit breaker: more than 50 errors in 10 s halts; 50 errors spread over a
  longer window does not.

**Lifecycle**

- A stale marker at boot posts `crash_recovered`.
- A clean exit deletes the marker and posts `shutdown` with the reason.
- The SIGTERM handler sets `done` and `shutdown_reason = "SIGTERM"`.

## Files touched

- `src/rom24/notify.py` — new.
- `src/rom24/comm.py` — `guarded`, circuit breaker, command boundary, boot
  marker, post-loop lifecycle, `shutdown_reason`.
- `src/rom24/update.py` — tick and entity boundaries.
- `src/rom24/fight.py` — entity boundary in `violence_update`.
- `src/rom24/pyom.py` — SIGTERM handler.
- `src/packs/core/commands/do_shutdown.py`, `do_reboot.py` — set
  `shutdown_reason`.
- `k8s/base/pyrom-deployment.yaml` and the prod/dev overlays —
  `PYROM_DISCORD_WEBHOOK` from a Secret, `PYROM_ENV`.
- Tests listed in §4.

## Backlog (separate specs, not this one)

From the 2026-10-06 status review, in agreed priority for the live-game goal:

- **A. Hygiene (bounded).** Point tests at a temp data dir: the smoke test
  currently appends to `bug.txt`/`typo.txt` and creates real player dirs.
  Untrack `bug.txt`, `typo.txt`, `mem.dmp`, `.coverage`. Refresh the README.
- **B. Tick-engine tests.** `update.py` (9%), `special.py` (7%), and `skills.py`
  (7%) are the largest untested runtime paths.
- **D. Parity gaps as players need them.** Note boards, bans, `play`, broken
  `clone`.
- Save-on-SIGTERM, if deploy-time progress loss becomes a real complaint.
- **Evaluate an out-of-the-box event processing paradigm.** Today every layer
  is hand-rolled: a `select()` poll loop (miniboa's `asyncio.py` is not real
  asyncio), pulse countdown counters in `update_handler`, direct function
  calls between systems, a custom prog trigger registry
  (`prog_triggers.fire_*`), and, after this spec, a custom notifier. Evaluate
  replacing these with established tools:
  - **Loop and scheduling:** a real `asyncio` event loop, with ticks as
    scheduled tasks and a maintained telnet stack (e.g. `telnetlib3`).
  - **Game events:** a pub/sub event bus (e.g. `blinker`, `pyee`), so combat,
    death, movement, and speech are published once and consumed by progs,
    logging, and reporting.
  - **Error and event reporting:** an off-the-shelf SDK (e.g. Sentry, which
    has built-in grouping, dedup, rate limits, and alert routing to Discord)
    or OpenTelemetry, in place of `notify.py`.

  Criteria: player-facing behavior unchanged, migration cost, test
  determinism (fake clock, no network), new dependencies, and what it removes.
  This spec does not wait on that evaluation. Its `guarded` boundaries and the
  `notify` API stay valid, and a later move would only swap what sits behind
  them.
