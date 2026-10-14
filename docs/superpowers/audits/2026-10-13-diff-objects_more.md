# Differential run: `objects_more`

| | |
|---|---|
| Scenario | `objects_more` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 61eb05f |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6, 8 |
| Steps | 117, 217 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Holder | 13 / 13 |  | telnet |
| 7 | Holder: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | login Taker | 13 / 13 |  | telnet |
| 9 | Taker: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: rngseed 252000 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Holder: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Taker: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: advance Taker 20 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: transfer Holder 2 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: transfer Taker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 78 / 78 | same |
| 19 | Harnessimp: rngseed 252001 | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: load obj 3050 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: give raft Taker | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: load obj 3050 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: give raft Taker | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: load obj 3050 | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: give raft Taker | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Taker: give raft Holder | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Taker: give raft Holder | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: give raft Taker | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Taker: give raft Holder | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: load mob 1107 | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: give bread Taker | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: give bag Taker | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Taker: give bread chicken | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Taker: give bag chicken | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Taker: give raft chicken | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: purge chicken | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26 / 26 | same |
| 41 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: stat char Taker | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Taker: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Taker: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: rngseed 252002 | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: set char Holder dex 3 | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: drop all.bread | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Holder: get all.bread | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Holder: get bread | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Taker: get bread | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Taker: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Holder: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Taker: give bread Holder | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 34 / 34 | same |
| 86 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: stat char Taker | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Taker: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Taker: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: rngseed 252003 | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: load obj 9588 | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: drop saddle | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: set obj saddle v0 2 | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: set obj saddle v2 1168 | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Holder: sit saddle | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Taker: look | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Taker: get saddle | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Taker: get all | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Taker: sacrifice saddle | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: get saddle | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Holder: sleep saddle | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Taker: get saddle | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Holder: wake | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Holder: stand | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Taker: get saddle | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18 / 18 | same |
| 110 | Harnessimp: stat char Holder | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Holder: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: stat char Taker | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Taker: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Holder: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Taker: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 117 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Holder`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Holder: stock WILL ECHO after 'Give me a password for Holder: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Holder: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder has entered the game.

<<20>>
```

</details>

#### Holder

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Holder (Y/N)? New character.
Give me a password for Holder:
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

### Step 7: `Holder: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `login Taker`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Taker: stock WILL ECHO after 'Give me a password for Taker: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Taker: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker has entered the game.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker has entered the game.

<<20>>
```

</details>

#### Taker

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Taker (Y/N)? New character.
Give me a password for Taker:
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
Holder the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 9: `Taker: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `Harnessimp: rngseed 252000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 252000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 11: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 12: `Holder: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 13: `Taker: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 14: `Harnessimp: advance Taker 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Taker

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 20.

<<20>>
```

</details>

### Step 15: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 16: `Harnessimp: transfer Holder 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Holder arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Holder

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 17: `Harnessimp: transfer Taker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Taker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker arrives from a puff of smoke.

<<20>>
```

</details>

#### Taker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Holder the Swordpupil is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 18: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 78, port 78.
RNG trace: 52487 draws in 14016 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 19: `Harnessimp: rngseed 252001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 252001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 20: `Harnessimp: load obj 3050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a raft!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a raft!

<<20>>
```

</details>

### Step 21: `Harnessimp: give raft Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a raft to Taker.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a raft to Taker.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a raft.

<<20>>
```

</details>

### Step 22: `Harnessimp: load obj 3050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a raft!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a raft!

<<20>>
```

</details>

### Step 23: `Harnessimp: give raft Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a raft to Taker.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a raft to Taker.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a raft.

<<20>>
```

</details>

### Step 24: `Harnessimp: load obj 3050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a raft!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a raft!

<<20>>
```

</details>

### Step 25: `Harnessimp: give raft Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker can't carry that much weight.

<<20>>
```

</details>

### Step 26: `Taker: give raft Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker gives a raft to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker gives you a raft.

<<20>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a raft to Holder.

<<20>>
```

</details>

### Step 27: `Taker: give raft Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker gives a raft to Holder.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker gives you a raft.

<<20>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a raft to Holder.

<<20>>
```

</details>

### Step 28: `Harnessimp: give raft Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a raft to Taker.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a raft to Taker.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a raft.

