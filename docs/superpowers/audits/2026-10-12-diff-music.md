# Differential run: `music`

| | |
|---|---|
| Scenario | `music` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3ccafcb |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 2 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6, 8, 10, 12 |
| Steps | 138, 2272 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Bopper | 13 / 13 |  | telnet |
| 7 | Bopper: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | login Listener | 13 / 13 |  | telnet |
| 9 | Listener: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Muted | 13 / 13 |  | telnet |
| 11 | Muted: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | login Hushed | 13 / 13 |  | telnet |
| 13 | Hushed: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: rngseed 174000 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Bopper: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Listener: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Muted: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Hushed: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: advance Bopper 5 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: transfer Bopper 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 32 / 32 | same |
| 24 | Harnessimp: rngseed 174001 | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Bopper: play | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Bopper: play list | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Bopper: play bullet | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Bopper: play loud bullet | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 30 | Harnessimp: rngseed 174002 | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: load obj 3200 | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: stat obj juke | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Bopper: look | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Bopper: play list | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Bopper: play list artist | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Bopper: play list artist frank | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Bopper: play list x c | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Bopper: play list bullet | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Bopper: play bullet | 1 (prompt) / 1 (prompt) |  | same |
| 40 | step 72 | 72 / 72 |  | same |
| 41 | Harnessimp: stat obj juke | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 537 / 537 | same |
| 43 | Harnessimp: rngseed 174003 | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: set obj juke v0 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: set obj juke v1 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: set obj juke v2 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: set obj juke v3 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: set obj juke v4 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 49 | step 48 | 48 / 48 |  | same |
| 50 | Bopper: play nosuchsong | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Bopper: play bul | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Bopper: play camarillo | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Bopper: play c | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Bopper: play b | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Bopper: play bullet | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: stat obj juke | 1 (prompt) / 1 (prompt) |  | same |
| 57 | step 96 | 96 / 96 |  | same |
| 58 | Harnessimp: set obj juke v0 99 | 1 (prompt) / 1 (prompt) |  | same |
| 59 | step 72 | 72 / 72 |  | same |
| 60 | Harnessimp: stat obj juke | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: set obj juke v0 99 | 1 (prompt) / 1 (prompt) |  | same |
| 62 | step 72 | 72 / 72 |  | same |
| 63 | Bopper: play bullet | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: stat obj juke | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1756 / 1756 | same |
| 66 | Harnessimp: rngseed 174004 | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: set obj juke wear 1 | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Bopper: get juke | 1 (prompt) / 1 (prompt) |  | same |
| 69 | step 48 | 48 / 48 |  | same |
| 70 | Bopper: north | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Bopper: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 72 | step 48 | 48 / 48 |  | same |
| 73 | Bopper: south | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Bopper: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 75 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: give bag Bopper | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Bopper: put juke bag | 1 (prompt) / 1 (prompt) |  | same |
| 78 | step 72 | 72 / 72 |  | same |
| 79 | Bopper: get juke bag | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Bopper: drop juke | 1 (prompt) / 1 (prompt) |  | same |
| 81 | step 48 | 48 / 48 |  | same |
| 82 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1248 / 1248 | same |
| 83 | Harnessimp: rngseed 174005 | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: load obj 3200 | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Bopper: play camarillo | 1 (prompt) / 1 (prompt) |  | same |
| 86 | step 96 | 96 / 96 |  | same |
| 87 | Harnessimp: stat obj juke | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: stat obj 2.juke | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: set obj juke v0 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: set obj juke v1 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: set obj juke v2 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: set obj juke v3 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: set obj juke v4 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: set obj 2.juke v0 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: set obj 2.juke v1 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: set obj 2.juke v2 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: set obj 2.juke v3 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: set obj 2.juke v4 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 640 / 640 | same |
| 100 | Harnessimp: rngseed 174006 | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Muted: music | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Hushed: quiet | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: play loud bullet | 1 (prompt) / 1 (prompt) |  | same |
| 104 | step 72 | 72 / 72 |  | same |
| 105 | Harnessimp: play loud c | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: play loud c | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: play loud c | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: play loud c | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: play loud c | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: play loud c | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: play loud c | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: play loud c | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: play loud c | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: play loud bullet | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Bopper: play loud bullet | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 116 | Bopper: play loud | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 117 | step 96 | 96 / 96 |  | same |
| 118 | Listener: channels | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Muted: channels | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1100 / 1100 | same |
| 121 | Harnessimp: rngseed 174007 | 1 (prompt) / 1 (prompt) |  | same |
| 122 | step 96 | 96 / 96 |  | same |
| 123 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 587 / 587 | same |
| 124 | step 96 | 96 / 96 |  | same |
| 125 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1167 / 1167 | same |
| 126 | step 96 | 96 / 96 |  | same |
| 127 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1745 / 1745 | same |
| 128 | step 96 | 96 / 96 |  | same |
| 129 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2323 / 2323 | same |
| 130 | step 96 | 96 / 96 |  | same |
| 131 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2917 / 2917 | same |
| 132 | step 96 | 96 / 96 |  | same |
| 133 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3502 / 3502 | same |
| 134 | step 96 | 96 / 96 |  | same |
| 135 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4092 / 4092 | same |
| 136 | step 96 | 96 / 96 |  | same |
| 137 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4667 / 4667 | same |
| 138 | final drain | 480 / 480 |  | same |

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

