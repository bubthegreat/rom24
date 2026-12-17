# Building your own MUD on rom24

rom24 is ROM 2.4 in Python. Stock ROM is one pack, `core`. Your game is a pack
too: a folder of tables, code and areas that adds to stock, or takes the place
of parts of it. Nothing in `src/rom24` changes for your game.

## 1. Make the pack

```
uv run python tools/new_pack.py mygame            # adds to stock's world
uv run python tools/new_pack.py mygame --world    # a barebones world of its own
```

The pack goes in `src/packs/mygame`. With `--into DIR` it goes in a folder of
your own; then tell the game where with `PYROM_EXTRA_PACKS_DIRS=DIR`.

The pack has one small working example of each kind of thing: a command
(`hello`), a hook answer, a race (sprite), a class (druid), a spell
(glimmer), an area with a mob, an object, resets and a prog, and tests.

With `--world` the pack replaces stock's areas. Its world has only what the
engine needs, at stock's vnums: Limbo and the objects the game makes (coins,
corpses, what spells create), the chat room, a temple and its altar, and a
school where a new player starts. The engine's numbers for these are in
`src/rom24/merc.py`. The pack's `tests/in_game/test_world.py` lists each one
and why the engine needs it.

## 2. Turn it on

First give your game folders of its own (see below why):

```
mkdir -p ~/mygame-data/players ~/mygame-data/system ~/mygame-data/world
export PYROM_PLAYER_DIR=~/mygame-data/players PYROM_SYSTEM_DIR=~/mygame-data/system PYROM_WORLD_DIR=~/mygame-data/world
```

Then:

```
PYROM_PACKS=core,mygame uv run rom24
PYROM_PACKS=core,mygame uv run pytest src/packs/mygame/tests --no-cov
```

A pack made with `--into <folder>` lives outside `src/packs`: name its folder
too, in both commands:

```
PYROM_EXTRA_PACKS_DIRS=<folder> PYROM_PACKS=core,mygame uv run rom24
PYROM_EXTRA_PACKS_DIRS=<folder> PYROM_PACKS=core,mygame uv run pytest <folder>/mygame/tests --no-cov
```

Connect with any telnet client to port 1337 (`PYROM_PORT` changes it).

The folders hold your game's players, its notes and bans, and its world's
saved state. Without them it uses `src/data`, which every game run from
this checkout shares, and whose `players` holds a few test characters.

The first character made in an empty player folder becomes the implementor:
the highest level, with every immortal command (`goto`, `sset`, `reload`).
In `src/data/players` that never happens, because it is not empty.

The log shows a load report at each boot: what each pack loaded, what one
pack put in the place of another's, what is named and missing, and what failed
to load. A file with a mistake is left out; the rest loads. In the game, the
implementor's `reload` shows the report. Changes load without a reboot:

- `reload mygame` loads the pack's code (the folders of `code_dirs`), its
  tables, and its helps and socials.
- `reload mygame/glade` loads one area: its rooms, mobs, objects, resets,
  shops and `progs.py`. `reload mygame` does not.

## 3. Grow it

The pack's `README.md` says how to add each kind of thing. In short:

