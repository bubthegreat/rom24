# Differential run: `smoke`

| | |
|---|---|
| Scenario | `smoke` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 048a42e |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 1: 4 hunks not allowed (0 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8 |
| Steps | 21, 157 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | 1 hunk, telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | 2 hunks, telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 1001 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | login Harnessmort | 13 / 13 |  | 1 hunk, telnet |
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

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Harnessmort (Y/N)? New character.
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Harnessmort (Y/N)? New character.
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
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| 1.1 | login Harnessimp | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | The motd's "[Hit Return to continue]" loses "[H": the port's color table reads "[H" in help text as a pyom code and sends ESC[H (cursor home, miniboa/colors.py). Help text should not go through color conversion; the help sweep (Task 12) owns it, as smoke triage assigned. Every login reads the motd. |
| 4.1 | login Harnessimp | changed |  [Hit Return to continue] |  it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the imotd at Harnessimp's login. |
| 4.2 | login Harnessimp | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Harnessimp's login. |
| 8.1 | login Harnessmort | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" bug as 1.1, in the motd at Harnessmort's login. |

### Triage notes

Re-run by Task 11 after its fixes (git 048a42e).

- **Fixed by Task 11.** The earlier run's Task 11 hunks are gone:
  - 1.1 and 8.1: CON_GET_NEW_PASSWORD and CON_CONFIRM_NEW_PASSWORD now write "\n\r" first (comm.c 1751-1753, 1782-1784).
  - 1.2 and 8.2: the class list joins with single spaces (comm.c 1884-1891).
  - 1.4, 4.3 and 8.4: CON_READ_MOTD prints no "Terminal Type" line (comm.c 2062-2130).
  - 3.1: `quit` now closes the connection in pass 1 on both servers. close_socket closes the OS socket itself (comm.c 1022), so miniboa's next poll only drops the client.
- **Left for Task 12.** The four hunks above are the "[H" color-code bug in the motd and imotd text (smoke triage, 1.3).
- **No DRIFT START.** Every rngcheck agrees: 0 / 0, 22 / 22, 22 / 22 and 77 / 77. The last count was 94 before: `quit` now ends a pass sooner, so every later pass comes one pass earlier on the virtual clock, on both servers.
- **The wait after `save` matches:** 49 passes on both servers.
- **Telnet (a note only).** Both servers now send IAC WILL ECHO once, at "Give me a password", and IAC WONT ECHO after the "\n\r" of the retyped password (and of the old password). The port also sends IAC DO TTYPE and DO NAWS after the greeting, for its `term` command (Global Constraints, port extras kept: "The mortal commands `scan` ..., `term` and `authenticator`").
