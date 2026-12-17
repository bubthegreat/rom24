# Differential run: `imm_switch`

| | |
|---|---|
| Scenario | `imm_switch` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3ccafcb |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 2 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8, 10, 12, 14 |
| Steps | 121, 342 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 1900 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | login Lowgod | 13 / 13 |  | telnet |
| 9 | Lowgod: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Talker | 13 / 13 |  | telnet |
| 11 | Talker: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | login Hearer | 13 / 13 |  | telnet |
| 13 | Hearer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 14 | login Farer | 13 / 13 |  | telnet |
| 15 | Farer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Farer: down | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Farer: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 18 | Harnessimp: advance lowgod 58 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: advance talker 5 | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: load mob 3702 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: load mob 3703 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: wiznet on | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: wiznet switches | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Lowgod: wiznet on | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Lowgod: wiznet switches | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 393 / 393 | same |
| 27 | Harnessimp: rngseed 1901 | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: switch | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: switch nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: switch harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: switch talker | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Lowgod: switch wimpy | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: switch wimpy | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: switch 2.monster | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: switch talker | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: score | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: who | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: mwhere | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: sockets | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 42 | Talker: who | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Lowgod: mwhere | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Lowgod: sockets | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 45 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 332 / 332 | same |
| 46 | Harnessimp: rngseed 1902 | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: say The monster speaks. | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: emote growls. | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: gossip A gossiping monster. | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Talker: gossip Hello, monster. | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: gossip | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Talker: gossip The body's flag is off now. | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: channels | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: gossip | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: music A monster sings. | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: immtalk A switched god. | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Lowgod: immtalk Gods hear a switched god. | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: yell The monster yells. | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: shout The monster shouts. | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 61 | Talker: shout A shout to the monster. | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Talker: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 63 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 271 / 271 | same |
| 64 | Harnessimp: rngseed 1920 | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: cast armor | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 67 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 88 / 88 | same |
| 68 | Harnessimp: rngseed 1921 | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: cast bless talker | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 71 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 92 / 92 | same |
| 72 | Harnessimp: rngseed 1922 | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: cast 'cure light' hearer | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 75 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 93 / 93 | same |
| 76 | Harnessimp: rngseed 1923 | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: cast 'detect invis' | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 79 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 87 / 87 | same |
| 80 | Harnessimp: rngseed 1924 | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: cast armor | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 83 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 99 / 99 | same |
| 84 | Harnessimp: rngseed 1925 | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: cast bless talker | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 87 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 103 / 103 | same |
| 88 | Harnessimp: rngseed 1926 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: cast 'magic missile' nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 92 | Harnessimp: affects | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: score | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Talker: affects | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 96 | Harnessimp: rngseed 1903 | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: tell talker The monster tells you. | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Talker: reply A reply to the monster. | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Hearer: tell 2.monster A tell to a linked monster. | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: reply The monster replies. | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Farer: tell 2.monster From far away. | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Farer: tell harnessimp Are you there? | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Hearer: tell harnessimp Where did you go? | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Hearer: tell wimpy A tell to Lowgod's body. | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Lowgod: reply Lowgod's body replies. | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: tell wimpy One body to another. | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Lowgod: reply And back. | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: replay | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 110 | Harnessimp: rngseed 1904 | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Lowgod: return | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: replay | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: channels | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Talker: gossip After the return. | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Hearer: tell 2.monster Still there? | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: mwhere | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 93 / 93 | same |
| 121 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 1900`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1900.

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

### Step 10: `login Talker`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Talker: stock WILL ECHO after 'Give me a password for Talker: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Talker: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker has entered the game.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker has entered the game.

<<20>>
```

</details>

#### Talker

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Talker (Y/N)? New character.
Give me a password for Talker:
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

### Step 11: `Talker: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `login Hearer`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Hearer: stock WILL ECHO after 'Give me a password for Hearer: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Hearer: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer has entered the game.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer has entered the game.

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer has entered the game.

<<20>>
```

</details>

#### Hearer

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Hearer (Y/N)? New character.
Give me a password for Hearer:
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
Talker the Swordpupil is here.
Lowgod the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 13: `Hearer: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 14: `login Farer`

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

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer has entered the game.

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer has entered the game.

<<20>>
```

</details>

#### Farer

Same on both (48 lines).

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
Hearer the Swordpupil is here.
Talker the Swordpupil is here.
Lowgod the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 15: `Farer: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 16: `Farer: down`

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

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Farer leaves down.

