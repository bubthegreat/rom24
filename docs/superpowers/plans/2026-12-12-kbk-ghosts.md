# KBK Ghosts Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** a KBK character that runs out of constitution or years lives on as a ghost, outside what the living fight over, for 1000 hours at most.

**Architecture:** the engine gains a few general questions and events (`rom24.hooks`), each with stock's answer. All rules are in the KBK pack: `hooks/ghosts.py` (the ghost's life), `hooks/limits.py` (ghostly things and limits), `hooks/aging.py`. What must last is in the pack's sections of the player and the object.

**Spec:** docs/superpowers/specs/2026-12-12-kbk-ghosts-design.md

> **Changed since (2026-12-13):** this plan is a record of the first build. The deeds "attack" and "wear" are no longer part of `refusal`. Whether one may attack is now the decisions `is_safe` and `is_safe_spell`; whether one may wear a thing is `may_wear`. `src/rom24/hooks.py` is the source of truth.

## Global Constraints

- With only `core` on: stock's output, and the same random draws. All 61 sweeps pass.
- Nothing in `src/rom24` names KBK. Strict typing (`ty`, ruff ANN). No module state but what can be worked out again from the world or the disk.
- `uv` only; pytest with `--no-cov -p no:cacheprovider`; no push; the owner's player files are never touched.

## Review Focus

1. A thing or coin that gets from a ghost to the living by a way no test names (shop, pet, mob, corpse, container, quit and return, death).
2. A real thing of the living that a ghost turns ghostly or destroys.
3. A limit counted wrong over a restart, a login, a quit, a deleted character, a shop.
4. A ghost and a living player in one fight, group or room spell.
5. The light at 1000 hours while the ghost fights, sleeps, or has lost its link.

---

### Task 1: the engine asks

**Files:** `src/rom24/hooks.py`, `interp.py`, `api.py`, the places below; test `tests/test_hook_questions.py`.

**Interfaces — Produces** (in `rom24.hooks`; in the first three any number of files may answer):
```python
def refusal(ch: Living, deed: Deed, target: Living | Items | Room | None) -> str   # why not, or "": the first reason wins
def marks(ch: Living) -> str                  # "(Ghost) ", shown in `look` and `who`: all answers, one after the other
def death_stopped(victim: Living, killer: Living) -> bool
def may_reset(template: Items) -> bool        # an 'O' or 'P' reset is about to make one
def age_of(ch: Pc) -> int
def name_refused(name: str) -> bool           # of a new character
def carried(ch: Living, obj: Items) -> None   # event: from obj_to_char
def corpse_made(dead: Living, corpse: Items) -> None   # event
def refused(ch, deed, target) -> bool         # asks, and tells ch the reason
type Deed = Literal["attack", "cast", "rescue", "follow", "group", "give", "give coins", "drop coins",
                    "take", "wear", "sacrifice", "sell", "buy", "enter"]
api.command(..., before="gossip")             # a prefix finds it before that command
handler_ch.answers_for(ch) -> Living          # a charmed mob's master, when it is in the room; else itself
handler_pc.retire_pfile(name, dead: bool)     # deletes it, or moves it to PLAYER_DIR/dead/<Name>
```
Asked in: `fight.is_safe`, `is_safe_spell` (attack); the spell shim, calm, faerie fog, summon (cast); `do_rescue`, `do_follow`, `do_group`, `do_give`, `do_drop`, `handler_item.get_item`, `wear_obj`, `do_sacrifice`, `do_sell`, `do_buy`; `can_see_room` (enter); `o_reset`, `p_reset`; `fight.is_saved`; `Pc.get_age`; `con_get_name`.
- [ ] Failing tests: each question at each place, with a handler that says no; with none, the stock text. Build; suite; commit.

### Task 2: a ghost's life

**Files:** `src/packs/kbk/sections/sections.py` (`ghost`, `ghost_since`, `ghost_warned`), `hooks/ghosts.py`, `hooks/experience.py` (con death moves out); tests `tests/in_game/test_ghosts.py`.
- Constitution under 3 → ghost; the body's corpse may be looted by all; every "cannot" of the spec, both ways; a ghost's death; `(Ghost)`; `ghost <name> yes|no`.
- [ ] Tests, build, commit.

### Task 3: ghostly things and limits

**Files:** `sections.py` (object: `ghostly`, `held`), `hooks/limits.py`; tests `tests/in_game/test_limits.py`.
- `held`: a living player has had it, so a ghost leaves it alone on the floor. In a mob's corpse a ghost takes only what is ghostly.
- A limit counts real copies in the world (not a shop's stock) and in the files of players who are away.
- [ ] Tests, build, commit.

### Task 4: years, and the light

**Files:** `sections.py` (`age_mod`), `hooks/aging.py`, `hooks/ghosts.py`; tests `test_ghosts.py`.
- KBK `update.c` 1905-2030, `act_comm.c` 2512-2541. Death by age on the tick.
- `go to the light` tells; `go to the light now` ends. 1000 hours, warned at 100, 10 and 1. The log of the dead as KBK's `perm_death_log`.
- [ ] Tests, build, commit.

### Task 5: gates

- [ ] README, helps; suite on 3.14 and 3.12; `ty`, ruff; one opus review, one fix pass; 61 sweeps; fast-forward local master; memory.
