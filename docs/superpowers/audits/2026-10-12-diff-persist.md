# Differential run: `persist`

| | |
|---|---|
| Scenario | `persist` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3ccafcb |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6, 115, 138, 141 |
| Steps | 161, 460 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Keepsake | 13 / 13 |  | telnet |
| 7 | Keepsake: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | Harnessimp: rngseed 173000 | 1 (prompt) / 1 (prompt) |  | same |
| 9 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Keepsake: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: transfer Keepsake 2 | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 14 | Harnessimp: rngseed 173001 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: advance Keepsake 30 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: set char Keepsake gold 60 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Keepsake: title the Keeper of Small Things | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Keepsake: alias gg get all | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Keepsake: alias lk look | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Keepsake: alias sayhi say Hello there! | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Keepsake: description + Keepsake keeps small things in a bag. | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Keepsake: description + A wolf follows close behind. | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Keepsake: wimpy 40 | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Keepsake: sayhi | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: transfer Keepsake 3031 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Keepsake: buy wolf Shadow | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Keepsake: south | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Keepsake: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 29 | Keepsake: recall | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Keepsake: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: transfer Keepsake 2 | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: transfer shadow 2 | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 143 / 143 | same |
| 34 | Harnessimp: rngseed 173002 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: load obj 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: give cap Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: load obj 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: give jerkin Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: load obj 3053 | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: give belt Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: load obj 3052 | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: give bracer Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: load obj 3052 | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: give bracer Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: load obj 3043 | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: give ring Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: load obj 3043 | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: give ring Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: load obj 1509 | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: give necklace Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: load obj 3361 | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: give cape Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: give bag Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: load obj 3033 | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: give box Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: load obj 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: give dagger Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: give bread Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Keepsake: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Keepsake: put dagger box | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Keepsake: put bread box | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Keepsake: put box bag | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 183 / 183 | same |
| 66 | Harnessimp: rngseed 173003 | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: set skill Harnessimp all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: set char Harnessimp mana 30000 | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: restore Harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: cast 'armor' Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 72 | Harnessimp: cast 'bless' Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 74 | Harnessimp: cast 'giant strength' Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 76 | Harnessimp: cast 'haste' Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 78 | Harnessimp: cast 'sanctuary' Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 80 | Harnessimp: cast 'fly' Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: wait_out | 19 (prompt) / 19 (prompt) |  | same |
| 82 | Harnessimp: cast 'infravision' Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: wait_out | 19 (prompt) / 19 (prompt) |  | same |
| 84 | Harnessimp: cast 'frenzy' Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: wait_out | 25 (prompt) / 25 (prompt) |  | same |
| 86 | Harnessimp: cast 'shield' Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: wait_out | 19 (prompt) / 19 (prompt) |  | same |
| 88 | Harnessimp: cast armor shadow | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 90 | Harnessimp: set char shadow gold 7 | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1029 / 1029 | same |
| 92 | Harnessimp: rngseed 173004 | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Keepsake: score | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Keepsake: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Keepsake: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Keepsake: affects | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Keepsake: alias | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Keepsake: worth | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Keepsake: practice | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Keepsake: group | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Keepsake: look | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Keepsake: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Keepsake: get box bag | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Keepsake: look in box | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Keepsake: put box bag | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Keepsake: look shadow | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: stat char Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: stat mob shadow | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 84 / 84 | same |
| 110 | Harnessimp: rngseed 173005 | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Keepsake: save | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Keepsake: wait_out | 49 (prompt) / 49 (prompt) |  | same |
| 113 | Keepsake: quit | 1 (closed) / 1 (closed) |  | same |
| 114 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 115 | login Keepsake | 5 / 5 |  | telnet |
| 116 | Keepsake: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Keepsake: score | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Keepsake: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Keepsake: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Keepsake: affects | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Keepsake: alias | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Keepsake: worth | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Keepsake: practice | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Keepsake: group | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Keepsake: look | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Keepsake: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Keepsake: get box bag | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Keepsake: look in box | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Keepsake: put box bag | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Keepsake: look shadow | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: stat char Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: stat mob shadow | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Keepsake: lk | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Keepsake: sayhi | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 364 / 364 | same |
| 136 | Harnessimp: reboot | 1 (closed) / 1 (closed) |  | same |
| 137 | restart | 0 / 0 |  | same |
| 138 | login Harnessimp | 6 / 6 |  | telnet |
| 139 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: rngseed 173006 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | login Keepsake | 5 / 5 |  | telnet |
| 142 | Keepsake: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Keepsake: score | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Keepsake: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Keepsake: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Keepsake: affects | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Keepsake: alias | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Keepsake: worth | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Keepsake: practice | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Keepsake: group | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Keepsake: look | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Keepsake: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Keepsake: get box bag | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Keepsake: look in box | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Keepsake: put box bag | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Keepsake: look shadow | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: stat char Keepsake | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: stat mob shadow | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Keepsake: sayhi | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 31 / 31 | same |
| 161 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Keepsake`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Keepsake: stock WILL ECHO after 'Give me a password for Keepsake: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Keepsake: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake has entered the game.

<<20>>
```

