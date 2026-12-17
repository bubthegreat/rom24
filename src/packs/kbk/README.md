# The KBK pack

KBK (Tartarus 1.0, a ROM 2.4 descendant) on this engine, one piece at a time.
All of KBK is here: its areas, races, classes, skills, commands, spells,
specials and progs (PORT_STATUS.md counts them). It is the reference for
building a game as a pack.

```
mkdir -p ~/kbk-data/players ~/kbk-data/system ~/kbk-data/world
export PYROM_PLAYER_DIR=~/kbk-data/players PYROM_SYSTEM_DIR=~/kbk-data/system PYROM_WORLD_DIR=~/kbk-data/world
PYROM_PACKS=kbk uv run rom24
PYROM_PACKS=kbk uv run pytest src/packs/kbk/tests/in_game
```

It depends on `core` and takes the place of stock's areas, races, classes,
skills, groups and wiznet options (`pack.json`). With
the pack off, nothing of it is in the game. A character of a race or class of
this pack then plays as a human and a mage. Its file keeps the race, the class,
the skills, the groups, the pack's own data and the objects. They are back when
the pack is. An object comes back carried, not worn.

## Playing it

Start the KBK game on your own machine, then connect with any telnet client:

```
mkdir -p ~/kbk-data/players ~/kbk-data/system ~/kbk-data/world
export PYROM_PLAYER_DIR=~/kbk-data/players PYROM_SYSTEM_DIR=~/kbk-data/system PYROM_WORLD_DIR=~/kbk-data/world
PYROM_PACKS=kbk uv run rom24      # listens on port 1337 (PYROM_PORT changes it)
telnet localhost 1337
```

The three folders hold the game's players, its notes and bans, and its
world's saved state. The repo's own `src/data/players` holds a few test
characters, and the first character made in an empty player folder becomes
the implementor.

`tools/play_check.py` proves the game is playable by playing it. It starts a
real server with its own temporary folders, connects over telnet, and plays:
KBK's creation, the guild, a shop, a KBK skill and spell, a kill, a death and
the short ghost, a second player who talks, groups and follows, save, quit and
a second login, then a few idle ticks. It fails on a traceback or an error in
the server's log, on "Huh?", and on a prompt that does not come back.

```
uv run --no-sync python tools/play_check.py kbk                  # KBK only
uv run --no-sync python tools/play_check.py                      # stock, KBK and a new pack
uv run --no-sync python tools/play_check.py kbk --keep --verbose # keep the transcripts; show the play
```

## What is here

