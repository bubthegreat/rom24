# Differential run: `login_paths`

| | |
|---|---|
| Scenario | `login_paths` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 048a42e |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 1: 10 hunks not allowed (0 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8, 13, 17, 20, 21, 26, 27, 34, 41, 42, 48, 51, 55, 61, 69 |
| Steps | 74, 246 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | 1 hunk, telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | 2 hunks, telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: goto 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngseed 1300 | 1 (prompt) / 1 (prompt) |  | same |
| 8 | login Loginmort | 22 / 22 |  | 1 hunk, telnet |
| 9 | Loginmort: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Loginmort: quit | 1 (closed) / 1 (closed) |  | same |
| 11 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18 / 18 | same |
| 12 | Harnessimp: rngseed 1301 | 1 (prompt) / 1 (prompt) |  | same |
| 13 | login Loginmort | 4 / 4 |  | telnet |
| 14 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 15 | Harnessimp: rngseed 1302 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: wizlock | 1 (prompt) / 1 (prompt) |  | same |
| 17 | login Loginmort | 3 / 3 |  | telnet |
| 18 | Harnessimp: wizlock | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: newlock | 1 (prompt) / 1 (prompt) |  | same |
| 20 | login Brandnew | 3 / 3 |  | telnet |
| 21 | login Loginmort | 5 / 5 |  | 1 hunk, telnet |
| 22 | Loginmort: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: newlock | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16 / 16 | same |
| 25 | Harnessimp: rngseed 1303 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | login Loginmort as Second | 6 / 6 |  | telnet |
| 27 | login Loginmort as Third | 5 / 5 |  | telnet |
| 28 | Third: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Third: look | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17 / 17 | same |
| 31 | Harnessimp: rngseed 1304 | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Third: drop | 2 / 2 |  | same |
| 33 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 34 | login Loginmort | 4 / 4 |  | telnet |
| 35 | Loginmort: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Loginmort: look | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16 / 16 | same |
| 38 | Harnessimp: rngseed 1305 | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Loginmort: password harnesspw otherpw7 | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Loginmort: quit | 1 (closed) / 1 (closed) |  | same |
| 41 | login Loginmort | 4 / 4 |  | telnet |
| 42 | login Loginmort | 5 / 5 |  | 1 hunk, telnet |
| 43 | Loginmort: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 45 | Harnessimp: rngseed 1306 | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: deny Loginmort | 1 (prompt) / 1 (prompt) |  | same |
| 47 | step 2 | 2 / 2 |  | same |
| 48 | login Loginmort | 3 / 3 |  | telnet |
| 49 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 50 | Harnessimp: rngseed 1308 | 1 (prompt) / 1 (prompt) |  | same |
| 51 | login McDuck | 13 / 13 |  | 1 hunk, telnet |
| 52 | McDuck: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 53 | McDuck: who | 1 (prompt) / 1 (prompt) |  | same |
| 54 | McDuck: quit | 1 (closed) / 1 (closed) |  | same |
| 55 | login McDuck | 5 / 5 |  | 1 hunk, telnet |
| 56 | McDuck: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 57 | McDuck: score | 1 (prompt) / 1 (prompt) |  | same |
| 58 | McDuck: quit | 1 (closed) / 1 (closed) |  | same |
| 59 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 35 / 35 | same |
| 60 | Harnessimp: rngseed 1307 | 1 (prompt) / 1 (prompt) |  | same |
| 61 | login Deleteme | 13 / 13 |  | 1 hunk, telnet |
| 62 | Deleteme: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Deleteme: delete now | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Deleteme: delete | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Deleteme: delete undo | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Deleteme: delete | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Deleteme: delete | 1 (closed) / 1 (closed) |  | same |
| 68 | step 2 | 2 / 2 |  | same |
| 69 | login Deleteme | 13 / 13 |  | 1 hunk, telnet |
| 70 | Deleteme: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Deleteme: score | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Deleteme: quit | 1 (closed) / 1 (closed) |  | same |
| 73 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 33 / 33 | same |
| 74 | final drain | 60 / 60 |  | same |

## Steps

### Step 1: `login Harnessimp`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Harnessimp: stock WILL ECHO after 'Give me a password for Harnessimp: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Harnessimp: ', WONT ECHO after ''.

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Harnessimp (Y/N)? New character.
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Harnessimp (Y/N)? New character.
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

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 1.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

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

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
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

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
Welcome Immortal!

You are responsible for following the laws of immortal behavior. These can
be found by typing 'help laws' or 'help commandments'.

* Excessive loading is not allowed, and is grounds for deletion.

* Asking for promotion is grounds for instant deletion.

* Type 'help jobs' to get some idea of what you should be doing.

 it Return to continue]

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 4.1 (changed) NOT ALLOWED @@
- [Hit Return to continue]
+ it Return to continue]
@@ hunk 4.2 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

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

