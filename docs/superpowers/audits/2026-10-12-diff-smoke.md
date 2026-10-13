# Differential run: `smoke`

| | |
|---|---|
| Scenario | `smoke` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 090b9c5 |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 1: 12 hunks not allowed (1 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8 |
| Steps | 21, 158 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | 4 hunks, telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 2 (closed) |  | 1 hunk, timing |
| 4 | login Harnessimp | 6 / 6 |  | 3 hunks, telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 1001 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | login Harnessmort | 13 / 13 |  | 4 hunks, telnet |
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
| 20 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 94 / 94 | same |
| 21 | final drain | 60 / 60 |  | same |

## Steps

### Step 1: `login Harnessimp`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Harnessimp: stock WILL ECHO after 'Give me a password for Harnessimp: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Harnessimp: ', WILL ECHO after 'Give me a password for Harnessimp: Please retype password: ', WONT ECHO after 'Give me a password for Harnessimp: Please retype password: '.

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Harnessimp (Y/N)? New character.
Give me a password for Harnessimp:␠
Please retype password:␠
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
Give me a password for Harnessimp: Please retype password: The following races are available:
  human elf dwarf giant
What is your race (help for more information)? What is your sex (M/F)? Select a class [mage cleric thief warrior ]:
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


Terminal Type is ANSI (80 columns, 24 rows)
You have no unread notes.

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 1.1 (changed) NOT ALLOWED @@
-Give me a password for Harnessimp:␠
-Please retype password:␠
-The following races are available:
+Give me a password for Harnessimp: Please retype password: The following races are available:
@@ hunk 1.2 (changed) NOT ALLOWED @@
-What is your race (help for more information)? What is your sex (M/F)? Select a class [mage cleric thief warrior]:
+What is your race (help for more information)? What is your sex (M/F)? Select a class [mage cleric thief warrior ]:
@@ hunk 1.3 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
@@ hunk 1.4 (port only) NOT ALLOWED @@
+
+
+Terminal Type is ANSI (80 columns, 24 rows)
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

Passes: stock 1 (closed), port 2 (closed) (ran 2).

Timing hunk 3.1 (Harnessimp): stock `ended at pass 1`, port `ended at pass 2`: NOT ALLOWED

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

Telnet differs for Harnessimp: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after 'By what name do you wish to be known? Password: '.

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


Terminal Type is ANSI (80 columns, 24 rows)
You have no unread notes.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 4.1 (changed) NOT ALLOWED @@
- [Hit Return to continue]
+ it Return to continue]
@@ hunk 4.2 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
@@ hunk 4.3 (port only) NOT ALLOWED @@
+
+
+Terminal Type is ANSI (80 columns, 24 rows)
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

Telnet differs for Harnessmort: stock WILL ECHO after 'Give me a password for Harnessmort: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Harnessmort: ', WILL ECHO after 'Give me a password for Harnessmort: Please retype password: ', WONT ECHO after 'Give me a password for Harnessmort: Please retype password: '.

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
Give me a password for Harnessmort:␠
Please retype password:␠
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
Give me a password for Harnessmort: Please retype password: The following races are available:
  human elf dwarf giant
What is your race (help for more information)? What is your sex (M/F)? Select a class [mage cleric thief warrior ]:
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


Terminal Type is ANSI (80 columns, 24 rows)
You have no unread notes.

&lt;20hp 100m 100mv&gt;</pre></td></tr></table>