<<20>>
```

</details>

#### Hearer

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

### Step 17: `Farer: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Farer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 18: `Harnessimp: advance lowgod 58`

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

### Step 19: `Harnessimp: advance talker 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Talker

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 5.

<<20>>
```

</details>

### Step 20: `Harnessimp: load mob 3702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the monster!

<<20>>
```

</details>

### Step 21: `Harnessimp: load mob 3703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the wimpy monster!

<<20>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the wimpy monster!

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the wimpy monster!

<<20>>
```

</details>

### Step 22: `Harnessimp: wiznet on`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Welcome to Wiznet!

<<20>>
```

</details>

### Step 23: `Harnessimp: wiznet switches`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see switches on wiznet.

<<20>>
```

</details>

### Step 24: `Lowgod: wiznet on`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Welcome to Wiznet!

<<20>>
```

</details>

### Step 25: `Lowgod: wiznet switches`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see switches on wiznet.

<<20>>
```

</details>

### Step 26: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 393, port 393.
RNG trace: 393 draws in 319 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 27: `Harnessimp: rngseed 1901`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1901.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 28: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't switched.

<<20>>
```

</details>

### Step 29: `Harnessimp: switch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Switch into whom?

<<20>>
```

</details>

### Step 30: `Harnessimp: switch nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 31: `Harnessimp: switch harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 32: `Harnessimp: switch talker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can only switch into mobiles.

<<20>>
```

</details>

### Step 33: `Lowgod: switch wimpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Lowgod switches into the wimpy monster

<<20>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<8>>
```

</details>

### Step 34: `Harnessimp: switch wimpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Character in use.

<<20>>
```

</details>

### Step 35: `Harnessimp: switch 2.monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<8>>
```

</details>

### Step 36: `Harnessimp: switch talker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already switched.

<<8>>
```

</details>

### Step 37: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Entrance to Mud School [Room 3700]
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
There is a wimpy monster leashed here.
Hearer the Swordpupil is here.
Talker the Soldier is here.
Lowgod the Supreme Master of War is here.
Harnessimp the Swordpupil is here.

<<8>>
```

</details>

### Step 38: `Harnessimp: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
You are monster, level 1, 17 years old (0 hours).
You are trusted at level 60.
Race: school monster  Sex: sexless  Class: mobile
You have 8/8 hit, 100/100 mana, 100/100 movement.
You have 0 practices and 0 training sessions.
You are carrying 0/42 items with weight 0/117 pounds.
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
You have scored 0 exp, and have 0 gold and 12 silver coins.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
Holy Light: off
You are neutral.

<<8>>
```

</details>

### Step 39: `Harnessimp: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Farer the Swordpupil
[ 1  Human War] Hearer the Swordpupil
[ 5  Human War] Talker the Soldier
[58  Human SUP] Lowgod the Supreme Master of War
[60  Human IMP] Harnessimp the Swordpupil

Players found: 5

<<8>>
```

</details>

### Step 40: `Harnessimp: mwhere`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
  1) Farer is in The Temple Of Mota [3001]
  2) Hearer is in Entrance to Mud School [3700]
  3) Talker is in Entrance to Mud School [3700]
  4) Lowgod (in the body of the wimpy monster) is in Entrance to Mud School [3700]
  5) Harnessimp (in the body of the monster) is in Entrance to Mud School [3700]

<<8>>
```

</details>

### Step 41: `Harnessimp: sockets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[ 11  0] Farer@localhost
[ 10  0] Hearer@localhost
[  9  0] Talker@localhost
[  8  0] Lowgod@localhost
[  5  0] Harnessimp@localhost
5 users

&lt;&lt;8&gt;&gt;</pre></td><td><pre>[ 13  0] Farer@127.0.0.1
[ 12  0] Hearer@127.0.0.1
[ 11  0] Talker@127.0.0.1
[ 10  0] Lowgod@127.0.0.1
[  8  0] Harnessimp@127.0.0.1
5 users

