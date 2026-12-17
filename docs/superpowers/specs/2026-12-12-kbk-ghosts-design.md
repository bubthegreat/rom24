# KBK: permanent ghosts and ghostly gear

Date: 2026-12-12
Status: approved by the owner, 2026-12-12, with death by age switched on.

## What and why

In KBK a character whose constitution runs out is deleted. Instead it becomes a
permanent ghost. Its life goes on, faded: it explores, hunts mobs and
roleplays, and it has no part in what living players fight over. That means no
player killing, no cabal wars, and no hold on limited gear.

The same mark, "ghostly", also serves for limited gear of which no real copy
is left to give.

## Goals

- A character is never deleted for running out of constitution or years.
- Nothing a ghost does changes the gear, the fights or the cabals of the living.
- A ghost's life ends: when the player chooses, or after 1000 hours.

Not in this work: the cabals themselves (they are not in the pack yet), KBK's
short ghost of 8 ticks after each death, quest credits.

Must not happen: a ghost is a tool for a living friend (a scout who loots, a
healer nobody can hit, a place to lose a rival's sword).

## What the owner decided

1. The last point of constitution turns a character into a permanent ghost.
   So does death by age.
2. A ghost cannot fight players, take part in cabal wars, or loot the corpse
   of a player.
3. A ghost explores and hunts mobs. It can speak and roleplay. It cannot touch
   the affairs of the living.
4. A ghost's gear does not count toward limits. No living character can wear it.
5. A ghost that dies to a mob loses all its gear.
6. A limited item of which all copies are out comes as a ghostly copy, and
   crumbles at the death of what carries it.
7. `go to the light` ends a ghost's life, as a death by constitution does in KBK.
8. After 1000 hours as a ghost, that end is forced.

## How it plays

### Becoming a ghost

- It happens in the death that takes constitution under 3 (KBK's own line), or
  when the character reaches the age at which its race dies.
- The body leaves a corpse with all its gear, as any death does. The living may
  loot it. The ghost starts with nothing, and wakes at recall.
- It leaves its cabal (once there are cabals).
- There is no way back, except by an immortal (`ghost <name> yes|no`).

### What a ghost can do

- Move, look, talk on every channel, emote, use socials, sleep, shop, learn, and
  gain experience and levels from mobs.
- Group with other ghosts.
- `look` and `who` show it with "(Ghost)".

### What a ghost cannot do

Each is refused with one line to the player.

- Attack, steal from, or cast anything at a living player or a living player's
  pet. The same holds the other way round. Healing and protection count too.
- Attack a mob that a living player is fighting. When the living join a ghost's
  fight, it is theirs, and the ghost is out of it.
- Group with the living, follow them, or be followed by them.
- Take anything from a player's corpse, or sacrifice one.
- Enter a cabal's rooms, carry a cabal's item, or attack its guards.
- Give things or money to the living, or be given any.
- Touch what a living player has had, wherever it lies.

### Ghostly things

- **What turns ghostly:** everything a ghost picks up, buys or is given,
  containers with all that is in them, and money. What a mob leaves when a
  ghost kills it is ghostly too, so a ghost cannot clear an area's gear for a
  living friend.
- **For good:** a ghostly thing never turns real again.
- **Who may touch it:** only ghosts can pick up, wear or use one. It shows as
  "(Ghostly)".
- **Limits:** it does not count. A real limited item that turns ghostly frees
  its place, so the next reset can bring a real one.
- **Death:** a ghost that dies keeps its life, and all it carries crumbles. It
  loses no constitution and no experience, and wakes at recall.

### Limits, for all

- The count of a limited item is its real copies: in the world, and in the
  files of players who are not in the game (KBK counts these at boot).
- When a mob is made and the limit of its item is reached, it gets a ghostly
  copy. The mob fights with it as with a real one.
- The copy crumbles when a living player kills the mob. When a ghost kills it,
  the ghost may take the copy.
- A limited item that lies in a room or a container is not made while its
  limit is reached (as now in KBK).
- KBK's rule that a copy over the limit vaporizes at its owner's death goes.
  There is no real copy over the limit any more.

### The end

- `go to the light` asks once, then ends the life. Only a ghost has it.
- At 1000 hours played as a ghost (time in the game, not on the calendar) the
  light takes it. It is warned at 100, 10 and 1 hours left.
- The end is KBK's: an entry in the log of the dead, the character leaves the
  game, its file moves to the dead, and its name is never free again. With
  less than 15 hours played in all, the file is deleted and the name is free.

## Approaches

**Picked: in the KBK pack, on a few general decisions of the engine.** The
ghost, its hours and the ghostly mark are the pack's data on the character and
the object. The rules are the pack's answers to questions that the engine asks.

| Other way | Why not |
| --- | --- |
| A ghost flag in the engine, tested at each command | Stock has no such thing, and each new command would have to remember it. |
| A ghost as a race or a class | A ghost is still an elf necromancer. It would lose both. |
| A spell effect that never ends | Effects are removed by death, dispels and the immortals' tools. |

New questions of the engine, each with stock's answer when no pack speaks:

- May this character act on that one? (Fights, spells of both kinds, steal,
  group, follow, give.)
- May this character take, wear or use this object?
- What becomes of an object that a reset makes?

And one event: a character has an object now.

## Left to the builder

The texts (in KBK's style), the commands' order, and where each question is
asked. Tests must cover each "cannot" above from both sides, each way a thing
can get from a ghost to the living (drop, give, put, corpse, shop, pet, quit
and return), and a limit counted over a restart.

## Death by age

KBK has the numbers (a human lives about 440 hours of play, an elf about 690),
but nothing in its code uses them. Its only death by age is a lich potion that
failed. The owner switched it on, 2026-12-12.