</details>

#### Keepsake

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Keepsake (Y/N)? New character.
Give me a password for Keepsake:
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

### Step 7: `Keepsake: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `Harnessimp: rngseed 173000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 173000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 9: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 10: `Keepsake: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 11: `Harnessimp: goto 2`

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

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 12: `Harnessimp: transfer Keepsake 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Keepsake arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Keepsake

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

### Step 13: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.
RNG trace: 52389 draws in 13939 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 14: `Harnessimp: rngseed 173001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 173001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 15: `Harnessimp: advance Keepsake 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 30.

<<20>>
```

</details>

### Step 16: `Harnessimp: set char Keepsake gold 60`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 17: `Keepsake: title the Keeper of Small Things`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 18: `Keepsake: alias gg get all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
gg is now aliased to 'get all'.

<<20>>
```

</details>

### Step 19: `Keepsake: alias lk look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
lk is now aliased to 'look'.

<<20>>
```

</details>

### Step 20: `Keepsake: alias sayhi say Hello there!`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
sayhi is now aliased to 'say Hello there!'.

<<20>>
```

</details>

### Step 21: `Keepsake: description + Keepsake keeps small things in a bag.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text
Your description is:
Keepsake keeps small things in a bag.

<<20>>
```

</details>

### Step 22: `Keepsake: description + A wolf follows close behind.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text
Your description is:
Keepsake keeps small things in a bag.
A wolf follows close behind.

<<20>>
```

</details>

### Step 23: `Keepsake: wimpy 40`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
Wimpy set to 40 hit points.

<<20>>
```

</details>

### Step 24: `Keepsake: sayhi`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake says 'Hello there! '

<<20>>
```

</details>

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Hello there! '

<<20>>
```

</details>

### Step 25: `Harnessimp: transfer Keepsake 3031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Keepsake disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Pet Shop
  The Pet Shop is a small crowded store, full of cages and animals of
various sorts and sizes.  There is a sign on the wall.
A pet shop boy is here, humming gently.

<<20>>
```

</details>

### Step 26: `Keepsake: buy wolf Shadow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text
The wolf now follows you.
Enjoy your pet.

<<20>>
```

</details>

### Step 27: `Keepsake: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (6 lines).

<details><summary>output</summary>

```text
Alley at Levee
  You are standing in the alley which continues east and west.  South of
here you see the levee.  North is the Pet Shop.
The wolf has arrived.

<<20>>
```

</details>

### Step 28: `Keepsake: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Keepsake

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 29: `Keepsake: recall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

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
Hassan is here, waiting to dispense some justice.
The wolf appears in the room.

<<20>>
```

</details>

### Step 30: `Keepsake: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 31: `Harnessimp: transfer Keepsake 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Keepsake arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Keepsake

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

### Step 32: `Harnessimp: transfer shadow 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The wolf arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

The wolf arrives from a puff of smoke.

<<20>>
```

</details>

### Step 33: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 143, port 143.
RNG trace: 143 draws in 110 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 34: `Harnessimp: rngseed 173002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 173002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 35: `Harnessimp: load obj 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather cap!

<<20>>
```

</details>

### Step 36: `Harnessimp: give cap Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather cap to Keepsake.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather cap.

<<20>>
```

</details>

### Step 37: `Harnessimp: load obj 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather jerkin!

<<20>>
```

</details>

### Step 38: `Harnessimp: give jerkin Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather jerkin to Keepsake.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather jerkin.

<<20>>
```

</details>

### Step 39: `Harnessimp: load obj 3053`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather belt!

<<20>>
```

</details>

### Step 40: `Harnessimp: give belt Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather belt to Keepsake.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather belt.

<<20>>
```

</details>

### Step 41: `Harnessimp: load obj 3052`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather bracer!

<<20>>
```

</details>

### Step 42: `Harnessimp: give bracer Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather bracer to Keepsake.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather bracer.

<<20>>
```

</details>

### Step 43: `Harnessimp: load obj 3052`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a leather bracer!

<<20>>
```

</details>

### Step 44: `Harnessimp: give bracer Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a leather bracer to Keepsake.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a leather bracer.

<<20>>
```

</details>

### Step 45: `Harnessimp: load obj 3043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ring of protection!

<<20>>
```

</details>

### Step 46: `Harnessimp: give ring Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a ring of protection to Keepsake.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a ring of protection.

<<20>>
```

</details>

### Step 47: `Harnessimp: load obj 3043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ring of protection!

<<20>>
```

</details>

### Step 48: `Harnessimp: give ring Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a ring of protection to Keepsake.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a ring of protection.

<<20>>
```

</details>

### Step 49: `Harnessimp: load obj 1509`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bead necklace!

<<20>>
```

</details>

### Step 50: `Harnessimp: give necklace Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bead necklace to Keepsake.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bead necklace.