&lt;&lt;8&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 41.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[ 11  0] Farer@localhost
-[ 10  0] Hearer@localhost
-[  9  0] Talker@localhost
-[  8  0] Lowgod@localhost
-[  5  0] Harnessimp@localhost
+[ 13  0] Farer@127.0.0.1
+[ 12  0] Hearer@127.0.0.1
+[ 11  0] Talker@127.0.0.1
+[ 10  0] Lowgod@127.0.0.1
+[  8  0] Harnessimp@127.0.0.1
```

### Step 42: `Talker: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (9 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Farer the Swordpupil
[ 1  Human War] Hearer the Swordpupil
[ 5  Human War] Talker the Soldier
[58  Human SUP] Lowgod the Supreme Master of War
[60  Human IMP] Harnessimp the Swordpupil

Players found: 5

<<20>>
```

</details>

### Step 43: `Lowgod: mwhere`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (7 lines).

<details><summary>output</summary>

```text
  1) Farer is in The Temple Of Mota [3001]
  2) Hearer is in Entrance to Mud School [3700]
  3) Talker is in Entrance to Mud School [3700]
  4) Lowgod (in the body of the wimpy monster) is in Entrance to Mud School [3700]
  5) Harnessimp (in the body of the monster) is in Entrance to Mud School [3700]

<<8>>
```

</details>

### Step 44: `Lowgod: sockets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[ 11  0] Farer@localhost
[ 10  0] Hearer@localhost
[  9  0] Talker@localhost
[  8  0] Lowgod@localhost
[  5  0] Harnessimp@localhost
5 users

&lt;&lt;8&gt;&gt;</pre></td><td><pre>[ 13  0] Farer@127.0.0.1
[ 12  0] Hearer@127.0.0.1
[ 11  0] Talker@127.0.0.1
[ 10  0] Lowgod@127.0.0.1
[  8  0] Harnessimp@127.0.0.1
5 users

&lt;&lt;8&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 44.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[ 11  0] Farer@localhost
-[ 10  0] Hearer@localhost
-[  9  0] Talker@localhost
-[  8  0] Lowgod@localhost
-[  5  0] Harnessimp@localhost
+[ 13  0] Farer@127.0.0.1
+[ 12  0] Hearer@127.0.0.1
+[ 11  0] Talker@127.0.0.1
+[ 10  0] Lowgod@127.0.0.1
+[  8  0] Harnessimp@127.0.0.1
```

### Step 45: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 332, port 332.
RNG trace: 332 draws in 274 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<8>>
```

</details>

### Step 46: `Harnessimp: rngseed 1902`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1902.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 47: `Harnessimp: say The monster speaks.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'The monster speaks.'

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster says 'The monster speaks.'

<<8>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster says 'The monster speaks.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster says 'The monster speaks.'

<<20>>
```

</details>

### Step 48: `Harnessimp: emote growls.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The monster growls.

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster growls.

<<8>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster growls.

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster growls.

<<20>>
```

</details>

### Step 49: `Harnessimp: gossip A gossiping monster.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You gossip 'A gossiping monster.'

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster gossips 'A gossiping monster.'

<<8>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster gossips 'A gossiping monster.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster gossips 'A gossiping monster.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster gossips 'A gossiping monster.'

<<20>>
```

</details>

### Step 50: `Talker: gossip Hello, monster.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker gossips 'Hello, monster.'

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'Hello, monster.'

<<8>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You gossip 'Hello, monster.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'Hello, monster.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'Hello, monster.'

<<20>>
```

</details>

### Step 51: `Harnessimp: gossip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Gossip channel is now OFF.

<<8>>
```

</details>

### Step 52: `Talker: gossip The body's flag is off now.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker gossips 'The body's flag is off now.'

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'The body's flag is off now.'

<<8>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You gossip 'The body's flag is off now.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'The body's flag is off now.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'The body's flag is off now.'

<<20>>
```

</details>

### Step 53: `Harnessimp: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
   channel     status
---------------------
gossip         OFF
auction        ON
music          ON
Q/A            ON
Quote          ON
grats          ON
god channel    ON
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>

<<8>>
```

</details>

### Step 54: `Harnessimp: gossip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Gossip channel is now ON.

<<8>>
```

</details>

### Step 55: `Harnessimp: music A monster sings.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You MUSIC: 'A monster sings.'

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster MUSIC: 'A monster sings.'

<<8>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster MUSIC: 'A monster sings.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster MUSIC: 'A monster sings.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster MUSIC: 'A monster sings.'

<<20>>
```

</details>

### Step 56: `Harnessimp: immtalk A switched god.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The monster: A switched god.

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster: A switched god.

<<8>>
```

</details>

### Step 57: `Lowgod: immtalk Gods hear a switched god.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The wimpy monster: Gods hear a switched god.

