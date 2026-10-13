# Differential run: `imm_info`

| | |
|---|---|
| Scenario | `imm_info` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3d1cb7f |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing), 9 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8, 10, 80 |
| Steps | 191, 302 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 1600 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | login Viewer | 13 / 13 |  | telnet |
| 9 | Viewer: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Otherone | 13 / 13 |  | telnet |
| 11 | Otherone: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: load mob 3709 | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: load obj 3700 1 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 35 / 35 | same |
| 16 | Harnessimp: rngseed 1601 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: wizhelp | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 18 | Harnessimp: imotd | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: stat | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: stat room 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: stat room 99999 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: stat obj | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: stat obj mace | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: stat obj nosuchthing | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: stat mob | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: stat mob rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: stat char viewer | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: stat mob nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: stat viewer | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: stat mace | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: stat rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: stat 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: stat nosuchthing | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1066 / 1066 | same |
| 36 | Harnessimp: rngseed 1602 | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: vnum | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: vnum obj mace | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: vnum obj | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: vnum obj nosuchthing | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: vnum mob rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: vnum char acolyte | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: vnum mob nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: vnum skill fireball | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: vnum spell sanctuary | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: vnum skill nosuchskill | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: vnum skill all | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: vnum fido | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: vnum nosuchthing | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: owhere | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: owhere mace | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: owhere diploma | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: owhere nosuchthing | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: mwhere | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: mwhere rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: mwhere viewer | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: mwhere nosuchone | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: mwhere cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: mwhere fido | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: owhere sword | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: owhere key | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: memory | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 63 | Harnessimp: sockets | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 64 | Harnessimp: sockets viewer | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 65 | Harnessimp: sockets nobody | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 121 / 121 | same |
| 67 | Harnessimp: rngseed 1603 | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: wiznet | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: wiznet | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: wiznet status | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: wiznet show | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: wiznet on | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: wiznet logins | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: wiznet sites | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: wiznet links | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: wiznet prefix | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: wiznet nosuchoption | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: wiznet status | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Otherone: quit | 1 (closed) / 1 (closed) |  | same |
| 80 | login Otherone | 5 / 5 |  | 1 allowed, telnet |
| 81 | Otherone: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: wiznet prefix | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: wiznet logins | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: wiznet off | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: wiznet status | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: wiznet on | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 41 / 41 | same |
| 88 | Harnessimp: rngseed 1604 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: incognito | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Viewer: look | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Viewer: who | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: incognito | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: incognito 1 | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: incognito 61 | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: incognito 20 | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Viewer: who | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Viewer: north | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Viewer: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 101 | Viewer: who | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Viewer: where | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Viewer: south | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Viewer: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 105 | Harnessimp: incognito | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: wizinvis | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Viewer: look | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Viewer: who | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: say Can you hear me? | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: wizinvis | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: wizinvis 0 | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: wizinvis 70 | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: invis 5 | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Viewer: look | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: invis | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Viewer: look | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 38 / 38 | same |
| 118 | Harnessimp: rngseed 1605 | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: poofin | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: poofout | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: goto 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: poofin arrives in a puff of smoke. | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: poofin Harnessimp arrives in a puff of smoke. | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: poofout Harnessimp leaves in a hurry. | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: poofin | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: poofout | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: goto viewer | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: wizinvis | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: goto viewer | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: wizinvis | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: goto | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: goto 99999 | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: goto nosuchplace | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: goto rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: goto 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: violate 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: transfer viewer 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: transfer otherone 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: goto 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: goto viewer | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: violate | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: violate 99999 | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: violate 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: goto 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: transfer viewer | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: transfer otherone | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 422 / 422 | same |
| 152 | Harnessimp: rngseed 1606 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: at | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: at 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: at 3001 look | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: at 99999 look | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: at nosuchplace look | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: at viewer say At the viewer. | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: at rabbit look | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: at mace look | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: at pit look | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: at 3.pit look | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: at 3001 north | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 165 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: transfer viewer 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: transfer otherone 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: at 3161 look | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: transfer viewer | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: transfer otherone | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1102 / 1102 | same |
| 173 | Harnessimp: rngseed 1607 | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: prefi | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: prefix | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: prefix say | 2 / 2 |  | 1 allowed |
| 178 | Harnessimp: Hello with a prefix. | 2 / 2 |  | same |
| 179 | Harnessimp: prefix emote | 2 / 2 |  | 1 allowed |
| 180 | Harnessimp: waves with a prefix. | 2 / 2 |  | same |
| 181 | Harnessimp: prefix | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: prefix | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: smote | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: smote waves. | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: smote Harnessimp waves at Viewer. | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: smote Harnessimp takes Viewer's hat and Otherone's coat. | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: smote Harnessimp sees Viewer and Otherone near Oth | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 188 | Harnessimp: smote Harnessimp sees Viewer and Otherone near Vie | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Viewer: smote Viewer cannot. | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 196 / 196 | same |
| 191 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 1600`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1600.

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

### Step 8: `login Viewer`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Viewer: stock WILL ECHO after 'Give me a password for Viewer: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Viewer: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer has entered the game.

<<20>>
```

</details>

#### Viewer

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Viewer (Y/N)? New character.
Give me a password for Viewer:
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

### Step 9: `Viewer: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `login Otherone`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Otherone: stock WILL ECHO after 'Give me a password for Otherone: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Otherone: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Otherone has entered the game.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Otherone has entered the game.

<<20>>
```

</details>

#### Otherone

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Otherone (Y/N)? New character.
Give me a password for Otherone:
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
Viewer the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 11: `Otherone: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Otherone

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 13: `Harnessimp: load mob 3709`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the rabbit!

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the rabbit!

<<20>>
```

</details>

### Step 14: `Harnessimp: load obj 3700 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a sub issue mace!

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a sub issue mace!

<<20>>
```

</details>

### Step 15: `Harnessimp: rngstat`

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

### Step 16: `Harnessimp: rngseed 1601`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1601.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 17: `Harnessimp: wizhelp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>at          goto        guild       sockets     wizhelp     advance
trust       violate     allow       ban         deny        disconnect
flag        freeze      permban     protect     reboot      set
shutdown    wizlock     force       load        newlock     nochannels
noemote     noshout     notell      pecho       pardon      purge
restore     slay        teleport    transfer    poofin      poofout
gecho       holylight   incognito   log         memory      mwhere
owhere      peace       penalty     echo        return      snoop
stat        string      switch      wizinvis    vnum        zecho
clone       wiznet      immtalk     imotd       smote       prefix
rngseed     rngstat

&lt;&lt;20&gt;&gt;</pre></td><td><pre>at          goto        guild       sockets     wizhelp     advance
trust       violate     allow       ban         deny        disconnect
flag        freeze      permban     protect     reboot      set
shutdown    wizlock     force       load        newlock     nochannels
noemote     noshout     notell      pecho       pardon      purge
restore     slay        teleport    transfer    poofin      poofout
gecho       holylight   incognito   log         memory      mwhere
owhere      peace       penalty     echo        return      snoop
stat        string      switch      wizinvis    vnum        zecho
clone       wiznet      immtalk     imotd       smote       prefix
apickle     debug       freset      mfind       mload       mset␠␠␠
mstat       ofind       oload       omni        oset        ostat␠␠␠␠␠␠␠
reload      rngseed     rngstat     rstat       slookup     sset␠␠␠␠␠␠␠␠
tabledump   tableload␠␠␠

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 17.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The immortal tools `apickle`, `debug`, `freset`, `mfind`, `mload`, `mset`, `mstat`, `ofind`, `oload`, `omni` (with PLR_OMNI; item 7), `oset`, `ostat`, `reload`, `rstat`, `slookup`, `sset`, `tabledump` and `tableload`". Stock interp.c do_wizhelp 772-794 lists cmd_table in order, six to a line; the harness commands rngseed and rngstat end stock's list, and the port's tools join that last line. @@
-rngseed     rngstat
+apickle     debug       freset      mfind       mload       mset␠␠␠
+mstat       ofind       oload       omni        oset        ostat␠␠␠␠␠␠␠
+reload      rngseed     rngstat     rstat       slookup     sset␠␠␠␠␠␠␠␠
+tabledump   tableload␠␠␠
```

### Step 18: `Harnessimp: imotd`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Welcome Immortal!

You are responsible for following the laws of immortal behavior. These can
be found by typing 'help laws' or 'help commandments'.

* Excessive loading is not allowed, and is grounds for deletion.

* Asking for promotion is grounds for instant deletion.

* Type 'help jobs' to get some idea of what you should be doing.

 [Hit Return to continue]

<<20>>
```

</details>

### Step 19: `Harnessimp: stat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax:
  stat <name>
  stat obj <name>
  stat mob <name>
  stat room <number>

<<20>>
```

</details>

### Step 20: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Entrance to Mud School'
Area: 'mud school'
Vnum: 3700  Sector: 0  Light: 3  Healing: 100  Mana: 100
Room flags: 12.
Description:
This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Characters: rabbit otherone viewer harnessimp.
Objects:   .
Door: 0.  To: 3757.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the doorway into the Mud School Building.
Door: 2.  To: 3744.  Key: -1.  Exit flags: 3.
Keyword: 'door'.  Description: You see the one way door into the Arena of Mud School.
Door: 5.  To: 3001.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the Temple of Midgaard.

<<20>>
```

</details>