<<20>>
```

</details>

### Step 51: `Harnessimp: load obj 3361`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a standard issue cape!

<<20>>
```

</details>

### Step 52: `Harnessimp: give cape Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a standard issue cape to Keepsake.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a standard issue cape.

<<20>>
```

</details>

### Step 53: `Harnessimp: load obj 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

### Step 54: `Harnessimp: give bag Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bag to Keepsake.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bag.

<<20>>
```

</details>

### Step 55: `Harnessimp: load obj 3033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<20>>
```

</details>

### Step 56: `Harnessimp: give box Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a box to Keepsake.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a box.

<<20>>
```

</details>

### Step 57: `Harnessimp: load obj 3020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a dagger!

<<20>>
```

</details>

### Step 58: `Harnessimp: give dagger Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a dagger to Keepsake.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a dagger.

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

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 60: `Harnessimp: give bread Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Keepsake.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<20>>
```

</details>

### Step 61: `Keepsake: wear all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Keepsake wears a standard issue cape about his torso.
Keepsake wears a bead necklace around his neck.
Keepsake wears a ring of protection on his left finger.
Keepsake wears a ring of protection on his right finger.
Keepsake wears a leather bracer around his left wrist.
Keepsake wears a leather bracer around his right wrist.
Keepsake wears a leather belt about his waist.
Keepsake wears a leather cap on his head.

<<20>>
```

</details>

#### Keepsake

Same on both (10 lines).

<details><summary>output</summary>

```text
You wear a standard issue cape about your torso.
You wear a bead necklace around your neck.
You wear a ring of protection on your left finger.
You wear a ring of protection on your right finger.
You wear a leather bracer around your left wrist.
You wear a leather bracer around your right wrist.
You wear a leather belt about your waist.
You wear a leather cap on your head.

<<20>>
```

</details>

### Step 62: `Keepsake: put dagger box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake puts a dagger in a box.

<<20>>
```

</details>

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a dagger in a box.

<<20>>
```

</details>

### Step 63: `Keepsake: put bread box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake puts a bread in a box.

<<20>>
```

</details>

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a bread in a box.

<<20>>
```

</details>

### Step 64: `Keepsake: put box bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake puts a box in a bag.

<<20>>
```

</details>

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a box in a bag.

<<20>>
```

</details>

### Step 65: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 183, port 183.
RNG trace: 183 draws in 152 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 66: `Harnessimp: rngseed 173003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 173003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 67: `Harnessimp: set skill Harnessimp all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 68: `Harnessimp: set char Harnessimp mana 30000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 69: `Harnessimp: restore Harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 70: `Harnessimp: cast 'armor' Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Keepsake is protected by your magic.

<<20>>
```

</details>

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'armor'.
You feel someone protecting you.

<<20>>
```

</details>

### Step 71: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 72: `Harnessimp: cast 'bless' Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You grant Keepsake the favor of your god.

<<20>>
```

</details>

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'bless'.
You feel righteous.

<<20>>
```

</details>

### Step 73: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 74: `Harnessimp: cast 'giant strength' Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Keepsake's muscles surge with heightened power.

<<20>>
```

</details>

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'giant strength'.
Your muscles surge with heightened power!

<<20>>
```

</details>

### Step 75: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 76: `Harnessimp: cast 'haste' Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Keepsake is moving more quickly.
Ok.

<<20>>
```

</details>

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'haste'.
You feel yourself moving more quickly.

<<20>>
```

</details>

### Step 77: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 78: `Harnessimp: cast 'sanctuary' Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Keepsake is surrounded by a white aura.

<<20>>
```

</details>

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'sanctuary'.
You are surrounded by a white aura.

<<20>>
```

</details>

### Step 79: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 80: `Harnessimp: cast 'fly' Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Keepsake's feet rise off the ground.

<<20>>
```

</details>

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'fly'.
Your feet rise off the ground.

<<20>>
```

</details>

### Step 81: `Harnessimp: wait_out`

Passes: stock 19 (prompt), port 19 (prompt) (ran 19).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 82: `Harnessimp: cast 'infravision' Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Keepsake

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'infravision'.
Harnessimp's eyes glow red.

Your eyes glow red.

<<20>>
```

</details>

### Step 83: `Harnessimp: wait_out`

Passes: stock 19 (prompt), port 19 (prompt) (ran 19).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 84: `Harnessimp: cast 'frenzy' Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Keepsake gets a wild look in his eyes!

<<20>>
```

</details>

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'frenzy'.
You are filled with holy wrath!

<<20>>
```

</details>

### Step 85: `Harnessimp: wait_out`

Passes: stock 25 (prompt), port 25 (prompt) (ran 25).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 86: `Harnessimp: cast 'shield' Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Keepsake is surrounded by a force shield.

<<20>>
```

</details>

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'shield'.
You are surrounded by a force shield.

<<20>>
```

</details>

### Step 87: `Harnessimp: wait_out`

Passes: stock 19 (prompt), port 19 (prompt) (ran 19).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 88: `Harnessimp: cast armor shadow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The wolf is protected by your magic.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'armor'.

<<23>>
```