<<8>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
The wimpy monster: Gods hear a switched god.

<<8>>
```

</details>

### Step 58: `Harnessimp: yell The monster yells.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You yell 'The monster yells.'

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster yells 'The monster yells.'

<<8>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster yells 'The monster yells.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster yells 'The monster yells.'

<<20>>
```

</details>

### Step 59: `Harnessimp: shout The monster shouts.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You shout 'The monster shouts.'

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster shouts 'The monster shouts.'

<<8>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster shouts 'The monster shouts.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster shouts 'The monster shouts.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster shouts 'The monster shouts.'

<<20>>
```

</details>

### Step 60: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 61: `Talker: shout A shout to the monster.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker shouts 'A shout to the monster.'

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'A shout to the monster.'

<<8>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You shout 'A shout to the monster.'

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'A shout to the monster.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker shouts 'A shout to the monster.'

<<20>>
```

</details>

### Step 62: `Talker: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Talker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 63: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 271, port 271.
RNG trace: 271 draws in 232 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<8>>
```

</details>

### Step 64: `Harnessimp: rngseed 1920`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1920.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 65: `Harnessimp: cast armor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You lost your concentration.

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'abrazak'.

<<8>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'abrazak'.

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'abrazak'.

<<20>>
```

</details>

### Step 66: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 67: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 88, port 88.
RNG trace: 88 draws in 77 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<8>>
```

</details>

### Step 68: `Harnessimp: rngseed 1921`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1921.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 69: `Harnessimp: cast bless talker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You lost your concentration.

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'fido'.

<<8>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'fido'.

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'fido'.

<<20>>
```

</details>

### Step 70: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 71: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 92, port 92.
RNG trace: 92 draws in 75 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<8>>
```

</details>

### Step 72: `Harnessimp: rngseed 1922`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1922.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 73: `Harnessimp: cast 'cure light' hearer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You lost your concentration.

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'judicandus dies'.

<<8>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'judicandus dies'.

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'judicandus dies'.

<<20>>
```

</details>

### Step 74: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 75: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 93, port 93.
RNG trace: 93 draws in 75 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<8>>
```

</details>

### Step 76: `Harnessimp: rngseed 1923`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1923.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 77: `Harnessimp: cast 'detect invis'`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You lost your concentration.

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'oculoinfra uizug'.

<<8>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'oculoinfra uizug'.

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'oculoinfra uizug'.

<<20>>
```

</details>

### Step 78: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 79: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 87, port 87.
RNG trace: 87 draws in 76 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<8>>
```

</details>

### Step 80: `Harnessimp: rngseed 1924`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1924.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 81: `Harnessimp: cast armor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You feel someone protecting you.

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'abrazak'.

<<8>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'abrazak'.

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'abrazak'.

<<20>>
```

</details>

### Step 82: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 83: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 99, port 99.
RNG trace: 99 draws in 76 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<8>>
```

</details>

### Step 84: `Harnessimp: rngseed 1925`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1925.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 85: `Harnessimp: cast bless talker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You lost your concentration.

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'fido'.

<<8>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'fido'.

<<20>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster utters the words, 'fido'.

<<20>>
```

</details>

### Step 86: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 87: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 103, port 103.
RNG trace: 103 draws in 84 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<8>>
```

</details>

### Step 88: `Harnessimp: rngseed 1926`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1926.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 89: `Harnessimp: cast 'magic missile' nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<8>>
```

</details>

### Step 90: `Harnessimp: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 91: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<8>>
```

</details>

### Step 92: `Harnessimp: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: armor

<<8>>
```

</details>

### Step 93: `Harnessimp: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
You are monster, level 1, 17 years old (0 hours).
You are trusted at level 60.
Race: school monster  Sex: sexless  Class: mobile
You have 8/8 hit, 62/100 mana, 100/100 movement.
You have 0 practices and 0 training sessions.
You are carrying 0/42 items with weight 0/117 pounds.
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
You have scored 0 exp, and have 0 gold and 12 silver coins.
Wimpy set to 0 hit points.
You are standing.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
Holy Light: off
You are neutral.

<<8>>
```

</details>

### Step 94: `Talker: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<24>>
```

</details>

### Step 95: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 84 draws in 73 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<8>>
```

</details>