### Step 21: `Harnessimp: stat room 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: 'The Temple Of Mota'
Area: 'Midgaard'
Vnum: 3001  Sector: 0  Light: 0  Healing: 100  Mana: 100
Room flags: 262156.
Description:
You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
Extra description keywords: 'plaque'.
Characters: hassan.
Objects:   .
Door: 0.  To: 3054.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: At the northern end of the temple hall is a statue and a huge altar.
Door: 2.  To: 3005.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the temple square.
Door: 4.  To: 3700.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the entrance to Mud School.

<<20>>
```

</details>

### Step 22: `Harnessimp: stat room 99999`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such location.

<<20>>
```

</details>

### Step 23: `Harnessimp: stat obj`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Stat what?

<<20>>
```

</details>

### Step 24: `Harnessimp: stat obj mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name(s): mace sub merc
Vnum: 3700  Format: new  Type: weapon  Resets: 0
Short description: a sub issue mace
Long description: You see a sub issue mace here.
Wear bits: take wield
Extra bits: none
Number: 1/1  Weight: 60/60/60 (10th pounds)
Level: 1  Cost: 250  Condition: 0  Timer: 0
In room: 0  In object: (none)  Carried by: Harnessimp  Wear_loc: -1
Values: 4 1 6 7 0
Weapon type is mace/club
Damage is 1d6 (average 3)
Damage noun is pound.
Extra description keywords: 'mace'
Affects hit roll by 1, level 1.

<<20>>
```

</details>

### Step 25: `Harnessimp: stat obj nosuchthing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Nothing like that in hell, earth, or heaven.

<<20>>
```

</details>

### Step 26: `Harnessimp: stat mob`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Stat whom?

<<20>>
```

</details>

### Step 27: `Harnessimp: stat mob rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: rabbit
Vnum: 3709  Format: new  Race: rabbit  Group: 0  Sex: female  Room: 3700
Count: 3  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 13(13)  Con: 10(10)
Hp: 11/11  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 100  bash: 100  slash: 100  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d3  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy no_align
Comm: no_shout no_tell no_channels
Offense: dodge fast
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the rabbit
Long  description: A rabbit is bouncing around here.

<<20>>
```

</details>

### Step 28: `Harnessimp: stat char viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Viewer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3700
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 5  Carry weight: 14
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

### Step 29: `Harnessimp: stat mob nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 30: `Harnessimp: stat viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Viewer
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3700
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 5  Carry weight: 14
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

### Step 31: `Harnessimp: stat mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name(s): mace sub merc
Vnum: 3700  Format: new  Type: weapon  Resets: 0
Short description: a sub issue mace
Long description: You see a sub issue mace here.
Wear bits: take wield
Extra bits: none
Number: 1/1  Weight: 60/60/60 (10th pounds)
Level: 1  Cost: 250  Condition: 0  Timer: 0
In room: 0  In object: (none)  Carried by: Harnessimp  Wear_loc: -1
Values: 4 1 6 7 0
Weapon type is mace/club
Damage is 1d6 (average 3)
Damage noun is pound.
Extra description keywords: 'mace'
Affects hit roll by 1, level 1.

<<20>>
```

</details>

### Step 32: `Harnessimp: stat rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name(s): rabbit roast wabbit
Vnum: 309  Format: new  Type: food  Resets: 1
Short description: a rabbit roast
Long description: You see a deliciously looking rabbit roast.
Wear bits: take
Extra bits: none
Number: 1/1  Weight: 50/50/50 (10th pounds)
Level: 0  Cost: 0  Condition: 0  Timer: 0
In room: 331  In object: (none)  Carried by: (none)  Wear_loc: -1
Values: 24 24 0 0 0
Extra description keywords: 'roast rabbit wabbit'

<<20>>
```

</details>

### Step 33: `Harnessimp: stat 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: 'The Temple Of Mota'
Area: 'Midgaard'
Vnum: 3001  Sector: 0  Light: 0  Healing: 100  Mana: 100
Room flags: 262156.
Description:
You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
Extra description keywords: 'plaque'.
Characters: hassan.
Objects:   .
Door: 0.  To: 3054.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: At the northern end of the temple hall is a statue and a huge altar.
Door: 2.  To: 3005.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the temple square.
Door: 4.  To: 3700.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the entrance to Mud School.

<<20>>
```

</details>

### Step 34: `Harnessimp: stat nosuchthing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Nothing by that name found anywhere.

<<20>>
```

</details>

### Step 35: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1066, port 1066.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 36: `Harnessimp: rngseed 1602`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1602.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 37: `Harnessimp: vnum`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Syntax:
  vnum obj <name>
  vnum mob <name>
  vnum skill <skill or spell>

<<20>>
```

</details>

### Step 38: `Harnessimp: vnum obj mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
[ 1602] the fine mace
[ 2314] a huge mace named "Dawnbringer"
[ 2323] a huge mithril mace
[ 3024] a mace
[ 3352] a standard issue mace
[ 3700] a sub issue mace
[ 4057] a heavy iron mace
[ 5318] an imperial mace
[ 7201] the large mace
[ 7202] the small mace
[ 8700] an egyptian mace

<<20>>
```

</details>

### Step 39: `Harnessimp: vnum obj`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Find what?

<<20>>
```

</details>

### Step 40: `Harnessimp: vnum obj nosuchthing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No objects by that name.

<<20>>
```

</details>

### Step 41: `Harnessimp: vnum mob rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
[  309] the cute rabbit
[ 3709] the rabbit
[ 5325] a small bunny
[ 6003] the ferocious rabbit
[ 8907] a small bunny

<<20>>
```

</details>

### Step 42: `Harnessimp: vnum char acolyte`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
[ 3700] the acolyte of Zump

<<20>>
```

</details>

### Step 43: `Harnessimp: vnum mob nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No mobiles by that name.

<<20>>
```

</details>

### Step 44: `Harnessimp: vnum skill fireball`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Sn:  47  Slot:  26  Skill/spell: 'fireball'

<<20>>
```

</details>

### Step 45: `Harnessimp: vnum spell sanctuary`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Sn:  80  Slot:  36  Skill/spell: 'sanctuary'

<<20>>
```

</details>

### Step 46: `Harnessimp: vnum skill nosuchskill`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such skill or spell.

<<20>>
```

</details>

### Step 47: `Harnessimp: vnum skill all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (137 lines).

<details><summary>output</summary>