### Step 6: `login Bopper`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Bopper: stock WILL ECHO after 'Give me a password for Bopper: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Bopper: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Bopper has entered the game.

<<20>>
```

</details>

#### Bopper

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Bopper (Y/N)? New character.
Give me a password for Bopper:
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

### Step 7: `Bopper: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `login Listener`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Listener: stock WILL ECHO after 'Give me a password for Listener: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Listener: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Listener has entered the game.

<<20>>
```

</details>

#### Bopper

Same on both (4 lines).

<details><summary>output</summary>

```text

Listener has entered the game.

<<20>>
```

</details>

#### Listener

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Listener (Y/N)? New character.
Give me a password for Listener:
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
Bopper the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 9: `Listener: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Listener

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `login Muted`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Muted: stock WILL ECHO after 'Give me a password for Muted: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Muted: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Muted has entered the game.

<<20>>
```

</details>

#### Bopper

Same on both (4 lines).

<details><summary>output</summary>

```text

Muted has entered the game.

<<20>>
```

</details>

#### Listener

Same on both (4 lines).

<details><summary>output</summary>

```text

Muted has entered the game.

<<20>>
```

</details>

#### Muted

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Muted (Y/N)? New character.
Give me a password for Muted:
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
Listener the Swordpupil is here.
Bopper the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 11: `Muted: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Muted

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `login Hushed`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Hushed: stock WILL ECHO after 'Give me a password for Hushed: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Hushed: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hushed has entered the game.

<<20>>
```

</details>

#### Bopper

Same on both (4 lines).

<details><summary>output</summary>

```text

Hushed has entered the game.

<<20>>
```

</details>

#### Listener

Same on both (4 lines).

<details><summary>output</summary>

```text

Hushed has entered the game.

<<20>>
```

</details>

#### Muted

Same on both (4 lines).

<details><summary>output</summary>

```text

Hushed has entered the game.

<<20>>
```

</details>

#### Hushed

Same on both (48 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Hushed (Y/N)? New character.
Give me a password for Hushed:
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
Muted the Swordpupil is here.
Listener the Swordpupil is here.
Bopper the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 13: `Hushed: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hushed

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 14: `Harnessimp: rngseed 174000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 174000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 15: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 16: `Bopper: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 17: `Listener: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Listener

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 18: `Muted: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Muted

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 19: `Hushed: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hushed

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 20: `Harnessimp: advance Bopper 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Bopper

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 5.

<<20>>
```

</details>

### Step 21: `Harnessimp: goto 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

#### Bopper

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Listener

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Muted

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Hushed

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 22: `Harnessimp: transfer Bopper 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Bopper arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Bopper

Same on both (15 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

#### Listener

Same on both (4 lines).

<details><summary>output</summary>

```text

Bopper disappears in a mushroom cloud.

<<20>>
```

</details>

#### Muted

Same on both (4 lines).

<details><summary>output</summary>

```text

Bopper disappears in a mushroom cloud.

<<20>>
```

</details>

#### Hushed

Same on both (4 lines).

<details><summary>output</summary>

```text

Bopper disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 23: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 32, port 32.
RNG trace: 52460 draws in 14006 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 24: `Harnessimp: rngseed 174001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 174001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 25: `Bopper: play`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
Play what?

<<20>>
```

</details>

### Step 26: `Bopper: play list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
You see nothing to play.

<<20>>
```

</details>

### Step 27: `Bopper: play bullet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
You see nothing to play.

<<20>>
```

</details>

### Step 28: `Bopper: play loud bullet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
You see nothing to play.

<<20>>
```

</details>

### Step 29: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 30: `Harnessimp: rngseed 174002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 174002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 31: `Harnessimp: load obj 3200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Bopper

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the juke!

<<20>>
```

</details>

### Step 32: `Harnessimp: stat obj juke`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name(s): juke box music
Vnum: 3200  Format: new  Type: jukebox  Resets: 15
Short description: the juke
Long description: A neon-lit juke box sits in the corner of the bar.
Wear bits: none
Extra bits: none
Number: 1/1  Weight: 0/0/0 (10th pounds)
Level: 0  Cost: 0  Condition: 0  Timer: 0
In room: 3001  In object: (none)  Carried by: (none)  Wear_loc: -1
Values: -1 -1 -1 -1 -1

<<20>>
```

</details>

### Step 33: `Bopper: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (14 lines).

<details><summary>output</summary>

```text
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
     A neon-lit juke box sits in the corner of the bar.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

### Step 34: `Bopper: play list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (11 lines).

<details><summary>output</summary>

```text
The juke has the following songs available:
Bullet the Blue Sky                 Camarillo Brillo
Comfortably Numb                    Empire
Imagine                             I Still Haven't Found What I'm...
Jack the Ripper                     The Joker
One Of My Turns                     Red Hill Mining Town
Rock of Ages                        Silent Lucidity
Sweet Child O' Mine                 Welcome to the Jungle
Where the Streets Have No Name      With or Without You

<<20>>
```

