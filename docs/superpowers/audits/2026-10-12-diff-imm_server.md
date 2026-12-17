# Differential run: `imm_server`

| | |
|---|---|
| Scenario | `imm_server` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3ccafcb |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8, 10, 12 |
| Steps | 79, 132 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 2000 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | login Lowgod | 13 / 13 |  | telnet |
| 9 | Lowgod: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Mortal | 13 / 13 |  | telnet |
| 11 | Mortal: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | login Farer | 13 / 13 |  | telnet |
| 13 | Farer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Farer: down | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Farer: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 16 | Harnessimp: advance lowgod 58 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Lowgod: wiznet on | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Lowgod: wiznet secure | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: wiznet on | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: wiznet secure | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 279 / 279 | same |
| 22 | Harnessimp: rngseed 2001 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: wizlock | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: wizlock | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: newlock | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: newlock | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Lowgod: newlock | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Lowgod: newlock | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 89 / 89 | same |
| 30 | Harnessimp: rngseed 2002 | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: ban | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: allow | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: allow nosuchsite.com | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: ban badsite.com | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: ban newbie.org newbies | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: ban permit.net permit | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: ban abbrev.net n | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: ban bogus.net bogustype | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: ban *.prefix.com | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: ban suffix.* | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: ban *middle* | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: ban * | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: ban ** | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: ban badsite.com newbies | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: permban forever.com | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: permban *.always.org all | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: ban | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Lowgod: ban badsite.com | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Lowgod: allow forever.com | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Lowgod: ban lowsite.com | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Lowgod: ban | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: allow lowsite.com | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: allow badsite.com | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: allow BADSITE.COM | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: allow *.prefix.com | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: allow prefix.com | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: allow forever.com | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: ban | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Lowgod: permban nolevel.com | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 180 / 180 | same |
| 61 | Harnessimp: rngseed 2003 | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: log all | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Mortal: look | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Mortal: say Logged. | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: log mortal | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: log all | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Mortal: say Logged by name. | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: log mortal | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Mortal: say Not logged. | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 71 | Harnessimp: rngseed 2004 | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: reboo | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: shutdow | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Lowgod: shutdown | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Lowgod: reboot | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: snoop mortal | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 82 / 82 | same |
| 78 | Harnessimp: shutdown | 1 (closed) / 1 (closed) |  | same |
| 79 | final trace check | 0 / 0 |  | same |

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

### Step 6: `Harnessimp: rngseed 2000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 2000.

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

### Step 8: `login Lowgod`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Lowgod: stock WILL ECHO after 'Give me a password for Lowgod: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Lowgod: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Lowgod has entered the game.

<<20>>
```

</details>

#### Lowgod

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Lowgod (Y/N)? New character.
Give me a password for Lowgod:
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

### Step 9: `Lowgod: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `login Mortal`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Mortal: stock WILL ECHO after 'Give me a password for Mortal: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Mortal: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Mortal has entered the game.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Mortal has entered the game.

<<20>>
```

</details>

#### Mortal

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Mortal (Y/N)? New character.
Give me a password for Mortal:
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
Lowgod the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 11: `Mortal: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Mortal

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `login Farer`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Farer: stock WILL ECHO after 'Give me a password for Farer: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Farer: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer has entered the game.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer has entered the game.

<<20>>
```

</details>

#### Mortal

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer has entered the game.

<<20>>
```

</details>

#### Farer

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Farer (Y/N)? New character.
Give me a password for Farer:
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
Mortal the Swordpupil is here.
Lowgod the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 13: `Farer: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 14: `Farer: down`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer leaves down.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer leaves down.

<<20>>
```

</details>

#### Mortal

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer leaves down.

<<20>>
```

</details>

#### Farer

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

### Step 15: `Farer: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Farer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 16: `Harnessimp: advance lowgod 58`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 58.

<<20>>
```

</details>

### Step 17: `Lowgod: wiznet on`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Welcome to Wiznet!

<<20>>
```

</details>

### Step 18: `Lowgod: wiznet secure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
No such option.

<<20>>
```

</details>

### Step 19: `Harnessimp: wiznet on`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Welcome to Wiznet!

<<20>>
```

</details>

### Step 20: `Harnessimp: wiznet secure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see secure on wiznet.