</details>

### Step 89: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 90: `Harnessimp: set char shadow gold 7`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 91: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1029, port 1029.
RNG trace: 1029 draws in 863 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 92: `Harnessimp: rngseed 173004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 173004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 93: `Keepsake: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (19 lines).

<details><summary>output</summary>

```text
You are Keepsake the Keeper of Small Things, level 30, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 23/331 hit, 101/158 mana, 64/274 movement.
You have 34 practices and 32 training sessions.
You are carrying 15/83 items with weight 41/325 pounds.
Str: 16(20)  Int: 13(13)  Wis: 13(13)  Dex: 13(17)  Con: 13(13)
You have scored 30000 exp, and have 51 gold and 90 silver coins.
You need 1000 exp to level.
Wimpy set to 40 hit points.
You are standing.
Armor: pierce: 52  bash: 43  slash: 45  magic: 63
You are slightly armored against piercing.
You are slightly armored against bashing.
You are slightly armored against slashing.
You are barely protected from magic.
Hitroll: 17  Damroll: 12.
Alignment: 0.  You are neutral.

<<23>>
```

</details>

### Step 94: `Keepsake: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (6 lines).

<details><summary>output</summary>

```text
You are carrying:
     a bag
     a leather jerkin
     a map of the city of Midgaard

<<23>>
```

</details>

### Step 95: `Keepsake: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (15 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on finger>    a ring of protection
<worn on finger>    a ring of protection
<worn around neck>  a bead necklace
<worn on torso>     a sub issue vest
<worn on head>      a leather cap
<worn as shield>    a sub issue shield
<worn about body>   a standard issue cape
<worn about waist>  a leather belt
<worn around wrist> a leather bracer
<worn around wrist> a leather bracer
<wielded>           a sub issue sword