```text
Sn:   0  Slot:   0  Skill/spell: 'reserved'
Sn:   1  Slot:  70  Skill/spell: 'acid blast'
Sn:   2  Slot:   1  Skill/spell: 'armor'
Sn:   3  Slot:   3  Skill/spell: 'bless'
Sn:   4  Slot:   4  Skill/spell: 'blindness'
Sn:   5  Slot:   5  Skill/spell: 'burning hands'
Sn:   6  Slot:   6  Skill/spell: 'call lightning'
Sn:   7  Slot: 509  Skill/spell: 'calm'
Sn:   8  Slot: 507  Skill/spell: 'cancellation'
Sn:   9  Slot:  63  Skill/spell: 'cause critical'
Sn:  10  Slot:  62  Skill/spell: 'cause light'
Sn:  11  Slot:  64  Skill/spell: 'cause serious'
Sn:  12  Slot: 500  Skill/spell: 'chain lightning'
Sn:  13  Slot:  82  Skill/spell: 'change sex'
Sn:  14  Slot:   7  Skill/spell: 'charm person'
Sn:  15  Slot:   8  Skill/spell: 'chill touch'
Sn:  16  Slot:  10  Skill/spell: 'colour spray'
Sn:  17  Slot:  57  Skill/spell: 'continual light'
Sn:  18  Slot:  11  Skill/spell: 'control weather'
Sn:  19  Slot:  12  Skill/spell: 'create food'
Sn:  20  Slot: 511  Skill/spell: 'create rose'
Sn:  21  Slot:  80  Skill/spell: 'create spring'
Sn:  22  Slot:  13  Skill/spell: 'create water'
Sn:  23  Slot:  14  Skill/spell: 'cure blindness'
Sn:  24  Slot:  15  Skill/spell: 'cure critical'
Sn:  25  Slot: 501  Skill/spell: 'cure disease'
Sn:  26  Slot:  16  Skill/spell: 'cure light'
Sn:  27  Slot:  43  Skill/spell: 'cure poison'
Sn:  28  Slot:  61  Skill/spell: 'cure serious'
Sn:  29  Slot:  17  Skill/spell: 'curse'
Sn:  30  Slot: 505  Skill/spell: 'demonfire'
Sn:  31  Slot:  18  Skill/spell: 'detect evil'
Sn:  32  Slot: 513  Skill/spell: 'detect good'
Sn:  33  Slot:  44  Skill/spell: 'detect hidden'
Sn:  34  Slot:  19  Skill/spell: 'detect invis'
Sn:  35  Slot:  20  Skill/spell: 'detect magic'
Sn:  36  Slot:  21  Skill/spell: 'detect poison'
Sn:  37  Slot:  22  Skill/spell: 'dispel evil'
Sn:  38  Slot: 512  Skill/spell: 'dispel good'
Sn:  39  Slot:  59  Skill/spell: 'dispel magic'
Sn:  40  Slot:  23  Skill/spell: 'earthquake'
Sn:  41  Slot: 510  Skill/spell: 'enchant armor'
Sn:  42  Slot:  24  Skill/spell: 'enchant weapon'
Sn:  43  Slot:  25  Skill/spell: 'energy drain'
Sn:  44  Slot:  72  Skill/spell: 'faerie fire'
Sn:  45  Slot:  73  Skill/spell: 'faerie fog'
Sn:  46  Slot: 521  Skill/spell: 'farsight'
Sn:  47  Slot:  26  Skill/spell: 'fireball'
Sn:  48  Slot: 523  Skill/spell: 'fireproof'
Sn:  49  Slot:  65  Skill/spell: 'flamestrike'
Sn:  50  Slot:  56  Skill/spell: 'fly'
Sn:  51  Slot: 522  Skill/spell: 'floating disc'
Sn:  52  Slot: 504  Skill/spell: 'frenzy'
Sn:  53  Slot:  83  Skill/spell: 'gate'
Sn:  54  Slot:  39  Skill/spell: 'giant strength'
Sn:  55  Slot:  27  Skill/spell: 'harm'
Sn:  56  Slot: 502  Skill/spell: 'haste'
Sn:  57  Slot:  28  Skill/spell: 'heal'
Sn:  58  Slot: 516  Skill/spell: 'heat metal'
Sn:  59  Slot: 506  Skill/spell: 'holy word'
Sn:  60  Slot:  53  Skill/spell: 'identify'
Sn:  61  Slot:  77  Skill/spell: 'infravision'
Sn:  62  Slot:  29  Skill/spell: 'invisibility'
Sn:  63  Slot:  58  Skill/spell: 'know alignment'
Sn:  64  Slot:  30  Skill/spell: 'lightning bolt'
Sn:  65  Slot:  31  Skill/spell: 'locate object'
Sn:  66  Slot:  32  Skill/spell: 'magic missile'
Sn:  67  Slot: 508  Skill/spell: 'mass healing'
Sn:  68  Slot:  69  Skill/spell: 'mass invis'
Sn:  69  Slot: 520  Skill/spell: 'nexus'
Sn:  70  Slot:  74  Skill/spell: 'pass door'
Sn:  71  Slot: 503  Skill/spell: 'plague'
Sn:  72  Slot:  33  Skill/spell: 'poison'
Sn:  73  Slot: 519  Skill/spell: 'portal'
Sn:  74  Slot:  34  Skill/spell: 'protection evil'
Sn:  75  Slot: 514  Skill/spell: 'protection good'
Sn:  76  Slot: 518  Skill/spell: 'ray of truth'
Sn:  77  Slot: 517  Skill/spell: 'recharge'
Sn:  78  Slot:  81  Skill/spell: 'refresh'
Sn:  79  Slot:  35  Skill/spell: 'remove curse'
Sn:  80  Slot:  36  Skill/spell: 'sanctuary'
Sn:  81  Slot:  67  Skill/spell: 'shield'
Sn:  82  Slot:  53  Skill/spell: 'shocking grasp'
Sn:  83  Slot:  38  Skill/spell: 'sleep'
Sn:  84  Slot: 515  Skill/spell: 'slow'
Sn:  85  Slot:  66  Skill/spell: 'stone skin'
Sn:  86  Slot:  40  Skill/spell: 'summon'
Sn:  87  Slot:   2  Skill/spell: 'teleport'
Sn:  88  Slot:  41  Skill/spell: 'ventriloquate'
Sn:  89  Slot:  68  Skill/spell: 'weaken'
Sn:  90  Slot:  42  Skill/spell: 'word of recall'
Sn:  91  Slot: 200  Skill/spell: 'acid breath'
Sn:  92  Slot: 201  Skill/spell: 'fire breath'
Sn:  93  Slot: 202  Skill/spell: 'frost breath'
Sn:  94  Slot: 203  Skill/spell: 'gas breath'
Sn:  95  Slot: 204  Skill/spell: 'lightning breath'
Sn:  96  Slot: 401  Skill/spell: 'general purpose'
Sn:  97  Slot: 402  Skill/spell: 'high explosive'
Sn:  98  Slot:   0  Skill/spell: 'axe'
Sn:  99  Slot:   0  Skill/spell: 'dagger'
Sn: 100  Slot:   0  Skill/spell: 'flail'
Sn: 101  Slot:   0  Skill/spell: 'mace'
Sn: 102  Slot:   0  Skill/spell: 'polearm'
Sn: 103  Slot:   0  Skill/spell: 'shield block'
Sn: 104  Slot:   0  Skill/spell: 'spear'
Sn: 105  Slot:   0  Skill/spell: 'sword'
Sn: 106  Slot:   0  Skill/spell: 'whip'
Sn: 107  Slot:   0  Skill/spell: 'backstab'
Sn: 108  Slot:   0  Skill/spell: 'bash'
Sn: 109  Slot:   0  Skill/spell: 'berserk'
Sn: 110  Slot:   0  Skill/spell: 'dirt kicking'
Sn: 111  Slot:   0  Skill/spell: 'disarm'
Sn: 112  Slot:   0  Skill/spell: 'dodge'
Sn: 113  Slot:   0  Skill/spell: 'enhanced damage'
Sn: 114  Slot:   0  Skill/spell: 'envenom'
Sn: 115  Slot:   0  Skill/spell: 'hand to hand'
Sn: 116  Slot:   0  Skill/spell: 'kick'
Sn: 117  Slot:   0  Skill/spell: 'parry'
Sn: 118  Slot:   0  Skill/spell: 'rescue'
Sn: 119  Slot:   0  Skill/spell: 'trip'
Sn: 120  Slot:   0  Skill/spell: 'second attack'
Sn: 121  Slot:   0  Skill/spell: 'third attack'
Sn: 122  Slot:   0  Skill/spell: 'fast healing'
Sn: 123  Slot:   0  Skill/spell: 'haggle'
Sn: 124  Slot:   0  Skill/spell: 'hide'
Sn: 125  Slot:   0  Skill/spell: 'lore'
Sn: 126  Slot:   0  Skill/spell: 'meditation'
Sn: 127  Slot:   0  Skill/spell: 'peek'
Sn: 128  Slot:   0  Skill/spell: 'pick lock'
Sn: 129  Slot:   0  Skill/spell: 'sneak'
Sn: 130  Slot:   0  Skill/spell: 'steal'
Sn: 131  Slot:   0  Skill/spell: 'scrolls'
Sn: 132  Slot:   0  Skill/spell: 'staves'
Sn: 133  Slot:   0  Skill/spell: 'wands'
Sn: 134  Slot:   0  Skill/spell: 'recall'

<<20>>
```

</details>

### Step 48: `Harnessimp: vnum fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 3062] the beastly fido
[ 5333] the beastly fido
[ 9401] The mutant beastly fido
No objects by that name.

<<20>>
```

</details>

### Step 49: `Harnessimp: vnum nosuchthing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
No mobiles by that name.
No objects by that name.

<<20>>
```

</details>

### Step 50: `Harnessimp: owhere`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Find what?

<<20>>
```

</details>

### Step 51: `Harnessimp: owhere mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
  1) a sub issue mace is carried by Harnessimp [Room 3700]
  2) the fine mace is carried by the gargoyle shaman [Room 1638]
  3) the small mace is carried by the junior mindflayer [Room 7207]
  4) the small mace is carried by the junior mindflayer [Room 7205]
  5) the large mace is carried by the senior mindflayer [Room 7203]
  6) an egyptian mace is carried by A pyramid watcher [Room 8740]
  7) an egyptian mace is carried by A pyramid watcher [Room 8737]
  8) an egyptian mace is carried by A pyramid watcher [Room 8709]
  9) a heavy iron mace is carried by the orc [Room 4124]
 10) a heavy iron mace is carried by the warrior [Room 4055]
 11) an imperial mace is carried by an imperial cityguard [Room 5352]
 12) an imperial mace is carried by an imperial cityguard [Room 5341]
 13) an imperial mace is carried by an imperial cityguard [Room 5331]
 14) an imperial mace is carried by an imperial cityguard [Room 5315]
 15) an imperial mace is carried by an imperial cityguard [Room 5307]
 16) an imperial mace is carried by an imperial cityguard [Room 5300]
 17) an imperial mace is carried by an imperial cityguard [Room 5300]
 18) an imperial mace is carried by An imperial cityguard [Room 5335]
 19) a huge mithril mace is carried by Sumaron [Room 2390]
 20) a huge mace named "Dawnbringer" is carried by Tyrgoth [Room 2374]
 21) a mace is carried by the weaponsmith [Room 3011]

<<20>>
```

</details>

### Step 52: `Harnessimp: owhere diploma`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
  1) a mud school diploma is carried by the diploma beast [Room 3721]

<<20>>
```

</details>

### Step 53: `Harnessimp: owhere nosuchthing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Nothing like that in heaven or earth.

<<20>>
```

</details>

### Step 54: `Harnessimp: mwhere`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
  1) Otherone is in Entrance to Mud School [3700]
  2) Viewer is in Entrance to Mud School [3700]
  3) Harnessimp is in Entrance to Mud School [3700]

<<20>>
```

</details>

### Step 55: `Harnessimp: mwhere rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
  1) [ 3709] the rabbit                   [ 3700] Entrance to Mud School
  2) [ 3709] the rabbit                   [ 3729] Arena
  3) [ 3709] the rabbit                   [ 3734] Center of Arena
  4) [ 5325] a small bunny                [ 5373] The sunny field
  5) [ 8907] a small bunny                [ 8903] A clearing in the woods
  6) [ 8907] a small bunny                [ 8903] A clearing in the woods
  7) [  309] the cute rabbit              [ 6015] A small path in the dense forest
  8) [  309] the cute rabbit              [ 6012] An intersection in the dense forest
  9) [  309] the cute rabbit              [  334] The ancient path
 10) [  309] the cute rabbit              [  318] Grassy plains
 11) [  309] the cute rabbit              [  324] The steep foothills