```diff
@@ hunk 8.1 (changed) NOT ALLOWED @@
-Give me a password for Harnessmort:␠
-Please retype password:␠
-The following races are available:
+Give me a password for Harnessmort: Please retype password: The following races are available:
@@ hunk 8.2 (changed) NOT ALLOWED @@
-What is your race (help for more information)? What is your sex (M/F)? Select a class [mage cleric thief warrior]:
+What is your race (help for more information)? What is your sex (M/F)? Select a class [mage cleric thief warrior ]:
@@ hunk 8.3 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
@@ hunk 8.4 (port only) NOT ALLOWED @@
+
+
+Terminal Type is ANSI (80 columns, 24 rows)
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
RNG calls stock 94, port 94.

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
| 1.1 | login Harnessimp | changed | Give me a password for Harnessimp:␠ / Please retype passwor… | Give me a password for Harnessimp: Please retype password: … | DIVERGENCE | Task 11 | Stock writes \n\r when a new password is typed (comm.c 1751-1753, CON_GET_NEW_PASSWORD) and again on the retype (1782-1784, CON_CONFIRM_NEW_PASSWORD). The port's nanny con_get_new_password and con_confirm_new_password write none, so the next prompt shares the line. |
| 1.2 | login Harnessimp | changed | What is your race (help for more information)? What is your… | What is your race (help for more information)? What is your… | DIVERGENCE | Task 11 | The class list ends "warrior ]:" in the port. Stock joins the names with single spaces and no trailing one (comm.c 1884-1891). Port nanny.py 330-333 sends "%s " per class. |
| 1.3 | login Harnessimp | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | The motd's "[Hit Return to continue]" loses "[H": the port's color table reads it as a pyom code and sends ESC[H (cursor home, miniboa/colors.py 302). A real client sees the cursor jump. Root cause is help text going through color conversion, so the help sweep owns it; Task 11 sees it at every login. |
| 1.4 | login Harnessimp | port only | (none) |  /  / Terminal Type is ANSI (80 columns, 24 rows) | DIVERGENCE | Task 11 | The port's con_read_motd ends with \n\n and do_term(""). Stock CON_READ_MOTD (comm.c 2062-2130) prints no terminal line. The rulings keep the `term` command, not a line at login; if the owner counts this as part of `term`, it becomes PORT-DESIGN with an Allow. |
| 3.1 | Harnessimp: quit | timing | ended at pass 1 | ended at pass 2 | DIVERGENCE | Task 11 | `quit` closes the connection in pass 1 on stock and in pass 2 on the port; the text is the same. Stock do_quit calls close_socket in the pass the line runs (act_comm.c 1428). The controller ruled this a real divergence (fix round 1). |
| 4.1 | login Harnessimp | changed |  [Hit Return to continue] |  it Return to continue] | DIVERGENCE | Task 12 | Same "[H" color-code bug as 1.3, in the imotd that an immortal reads. |
| 4.2 | login Harnessimp | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same as 1.3: the motd after the imotd. |
| 4.3 | login Harnessimp | port only | (none) |  /  / Terminal Type is ANSI (80 columns, 24 rows) | DIVERGENCE | Task 11 | Same login terminal line as 1.4, for a returning character. |
| 8.1 | login Harnessmort | changed | Give me a password for Harnessmort:␠ / Please retype passwo… | Give me a password for Harnessmort: Please retype password:… | DIVERGENCE | Task 11 | Same missing \n\r after each new password as 1.1, for the second character. |
| 8.2 | login Harnessmort | changed | What is your race (help for more information)? What is your… | What is your race (help for more information)? What is your… | DIVERGENCE | Task 11 | Same class-list trailing space as 1.2. |
| 8.3 | login Harnessmort | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | Same "[H" color-code bug as 1.3. |
| 8.4 | login Harnessmort | port only | (none) |  /  / Terminal Type is ANSI (80 columns, 24 rows) | DIVERGENCE | Task 11 | Same login terminal line as 1.4. |

### Triage notes

- **No DRIFT START.** Every `rngcheck` agrees: 0 / 0 right after the seed, 22 / 22 after the mortal's creation and again after the commands, and 94 / 94 after the save and its wait.
- **The wait after `save` matches.** `wait_out` (step 19) took 49 passes on both servers: stock's `WAIT_STATE(ch, 4 * PULSE_VIOLENCE)` (act_comm.c 1456) is 48 passes, and the empty line runs in the pass after it ends.
- **No lagged step.** Every command's prompt came in pass 1 on both servers. The final drain ran 60 quiet passes and caught no late output.
- **Telnet differs (steps 1, 4 and 8, a note only).**
  - Stock sends IAC WILL ECHO after the password prompt, and IAC WONT ECHO at the start of the next line, after its \n\r.
  - The port also sends IAC DO TTYPE and IAC DO NAWS after the greeting, and a second IAC WILL ECHO at the retype prompt.
  - The port sends its IAC WONT ECHO on the password line: the place follows hunks 1.1 and 8.1, the missing \n\r.
  - The client answers none of them, so the port keeps its defaults (ANSI, 80 columns, 24 rows).
  - Neither server sends GA: COMM_TELNET_GA is off for new characters (item 26).
- **Fixed in the harness, not the port.** The port's first-player promotion (nanny.py 663-676) makes the first character in an empty player dir an implementor. Stock has no such promotion, and a live player dir is never empty, so the runner keeps a marker file in the port's temp player dir. No Global Constraints ruling names this port extra.
- **Greeting.** Both servers' greetings are stripped up to "By what name", as the brief says.
- The run is reproducible: a second run with the same seed gave a byte-identical report.