<<23>>
```

</details>

### Step 96: `Keepsake: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (15 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: shield         : modifies armor class by -20 for 52 hours
Spell: frenzy         : modifies armor class by 30 for 14 hours
                      : modifies damage roll by 7 for 14 hours
                      : modifies hit roll by 7 for 14 hours
Spell: infravision    : modifies none by 0 for 89 hours
Spell: fly            : modifies none by 0 for 47 hours
Spell: sanctuary      : modifies none by 0 for 6 hours
Spell: haste          : modifies dexterity by 4 for 10 hours
Spell: giant strength : modifies strength by 4 for 44 hours
Spell: bless          : modifies save vs spell by -5 for 50 hours
                      : modifies hit roll by 5 for 50 hours
Spell: armor          : modifies armor class by -20 for 23 hours

<<23>>
```

</details>

### Step 97: `Keepsake: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (6 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    gg:  get all
    lk:  look
    sayhi:  say Hello there!

<<23>>
```

</details>

### Step 98: `Keepsake: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 51 gold, 90 silver, and 30000 experience (1000 exp to level).

<<23>>
```

</details>

### Step 99: `Keepsake: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (10 lines).

<details><summary>output</summary>

```text
axe                  1%  dagger               1%  flail                1%
mace                 1%  polearm              1%  shield block         1%
spear                1%  sword               40%  whip                 1%
bash                 1%  disarm               1%  enhanced damage      1%
parry                1%  rescue               1%  second attack        1%
third attack         1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 34 practice sessions left.

<<23>>
```

</details>

### Step 100: `Keepsake: group`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text
Keepsake's group:
[ 9 Mob] The wolf          109/ 109 hp  100/ 100 mana   59/ 100 mv     0 xp
[30 War] Keepsake           23/ 331 hp  101/ 158 mana   64/ 274 mv 30000 xp

<<23>>
```

</details>

### Step 101: `Keepsake: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
(Charmed) A large, trained wolf is here.
Harnessimp the Swordpupil is here.

<<23>>
```

</details>

### Step 102: `Keepsake: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text
A bag holds:
     a box

<<23>>
```

</details>

### Step 103: `Keepsake: get box bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake gets a box from a bag.

<<20>>
```

</details>

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a box from a bag.

<<23>>
```

</details>

### Step 104: `Keepsake: look in box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text
A box holds:
     a bread
     a dagger

<<23>>
```

</details>

### Step 105: `Keepsake: put box bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake puts a box in a bag.

<<20>>
```

</details>

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a box in a bag.

<<23>>
```

</details>

### Step 106: `Keepsake: look shadow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake looks at the wolf.

<<20>>
```

</details>

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text
The wolf looks like a strong, fearless fighter.
A neck tag says 'I belong to Keepsake'.
The wolf is in excellent condition.

<<23>>
```

</details>

### Step 107: `Harnessimp: stat char Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (33 lines).

<details><summary>output</summary>

```text
Name: Keepsake
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(20)  Int: 13(13)  Wis: 13(13)  Dex: 13(17)  Con: 13(13)
Hp: 23/331  Mana: 101/158  Move: 64/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 51  Silver: 90  Exp: 30000
Armor: pierce: 52  bash: 43  slash: 45  magic: 63
Hit: 17  Dam: 12  Saves: -8  Size: medium  Position: standing  Wimpy: 40
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 15  Carry weight: 41
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary infrared flying haste
Master: (none)  Leader: (none)  Pet: wolf pet shadow
Short description:
Long  description: (none)
Spell: 'shield' modifies armor class by -20 for 52 hours with bits none, level 44.
Spell: 'frenzy' modifies armor class by 30 for 14 hours with bits none, level 45.
Spell: 'frenzy' modifies damage roll by 7 for 14 hours with bits none, level 45.
Spell: 'frenzy' modifies hit roll by 7 for 14 hours with bits none, level 45.
Spell: 'infravision' modifies none by 0 for 89 hours with bits infrared, level 45.
Spell: 'fly' modifies none by 0 for 47 hours with bits flying, level 45.
Spell: 'sanctuary' modifies none by 0 for 6 hours with bits sanctuary, level 45.
Spell: 'haste' modifies dexterity by 4 for 10 hours with bits haste, level 44.
Spell: 'giant strength' modifies strength by 4 for 44 hours with bits none, level 44.
Spell: 'bless' modifies save vs spell by -5 for 50 hours with bits none, level 45.
Spell: 'bless' modifies hit roll by 5 for 50 hours with bits none, level 44.
Spell: 'armor' modifies armor class by -20 for 23 hours with bits none, level 45.

<<20>>
```

</details>

### Step 108: `Harnessimp: stat mob shadow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: wolf pet shadow
Vnum: 3094  Format: new  Race: wolf  Group: 0  Sex: male  Room: 2
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 15(15)  Con: 13(13)
Hp: 109/109  Mana: 100/100  Move: 59/100  Practices: 0
Lv: 9  Class: mobile  Align: 0  Gold: 7  Silver: 0  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 50
Hit: 3  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d5  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel pet no_align
Comm: no_shout no_tell no_channels
Offense: bash dodge fast
Resist: magic
Form: edible animal mammal
Parts: head legs heart brains guts ears eyes tail fangs
Affected by detect_hidden charm dark_vision
Master: Keepsake  Leader: Keepsake  Pet: (none)
Short description: the wolf
Long  description: A large, trained wolf is here.
Spell: 'armor' modifies armor class by -20 for 24 hours with bits none, level 45.

<<20>>
```

</details>

### Step 109: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 84, port 84.
RNG trace: 174 draws in 156 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 110: `Harnessimp: rngseed 173005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 173005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 111: `Keepsake: save`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
Saving. Remember that ROM has automatic saving now.

<<23>>
```

</details>

### Step 112: `Keepsake: wait_out`

Passes: stock 49 (prompt), port 49 (prompt) (ran 49).

#### Keepsake

Same on both (2 lines).

<details><summary>output</summary>

```text

<<23>>
```

</details>

### Step 113: `Keepsake: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Keepsake has left the game.
The wolf slowly fades away.

<<20>>
```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
The wolf stops following you.
[connection closed]

```

</details>

### Step 114: `Harnessimp: look`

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

### Step 115: `login Keepsake`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Keepsake: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Keepsake has entered the game.
The wolf has entered the game.

<<20>>
```

</details>

#### Keepsake

Same on both (19 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Harnessimp the Swordpupil is here.
The wolf has entered the game.
You have no unread notes.

<<23>>
```

</details>

### Step 116: `Keepsake: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<23>>
```

</details>

### Step 117: `Keepsake: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (19 lines).

<details><summary>output</summary>

```text
You are Keepsake the Keeper of Small Things, level 30, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 23/331 hit, 101/158 mana, 64/274 movement.
You have 34 practices and 32 training sessions.
You are carrying 15/83 items with weight 41/325 pounds.
Str: 16(20)  Int: 13(13)  Wis: 13(13)  Dex: 13(17)  Con: 13(13)
You have scored 30000 exp, and have 51 gold and 90 silver coins.
You need 1000 exp to level.
Wimpy set to 40 hit points.
You are standing.
Armor: pierce: 52  bash: 43  slash: 45  magic: 63
You are slightly armored against piercing.
You are slightly armored against bashing.
You are slightly armored against slashing.
You are barely protected from magic.
Hitroll: 17  Damroll: 12.
Alignment: 0.  You are neutral.

<<23>>
```

</details>

### Step 118: `Keepsake: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (6 lines).

<details><summary>output</summary>

```text
You are carrying:
     a bag
     a leather jerkin
     a map of the city of Midgaard

<<23>>
```

</details>

### Step 119: `Keepsake: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (15 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on finger>    a ring of protection
<worn on finger>    a ring of protection
<worn around neck>  a bead necklace
<worn on torso>     a sub issue vest
<worn on head>      a leather cap
<worn as shield>    a sub issue shield
<worn about body>   a standard issue cape
<worn about waist>  a leather belt
<worn around wrist> a leather bracer
<worn around wrist> a leather bracer
<wielded>           a sub issue sword

<<23>>
```

</details>

### Step 120: `Keepsake: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (15 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: armor          : modifies armor class by -20 for 23 hours
Spell: bless          : modifies hit roll by 5 for 50 hours
                      : modifies save vs spell by -5 for 50 hours
Spell: giant strength : modifies strength by 4 for 44 hours
Spell: haste          : modifies dexterity by 4 for 10 hours
Spell: sanctuary      : modifies none by 0 for 6 hours
Spell: fly            : modifies none by 0 for 47 hours
Spell: infravision    : modifies none by 0 for 89 hours
Spell: frenzy         : modifies hit roll by 7 for 14 hours
                      : modifies damage roll by 7 for 14 hours
                      : modifies armor class by 30 for 14 hours
Spell: shield         : modifies armor class by -20 for 52 hours

<<23>>
```

</details>

### Step 121: `Keepsake: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (6 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    gg:  get all
    lk:  look
    sayhi:  say Hello there!

<<23>>
```

</details>

### Step 122: `Keepsake: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 51 gold, 90 silver, and 30000 experience (1000 exp to level).

<<23>>
```

</details>

### Step 123: `Keepsake: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (10 lines).

<details><summary>output</summary>

```text
axe                  1%  dagger               1%  flail                1%
mace                 1%  polearm              1%  shield block         1%
spear                1%  sword               40%  whip                 1%
bash                 1%  disarm               1%  enhanced damage      1%
parry                1%  rescue               1%  second attack        1%
third attack         1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 34 practice sessions left.

<<23>>
```

</details>

### Step 124: `Keepsake: group`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text
Keepsake's group:
[30 War] Keepsake           23/ 331 hp  101/ 158 mana   64/ 274 mv 30000 xp
[ 9 Mob] The wolf          109/ 109 hp  100/ 100 mana   59/ 100 mv     0 xp

<<23>>
```

</details>

### Step 125: `Keepsake: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
(Charmed) A large, trained wolf is here.
Harnessimp the Swordpupil is here.

<<23>>
```

</details>

### Step 126: `Keepsake: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text
A bag holds:
     a box

<<23>>
```

</details>

### Step 127: `Keepsake: get box bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake gets a box from a bag.

<<20>>
```

</details>

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a box from a bag.

<<23>>
```

</details>

### Step 128: `Keepsake: look in box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text
A box holds:
     a bread
     a dagger

<<23>>
```

</details>

### Step 129: `Keepsake: put box bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake puts a box in a bag.

<<20>>
```

</details>

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a box in a bag.

<<23>>
```

</details>

### Step 130: `Keepsake: look shadow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake looks at the wolf.

<<20>>
```

</details>

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text
The wolf looks like a strong, fearless fighter.
A neck tag says 'I belong to Keepsake'.
The wolf is in excellent condition.

<<23>>
```

</details>

### Step 131: `Harnessimp: stat char Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (33 lines).

<details><summary>output</summary>

```text
Name: Keepsake
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(20)  Int: 13(13)  Wis: 13(13)  Dex: 13(17)  Con: 13(13)
Hp: 23/331  Mana: 101/158  Move: 64/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 51  Silver: 90  Exp: 30000
Armor: pierce: 52  bash: 43  slash: 45  magic: 63
Hit: 17  Dam: 12  Saves: -8  Size: medium  Position: standing  Wimpy: 40
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 15  Carry weight: 41
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary infrared flying haste
Master: (none)  Leader: (none)  Pet: wolf pet shadow
Short description:
Long  description: (none)
Spell: 'armor' modifies armor class by -20 for 23 hours with bits none, level 45.
Spell: 'bless' modifies hit roll by 5 for 50 hours with bits none, level 44.
Spell: 'bless' modifies save vs spell by -5 for 50 hours with bits none, level 45.
Spell: 'giant strength' modifies strength by 4 for 44 hours with bits none, level 44.
Spell: 'haste' modifies dexterity by 4 for 10 hours with bits haste, level 44.
Spell: 'sanctuary' modifies none by 0 for 6 hours with bits sanctuary, level 45.
Spell: 'fly' modifies none by 0 for 47 hours with bits flying, level 45.
Spell: 'infravision' modifies none by 0 for 89 hours with bits infrared, level 45.
Spell: 'frenzy' modifies hit roll by 7 for 14 hours with bits none, level 45.
Spell: 'frenzy' modifies damage roll by 7 for 14 hours with bits none, level 45.
Spell: 'frenzy' modifies armor class by 30 for 14 hours with bits none, level 45.
Spell: 'shield' modifies armor class by -20 for 52 hours with bits none, level 44.

<<20>>
```

</details>

### Step 132: `Harnessimp: stat mob shadow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: wolf pet shadow
Vnum: 3094  Format: new  Race: wolf  Group: 0  Sex: male  Room: 2
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 15(15)  Con: 13(13)
Hp: 109/109  Mana: 100/100  Move: 59/100  Practices: 0
Lv: 9  Class: mobile  Align: 0  Gold: 7  Silver: 0  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 50
Hit: 3  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d5  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel pet no_align
Comm: no_shout no_tell no_channels
Offense: bash dodge fast
Resist: magic
Form: edible animal mammal
Parts: head legs heart brains guts ears eyes tail fangs
Affected by detect_hidden charm dark_vision
Master: Keepsake  Leader: Keepsake  Pet: (none)
Short description: the wolf
Long  description: A large, trained wolf is here.
Spell: 'armor' modifies armor class by -20 for 24 hours with bits none, level 45.

<<20>>
```

</details>

### Step 133: `Keepsake: lk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
(Charmed) A large, trained wolf is here.
Harnessimp the Swordpupil is here.

<<23>>
```

</details>

### Step 134: `Keepsake: sayhi`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake says 'Hello there! '

<<20>>
```

</details>

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Hello there! '

<<23>>
```

</details>

### Step 135: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 364, port 364.
RNG trace: 364 draws in 305 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 136: `Harnessimp: reboot`

Passes: stock 1 (closed), port 1 (closed) (ran 1).
Each server exited by itself: stock 0, port 0.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
global> Reboot by Harnessimp.
[connection closed]

```

</details>

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

### Step 137: `restart`

Passes: stock 0, port 0 (ran 0).
RNG trace: 0 draws in 0 lines on both, the same.
Both servers booted again on the data the last run left, with epoch 1700000092 and seed 7.

No output.

### Step 138: `login Harnessimp`

Passes: stock 6, port 6 (ran 6).

Telnet differs for Harnessimp: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (30 lines).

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
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
You have no unread notes.

<<20>>
```

</details>

### Step 139: `Harnessimp: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 140: `Harnessimp: rngseed 173006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 173006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 141: `login Keepsake`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Keepsake: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Keepsake has entered the game.
The wolf has entered the game.

<<20>>
```

</details>

#### Keepsake

Same on both (19 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Harnessimp the Swordpupil is here.
The wolf has entered the game.
You have no unread notes.

<<23>>
```

</details>

### Step 142: `Keepsake: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<23>>
```

</details>

### Step 143: `Keepsake: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (19 lines).

<details><summary>output</summary>

```text
You are Keepsake the Keeper of Small Things, level 30, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 23/331 hit, 101/158 mana, 64/274 movement.
You have 34 practices and 32 training sessions.
You are carrying 15/83 items with weight 41/325 pounds.
Str: 16(20)  Int: 13(13)  Wis: 13(13)  Dex: 13(17)  Con: 13(13)
You have scored 30000 exp, and have 51 gold and 90 silver coins.
You need 1000 exp to level.
Wimpy set to 40 hit points.
You are standing.
Armor: pierce: 52  bash: 43  slash: 45  magic: 63
You are slightly armored against piercing.
You are slightly armored against bashing.
You are slightly armored against slashing.
You are barely protected from magic.
Hitroll: 17  Damroll: 12.
Alignment: 0.  You are neutral.

<<23>>
```

</details>

### Step 144: `Keepsake: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (6 lines).

<details><summary>output</summary>

```text
You are carrying:
     a bag
     a leather jerkin
     a map of the city of Midgaard

<<23>>
```

</details>

### Step 145: `Keepsake: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (15 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on finger>    a ring of protection
<worn on finger>    a ring of protection
<worn around neck>  a bead necklace
<worn on torso>     a sub issue vest
<worn on head>      a leather cap
<worn as shield>    a sub issue shield
<worn about body>   a standard issue cape
<worn about waist>  a leather belt
<worn around wrist> a leather bracer
<worn around wrist> a leather bracer
<wielded>           a sub issue sword

<<23>>
```

</details>

### Step 146: `Keepsake: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (15 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: shield         : modifies armor class by -20 for 52 hours
Spell: frenzy         : modifies armor class by 30 for 14 hours
                      : modifies damage roll by 7 for 14 hours
                      : modifies hit roll by 7 for 14 hours
Spell: infravision    : modifies none by 0 for 89 hours
Spell: fly            : modifies none by 0 for 47 hours
Spell: sanctuary      : modifies none by 0 for 6 hours
Spell: haste          : modifies dexterity by 4 for 10 hours
Spell: giant strength : modifies strength by 4 for 44 hours
Spell: bless          : modifies save vs spell by -5 for 50 hours
                      : modifies hit roll by 5 for 50 hours
Spell: armor          : modifies armor class by -20 for 23 hours

<<23>>
```

</details>

### Step 147: `Keepsake: alias`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (6 lines).

<details><summary>output</summary>

```text
Your current aliases are:
    gg:  get all
    lk:  look
    sayhi:  say Hello there!

<<23>>
```

</details>

### Step 148: `Keepsake: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 51 gold, 90 silver, and 30000 experience (1000 exp to level).

<<23>>
```

</details>

### Step 149: `Keepsake: practice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (10 lines).

<details><summary>output</summary>

```text
axe                  1%  dagger               1%  flail                1%
mace                 1%  polearm              1%  shield block         1%
spear                1%  sword               40%  whip                 1%
bash                 1%  disarm               1%  enhanced damage      1%
parry                1%  rescue               1%  second attack        1%
third attack         1%  scrolls              1%  staves               1%
wands                1%  recall              50%
You have 34 practice sessions left.

<<23>>
```

</details>

### Step 150: `Keepsake: group`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text
Keepsake's group:
[30 War] Keepsake           23/ 331 hp  101/ 158 mana   64/ 274 mv 30000 xp
[ 9 Mob] The wolf          109/ 109 hp  100/ 100 mana   59/ 100 mv     0 xp

<<23>>
```

</details>

### Step 151: `Keepsake: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
(Charmed) A large, trained wolf is here.
Harnessimp the Swordpupil is here.

<<23>>
```

</details>

### Step 152: `Keepsake: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (4 lines).

<details><summary>output</summary>

```text
A bag holds:
     a box

<<23>>
```

</details>

### Step 153: `Keepsake: get box bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake gets a box from a bag.

<<20>>
```

</details>

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a box from a bag.

<<23>>
```

</details>

### Step 154: `Keepsake: look in box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text
A box holds:
     a bread
     a dagger

<<23>>
```

</details>

### Step 155: `Keepsake: put box bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake puts a box in a bag.

<<20>>
```

</details>

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a box in a bag.

<<23>>
```

</details>

### Step 156: `Keepsake: look shadow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Keepsake looks at the wolf.

<<20>>
```

</details>

#### Keepsake

Same on both (5 lines).

<details><summary>output</summary>

```text
The wolf looks like a strong, fearless fighter.
A neck tag says 'I belong to Keepsake'.
The wolf is in excellent condition.

<<23>>
```

</details>

### Step 157: `Harnessimp: stat char Keepsake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (33 lines).

<details><summary>output</summary>

```text
Name: Keepsake
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(20)  Int: 13(13)  Wis: 13(13)  Dex: 13(17)  Con: 13(13)
Hp: 23/331  Mana: 101/158  Move: 64/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 51  Silver: 90  Exp: 30000
Armor: pierce: 52  bash: 43  slash: 45  magic: 63
Hit: 17  Dam: 12  Saves: -8  Size: medium  Position: standing  Wimpy: 40
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 15  Carry weight: 41
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary infrared flying haste
Master: (none)  Leader: (none)  Pet: wolf pet shadow
Short description:
Long  description: (none)
Spell: 'shield' modifies armor class by -20 for 52 hours with bits none, level 44.
Spell: 'frenzy' modifies armor class by 30 for 14 hours with bits none, level 45.
Spell: 'frenzy' modifies damage roll by 7 for 14 hours with bits none, level 45.
Spell: 'frenzy' modifies hit roll by 7 for 14 hours with bits none, level 45.
Spell: 'infravision' modifies none by 0 for 89 hours with bits infrared, level 45.
Spell: 'fly' modifies none by 0 for 47 hours with bits flying, level 45.
Spell: 'sanctuary' modifies none by 0 for 6 hours with bits sanctuary, level 45.
Spell: 'haste' modifies dexterity by 4 for 10 hours with bits haste, level 44.
Spell: 'giant strength' modifies strength by 4 for 44 hours with bits none, level 44.
Spell: 'bless' modifies save vs spell by -5 for 50 hours with bits none, level 45.
Spell: 'bless' modifies hit roll by 5 for 50 hours with bits none, level 44.
Spell: 'armor' modifies armor class by -20 for 23 hours with bits none, level 45.

<<20>>
```

</details>

### Step 158: `Harnessimp: stat mob shadow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: wolf pet shadow
Vnum: 3094  Format: new  Race: wolf  Group: 0  Sex: male  Room: 2
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 15(15)  Con: 13(13)
Hp: 109/109  Mana: 100/100  Move: 59/100  Practices: 0
Lv: 9  Class: mobile  Align: 0  Gold: 7  Silver: 0  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 50
Hit: 3  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d5  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel pet no_align
Comm: no_shout no_tell no_channels
Offense: bash dodge fast
Resist: magic
Form: edible animal mammal
Parts: head legs heart brains guts ears eyes tail fangs
Affected by detect_hidden charm dark_vision
Master: Keepsake  Leader: Keepsake  Pet: (none)
Short description: the wolf
Long  description: A large, trained wolf is here.
Spell: 'armor' modifies armor class by -20 for 24 hours with bits none, level 45.

<<20>>
```

</details>

### Step 159: `Keepsake: sayhi`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Keepsake says 'Hello there! '

<<20>>
```

</details>

#### Keepsake

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Hello there! '

<<23>>
```

</details>

### Step 160: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 31, port 31.
RNG trace: 52382 draws in 13923 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 161: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 72 draws in 72 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