<<20>>
```

</details>

### Step 56: `Harnessimp: mwhere viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
  1) [    0] Viewer                       [ 3700] Entrance to Mud School

<<20>>
```

</details>

### Step 57: `Harnessimp: mwhere nosuchone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You didn't find any nosuchone.

<<20>>
```

</details>

### Step 58: `Harnessimp: mwhere cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (69 lines).

<details><summary>output</summary>

```text
  1) [ 9403] The Cityguard head           [ 9424] Secondary Assembly Line
  2) [ 9403] The Cityguard head           [ 9423] Secondary Assembly Line
  3) [ 9403] The Cityguard head           [ 9422] Secondary Assembly Line
  4) [ 9403] The Cityguard head           [ 9421] Secondary Assembly Line
  5) [ 9403] The Cityguard head           [ 9414] Mob Factory Reject Room
  6) [ 9403] The Cityguard head           [ 9410] Mob Factory Inspection Room
  7) [ 9403] The Cityguard head           [ 9406] Mob Factory Storage Area
  8) [ 5331] the cityguard                [ 5381] Market Square
  9) [ 5334] the cityguard                [ 5384] Inside the East Gate of Midgaard
 10) [ 5303] an imperial cityguard        [ 5352] Under a watchtower
 11) [ 5303] an imperial cityguard        [ 5350] The Temple of Thalos
 12) [ 5303] an imperial cityguard        [ 5341] Under a watchtower
 13) [ 5303] an imperial cityguard        [ 5334] The private gardens and courtyard of Thalos
 14) [ 5303] an imperial cityguard        [ 5331] South wing of the city hall
 15) [ 5303] an imperial cityguard        [ 5324] Under the watchtower
 16) [ 5303] an imperial cityguard        [ 5315] Under another grand watchtower
 17) [ 5303] an imperial cityguard        [ 5313] A side street
 18) [ 5303] an imperial cityguard        [ 5307] The market place
 19) [ 5303] an imperial cityguard        [ 5304] A Garden Path
 20) [ 5303] an imperial cityguard        [ 5300] The Grand Gate of Thalos
 21) [ 5321] an imperial cityguard        [ 5300] The Grand Gate of Thalos
 22) [ 5321] an imperial cityguard        [ 5300] The Grand Gate of Thalos
 23) [ 5320] An imperial cityguard        [ 5335] A small guard house
 24) [ 5320] An imperial cityguard        [ 5335] A small guard house
 25) [ 5320] An imperial cityguard        [ 5335] A small guard house
 26) [ 3069] the cityguard                [ 3138] The Mayor's Office
 27) [ 3069] the cityguard                [ 3138] The Mayor's Office
 28) [ 3069] the cityguard                [ 3138] The Mayor's Office
 29) [ 3069] the cityguard                [ 3138] The Mayor's Office
 30) [ 3060] the cityguard                [ 3125] Emerald Avenue
 31) [ 3060] the cityguard                [ 3120] Road Crossing
 32) [ 3060] the cityguard                [ 3109] Small path in the park
 33) [ 3060] the cityguard                [ 3117] Emerald Avenue
 34) [ 3060] the cityguard                [ 3111] Park Road
 35) [ 3060] the cityguard                [ 3111] Park Road
 36) [ 3141] the cityguard                [ 3142] Captain's Office
 37) [ 3141] the cityguard                [ 3142] Captain's Office
 38) [ 3141] the cityguard                [ 3142] Captain's Office
 39) [ 3141] the cityguard                [ 3142] Captain's Office
 40) [ 3072] the cityguard                [ 3262] Inside the North Gate of Midgaard
 41) [ 3071] the cityguard                [ 3255] Inside the South Gate of Midgaard
 42) [ 3071] the cityguard                [ 3255] Inside the South Gate of Midgaard
 43) [ 3068] the cityguard                [ 3040] Inside the West Gate of Midgaard
 44) [ 3068] the cityguard                [ 3040] Inside the West Gate of Midgaard
 45) [ 3067] the cityguard                [ 3041] Inside the East Gate of Midgaard
 46) [ 3067] the cityguard                [ 3041] Inside the East Gate of Midgaard
 47) [ 3060] the cityguard                [ 3027] Entrance Hall to the Guild of Thieves
 48) [ 3060] the cityguard                [ 3021] Entrance Hall to the Guild of Swordsmen
 49) [ 3060] the cityguard                [ 3017] Entrance to Mage's Guild
 50) [ 3060] the cityguard                [ 3014] Market Square
 51) [ 3060] the cityguard                [ 3004] Entrance to Cleric's Guild
 52) [  634] the Ofcol cityguard          [  698] Inside the Entrance to the Golden Citadel
 53) [  634] the Ofcol cityguard          [  698] Inside the Entrance to the Golden Citadel
 54) [  634] the Ofcol cityguard          [  698] Inside the Entrance to the Golden Citadel
 55) [  623] the Ofcol cityguard          [  699] Outside the Entrance to the Golden Citadel
 56) [  623] the Ofcol cityguard          [  699] Outside the Entrance to the Golden Citadel
 57) [  623] the Ofcol cityguard          [  699] Outside the Entrance to the Golden Citadel
 58) [  603] Captain Jacklyn              [  699] Outside the Entrance to the Golden Citadel
 59) [  602] Captain Derrick              [  669] The Temple of Ofcol
 60) [  600] the Ofcol cityguard          [  637] Impy Way
 61) [  600] the Ofcol cityguard          [  667] Raff Way
 62) [  600] the Ofcol cityguard          [  647] Swiftest Way
 63) [  600] the Ofcol cityguard          [  642] The Big Intersection
 64) [  600] the Ofcol cityguard          [  650] Swiftest Way
 65) [  600] the Ofcol cityguard          [  601] The Big Intersection
 66) [  600] the Ofcol cityguard          [  604] The Leather Shop
 67) [  600] the Ofcol cityguard          [  608] Impy Way

<<20>>
```

</details>

### Step 59: `Harnessimp: mwhere fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
  1) [ 9401] The mutant beastly fido      [ 9422] Secondary Assembly Line
  2) [ 9401] The mutant beastly fido      [ 9418] Primary Assembly Line
  3) [ 9401] The mutant beastly fido      [ 9411] Mob Factory Inspection Room
  4) [ 9401] The mutant beastly fido      [ 9408] Mob Factory Cafeteria
  5) [ 9401] The mutant beastly fido      [ 9402] Mob Factory Storage Area
  6) [ 5333] the beastly fido             [ 5382] The Main Street
  7) [ 3062] the beastly fido             [ 3012] Main Street
  8) [ 3062] the beastly fido             [ 3016] The Main Street
  9) [ 3062] the beastly fido             [ 3025] The Common Square
 10) [ 3062] the beastly fido             [ 3024] Eastern End of Poor Alley

<<20>>
```

</details>

### Step 60: `Harnessimp: owhere sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (200 lines).

<details><summary>output</summary>