<<20>>
```

</details>

### Step 21: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 279, port 279.
RNG trace: 279 draws in 221 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 22: `Harnessimp: rngseed 2001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 2001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 23: `Harnessimp: wizlock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Game wizlocked.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has wizlocked the game.

<<20>>
```

</details>

### Step 24: `Harnessimp: wizlock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Game un-wizlocked.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp removes wizlock.

<<20>>
```

</details>

### Step 25: `Harnessimp: newlock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
New characters have been locked out.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp locks out new characters.

<<20>>
```

</details>

### Step 26: `Harnessimp: newlock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Newlock removed.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp allows new characters back in.

<<20>>
```

</details>

### Step 27: `Lowgod: newlock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Log Lowgod: newlock
Lowgod locks out new characters.

<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
New characters have been locked out.

<<20>>
```

</details>

### Step 28: `Lowgod: newlock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Lowgod: newlock
Lowgod allows new characters back in.

<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Newlock removed.

<<20>>
```

</details>

### Step 29: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 89, port 89.
RNG trace: 89 draws in 75 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 30: `Harnessimp: rngseed 2002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 2002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 31: `Harnessimp: ban`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No sites banned at this time.

<<20>>
```

</details>

### Step 32: `Harnessimp: allow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Remove which site from the ban list?

<<20>>
```

</details>

### Step 33: `Harnessimp: allow nosuchsite.com`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Site is not banned.

<<20>>
```

</details>

### Step 34: `Harnessimp: ban badsite.com`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
badsite.com has been banned.

<<20>>
```

</details>

### Step 35: `Harnessimp: ban newbie.org newbies`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
newbie.org has been banned.

<<20>>
```

</details>

### Step 36: `Harnessimp: ban permit.net permit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
permit.net has been banned.

<<20>>
```

</details>

### Step 37: `Harnessimp: ban abbrev.net n`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
abbrev.net has been banned.

<<20>>
```

</details>

### Step 38: `Harnessimp: ban bogus.net bogustype`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Acceptable ban types are all, newbies, and permit.

<<20>>
```

</details>

### Step 39: `Harnessimp: ban *.prefix.com`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
.prefix.com has been banned.

<<20>>
```

</details>

### Step 40: `Harnessimp: ban suffix.*`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
suffix. has been banned.

<<20>>
```

</details>

### Step 41: `Harnessimp: ban *middle*`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
middle has been banned.

<<20>>
```

</details>

### Step 42: `Harnessimp: ban *`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You have to ban SOMETHING.

<<20>>
```

</details>

### Step 43: `Harnessimp: ban **`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You have to ban SOMETHING.

<<20>>
```

</details>

### Step 44: `Harnessimp: ban badsite.com newbies`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
badsite.com has been banned.

<<20>>
```

</details>

### Step 45: `Harnessimp: permban forever.com`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
forever.com has been banned.

<<20>>
```

</details>

### Step 46: `Harnessimp: permban *.always.org all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
.always.org has been banned.

<<20>>
```

</details>

### Step 47: `Harnessimp: ban`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Banned sites  level  type     status
*.always.org    60   all      perm
forever.com     60   all      perm
badsite.com     60   newbies  temp
*middle*        60   all      temp
suffix.*        60   all      temp
*.prefix.com    60   all      temp
abbrev.net      60   newbies  temp
permit.net      60   permit   temp
newbie.org      60   newbies  temp

<<20>>
```

</details>

### Step 48: `Lowgod: ban badsite.com`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Log Lowgod: ban badsite.com

<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
That ban was set by a higher power.

<<20>>
```

</details>

### Step 49: `Lowgod: allow forever.com`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Lowgod: allow forever.com

<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not powerful enough to lift that ban.

<<20>>
```

</details>

### Step 50: `Lowgod: ban lowsite.com`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Lowgod: ban lowsite.com

<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
lowsite.com has been banned.

<<20>>
```

</details>

### Step 51: `Lowgod: ban`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Log Lowgod: ban

<<20>>
```

</details>

#### Lowgod

Same on both (13 lines).

<details><summary>output</summary>

```text
Banned sites  level  type     status
lowsite.com     58   all      temp
*.always.org    60   all      perm
forever.com     60   all      perm
badsite.com     60   newbies  temp
*middle*        60   all      temp
suffix.*        60   all      temp
*.prefix.com    60   all      temp
abbrev.net      60   newbies  temp
permit.net      60   permit   temp
newbie.org      60   newbies  temp

<<20>>
```