</details>

### Step 35: `Bopper: play list artist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (19 lines).

<details><summary>output</summary>

```text
The juke has the following songs available:
U2                                      Bullet the Blue Sky
Frank Zappa                             Camarillo Brillo
Pink Floyd                              Comfortably Numb
Queensryche                             Empire
John Lennon                             Imagine
U2                                      I Still Haven't Found What I'm...
Morrissey                               Jack the Ripper
Steve Miller Band                       The Joker
Pink Floyd                              One Of My Turns
U2                                      Red Hill Mining Town
Def Leppard                             Rock of Ages
Queensryche                             Silent Lucidity
Guns 'N Roses                           Sweet Child O' Mine
Guns 'N Roses                           Welcome to the Jungle
U2                                      Where the Streets Have No Name
U2                                      With or Without You

<<20>>
```

</details>

### Step 36: `Bopper: play list artist frank`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (4 lines).

<details><summary>output</summary>

```text
The juke has the following songs available:
Frank Zappa                             Camarillo Brillo

<<20>>
```

</details>

### Step 37: `Bopper: play list x c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (4 lines).

<details><summary>output</summary>

```text
The juke has the following songs available:
Camarillo Brillo                    Comfortably Numb

<<20>>
```

</details>

### Step 38: `Bopper: play list bullet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (11 lines).

<details><summary>output</summary>

```text
The juke has the following songs available:
Bullet the Blue Sky                 Camarillo Brillo
Comfortably Numb                    Empire
Imagine                             I Still Haven't Found What I'm...
Jack the Ripper                     The Joker
One Of My Turns                     Red Hill Mining Town
Rock of Ages                        Silent Lucidity
Sweet Child O' Mine                 Welcome to the Jungle
Where the Streets Have No Name      With or Without You

<<20>>
```

</details>

### Step 39: `Bopper: play bullet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 40: `step 72`

Passes: stock 72, port 72 (ran 72).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

The juke starts playing U2, Bullet the Blue Sky.

<<20>>
The juke bops: 'In the howling wind comes a stinging rain'

<<20>>
The juke bops: 'See it driving nails into souls on the tree of pain'

<<20>>
```

</details>

#### Bopper

Same on both (10 lines).

<details><summary>output</summary>

```text

The juke starts playing U2, Bullet the Blue Sky.

<<20>>
The juke bops: 'In the howling wind comes a stinging rain'

<<20>>
The juke bops: 'See it driving nails into souls on the tree of pain'

<<20>>
```

</details>

### Step 41: `Harnessimp: stat obj juke`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name(s): juke box music
Vnum: 3200  Format: new  Type: jukebox  Resets: 15
Short description: the juke
Long description: A neon-lit juke box sits in the corner of the bar.
Wear bits: none
Extra bits: none
Number: 1/1  Weight: 0/0/0 (10th pounds)
Level: 0  Cost: 0  Condition: 0  Timer: 0
In room: 3001  In object: (none)  Carried by: (none)  Wear_loc: -1
Values: 2 0 -1 -1 -1

<<20>>
```

</details>

### Step 42: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 537, port 537.
RNG trace: 537 draws in 454 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 43: `Harnessimp: rngseed 174003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 174003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 44: `Harnessimp: set obj juke v0 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 45: `Harnessimp: set obj juke v1 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 46: `Harnessimp: set obj juke v2 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 47: `Harnessimp: set obj juke v3 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 48: `Harnessimp: set obj juke v4 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 49: `step 48`

Passes: stock 48, port 48 (ran 48).

No output.

### Step 50: `Bopper: play nosuchsong`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
That song isn't available.

<<20>>
```

</details>

### Step 51: `Bopper: play bul`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 52: `Bopper: play camarillo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 53: `Bopper: play c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 54: `Bopper: play b`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 55: `Bopper: play bullet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
The jukebox is full up right now.

<<20>>
```

</details>

### Step 56: `Harnessimp: stat obj juke`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name(s): juke box music
Vnum: 3200  Format: new  Type: jukebox  Resets: 15
Short description: the juke
Long description: A neon-lit juke box sits in the corner of the bar.
Wear bits: none
Extra bits: none
Number: 1/1  Weight: 0/0/0 (10th pounds)
Level: 0  Cost: 0  Condition: 0  Timer: 0
In room: 3001  In object: (none)  Carried by: (none)  Wear_loc: -1
Values: -1 0 1 1 0

<<20>>
```

</details>

### Step 57: `step 96`

Passes: stock 96, port 96 (ran 96).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text

The juke starts playing U2, Bullet the Blue Sky.

<<20>>
The juke bops: 'In the howling wind comes a stinging rain'

<<20>>
The juke bops: 'See it driving nails into souls on the tree of pain'

<<20>>
The juke bops: '>From the firefly, a red orange glow'

<<20>>
```

</details>

#### Bopper

Same on both (13 lines).

<details><summary>output</summary>

```text

The juke starts playing U2, Bullet the Blue Sky.

<<24>>
The juke bops: 'In the howling wind comes a stinging rain'