| Part | From KBK |
| --- | --- |
| `areas/` | All 97 of KBK's areas: the 87 of its area.lst, and the ten `.are` files it leaves out (air, astral, catacomb, drow, marsh, moria, newcity, nirvana, pyramid, sewer), with its helps and socials. `social2.are` is not converted: it is a copy of `social.are`. Newcity is one room with no name and no exits, so only an immortal's `goto` reaches it. Made by the converter: do not edit by hand while KBK's `.are` file is the source. `proving/` is the pack's own, not KBK's. |
| `tools/area_fixes.json` | What the pack takes beyond KBK's files: the ten areas it adds, the exits that join them to the world, and the exits it mends, each with the evidence. Where KBK's side of a joint is free it is stock's: air up from Temple Square (3005, flying), astral up from air (1036), the sewers under the Dump (3030) and the guilds' wells, the trail around Midgaard (3052, 3053), the pyramid east of the nomads' tent (5057), the catacombs under the dwarves (6524, 6527). The pack chose three: marsh south of Sywilm's muddy path (26128), Nirvana up from the Astral Plane (7747), and Moria's hills, which lead on to the dwarven kingdom, up from the plains (3500). The converter applies it. |
| `lib/` | The pack's shared code: each rule of KBK's C that more than one file needs, once. "Where a rule is" below names the files. |
| `flags/`, `sections/` | The flags only KBK has, and what KBK keeps on a thing that stock does not (`thing.packs["kbk"]`): every field of KBK's `char_data` and `pc_data` that stock lacks, and of its `affect_data` (aftype, name, owner, message). A flag or a field that KBK's own code never reads is only kept and shown: the flags attack_evil, attack_good (a mob's) and current (an exit's), and the fields style, styles and forms. |
| `commands/notes.py`, `lib/notes_helpers.py`, `hooks/notes.py` | KBK's note, idea, news and changes (note.c parse_note), with its rules of who reads what, `unread`'s count, and its 30-day prune at boot. Notes stay on the engine's boards; KBK's sqlite quirks that lose or change a note (a quote doubled; a note with a double quote, or a second one of the same key, lost while the player is told "Note sent.") are not copied: every note is kept as typed. |
| `commands/stock_rows.py` | Core's commands that KBK has as stock does, under KBK's rows of interp.c where those differ (clone, disconnect, gecho, newlock, switch, vnum, wizlock, reply), and KBK's short names (l, lo, i, in). It also drops stock's commands that KBK has not (gossip, music, quote, grats, shout, clan, play, noloot, tap). Each command, spell and special that PORT_STATUS.md calls "stock" was checked against KBK's C: it does what KBK's does, but for KBK's colour codes, which the port leaves out. |
| `race_table.json`, `guild_table.json`, `skill_table.json`, `skill_order.json`, `group_table.json`, `kbk_skills.json` | All of KBK's races (50 with "null"; 23 a player may have), classes (13, with titles and poses), skills (637) and groups (35). Made by `tools/convert_tables.py` from KBK's C: do not edit by hand. A stock spell that KBK has keeps core's code; its levels for each class are in the class's row (`skills`). A spell of KBK with no code here loads with the function "NULL": it is not cast, and the load report names it (`hooks/skills_named.py`). |
| `races/races.py` | What a KBK race and class hold that stock's do not (alignment, xpadd, the classes a race may take, ctype); the stat limits; the lich. In creation a race offers only its classes, and the alignment follows KBK (comm.c). |
| `hooks/combat.py` | All damage is KBK's `damage_newer`, every round KBK's `multi_hit` or `mob_hit` (the engine's decisions `deal_damage` and `round_of_blows`); KBK's affect locations 27-31 (of a spell, or of a worn thing: the converter keeps them among an object's affects); regeneration at each round. |
| `hooks/info.py` | KBK's `score` and `affects`. |
| `hooks/creation.py`, `lib/creation_helpers.py` | KBK's creation and login (comm.c nanny): its rules for a name (3 to 12 letters, made small after the first, the "Double newbie alert") and a password (4 letters), then the race, sex, class, stats (the race's most), alignment, ethos, cabal and hometown; no customization and no weapon to pick. A new character is a newbie and starts as in stock: level 1 in the mud school, with its gear (KBK: level 51, with 2000 hit points and 5000 gold). Each login gives the class's basics and the race's skills, takes cabal items (and limited ones under level 10), cloaks one who was cloaked, and the cabal's guardian greets one of its own. KBK's log of logins (`traffic.sqlite3` in the system folder, which `ltrack` searches) has each new character, login and quit; a player's last five sites are its `sitetrack`. On the engine's decisions `legal_name`, `password_too_short`, `creation_begins`, `welcome` and `first_login`, and the events `wrong_password`, `logged_in` and `logged_out`. The log and the immortals hear KBK's words at a login and a reconnect, with its multi-character check (`tell_login`, `tell_reconnect`); a reconnect turns the telnet go-ahead on again. A lost link saves the player and tells only the immortals of its trust when it last fought another player; its room hears nothing (`tell_link_lost`); one's unread notes and its cloak come before its room (`unread_before_room`, `entering`); a dead one's name is denied access (`name_denied`, `hooks/ghosts.py`). |
| `hooks/looks.py` | How KBK shows a thing, a character and a room (act_info.c): its marks, lines, words of health and of two worn places, and what a cloak, a disguise or a globe of darkness hides. With these answers `look`, `read`, `inventory` and `equipment` are stock's commands, and every stock list has KBK's marks. `name_seen` is KBK's PERS: "a cloaked figure", "An Immortal". |
| `hooks/speech.py` | KBK's talk (act_comm.c): what stops one's mouth (`lib/extra_helpers.py` `mouth_stopped`), garble, the deafened, who cannot hear, and who is told the name behind a cloak. With these answers `say`, `reply`, `yell`, `emote`, `pmote` and `gtell` are stock's commands. `auction`, `question` and `answer` are rows of `api.channel`, heard in the area only (`commands/cmds_info_comm.py`). |
| `commands/` | KBK's commands: `cmds_info_*` (glance, who, tell, the channels, settings, bank, healer...) and `cmds_world_*` (objects, movement, skills lists...). |
| `hooks/spells.py` | What KBK changes of 29 stock spells that run on stock's code: their affects, damage and refusals; and KBK's good and evil (any alignment past 0). Their mana, lag and words are rows of `skill_table.json` (`"__override__"`), written by the converter. |
| `spells/` | The spells that only KBK has, and those that do something else than stock's. |
| `commands/skills_fight_*.py`, `hooks/skills_fight_death.py` | KBK's fight skills of fight.c and morefight.c (bash, trip, murder, kick, berserk, rescue, disarm, flee, backstab, lunge, cleave, blitz, swordplay, ...), and KBK's death (raw_kill_new) on the engine's: what may stop it, the followers that go with the dead, the return at recall, quest credits. Their small shared parts are `lib/skills_fight_helpers.py`. |
| `hooks/sys_fight.py`, `lib/sys_fight.py` | KBK's rules of a fight and a death (fight.c): who may attack whom (is_safe, is_safe_spell), who joins (check_assist), set_fighting, check_killer, group_gain (8 levels from the leader, a mob's quest credits), KBK's corpse (which keeps whom it was, and leaves a brand on the dead) and death cry, the arena's death, what is strapped on the dead (do_strap), the winner of a duel sent home, the short ghost of 8 ticks after a death (`Player.ghost_timer`), the log of player kills (`pktrack`), the unholy bless and the lich's elixir. |
| `hooks/experience.py` | What a kill gives. A death takes no experience. What a level costs and gives is stock's (see "Leveling and balance"). |
| `hooks/armor.py` | Armor cuts damage, 1% for each 75 points and toward 100% past 75%; as in KBK's C, only the armor against magic counts. A blow does not miss by a roll; a ring counts once. |
| `hooks/weight.py` | What one may carry and the heaviest weapon one may wield, by KBK's tables; a weapon grown too heavy goes back among what one carries. |
| `hooks/liveplay_weight.py` | What coins weigh, as in KBK: a pound for each 300 gold, in a purse, on the ground and in a corpse (the engine's `carried_weight` and `money_weight`). |
| `hooks/ghosts.py`, `hooks/aging.py` | Each fourth death takes constitution. One who runs out of it, or of years, is a permanent ghost: it hunts and talks, and has no part in what the living do. `go to the light` ends it; after 1000 hours of play it must go. `ghost <name> yes\|no` for immortals. The last deaths are in `permanent_deaths.txt` (the system folder), the files in `dead/` (the players folder). Design: `docs/superpowers/specs/2026-12-12-kbk-ghosts-design.md`. |
| `hooks/limits.py` | Ghostly things, and how many of a limited thing there may be. The count is made from the things themselves (and the files of players who are away), not kept as KBK's `limcount`; so KBK's `limcount++` at a reconnect and a wrong password (comm.c 1727-1732, 2775-2777) has nothing to balance: the port loads no copy of the character there. |
| `hooks/sys_world.py`, `lib/sys_world.py` | KBK's rules of the world under the engine's: its move_char (the newbie's bar, hurricanes, snares, alarms, the boneyard, the hydra, the piranhas, the murderers, and the tracks a player leaves, which a hunting mob follows: lib/sys_update.py track_char), its group (a charmie of a follower), a charmie that fades with its master, no level gate on wearing, mobs that may tell, the looking glass, the areas for exploration that wait for their players, and its reserved names. `delete` is KBK's (hooks/ghosts.py). |
| `areas/obsidian/progs.py` | The holy sword Infinity. |
| `flags/progs2_wear_slots.py`, `lib/remainder_helpers.py` | KBK's places of the second weapon (`dual_wield`), a brand and what is strapped on; KBK's `wear_obj`, `wield_obj`, `dual_obj` and `equip_char` (act_obj.c, handler.c): the hands share the second hand with the second weapon, whose affects count while it is worn. A mob's reset may put a thing at a pack's place (the converter names it), and puts it on by KBK's equip_char (the engine's `equip_char`). The flags of a worn thing's affects tell the wearer, with KBK's names (`equip_lines`, `unequip_lines` on the engine's `put_on` and `taken_off`). |
| `lib/state.py` (`cloak`, `do_cloak`, `own_name_back`), `commands/cmds_world_skills.py` (`disguise`) | KBK's cloak form and disguise show another name; one's own (the engine's `true_name`, KBK's `original_name`) names the file. The end of either gives it back. |
| `hooks/commands.py` | What KBK changes inside stock's commands, so that the pack has no copy of them: KBK's kill, murde, sla, stand, rest, sleep, wake, put, zap, quaff, recite and transfer are core's, with this file's answers (`refusal`, `command_refusal`, `wakes`, `looks_on_waking`, `level_to_use`, `may_join_fight`). The room one recalls to (`recall_room`) and the price of a spell (`mana_cost`, `lib/magic.py`) are here too. KBK's brandish, deny, description, force, give, load, memory, order, peace, reboo, set, weather and wiznet run core's, and do KBK's part before or after it. What one thing does when it is used is its prog: the lich's elixirs (`areas/skills2`), the diver's draught (`areas/timekeeperstrap`), the libram and the sceptre of the dead (`areas/legion`), the horn of Valere (`areas/mythruins`), the thrones (`areas/empire`, `areas/limbo`). |
| `hooks/sys_handler.py` (`command_refusal`) | What an affect keeps one from typing (interp.c): timestop, the power word's stun, hold person, resurrect, a snare, and forget three times in four. Asked before `hooks/commands.py`. |
| `lib/cabals_helpers.py`, `*/cabals*.py` | KBK's cabals: the tables (tables.c), the one lookup of a cabal (`of`), a cabal's lost power (`cabal_down`), `induct`, the cabal channel `cb`, the powers and spells of morecabal.c, the bounties (bounty.c) and the quest store (queststore.c) with its sets' bonuses (on the engine's `put_on` and `taken_off`). Where the cabal items are is saved (`citems.txt` in the system folder) and the boot puts them back. A ghost leaves its cabal and has no part in one (`hooks/cabals.py`). |
| `hooks/progs_named.py` | Tells the load report which progs KBK names and nobody has written here. |

## Leveling and balance

Everyone in KBK began at level 51, so its rules for lower levels were never
used. Here one starts at level 1. The pack leaves these to stock: the first
login, what a level costs and gives, `outfit`, `advance`, and who may enter the
mud school. It keeps KBK's fast learning (`check_improve`, some nine times
stock's) and its `practice`, which needs no teacher and has `practice all`.
Anyone of level 10 and under may `recall`. `who group` shows whom one may
group with.

`areas/proving` is for measuring. It has a ring for each of 11 levels, with one
plain mob that is as strong as KBK's mobs of that level, a dueling ring, a
trainer and an infirmary. No exit leads there: an immortal comes with
`goto 29000`, and brings players with `transfer`.

`tools/balance.py` makes each class, levels it up, dresses it in plain gear, and
fights in those rings. It tells which class cannot survive, level up or compete
at which level. The limits are at the top of the file.

```
uv run --no-sync python src/packs/kbk/tools/balance.py                             # all classes and levels
uv run --no-sync python src/packs/kbk/tools/balance.py --levels 10,20 --duels 0    # quicker: no duels
uv run --no-sync python src/packs/kbk/tools/balance.py --json numbers.json         # every number, to compare
```

Run it before and after a change to a class. Its docstring says what it does not
measure (blindness, curses, pets, wits).

## Shared code (`lib/`)

Pack files cannot import each other: each is loaded on its own, and a reload
loads it again. A helper that several files use lives in `lib/`, which
`pack.json` loads first. A file gets it with `api.pack_module`, in the
function that uses it, each time:

```python
from rom24 import api


@api.spell("kbk fireball", ...)
def spell_kbk_fireball(ctx):
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    dam = ctx.dice(ctx.level, 8)
    if state.skill(ctx.ch, "elemental affinity") > 75:
        ...
    fight.damage(ctx.ch, ctx.target, dam, ctx.sn, api.DAM_FIRE)
```

Never keep the module in a variable of your file: after a reload it would be
the old one. A file in `lib/` registers nothing and keeps no state; state
lives on the world (`thing.packs["kbk"]`).

### Where a rule is

Each rule of KBK's C is written once. Before you write a helper, search `lib/`
for the C function's name (docstrings name it): it may be there under a
Python name. If it is not, put it in the file of its subject:

| File of `lib/` | What it has |
| --- | --- |
| `state.py` | What one reads of a character, an affect, a room or a skill: `char`, `affect`, `skill`, `learned`, `skill_level`, `improve`, `is_newbie`, `is_ghost`, `is_permanent_ghost`, `people`, `characters`, `playing`, `room`, `move`, `carrying`, `by_name`, `owner`, `add_wait_state`, `recall_room`, the cloak, and merc.h's macros. |
| `sys_handler.py` | handler.c, and the rolls of magic.c and skills.c: `init_affect`, `can_pk`, `saves_spell`, `saves_dispel`, `check_dispel`, `get_skill`, `check_improve`, `attack_lookup`. |
| `fight.py` | Damage, blows, defenses and `raw_kill` (fight.c). |
| `sys_fight.py` | Who may attack whom, who joins, what a kill gives, the corpse (fight.c). |
| `skills_fight_helpers.py` | What the fight skills share (fight.c, morefight.c): `is_wielded`, `check_chargeset`, `victim_of`, `strangers`, `disarm`. |
| `magic.py` | What the spells share (magic.c, moremagic.c, commune.c): `cast_spell`, `spell_target`, `check_spellcraft`, `yell_at`, `still_here`, `skill_kinds`, `int_cut`, `mana_cost`. |
| `sys_world.py` | act_move.c: `move_char`, `find_door`, the `un_` functions, `in_wilderness`; also `random_room` and the group. |
| `sys_update.py` | update.c: the tick, the objects, aggression, the weather, `gain_quest_credits`. |
| `cabals_helpers.py` | The cabals and the Empire: their tables, `of`, `cabal_down`, `is_cabal_item`, the cabal items' file. |
| `creation_helpers.py` | The order of the races and classes, the hometowns, a name's rules, the log of logins. |
| `remainder_helpers.py` | act_obj.c: `wear_obj`, `remove_obj`, `restrict_bit_name`. |
| `room_affects_helpers.py` | Affects of rooms. |
| `extra_helpers.py` | Words: `mouth_stopped`, `myell`, `garble`, `prefix` (str_prefix), `upstring`, `timestamp`. |
| `wiz_helpers.py` | act_wiz.c: `add_history`, the gods' log, `areas`. |
| `progs_helpers.py`, `specials_helpers.py`, `classes_helpers.py`, `notes_helpers.py` | What only progs, special procedures, the undead and the notes need. |

The engine has some of KBK's rules already, because the pack answers its
hooks: `ch.is_same_group(other)`, `ch.check_immune(dam_type)`, `ch.get_skill`,
`handler_magic.saves_spell`. Use those.

`tests/test_one_copy.py` fails when two functions of the pack have the same
body. The small accessors (`def _state(): return api.pack_module(...)`) are
the pack's import lines, and may repeat.

### What a skill or a spell calls (KBK fight.c)

`dt` is a skill's name ("bash"), a blow (`api.TYPE_HIT` and up) or
`api.TYPE_UNDEFINED`. Below, `fight` is `lib/fight.py` and `state` is
`lib/state.py`.

| KBK's C | Here |
| --- | --- |
| `damage(ch, victim, dam, dt, dam_type, show)`, `damage_old` | `fight.damage(ch, victim, dam, dt, dam_type, show=True) -> bool` |
| `damage_new(ch, victim, dam, TYPE_UNDEFINED, dam_type, TRUE, HIT_UNBLOCKABLE, HIT_NOADD, multiplier, dnoun)` | `fight.named_blow(ch, victim, dam, dam_type, noun, multiplier) -> bool` |
| `damage_new(..., blockable, addition, multiplier, dnoun)` | `fight.damage_new(ch, victim, dam, dt, dam_type, show, blockable, addition, multiplier, dnoun) -> bool` |
| `damage_newer(..., isPlural, showCharName, dealtByAffect, keep_invisible)` | `fight.damage_newer(ch, victim, dam, dt, dam_type, show, blockable, addition, multiplier, dnoun, plural, show_name, by_affect, keep_invisible) -> bool` |
| `damage_calculate(ch, victim, dt, dam_type, show, blockable, addition, multiplier)` | `fight.damage_calculate(...) -> int` |
| `one_hit`, `one_hit_new(..., specials, blockable, addition, multiplier, dnoun)` | `fight.one_hit(ch, victim, dt)`, `fight.one_hit_new(ch, victim, dt, specials, blockable, addition, multiplier, dnoun)` |
| `multi_hit`, `mob_hit` | `fight.multi_hit(ch, victim, dt)`, `fight.mob_hit(ch, victim, dt)` (the engine's `fight.multi_hit` comes here too) |
| `dam_message`, `get_attack_noun`, `con_multiplier` | `fight.dam_message(...)`, `fight.attack_noun(ch, dt)`, `fight.con_multiplier(con, dam)` |
| `HIT_BLOCKABLE` ... `TYPE_TRUESTRIKE`, `DAM_TRUESTRIKE` | `fight.HIT_BLOCKABLE`, `fight.HIT_UNBLOCKABLE`, `fight.HIT_SPECIALS`, `fight.HIT_NOSPECIALS`, `fight.HIT_NOMULT` (1), `fight.HIT_NOADD` (0), `fight.PLURAL`, `fight.SINGULAR`, `fight.DAM_POSSESSIVE`, `fight.DAM_NOT_POSSESSIVE`, `fight.TYPE_TRUESTRIKE`, `fight.DAM_TRUESTRIKE` |
| `dam *= 1.2` (int and double), `dam *= f` (int and float) | `fight.times(dam, 1.2)`, `fight.times_f(dam, f)`: C's rounding |
| `ch->dam_mod`, `ch->pcdata->ethos`, ... | `state.char(ch).dam_mod`, `state.char(ch).ethos` (sections.py `Char`, `Player`) |
| `paf->aftype`, `owner_name`, `affect_list_msg` | `state.affect(paf).aftype` (`state.AFT_MALADY`, ...), `.owner_name`, `.affect_list_msg` |
| `get_skill`, `check_improve` | `state.skill(ch, name)` (0 for a skill not here yet), `state.improve(ch, name, success, mult)` |
| `GET_HITROLL`, `GET_DAMROLL` | `state.hitroll(ch)`, `state.damroll(ch)` (KBK's: no strength) |
| `IS_GOOD`, `IS_EVIL`, `IS_NEUTRAL` | `ch.is_good()` and its kin: the engine asks KBK's rule (`hooks/spells.py`, alignment past 0) |
| `get_eq_char(ch, WEAR_DUAL_WIELD)`, `count_hands` | `state.second_weapon(ch)`, `state.count_hands(ch)` |
| `ch->original_name`, `find_char_by_name(name)`, `find_char_by_name(paf->owner_name)` | `state.original_name(ch)`, `state.by_name(name)`, `state.owner(paf)` |
| `init_affect(&af)`, its fields, `affect_to_char(ch, &af)` | `ch.affect_add(handler.init_affect(sn, level, duration, location, modifier, bitvector, where, aftype, msg, owner, name, strippable))`; `handler` is `lib/sys_handler.py` |
| `WAIT_STATE(ch, n)`, `ADD_WAIT_STATE` | `state.wait_state(ch, n)`, `state.add_wait_state(ch, n)` (not the engine's `WAIT_STATE`: KBK's highest trust never waits) |
| `raw_kill(ch, victim)`, `raw_kill_new(..., deathCry, ...)` | `fight.raw_kill(ch, victim, cry=True)` (not the engine's: see below) |

The defenses that KBK's skills give are KBK's: `fight.check_parry`,
`check_dodge`, `check_shield_block`, `check_spin`, `check_distance`,
`check_ironhands`, `check_unarmed_defense`, `check_shield_magnetism`,
`check_questdodge` (the skill "agility"), `check_restrike` and
`check_ward_diminution` and `check_absorb`. A kill outright is
the pack's `raw_kill(ch, victim)` (lib/fight.py), in KBK's order: who kills,
then who dies. It calls the engine's `rom24.fight.raw_kill(victim, *,
cry=True, killer=None)`, which takes only the victim by position; `cry` and
`killer` must be named. KBK's own arithmetic was
checked against KBK's C compiled with gcc: 1,185,859 sums, no difference.

## How to bring the next thing over

1. **An area:** run the converter for it, and look at the load report.

   ```
   python src/packs/kbk/tools/convert_areas.py <KBK's area folder> src/packs/kbk/areas <area> [area ...]
   ```

   Name every area that is in the pack, with `help` and `social`: those two
   make `areas/_global`. `--check <KBK's area folder>` converts all of them in
   memory and compares the counts. An exit to an area that is not here leads
   nowhere, and the log says so. `tools/audit_world.py kbk` then lists the
   world's broken exits, doors, keys and resets; mend one in
   `tools/area_fixes.json`, not in the area's files, so a re-run keeps it.
2. **A prog:** the load report (`reload` in the game shows it) has a line for
   each one that waits. Write it in the area's `progs.py` with the decorator of
   its trigger (`api.on_wear(28025)`). The line then goes away.
3. **A special procedure:** the report lists these too. Write it with
   `@api.special("spec_flurry")` in a folder that `code_dirs` names.
4. **A skill, spell, race or class:** the rows come from KBK's C:

   ```
   python src/packs/kbk/tools/convert_tables.py <KBK's src folder>
   ```

   `--check <KBK's src folder>` compares the counts. Write a spell's code in
   `spells/` (`api.spell`, `skill_level={}`), then run the converter again: the
   spell's row leaves `skill_table.json`, and its levels go to each class's
   own row (`skills`), so stock's spells need no change.
5. **A rule of one race or class** is a method of that race or class. **A rule
   of the whole game** is a hook (`rom24.hooks` is the whole list). When KBK
   needs one that is not there, add it to the engine in a general form. Nothing
   in `src/rom24` may name KBK.

Write KBK's file and line in the docstring, and compare with KBK's own C where
a sum is involved.