```text
  1) a sub issue sword is carried by Otherone [Room 3700]
  2) a sub issue sword is carried by Viewer [Room 3700]
  3) a sub issue sword is carried by Harnessimp [Room 3700]
  4) a steel broad sword is somewhere
  5) a steel broad sword is somewhere
  6) a steel broad sword is carried by the captain [Room 1646]
  7) a steel broad sword is carried by the savage minotaur [Room 1610]
  8) a steel broad sword is carried by the elite gargoyle [Room 1636]
  9) a steel broad sword is carried by the elite gargoyle [Room 1636]
 10) an elven longsword is carried by a valley elf scout [Room 7876]
 11) an elven longsword is carried by a valley elf scout [Room 7842]
 12) an elven longsword is carried by a valley elf scout [Room 7827]
 13) an elven longsword is carried by a valley elf scout [Room 7862]
 14) an elven longsword is carried by a valley elf scout [Room 7852]
 15) an elven longsword is carried by a valley elf sentry [Room 7848]
 16) an elven longsword is carried by a valley elf sentry [Room 7863]
 17) an elven longsword is carried by a valley elf sentry [Room 7856]
 18) an elven longsword is carried by a valley elf sentry [Room 7850]
 19) an elven longsword is carried by a valley elf sentry [Room 7848]
 20) an elven longsword is carried by a valley elf sentry [Room 7860]
 21) an elven longsword is carried by a valley elf sentry [Room 7866]
 22) an elven longsword is carried by a valley elf sentry [Room 7853]
 23) an elven longsword is carried by a valley elf [Room 7820]
 24) an elven longsword is carried by a valley elf [Room 7842]
 25) an elven longsword is carried by a valley elf [Room 7854]
 26) an elven longsword is carried by a valley elf [Room 7865]
 27) an elven longsword is carried by a valley elf [Room 7811]
 28) an elven longsword is carried by a valley elf [Room 7868]
 29) an elven longsword is carried by a valley elf [Room 7816]
 30) an elven longsword is carried by a valley elf [Room 7877]
 31) an elven longsword is carried by a valley elf [Room 7844]
 32) an elven longsword is carried by a valley elf [Room 7818]
 33) an elven longsword is carried by a valley elf [Room 7820]
 34) an elven longsword is carried by a valley elf [Room 7805]
 35) the Vorpal Blade is carried by skeletal warrior [Room 10428]
 36) the Vorpal Blade is carried by skeletal warrior [Room 10426]
 37) a short sword is carried by the ugly wererat [Room 7233]
 38) a short sword is carried by the ugly wererat [Room 7225]
 39) a short sword is carried by the ugly wererat [Room 7223]
 40) a short sword is carried by the ugly wererat [Room 7221]
 41) a short sword is carried by the ugly wererat [Room 7219]
 42) a short sword is carried by the ugly wererat [Room 7217]
 43) a short sword is carried by the ugly wererat [Room 7215]
 44) a short sword is carried by the ugly wererat [Room 7213]
 45) a short sword is carried by the ugly wererat [Room 7214]
 46) THE long sword is carried by Primus [Room 9020]
 47) a two-handed bastard sword is carried by Igor the weaponsmith [Room 9636]
 48) a broad sword is carried by the orc [Room 4160]
 49) a falchion is carried by the large hobgoblin [Room 4064]
 50) a broad sword is carried by the warrior [Room 4073]
 51) a long sword is carried by the large orc [Room 4022]
 52) a small sword is carried by the kobold [Room 4027]
 53) a small sword is carried by the kobold [Room 4013]
 54) a standard issue sword is carried by the cityguard [Room 5381]
 55) a standard issue sword is carried by the cityguard [Room 5384]
 56) an imperial sword is carried by an imperial cityguard [Room 5350]
 57) an imperial sword is carried by an imperial cityguard [Room 5334]
 58) an imperial sword is carried by an imperial cityguard [Room 5324]
 59) an imperial sword is carried by an imperial cityguard [Room 5313]
 60) an imperial sword is carried by an imperial cityguard [Room 5304]
 61) an imperial sword is carried by an imperial cityguard [Room 5300]
 62) an imperial sword is carried by An imperial cityguard [Room 5335]
 63) an imperial sword is carried by An imperial cityguard [Room 5335]
 64) a two-handed sword is carried by the stone golem [Room 5354]
 65) a two-handed sword is carried by the stone golem [Room 5348]
 66) a two-handed sword is carried by the stone golem [Room 5346]
 67) a two-handed sword is carried by the stone golem [Room 5347]
 68) a two-handed sword is carried by Gordon the Brave [Room 5336]
 69) a long sword is carried by the dark horseman [Room 3584]
 70) a long sword is carried by the dark horseman [Room 3583]
 71) a goblin's short sword is carried by the goblin lieutenant [Room 3556]
 72) a goblin's short sword is carried by the goblin lieutenant [Room 3551]
 73) a goblin's short sword is carried by the goblin [Room 3556]
 74) a goblin's short sword is carried by the goblin [Room 3513]
 75) a goblin's short sword is carried by the goblin [Room 3506]
 76) a goblin's short sword is carried by the goblin [Room 3509]
 77) a goblin's short sword is carried by the goblin [Room 3512]
 78) a goblin's short sword is carried by the goblin [Room 3512]
 79) a rusty claymore is carried by a gnoll [Room 8306]
 80) a wicked shortsword is somewhere
 81) a shortsword named "Nightbringer" is carried by Darkoth [Room 2373]
 82) a two-handed sword is carried by the High Minotaur Guard [Room 2379]
 83) a two-handed sword is carried by the High Minotaur Guard [Room 2380]
 84) a kopesh sword is carried by the Minotaur Citizen [Room 2370]
 85) a kopesh sword is carried by the Minotaur Citizen [Room 2364]
 86) a kopesh sword is carried by the Minotaur Citizen [Room 2365]
 87) a kopesh sword is carried by the Minotaur Citizen [Room 2367]
 88) a kopesh sword is carried by the Minotaur Citizen [Room 2363]
 89) a long sword is in The master Enchanter's chamber [Room 1382]
 90) an electrum sword is carried by the chief gnome [Room 1558]
 91) a gnome sword is carried by a gnome guard [Room 1534]
 92) a gnome sword is carried by a gnome guard [Room 1530]
 93) a gnome sword is carried by a gnome guard [Room 1530]
 94) a gnome sword is carried by a gnome guard [Room 1527]
 95) a long sword is carried by The drider [Room 5009]
 96) a long sword is carried by The dervish [Room 5031]
 97) a small sword is carried by The dervish [Room 5029]
 98) a small sword is carried by The dervish [Room 5027]
 99) a small sword is carried by The dervish [Room 5025]
100) a two-handed sword is carried by The stone golem [Room 5254]
101) a two-handed sword is carried by The stone golem [Room 5248]
102) a two-handed sword is carried by The stone golem [Room 5246]
103) a two-handed sword is carried by The stone golem [Room 5247]
104) an emerald sword is carried by the Draconian King [Room 2216]
105) the pitch-black flaming longsword is carried by The guardian vampire [Room 3460]
106) a rusty curved scimitar is carried by the bony skeleton [Room 3419]
107) a rusty curved scimitar is carried by the bony skeleton [Room 3410]
108) a rusty curved scimitar is carried by the bony skeleton [Room 3430]
109) a rusty curved scimitar is carried by the bony skeleton [Room 3441]
110) the sword Excalibur is in The holy place [Room 2032]
111) a templar's sword is carried by the templar officer [Room 2015]
112) a templar's sword is carried by the templar officer [Room 2018]
113) a templar's sword is carried by the templar officer [Room 2023]
114) a templar's sword is carried by the templar officer [Room 2016]
115) a templar's sword is carried by the templar officer [Room 2016]
116) a templar's sword is carried by a templar [Room 2023]
117) a templar's sword is carried by a templar [Room 2016]
118) a templar's sword is carried by a templar [Room 2009]
119) a templar's sword is carried by a templar [Room 2004]
120) a templar's sword is carried by a templar [Room 2003]
121) the neutralizer is carried by The vampire [Room 2052]
122) a sparking lightning sword is carried by The Lightning Ruler [Room 9252]
123) the unholy sword of the githyanki is somewhere
124) a thin two-handed sword is carried by A githyanki protector [Room 7776]
125) a thin two-handed sword is carried by A githyanki protector [Room 7776]
126) a silvery sword is carried by A warlock of the Gith [Room 7774]
127) a silvery sword is carried by A warlock of the Gith [Room 7774]
128) a silvery sword is carried by A warlock of the Gith [Room 7773]
129) a silvery sword is carried by A warlock of the Gith [Room 7764]
130) a thin two-handed sword is carried by A githyanki knight [Room 7755]
131) an extremely sharp and thin sword is carried by A githyanki guardian [Room 7769]
132) an extremely sharp and thin sword is carried by A githyanki guardian [Room 7767]
133) an extremely sharp and thin sword is carried by A githyanki guardian [Room 7765]
134) an extremely sharp and thin sword is carried by A githyanki guardian [Room 7751]
135) a thin two-handed sword is carried by A githyanki knight [Room 7730]
136) an extremely sharp and thin sword is carried by A githyanki warrior [Room 7727]
137) an extremely sharp and thin sword is carried by A githyanki warrior [Room 7723]
138) a long sword is carried by A poor soulless being [Room 7722]
139) a long sword is carried by A poor soulless being [Room 7721]
140) a long sword is carried by A poor soulless being [Room 7720]
141) a long sword is carried by A poor soulless being [Room 7719]
142) a long sword is carried by A poor soulless being [Room 7718]
143) a long sword is carried by A poor soulless being [Room 7717]
144) a long sword is carried by A poor soulless being [Room 7716]
145) a long sword is carried by A poor soulless being [Room 7715]
146) a long sword is carried by A poor soulless being [Room 7714]
147) a long sword is carried by A poor soulless being [Room 7713]
148) a standard issue sword is somewhere
149) a standard issue sword is somewhere
150) a standard issue sword is somewhere
151) a standard issue sword is somewhere
152) a long sword is carried by the mayor [Room 3138]
153) a standard issue sword is carried by the cityguard [Room 3125]
154) a standard issue sword is carried by the cityguard [Room 3120]
155) a standard issue sword is carried by the cityguard [Room 3109]
156) a standard issue sword is carried by the cityguard [Room 3117]
157) a standard issue sword is carried by the cityguard [Room 3111]
158) a standard issue sword is carried by the cityguard [Room 3111]
159) a standard issue sword is carried by the cityguard [Room 3142]
160) a standard issue sword is carried by the cityguard [Room 3142]
161) a standard issue sword is carried by the cityguard [Room 3142]
162) a standard issue sword is carried by the cityguard [Room 3142]
163) a standard issue sword is carried by the captain [Room 3142]
164) a small sword is carried by the vagabond [Room 3026]
165) a standard issue sword is carried by the cityguard [Room 3262]
166) a standard issue sword is carried by the cityguard [Room 3255]
167) a standard issue sword is carried by the cityguard [Room 3255]
168) a standard issue sword is carried by the cityguard [Room 3040]
169) a standard issue sword is carried by the cityguard [Room 3040]
170) a standard issue sword is carried by the cityguard [Room 3041]
171) a standard issue sword is carried by the cityguard [Room 3041]
172) a standard issue sword is carried by the cityguard [Room 3027]
173) a standard issue sword is carried by the cityguard [Room 3021]
174) a standard issue sword is carried by the cityguard [Room 3017]
175) a standard issue sword is carried by the cityguard [Room 3014]
176) a standard issue sword is carried by the cityguard [Room 3004]
177) a glowing long sword is carried by the knight [Room 3021]
178) a glowing long sword is somewhere
179) a long sword is carried by Filthy [Room 3048]
180) a long sword is carried by the waiter [Room 3028]
181) a long sword is carried by the waiter [Room 3022]
182) a long sword is carried by the waiter [Room 3018]
183) a long sword is carried by the waiter [Room 3003]
184) a long sword is carried by the bartender [Room 3007]
185) a long sword is carried by the baker [Room 3009]
186) a long sword is carried by the grocer [Room 3010]
187) a long sword is carried by the armourer [Room 3020]
188) a long sword is carried by the weaponsmith [Room 3011]
189) a long sword is carried by the weaponsmith [Room 3011]
190) a small sword is carried by the weaponsmith [Room 3011]
191) holy Avenger is carried by Marshall Diana [Room 601]
192) a claymore is carried by the Ofcol cityguard [Room 637]
193) a claymore is carried by the Ofcol cityguard [Room 647]
194) a claymore is carried by the Ofcol cityguard [Room 642]
195) a claymore is carried by the Ofcol cityguard [Room 650]
196) a claymore is carried by the Ofcol cityguard [Room 601]
197) a claymore is carried by the Ofcol cityguard [Room 604]
198) a claymore is carried by the Ofcol cityguard [Room 608]

<<20>>
```