<<20>>
```

</details>

### Step 29: `Taker: give raft Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder can't carry that much weight.

<<20>>
```

</details>

### Step 30: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 7  Carry weight: 164
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 31: `Harnessimp: load mob 1107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a chicken!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a chicken!

<<20>>
```

</details>

### Step 32: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 33: `Harnessimp: give bread Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Taker.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Taker.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<20>>
```

</details>

### Step 34: `Harnessimp: load obj 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

### Step 35: `Harnessimp: give bag Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bag to Taker.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bag to Taker.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bag.

<<20>>
```

</details>

### Step 36: `Taker: give bread chicken`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
A chicken has her hands full.

<<20>>
```

</details>

### Step 37: `Taker: give bag chicken`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
A chicken can't carry that much weight.

<<20>>
```

</details>

### Step 38: `Taker: give raft chicken`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
A chicken has her hands full.

<<20>>
```

</details>

### Step 39: `Harnessimp: purge chicken`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges a chicken.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges a chicken.

<<20>>
```

</details>

### Step 40: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26, port 26.
RNG trace: 46 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 41: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 7  Carry weight: 164
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 42: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You are carrying:
( 2) a raft
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 43: `Harnessimp: stat char Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Taker
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/232  Mana: 100/138  Move: 100/214  Practices: 24
Lv: 20  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 20000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 7  Carry weight: 91
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 44: `Taker: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (7 lines).

<details><summary>output</summary>

```text
You are carrying:
     a bag
     a bread
     a raft
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 45: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder drops a raft.
Holder drops a raft.
Holder drops a map of the city of Midgaard.

<<20>>
```

</details>

#### Holder

Same on both (5 lines).

<details><summary>output</summary>

```text
You drop a raft.
You drop a raft.
You drop a map of the city of Midgaard.

<<20>>
```

</details>

#### Taker

Same on both (6 lines).

<details><summary>output</summary>

```text

Holder drops a raft.
Holder drops a raft.
Holder drops a map of the city of Midgaard.

<<20>>
```

</details>

### Step 46: `Taker: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Taker drops a bag.
Taker drops a bread.
Taker drops a raft.
Taker drops a map of the city of Midgaard.

<<20>>
```

</details>

#### Holder

Same on both (6 lines).

<details><summary>output</summary>

```text
Taker drops a bag.
Taker drops a bread.
Taker drops a raft.
Taker drops a map of the city of Midgaard.

<<20>>
```

</details>

#### Taker

Same on both (6 lines).

<details><summary>output</summary>

```text
You drop a bag.
You drop a bread.
You drop a raft.
You drop a map of the city of Midgaard.

<<20>>
```

</details>

### Step 47: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 48: `Harnessimp: rngseed 252002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 252002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 49: `Harnessimp: set char Holder dex 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 50: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 3(3)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1000
Armor: pierce: 135  bash: 135  slash: 135  magic: 139
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 4  Carry weight: 13
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 51: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 52: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 53: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 54: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 55: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 56: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 57: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 58: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 59: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 60: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 61: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 62: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 63: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 64: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 65: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 66: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 67: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 68: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 69: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 70: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 71: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 72: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 73: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 74: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 75: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 76: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 77: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 78: `Harnessimp: drop all.bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (29 lines).

<details><summary>output</summary>

```text
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.

<<20>>
```

</details>

#### Holder

