# Stock table audit (2026-10-08)

Parity wave 2, Task 19 and its fix round 1. This audit compares stock ROM 2.4b6's tables with the port, entry by entry and field by field:

- `const.c` skill_table (135 entries);
- `const.c` group_table (27 entries);
- `interp.c` cmd_table (234 unique rows);
- `special.c` spec_table (22 entries).

**Result:** every stock skill, spell, group, command and spec_fun has an implementation in the port. Every divergence the audit found is fixed except one name-only difference (`flag`). The 21 port-only commands wait for an owner decision (wave-3 backlog).

## How the tables below were made

`tools/stock_audit/audit_tables.py` generated every table below; no row was written by hand. Run it from the repo root:

```
uv run python tools/stock_audit/audit_tables.py --md
```

The script:

1. Parses the stock C initializers with a small C parser. It joins adjacent string literals, as the C compiler does, and reads `SLOT(n)`, `&gsn_x` and constant expressions.
2. Evaluates constants (`L4`, `POS_DEAD`, `TAR_IGNORE`, `LOG_NEVER`, ...) from the stock `#define`s in `merc.h`, `interp.h` and `interp.c`, not from the port.
3. Loads the port the way the game boots: `hotfix.init_monitoring()` imports the pack code (every `api.register` and `@api.spell`), then `read_tables()` loads the JSON tables.
4. Prints one row for each field that differs. It also runs two checks that look past single fields:
   - **Order:** for every prefix of every stock skill name, stock's first match (`skill_lookup`) against the port's `handler_magic.skill_lookup`.
   - **What a group teaches:** the port's real `Pc.group_add`, against stock `gn_add` -> `group_add` -> `skill_lookup` / `group_lookup` worked out over the stock tables.

The comparison rules are in the script's docstring. For example: a stock NULL string equals `""`; stock `spell_null` is the port's `None`; and stock's NULL spell_fun is `const.SPELL_FUN_NULL`.

`tools/stock_audit/gen_test_data.py` prints the same stock data as Python literals. They are the data block of `tests/gameplay/test_stock_tables.py`, which pins every row, so the tests run without the git-ignored stock source.

**Before** means the tree before Task 19 (`283f86f`, extracted with `git archive` and run with `PYTHONPATH` pointing at it). **After** means the tree after fix round 1.

## const.c skill_table

### Before

| entry | kind | field | stock | port |
|---|---|---|---|---|
| reserved | DIFF | spell_fun | 'NULL' | None |
| cancellation | DIFF | noun_damage | '!cancellation!' | '' |
| cancellation | DIFF | msg_off | '' | '!cancellation!' |
| harm | DIFF | msg_off | '!Harm!,\t\t' | '!Harm!' |
| ventriloquate | MISSING | (whole entry) | - | - |

Skill order (prefix lookups), before:

| entry | kind | field | stock | port |
|---|---|---|---|---|
| 'fi' | ORDER | skill_lookup | fireball | fire breath |
| 'fir' | ORDER | skill_lookup | fireball | fire breath |
| 'fire' | ORDER | skill_lookup | fireball | fire breath |
| 'g' | ORDER | skill_lookup | gate | gas breath |
| 'ga' | ORDER | skill_lookup | gate | gas breath |
| 'r' | ORDER | skill_lookup | reserved | ray of truth |
| 're' | ORDER | skill_lookup | reserved | recharge |
| 'v' | ORDER | skill_lookup | ventriloquate | None |
| 've' | ORDER | skill_lookup | ventriloquate | None |
| 'ven' | ORDER | skill_lookup | ventriloquate | None |
| 'vent' | ORDER | skill_lookup | ventriloquate | None |
| 'ventr' | ORDER | skill_lookup | ventriloquate | None |
| 'ventri' | ORDER | skill_lookup | ventriloquate | None |
| 'ventril' | ORDER | skill_lookup | ventriloquate | None |
| 'ventrilo' | ORDER | skill_lookup | ventriloquate | None |
| 'ventriloq' | ORDER | skill_lookup | ventriloquate | None |
| 'ventriloqu' | ORDER | skill_lookup | ventriloquate | None |
| 'ventriloqua' | ORDER | skill_lookup | ventriloquate | None |
| 'ventriloquat' | ORDER | skill_lookup | ventriloquate | None |
| 'ventriloquate' | ORDER | skill_lookup | ventriloquate | None |

### After

No divergences, in the fields or in the order. The port has no skills that stock lacks.

### Decisions