</details>

### Step 61: `Harnessimp: owhere key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (67 lines).

<details><summary>output</summary>

```text
  1) a strange key is carried by an evil wight [Room 1634]
  2) a key is carried by the pyrohydra [Room 7880]
  3) a key is carried by a valley elf elder [Room 7845]
  4) a small key is carried by Papa Smurf [Room 125]
  5) a tiny key is carried by Smurfette [Room 129]
  6) a key is carried by the big creature [Room 3720]
  7) a small brass key is carried by the Grand Knight of paladins [Room 7900]
  8) a black key is carried by the master mindflayer [Room 7201]
  9) a Cell key is somewhere
 10) the jail key is carried by the jailer [Room 9691]
 11) the Key to the City of New Thalos is carried by the mayor [Room 9654]
 12) the palace key of New Thalos is carried by the tax collector [Room 9506]
 13) a key card is carried by Ernie Ramirez [Room 8021]
 14) a vault key is carried by Wallaby Gleep [Room 8027]
 15) a grey key is carried by the Minotaur Ring-Keeper [Room 2387]
 16) a green key is carried by the Minotaur Ring-Keeper [Room 2387]
 17) a maroon key is carried by the Minotaur Ring-Keeper [Room 2387]
 18) a yellow key is carried by the Minotaur Ring-Keeper [Room 2387]
 19) a brown key is carried by the Minotaur Ring-Keeper [Room 2387]
 20) a white key is carried by the Minotaur Ring-Keeper [Room 2387]
 21) a black key is carried by the Minotaur Ring-Keeper [Room 2387]
 22) a red key is carried by the Minotaur Ring-Keeper [Room 2387]
 23) a multi-colored key ring is carried by the Minotaur Ring-Keeper [Room 2387]
 24) a runed key is carried by the Elite Minotaur Guard [Room 2385]
 25) the keep key is carried by the Minotaur Gatekeeper [Room 2377]
 26) an intricately carved key is carried by The Grand Mistress [Room 1477]
 27) a silvery key is carried by the master spell binder [Room 1402]
 28) a small key is carried by the Enchanter [Room 1382]
 29) an old key is carried by the Jailor [Room 1328]
 30) a dirty key is carried by the troll [Room 1545]
 31) a bloody key is carried by a gnome guard [Room 1519]
 32) a golden key is carried by the brass dragon [Room 5065]
 33) a mine key is in Bedroom [Room 6532]
 34) a castle key is carried by the dwarf [Room 6523]
 35) a deep green key is carried by the wraith [Room 6527]
 36) a deep green key is carried by the dwarven guard [Room 6540]
 37) a deep green key is carried by the dwarven guard [Room 6505]
 38) a platinum key is carried by the Ancient Green Dragon [Room 2230]
 39) a tarnished gold key is carried by the Great Red Dragon [Room 2226]
 40) a ruby key is carried by the Draconian King [Room 2216]
 41) a black key is carried by a concubine [Room 2212]
 42) a white key is carried by a concubine [Room 2212]
 43) a grey key is carried by a large hydra [Room 2208]
 44) a steel key is carried by the dragon hatchling [Room 2201]
 45) a queerly shaped rod is in The Lower Chambers and Tombs of the Undead [Room 3448]
 46) a heavy iron key is carried by the spirit of King Crotus [Room 3424]
 47) a large black dirty key is carried by Snapper Joe [Room 3449]
 48) key to the coffin is carried by The guardian vampire [Room 3460]
 49) a silver key is carried by the priest [Room 3405]
 50) a glowing key is carried by the grand templar [Room 2025]
 51) a small brass key is in Inside the cabin [Room 6010]
 52) a key is carried by the cityguard [Room 3111]
 53) a key is in Captain's Office [Room 3142]
 54) a steel key is carried by the captain [Room 3142]
 55) a key is carried by the captain [Room 3142]
 56) a key is carried by the sexton [Room 3106]
 57) a house key is carried by the maid [Room 643]
 58) a house key is carried by the maid [Room 629]
 59) a house key is carried by the maid [Room 627]
 60) the citadel key is carried by the Ofcol cityguard [Room 698]
 61) the citadel key is carried by the Ofcol cityguard [Room 698]
 62) the citadel key is carried by the Ofcol cityguard [Room 698]
 63) the citadel key is carried by the Ofcol cityguard [Room 699]
 64) the citadel key is carried by the Ofcol cityguard [Room 699]
 65) the citadel key is carried by the Ofcol cityguard [Room 699]

<<20>>
```

</details>

### Step 62: `Harnessimp: memory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>Affects   743
Areas      48
ExDes    1115
Exits    7320
Helps     248
Socials   244
Mobs      986(986 new format)
(in use) 2176
Objs     1265(1265 new format)
Resets   5096
Rooms    3126
Shops      62
Strings 17058 strings of 1382899 bytes (max 1413120).
Perms   28628 blocks  of 2981192 bytes.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>Affects   743
Areas      48
ExDes    1115
Exits    7320
Helps     251
Socials   244
Mobs      986(986 new format)
(in use) 2176
Objs     1265(1265 new format)
Resets   5096
Rooms    3126
Shops      62

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 62.1 (changed) allowed: PORT-DESIGN. The "Port-only helps" ruling: "help entries the port adds for its own or stock immortal commands (for example DEBUG, SSET, OWHERE) are kept as port design". Stock has no such help. @@
-Helps     248
+Helps     251
@@ hunk 62.2 (stock only) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. @@
-Strings 17058 strings of 1382899 bytes (max 1413120).
-Perms   28628 blocks  of 2981192 bytes.
```

### Step 63: `Harnessimp: sockets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[  8  0] Otherone@localhost
[  7  0] Viewer@localhost
[  5  0] Harnessimp@localhost
3 users

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[ 10  0] Otherone@127.0.0.1
[  9  0] Viewer@127.0.0.1
[  7  0] Harnessimp@127.0.0.1
3 users

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 63.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[  8  0] Otherone@localhost
-[  7  0] Viewer@localhost
-[  5  0] Harnessimp@localhost
+[ 10  0] Otherone@127.0.0.1
+[  9  0] Viewer@127.0.0.1
+[  7  0] Harnessimp@127.0.0.1
```

### Step 64: `Harnessimp: sockets viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[  7  0] Viewer@localhost
1 user

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[  9  0] Viewer@127.0.0.1
1 user

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 64.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[  7  0] Viewer@localhost
+[  9  0] Viewer@127.0.0.1
```

### Step 65: `Harnessimp: sockets nobody`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No one by that name is connected.

<<20>>
```

</details>

### Step 66: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 121, port 121.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 67: `Harnessimp: rngseed 1603`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1603.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 68: `Harnessimp: wiznet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Welcome to Wiznet!

<<20>>
```

</details>

### Step 69: `Harnessimp: wiznet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Signing off of Wiznet.

<<20>>
```

</details>

### Step 70: `Harnessimp: wiznet status`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Wiznet status:
off

<<20>>
```

</details>

### Step 71: `Harnessimp: wiznet show`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Wiznet options available to you are:
on prefix ticks logins sites links newbies spam deaths resets mobdeaths flags penalties saccing levels load restore snoops switches secure

<<20>>
```

</details>

### Step 72: `Harnessimp: wiznet on`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Welcome to Wiznet!

<<20>>
```

</details>

### Step 73: `Harnessimp: wiznet logins`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see logins on wiznet.

<<20>>
```

</details>

### Step 74: `Harnessimp: wiznet sites`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see sites on wiznet.

<<20>>
```

</details>

### Step 75: `Harnessimp: wiznet links`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see links on wiznet.

<<20>>
```

</details>

### Step 76: `Harnessimp: wiznet prefix`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see prefix on wiznet.

<<20>>
```

</details>

### Step 77: `Harnessimp: wiznet nosuchoption`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such option.

<<20>>
```

</details>

### Step 78: `Harnessimp: wiznet status`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Wiznet status:
on prefix logins sites links

<<20>>
```

</details>

### Step 79: `Otherone: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Otherone has left the game.
--> Otherone rejoins the real world.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Otherone has left the game.

<<20>>
```

</details>

#### Otherone

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 80: `login Otherone`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Otherone: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
--&gt; Otherone@localhost has connected.

&lt;&lt;20&gt;&gt;
Otherone has entered the game.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>
--&gt; Otherone@127.0.0.1 has connected.

&lt;&lt;20&gt;&gt;
Otherone has entered the game.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 80.1 (changed) allowed: PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
---> Otherone@localhost has connected.
+--> Otherone@127.0.0.1 has connected.
```

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Otherone has entered the game.

