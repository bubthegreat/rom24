# Cleanup Wave Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Store passwords safely, delete unused code, and find out whether telnetlib3 can replace our telnet protocol code.

**Architecture:** One new module (`passwords.py`) replaces the inline hash sites. Everything else is deletion, plus moving startup code loading from `hotfix.py` into `packs.py`. The trial is never merged.

**Tech Stack:** Python 3.12+, stdlib `hashlib.scrypt`, pytest, ty, ruff, uv.

**Spec:** `docs/superpowers/specs/2026-12-11-cleanup-wave-design.md`

**Execution:** native (superpowers:executing-plans), in the worktree `.claude/worktrees/cleanup-step0`, with one fresh reviewer at the end.

## Global Constraints

- scrypt settings: n=2^14, r=8, p=1, 16-byte salt, 32-byte key.
- Stock-visible output does not change.
- `uv run ty check src tools --error-on-warning` and `uv run ruff check src tools --select ANN` stay clean.
- Always pass `--no-cov` to pytest. Never stash.
- uv only. No push, no deploy.

## Review Focus

1. A damaged or unknown stored hash: the login says "Wrong password.", and does not raise. (Task 1)
2. A player already in the game with an old hash reconnects: the live character gets the new hash. (Task 1)
3. An old password made when spaces were stripped: it still logs in, and is upgraded. (Task 1)
4. A password changed in another session while the authenticator code is pending: the change is kept. (Task 1)
5. A pack file that fails to import at boot: it is still skipped and reported after the loading moves. (Task 5)

---

### Task 1: passwords module and upgrade at login

**Files:**
- Create: `src/rom24/passwords.py`, `tests/test_passwords.py`, `tests/gameplay/test_password_upgrade.py`
- Modify: `src/rom24/nanny.py`, `src/rom24/comm.py` (check_reconnect), `src/rom24/settings.py`, `src/packs/core/commands/do_password.py`, `src/packs/core/commands/do_authenticator.py`, `DEPLOYMENT.md`, and each test that names `ENCRYPT_PASSWORD` or a SHA-512 password

**Interfaces:**
- Produces: `passwords.hash_password(text: str) -> str`, which gives `scrypt$16384$8$1$<salt b64>$<key b64>`
- Produces: `passwords.verify(text: str, stored: str | None) -> bool`
- Produces: `passwords.needs_upgrade(stored: str | None) -> bool`: true for a SHA-512 hash and for a scrypt hash with other settings

- [ ] **Step 1:** Write `tests/test_passwords.py`: a round trip; two hashes of one text differ; a wrong text fails; a SHA-512 hash verifies and needs an upgrade; a new hash does not; a hash with n=2^13 verifies and needs an upgrade; `None`, `""`, `"plain"`, `"scrypt$x"`, `"scrypt$16384$8$1$!!$!!"` and `"scrypt$3$8$1$AAAA$AAAA"` all give `False` and do not raise.
- [ ] **Step 2:** Run it. Expected: import error.
- [ ] **Step 3:** Write the module. Compare with `hmac.compare_digest`.
- [ ] **Step 4:** Run it. Expected: pass.
- [ ] **Step 5:** Write `tests/gameplay/test_password_upgrade.py`, through the real nanny states: an old hash logs in and the loaded character holds a scrypt hash that verifies; the same after `Pc.save` and a second login; an in-game link-dead character with an old hash is upgraded at reconnect; a password stored without its end spaces logs in when typed with them; a live character whose password changed during the authenticator step keeps the new one; a damaged stored hash says "Wrong password.".
- [ ] **Step 6:** Run it. Expected: the upgrade tests fail.
- [ ] **Step 7:** Use the module at every site. `con_get_old_password` puts the new hash on `ch_dummy.pwd`. `_password_accepted` (after `Pc.load`) and `comm.check_reconnect` (the `fConn` branch) copy it to the character only when `needs_upgrade(ch.pwd)`.
- [ ] **Step 8:** Remove `ENCRYPT_PASSWORD`. Change its tests to store `passwords.hash_password(...)`.
- [ ] **Step 9:** Add the rollback note to `DEPLOYMENT.md`.
- [ ] **Step 10:** Run the full suite, ty and ruff. Expected: all clean. Commit.

### Task 2: authenticator stops printing its secret

**Files:**
- Modify: `src/packs/core/commands/do_authenticator.py`
- Test: `tests/gameplay/test_password_upgrade.py`

- [ ] **Step 1:** Test: with an active authenticator, `authenticator` with no arguments prints the status and the usage, and neither the secret nor `DEBUG`. Run. Expected: fail.
- [ ] **Step 2:** Delete the `if ch.auth:` debug block. Run. Expected: pass. Commit.

### Task 3: unused color input maps

**Files:**
- Modify: `src/rom24/miniboa/colors.py`, `src/rom24/miniboa/terminal.py`

- [ ] **Step 1:** Record `color_convert` output for every `pyom` code and every output type.
- [ ] **Step 2:** Delete `COLOR_MAP["rom"]`, `["smaug"]`, `["i3"]` and `["imc2"]`, the `i3` branch of `color_convert`, the non-`pyom` branches of `escape`, the commented-out loop, `remap_ttype` and `_TTYPE_MAP`.
- [ ] **Step 3:** Compare with the record. Expected: identical. Run the suite. Commit.

### Task 4: dead code

**Files:**
- Modify: `src/rom24/` `game_utils.py`, `bit.py`, `object_creator.py`, `handler_item.py`, `handler_npc.py`, `state_checks.py`, `save.py`, `merc.py`, `comm.py`; `pyproject.toml`, `uv.lock`, the wave-8 backlog
- Delete: `src/rom24/sys_utils.py`, `tests/test_sys_utils.py`

- [ ] **Step 1:** Delete each name in the backlog's two dead-code entries, plus `mass_replace`, `clear_bit`, `value_lookup`, `CAN_WEAR`, `ResourceSnapshot` and `flatten`. Before each one, grep src, tools, tests and packs for callers, and check stock for a missing use. Keep a name that a test or live code uses.
- [ ] **Step 2:** Drop `psutil`. Remove the two backlog entries.
- [ ] **Step 3:** Run the suite (with the import-all test), ty and ruff. Expected: all clean. Commit.

### Task 5: hotfix

**Files:**
- Delete: `src/rom24/hotfix.py`, `src/packs/core/commands/do_reload.py`
- Modify: `src/rom24/packs.py`, `src/rom24/pyom.py`, `src/rom24/update.py`, `conftest.py`, and each tool and test that names `hotfix`

**Interfaces:**
- Produces: `packs.load_code() -> None`: imports the engine modules in the order `init_monitoring` used, then calls `load_pack_code()`

- [ ] **Step 1:** Record `list(interp.cmd_table)` after boot. Move the loading, rename the callers, delete the poll and its tests' patches.
- [ ] **Step 2:** Compare the command table. Expected: the same order, without `reload`.
- [ ] **Step 3:** Run the suite, ty and ruff. Expected: all clean. Commit.

### Task 6: final check

- [ ] **Step 1:** Run all 61 sweeps. Expected: exit 0 for each.
- [ ] **Step 2:** One fresh reviewer reads the whole branch. Fix what it finds.
- [ ] **Step 3:** Fast-forward local master.

### Task 7: telnetlib3 trial

- [ ] **Step 1:** In a detached scratch worktree, put telnetlib3's `TelnetWriter.feed_byte` behind `TelnetClient.receive`. Measure the four pass criteria in the spec.
- [ ] **Step 2:** Write the result to `docs/superpowers/specs/2026-12-11-telnetlib3-trial.md`, with numbers. Remove the scratch worktree.