### Step 96: `Harnessimp: rngseed 1903`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1903.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 97: `Harnessimp: tell talker The monster tells you.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell Talker 'The monster tells you.'

<<8>>
```

</details>

#### Talker

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster tells you 'The monster tells you.'

<<24>>
```

</details>

### Step 98: `Talker: reply A reply to the monster.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker tells you 'A reply to the monster.'

<<8>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell the monster 'A reply to the monster.'

<<24>>
```

</details>

### Step 99: `Hearer: tell 2.monster A tell to a linked monster.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer tells you 'A tell to a linked monster.'

<<8>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell the monster 'A tell to a linked monster.'

<<20>>
```

</details>

### Step 100: `Harnessimp: reply The monster replies.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell Hearer 'The monster replies.'

<<8>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster tells you 'The monster replies.'

<<20>>
```

</details>

### Step 101: `Farer: tell 2.monster From far away.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 102: `Farer: tell harnessimp Are you there?`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Farer

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp seems to have misplaced his link...try again later.

<<20>>
```

</details>

### Step 103: `Hearer: tell harnessimp Where did you go?`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp seems to have misplaced his link...try again later.

<<20>>
```

</details>

### Step 104: `Hearer: tell wimpy A tell to Lowgod's body.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Hearer tells you 'A tell to Lowgod's body.'

<<8>>
```

</details>

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell the wimpy monster 'A tell to Lowgod's body.'

<<20>>
```

</details>

### Step 105: `Lowgod: reply Lowgod's body replies.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell Hearer 'Lowgod's body replies.'

<<8>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

The wimpy monster tells you 'Lowgod's body replies.'

<<20>>
```

</details>

### Step 106: `Harnessimp: tell wimpy One body to another.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell the wimpy monster 'One body to another.'

<<8>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

The monster tells you 'One body to another.'

<<8>>
```

</details>

### Step 107: `Lowgod: reply And back.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The wimpy monster tells you 'And back.'

<<8>>
```

</details>

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell the monster 'And back.'

<<8>>
```

</details>

### Step 108: `Harnessimp: replay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't replay.

<<8>>
```

</details>

### Step 109: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<8>>
```

</details>

### Step 110: `Harnessimp: rngseed 1904`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1904.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<8>>
```

</details>

### Step 111: `Lowgod: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Lowgod

Same on both (3 lines).

<details><summary>output</summary>

```text
You return to your original body. Type replay to see any missed tells.

<<31>>
```

</details>

### Step 112: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You return to your original body. Type replay to see any missed tells.

<<20>>
```

</details>

### Step 113: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't switched.

<<20>>
```

</details>

### Step 114: `Harnessimp: replay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Farer tells you 'Are you there?'
Hearer tells you 'Where did you go?'

<<20>>
```

</details>

### Step 115: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
There is a wimpy monster leashed here.
There is a monster leashed here.
Hearer the Swordpupil is here.
Talker the Soldier is here.
Lowgod the Supreme Master of War is here.

<<20>>
```

</details>

### Step 116: `Harnessimp: channels`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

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
god channel    ON
shouts         ON
tells          ON
quiet mode     OFF
Your current prompt is: <<%h>>

<<20>>
```

</details>

### Step 117: `Talker: gossip After the return.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Talker gossips 'After the return.'

<<20>>
```

</details>

#### Lowgod

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'After the return.'

<<31>>
```

</details>

#### Talker

Same on both (3 lines).

<details><summary>output</summary>

```text
You gossip 'After the return.'

<<24>>
```

</details>

#### Hearer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'After the return.'

<<20>>
```

</details>

#### Farer

Same on both (4 lines).

<details><summary>output</summary>

```text

Talker gossips 'After the return.'

<<20>>
```

</details>

### Step 118: `Hearer: tell 2.monster Still there?`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Hearer

Same on both (3 lines).

<details><summary>output</summary>

```text
You tell the monster 'Still there?'

<<20>>
```

</details>

### Step 119: `Harnessimp: mwhere`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
  1) Farer is in The Temple Of Mota [3001]
  2) Hearer is in Entrance to Mud School [3700]
  3) Talker is in Entrance to Mud School [3700]
  4) Lowgod is in Entrance to Mud School [3700]
  5) Harnessimp is in Entrance to Mud School [3700]

<<20>>
```

</details>

### Step 120: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 93, port 93.
RNG trace: 93 draws in 78 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 121: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 366 draws in 304 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
