# Cleanup Wave (Extension Platform Step 0) — Design

Date: 2026-12-11
Status: Approved by the owner in conversation, 2026-12-11.
Parent: `2026-11-28-extension-platform-design.md`, "Order of work", step 0.

## Intent

The extension platform should start from the least code. This wave removes
code nothing uses, fixes how passwords are stored, and tests whether a
maintained library can replace the telnet protocol code.

## Goals

1. **Passwords.** One module, `src/rom24/passwords.py`, hashes and checks.
   Login, `password` and `authenticator` all use it.
   - Salted scrypt from `hashlib`: n=2^14, r=8, p=1. Each hash stores its
     own settings, so they can be raised later.
   - An old SHA-512 hash still works. It is replaced by a scrypt hash at the
     next good login and written by the character's next save.
2. **`authenticator` leak.** With no arguments it prints a `DEBUG` line with
   the 2FA secret and live codes. The line goes.
3. **Color maps.** The `rom`, `smaug`, `i3` and `imc2` input maps go. Nothing
   passes those input types. Output is unchanged.
4. **Dead code.** The wave-8 backlog's dead-code entries go, each checked
   against stock first.
5. **`hotfix`.** The module goes. Its startup loading moves to
   `packs.load_code()`. The immortal `reload` command goes until the platform's
   reload step replaces it.
6. **`telnetlib3` trial.** A throwaway test, never merged. It answers one
   question: can telnetlib3's parser replace our telnet protocol code?

## Non-goals

- The rest of the wave-8 backlog.
- Any change to the game loop, the sockets or stock-visible output.
- Adopting `telnetlib3`. The owner decides that after the trial.

## Approaches considered

- **scrypt on the game loop (chosen).** One check takes 31 ms on the dev
  machine, against a 250 ms pulse.
- **Stronger scrypt (n=2^14, p=5).** 157 ms, most of a pulse, for each check.
  Rejected: every player would feel each login.
- **scrypt in a thread.** Adds async state to login and to the lockstep test
  harness. Rejected.
- **A full async server on `telnetlib3`.** Touches the game loop and the test
  harness. Rejected. Only its parser is on trial.

## Claude's calls

- `settings.ENCRYPT_PASSWORD` goes. It is `True`, and `False` stores plain
  text. One way to store a password is enough.
- `mana_cost` and `IS_HERO` stay: they are stock names with stock behavior.
- The unused telnet echo methods stay until the trial is decided.
- `sys_utils.py` goes once the `DEBUG` line and `ResourceSnapshot` do, and the
  `psutil` dependency goes with it.

## Trial pass criteria

Adoption is recommended only if all four hold:

1. Login, password echo-off, terminal type and window size work.
2. The existing hostile-input limits still hold (subnegotiation cap, one
   warning per connection, replies queued once per read).
3. Every differential sweep run in the trial matches.
4. The result is less code than today.

## Rollback

An older build cannot read a scrypt hash. Roll back only with the players
snapshot, as `DEPLOYMENT.md` already requires.

## Done when

All 61 sweeps pass, the full test suite is green, and `ty` and `ruff ANN` are
clean. One commit per item, on a local branch, then fast-forwarded into local
master. No push.