| To add | Where | A bigger example in KBK (`src/packs/kbk`) |
| --- | --- | --- |
| A command | `commands/`, `@api.command` | `hooks/ghosts.py` (`ghost`, and `go` over stock's) |
| A channel | `commands/`, `api.channel` (below) | `commands/cmds_info_comm.py` (auction, question, answer) |
| How things and people look | `hooks/`, the hooks under "what one sees" (below) | `hooks/looks.py` |
| What one says, and who hears it | `hooks/`, the hooks under "talk" (below) | `hooks/speech.py` |
| A skill (not a spell) | a row in `skill_table.json`, and a command that uses it | `skill_table.json`, `commands/skills_fight_*.py` |
| A rule of the whole game | `hooks/`, `@api.hook` (the list: `src/rom24/hooks.py`) | `hooks/experience.py`, `hooks/armor.py`, `hooks/weight.py` |
| A race | `race_table.json`, `races/`, `@api.race` | `race_table.json`, `races/races.py` |
| A class | `guild_table.json`, `group_table.json`, `@api.guild` | the necromancer in `guild_table.json` |
| A spell | `spells/`, `@api.spell` | `spells/` |
| An area | `areas/<name>/` (fields: `src/rom24/area_files.py`) | `areas/`, and `tools/convert_areas.py` for old `.are` files |
| A special (what a mob does on its own) | `specials/`, `@api.special`, and `"spec_fun"` in `mobiles.json` | `specials/` |
| A prog | `areas/<name>/progs.py`, `@api.on_greet` and the rest | `areas/obsidian/progs.py` |
| Data of your own on a thing | `@api.section` | `sections/` |
| Flags of your own | `api.flag` | `flags/` |
| One room, mob or object in place of stock's | its row, with `"__override__": true`, in an area of yours (below) | |
| A whole set in place of stock's | `"replaces"` in `pack.json` | `"replaces": ["areas"]` |

Code imports `rom24.api`. That is the stable surface; `ctx.engine` reaches
the rest of the engine and may change.

Code loads only from the folders that `"code_dirs"` in `pack.json` names. The
pack starts with `races`, `spells`, `commands` and `hooks`. A new folder, such
as `specials` or `sections`, needs its name added there.

### Getting into a new area

No stock room has an exit to a new area. The example glade has an exit out to
the temple, but none in. Players can reach a new area in three ways:

- An immortal types `goto <vnum>`.
- Your pack takes the place of one stock room, with an exit to your area (see
  "One of stock's rooms, mobs or objects", below).
- The area's `resets.json` puts a portal in a stock room. A reset may name a
  room of any area. A portal is an object with `"item_type": "portal"` and the
  vnum of the room it leads to as its fourth value. Players then type
  `enter ripple` in the temple (room 3001).

A row to add to the glade's `objects.json`:

```json
{"vnum": 60010, "name": "ripple portal", "short_descr": "a ripple in the air",
 "description": "A ripple in the air smells of grass.", "item_type": "portal",
 "value": [0, 0, 0, 60000, 0], "level": 0, "weight": 0, "cost": 0}
```

A row to add to its `resets.json`:

```json
{"command": "O", "arg1": 60010, "arg2": 1, "arg3": 3001}
```

A pack made with `--world` owns all of its rooms. Give one of the town's
rooms an exit to your area, as the temple has to the glade.

### One of stock's rooms, mobs or objects

A vnum belongs to one area, and a second row with the same vnum is a mistake:
the area with it is left out, and the report says why. To change stock's on
purpose, copy its whole row into the same file of an area of yours, change
what you want, and add `"__override__": true`. (A table's row does the same.)
Stock's long sword, now of glass, in the glade's `objects.json`:

```json
{"vnum": 3022, "__override__": true, "name": "sword long",
 "short_descr": "a glass sword", "description": "A long sword has been left here.",
 "material": "steel", "item_type": "weapon", "wear_flags": ["take", "wield"],
 "value": ["sword", 2, 5, 3, 0], "level": 7, "weight": 50, "cost": 610, "condition": 90}
```

- Your row wins. It stands where stock's stood: in stock's area, and stock's
  resets put it in the world. A keeper keeps its shop, unless your area's
  `shops.json` has a row for it.
- With several packs, the last one in load order wins.
- The row is whole: what you leave out gets its default, not stock's value.
- `reload` shows each one under "Overrides:". Take your row out and reload your
  area, and stock's is back.

### One detail of a stock spell

Do not copy a spell to change one thing of it. Each of these works for any
spell, stock's or another pack's:

| To change | Use |
| --- | --- |
| Its mana, lag, target, slot or words | its name in your `skill_table.json`, with `"__override__": true` and only the fields that change |
| What it puts on: strength, length, more, or nothing | the hook `spell_affects` |
| Its damage, before the save | the hook `spell_damage` |
| Who may cast it, at whom or at what | the hook `spell_stopped` |
| What counts as good or evil, in every spell and item | the hook `alignment_side` |

```json
{"acid blast": {"__override__": true, "beats": 24}}
```

```python
from __future__ import annotations

from typing import TYPE_CHECKING

from rom24 import api

if TYPE_CHECKING:
    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.living import Living


@api.hook(api.hooks.spell_affects)
def longer(ch: Living, sn: str, target: Living | Items, paf: AFFECT_DATA) -> list[AFFECT_DATA] | None:
    """Armor lasts two days."""
    if sn != "armor":
        return None  # stock's
    paf.duration = 48
    return [paf]
```

In a spell of your own, put affects on with `ctx.put_affect(victim, af)` and
roll with `ctx.roll_damage(victim, level, lambda: ...)`. Then other packs can
change it too. KBK's answers are in `src/packs/kbk/hooks/spells.py`.

### How long a command makes one wait

`ctx.wait(pulses, "fishing")` makes the player wait (4 pulses are a second).
The name says what for. A pack may change the lag of any command, stock's too:

```python
from __future__ import annotations

from typing import TYPE_CHECKING

from rom24 import api

if TYPE_CHECKING:
    from rom24.living import Living


@api.hook(api.hooks.wait_pulses)
def lag(ch: Living, pulses: int, what: str) -> int | None:
    """Half the wait after a shout."""
    return pulses // 2 if what == "shout" else None  # None: stock's
```

`daze_pulses` is the same for a daze, after a trip or a bash.

### One detail of a stock command

Do not copy a stock command to change one line of it. Answer the question that
it asks at that line. Each of these is in `src/rom24/hooks.py`; stock's rule is
the answer when yours is `None`.

| To change | Answer | Asked |
| --- | --- | --- |
| Who may type a command at all | `command_refusal(ch, command, position, argument)`: your words, or `None` | before the command runs; `argument` is the text typed after it |
| Who may do it to this one | `refusal(ch, deed, target)`: your words, or `None` | in the command, once the thing or the person is found |
| Where one recalls to | `recall_room(ch)`: a room's vnum | `recall`, `/`, word of recall |
| What a spell costs | `mana_cost(ch, skill)` | `cast`, `spells` |
| The level a potion or a scroll needs | `level_to_use(item)` | `quaff`, `recite` |
| Who may join a fight | `may_join_fight(ch, victim, foe)` | `kill`, `murder`, `backstab`, `bash`, `dirt`, `trip`, `rescue` |
| How often a skill works | `skill_chance(ch, victim, sn, chance)` | just before the roll of `backstab`, `bash`, `dirt`, `disarm`, `kick`, `rescue`, `steal`, `trip` |
| What happens as one wakes | the event `wakes(ch, position, furniture)`, and `looks_on_waking(ch)` | `stand`, `rest`, `sit` |

A deed is a word: "drop", "put", "remove", "give", "take", "quaff", "recite",
"zap", "brandish", "rest", "sit", "sleep", "stand", "wake", "kill",
"transfer" and more (`hooks.Deed` has them all).

```python
from rom24 import api


@api.hook(api.hooks.refusal)
def refusal(ch, deed, target):
    return "It is stuck to your hand." if deed == "drop" and target.vnum == 60011 else None
```

What one thing does when it is used is a prog of that thing, in the `progs.py`
of its area: `api.on_quaff(vnum)`, `on_recite`, `on_brandish`, `on_drop`,
`on_give(obj=vnum)`, `on_sit` (a chair, a bed) and `on_sacrifice`. When the
prog returns `True` it has seen to it all, and the command ends there:

```python
from rom24 import api


@api.on_quaff(60012)
def the_bitter_vial(ctx):
    ctx.send("It tastes of ash, and nothing happens.")
    ctx.obj.extract()
    return True
```

When your command does more before or after stock's, run stock's from yours:

```python
from rom24 import api


@api.command("weather", pos=api.POS_RESTING, override=True)
def do_weather(ctx):
    api.pack_module("core/commands/do_weather.py").do_weather(ctx)
    ctx.send("Somewhere a heron calls.")
```

### How things and people look

Do not copy `look` to change a line of it. Answer the hook for that part:
stock's commands then show it. Each is asked in one place, and `None` keeps
stock's text.

- `item_line(item, viewer, short)`: one object in any list. `""` leaves it out.
- `marks(ch)`: adds a mark before a name, in `who` too. `char_marks` is all the
  marks in a room, and `char_line` the whole line.
- `name_seen(ch, viewer)`: what one calls another, in every message.
- `description_seen`, `condition_words`, `gear_seen`: a look at one.
- `too_dark`, `room_mark`, `room_lines`, `show_people`: a look at the room.
- `api.wear_label("waist", "<girt about waist>  ")`: the words of a stock place.

```python
from rom24 import api, handler_item


@api.hook(api.hooks.item_line)
def item_line(item, viewer, short):
    line = handler_item.format_item_to_char(item, viewer, short)  # stock's
    return "(Cursed) " + line if line and item.extra_flags & api.ExtraFlag.NO_DROP else None
```

### Talk and channels

A channel is one row. `newbie hi` talks on it, and `newbie` turns it on or off:

```python
from rom24 import api

OFF = api.flag(api.CommFlag, "nonewbie", 1 << 28)
api.channel("newbie", off=OFF, to_others="[[NEWBIE]] $n: $t")
```

- `scope=api.same_area` lets only the speaker's area hear it. Any function of the
  speaker and a listener will do.
- `override=True` takes the place of a stock channel. `api.drop_command("music")`
  takes a channel, or any command, away.
- `channels` lists it by itself.

Four hooks change all talk: say, tell, reply, yell, shout, emote, pmote, gtell
and the channels. `channel` says which:

- `speech(ch, text, channel)`: the words that come out. `""`: none do, and you
  have told `ch` why.
- `hears(ch, listener, channel)`: may this one hear it?
- `talk_line(ch, listener, line, channel)`: the line it reads. `line` is stock's,
  such as `"$n says '$t'"`.
- `spoke(ch, text, channel)`: an event, when all have heard it.

A command of your own that talks uses `rom24.channels`: `words`, `hear`,
`in_room` and `tell` ask the same hooks.

### A skill, a special, and data of your own

Each example below is a whole file. Put it in a folder that `code_dirs` names.

A skill that is not a spell is a row in the pack's own `skill_table.json`, with
the fields of a row in `src/packs/core/skill_table.json` and `"spell_fun": null`.
A class learns it through a group in `group_table.json` or its own `"skills"`.
A command does what it does:

```python
from __future__ import annotations

from rom24 import api


@api.command("fish", pos=api.POS_STANDING)
def do_fish(ctx: api.CommandCtx) -> None:
    if ctx.skill("fishing") <= 0:
        ctx.send("You do not know how to fish.")
        return
    ctx.wait(ctx.skill_beats("fishing"), "fishing")
    success = ctx.percent() <= ctx.skill("fishing")
    ctx.send("You catch a trout!" if success else "Nothing bites.")
    ctx.improve("fishing", success)
```

A special is a function of the mob, run every few seconds. It returns True
when it did something. A mob gets it by name, with `"spec_fun"` in
`mobiles.json`:

```python
from __future__ import annotations

from typing import TYPE_CHECKING

from rom24 import api, handler_game

if TYPE_CHECKING:
    from rom24.handler_npc import Npc


@api.special("spec_heron")
def spec_heron(mob: Npc) -> bool:
    handler_game.act("$n snaps at a fish.", mob, None, None, api.TO_ROOM)
    return True
```

Data of your own on a player (or an area, a room, a mob or an object) is a
section. Each field needs a default. It is saved with the player, under the
pack's name:

```python
from __future__ import annotations

from rom24 import api


@api.section("player", "mygame")
class Fisher(api.Section):
    fish_caught: int = 0


# then, in a command, for a player:  ctx.ch.packs["mygame"].fish_caught += 1
```

Keep a test for each thing you add, in `tests/in_game/`. The engine's own test
run (`uv run pytest`) runs them too, in a process with the pack on, for a pack
in `src/packs`; run a pack kept elsewhere with the command of step 2.
