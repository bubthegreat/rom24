"""The differential runner (parity wave 4, Task 8).

It plays one scenario on the patched stock ROM 2.4b6 C server and on the
Python port at the same time, in lockstep, with the same RNG seed and
the same virtual clock, then diffs their transcripts::

    uv run python -m tools.difftest run <scenario> [--seed N] [--report PATH]

Exit code 0: every diff is allowlisted. 1: a diff is not. 2: the harness
failed (a server crashed, hung or never prompted); the report names the
step and the server. A diff is a text hunk, an RNG count that differs, or
a timing hunk (a prompt at a different pass). After the scenario, a final
drain step catches output that a lagged command sent late. Without
--report, the report goes to a new file in the temp dir.

Modules: ``servers`` (start, step and stop both servers), ``client`` (a
raw telnet player), ``scenario`` (loading, and the ``s`` session API),
``normalize``, ``report``, ``allowlist`` and ``scenarios/``.
"""