<<24>>
The juke bops: 'See it driving nails into souls on the tree of pain'

<<24>>
The juke bops: '>From the firefly, a red orange glow'

<<24>>
```

</details>

### Step 58: `Harnessimp: set obj juke v0 99`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 59: `step 72`

Passes: stock 72, port 72 (ran 72).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The juke starts playing Frank Zappa, Camarillo Brillo.

<<20>>
The juke bops: 'She had that Camarillo brillo'

<<20>>
```

</details>

#### Bopper

Same on both (7 lines).

<details><summary>output</summary>

```text

The juke starts playing Frank Zappa, Camarillo Brillo.

<<24>>
The juke bops: 'She had that Camarillo brillo'

<<24>>
```

</details>

### Step 60: `Harnessimp: stat obj juke`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name(s): juke box music
Vnum: 3200  Format: new  Type: jukebox  Resets: 15
Short description: the juke
Long description: A neon-lit juke box sits in the corner of the bar.
Wear bits: none
Extra bits: none
Number: 1/1  Weight: 0/0/0 (10th pounds)
Level: 0  Cost: 0  Condition: 0  Timer: 0
In room: 3001  In object: (none)  Carried by: (none)  Wear_loc: -1
Values: 1 1 1 0 -1
The juke bops: 'Flamin' out along her head,'

<<20>>
```

</details>

#### Bopper

Same on both (4 lines).

<details><summary>output</summary>

```text

The juke bops: 'Flamin' out along her head,'

<<24>>
```

</details>

### Step 61: `Harnessimp: set obj juke v0 99`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 62: `step 72`

Passes: stock 72, port 72 (ran 72).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The juke bops: 'And carried on without a comma'

<<20>>
The juke bops: 'That she was someone I should know'

<<20>>
```

</details>

#### Bopper

Same on both (7 lines).

<details><summary>output</summary>

```text

The juke bops: 'And carried on without a comma'

<<24>>
The juke bops: 'That she was someone I should know'

<<24>>
```

</details>

### Step 63: `Bopper: play bullet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<28>>
```

</details>

### Step 64: `Harnessimp: stat obj juke`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name(s): juke box music
Vnum: 3200  Format: new  Type: jukebox  Resets: 15
Short description: the juke
Long description: A neon-lit juke box sits in the corner of the bar.
Wear bits: none
Extra bits: none
Number: 1/1  Weight: 0/0/0 (10th pounds)
Level: 0  Cost: 0  Condition: 0  Timer: 0
In room: 3001  In object: (none)  Carried by: (none)  Wear_loc: -1
Values: -1 1 0 0 -1

<<20>>
```

</details>

### Step 65: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1756, port 1756.
RNG trace: 1756 draws in 1453 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 66: `Harnessimp: rngseed 174004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 174004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 67: `Harnessimp: set obj juke wear 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 68: `Bopper: get juke`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Bopper gets the juke.

<<20>>
```

</details>

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
You get the juke.

<<28>>
```

</details>

### Step 69: `step 48`

Passes: stock 48, port 48 (ran 48).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The juke starts playing Frank Zappa, Camarillo Brillo.

<<20>>
The juke bops: 'She had that Camarillo brillo'

<<20>>
```

</details>

#### Bopper

Same on both (7 lines).

<details><summary>output</summary>

```text

The juke starts playing Frank Zappa, Camarillo Brillo.

<<28>>
The juke bops: 'She had that Camarillo brillo'

<<28>>
```

</details>

### Step 70: `Bopper: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Bopper leaves north.

<<20>>
```

</details>

#### Bopper

Same on both (10 lines).

<details><summary>output</summary>

```text
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.

<<28>>
```

</details>

### Step 71: `Bopper: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Bopper

Same on both (2 lines).

<details><summary>output</summary>

```text

<<28>>
```

</details>

### Step 72: `step 48`

Passes: stock 48, port 48 (ran 48).

#### Bopper

Same on both (11 lines).

<details><summary>output</summary>

```text

The juke bops: 'Flamin' out along her head,'

<<28>>
The healer utters the words 'judicandus dies'.
You feel better!

<<42>>
The juke bops: 'I mean her Mendocino bean-o'

<<42>>
```

</details>

### Step 73: `Bopper: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Bopper has arrived.

<<20>>
```

</details>

#### Bopper

Same on both (13 lines).

<details><summary>output</summary>

```text
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<42>>
```

</details>

### Step 74: `Bopper: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Bopper

Same on both (2 lines).

<details><summary>output</summary>

```text

<<42>>
```

</details>

### Step 75: `Harnessimp: load obj 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Bopper

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<42>>
```

</details>

### Step 76: `Harnessimp: give bag Bopper`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bag to Bopper.

<<20>>
```

</details>

#### Bopper

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bag.

<<42>>
```

</details>

### Step 77: `Bopper: put juke bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Bopper puts the juke in a bag.

<<20>>
```

</details>

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
You put the juke in a bag.

<<42>>
```

</details>

### Step 78: `step 72`

Passes: stock 72, port 72 (ran 72).

No output.

### Step 79: `Bopper: get juke bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Bopper gets the juke from a bag.

