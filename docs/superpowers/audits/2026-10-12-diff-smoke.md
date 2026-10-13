# Differential run: `smoke`

| | |
|---|---|
| Scenario | `smoke` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3ccafcb |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8 |
| Steps | 21, 157 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 1001 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | login Harnessmort | 13 / 13 |  | telnet |
| 9 | Harnessmort: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessmort: look | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessmort: score | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessmort: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22 / 22 | same |
| 14 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: score | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22 / 22 | same |
| 18 | Harnessmort: save | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessmort: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 20 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 77 / 77 | same |
| 21 | final drain | 60 / 60 |  | same |

## Steps

### Step 1: `login Harnessimp`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Harnessimp: stock WILL ECHO after 'Give me a password for Harnessimp: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Harnessimp: ', WONT ECHO after ''.

#### Harnessimp

Same on both (44 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Harnessimp (Y/N)? New character.
Give me a password for Harnessimp:
Please retype password:
The following races are available:
  human elf dwarf giant
What is your race (help for more information)? What is your sex (M/F)? Select a class [mage cleric thief warrior]:
You may be good, neutral, or evil.
Which alignment (G/N/E)?
Do you wish to customize this character?
Customization takes time, but allows a wider range of skills and abilities.
Customize (Y/N)?

Please pick a weapon from the following choices:
sword mace dagger axe staff flail whip polearm
Your choice?

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
You have been equipped by Mota.

Ah! Another mortal, seeking adventure.  You should go through mudschool first,
to gain experience to face the trials outside.  Be sure to practice a weapon
in the guild room, or your stay with us shall be very short indeed.  Type
'equipment' to see what your are wielding, 'spells' to see your spells,
'skills' to see your skills, and 'commands' for a list of commands. Help is
available on most commands and abilities.

Please type 'help rules' to see the Rules of ROM.

Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 2: `Harnessimp: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 3: `Harnessimp: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 4: `login Harnessimp`

Passes: stock 6, port 6 (ran 6).

Telnet differs for Harnessimp: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (31 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
Welcome Immortal!

You are responsible for following the laws of immortal behavior. These can
be found by typing 'help laws' or 'help commandments'.

* Excessive loading is not allowed, and is grounds for deletion.

* Asking for promotion is grounds for instant deletion.

* Type 'help jobs' to get some idea of what you should be doing.

 [Hit Return to continue]

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
You have no unread notes.

<<20>>
```

</details>

### Step 5: `Harnessimp: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 6: `Harnessimp: rngseed 1001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 7: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 52369 draws in 13919 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 8: `login Harnessmort`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Harnessmort: stock WILL ECHO after 'Give me a password for Harnessmort: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Harnessmort: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessmort has entered the game.

<<20>>
```

</details>

#### Harnessmort

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Harnessmort (Y/N)? New character.
Give me a password for Harnessmort:
Please retype password:
The following races are available:
  human elf dwarf giant
What is your race (help for more information)? What is your sex (M/F)? Select a class [mage cleric thief warrior]:
You may be good, neutral, or evil.
Which alignment (G/N/E)?
Do you wish to customize this character?
Customization takes time, but allows a wider range of skills and abilities.
Customize (Y/N)?

Please pick a weapon from the following choices:
sword mace dagger axe staff flail whip polearm
Your choice?

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
You have been equipped by Mota.

Ah! Another mortal, seeking adventure.  You should go through mudschool first,
to gain experience to face the trials outside.  Be sure to practice a weapon
in the guild room, or your stay with us shall be very short indeed.  Type
'equipment' to see what your are wielding, 'spells' to see your spells,
'skills' to see your skills, and 'commands' for a list of commands. Help is
available on most commands and abilities.

Please type 'help rules' to see the Rules of ROM.

Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 9: `Harnessmort: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `Harnessmort: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessmort

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 11: `Harnessmort: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessmort

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Harnessmort the Swordpupil, level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 14/167 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 1000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are neutral.

<<20>>
```

</details>

### Step 12: `Harnessmort: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessmort

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 13: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22, port 22.
RNG trace: 22 draws in 22 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 14: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Harnessmort the Swordpupil is here.

<<20>>
```

</details>

### Step 15: `Harnessimp: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
You are Harnessimp the Swordpupil, level 60, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/1000 items with weight 14/1000000 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 1000 exp, and have 0 gold and 0 silver coins.
Wimpy set to 0 hit points.
You are standing.
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
Holy Light: off
Hitroll: 2  Damroll: 2.
Alignment: 0.  You are neutral.

<<20>>
```

</details>

### Step 16: `Harnessimp: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 17: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22, port 22.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 18: `Harnessmort: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<20>>
```

</details>

### Step 19: `Harnessmort: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Harnessmort

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 20: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 77, port 77.
RNG trace: 72 draws in 72 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 21: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 56 draws in 56 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