<<20>>
```

</details>

#### Otherone

Same on both (21 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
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
A rabbit is bouncing around here.
Viewer the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<<20>>
```

</details>

### Step 81: `Otherone: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Otherone

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 82: `Harnessimp: wiznet prefix`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see prefix on wiznet.

<<20>>
```

</details>

### Step 83: `Harnessimp: wiznet logins`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see logins on wiznet.

<<20>>
```

</details>

### Step 84: `Harnessimp: wiznet off`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Signing off of Wiznet.

<<20>>
```

</details>

### Step 85: `Harnessimp: wiznet status`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Wiznet status:
off sites links

<<20>>
```

</details>

### Step 86: `Harnessimp: wiznet on`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Welcome to Wiznet!

<<20>>
```

</details>

### Step 87: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 41, port 41.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 88: `Harnessimp: rngseed 1604`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1604.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 89: `Harnessimp: holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holy light mode on.

<<20>>
```

</details>

### Step 90: `Harnessimp: holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holy light mode off.

<<20>>
```

</details>

### Step 91: `Harnessimp: incognito`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You cloak your presence.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp cloaks his presence.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp cloaks his presence.

<<20>>
```

</details>

### Step 92: `Viewer: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Otherone the Swordpupil is here.
A rabbit is bouncing around here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 93: `Viewer: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (7 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Otherone the Swordpupil
[ 1  Human War] Viewer the Swordpupil
[60  Human IMP] (Incog) Harnessimp the Swordpupil

Players found: 3

<<20>>
```

</details>

### Step 94: `Harnessimp: incognito`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You are no longer cloaked.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp is no longer cloaked.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp is no longer cloaked.

<<20>>
```

</details>

### Step 95: `Harnessimp: incognito 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Incog level must be between 2 and your level.

<<20>>
```

</details>

### Step 96: `Harnessimp: incognito 61`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Incog level must be between 2 and your level.

<<20>>
```

</details>

### Step 97: `Harnessimp: incognito 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You cloak your presence.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp cloaks his presence.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp cloaks his presence.