### Step 6: `Harnessimp: goto 3700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<<20>>
```

</details>

### Step 7: `Harnessimp: rngseed 1300`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1300.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 8: `login Loginmort`

Passes: stock 22, port 22 (ran 22).

Telnet differs for Loginmort: stock WILL ECHO after 'Give me a password for Loginmort: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Loginmort: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Loginmort has entered the game.

<<20>>
```

</details>

#### Loginmort

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Did I get that right, Loginmort (Y/N)? New character.
Give me a password for Loginmort:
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Illegal name, try another.
Name: Did I get that right, Loginmort (Y/N)? New character.
Give me a password for Loginmort:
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

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 8.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 9: `Loginmort: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Loginmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `Loginmort: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Loginmort has left the game.

<<20>>
```

</details>

#### Loginmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 11: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18, port 18.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 12: `Harnessimp: rngseed 1301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1301.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 13: `login Loginmort`

Passes: stock 4, port 4 (ran 4).

Telnet differs for Loginmort: stock WILL ECHO after 'By what name do you wish to be known? Password: '; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: '.

#### Loginmort

Same on both (4 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
Wrong password.
[connection closed]

```

</details>

### Step 14: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 15: `Harnessimp: rngseed 1302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1302.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 16: `Harnessimp: wizlock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Game wizlocked.

<<20>>
```

</details>

### Step 17: `login Loginmort`

Passes: stock 3, port 3 (ran 3).

Telnet differs for Loginmort: stock none; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? '.

#### Loginmort

Same on both (3 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? The game is wizlocked.
[connection closed]

```

</details>

### Step 18: `Harnessimp: wizlock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Game un-wizlocked.

<<20>>
```

</details>

### Step 19: `Harnessimp: newlock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
New characters have been locked out.

<<20>>
```

</details>

### Step 20: `login Brandnew`

Passes: stock 3, port 3 (ran 3).

Telnet differs for Brandnew: stock none; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? '.

#### Brandnew

Same on both (3 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? The game is newlocked.
[connection closed]

```

</details>

### Step 21: `login Loginmort`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Loginmort: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Loginmort has entered the game.

<<20>>
```

</details>

#### Loginmort

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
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
Harnessimp the Swordpupil is here.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Harnessimp the Swordpupil is here.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 21.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 22: `Loginmort: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Loginmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 23: `Harnessimp: newlock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Newlock removed.

<<20>>
```

</details>

### Step 24: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16, port 16.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 25: `Harnessimp: rngseed 1303`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1303.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 26: `login Loginmort as Second`

Passes: stock 6, port 6 (ran 6).

Telnet differs for Second: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Second

Same on both (4 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
That character is already playing.
Do you wish to connect anyway (Y/N)?Name: [connection closed]

```

</details>

### Step 27: `login Loginmort as Third`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Third: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Loginmort has lost his link.
Loginmort has reconnected.

<<20>>
```

</details>

#### Loginmort

Same on both (2 lines).

<details><summary>output</summary>

```text
[connection closed]

```

</details>

#### Third

Same on both (5 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
That character is already playing.
Do you wish to connect anyway (Y/N)?Reconnecting. Type replay to see missed tells.

<<20>>
```

</details>

### Step 28: `Third: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 29: `Third: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Third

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

### Step 30: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17, port 17.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 31: `Harnessimp: rngseed 1304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1304.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 32: `Third: drop`

Passes: stock 2, port 2 (ran 2).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Loginmort has lost his link.

<<20>>
```

</details>

### Step 33: `Harnessimp: look`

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
Loginmort the Swordpupil is here.

<<20>>
```

</details>

### Step 34: `login Loginmort`

Passes: stock 4, port 4 (ran 4).

Telnet differs for Loginmort: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Loginmort has reconnected.

<<20>>
```

</details>

#### Loginmort

Same on both (4 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
Reconnecting. Type replay to see missed tells.

<<20>>
```

</details>

### Step 35: `Loginmort: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Loginmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 36: `Loginmort: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Loginmort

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

### Step 37: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16, port 16.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 38: `Harnessimp: rngseed 1305`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1305.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 39: `Loginmort: password harnesspw otherpw7`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Loginmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 40: `Loginmort: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Loginmort has left the game.

<<20>>
```

</details>

#### Loginmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 41: `login Loginmort`

Passes: stock 4, port 4 (ran 4).

Telnet differs for Loginmort: stock WILL ECHO after 'By what name do you wish to be known? Password: '; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: '.

#### Loginmort

Same on both (4 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
Wrong password.
[connection closed]

```

</details>

### Step 42: `login Loginmort`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Loginmort: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Loginmort has entered the game.

<<20>>
```

</details>

#### Loginmort

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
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
Harnessimp the Swordpupil is here.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Harnessimp the Swordpupil is here.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 42.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 43: `Loginmort: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Loginmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 44: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 45: `Harnessimp: rngseed 1306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1306.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 46: `Harnessimp: deny Loginmort`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
OK.
Loginmort has left the game.

<<20>>
```

</details>

#### Loginmort

Same on both (5 lines).

<details><summary>output</summary>

```text

You are denied access!
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 47: `step 2`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 48: `login Loginmort`

Passes: stock 3, port 3 (ran 3).

Telnet differs for Loginmort: stock none; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? '.

#### Loginmort

Same on both (3 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? You are denied access.
[connection closed]

```

</details>

### Step 49: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 0, port 0.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 50: `Harnessimp: rngseed 1308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1308.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 51: `login McDuck`

Passes: stock 13, port 13 (ran 13).

Telnet differs for McDuck: stock WILL ECHO after 'Give me a password for McDuck: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for McDuck: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

McDuck has entered the game.

<<20>>
```

</details>

#### McDuck

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, McDuck (Y/N)? New character.
Give me a password for McDuck:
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, McDuck (Y/N)? New character.
Give me a password for McDuck:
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

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 51.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 52: `McDuck: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### McDuck

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 53: `McDuck: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### McDuck

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Human War] McDuck the Swordpupil
[60  Human IMP] Harnessimp the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 54: `McDuck: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

McDuck has left the game.

<<20>>
```

</details>

#### McDuck

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 55: `login McDuck`

Passes: stock 5, port 5 (ran 5).

Telnet differs for McDuck: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

McDuck has entered the game.

<<20>>
```

</details>

#### McDuck

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Password:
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
Harnessimp the Swordpupil is here.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

it Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Harnessimp the Swordpupil is here.
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 55.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 56: `McDuck: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### McDuck

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 57: `McDuck: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### McDuck

Same on both (17 lines).

<details><summary>output</summary>

```text
You are McDuck the Swordpupil, level 1, 17 years old (0 hours).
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

### Step 58: `McDuck: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

McDuck has left the game.

<<20>>
```

</details>

#### McDuck

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 59: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 35, port 35.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 60: `Harnessimp: rngseed 1307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1307.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 61: `login Deleteme`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Deleteme: stock WILL ECHO after 'Give me a password for Deleteme: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Deleteme: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Deleteme has entered the game.

<<20>>
```

</details>

#### Deleteme

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Deleteme (Y/N)? New character.
Give me a password for Deleteme:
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Deleteme (Y/N)? New character.
Give me a password for Deleteme:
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

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 61.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 62: `Deleteme: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Deleteme

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 63: `Deleteme: delete now`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Deleteme

Same on both (3 lines).

<details><summary>output</summary>

```text
Just type delete. No argument.

<<20>>
```

</details>

### Step 64: `Deleteme: delete`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Deleteme

Same on both (5 lines).

<details><summary>output</summary>

```text
Type delete again to confirm this command.
WARNING: this command is irreversible.
Typing delete with an argument will undo delete status.

<<20>>
```

</details>

### Step 65: `Deleteme: delete undo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Deleteme

Same on both (3 lines).

<details><summary>output</summary>

```text
Delete status removed.

<<20>>
```

</details>

### Step 66: `Deleteme: delete`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Deleteme

Same on both (5 lines).

<details><summary>output</summary>

```text
Type delete again to confirm this command.
WARNING: this command is irreversible.
Typing delete with an argument will undo delete status.

<<20>>
```

</details>

### Step 67: `Deleteme: delete`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Deleteme has left the game.

<<20>>
```

</details>

#### Deleteme

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 68: `step 2`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 69: `login Deleteme`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Deleteme: stock WILL ECHO after 'Give me a password for Deleteme: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Deleteme: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Deleteme has entered the game.

<<20>>
```

</details>

#### Deleteme

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Deleteme (Y/N)? New character.
Give me a password for Deleteme:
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Deleteme (Y/N)? New character.
Give me a password for Deleteme:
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

it Return to continue]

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

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 69.1 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
```

### Step 70: `Deleteme: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Deleteme

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 71: `Deleteme: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Deleteme

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Deleteme the Swordpupil, level 1, 17 years old (0 hours).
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

### Step 72: `Deleteme: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Deleteme has left the game.

<<20>>
```

</details>

#### Deleteme

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 73: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 33, port 33.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 74: `final drain`

Passes: stock 60, port 60 (ran 60).
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| 1.1 | login Harnessimp | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | The motd's "[Hit Return to continue]" loses "[H": the port's color table reads "[H" in help text as a pyom code and sends ESC[H (cursor home, miniboa/colors.py). Help text should not go through color conversion; the help sweep (Task 12) owns it, as smoke triage assigned. Every login reads the motd. |
| 4.1 | login Harnessimp | changed |  [Hit Return to continue] |  it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the imotd at Harnessimp's login. |
| 4.2 | login Harnessimp | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Harnessimp's login. |
| 8.1 | login Loginmort | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Loginmort's login. |
| 21.1 | login Loginmort | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Loginmort's login. |
| 42.1 | login Loginmort | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Loginmort's login. |
| 51.1 | login McDuck | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at McDuck's login. |
| 55.1 | login McDuck | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at McDuck's login. |
| 61.1 | login Deleteme | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Deleteme's login. |
| 69.1 | login Deleteme | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Deleteme's login. |

### Triage notes

- **Every unallowed hunk is Task 12's "[H" color-code bug** in the motd and imotd text.
- **Found and fixed by this sweep (Task 11, test-first, tests/gameplay/test_diff_creation.py):**
  - "You are denied access.", "The game is wizlocked." and "The game is newlocked." are stock's texts now (comm.c 1585-1629). The port had "You have been denied access.", "Game is Wizlocked. Try again later." and "Game is newlocked".
  - A new name keeps its case past the first letter (comm.c 1573: `argument[0] = UPPER(argument[0])`). The port title-cased the whole name, so "mcDuck" became "Mcduck", and "LOginmort" was legal. An old name typed in another case gets the pfile's name, and check_playing, check_reconnect and CON_BREAK_CONNECT compare names with str_cmp.
  - CON_GET_OLD_PASSWORD writes "\n\r" before it turns the echo on (comm.c 1652-1663); a wrong password gets "Wrong password." with no echo change.
- **Paths that match stock** (text, passes, closes and RNG):
  - check_parse_name refuses a reserved word, a clan name, an "Alan" name, a short name, a long one, a digit, only i and l, two capitals in a row, and a mob keyword.
  - A wrong password closes the connection.
  - Wizlock refuses a mortal; newlock refuses a new name, while an old name logs in.
  - A second connection to a playing character: "n" goes back to "Name: ", where an empty line closes it; "y" closes the first connection ("$n has lost $s link.", in the same pass on both) and reconnects ("$n has reconnected.").
  - A hang-up (`s.drop`) leaves the character link-dead, and the next login reconnects it.
  - `password` changes the password; the old one then fails.
  - `deny` quits the victim; the denied character is refused at its name.
  - `delete` (with an argument, twice, undone, twice again) removes the pfile; the name is then new.
- **No DRIFT START.** All 9 rngchecks agree.
- **Telnet (a note only).** Only the port's IAC DO TTYPE and DO NAWS after the greeting differ (port extras kept: `term`). The echo commands now come at the same places on both servers.