Same on both (30 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.

<<20>>
```

</details>

#### Taker

Same on both (30 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.
Harnessimp drops a bread.

<<20>>
```

</details>

### Step 79: `Holder: get all.bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.

<<20>>
```

</details>

#### Holder

Same on both (29 lines).

<details><summary>output</summary>

```text
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
You get a bread.
Bread: you can't carry that many items.
Bread: you can't carry that many items.
Bread: you can't carry that many items.
Bread: you can't carry that many items.
Bread: you can't carry that many items.

<<20>>
```

</details>

#### Taker

Same on both (25 lines).

<details><summary>output</summary>

```text

Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.
Holder gets a bread.

<<20>>
```

</details>

### Step 80: `Holder: get bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Bread: you can't carry that many items.

<<20>>
```

</details>

### Step 81: `Taker: get bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker gets a bread.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker gets a bread.

<<20>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a bread.

<<20>>
```

</details>

### Step 82: `Taker: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder has his hands full.

<<20>>
```

</details>

### Step 83: `Holder: drop bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops a bread.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder drops a bread.

<<20>>
```

</details>

### Step 84: `Taker: give bread Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker gives a bread to Holder.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker gives you a bread.

<<20>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Holder.

<<20>>
```

</details>

### Step 85: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 34, port 34.
RNG trace: 34 draws in 34 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 86: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 3(3)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1000
Armor: pierce: 135  bash: 135  slash: 135  magic: 139
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 26  Carry weight: 35
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 87: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
(22) a bread

<<20>>
```

</details>

### Step 88: `Harnessimp: stat char Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Taker
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/232  Mana: 100/138  Move: 100/214  Practices: 24
Lv: 20  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 20000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 4  Carry weight: 13
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 89: `Taker: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     Nothing.

<<20>>
```

</details>

### Step 90: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text

Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.

<<20>>
```

</details>

#### Holder

Same on both (24 lines).

<details><summary>output</summary>

```text
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.
You drop a bread.

<<20>>
```

</details>

#### Taker

Same on both (25 lines).

<details><summary>output</summary>

```text

Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.
Holder drops a bread.

<<20>>
```

</details>

### Step 91: `Taker: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not carrying anything.

<<20>>
```

</details>

### Step 92: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 93: `Harnessimp: rngseed 252003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 252003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 94: `Harnessimp: load obj 9588`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a saddle!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a saddle!

<<20>>
```

</details>

### Step 95: `Harnessimp: drop saddle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a saddle.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a saddle.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a saddle.

<<20>>
```

</details>

### Step 96: `Harnessimp: set obj saddle v0 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 97: `Harnessimp: set obj saddle v2 1168`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 98: `Holder: sit saddle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder sits on a saddle.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You sit on a saddle.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder sits on a saddle.

<<20>>
```

</details>

### Step 99: `Taker: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (10 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A saddle lies here.
Holder is sitting on a saddle.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 100: `Taker: get saddle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder appears to be using a saddle.

<<20>>
```

</details>

### Step 101: `Taker: get all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder appears to be using a saddle.

<<20>>
```

</details>

### Step 102: `Taker: sacrifice saddle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder appears to be using a saddle.

<<20>>
```

</details>

### Step 103: `Harnessimp: get saddle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder appears to be using a saddle.

<<20>>
```

</details>

### Step 104: `Holder: sleep saddle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder goes to sleep on a saddle.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You go to sleep on a saddle.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder goes to sleep on a saddle.

<<20>>
```

</details>

### Step 105: `Taker: get saddle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
Holder appears to be using a saddle.

<<20>>
```

</details>

### Step 106: `Holder: wake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder wakes and stands up.

<<20>>
```

</details>

#### Holder

Same on both (11 lines).

<details><summary>output</summary>

```text
You wake and stand up.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A saddle lies here.
Taker the Knight is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Holder wakes and stands up.

<<20>>
```

</details>

### Step 107: `Holder: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<20>>
```

</details>

### Step 108: `Taker: get saddle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker gets a saddle.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker gets a saddle.

<<20>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a saddle.

<<20>>
```

</details>

### Step 109: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18, port 18.
RNG trace: 37 draws in 37 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 110: `Harnessimp: stat char Holder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Holder
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 3(3)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1000
Armor: pierce: 135  bash: 135  slash: 135  magic: 139
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 4  Carry weight: 13
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 111: `Holder: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     Nothing.

<<20>>
```

</details>

### Step 112: `Harnessimp: stat char Taker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Taker
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/232  Mana: 100/138  Move: 100/214  Practices: 24
Lv: 20  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 20000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 113: `Taker: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a saddle

<<20>>
```

</details>

### Step 114: `Holder: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not carrying anything.

<<20>>
```

</details>

### Step 115: `Taker: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Taker drops a saddle.

<<20>>
```

</details>

#### Holder

Same on both (3 lines).

<details><summary>output</summary>

```text
Taker drops a saddle.

<<20>>
```

</details>

#### Taker

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a saddle.

<<20>>
```

</details>

### Step 116: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Holder

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

#### Taker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 117: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 71 draws in 71 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