| divergence | decision |
|---|---|
| ventriloquate missing | **Fixed.** It was implemented but never registered. `@api.spell` now registers it with the stock values (`const.c:1626`). It also uppercases only the first character and uses `is_exact_name`, as `magic.c:4382` does. |
| cancellation noun / msg_off | **Fixed.** Stock writes `""  "!cancellation!",  ""` with no comma after the first `""`, so C joins the first two strings (`const.c:1058`). No game path shows either value. |
| harm msg_off | **Fixed.** The stock string is `"!Harm!,\t\t"`: the comma and two tabs sit inside it (`const.c:1391`). No game path shows it. |
| skill order | **Fixed.** Stock `skill_lookup` and `find_spell` take the first prefix match in `const.c` order. The port loaded spells first and table skills after them, so `cast fire` cast fire breath for a mage who knew both. `const.SKILL_ORDER` and `sort_skill_table()` now restore stock order after every table load. |
| reserved spell_fun | **Fixed in round 1.** Stock's NULL spell_fun is neither a spell nor `spell_null`. The port now stores it as `const.SPELL_FUN_NULL`: falsy, not `None`, written to JSON as `"NULL"`. `gain list` and the creation list no longer show "reserved 99". `gain reserved` says "You must learn the full group.", creation says "That skill is not available.", and `cast reserved` is refused, even by a switched mob. |

## const.c group_table

### Before

| entry | kind | field | stock | port |
|---|---|---|---|---|
| mage default | LEARNS | Pc.group_add | +['invisibility', 'ventriloquate'] | +[] |
| mage default | LEARNS | skills.group_add | +['invisibility', 'ventriloquate'] | +[] |
| illusion | LEARNS | Pc.group_add | +['invisibility', 'ventriloquate'] | +[] |
| illusion | LEARNS | skills.group_add | +['invisibility', 'ventriloquate'] | +[] |

Ratings, members and order matched stock for all 27 groups.

### After

No divergences.

### Decisions

| divergence | decision |
|---|---|
| illusion (and mage default) teaches no invisibility or ventriloquate | **Fixed.** Stock lists `"invis"` and resolves it with the prefix lookup `skill_lookup` (`skills.c:1017`), which gives "invisibility". `group_add` and `group_remove` now use `handler_magic.skill_lookup` and `skills.group_lookup`. Ventriloquate came back with its registration. |

Fix round 1 also fixed these group behaviors. They are not table fields, so the tests in `tests/gameplay/test_skill_groups.py` check them:

- `group_remove` returns once it finds a skill name, as `skills.c:1048` does. "heal" no longer removes the "healing" group.
- `group_add` charges points only on the first add (`skills.c:1021`, `1036`).
- A pfile load calls `gn_add` for every saved group, as `save.c:938-952` does. A skill added to a group later now reaches existing characters.
- `do_gain` (`skills.c:175`, `207`), `do_groups` (`skills.c:885`) and the creation picker (`skills.c:691`, `725`, `771`, `787`) look names up by prefix. Only the exact word `drop` drops, and a dropped group's skills stay removed, as in stock.
- The creation picker keys `learned` by skill name. Before, it used the table entry as the key, which crashed.
- Each group function has one implementation, on `Pc`. The unused copies in `skills.py` are gone.

## interp.c cmd_table

### Before

| entry | kind | field | stock | port |
|---|---|---|---|---|
| credits | DIFF | default_arg | do_credits -> do_help('diku') | do_help('credits') |
| flag | FUN | do_fun | do_flag | do_flags |

Position, level, log and show matched stock for all 234 commands, and `interp.COMMAND_ORDER` matched stock order.

### After

| entry | kind | field | stock | port |
|---|---|---|---|---|
| flag | FUN | do_fun | do_flag | do_flags |

### Decisions

| divergence | decision |
|---|---|
| credits default_arg | **Fixed.** Stock `do_credits` is `do_help(ch, "diku")` (`act_info.c:2249`). The command now shows the DIKU help, which lists the original implementors. |
| flag -> do_flags | **No change, equivalent.** `do_flags.py` is the port of `flags.c: do_flag`; only the Python name differs. |

Port-only commands, which have no stock row, are not audited: apickle, authenticator, debug, freset, mfind, mload, mset, mstat, ofind, oload, omni, oset, ostat, reload, rstat, scan, slookup, sset, tabledump, tableload, term. They wait for an owner decision in `docs/superpowers/plans/2026-10-07-parity-wave-3-backlog.md`.

## special.c spec_table

### Before

No divergences.

### After

No divergences. All 22 stock names map to the function of the same name, in stock order. The port has no extra spec_funs.