<<20>>
```

</details>

### Step 98: `Viewer: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (7 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Otherone the Swordpupil
[ 1  Human War] Viewer the Swordpupil
[60  Human IMP] Harnessimp the Swordpupil

Players found: 3

<<20>>
```

</details>

### Step 99: `Viewer: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer leaves north.

<<20>>
```

</details>

#### Viewer

Same on both (7 lines).

<details><summary>output</summary>

```text
A Room in Mud School
  You are in a room in Mud School.  Paintings of the heroic graduates of mud
school adorn the walls. To the west is Furey's Training Room, and to the east
is Zump's Guild Room.  North of you is the next Station of Mud School.
There is a sign on the wall (type 'LOOK SIGN' to read it).

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer leaves north.

<<20>>
```

</details>

### Step 100: `Viewer: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Viewer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 101: `Viewer: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Otherone the Swordpupil
[ 1  Human War] Viewer the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 102: `Viewer: where`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (5 lines).

<details><summary>output</summary>

```text
Players near you:
Otherone                     Entrance to Mud School
Viewer                       A Room in Mud School

<<20>>
```

</details>

### Step 103: `Viewer: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer has arrived.

<<20>>
```

</details>

#### Viewer

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Otherone the Swordpupil is here.
A rabbit is bouncing around here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer has arrived.

<<20>>
```

</details>

### Step 104: `Viewer: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Viewer

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 105: `Harnessimp: incognito`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You are no longer cloaked.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp is no longer cloaked.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp is no longer cloaked.

<<20>>
```

</details>

### Step 106: `Harnessimp: wizinvis`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You slowly vanish into thin air.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone slowly fades into thin air.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone slowly fades into thin air.

<<20>>
```

</details>

### Step 107: `Viewer: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (10 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Otherone the Swordpupil is here.
A rabbit is bouncing around here.

<<20>>
```

</details>

### Step 108: `Viewer: who`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (6 lines).

<details><summary>output</summary>

```text
[ 1  Human War] Otherone the Swordpupil
[ 1  Human War] Viewer the Swordpupil

Players found: 2

<<20>>
```

</details>

### Step 109: `Harnessimp: say Can you hear me?`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Can you hear me?'

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone says 'Can you hear me?'

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone says 'Can you hear me?'

<<20>>
```

</details>

### Step 110: `Harnessimp: wizinvis`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You slowly fade back into existence.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp slowly fades into existence.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp slowly fades into existence.

<<20>>
```

</details>

### Step 111: `Harnessimp: wizinvis 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Invis level must be between 2 and your level.

<<20>>
```

</details>

### Step 112: `Harnessimp: wizinvis 70`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Invis level must be between 2 and your level.

<<20>>
```

</details>

### Step 113: `Harnessimp: invis 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You slowly vanish into thin air.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone slowly fades into thin air.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone slowly fades into thin air.

<<20>>
```

</details>

### Step 114: `Viewer: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (10 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Otherone the Swordpupil is here.
A rabbit is bouncing around here.

<<20>>
```

</details>

### Step 115: `Harnessimp: invis`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You slowly fade back into existence.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp slowly fades into existence.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp slowly fades into existence.

<<20>>
```

</details>

### Step 116: `Viewer: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Otherone the Swordpupil is here.
A rabbit is bouncing around here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 117: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 38, port 38.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 118: `Harnessimp: rngseed 1605`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1605.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 119: `Harnessimp: poofin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your poofin is

<<20>>
```

</details>

### Step 120: `Harnessimp: poofout`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your poofout is

<<20>>
```

</details>

### Step 121: `Harnessimp: goto 3001`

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

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 122: `Harnessimp: goto 3700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Viewer the Swordpupil is here.
Otherone the Swordpupil is here.
A rabbit is bouncing around here.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 123: `Harnessimp: poofin arrives in a puff of smoke.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You must include your name.

<<20>>
```

</details>

### Step 124: `Harnessimp: poofin Harnessimp arrives in a puff of smoke.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your poofin is now Harnessimp arrives in a puff of smoke.

<<20>>
```

</details>

### Step 125: `Harnessimp: poofout Harnessimp leaves in a hurry.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your poofout is now Harnessimp leaves in a hurry.

<<20>>
```

</details>

### Step 126: `Harnessimp: poofin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your poofin is Harnessimp arrives in a puff of smoke.

<<20>>
```

</details>

### Step 127: `Harnessimp: poofout`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your poofout is Harnessimp leaves in a hurry.

<<20>>
```

</details>

### Step 128: `Harnessimp: goto 3001`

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

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a hurry.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a hurry.

<<20>>
```

</details>

### Step 129: `Harnessimp: goto viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Viewer the Swordpupil is here.
Otherone the Swordpupil is here.
A rabbit is bouncing around here.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp arrives in a puff of smoke.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp arrives in a puff of smoke.

<<20>>
```

</details>

### Step 130: `Harnessimp: wizinvis`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You slowly vanish into thin air.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone slowly fades into thin air.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone slowly fades into thin air.

<<20>>
```

</details>

### Step 131: `Harnessimp: goto 3001`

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

### Step 132: `Harnessimp: goto viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Viewer the Swordpupil is here.
Otherone the Swordpupil is here.
A rabbit is bouncing around here.

<<20>>
```

</details>

### Step 133: `Harnessimp: wizinvis`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You slowly fade back into existence.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp slowly fades into existence.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp slowly fades into existence.

<<20>>
```

</details>

### Step 134: `Harnessimp: goto`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Goto where?

<<20>>
```

</details>

### Step 135: `Harnessimp: goto 99999`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such location.

<<20>>
```

</details>

### Step 136: `Harnessimp: goto nosuchplace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such location.

<<20>>
```

</details>

### Step 137: `Harnessimp: goto rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Viewer the Swordpupil is here.
Otherone the Swordpupil is here.
A rabbit is bouncing around here.

<<20>>
```

</details>

#### Viewer

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a hurry.
Harnessimp arrives in a puff of smoke.

<<20>>
```

</details>

#### Otherone

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a hurry.
Harnessimp arrives in a puff of smoke.

<<20>>
```

</details>

### Step 138: `Harnessimp: goto 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a hurry.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a hurry.

<<20>>
```

</details>

### Step 139: `Harnessimp: violate 3700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That room isn't private, use goto.

<<20>>
```

</details>

### Step 140: `Harnessimp: transfer viewer 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Viewer arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Viewer

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 141: `Harnessimp: transfer otherone 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Otherone arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Otherone arrives from a puff of smoke.

<<20>>
```

</details>

#### Otherone

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.
Viewer the Swordpupil is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 142: `Harnessimp: goto 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That room is private right now.

<<20>>
```

</details>

### Step 143: `Harnessimp: goto viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That room is private right now.

<<20>>
```

</details>

### Step 144: `Harnessimp: violate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Goto where?

<<20>>
```

</details>

### Step 145: `Harnessimp: violate 99999`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such location.

<<20>>
```

</details>

### Step 146: `Harnessimp: violate 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.
Otherone the Swordpupil is here.
Viewer the Swordpupil is here.

<<20>>
```

</details>

#### Viewer

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a hurry.
Harnessimp arrives in a puff of smoke.

<<20>>
```

</details>

#### Otherone

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a hurry.
Harnessimp arrives in a puff of smoke.

<<20>>
```

</details>

### Step 147: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.
Otherone the Swordpupil is here.
Viewer the Swordpupil is here.

<<20>>
```

</details>

### Step 148: `Harnessimp: goto 3700`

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
A rabbit is bouncing around here.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a hurry.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a hurry.

<<20>>
```

</details>

### Step 149: `Harnessimp: transfer viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Viewer arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Viewer

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Harnessimp the Swordpupil is here.
A rabbit is bouncing around here.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 150: `Harnessimp: transfer otherone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Otherone arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Otherone arrives from a puff of smoke.

<<20>>
```

</details>

#### Otherone

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Viewer the Swordpupil is here.
Harnessimp the Swordpupil is here.
A rabbit is bouncing around here.

<<20>>
```

</details>

### Step 151: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 422, port 422.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 152: `Harnessimp: rngseed 1606`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1606.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 153: `Harnessimp: at`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
At where what?

<<20>>
```

</details>

### Step 154: `Harnessimp: at 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
At where what?

<<20>>
```

</details>

### Step 155: `Harnessimp: at 3001 look`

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

### Step 156: `Harnessimp: at 99999 look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such location.

<<20>>
```

</details>

### Step 157: `Harnessimp: at nosuchplace look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such location.

<<20>>
```

</details>

### Step 158: `Harnessimp: at viewer say At the viewer.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'At the viewer.'

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp says 'At the viewer.'

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp says 'At the viewer.'

<<20>>
```

</details>

### Step 159: `Harnessimp: at rabbit look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Otherone the Swordpupil is here.
Viewer the Swordpupil is here.
A rabbit is bouncing around here.

<<20>>
```

</details>

### Step 160: `Harnessimp: at mace look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such location.

<<20>>
```

</details>

### Step 161: `Harnessimp: at pit look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No such location.

<<20>>
```

</details>

### Step 162: `Harnessimp: at 3.pit look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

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

<<20>>
```

</details>

### Step 163: `Harnessimp: at 3001 north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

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

<<20>>
```

</details>

### Step 164: `Harnessimp: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 165: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Otherone the Swordpupil is here.
Viewer the Swordpupil is here.
A rabbit is bouncing around here.

<<20>>
```

</details>

### Step 166: `Harnessimp: transfer viewer 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Viewer disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Viewer

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 167: `Harnessimp: transfer otherone 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Otherone disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Otherone arrives from a puff of smoke.

<<20>>
```

</details>

#### Otherone

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.
Viewer the Swordpupil is here.

<<20>>
```

</details>

### Step 168: `Harnessimp: at 3161 look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.
Otherone the Swordpupil is here.
Viewer the Swordpupil is here.

<<20>>
```

</details>

### Step 169: `Harnessimp: transfer viewer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Viewer arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Viewer

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Harnessimp the Swordpupil is here.
A rabbit is bouncing around here.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Viewer disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 170: `Harnessimp: transfer otherone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Otherone arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Otherone arrives from a puff of smoke.

<<20>>
```

</details>

#### Otherone

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Viewer the Swordpupil is here.
Harnessimp the Swordpupil is here.
A rabbit is bouncing around here.

<<20>>
```

</details>

### Step 171: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Otherone the Swordpupil is here.
Viewer the Swordpupil is here.
A rabbit is bouncing around here.

<<20>>
```

</details>

### Step 172: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1102, port 1102.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 173: `Harnessimp: rngseed 1607`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1607.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 174: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't switched.

<<20>>
```

</details>

### Step 175: `Harnessimp: prefi`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You cannot abbreviate the prefix command.

<<20>>
```

</details>

### Step 176: `Harnessimp: prefix`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no prefix to clear.

<<20>>
```

</details>

### Step 177: `Harnessimp: prefix say`

Passes: stock 2, port 2 (ran 2).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
&lt;&lt;20&gt;&gt; say</pre></td><td><pre>Prefix set to say.

&lt;&lt;20&gt;&gt; say</pre></td></tr></table>

```diff
@@ hunk 177.1 (port only) allowed: PORT-DESIGN. Stock bugs the port fixes: "`prefix` confirms the new prefix". Stock act_wiz.c do_prefix 4367-4377 builds the 'Prefix set to' or 'Prefix changed to' line and never sends it. @@
+Prefix set to say.
```

### Step 178: `Harnessimp: Hello with a prefix.`

Passes: stock 2, port 2 (ran 2).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'Hello with a prefix.'

<<20>> say
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp says 'Hello with a prefix.'

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp says 'Hello with a prefix.'

<<20>>
```

</details>

### Step 179: `Harnessimp: prefix emote`

Passes: stock 2, port 2 (ran 2).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
&lt;&lt;20&gt;&gt; emote</pre></td><td><pre>Prefix changed to emote.

&lt;&lt;20&gt;&gt; emote</pre></td></tr></table>

```diff
@@ hunk 179.1 (port only) allowed: PORT-DESIGN. Stock bugs the port fixes: "`prefix` confirms the new prefix". Stock act_wiz.c do_prefix 4367-4377 builds the 'Prefix set to' or 'Prefix changed to' line and never sends it. @@
+Prefix changed to emote.
```

### Step 180: `Harnessimp: waves with a prefix.`

Passes: stock 2, port 2 (ran 2).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp waves with a prefix.

<<20>> emote
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp waves with a prefix.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp waves with a prefix.

<<20>>
```

</details>

### Step 181: `Harnessimp: prefix`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prefix removed.

<<20>>
```

</details>

### Step 182: `Harnessimp: prefix`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no prefix to clear.

<<20>>
```

</details>

### Step 183: `Harnessimp: smote`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Emote what?

<<20>>
```

</details>

### Step 184: `Harnessimp: smote waves.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You must include your name in an smote.

<<20>>
```

</details>

### Step 185: `Harnessimp: smote Harnessimp waves at Viewer.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp waves at Viewer.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp waves at you.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp waves at Viewer.

<<20>>
```

</details>

### Step 186: `Harnessimp: smote Harnessimp takes Viewer's hat and Otherone's coat.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp takes Viewer's hat and Otherone's coat.

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp takes your hat and Otherone's coat.

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp takes Viewer's hat and your coat.

<<20>>
```

</details>

### Step 187: `Harnessimp: smote Harnessimp sees Viewer and Otherone near Oth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp sees Viewer and Otherone near Oth

<<20>>
```

</details>

#### Viewer

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
Harnessimp sees youwer and Otherone near Oth

&lt;&lt;20&gt;&gt;</pre></td><td><pre>
Harnessimp sees you and Otherone near Oth

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 187.1 (changed) allowed: PORT-DESIGN. Stock bugs the port fixes: "`smote` resets its match count for each listener". Stock act_wiz.c do_smote declares matches once (348), so a name cut short at the end of the text for one listener starts the next listener's match part way: Viewer became youwer. @@
-Harnessimp sees youwer and Otherone near Oth
+Harnessimp sees you and Otherone near Oth
```

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp sees Viewer and you near

<<20>>
```

</details>

### Step 188: `Harnessimp: smote Harnessimp sees Viewer and Otherone near Vie`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Harnessimp sees Viewer and Otherone near Vie

<<20>>
```

</details>

#### Viewer

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp sees you and Otherone near

<<20>>
```

</details>

#### Otherone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp sees Viewer and you near Vie

<<20>>
```

</details>

### Step 189: `Viewer: smote Viewer cannot.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Viewer

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<20>>
```

</details>

### Step 190: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 196, port 196.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 191: `final drain`

Passes: stock 60, port 60 (ran 60).
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |

### Allowed in this run

- 17.1 (`wizhelp`): PORT-DESIGN under "Port extras kept" (the port's immortal tools). Stock interp.c do_wizhelp 772-794 lists cmd_table in order; every stock line matches, and the port's tools join the last line, where stock has only the harness commands rngseed and rngstat.
- 62.1 (`memory`, "Helps 251" against "Helps 248"): PORT-DESIGN under "Port-only helps" (DEBUG, OWHERE and SSET).
- 62.2 (`memory`, stock's "Strings" and "Perms" lines): PORT-DESIGN under "Environment numbers" (ruled 2026-10-13 for Task 16). Stock db.c do_memory 2779-2785 counts its C string space and alloc_perm blocks; the port has no such allocators. Every other memory count matches.
- 63.1 and 64.1 (`sockets`, `sockets viewer`): PORT-DESIGN under "Environment numbers" (ruled 2026-10-13 for Task 16) and "Hosts are IP addresses". Each line differs only in the descriptor number (stock act_wiz.c do_sockets 4064-4070 prints d->descriptor; the port, d.fileno) and the host. The connected state, the names, their order and the count match; a SocketsAllow checks each of those.
- 80.1 (Otherone's second login, the wiznet sites line): PORT-DESIGN under "Hosts are IP addresses".
- 177.1 and 179.1 (`prefix say`, `prefix emote`): PORT-DESIGN under "`prefix` confirms the new prefix". Stock do_prefix 4367-4377 builds the line and never sends it.
- 187.1 (`smote ... near Oth`): PORT-DESIGN under "`smote` resets its match count for each listener". Stock do_smote declares `matches` once (348); Otherone hears it first, and "Oth" at the end leaves the count at 3, so Viewer's name matches after "Vie" ("youwer").

### Notes

- No DIVERGENCE. tests/tools/test_task16_reports.py checks that the claimed branches print their own text here.
- Fix round 1 added `at pit look` and `at 3.pit look`. "pit" is a prefix of the carried pitchforks and a pitch black cloak (handler.c is_name), so the first finds a carried object ("No such location."); the third match is the donation pit in a room (3054).