<<20>>
```

</details>

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
You get the juke from a bag.

<<42>>
```

</details>

### Step 80: `Bopper: drop juke`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Bopper drops the juke.

<<20>>
```

</details>

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the juke.

<<42>>
```

</details>

### Step 81: `step 48`

Passes: stock 48, port 48 (ran 48).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The juke bops: 'By where some bugs had made it red'

<<20>>
The juke bops: 'She ruled the Toads of the Short Forest'

<<20>>
```

</details>

#### Bopper

Same on both (7 lines).

<details><summary>output</summary>

```text

The juke bops: 'By where some bugs had made it red'

<<42>>
The juke bops: 'She ruled the Toads of the Short Forest'

<<42>>
```

</details>

### Step 82: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1248, port 1248.
RNG trace: 1248 draws in 1056 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 83: `Harnessimp: rngseed 174005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 174005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 84: `Harnessimp: load obj 3200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Bopper

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the juke!

<<42>>
```

</details>

### Step 85: `Bopper: play camarillo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<42>>
```

</details>

### Step 86: `step 96`

Passes: stock 96, port 96 (ran 96).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text

The juke starts playing Frank Zappa, Camarillo Brillo.
The juke bops: 'And every newt in Idaho'

<<20>>
The juke bops: 'She had that Camarillo brillo'
The juke bops: 'And every cricket who had chorused'

<<20>>
The juke bops: 'Flamin' out along her head,'
The juke bops: 'By the bush in Buffalo'

<<20>>
The juke bops: 'I mean her Mendocino bean-o'
The juke bops: 'She said she was a Magic Mama'

<<20>>
```

</details>

#### Bopper

Same on both (17 lines).

<details><summary>output</summary>

```text

The juke starts playing Frank Zappa, Camarillo Brillo.
The juke bops: 'And every newt in Idaho'

<<46>>
The juke bops: 'She had that Camarillo brillo'
The juke bops: 'And every cricket who had chorused'

<<46>>
The juke bops: 'Flamin' out along her head,'
The juke bops: 'By the bush in Buffalo'

<<46>>
The juke bops: 'I mean her Mendocino bean-o'
The juke bops: 'She said she was a Magic Mama'

<<46>>
```

</details>

### Step 87: `Harnessimp: stat obj juke`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name(s): juke box music
Vnum: 3200  Format: new  Type: jukebox  Resets: 15
Short description: the juke
Long description: A neon-lit juke box sits in the corner of the bar.
Wear bits: none
Extra bits: none
Number: 1/1  Weight: 0/0/0 (10th pounds)
Level: 0  Cost: 0  Condition: 0  Timer: 0
In room: 3001  In object: (none)  Carried by: (none)  Wear_loc: -1
Values: 3 1 -1 -1 -1

<<20>>
```

</details>

### Step 88: `Harnessimp: stat obj 2.juke`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name(s): juke box music
Vnum: 3200  Format: new  Type: jukebox  Resets: 15
Short description: the juke
Long description: A neon-lit juke box sits in the corner of the bar.
Wear bits: take
Extra bits: none
Number: 1/1  Weight: 0/0/0 (10th pounds)
Level: 0  Cost: 0  Condition: 0  Timer: 0
In room: 3001  In object: (none)  Carried by: (none)  Wear_loc: -1
Values: 9 1 0 0 -1
The juke bops: 'By where some bugs had made it red'
The juke bops: 'And she could throw a mean Tarot'

<<20>>
```

</details>

#### Bopper

Same on both (5 lines).

<details><summary>output</summary>

```text

The juke bops: 'By where some bugs had made it red'
The juke bops: 'And she could throw a mean Tarot'

<<46>>
```

</details>

### Step 89: `Harnessimp: set obj juke v0 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 90: `Harnessimp: set obj juke v1 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 91: `Harnessimp: set obj juke v2 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 92: `Harnessimp: set obj juke v3 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 93: `Harnessimp: set obj juke v4 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 94: `Harnessimp: set obj 2.juke v0 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 95: `Harnessimp: set obj 2.juke v1 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 96: `Harnessimp: set obj 2.juke v2 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 97: `Harnessimp: set obj 2.juke v3 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 98: `Harnessimp: set obj 2.juke v4 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 99: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 640, port 640.
RNG trace: 640 draws in 542 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 100: `Harnessimp: rngseed 174006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 174006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 101: `Muted: music`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Muted

Same on both (3 lines).

<details><summary>output</summary>

```text
Music channel is now OFF.

<<20>>
```

</details>

### Step 102: `Hushed: quiet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hushed

Same on both (3 lines).

<details><summary>output</summary>

```text
From now on, you will only hear says and emotes.

<<20>>
```

</details>

### Step 103: `Harnessimp: play loud bullet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 104: `step 72`

Passes: stock 72, port 72 (ran 72).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

Music: U2, Bullet the Blue Sky

<<20>>
Music: 'In the howling wind comes a stinging rain'

<<20>>
Music: 'See it driving nails into souls on the tree of pain'

<<20>>
```

</details>

#### Bopper

Same on both (10 lines).

<details><summary>output</summary>

```text