</details>

### Step 52: `Harnessimp: allow lowsite.com`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ban on lowsite.com lifted.

<<20>>
```

</details>

### Step 53: `Harnessimp: allow badsite.com`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ban on badsite.com lifted.

<<20>>
```

</details>

### Step 54: `Harnessimp: allow BADSITE.COM`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Site is not banned.

<<20>>
```

</details>

### Step 55: `Harnessimp: allow *.prefix.com`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Site is not banned.

<<20>>
```

</details>

### Step 56: `Harnessimp: allow prefix.com`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Site is not banned.

<<20>>
```

</details>

### Step 57: `Harnessimp: allow forever.com`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ban on forever.com lifted.

<<20>>
```

</details>

### Step 58: `Harnessimp: ban`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Banned sites  level  type     status
*.always.org    60   all      perm
*middle*        60   all      temp
suffix.*        60   all      temp
*.prefix.com    60   all      temp
abbrev.net      60   newbies  temp
permit.net      60   permit   temp
newbie.org      60   newbies  temp

<<20>>
```

</details>

### Step 59: `Lowgod: permban nolevel.com`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<20>>
```

</details>

### Step 60: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 180, port 180.
RNG trace: 180 draws in 150 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 61: `Harnessimp: rngseed 2003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 2003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 62: `Harnessimp: log all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Log ALL on.

<<20>>
```

</details>

### Step 63: `Mortal: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Log Mortal: look

<<20>>
```

</details>

#### Mortal

Same on both (10 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Lowgod the Supreme Master of War is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 64: `Mortal: say Logged.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Log Mortal: say Logged.
Mortal says 'Logged.'

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Mortal says 'Logged.'

<<20>>
```

</details>

#### Mortal

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Logged.'

<<20>>
```

</details>

### Step 65: `Harnessimp: log mortal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
LOG set.

<<20>>
```

</details>

### Step 66: `Harnessimp: log all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Log ALL off.

<<20>>
```

</details>

### Step 67: `Mortal: say Logged by name.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Log Mortal: say Logged by name.
Mortal says 'Logged by name.'

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Mortal says 'Logged by name.'

<<20>>
```

</details>

#### Mortal

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Logged by name.'

<<20>>
```

</details>

### Step 68: `Harnessimp: log mortal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
LOG removed.

<<20>>
```

</details>

### Step 69: `Mortal: say Not logged.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Mortal says 'Not logged.'

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Mortal says 'Not logged.'

<<20>>
```

</details>

#### Mortal

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Not logged.'

<<20>>
```

</details>

### Step 70: `Harnessimp: rngstat`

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

### Step 71: `Harnessimp: rngseed 2004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 2004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 72: `Harnessimp: reboo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
If you want to REBOOT, spell it out.

<<20>>
```

</details>

### Step 73: `Harnessimp: shutdow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
If you want to SHUTDOWN, spell it out.

<<20>>
```

</details>

### Step 74: `Lowgod: shutdown`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<20>>
```

</details>

### Step 75: `Lowgod: reboot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<20>>
```

</details>

### Step 76: `Harnessimp: snoop mortal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 77: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 82, port 82.
RNG trace: 82 draws in 74 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 78: `Harnessimp: shutdown`

Passes: stock 1 (closed), port 1 (closed) (ran 1).
Each server exited by itself: stock 0, port 0.

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
global> Shutdown by Harnessimp.

Mortal>
Shutdown by Harnessimp.

Your victim has left the game.
[connection closed]

```

</details>

#### Lowgod

Same on both (5 lines).

<details><summary>output</summary>

```text

Shutdown by Harnessimp.

[connection closed]

```

</details>

#### Mortal

Same on both (5 lines).

<details><summary>output</summary>

```text

Shutdown by Harnessimp.

[connection closed]

```

</details>

#### Farer

Same on both (5 lines).

<details><summary>output</summary>

```text

Shutdown by Harnessimp.

[connection closed]

```

</details>

### Step 79: `final trace check`

Passes: stock 0, port 0 (ran 0).
RNG trace: 0 draws in 0 lines on both, the same.
The servers ended at step 78 (s.final), so no pass runs. The draws since the last rngcheck are compared.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