Music: U2, Bullet the Blue Sky

<<46>>
Music: 'In the howling wind comes a stinging rain'

<<46>>
Music: 'See it driving nails into souls on the tree of pain'

<<46>>
```

</details>

#### Listener

Same on both (10 lines).

<details><summary>output</summary>

```text

Music: U2, Bullet the Blue Sky

<<20>>
Music: 'In the howling wind comes a stinging rain'

<<20>>
Music: 'See it driving nails into souls on the tree of pain'

<<20>>
```

</details>

### Step 105: `Harnessimp: play loud c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 106: `Harnessimp: play loud c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 107: `Harnessimp: play loud c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 108: `Harnessimp: play loud c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 109: `Harnessimp: play loud c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 110: `Harnessimp: play loud c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 111: `Harnessimp: play loud c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 112: `Harnessimp: play loud c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Coming right up.

<<20>>
```

</details>

### Step 113: `Harnessimp: play loud c`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Coming right up.
Music: '>From the firefly, a red orange glow'

<<20>>
```

</details>

#### Bopper

Same on both (4 lines).

<details><summary>output</summary>

```text

Music: '>From the firefly, a red orange glow'

<<46>>
```

</details>

#### Listener

Same on both (4 lines).

<details><summary>output</summary>

```text

Music: '>From the firefly, a red orange glow'

<<20>>
```

</details>

### Step 114: `Harnessimp: play loud bullet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The jukebox is full up right now.

<<20>>
```

</details>

### Step 115: `Bopper: play loud bullet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>The jukebox is full up right now.

&lt;&lt;46&gt;&gt;</pre></td><td><pre>Only immortals can play music to the whole realm.

&lt;&lt;46&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 115.1 (changed) allowed: PORT-DESIGN. Owner-approved deliberate differences: "`play loud` is immortal-only." Stock music.c do_play 290-306 lets a mortal queue a global song; here the global queue is full, or no song is named. @@
-The jukebox is full up right now.
+Only immortals can play music to the whole realm.
```

### Step 116: `Bopper: play loud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Bopper

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>Play what?

&lt;&lt;46&gt;&gt;</pre></td><td><pre>Only immortals can play music to the whole realm.

&lt;&lt;46&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 116.1 (changed) allowed: PORT-DESIGN. Owner-approved deliberate differences: "`play loud` is immortal-only." Stock music.c do_play 290-306 lets a mortal queue a global song; here the global queue is full, or no song is named. @@
-Play what?
+Only immortals can play music to the whole realm.
```

### Step 117: `step 96`

Passes: stock 96, port 96 (ran 96).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'See the face of fear running scared in the valley below'

<<20>>
Music: 'Bullet the blue sky'

<<20>>
Music: 'Bullet the blue'

<<20>>
Music: 'In the locust wind comes a rattle and hum'

<<20>>
```

</details>

#### Bopper

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'See the face of fear running scared in the valley below'

<<46>>
Music: 'Bullet the blue sky'

<<50>>
Music: 'Bullet the blue'

<<50>>
Music: 'In the locust wind comes a rattle and hum'

<<50>>
```

</details>

#### Listener

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'See the face of fear running scared in the valley below'

<<20>>
Music: 'Bullet the blue sky'

<<20>>
Music: 'Bullet the blue'

<<20>>
Music: 'In the locust wind comes a rattle and hum'

<<20>>
```

</details>

### Step 118: `Listener: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Listener

Same on both (15 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          ON
shouts         ON
tells          ON
quiet mode     OFF
Scroll buffering is off.
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 119: `Muted: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Muted

Same on both (15 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         ON
auction        ON
music          OFF
Q/A            ON
Quote          ON
grats          ON
shouts         ON
tells          ON
quiet mode     OFF
Scroll buffering is off.
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 120: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1100, port 1100.
RNG trace: 1100 draws in 953 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 121: `Harnessimp: rngseed 174007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 174007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 122: `step 96`

Passes: stock 96, port 96 (ran 96).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'Jacob wrestled the angel and the angel was overcome'

<<20>>
Music: 'Plant a demon seed, you raise a flower of fire'

<<20>>
Music: 'See them burning crosses, see the flames, higher and higher'

<<20>>
Music: 'Bullet the blue sky'

<<20>>
```

</details>

#### Bopper

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'Jacob wrestled the angel and the angel was overcome'

<<50>>
Music: 'Plant a demon seed, you raise a flower of fire'

<<50>>
Music: 'See them burning crosses, see the flames, higher and higher'

<<50>>
Music: 'Bullet the blue sky'

<<50>>
```

</details>

#### Listener

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'Jacob wrestled the angel and the angel was overcome'

<<20>>
Music: 'Plant a demon seed, you raise a flower of fire'

<<20>>
Music: 'See them burning crosses, see the flames, higher and higher'

<<20>>
Music: 'Bullet the blue sky'

<<20>>
```

</details>

### Step 123: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 587, port 587.
RNG trace: 587 draws in 491 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 124: `step 96`

Passes: stock 96, port 96 (ran 96).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'Bullet the blue'

<<20>>
Music: 'Suit and tie comes up to me'

<<20>>
Music: 'His face red'

<<20>>
Music: 'Like a rose on a thorn bush'

<<20>>
```

</details>

#### Bopper

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'Bullet the blue'

<<50>>
Music: 'Suit and tie comes up to me'

<<50>>
Music: 'His face red'

<<50>>
Music: 'Like a rose on a thorn bush'

<<54>>
```

</details>

#### Listener

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'Bullet the blue'

<<20>>
Music: 'Suit and tie comes up to me'

<<20>>
Music: 'His face red'

<<20>>
Music: 'Like a rose on a thorn bush'

<<20>>
```

</details>

### Step 125: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1167, port 1167.
RNG trace: 580 draws in 488 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 126: `step 96`

Passes: stock 96, port 96 (ran 96).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'Like all the colours of a royal flush'

<<20>>
Music: 'And he's peeling off those dollar bills'

<<20>>
Music: 'Slapping them down, one hundred, two hundred,'

<<20>>
Music: 'And I can see the fighter planes'

<<20>>
```

</details>

#### Bopper

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'Like all the colours of a royal flush'

<<54>>
Music: 'And he's peeling off those dollar bills'

<<54>>
Music: 'Slapping them down, one hundred, two hundred,'

<<54>>
Music: 'And I can see the fighter planes'

<<54>>
```

</details>

#### Listener

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'Like all the colours of a royal flush'

<<20>>
Music: 'And he's peeling off those dollar bills'

<<20>>
Music: 'Slapping them down, one hundred, two hundred,'

<<20>>
Music: 'And I can see the fighter planes'

<<20>>
```

</details>

### Step 127: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1745, port 1745.
RNG trace: 578 draws in 496 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 128: `step 96`

Passes: stock 96, port 96 (ran 96).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'And I can see the fighter planes'

<<20>>
Music: 'Across the mud huts as the children sleep'

<<20>>
Music: 'Through the alleys of a quit city street'

<<20>>
Music: 'Up the staircase to the first floor'

<<20>>
```

</details>

#### Bopper

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'And I can see the fighter planes'

<<54>>
Music: 'Across the mud huts as the children sleep'

<<54>>
Music: 'Through the alleys of a quit city street'

<<54>>
Music: 'Up the staircase to the first floor'

<<54>>
```

</details>

#### Listener

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'And I can see the fighter planes'

<<20>>
Music: 'Across the mud huts as the children sleep'

<<20>>
Music: 'Through the alleys of a quit city street'

<<20>>
Music: 'Up the staircase to the first floor'

<<20>>
```

</details>

### Step 129: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2323, port 2323.
RNG trace: 578 draws in 486 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 130: `step 96`

Passes: stock 96, port 96 (ran 96).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'We turn the key and slowly unlock the door'

<<20>>
Music: 'A man breathes deep into a saxophone'

<<20>>
Music: 'Through the walls we hear the city groan'

<<20>>
Music: 'Outside is America'

<<20>>
```

</details>

#### Bopper

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'We turn the key and slowly unlock the door'

<<54>>
Music: 'A man breathes deep into a saxophone'

<<58>>
Music: 'Through the walls we hear the city groan'

<<58>>
Music: 'Outside is America'

<<58>>
```

</details>

#### Listener

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'We turn the key and slowly unlock the door'

<<20>>
Music: 'A man breathes deep into a saxophone'

<<20>>
Music: 'Through the walls we hear the city groan'

<<20>>
Music: 'Outside is America'

<<20>>
```

</details>

### Step 131: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2917, port 2917.
RNG trace: 594 draws in 496 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 132: `step 96`

Passes: stock 96, port 96 (ran 96).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

Music: 'Outside is America'

<<20>>
Music: Frank Zappa, Camarillo Brillo

<<20>>
Music: 'She had that Camarillo brillo'

<<20>>
```

</details>

#### Bopper

Same on both (10 lines).

<details><summary>output</summary>

```text

Music: 'Outside is America'

<<58>>
Music: Frank Zappa, Camarillo Brillo

<<58>>
Music: 'She had that Camarillo brillo'

<<58>>
```

</details>

#### Listener

Same on both (10 lines).

<details><summary>output</summary>

```text

Music: 'Outside is America'

<<20>>
Music: Frank Zappa, Camarillo Brillo

<<20>>
Music: 'She had that Camarillo brillo'

<<20>>
```

</details>

### Step 133: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3502, port 3502.
RNG trace: 585 draws in 498 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 134: `step 96`

Passes: stock 96, port 96 (ran 96).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'Flamin' out along her head,'

<<20>>
Music: 'I mean her Mendocino bean-o'

<<20>>
Music: 'By where some bugs had made it red'

<<20>>
Music: 'She ruled the Toads of the Short Forest'

<<20>>
```

</details>

#### Bopper

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'Flamin' out along her head,'

<<58>>
Music: 'I mean her Mendocino bean-o'

<<58>>
Music: 'By where some bugs had made it red'

<<58>>
Music: 'She ruled the Toads of the Short Forest'

<<59>>
```

</details>

#### Listener

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'Flamin' out along her head,'

<<20>>
Music: 'I mean her Mendocino bean-o'

<<20>>
Music: 'By where some bugs had made it red'

<<20>>
Music: 'She ruled the Toads of the Short Forest'

<<20>>
```

</details>

### Step 135: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4092, port 4092.
RNG trace: 590 draws in 503 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 136: `step 96`

Passes: stock 96, port 96 (ran 96).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'And every newt in Idaho'

<<20>>
Music: 'And every cricket who had chorused'

<<20>>
Music: 'By the bush in Buffalo'

<<20>>
Music: 'She said she was a Magic Mama'

<<20>>
```

</details>

#### Bopper

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'And every newt in Idaho'

<<59>>
Music: 'And every cricket who had chorused'

<<59>>
Music: 'By the bush in Buffalo'

<<59>>
Music: 'She said she was a Magic Mama'

<<59>>
```

</details>

#### Listener

Same on both (13 lines).

<details><summary>output</summary>

```text

Music: 'And every newt in Idaho'

<<20>>
Music: 'And every cricket who had chorused'

<<20>>
Music: 'By the bush in Buffalo'

<<20>>
Music: 'She said she was a Magic Mama'

<<20>>
```

</details>

### Step 137: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4667, port 4667.
RNG trace: 575 draws in 496 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 138: `final drain`

Passes: stock 480, port 480 (ran 480).
RNG trace: 2953 draws in 2556 lines on both, the same.
The drain stopped at its cap of 480 passes with output still arriving.

#### Harnessimp

Same on both (61 lines).

<details><summary>output</summary>

```text

Music: 'And she could throw a mean Tarot'

<<20>>
Music: 'And carried on without a comma'

<<20>>
Music: 'That she was someone I should know'

<<20>>
Music: 'She had a snake for a pet'

<<20>>
Music: 'And an Amulet'

<<20>>
Music: 'And she was breeding a dwarf'

<<20>>
Music: 'But she wasn't done yet'

<<20>>
Music: 'She had gray-green skin'

<<20>>
Music: 'A doll with a pin'

<<20>>
Music: 'I told her she was awright'

<<20>>
Music: 'But I couldn't come in'

<<20>>
Music: 'And so she wandered through the door-way'

<<20>>
Music: 'Just like a shadow from the tomb'

<<20>>
Music: 'She said her stereo was four-way'

<<20>>
Music: 'An' I'd just love it in her room'

<<20>>
Music: 'Well, I was born to have adventure'

<<20>>
Music: 'So I just followed up the steps'

<<20>>
Music: 'Right past her fuming incense stencher'

<<20>>
Music: 'To where she hung her castanets'

<<20>>
Music: 'She stripped away her rancid poncho'

<<20>>
```

</details>

#### Bopper

Same on both (61 lines).

<details><summary>output</summary>

```text

Music: 'And she could throw a mean Tarot'

<<59>>
Music: 'And carried on without a comma'

<<59>>
Music: 'That she was someone I should know'

<<59>>
Music: 'She had a snake for a pet'

<<59>>
Music: 'And an Amulet'

<<59>>
Music: 'And she was breeding a dwarf'

<<59>>
Music: 'But she wasn't done yet'

<<59>>
Music: 'She had gray-green skin'

<<59>>
Music: 'A doll with a pin'

<<59>>
Music: 'I told her she was awright'

<<59>>
Music: 'But I couldn't come in'

<<59>>
Music: 'And so she wandered through the door-way'

<<59>>
Music: 'Just like a shadow from the tomb'

<<59>>
Music: 'She said her stereo was four-way'

<<59>>
Music: 'An' I'd just love it in her room'

<<59>>
Music: 'Well, I was born to have adventure'

<<59>>
Music: 'So I just followed up the steps'

<<59>>
Music: 'Right past her fuming incense stencher'

<<59>>
Music: 'To where she hung her castanets'

<<59>>
Music: 'She stripped away her rancid poncho'

<<59>>
```

</details>

#### Listener

Same on both (61 lines).

<details><summary>output</summary>

```text

Music: 'And she could throw a mean Tarot'

<<20>>
Music: 'And carried on without a comma'

<<20>>
Music: 'That she was someone I should know'

<<20>>
Music: 'She had a snake for a pet'

<<20>>
Music: 'And an Amulet'

<<20>>
Music: 'And she was breeding a dwarf'

<<20>>
Music: 'But she wasn't done yet'

<<20>>
Music: 'She had gray-green skin'

<<20>>
Music: 'A doll with a pin'

<<20>>
Music: 'I told her she was awright'

<<20>>
Music: 'But I couldn't come in'

<<20>>
Music: 'And so she wandered through the door-way'

<<20>>
Music: 'Just like a shadow from the tomb'

<<20>>
Music: 'She said her stereo was four-way'

<<20>>
Music: 'An' I'd just love it in her room'

<<20>>
Music: 'Well, I was born to have adventure'

<<20>>
Music: 'So I just followed up the steps'

<<20>>
Music: 'Right past her fuming incense stencher'

<<20>>
Music: 'To where she hung her castanets'

<<20>>
Music: 'She stripped away her rancid poncho'

<<20>>
```

</details>

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
