# Differential run: `help_keywords`

| | |
|---|---|
| Scenario | `help_keywords` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 077dcc3 |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 1: 2 hunks not allowed (0 timing), 2 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 8 |
| Steps | 689, 777 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 1201 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | login Helpmort | 13 / 13 |  | telnet |
| 9 | Helpmort: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Helpmort: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: help DIKU | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: help GOLD | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: help SILVER | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: help MONEY | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: help BRIEF | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: help COMPACT | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: help DEAF | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: help AFK | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: help PROMPT | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: help SUMMARY | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: help DEATH | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: help EXPERIENCE | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: help LEVEL | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: help XP | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: help PET | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: help PETS | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: help TICK | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: help ! | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: help NORTH | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: help SOUTH | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: help EAST | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: help WEST | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: help UP | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: help DOWN | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: help CAST | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: help EXITS | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: help DROP | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: help GET | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: help GIVE | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: help PUT | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: help TAKE | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: help EQUIPMENT | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: help INVENTORY | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: help COMPARE | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: help FLEE | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: help EXAMINE | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: help LOOK | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: help ORDER | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: help REST | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: help SLEEP | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: help STAND | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: help WAKE | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: help GTELL | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: help ; | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: help REPLY | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: help SAY | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: help TELL | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: help NOTE | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: help NOTES | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: help CHANGES | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: help NEWS | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: help PENALTY | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: help IDEA | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: help UNREAD | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: help GOSSIP | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: help CGOSSIP | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: help . | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: help SHOUT | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: help YELL | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: help EMOTE | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: help PMOTE | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: help POSE | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: help SOCIAL | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: help SMOTE | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: help HOLD | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: help REMOVE | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: help WEAR | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: help WIELD | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: help BUG | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: help TYPO | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: help CREDITS | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: help AREAS | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: help COMMANDS | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: help REPORT | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: help SCORE | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: help TIME | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: help WHO | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: help WHOIS | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: help WHERE | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: help HELP | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: help DESCRIPTION | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: help DESC | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: help PASSWORD | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: help TITLE | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: help WIMPY | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: help OPEN | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: help CLOSE | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: help LOCK | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: help UNLOCK | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: help PICK | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: help DRINK | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: help EAT | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: help FILL | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: help POUR | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: help BUY | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: help LIST | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: help SELL | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: help VALUE | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: help SACRIFICE | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: help SCROLL | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: help BRANDISH | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: help QUAFF | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: help RECITE | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: help ZAP | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: help CONSIDER | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: help FOLLOW | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: help GROUP | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: help VISIBLE | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: help QUIT | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: help RENT | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: help SAVE | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: help RECALL | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: help / | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: help SPLIT | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: help STEAL | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: help PRACTICE | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: help TRAIN | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: help ADVANCE | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: help TRUST | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: help ALLOW | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: help BAN | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: help PERMBAN | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: help REBOOT | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: help SHUTDOWN | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: help WIZLOCK | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: help NEWLOCK | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: help DENY | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: help DISCONNECT | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: help FREEZE | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: help FORCE | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: help SOCKETS | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: help LOAD | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: help SET | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: help STRING | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: help NOCHANNEL | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: help NOEMOTE | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: help NOSHOUT | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: help NOTELL | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: help PARDON | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: help PURGE | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: help RESTORE | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: help SLAY | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: help TRANSFER | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: help TELEPORT | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: help AT | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: help ECHO | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: help GECHO | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: help PECHO | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: help GOTO | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: help HOLYLIGHT | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: help INVIS | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: help WIZINVIS | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: help INCOGNITO | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: help MEMORY | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: help VNUM | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: help STAT | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: help MWHERE | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: help PEACE | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: help POOFIN | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: help POOFOUT | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: help PROTECT | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: help LOG | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: help SNOOP | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: help SWITCH | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: help RETURN | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: help IMMTALK | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: help : | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: help WIZNET | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: help WIZHELP | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: help ARMOR | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: help BLESS | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: help BLINDNESS | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: help ACID BLAST | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: help BURNING HANDS | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: help COLOUR SPRAY | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: help FIREBALL | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: help LIGHTNING BOLT | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: help MAGIC MISSILE | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: help SHOCKING GRASP | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: help CALL LIGHTNING | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: help CAUSE LIGHT | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: help CAUSE SERIOUS | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: help CAUSE CRITICAL | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: help HARM | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: help CHANGE SEX | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: help CHARM PERSON | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: help CHILL TOUCH | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: help CONTINUAL LIGHT | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: help CONTROL WEATHER | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: help CREATE FOOD | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: help CREATE SPRING | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: help CREATE WATER | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: help CURE BLINDNESS | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: help CURE POISON | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: help CURE LIGHT | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: help CURE SERIOUS | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: help CURE CRITICAL | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: help HEAL | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: help CURSE | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: help DETECT EVIL | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: help DETECT HIDDEN | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: help DETECT INVIS | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: help DETECT MAGIC | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: help DETECT POISON | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: help DISPEL EVIL | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: help DISPEL MAGIC | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: help CANCELLATION | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: help EARTHQUAKE | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: help ENCHANT WEAPON | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: help ENCHANT ARMOR | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: help ENERGY DRAIN | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: help FAERIE FIRE | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: help FAERIE FOG | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: help FLAMESTRIKE | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Harnessimp: help FLY | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: help IDENTIFY | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: help INFRAVISION | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: help MASS INVIS | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: help INVISIBLITY | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: help KNOW ALIGNMENT | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: help LOCATE OBJECT | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: help PASS DOOR | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: help POISON | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: help SANCTUARY | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: help REFRESH | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: help REMOVE CURSE | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: help SHIELD | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: help STONE SKIN | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: help SUMMON | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: help VENTRILOQUATE | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: help WEAKEN | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: help WORD OF RECALL | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: help ACID BREATH | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: help FIRE BREATH | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: help FROST BREATH | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: help GAS BREATH | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: help LIGHTNING BREATH | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 285 / 285 | same |
| 250 | Harnessimp: help NEWBIE | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: help INFO | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: help LAG | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: help WIZLIST | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: help ROM | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: help IMMORTAL | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: help IMMORT | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: help GOD | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: help WIZARD | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: help WIZ | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: help SOCIALS | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: help MERC | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: help MAP | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: help MAPS | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: help GREETING | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: help MOTD | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: help IMOTD | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: help JOBS | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: help PKILL | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: help PKILLING | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: help PKILLER | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: help PLAYER KILLING | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: help PSTEAL | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: help PSTEALING | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: help PLAYER STEALING | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: help COMMANDMENTS | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: help LAWS | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: help GOD RULES | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: help GODS | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: help RULES | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: help SUICIDE | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: help DELETE | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: help HEALER | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: help GAIN | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: help CLONE | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: help SKILLS | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: help SPELLS | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: help OUTFIT | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: help AUTO | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: help AUTOLIST | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: help AUTOLOOT | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: help AUTOGOLD | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: help AUTOSAC | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: help AUTOEXIT | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: help AUTOASSIST | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: help AUTOSPLIT | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: help CLAN | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: help PRICES | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: help PRICE | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: help COUNT | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Harnessimp: help GATE | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: help AFFECTS | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: help AFFECT | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 338 / 338 | same |
| 304 | Harnessimp: help RACE HELP | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: help RACE | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Harnessimp: help RACES | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: help DWARF | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: help DWARVES | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: help ELF | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: help ELVES | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: help HUMAN | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: help HUMANS | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: help MAN | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: help GIANT | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: help GIANTS | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Harnessimp: help WANDS | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Harnessimp: help STAVES | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Harnessimp: help SCROLLS | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: help GROUP HEADER | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: help GROUP HELP | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Harnessimp: help MENU CHOICE | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Harnessimp: help GROUPS | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: help PREMISE | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: help BASICS | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Harnessimp: help ROM BASICS | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Harnessimp: help MAGE | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: help MAGIC-USER | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Harnessimp: help MAGE BASICS | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Harnessimp: help MAGE DEFAULT | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Harnessimp: help CLERIC | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Harnessimp: help CLERIC BASICS | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: help CLERIC DEFAULT | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Harnessimp: help THIEF | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: help THIEF BASICS | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: help THIEF DEFAULT | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: help WARRIOR | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Harnessimp: help WARRIOR BASICS | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Harnessimp: help WARRIOR DEFAULT | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: help EXOTIC | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: help WEAPONS | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: help WEAPON | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Harnessimp: help WEAPONSMASTER | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: help AXE | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: help DAGGER | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: help FLAIL | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Harnessimp: help MACE | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: help POLEARM | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: help SPEAR | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: help SWORD | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Harnessimp: help WHIP | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Harnessimp: help SHIELD BLOCK | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: help ATTACK | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: help BEGUILING | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: help BENEDICTIONS | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Harnessimp: help COMBAT | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Harnessimp: help CREATION | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: help CURATIVE | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Harnessimp: help DETECTION | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Harnessimp: help DRACONIAN | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Harnessimp: help ENCHANTMENT | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Harnessimp: help ENHANCEMENT | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Harnessimp: help HARMFUL | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: help HEALING | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: help ILLUSION | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Harnessimp: help MALADICTIONS | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Harnessimp: help PROTECTIVE | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Harnessimp: help TRANSPORTATION | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: help WEATHER | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: help BACKSTAB | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: help BASH | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: help BERSERK | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: help DIRT | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: help DIRT KICKING | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: help DISARM | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Harnessimp: help DODGE | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Harnessimp: help ENHANCED DAMAGE | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: help ENVENOM | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: help HAND TO HAND | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Harnessimp: help KICK | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Harnessimp: help PARRY | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: help RESCUE | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: help TRIP | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: help SECOND ATTACK | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Harnessimp: help THIRD ATTACK | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: help HIDE | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: help SNEAK | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: help FAST HEALING | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: help LORE | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: help HAGGLE | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Harnessimp: help HAGGLING | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Harnessimp: help PEEK | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Harnessimp: help PICK LOCK | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Harnessimp: help MEDITATION | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Harnessimp: help DETECT GOOD | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Harnessimp: help DISPEL GOOD | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Harnessimp: help RECHARGE | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Harnessimp: help DEMONFIRE | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Harnessimp: help RAY OF TRUTH | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Harnessimp: help PORTAL | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Harnessimp: help NEXUS | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Harnessimp: help HEAT METAL | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Harnessimp: help HOLY WORD | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Harnessimp: help FRENZY | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Harnessimp: help CALM | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Harnessimp: help HASTE | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Harnessimp: help SLOW | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Harnessimp: help PLAGUE | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Harnessimp: help CREATE ROSE | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: help PROTECTION GOOD | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Harnessimp: help PROTECTION EVIL | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: help GIANT STRENGTH | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Harnessimp: help CHAIN LIGHTNING | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: help FARSIGHT | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Harnessimp: help MASS | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Harnessimp: help FLOATING DISC | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Harnessimp: help FIREPROOF | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Harnessimp: help ALIAS | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Harnessimp: help UNALIAS | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 456 / 456 | same |
| 420 | Helpmort: help DIKU | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Helpmort: help GOLD | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Helpmort: help BRIEF | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Helpmort: help DEAF | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Helpmort: help AFK | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Helpmort: help PROMPT | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Helpmort: help SUMMARY | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Helpmort: help DEATH | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Helpmort: help EXPERIENCE | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Helpmort: help PET | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Helpmort: help TICK | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Helpmort: help ! | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Helpmort: help NORTH | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Helpmort: help CAST | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Helpmort: help EXITS | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Helpmort: help DROP | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Helpmort: help EQUIPMENT | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Helpmort: help COMPARE | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Helpmort: help FLEE | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Helpmort: help EXAMINE | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Helpmort: help ORDER | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Helpmort: help REST | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Helpmort: help GTELL | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Helpmort: help NOTE | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Helpmort: help GOSSIP | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Helpmort: help EMOTE | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Helpmort: help SMOTE | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Helpmort: help HOLD | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Helpmort: help BUG | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Helpmort: help CREDITS | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Helpmort: help AREAS | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Helpmort: help WHO | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Helpmort: help WHOIS | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Helpmort: help WHERE | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Helpmort: help HELP | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Helpmort: help DESCRIPTION | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Helpmort: help PASSWORD | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Helpmort: help TITLE | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Helpmort: help WIMPY | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Helpmort: help OPEN | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Helpmort: help DRINK | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Helpmort: help BUY | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Helpmort: help SACRIFICE | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Helpmort: help SCROLL | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Helpmort: help BRANDISH | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Helpmort: help CONSIDER | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Helpmort: help FOLLOW | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Helpmort: help VISIBLE | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Helpmort: help QUIT | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Helpmort: help RECALL | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Helpmort: help SPLIT | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Helpmort: help STEAL | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Helpmort: help PRACTICE | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Helpmort: help TRAIN | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Helpmort: help ADVANCE | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Helpmort: help TRUST | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Helpmort: help ALLOW | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Helpmort: help REBOOT | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Helpmort: help WIZLOCK | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Helpmort: help DENY | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Helpmort: help DISCONNECT | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Helpmort: help FREEZE | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Helpmort: help FORCE | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Helpmort: help SOCKETS | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Helpmort: help LOAD | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Helpmort: help SET | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Helpmort: help STRING | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Helpmort: help NOCHANNEL | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Helpmort: help PARDON | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Helpmort: help PURGE | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Helpmort: help RESTORE | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Helpmort: help SLAY | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Helpmort: help TRANSFER | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Helpmort: help AT | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Helpmort: help ECHO | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Helpmort: help GOTO | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Helpmort: help HOLYLIGHT | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Helpmort: help INCOGNITO | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Helpmort: help MEMORY | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Helpmort: help VNUM | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Helpmort: help STAT | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Helpmort: help MWHERE | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Helpmort: help PEACE | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Helpmort: help POOFIN | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Helpmort: help PROTECT | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Helpmort: help LOG | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Helpmort: help SWITCH | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Helpmort: help IMMTALK | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Helpmort: help WIZNET | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Helpmort: help WIZHELP | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Helpmort: help ARMOR | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Helpmort: help BLESS | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Helpmort: help BLINDNESS | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Helpmort: help ACID BLAST | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Helpmort: help CALL LIGHTNING | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Helpmort: help CAUSE LIGHT | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Helpmort: help CHANGE SEX | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Helpmort: help CHARM PERSON | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Helpmort: help CHILL TOUCH | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Helpmort: help CONTINUAL LIGHT | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Helpmort: help CONTROL WEATHER | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Helpmort: help CREATE FOOD | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Helpmort: help CREATE SPRING | 1 (prompt) / 1 (prompt) |  | same |
| 523 | Helpmort: help CREATE WATER | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Helpmort: help CURE BLINDNESS | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Helpmort: help CURE POISON | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Helpmort: help CURE LIGHT | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Helpmort: help CURSE | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Helpmort: help DETECT EVIL | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Helpmort: help DETECT HIDDEN | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Helpmort: help DETECT INVIS | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Helpmort: help DETECT MAGIC | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Helpmort: help DETECT POISON | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Helpmort: help DISPEL EVIL | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Helpmort: help DISPEL MAGIC | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Helpmort: help EARTHQUAKE | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Helpmort: help ENCHANT WEAPON | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Helpmort: help ENCHANT ARMOR | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Helpmort: help ENERGY DRAIN | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Helpmort: help FAERIE FIRE | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Helpmort: help FAERIE FOG | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Helpmort: help FLAMESTRIKE | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Helpmort: help FLY | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Helpmort: help IDENTIFY | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Helpmort: help INFRAVISION | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Helpmort: help INVIS | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Helpmort: help KNOW ALIGNMENT | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Helpmort: help LOCATE OBJECT | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Helpmort: help PASS DOOR | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Helpmort: help POISON | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Helpmort: help SANCTUARY | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Helpmort: help REFRESH | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Helpmort: help REMOVE CURSE | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Helpmort: help SHIELD | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Helpmort: help SLEEP | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Helpmort: help SUMMON | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Helpmort: help TELEPORT | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Helpmort: help VENTRILOQUATE | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Helpmort: help WEAKEN | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Helpmort: help WORD OF RECALL | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Helpmort: help ACID BREATH | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Helpmort: help NEWBIE | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Helpmort: help LAG | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Helpmort: help WIZLIST | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Helpmort: help ROM | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Helpmort: help IMMORTAL | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Helpmort: help SOCIALS | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Helpmort: help MERC | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Helpmort: help MAP | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Helpmort: help GREETING | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Helpmort: help MOTD | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Helpmort: help IMOTD | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Helpmort: help JOBS | 1 (prompt) / 1 (prompt) |  | same |
| 573 | Helpmort: help PKILL | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Helpmort: help COMMANDMENTS | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Helpmort: help RULES | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Helpmort: help SUICIDE | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Helpmort: help HEALER | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Helpmort: help GAIN | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Helpmort: help CLONE | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Helpmort: help SKILLS | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Helpmort: help OUTFIT | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Helpmort: help AUTO | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Helpmort: help CLAN | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Helpmort: help PRICES | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Helpmort: help COUNT | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Helpmort: help GATE | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Helpmort: help AFFECTS | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Helpmort: help RACE HELP | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Helpmort: help DWARF | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Helpmort: help ELF | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Helpmort: help HUMAN | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Helpmort: help GIANT | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Helpmort: help WANDS | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Helpmort: help GROUP HEADER | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Helpmort: help GROUP HELP | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Helpmort: help MENU CHOICE | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Helpmort: help GROUPS | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Helpmort: help BASICS | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Helpmort: help MAGE | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Helpmort: help CLERIC | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Helpmort: help THIEF | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Helpmort: help WARRIOR | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Helpmort: help EXOTIC | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Helpmort: help SHIELD BLOCK | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Helpmort: help ATTACK | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Helpmort: help BEGUILING | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Helpmort: help BENEDICTIONS | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Helpmort: help COMBAT | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Helpmort: help CREATION | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Helpmort: help CURATIVE | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Helpmort: help DETECTION | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Helpmort: help DRACONIAN | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Helpmort: help ENCHANTMENT | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Helpmort: help ENHANCEMENT | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Helpmort: help HARMFUL | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Helpmort: help HEALING | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Helpmort: help ILLUSION | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Helpmort: help MALADICTIONS | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Helpmort: help PROTECTIVE | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Helpmort: help TRANSPORTATION | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Helpmort: help WEATHER | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Helpmort: help BACKSTAB | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Helpmort: help BASH | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Helpmort: help BERSERK | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Helpmort: help DIRT | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Helpmort: help DISARM | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Helpmort: help DODGE | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Helpmort: help ENHANCED DAMAGE | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Helpmort: help ENVENOM | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Helpmort: help HAND TO HAND | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Helpmort: help KICK | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Helpmort: help PARRY | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Helpmort: help RESCUE | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Helpmort: help TRIP | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Helpmort: help SECOND ATTACK | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Helpmort: help THIRD ATTACK | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Helpmort: help HIDE | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Helpmort: help FAST HEALING | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Helpmort: help LORE | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Helpmort: help HAGGLE | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Helpmort: help PEEK | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Helpmort: help PICK | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Helpmort: help MEDITATION | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Helpmort: help DETECT GOOD | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Helpmort: help DISPEL GOOD | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Helpmort: help RECHARGE | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Helpmort: help DEMONFIRE | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Helpmort: help RAY OF TRUTH | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Helpmort: help PORTAL | 1 (prompt) / 1 (prompt) |  | same |
| 650 | Helpmort: help NEXUS | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Helpmort: help HEAT METAL | 1 (prompt) / 1 (prompt) |  | same |
| 652 | Helpmort: help HOLY WORD | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Helpmort: help FRENZY | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Helpmort: help CALM | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Helpmort: help HASTE | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Helpmort: help SLOW | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Helpmort: help PLAGUE | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Helpmort: help CREATE ROSE | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Helpmort: help PROTECTION GOOD | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Helpmort: help GIANT STRENGTH | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Helpmort: help CHAIN LIGHTNING | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Helpmort: help FARSIGHT | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Helpmort: help MASS | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Helpmort: help FLOATING DISC | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Helpmort: help FIREPROOF | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Helpmort: help ALIAS | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 740 / 740 | same |
| 668 | Harnessimp: help debug | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 669 | Harnessimp: help doat | 1 (prompt) / 1 (prompt) |  | 1 hunk |
| 670 | Harnessimp: help owhere | 1 (prompt) / 1 (prompt) |  | 1 hunk |
| 671 | Harnessimp: help sset | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 672 | Harnessimp: help xyzzyplugh | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Helpmort: help xyzzyplugh | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Harnessimp: help | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Harnessimp: motd | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Harnessimp: imotd | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Harnessimp: rules | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Harnessimp: story | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Harnessimp: wizlist | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Harnessimp: credits | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Helpmort: help | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Helpmort: motd | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Helpmort: imotd | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Helpmort: rules | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Helpmort: story | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Helpmort: wizlist | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Helpmort: credits | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 759 / 759 | same |
| 689 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 1201`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1201.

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

### Step 8: `login Helpmort`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Helpmort: stock WILL ECHO after 'Give me a password for Helpmort: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Helpmort: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Helpmort has entered the game.

<<20>>
```

</details>

#### Helpmort

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Helpmort (Y/N)? New character.
Give me a password for Helpmort:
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

### Step 9: `Helpmort: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 11: `Helpmort: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 12: `Harnessimp: help DIKU`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
                    Original game idea, concept, and design:

          Katja Nyboe               [Superwoman] (katz@freja.diku.dk)
          Tom Madsen              [Stormbringer] (noop@freja.diku.dk)
          Hans Henrik Staerfeldt           [God] (bombman@freja.diku.dk)
          Michael Seifert                 [Papi] (seifert@freja.diku.dk)
          Sebastian Hammer               [Quinn] (quinn@freja.diku.dk)


Developed at: DIKU -- The Department of Computer Science
                      at the University of Copenhagen.



<<20>>
```

</details>

### Step 13: `Harnessimp: help GOLD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Midgaard's economy is based on gold and silver coinage (and the lowly copper,
which you as an adventurer are far too proud to carry).  Gold coins are worth
100 silver coins, but are also four times as heavy (25 to the pound, as
opposed to 100 to the pound for silver). Gems can be bought to alleviate weight problems
from the Midgaard jeweller, he charges a mere 10% more than they are worth.
10 gems weigh one pound, and they can be worth more than 100 gold pieces for
the highest quality stones.

<<20>>
```

</details>

### Step 14: `Harnessimp: help SILVER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Midgaard's economy is based on gold and silver coinage (and the lowly copper,
which you as an adventurer are far too proud to carry).  Gold coins are worth
100 silver coins, but are also four times as heavy (25 to the pound, as
opposed to 100 to the pound for silver). Gems can be bought to alleviate weight problems
from the Midgaard jeweller, he charges a mere 10% more than they are worth.
10 gems weigh one pound, and they can be worth more than 100 gold pieces for
the highest quality stones.

<<20>>
```

</details>

### Step 15: `Harnessimp: help MONEY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Midgaard's economy is based on gold and silver coinage (and the lowly copper,
which you as an adventurer are far too proud to carry).  Gold coins are worth
100 silver coins, but are also four times as heavy (25 to the pound, as
opposed to 100 to the pound for silver). Gems can be bought to alleviate weight problems
from the Midgaard jeweller, he charges a mere 10% more than they are worth.
10 gems weigh one pound, and they can be worth more than 100 gold pieces for
the highest quality stones.

<<20>>
```

</details>

### Step 16: `Harnessimp: help BRIEF`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
BRIEF COMPACT
Brief and compact help set your display options for the game. Typing brief
toggles on and off the showing of room descriptions when you move around
(considerably reducing the text to be processed), and typing compact
removes the extra blank line before your prompt.

<<20>>
```

</details>

### Step 17: `Harnessimp: help COMPACT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
BRIEF COMPACT
Brief and compact help set your display options for the game. Typing brief
toggles on and off the showing of room descriptions when you move around
(considerably reducing the text to be processed), and typing compact
removes the extra blank line before your prompt.

<<20>>
```

</details>

### Step 18: `Harnessimp: help DEAF`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The deaf toggle turns off incoming tells, helpfull if you are being bombarded
by messages from other players.  You can still use reply (see 'help reply') to
reply to people who were telling you before you went deaf, although you
cannot reply to a deaf person unless you or they are a diety (it's mostly
useful for sending a quick "I'm being spammed so I went deaf" message to
a person).

<<20>>
```

</details>

### Step 19: `Harnessimp: help AFK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Typing AFK puts your character in a tell-saving mode as follows: any tell
to you is stored in a special buffer, and can be seen later by typing
recall.  This is useful when you need to leave the mud for 5 or 10 minutes,
but don't want to miss tells.  AFK shows up in your prompt until it is
turned off.

Tells to link-dead players are stored in a similar fashion, and can also be
seen by typing replay (unless, of course, the character logs off before
reading them).

<<20>>
```

</details>

### Step 20: `Harnessimp: help PROMPT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (32 lines).

<details><summary>output</summary>

```text
Syntax: prompt
Syntax: prompt all
Syntax: prompt <%*>

PROMPT with out an argument will turn your prompt on or off.

PROMPT ALL will give you the standard "<hits mana moves>" prompt.

PROMPT <%*> where the %* are the various variables you may set yourself.

        %h :  Display your current hits
        %H :  Display your maximum hits
        %m :  Display your current mana
        %M :  Display your maximum mana
        %v :  Display your current moves
        %V :  Display your maximum moves
        %x :  Display your current experience
	%X :  Display experience to level
        %g :  Display your gold held
	%s :  Display silver carried
        %a :  Display your alignment
        %r :  Display the room name you are in
	%e :  Display the exits from the room in NESWDU style
	%c :  Display a carriage return (useful for multi-line prompts)
        %R :  Display the vnum you are in (IMMORTAL ONLY)
        %z :  Display the area name you are in (IMMORTAL ONLY)

Example:  PROMPT <%hhp %mm %vmv>
        Will set your prompt to "<10hp 100m 100mv>"


<<20>>
```

</details>

### Step 21: `Harnessimp: help SUMMARY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 22: `Harnessimp: help DEATH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
DEATH
When your character dies, you are reincarnated back at the Altar of the Temple
of Midgaard.  Your corpse is left behind in the room where you were killed,
together with all of your equipment.

Any spells which were affecting you are canceled by death.

Following and groups are not affected by death.

You lose experience points for dying.  The amount you lose is two-thirds of
the way back to the beginning of your level.

Corpses decay after time, and the objects inside corpses decay with them.
Player corpses last *roughly* 30 hours of game time (15 minutes of real time).
Only the player who died, or someone in the same group, can retrieve objects
from a player's corpse.


<<20>>
```

</details>

### Step 23: `Harnessimp: help EXPERIENCE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
EXPERIENCE LEVEL XP
Your character advances in power by gaining experience.  You need a set
amount of experience points for each level based on your creation points.

You gain experience by:

    being part of a group that kills a monster

You lose experience by:

    fleeing from combat
    recalling out of combat
    being the target of certain spells
    dying

The experience you get from a kill depends on several things: how many players
are in your group; your level versus the level of the monster; your alignment
versus the monster's alignment; how many of this monster have been killed
lately; and some random variation.

<<20>>
```

</details>

### Step 24: `Harnessimp: help LEVEL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
EXPERIENCE LEVEL XP
Your character advances in power by gaining experience.  You need a set
amount of experience points for each level based on your creation points.

You gain experience by:

    being part of a group that kills a monster

You lose experience by:

    fleeing from combat
    recalling out of combat
    being the target of certain spells
    dying

The experience you get from a kill depends on several things: how many players
are in your group; your level versus the level of the monster; your alignment
versus the monster's alignment; how many of this monster have been killed
lately; and some random variation.

<<20>>
```

</details>

### Step 25: `Harnessimp: help XP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
EXPERIENCE LEVEL XP
Your character advances in power by gaining experience.  You need a set
amount of experience points for each level based on your creation points.

You gain experience by:

    being part of a group that kills a monster

You lose experience by:

    fleeing from combat
    recalling out of combat
    being the target of certain spells
    dying

The experience you get from a kill depends on several things: how many players
are in your group; your level versus the level of the monster; your alignment
versus the monster's alignment; how many of this monster have been killed
lately; and some random variation.

<<20>>
```

</details>

### Step 26: `Harnessimp: help PET`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
PET PETS
You can buy pets in the pet shop.  You may own only one pet at a time, after
the old one dies you may purchase a replacement.

New pets are planned for a shop in New Thalos.

<<20>>
```

</details>

### Step 27: `Harnessimp: help PETS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
PET PETS
You can buy pets in the pet shop.  You may own only one pet at a time, after
the old one dies you may purchase a replacement.

New pets are planned for a shop in New Thalos.

<<20>>
```

</details>

### Step 28: `Harnessimp: help TICK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
TICK
Many of the game actions are based upon interval timers, including combat,
most autonomous monster actions, hp/mana/move regeneration, spell duration,
weather, and area resetting.

Of these timers, the hp/mana/move regeneration timer is popularly called the
'tick'.  Ticks on this mud average 30 seconds of real time, but the actual
amount varies randomly from 15 seconds to 45 seconds.

Area resetting happens roughly every 3 minutes if no one is in the area; less
often (15 minutes) if some one is.  Also note that objects lying on the ground
will not be regenerated if anyone is in the area when it resets.

<<20>>
```

</details>

### Step 29: `Harnessimp: help !`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
!
Syntax: !

! repeats the last command you typed.

<<20>>
```

</details>

### Step 30: `Harnessimp: help NORTH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
NORTH SOUTH EAST WEST UP DOWN
Syntax: north
Syntax: south
Syntax: east
Syntax: west
Syntax: up
Syntax: down

Use these commands to walk in a particular direction.

<<20>>
```

</details>

### Step 31: `Harnessimp: help SOUTH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
NORTH SOUTH EAST WEST UP DOWN
Syntax: north
Syntax: south
Syntax: east
Syntax: west
Syntax: up
Syntax: down

Use these commands to walk in a particular direction.

<<20>>
```

</details>

### Step 32: `Harnessimp: help EAST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
NORTH SOUTH EAST WEST UP DOWN
Syntax: north
Syntax: south
Syntax: east
Syntax: west
Syntax: up
Syntax: down

Use these commands to walk in a particular direction.

<<20>>
```

</details>

### Step 33: `Harnessimp: help WEST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
NORTH SOUTH EAST WEST UP DOWN
Syntax: north
Syntax: south
Syntax: east
Syntax: west
Syntax: up
Syntax: down

Use these commands to walk in a particular direction.

<<20>>
```

</details>

### Step 34: `Harnessimp: help UP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
NORTH SOUTH EAST WEST UP DOWN
Syntax: north
Syntax: south
Syntax: east
Syntax: west
Syntax: up
Syntax: down

Use these commands to walk in a particular direction.

<<20>>
```

</details>

### Step 35: `Harnessimp: help DOWN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
NORTH SOUTH EAST WEST UP DOWN
Syntax: north
Syntax: south
Syntax: east
Syntax: west
Syntax: up
Syntax: down

Use these commands to walk in a particular direction.

<<20>>
```

</details>

### Step 36: `Harnessimp: help CAST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
CAST
Syntax: cast <spell> <target>

Before you can cast a spell, you have to practice it.  The more you practice,
the higher chance you have of success when casting.  Casting spells costs mana.
The mana cost decreases as your level increases.

The <target> is optional.  Many spells which need targets will use an
appropriate default target, especially during combat.

If the spell name is more than one word, then you must quote the spell name.
Example: cast 'cure critic' frag.  Quoting is optional for single-word spells.
You can abbreviate the spell name.

When you cast an offensive spell, the victim usually gets a saving throw.
The effect of the spell is reduced or eliminated if the victim makes the
saving throw successfully.

See also the help sections for individual spells.

<<20>>
```

</details>

### Step 37: `Harnessimp: help EXITS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
EXITS
Syntax: exits

Tells you the visible exits of the room you are in.  Not all exits are visible.
You can use the 'bump' technique to find hidden exits.  (Try to walk in a
certain direction and see what you bump into).

<<20>>
```

</details>

### Step 38: `Harnessimp: help DROP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
DROP GET GIVE PUT TAKE
Syntax: drop <object>
Syntax: drop <amount> coins
Syntax: get  <object>
Syntax: get  <object> <container>
Syntax: give <object> <character>
Syntax: give <amount> coins <character>
Syntax: put  <object> <container>

DROP drops an object, or some coins, on the ground.

GET gets an object, either lying on the ground, or from a container, or even
from a corpse.  TAKE is a synonym for get.

GIVE gives an object, or some coins, to another character.

PUT puts an object into a container.

DROP, GET and PUT understand the object names 'ALL' for all objects and
'ALL.object' for all objects with the same name.

<<20>>
```

</details>

### Step 39: `Harnessimp: help GET`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
DROP GET GIVE PUT TAKE
Syntax: drop <object>
Syntax: drop <amount> coins
Syntax: get  <object>
Syntax: get  <object> <container>
Syntax: give <object> <character>
Syntax: give <amount> coins <character>
Syntax: put  <object> <container>

DROP drops an object, or some coins, on the ground.

GET gets an object, either lying on the ground, or from a container, or even
from a corpse.  TAKE is a synonym for get.

GIVE gives an object, or some coins, to another character.

PUT puts an object into a container.

DROP, GET and PUT understand the object names 'ALL' for all objects and
'ALL.object' for all objects with the same name.

<<20>>
```

</details>

### Step 40: `Harnessimp: help GIVE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
DROP GET GIVE PUT TAKE
Syntax: drop <object>
Syntax: drop <amount> coins
Syntax: get  <object>
Syntax: get  <object> <container>
Syntax: give <object> <character>
Syntax: give <amount> coins <character>
Syntax: put  <object> <container>

DROP drops an object, or some coins, on the ground.

GET gets an object, either lying on the ground, or from a container, or even
from a corpse.  TAKE is a synonym for get.

GIVE gives an object, or some coins, to another character.

PUT puts an object into a container.

DROP, GET and PUT understand the object names 'ALL' for all objects and
'ALL.object' for all objects with the same name.

<<20>>
```

</details>

### Step 41: `Harnessimp: help PUT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
DROP GET GIVE PUT TAKE
Syntax: drop <object>
Syntax: drop <amount> coins
Syntax: get  <object>
Syntax: get  <object> <container>
Syntax: give <object> <character>
Syntax: give <amount> coins <character>
Syntax: put  <object> <container>

DROP drops an object, or some coins, on the ground.

GET gets an object, either lying on the ground, or from a container, or even
from a corpse.  TAKE is a synonym for get.

GIVE gives an object, or some coins, to another character.

PUT puts an object into a container.

DROP, GET and PUT understand the object names 'ALL' for all objects and
'ALL.object' for all objects with the same name.

<<20>>
```

</details>

### Step 42: `Harnessimp: help TAKE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
DROP GET GIVE PUT TAKE
Syntax: drop <object>
Syntax: drop <amount> coins
Syntax: get  <object>
Syntax: get  <object> <container>
Syntax: give <object> <character>
Syntax: give <amount> coins <character>
Syntax: put  <object> <container>

DROP drops an object, or some coins, on the ground.

GET gets an object, either lying on the ground, or from a container, or even
from a corpse.  TAKE is a synonym for get.

GIVE gives an object, or some coins, to another character.

PUT puts an object into a container.

DROP, GET and PUT understand the object names 'ALL' for all objects and
'ALL.object' for all objects with the same name.

<<20>>
```

</details>

### Step 43: `Harnessimp: help EQUIPMENT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
EQUIPMENT INVENTORY
Syntax: equipment
Syntax: inventory

EQUIPMENT lists your equipment (armor, weapons, and held items).
INVENTORY lists your inventory.

<<20>>
```

</details>

### Step 44: `Harnessimp: help INVENTORY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
EQUIPMENT INVENTORY
Syntax: equipment
Syntax: inventory

EQUIPMENT lists your equipment (armor, weapons, and held items).
INVENTORY lists your inventory.

<<20>>
```

</details>

### Step 45: `Harnessimp: help COMPARE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
COMPARE
Syntax: compare <object-1> <object-2>
Syntax: compare <object>

COMPARE compares two objects in your inventory.  If both objects are weapons,
it will report the one with the better average damage.  If both objects are
armor, it will report the one with the better armor class.

COMPARE with one argument compares an object in your inventory to the object
you are currently wearing or wielding of the same type.

COMPARE doesn't consider any special modifiers of the objects.

<<20>>
```

</details>

### Step 46: `Harnessimp: help FLEE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
FLEE
Syntax: flee
Syntax: rescue   <character>

Once you start a fight, you can't just walk away from it.  If the fight
is not going well, you can attempt to FLEE, or another character can
RESCUE you.  (You can also RECALL, but this is less likely to work,
and costs more experience points, then fleeing).

If you lose your link during a fight, then your character will keep
fighting, and will attempt to RECALL from time to time.  Your chances
of making the recall are reduced, and you will lose much more experience.

<<20>>
```

</details>

### Step 47: `Harnessimp: help EXAMINE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
EXAMINE LOOK
Syntax: look
Syntax: look    <object>
Syntax: look    <character>
Syntax: look    <direction>
Syntax: look    <keyword>
Syntax: look in <container>
Syntax: look in <corpse>
Syntax: examine <container>
Syntax: examine <corpse>

LOOK looks at something and sees what you can see.

EXAMINE is short for 'LOOK container' followed by 'LOOK IN container'.

<<20>>
```

</details>

### Step 48: `Harnessimp: help LOOK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
EXAMINE LOOK
Syntax: look
Syntax: look    <object>
Syntax: look    <character>
Syntax: look    <direction>
Syntax: look    <keyword>
Syntax: look in <container>
Syntax: look in <corpse>
Syntax: examine <container>
Syntax: examine <corpse>

LOOK looks at something and sees what you can see.

EXAMINE is short for 'LOOK container' followed by 'LOOK IN container'.

<<20>>
```

</details>

### Step 49: `Harnessimp: help ORDER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
ORDER
Syntax: order <character> command
Syntax: order all command

ORDER orders one or all of your charmed followers (including pets) to
perform any command.  The command may have arguments.  You are responsible
for the actions of your followers, and others who attack your followers
will incur the same penalty as if they attacked you directly.

Most charmed creatures lose their aggresive nature (while charmed).

If your charmed creature engages in combat, that will break the charm.

<<20>>
```

</details>

### Step 50: `Harnessimp: help REST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (30 lines).

<details><summary>output</summary>

```text
REST SLEEP STAND WAKE
Syntax: rest
Syntax: sleep
Syntax: stand
Syntax: wake

These commands change your position.  When you REST or SLEEP, you
regenerate hit points, mana points, and movement points faster.
However, you are more vulnerable to attack, and if you SLEEP,
you won't hear many things happen.

Use STAND or WAKE to come back to a standing position.  You can
also WAKE other sleeping characters.

============================================================

RESTORE
Syntax: restore <character>
	restore room
	restore all

Restore restores full hit points, mana points, and movement points to the
target character.  It also heals poison, plague, and blindness.

Restore room (or restore with no argument) performs a restore on every player
in the room, restore all does the same for all connected players. Restore all
is only usable by creators and implementors.  Restore should be used sparingly
or not at all.

<<20>>
```

</details>

### Step 51: `Harnessimp: help SLEEP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
REST SLEEP STAND WAKE
Syntax: rest
Syntax: sleep
Syntax: stand
Syntax: wake

These commands change your position.  When you REST or SLEEP, you
regenerate hit points, mana points, and movement points faster.
However, you are more vulnerable to attack, and if you SLEEP,
you won't hear many things happen.

Use STAND or WAKE to come back to a standing position.  You can
also WAKE other sleeping characters.

============================================================

SLEEP
Syntax: cast sleep <victim>

This spell puts its victim to sleep.

<<20>>
```

</details>

### Step 52: `Harnessimp: help STAND`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
REST SLEEP STAND WAKE
Syntax: rest
Syntax: sleep
Syntax: stand
Syntax: wake

These commands change your position.  When you REST or SLEEP, you
regenerate hit points, mana points, and movement points faster.
However, you are more vulnerable to attack, and if you SLEEP,
you won't hear many things happen.

Use STAND or WAKE to come back to a standing position.  You can
also WAKE other sleeping characters.

<<20>>
```

</details>

### Step 53: `Harnessimp: help WAKE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
REST SLEEP STAND WAKE
Syntax: rest
Syntax: sleep
Syntax: stand
Syntax: wake

These commands change your position.  When you REST or SLEEP, you
regenerate hit points, mana points, and movement points faster.
However, you are more vulnerable to attack, and if you SLEEP,
you won't hear many things happen.

Use STAND or WAKE to come back to a standing position.  You can
also WAKE other sleeping characters.

<<20>>
```

</details>

### Step 54: `Harnessimp: help GTELL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
GTELL ; REPLY SAY TELL
Syntax: gtell <message>
Syntax: say   <message>
Syntax: tell  <character> <message>

All of these commands send messages to other players.  GTELL sends a message to
all of the characters in your group, wherever they are, even if they are
sleeping or stunned or dying.  ';' is a synonym for GTELL.

SAY sends a message to all awake players in your room.  The single quote '''
is a synonym for SAY.

TELL sends a message to one awake player anywhere in the world.

REPLY sends a message to the last player who sent you a TELL.  REPLY will work
even if you can't see the player, and without revealing their identity.  This
is handy for talking to invisible or switched immortal players.

<<20>>
```

</details>

### Step 55: `Harnessimp: help ;`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
GTELL ; REPLY SAY TELL
Syntax: gtell <message>
Syntax: say   <message>
Syntax: tell  <character> <message>

All of these commands send messages to other players.  GTELL sends a message to
all of the characters in your group, wherever they are, even if they are
sleeping or stunned or dying.  ';' is a synonym for GTELL.

SAY sends a message to all awake players in your room.  The single quote '''
is a synonym for SAY.

TELL sends a message to one awake player anywhere in the world.

REPLY sends a message to the last player who sent you a TELL.  REPLY will work
even if you can't see the player, and without revealing their identity.  This
is handy for talking to invisible or switched immortal players.

<<20>>
```

</details>

### Step 56: `Harnessimp: help REPLY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
GTELL ; REPLY SAY TELL
Syntax: gtell <message>
Syntax: say   <message>
Syntax: tell  <character> <message>

All of these commands send messages to other players.  GTELL sends a message to
all of the characters in your group, wherever they are, even if they are
sleeping or stunned or dying.  ';' is a synonym for GTELL.

SAY sends a message to all awake players in your room.  The single quote '''
is a synonym for SAY.

TELL sends a message to one awake player anywhere in the world.

REPLY sends a message to the last player who sent you a TELL.  REPLY will work
even if you can't see the player, and without revealing their identity.  This
is handy for talking to invisible or switched immortal players.

<<20>>
```

</details>

### Step 57: `Harnessimp: help SAY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
GTELL ; REPLY SAY TELL
Syntax: gtell <message>
Syntax: say   <message>
Syntax: tell  <character> <message>

All of these commands send messages to other players.  GTELL sends a message to
all of the characters in your group, wherever they are, even if they are
sleeping or stunned or dying.  ';' is a synonym for GTELL.

SAY sends a message to all awake players in your room.  The single quote '''
is a synonym for SAY.

TELL sends a message to one awake player anywhere in the world.

REPLY sends a message to the last player who sent you a TELL.  REPLY will work
even if you can't see the player, and without revealing their identity.  This
is handy for talking to invisible or switched immortal players.

<<20>>
```

</details>

### Step 58: `Harnessimp: help TELL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
GTELL ; REPLY SAY TELL
Syntax: gtell <message>
Syntax: say   <message>
Syntax: tell  <character> <message>

All of these commands send messages to other players.  GTELL sends a message to
all of the characters in your group, wherever they are, even if they are
sleeping or stunned or dying.  ';' is a synonym for GTELL.

SAY sends a message to all awake players in your room.  The single quote '''
is a synonym for SAY.

TELL sends a message to one awake player anywhere in the world.

REPLY sends a message to the last player who sent you a TELL.  REPLY will work
even if you can't see the player, and without revealing their identity.  This
is handy for talking to invisible or switched immortal players.

<<20>>
```

</details>

### Step 59: `Harnessimp: help NOTE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (45 lines).

<details><summary>output</summary>

```text
The notes on ROM replace the bulletin boards and mail systems found on many
other mud.  The following options are usable:

reading notes:
note list	: show all notes (unread notes are marked with an N)
note read	: either by number, or read next to read unread notes
note remove	: removes a note that you wrote or are the target of
note catchup	: markes all notes as read

writing new notes:
note to		: sets the to line (playername, clanname, immortal, or all)
note subject	: sets the subject for a new note
note +		: adds a line to a new note (i.e. note + hi guys!)
note -		: remove a line from a note in progress
note clear	: erase a note in progress
note show	: shows the note you are working on
note post	: posts a new note. This MUST be done to post a note.

When you log in, you will be informed if there are unread notes waiting. Type
note read to scroll through them one at a time.

Four other note directories exist, these are ideas, news, changes, and
penalties (gods only).  They are used the exact same way, for example
idea read 5 will read idea #5.  Posting to the news and changes boards is
restricted. The 'unread' command can be used to show your unread notes on
all the note spools.

============================================================

NOCHANNEL NOEMOTE NOSHOUT NOTELL
Syntax: nochannel <character>
	noemote   <character>
	noshout   <character>
	notell    <character>

Noemote, noshout, and notell are used to muffle other characters, by
preventing them from emoting, shouting, and telling, respectively.
Characters who are noshout'ed or no'telled will also not receive those
forms of communication.

The nochannel command is similar, but more drastic. It prevents the victim
from using any of the channels (gossip, cgossip, Q/A, music) on the game.
Nochannels usually result from swearing or spamming on public channels.

<<20>>
```

</details>

### Step 60: `Harnessimp: help NOTES`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (28 lines).

<details><summary>output</summary>

```text
The notes on ROM replace the bulletin boards and mail systems found on many
other mud.  The following options are usable:

reading notes:
note list	: show all notes (unread notes are marked with an N)
note read	: either by number, or read next to read unread notes
note remove	: removes a note that you wrote or are the target of
note catchup	: markes all notes as read

writing new notes:
note to		: sets the to line (playername, clanname, immortal, or all)
note subject	: sets the subject for a new note
note +		: adds a line to a new note (i.e. note + hi guys!)
note -		: remove a line from a note in progress
note clear	: erase a note in progress
note show	: shows the note you are working on
note post	: posts a new note. This MUST be done to post a note.

When you log in, you will be informed if there are unread notes waiting. Type
note read to scroll through them one at a time.

Four other note directories exist, these are ideas, news, changes, and
penalties (gods only).  They are used the exact same way, for example
idea read 5 will read idea #5.  Posting to the news and changes boards is
restricted. The 'unread' command can be used to show your unread notes on
all the note spools.

<<20>>
```

</details>

### Step 61: `Harnessimp: help CHANGES`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (28 lines).

<details><summary>output</summary>

```text
The notes on ROM replace the bulletin boards and mail systems found on many
other mud.  The following options are usable:

reading notes:
note list	: show all notes (unread notes are marked with an N)
note read	: either by number, or read next to read unread notes
note remove	: removes a note that you wrote or are the target of
note catchup	: markes all notes as read

writing new notes:
note to		: sets the to line (playername, clanname, immortal, or all)
note subject	: sets the subject for a new note
note +		: adds a line to a new note (i.e. note + hi guys!)
note -		: remove a line from a note in progress
note clear	: erase a note in progress
note show	: shows the note you are working on
note post	: posts a new note. This MUST be done to post a note.

When you log in, you will be informed if there are unread notes waiting. Type
note read to scroll through them one at a time.

Four other note directories exist, these are ideas, news, changes, and
penalties (gods only).  They are used the exact same way, for example
idea read 5 will read idea #5.  Posting to the news and changes boards is
restricted. The 'unread' command can be used to show your unread notes on
all the note spools.

<<20>>
```

</details>

### Step 62: `Harnessimp: help NEWS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (28 lines).

<details><summary>output</summary>

```text
The notes on ROM replace the bulletin boards and mail systems found on many
other mud.  The following options are usable:

reading notes:
note list	: show all notes (unread notes are marked with an N)
note read	: either by number, or read next to read unread notes
note remove	: removes a note that you wrote or are the target of
note catchup	: markes all notes as read

writing new notes:
note to		: sets the to line (playername, clanname, immortal, or all)
note subject	: sets the subject for a new note
note +		: adds a line to a new note (i.e. note + hi guys!)
note -		: remove a line from a note in progress
note clear	: erase a note in progress
note show	: shows the note you are working on
note post	: posts a new note. This MUST be done to post a note.

When you log in, you will be informed if there are unread notes waiting. Type
note read to scroll through them one at a time.

Four other note directories exist, these are ideas, news, changes, and
penalties (gods only).  They are used the exact same way, for example
idea read 5 will read idea #5.  Posting to the news and changes boards is
restricted. The 'unread' command can be used to show your unread notes on
all the note spools.

<<20>>
```

</details>

### Step 63: `Harnessimp: help PENALTY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (28 lines).

<details><summary>output</summary>

```text
The notes on ROM replace the bulletin boards and mail systems found on many
other mud.  The following options are usable:

reading notes:
note list	: show all notes (unread notes are marked with an N)
note read	: either by number, or read next to read unread notes
note remove	: removes a note that you wrote or are the target of
note catchup	: markes all notes as read

writing new notes:
note to		: sets the to line (playername, clanname, immortal, or all)
note subject	: sets the subject for a new note
note +		: adds a line to a new note (i.e. note + hi guys!)
note -		: remove a line from a note in progress
note clear	: erase a note in progress
note show	: shows the note you are working on
note post	: posts a new note. This MUST be done to post a note.

When you log in, you will be informed if there are unread notes waiting. Type
note read to scroll through them one at a time.

Four other note directories exist, these are ideas, news, changes, and
penalties (gods only).  They are used the exact same way, for example
idea read 5 will read idea #5.  Posting to the news and changes boards is
restricted. The 'unread' command can be used to show your unread notes on
all the note spools.

<<20>>
```

</details>

### Step 64: `Harnessimp: help IDEA`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (28 lines).

<details><summary>output</summary>

```text
The notes on ROM replace the bulletin boards and mail systems found on many
other mud.  The following options are usable:

reading notes:
note list	: show all notes (unread notes are marked with an N)
note read	: either by number, or read next to read unread notes
note remove	: removes a note that you wrote or are the target of
note catchup	: markes all notes as read

writing new notes:
note to		: sets the to line (playername, clanname, immortal, or all)
note subject	: sets the subject for a new note
note +		: adds a line to a new note (i.e. note + hi guys!)
note -		: remove a line from a note in progress
note clear	: erase a note in progress
note show	: shows the note you are working on
note post	: posts a new note. This MUST be done to post a note.

When you log in, you will be informed if there are unread notes waiting. Type
note read to scroll through them one at a time.

Four other note directories exist, these are ideas, news, changes, and
penalties (gods only).  They are used the exact same way, for example
idea read 5 will read idea #5.  Posting to the news and changes boards is
restricted. The 'unread' command can be used to show your unread notes on
all the note spools.

<<20>>
```

</details>

### Step 65: `Harnessimp: help UNREAD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (28 lines).

<details><summary>output</summary>

```text
The notes on ROM replace the bulletin boards and mail systems found on many
other mud.  The following options are usable:

reading notes:
note list	: show all notes (unread notes are marked with an N)
note read	: either by number, or read next to read unread notes
note remove	: removes a note that you wrote or are the target of
note catchup	: markes all notes as read

writing new notes:
note to		: sets the to line (playername, clanname, immortal, or all)
note subject	: sets the subject for a new note
note +		: adds a line to a new note (i.e. note + hi guys!)
note -		: remove a line from a note in progress
note clear	: erase a note in progress
note show	: shows the note you are working on
note post	: posts a new note. This MUST be done to post a note.

When you log in, you will be informed if there are unread notes waiting. Type
note read to scroll through them one at a time.

Four other note directories exist, these are ideas, news, changes, and
penalties (gods only).  They are used the exact same way, for example
idea read 5 will read idea #5.  Posting to the news and changes boards is
restricted. The 'unread' command can be used to show your unread notes on
all the note spools.

<<20>>
```

</details>

### Step 66: `Harnessimp: help GOSSIP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
GOSSIP CGOSSIP . SHOUT YELL
Syntax: gossip  <message>
Syntax: cgossip <message>
Syntax: shout   <message>
Syntax: yell    <message>

SHOUT sends a message to all awake players in the world.  To curb excessive
shouting, SHOUT imposes a three-second delay on the shouter.

GOSSIP and CGOSSIP are variants of SHOUT (without the delay).  '.' is a
synonym for GOSSIP.

YELL sends a message to all awake players within your area.

Type a channel name by itself to turn it off.

<<20>>
```

</details>

### Step 67: `Harnessimp: help CGOSSIP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
GOSSIP CGOSSIP . SHOUT YELL
Syntax: gossip  <message>
Syntax: cgossip <message>
Syntax: shout   <message>
Syntax: yell    <message>

SHOUT sends a message to all awake players in the world.  To curb excessive
shouting, SHOUT imposes a three-second delay on the shouter.

GOSSIP and CGOSSIP are variants of SHOUT (without the delay).  '.' is a
synonym for GOSSIP.

YELL sends a message to all awake players within your area.

Type a channel name by itself to turn it off.

<<20>>
```

</details>

### Step 68: `Harnessimp: help .`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
GOSSIP CGOSSIP . SHOUT YELL
Syntax: gossip  <message>
Syntax: cgossip <message>
Syntax: shout   <message>
Syntax: yell    <message>

SHOUT sends a message to all awake players in the world.  To curb excessive
shouting, SHOUT imposes a three-second delay on the shouter.

GOSSIP and CGOSSIP are variants of SHOUT (without the delay).  '.' is a
synonym for GOSSIP.

YELL sends a message to all awake players within your area.

Type a channel name by itself to turn it off.

<<20>>
```

</details>

### Step 69: `Harnessimp: help SHOUT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
GOSSIP CGOSSIP . SHOUT YELL
Syntax: gossip  <message>
Syntax: cgossip <message>
Syntax: shout   <message>
Syntax: yell    <message>

SHOUT sends a message to all awake players in the world.  To curb excessive
shouting, SHOUT imposes a three-second delay on the shouter.

GOSSIP and CGOSSIP are variants of SHOUT (without the delay).  '.' is a
synonym for GOSSIP.

YELL sends a message to all awake players within your area.

Type a channel name by itself to turn it off.

<<20>>
```

</details>

### Step 70: `Harnessimp: help YELL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
GOSSIP CGOSSIP . SHOUT YELL
Syntax: gossip  <message>
Syntax: cgossip <message>
Syntax: shout   <message>
Syntax: yell    <message>

SHOUT sends a message to all awake players in the world.  To curb excessive
shouting, SHOUT imposes a three-second delay on the shouter.

GOSSIP and CGOSSIP are variants of SHOUT (without the delay).  '.' is a
synonym for GOSSIP.

YELL sends a message to all awake players within your area.

Type a channel name by itself to turn it off.

<<20>>
```

</details>

### Step 71: `Harnessimp: help EMOTE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
EMOTE PMOTE POSE SOCIAL
Syntax: emote <action>
Syntax: pose

EMOTE is used to express emotions or actions.  Besides EMOTE, there are
several dozen built-in social commands, such as CACKLE, HUG, and THANK
(type socials or help socials for a listing).

PMOTE is similar to emote, but will substitute you and your for a target's
name (i.e. pmote bonks Alander will be read as bonks you by Alander, and
as bonks Alander by everyone else).

POSE produces a random message depending on your class and level.

<<20>>
```

</details>

### Step 72: `Harnessimp: help PMOTE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
EMOTE PMOTE POSE SOCIAL
Syntax: emote <action>
Syntax: pose

EMOTE is used to express emotions or actions.  Besides EMOTE, there are
several dozen built-in social commands, such as CACKLE, HUG, and THANK
(type socials or help socials for a listing).

PMOTE is similar to emote, but will substitute you and your for a target's
name (i.e. pmote bonks Alander will be read as bonks you by Alander, and
as bonks Alander by everyone else).

POSE produces a random message depending on your class and level.

<<20>>
```

</details>

### Step 73: `Harnessimp: help POSE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
EMOTE PMOTE POSE SOCIAL
Syntax: emote <action>
Syntax: pose

EMOTE is used to express emotions or actions.  Besides EMOTE, there are
several dozen built-in social commands, such as CACKLE, HUG, and THANK
(type socials or help socials for a listing).

PMOTE is similar to emote, but will substitute you and your for a target's
name (i.e. pmote bonks Alander will be read as bonks you by Alander, and
as bonks Alander by everyone else).

POSE produces a random message depending on your class and level.

<<20>>
```

</details>

### Step 74: `Harnessimp: help SOCIAL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (56 lines).

<details><summary>output</summary>

```text
EMOTE PMOTE POSE SOCIAL
Syntax: emote <action>
Syntax: pose

EMOTE is used to express emotions or actions.  Besides EMOTE, there are
several dozen built-in social commands, such as CACKLE, HUG, and THANK
(type socials or help socials for a listing).

PMOTE is similar to emote, but will substitute you and your for a target's
name (i.e. pmote bonks Alander will be read as bonks you by Alander, and
as bonks Alander by everyone else).

POSE produces a random message depending on your class and level.

============================================================

This is a complete list of socials for this MUD:
Compiled originally by: Sara
accuse       adjust      air          apologize     applaud     babble
bark         bcatch      beckon       beer          bearhug     beg
bird         bkiss       bleed        blink         blush       boast
boggle       bonk        bounce       bow           brb         burp
cackle       caress      charge       cheer         chuckle     clap
claw         collapse    comfort      comb          cough       cover
cower        cringe      criticize    cry           cuddle      curse
curtsey      dance       daydream     drool         duck        embrace
explode      eyebrow     faint        fart          flare       flash
flex         flinch      flip         flirt         flutter     fondle
french       frown       fume         gasp          giggle      glare
goose        grimace     grin         groan         grope       grovel
growl        grumble     hand         head          hiccup      highfive
hop          howl        hug          hush          ignore      innocent
insane       judge       kiss         knee          laugh       lick
love         lust        massage      meditate      moan        moon
mosh         mutter      nibble       nod           nudge       nuzzle
pant         passout     pat          peck          pie         pinch
pissed       plead       point        poke          ponder      pout
pray         propose     puke         punch         purr        ramble
raspberry    rofl        roll         rub           ruffle      run
scratch      scream      serenade     shake         shiver      shrug
sigh         sing        slap         slobber       smile       smirk
snap         snarl       sneeze       snicker       sniff       snore
snort        snowball    snuggle      sob           spam        spank
spit         squeal      squeeze      squirm        stare       stretch
strip        stroke      strut        sulk          swoon       tackle
tease        thank       threaten     tickle        tip         tongue
twiddle      type        undress      view          wave        whine
whistle      wiggle      wince        wink          wonder      worry
worship      yawn        yeehaw       yodel         rose	laces
tank	     starve	 aargh	      homework	    puff	differ
yae	     lightbulb   voodoo       ogg	    confused	beam
bite	     discodance  scuff        whap	    lag		chortle
zerbert      twitch


<<20>>
```

</details>

### Step 75: `Harnessimp: help SMOTE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
SMOTE
Syntax: smote <action>

Smote works exactly like pmote, except you must place your name somewhere in
the string, and it will show that string to everyone in the room.

<<20>>
```

</details>

### Step 76: `Harnessimp: help HOLD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
HOLD REMOVE WEAR WIELD
Syntax: hold   <object>
Syntax: remove <object>
Syntax: wear   <object>
Syntax: wear   all
Syntax: wield  <object>

Three of these commands will take an object from your inventory and start using
it as equipment.  HOLD is for light sources, wands, and staves.  WEAR is for
armor.  WIELD is for weapons.

WEAR ALL will attempt to HOLD, WEAR, or WIELD each suitable item in your
inventory.

You may not be able to HOLD, WEAR, or WIELD an item if its alignment does not
match yours, if it is too heavy for you, or if you are not experienced enough
to use it properly.

REMOVE will take any object from your equipment and put it back into your
inventory.

<<20>>
```

</details>

### Step 77: `Harnessimp: help REMOVE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (32 lines).

<details><summary>output</summary>

```text
HOLD REMOVE WEAR WIELD
Syntax: hold   <object>
Syntax: remove <object>
Syntax: wear   <object>
Syntax: wear   all
Syntax: wield  <object>

Three of these commands will take an object from your inventory and start using
it as equipment.  HOLD is for light sources, wands, and staves.  WEAR is for
armor.  WIELD is for weapons.

WEAR ALL will attempt to HOLD, WEAR, or WIELD each suitable item in your
inventory.

You may not be able to HOLD, WEAR, or WIELD an item if its alignment does not
match yours, if it is too heavy for you, or if you are not experienced enough
to use it properly.

REMOVE will take any object from your equipment and put it back into your
inventory.

============================================================

'REMOVE CURSE'
Syntax: cast 'remove curse' <character>
Syntax: cast 'remove curse' <object>

This spell removes a curse from a character, and might possibly uncurse
a cursed object.  It may also be targeted on an object in the caster's
inventory, in which case it's chance of success is significantly higher.

<<20>>
```

</details>

### Step 78: `Harnessimp: help WEAR`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
HOLD REMOVE WEAR WIELD
Syntax: hold   <object>
Syntax: remove <object>
Syntax: wear   <object>
Syntax: wear   all
Syntax: wield  <object>

Three of these commands will take an object from your inventory and start using
it as equipment.  HOLD is for light sources, wands, and staves.  WEAR is for
armor.  WIELD is for weapons.

WEAR ALL will attempt to HOLD, WEAR, or WIELD each suitable item in your
inventory.

You may not be able to HOLD, WEAR, or WIELD an item if its alignment does not
match yours, if it is too heavy for you, or if you are not experienced enough
to use it properly.

REMOVE will take any object from your equipment and put it back into your
inventory.

<<20>>
```

</details>

### Step 79: `Harnessimp: help WIELD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
HOLD REMOVE WEAR WIELD
Syntax: hold   <object>
Syntax: remove <object>
Syntax: wear   <object>
Syntax: wear   all
Syntax: wield  <object>

Three of these commands will take an object from your inventory and start using
it as equipment.  HOLD is for light sources, wands, and staves.  WEAR is for
armor.  WIELD is for weapons.

WEAR ALL will attempt to HOLD, WEAR, or WIELD each suitable item in your
inventory.

You may not be able to HOLD, WEAR, or WIELD an item if its alignment does not
match yours, if it is too heavy for you, or if you are not experienced enough
to use it properly.

REMOVE will take any object from your equipment and put it back into your
inventory.

<<20>>
```

</details>

### Step 80: `Harnessimp: help BUG`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
BUG TYPO
Syntax: bug <message>
Syntax: idea <message>
Syntax: typo <message>

These commands will take your message and record it into a file as feedback
to the mud implementors.

<<20>>
```

</details>

### Step 81: `Harnessimp: help TYPO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
BUG TYPO
Syntax: bug <message>
Syntax: idea <message>
Syntax: typo <message>

These commands will take your message and record it into a file as feedback
to the mud implementors.

<<20>>
```

</details>

### Step 82: `Harnessimp: help CREDITS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
CREDITS
Syntax: credits

This command shows the list of the original Diku Mud implementors.

<<20>>
```

</details>

### Step 83: `Harnessimp: help AREAS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
AREAS COMMANDS REPORT SCORE TIME
Syntax: areas
Syntax: commands
Syntax: report
Syntax: score
Syntax: time
Syntax: weather

AREAS shows you a list of areas in the game.

COMMANDS shows you all the commands in the game.

REPORT shows your current statistics to you and also announces them to other
players in the room.  SCORE shows much more detailed statistics to you only.
Your ability scores are shown as true value(current value), so for example
Str: 15(23) means you have a 15 strength from training, but a 23 strength
from other factors (spells or items).

TIME shows the game time, as well as the time the mud was last started,
and the current local time for the host computer.

WEATHER shows the current game weather.

<<20>>
```

</details>

### Step 84: `Harnessimp: help COMMANDS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
AREAS COMMANDS REPORT SCORE TIME
Syntax: areas
Syntax: commands
Syntax: report
Syntax: score
Syntax: time
Syntax: weather

AREAS shows you a list of areas in the game.

COMMANDS shows you all the commands in the game.

REPORT shows your current statistics to you and also announces them to other
players in the room.  SCORE shows much more detailed statistics to you only.
Your ability scores are shown as true value(current value), so for example
Str: 15(23) means you have a 15 strength from training, but a 23 strength
from other factors (spells or items).

TIME shows the game time, as well as the time the mud was last started,
and the current local time for the host computer.

WEATHER shows the current game weather.

<<20>>
```

</details>

### Step 85: `Harnessimp: help REPORT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
AREAS COMMANDS REPORT SCORE TIME
Syntax: areas
Syntax: commands
Syntax: report
Syntax: score
Syntax: time
Syntax: weather

AREAS shows you a list of areas in the game.

COMMANDS shows you all the commands in the game.

REPORT shows your current statistics to you and also announces them to other
players in the room.  SCORE shows much more detailed statistics to you only.
Your ability scores are shown as true value(current value), so for example
Str: 15(23) means you have a 15 strength from training, but a 23 strength
from other factors (spells or items).

TIME shows the game time, as well as the time the mud was last started,
and the current local time for the host computer.

WEATHER shows the current game weather.

<<20>>
```

</details>

### Step 86: `Harnessimp: help SCORE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
AREAS COMMANDS REPORT SCORE TIME
Syntax: areas
Syntax: commands
Syntax: report
Syntax: score
Syntax: time
Syntax: weather

AREAS shows you a list of areas in the game.

COMMANDS shows you all the commands in the game.

REPORT shows your current statistics to you and also announces them to other
players in the room.  SCORE shows much more detailed statistics to you only.
Your ability scores are shown as true value(current value), so for example
Str: 15(23) means you have a 15 strength from training, but a 23 strength
from other factors (spells or items).

TIME shows the game time, as well as the time the mud was last started,
and the current local time for the host computer.

WEATHER shows the current game weather.

<<20>>
```

</details>

### Step 87: `Harnessimp: help TIME`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
AREAS COMMANDS REPORT SCORE TIME
Syntax: areas
Syntax: commands
Syntax: report
Syntax: score
Syntax: time
Syntax: weather

AREAS shows you a list of areas in the game.

COMMANDS shows you all the commands in the game.

REPORT shows your current statistics to you and also announces them to other
players in the room.  SCORE shows much more detailed statistics to you only.
Your ability scores are shown as true value(current value), so for example
Str: 15(23) means you have a 15 strength from training, but a 23 strength
from other factors (spells or items).

TIME shows the game time, as well as the time the mud was last started,
and the current local time for the host computer.

WEATHER shows the current game weather.

<<20>>
```

</details>

### Step 88: `Harnessimp: help WHO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (31 lines).

<details><summary>output</summary>

```text
Syntax: who
Syntax: who <level-range>
Syntax: who <class or race>
Syntax: who <clan name>
Syntax: who <class or race> <level-range> <clan name>

WHO shows the people currently in the game.  Some people may choose to
remain unseen and won't appear on the WHO

WHO without any arguments shows all of the (visible) people currently playing.

With arguments, WHO can show players of certain classes or levels.
For example:

who 10          lists all players of level 10 or above
who 15 20       lists all players between level 15 and 20
who cleric      lists all clerics playing
who immortal    lists all immortals playing
who cleric 1 5  lists all clerics between levels 1 and 5
who elf cleric  lists all elven clerics
who demise e m  lists all elven mages in Demise (hi Alander!)

Classes and races may be abbreviated.

============================================================

Syntax: whois <name>
The whois command identifies any user who matches the name given. For
example, 'whois a' shows all characters whose name begins with A.

<<20>>
```

</details>

### Step 89: `Harnessimp: help WHOIS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Syntax: whois <name>
The whois command identifies any user who matches the name given. For
example, 'whois a' shows all characters whose name begins with A.

<<20>>
```

</details>

### Step 90: `Harnessimp: help WHERE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
WHERE
Syntax: where
Syntax: where <character>

WHERE without an argument tells you the location of visible players in the same
area as you are.

WHERE with an argument tells you the location of one character with that name
within your area, including monsters.

<<20>>
```

</details>

### Step 91: `Harnessimp: help HELP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
HELP
Syntax: help
Syntax: help <keyword>

HELP without any arguments shows a one-page command summary.

HELP <keyword> shows a page of help on that keyword.  The keywords include
all the commands, spells, and skills listed in the game.

<<20>>
```

</details>

### Step 92: `Harnessimp: help DESCRIPTION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
DESCRIPTION DESC
Syntax: description <string>
Syntax: description + <string>
Syntax: description -

Sets your long description to the given string.  If the description string
starts with a '+', the part after the '+' is appended to your current
description, so that you can make multi-line descriptions. You can delete
lines by uses description -.

<<20>>
```

</details>

### Step 93: `Harnessimp: help DESC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
DESCRIPTION DESC
Syntax: description <string>
Syntax: description + <string>
Syntax: description -

Sets your long description to the given string.  If the description string
starts with a '+', the part after the '+' is appended to your current
description, so that you can make multi-line descriptions. You can delete
lines by uses description -.

<<20>>
```

</details>

### Step 94: `Harnessimp: help PASSWORD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
PASSWORD
Syntax: password <old-password> <new-password>

PASSWORD changes your character's password.  The first argument must be
your old password.  The second argument is your new password.

The PASSWORD command is protected against being snooped or logged.

<<20>>
```

</details>

### Step 95: `Harnessimp: help TITLE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
TITLE
Syntax: title <string>

Sets your title to a given string.

The game supplies a title when your character is created and when you
advance a level.  You can use TITLE to set your title to something else.

<<20>>
```

</details>

### Step 96: `Harnessimp: help WIMPY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
WIMPY
Syntax: wimpy
Syntax: wimpy <number>

WIMPY sets your wimpy value.  When your character takes damage that reduces
your hit points below your wimpy value, you will automatically attempt to flee.
You will only flee if your character is not in a wait state -- i.e. has not
been using combat commands like cast, trip and bash, and has not been
tripped or bash by an enemy.

WIMPY with no argument sets your wimpy value to 20% of your maximum hit points.

Some monsters are wimpy.

<<20>>
```

</details>

### Step 97: `Harnessimp: help OPEN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
OPEN CLOSE LOCK UNLOCK PICK
Syntax: open   <object|direction>
Syntax: close  <object|direction>
Syntax: lock   <object|direction>
Syntax: unlock <object|direction>
Syntax: pick   <object|direction>

OPEN and CLOSE open and close an object or a door.

LOCK and UNLOCK lock and unlock a closed object or door.  You must have
the requisite key to LOCK or UNLOCK.

PICK can open a lock without having the key.  In order to PICK successfully,
you must practice the appropriate skill.

<<20>>
```

</details>

### Step 98: `Harnessimp: help CLOSE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
OPEN CLOSE LOCK UNLOCK PICK
Syntax: open   <object|direction>
Syntax: close  <object|direction>
Syntax: lock   <object|direction>
Syntax: unlock <object|direction>
Syntax: pick   <object|direction>

OPEN and CLOSE open and close an object or a door.

LOCK and UNLOCK lock and unlock a closed object or door.  You must have
the requisite key to LOCK or UNLOCK.

PICK can open a lock without having the key.  In order to PICK successfully,
you must practice the appropriate skill.

<<20>>
```

</details>

### Step 99: `Harnessimp: help LOCK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
OPEN CLOSE LOCK UNLOCK PICK
Syntax: open   <object|direction>
Syntax: close  <object|direction>
Syntax: lock   <object|direction>
Syntax: unlock <object|direction>
Syntax: pick   <object|direction>

OPEN and CLOSE open and close an object or a door.

LOCK and UNLOCK lock and unlock a closed object or door.  You must have
the requisite key to LOCK or UNLOCK.

PICK can open a lock without having the key.  In order to PICK successfully,
you must practice the appropriate skill.

<<20>>
```

</details>

### Step 100: `Harnessimp: help UNLOCK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
OPEN CLOSE LOCK UNLOCK PICK
Syntax: open   <object|direction>
Syntax: close  <object|direction>
Syntax: lock   <object|direction>
Syntax: unlock <object|direction>
Syntax: pick   <object|direction>

OPEN and CLOSE open and close an object or a door.

LOCK and UNLOCK lock and unlock a closed object or door.  You must have
the requisite key to LOCK or UNLOCK.

PICK can open a lock without having the key.  In order to PICK successfully,
you must practice the appropriate skill.

<<20>>
```

</details>

### Step 101: `Harnessimp: help PICK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
OPEN CLOSE LOCK UNLOCK PICK
Syntax: open   <object|direction>
Syntax: close  <object|direction>
Syntax: lock   <object|direction>
Syntax: unlock <object|direction>
Syntax: pick   <object|direction>

OPEN and CLOSE open and close an object or a door.

LOCK and UNLOCK lock and unlock a closed object or door.  You must have
the requisite key to LOCK or UNLOCK.

PICK can open a lock without having the key.  In order to PICK successfully,
you must practice the appropriate skill.

============================================================

Lock picking is one of the prime skills of thieves, allowing them to gain
access to many secured areas.  Lock picking chances are improved by
intelligence, and hindered by the difficulty of the lock. Other classes may
learn to pick locks, but they will never find it easy.

<<20>>
```

</details>

### Step 102: `Harnessimp: help DRINK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
DRINK EAT FILL POUR
Syntax: drink <object>
Syntax: eat   <object>
Syntax: fill  <object>
Syntax: pour  <object> out
Syntax: pour  <object> <object>
Syntax: pour  <object> <character>

When you are thirsty, DRINK something.

When you are hungry, EAT something.

FILL fills a drink container with water.

POUR transfers a liquid to a container, or empties one.
You can also pour from an object into something a character is holding.

<<20>>
```

</details>

### Step 103: `Harnessimp: help EAT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
DRINK EAT FILL POUR
Syntax: drink <object>
Syntax: eat   <object>
Syntax: fill  <object>
Syntax: pour  <object> out
Syntax: pour  <object> <object>
Syntax: pour  <object> <character>

When you are thirsty, DRINK something.

When you are hungry, EAT something.

FILL fills a drink container with water.

POUR transfers a liquid to a container, or empties one.
You can also pour from an object into something a character is holding.

<<20>>
```

</details>

### Step 104: `Harnessimp: help FILL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
DRINK EAT FILL POUR
Syntax: drink <object>
Syntax: eat   <object>
Syntax: fill  <object>
Syntax: pour  <object> out
Syntax: pour  <object> <object>
Syntax: pour  <object> <character>

When you are thirsty, DRINK something.

When you are hungry, EAT something.

FILL fills a drink container with water.

POUR transfers a liquid to a container, or empties one.
You can also pour from an object into something a character is holding.

<<20>>
```

</details>

### Step 105: `Harnessimp: help POUR`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
DRINK EAT FILL POUR
Syntax: drink <object>
Syntax: eat   <object>
Syntax: fill  <object>
Syntax: pour  <object> out
Syntax: pour  <object> <object>
Syntax: pour  <object> <character>

When you are thirsty, DRINK something.

When you are hungry, EAT something.

FILL fills a drink container with water.

POUR transfers a liquid to a container, or empties one.
You can also pour from an object into something a character is holding.

<<20>>
```

</details>

### Step 106: `Harnessimp: help BUY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
BUY LIST SELL VALUE
Syntax: buy   <object>
Syntax: list
Syntax: sell  <object>
Syntax: value <object>

BUY buys an object from a shop keeper.
When multiple items of the same name are listed, type 'buy n.item', where n
is the position of the item in a list of that name.  So if there are two
swords, buy 2.sword will buy the second. If you want to buy multiples of
an item, use an * (buy 5*pie will buy 5 pies).  These can be combined into
(for example) buy 2*2.shield, as long as the * is first.

LIST lists the objects the shop keeper will sell you.
List <name> shows you only objects of that name.

SELL sells an object to a shop keeper.

VALUE asks the shop keeper how much he, she, or it will buy the item for.

<<20>>
```

</details>

### Step 107: `Harnessimp: help LIST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
BUY LIST SELL VALUE
Syntax: buy   <object>
Syntax: list
Syntax: sell  <object>
Syntax: value <object>

BUY buys an object from a shop keeper.
When multiple items of the same name are listed, type 'buy n.item', where n
is the position of the item in a list of that name.  So if there are two
swords, buy 2.sword will buy the second. If you want to buy multiples of
an item, use an * (buy 5*pie will buy 5 pies).  These can be combined into
(for example) buy 2*2.shield, as long as the * is first.

LIST lists the objects the shop keeper will sell you.
List <name> shows you only objects of that name.

SELL sells an object to a shop keeper.

VALUE asks the shop keeper how much he, she, or it will buy the item for.

<<20>>
```

</details>

### Step 108: `Harnessimp: help SELL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
BUY LIST SELL VALUE
Syntax: buy   <object>
Syntax: list
Syntax: sell  <object>
Syntax: value <object>

BUY buys an object from a shop keeper.
When multiple items of the same name are listed, type 'buy n.item', where n
is the position of the item in a list of that name.  So if there are two
swords, buy 2.sword will buy the second. If you want to buy multiples of
an item, use an * (buy 5*pie will buy 5 pies).  These can be combined into
(for example) buy 2*2.shield, as long as the * is first.

LIST lists the objects the shop keeper will sell you.
List <name> shows you only objects of that name.

SELL sells an object to a shop keeper.

VALUE asks the shop keeper how much he, she, or it will buy the item for.

<<20>>
```

</details>

### Step 109: `Harnessimp: help VALUE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
BUY LIST SELL VALUE
Syntax: buy   <object>
Syntax: list
Syntax: sell  <object>
Syntax: value <object>

BUY buys an object from a shop keeper.
When multiple items of the same name are listed, type 'buy n.item', where n
is the position of the item in a list of that name.  So if there are two
swords, buy 2.sword will buy the second. If you want to buy multiples of
an item, use an * (buy 5*pie will buy 5 pies).  These can be combined into
(for example) buy 2*2.shield, as long as the * is first.

LIST lists the objects the shop keeper will sell you.
List <name> shows you only objects of that name.

SELL sells an object to a shop keeper.

VALUE asks the shop keeper how much he, she, or it will buy the item for.

<<20>>
```

</details>

### Step 110: `Harnessimp: help SACRIFICE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
SACRIFICE
Syntax: sacrifice <object>

SACRIFICE offers an object to Mota, who may reward you.
The nature of the reward depends upon the type of object.

<<20>>
```

</details>

### Step 111: `Harnessimp: help SCROLL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
SCROLL
Syntax: scroll
Syntax: scroll <number>

This command changes the number of lines the mud sends you in a page (the
default is 24 lines).  Change this to a higher number for larger screen
sizes, or to 0 to disabling paging.

============================================================

Magical items require training to use properly.  If your character lacks the
necessary skill to use an item, he will fail, possibly destroying it.  The
item skills are as follows:

scrolls		The reading of magical scrolls and books (see 'help recite')
staves		The use of staves and similar devices (see 'help brandish')
wands		The use of wands and similar items (see 'help zap')

<<20>>
```

</details>

### Step 112: `Harnessimp: help BRANDISH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
BRANDISH QUAFF RECITE ZAP
Syntax: brandish
Syntax: quaff    <potion>
Syntax: recite   <scroll> <target>
Syntax: zap      <target>
Syntax: zap

BRANDISH brandishes a magical staff.  QUAFF quaffs a magical potion (as opposed
to DRINK, which drinks mundane liquids).  RECITE recites a magical scroll; the
<target> is optional, depending on the nature of the scroll.  ZAP zaps a
magical wand at a target.  If the target is not specified, and you are fighting
someone, then that character is used for a target.

You must HOLD a wand or a staff before using BRANDISH or ZAP.

All of these commands use up their objects.  Potions and scrolls have a single
charge.  Wands and staves have multiple charges.  When a magical object has no
more charges, it will be consumed.

These commands may require an item skill to be succesful, see the help entries
on the skills scrolls, staves, and wands for more information.

<<20>>
```

</details>

### Step 113: `Harnessimp: help QUAFF`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
BRANDISH QUAFF RECITE ZAP
Syntax: brandish
Syntax: quaff    <potion>
Syntax: recite   <scroll> <target>
Syntax: zap      <target>
Syntax: zap

BRANDISH brandishes a magical staff.  QUAFF quaffs a magical potion (as opposed
to DRINK, which drinks mundane liquids).  RECITE recites a magical scroll; the
<target> is optional, depending on the nature of the scroll.  ZAP zaps a
magical wand at a target.  If the target is not specified, and you are fighting
someone, then that character is used for a target.

You must HOLD a wand or a staff before using BRANDISH or ZAP.

All of these commands use up their objects.  Potions and scrolls have a single
charge.  Wands and staves have multiple charges.  When a magical object has no
more charges, it will be consumed.

These commands may require an item skill to be succesful, see the help entries
on the skills scrolls, staves, and wands for more information.

<<20>>
```

</details>

### Step 114: `Harnessimp: help RECITE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
BRANDISH QUAFF RECITE ZAP
Syntax: brandish
Syntax: quaff    <potion>
Syntax: recite   <scroll> <target>
Syntax: zap      <target>
Syntax: zap

BRANDISH brandishes a magical staff.  QUAFF quaffs a magical potion (as opposed
to DRINK, which drinks mundane liquids).  RECITE recites a magical scroll; the
<target> is optional, depending on the nature of the scroll.  ZAP zaps a
magical wand at a target.  If the target is not specified, and you are fighting
someone, then that character is used for a target.

You must HOLD a wand or a staff before using BRANDISH or ZAP.

All of these commands use up their objects.  Potions and scrolls have a single
charge.  Wands and staves have multiple charges.  When a magical object has no
more charges, it will be consumed.

These commands may require an item skill to be succesful, see the help entries
on the skills scrolls, staves, and wands for more information.

<<20>>
```

</details>

### Step 115: `Harnessimp: help ZAP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
BRANDISH QUAFF RECITE ZAP
Syntax: brandish
Syntax: quaff    <potion>
Syntax: recite   <scroll> <target>
Syntax: zap      <target>
Syntax: zap

BRANDISH brandishes a magical staff.  QUAFF quaffs a magical potion (as opposed
to DRINK, which drinks mundane liquids).  RECITE recites a magical scroll; the
<target> is optional, depending on the nature of the scroll.  ZAP zaps a
magical wand at a target.  If the target is not specified, and you are fighting
someone, then that character is used for a target.

You must HOLD a wand or a staff before using BRANDISH or ZAP.

All of these commands use up their objects.  Potions and scrolls have a single
charge.  Wands and staves have multiple charges.  When a magical object has no
more charges, it will be consumed.

These commands may require an item skill to be succesful, see the help entries
on the skills scrolls, staves, and wands for more information.

<<20>>
```

</details>

### Step 116: `Harnessimp: help CONSIDER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
CONSIDER
Syntax: consider <character>

CONSIDER tells you what your chances are of killing a character.
Of course, it's only a rough estimate.

<<20>>
```

</details>

### Step 117: `Harnessimp: help FOLLOW`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
FOLLOW GROUP
Syntax: follow <character>
Syntax: group
Syntax: group <character>

FOLLOW starts you following another character.  To stop following anyone else,
just FOLLOW <yourself>.

GROUP <character> makes someone who is following you a member of your group.
Group members share experience points from kills and may use the GTELL and
SPLIT commands.  If anyone in your group is attacked, you will automatically
join the fight.

If the <character> is already a member of your group, then GROUP will
kick out the <character> from your group.  Characters can also leave your
group by using a FOLLOW command to stop following you.

GROUP with no argument shows statistics for each character in your group.

You may FOLLOW and GROUP only with characters who are within five levels of
your own.

<<20>>
```

</details>

### Step 118: `Harnessimp: help GROUP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (63 lines).

<details><summary>output</summary>

```text
FOLLOW GROUP
Syntax: follow <character>
Syntax: group
Syntax: group <character>

FOLLOW starts you following another character.  To stop following anyone else,
just FOLLOW <yourself>.

GROUP <character> makes someone who is following you a member of your group.
Group members share experience points from kills and may use the GTELL and
SPLIT commands.  If anyone in your group is attacked, you will automatically
join the fight.

If the <character> is already a member of your group, then GROUP will
kick out the <character> from your group.  Characters can also leave your
group by using a FOLLOW command to stop following you.

GROUP with no argument shows statistics for each character in your group.

You may FOLLOW and GROUP only with characters who are within five levels of
your own.

============================================================

The following skills and groups are available to your chacter:
(this list may be seen again by typing list)

============================================================

The following commands are available:
list         display all groups and skills not yet bought
learned      show all groups and skills bought
premise      brief explanation of creation points and skill groups
add <name>   buy a skill or group
drop <name>  discard a skill or group
info <name>  list the skills or spells contained within a group
help <name>  help on skills and groups, or other help topics
done	     exit the character generation process

============================================================

The ROM skill system allows you to fully customize your new character, making
him or her skilled in the skills you choose.  But beware, the skills you pick
at character creation are the only skills you will ever learn.  Skills are
paid for with creation points, and the more creation points you have, the
harder it is to gain a level.  Furthermore, higher-cost skills are harder to
practice.

Skill groups are like package deals for characters -- sets of skills or spells
that are closely related, and hence can be learned as a unit.  There is a
default skill group for each class, which can be selected for a balanced
selection of skills at a somewhat reduced cost.

The experience breakdown is as follows:
points   exp/level     points   exp/level
40        1000         90        6000
50        1500         100       8000
60	  2000         110      12000
70        3000         120      16000
80        4000         130      24000
The table continues in a similar manner for higher point totals.

<<20>>
```

</details>

### Step 119: `Harnessimp: help VISIBLE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
VISIBLE
VISIBLE cancels your hiding and sneaking, as well as any invisibility,
making you visible again.

<<20>>
```

</details>

### Step 120: `Harnessimp: help QUIT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
QUIT RENT SAVE
Syntax: QUIT
Syntax: RENT ... not!
Syntax: SAVE

SAVE saves your character and object.  The game saves your character every
15 minutes regardless, and is the preferred method of saving.  Typing save
will block all other command for about 20 seconds, so use it sparingly.
(90+ players all typing save every 30 seconds just generated too much lag)

Some objects, such as keys and potions, may not be saved.

QUIT leaves the game.  You may QUIT anywhere.  When you re-enter the game
you will be back in the same room.

QUIT automatically does a SAVE, so you can safely leave the game with just one
command.  Nevertheless it's a good idea to SAVE before QUIT.  If you get into
the habit of using QUIT without SAVE, and then you play some other mud that
doesn't save before quitting, you're going to regret it.

There is no RENT in this mud.  Just SAVE and QUIT whenever you want to leave.

<<20>>
```

</details>

### Step 121: `Harnessimp: help RENT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
QUIT RENT SAVE
Syntax: QUIT
Syntax: RENT ... not!
Syntax: SAVE

SAVE saves your character and object.  The game saves your character every
15 minutes regardless, and is the preferred method of saving.  Typing save
will block all other command for about 20 seconds, so use it sparingly.
(90+ players all typing save every 30 seconds just generated too much lag)

Some objects, such as keys and potions, may not be saved.

QUIT leaves the game.  You may QUIT anywhere.  When you re-enter the game
you will be back in the same room.

QUIT automatically does a SAVE, so you can safely leave the game with just one
command.  Nevertheless it's a good idea to SAVE before QUIT.  If you get into
the habit of using QUIT without SAVE, and then you play some other mud that
doesn't save before quitting, you're going to regret it.

There is no RENT in this mud.  Just SAVE and QUIT whenever you want to leave.

<<20>>
```

</details>

### Step 122: `Harnessimp: help SAVE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
QUIT RENT SAVE
Syntax: QUIT
Syntax: RENT ... not!
Syntax: SAVE

SAVE saves your character and object.  The game saves your character every
15 minutes regardless, and is the preferred method of saving.  Typing save
will block all other command for about 20 seconds, so use it sparingly.
(90+ players all typing save every 30 seconds just generated too much lag)

Some objects, such as keys and potions, may not be saved.

QUIT leaves the game.  You may QUIT anywhere.  When you re-enter the game
you will be back in the same room.

QUIT automatically does a SAVE, so you can safely leave the game with just one
command.  Nevertheless it's a good idea to SAVE before QUIT.  If you get into
the habit of using QUIT without SAVE, and then you play some other mud that
doesn't save before quitting, you're going to regret it.

There is no RENT in this mud.  Just SAVE and QUIT whenever you want to leave.

<<20>>
```

</details>

### Step 123: `Harnessimp: help RECALL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
RECALL /
Syntax: RECALL

RECALL prays to Mota for miraculous transportation from where you are
back to the Temple of Midgaard.  '/' is a synonym for RECALL.

If you RECALL during combat, you will lose experience (more than for fleeing),
and you will have a chance of failing (again, more than for fleeing).  This
chance is based on your recall skill, although a 100% recall does not
insure success.

RECALL costs half of your movement points.

RECALL doesn't work in certain god-forsaken rooms.  Characters afflicted by a
curse may not recall at all.

<<20>>
```

</details>

### Step 124: `Harnessimp: help /`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
RECALL /
Syntax: RECALL

RECALL prays to Mota for miraculous transportation from where you are
back to the Temple of Midgaard.  '/' is a synonym for RECALL.

If you RECALL during combat, you will lose experience (more than for fleeing),
and you will have a chance of failing (again, more than for fleeing).  This
chance is based on your recall skill, although a 100% recall does not
insure success.

RECALL costs half of your movement points.

RECALL doesn't work in certain god-forsaken rooms.  Characters afflicted by a
curse may not recall at all.

<<20>>
```

</details>

### Step 125: `Harnessimp: help SPLIT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Syntax: SPLIT <silver> <gold>

SPLIT splits some coins  between you and all the members of your
group who are in the same room as you.  It's customary to SPLIT
the loot after a kill.  The first argument is the amount of silver
the split (0 is acceptable), and the second gold (optional).
Examples:
split 30 	--> split 30 silver
split 20 50	--> split 20 silver, 50 gold
split  0 10	--> split 10 gold

<<20>>
```

</details>

### Step 126: `Harnessimp: help STEAL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
STEAL
Syntax: STEAL coins <character>
Syntax: STEAL <object> <character>

STEAL attempts to steal coins, or an object, from a character.

There are penalties for using STEAL on other players.

In order to STEAL successfully, you must practice the appropriate skill.

============================================================

Theft is the defining skill of the thief, and is only available to that class.
It allows items to be stolen from the inventory of monsters and characters,
and even from shops!  But beware, shop keepers gaurd their merchandise
carefully, and attempting to steal from a character earns you a THIEF flag
if you are caught (making you free game for killing).

<<20>>
```

</details>

### Step 127: `Harnessimp: help PRACTICE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
PRACTICE
Syntax: PRACTICE
Syntax: PRACTICE <skill|spell>

PRACTICE without an argument tells you your current ability level in all
the skills and spells available to you.  You can check this anywhere.

PRACTICE with an argument practice that skill or spell.  Your learning
percentage varies from 0% (unlearned) to a some maximum between 80% and 100%,
depending on your class.  You must be at a guild master to practice.

The higher your intelligence, the more you will learn at each practice
session.  The higher your wisdom, the more practice sessions you will
have each time you gain a level.  Unused sessions are saved until you
do use them.

<<20>>
```

</details>

### Step 128: `Harnessimp: help TRAIN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
TRAIN
Syntax: train <str int wis dex con hp mana>

TRAIN increases one of your attributes.  When you start the game, your
character has standard attributes based on your class, and several
initial training sessions.  You can increase your attributes by
using these sessions at a trainer (there are several in town).

It takes one training session to improve an attribute, or to increase
mana or hp by 10.  You receive one session per level.

The best attributes to train first are WIS and CON.  WIS gives you more
practice when you gain a level.  CON gives you more hit points.
In the long run, your character will be most powerful if you train
WIS and CON both to 18 before practising or training anything else.

<<20>>
```

</details>

### Step 129: `Harnessimp: help ADVANCE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
ADVANCE
Syntax: advance <character> <level>

ADVANCE sets a character's level to the specified value.  It is the
only way to create new immortal characters within the game.  ADVANCE
may also be used to demote characters.

<<20>>
```

</details>

### Step 130: `Harnessimp: help TRUST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
TRUST
Syntax: trust <character> <level>

TRUST sets a character's trust to the specified level.  This is similar to
advancing the character for accessing immortal commands, but has no effect
on combat strength, et cetera.  You can give more trust to mortal (or
immortal) characters to give them access to more power without messing up
the character.  You can also restrict a player's trust to less than their
natural level.

A trust of 0 means to use the character's natural level again.

<<20>>
```

</details>

### Step 131: `Harnessimp: help ALLOW`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
ALLOW BAN PERMBAN
Syntax: allow   <site>
	ban     <site> <newbies|all|permit>
	ban

BAN <site> prohibits players from that site from logging in.  BAN with
no arguments lists the banned sites.  ALLOW <site> removes a site from
the ban list, if the remover is of equal or higher level than the banner.

A site may have all players, new players, or non-permitted players (set
by editing the player file) banned, by changing the argument after the site.
*s may be used to ban either by suffix (*.edu), prefix (labmac*), or
content (*andrews*), but be careful not to accidently lock out too many
sites with a wildcard.  Bans do not save unless the permban command is used.

<<20>>
```

</details>

### Step 132: `Harnessimp: help BAN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
ALLOW BAN PERMBAN
Syntax: allow   <site>
	ban     <site> <newbies|all|permit>
	ban

BAN <site> prohibits players from that site from logging in.  BAN with
no arguments lists the banned sites.  ALLOW <site> removes a site from
the ban list, if the remover is of equal or higher level than the banner.

A site may have all players, new players, or non-permitted players (set
by editing the player file) banned, by changing the argument after the site.
*s may be used to ban either by suffix (*.edu), prefix (labmac*), or
content (*andrews*), but be careful not to accidently lock out too many
sites with a wildcard.  Bans do not save unless the permban command is used.

<<20>>
```

</details>

### Step 133: `Harnessimp: help PERMBAN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
ALLOW BAN PERMBAN
Syntax: allow   <site>
	ban     <site> <newbies|all|permit>
	ban

BAN <site> prohibits players from that site from logging in.  BAN with
no arguments lists the banned sites.  ALLOW <site> removes a site from
the ban list, if the remover is of equal or higher level than the banner.

A site may have all players, new players, or non-permitted players (set
by editing the player file) banned, by changing the argument after the site.
*s may be used to ban either by suffix (*.edu), prefix (labmac*), or
content (*andrews*), but be careful not to accidently lock out too many
sites with a wildcard.  Bans do not save unless the permban command is used.

<<20>>
```

</details>

### Step 134: `Harnessimp: help REBOOT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
REBOOT SHUTDOWN
Syntax: reboot
	shutdown

Reboot shuts down the server.  When the normal 'startup' script is used
to control the server, a delay of fifteen seconds will ensue (to allow
old connections to die), followed by a reboot.

Shutdown shuts down the server and prevents the normal 'startup' script
from restarting it.

<<20>>
```

</details>

### Step 135: `Harnessimp: help SHUTDOWN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
REBOOT SHUTDOWN
Syntax: reboot
	shutdown

Reboot shuts down the server.  When the normal 'startup' script is used
to control the server, a delay of fifteen seconds will ensue (to allow
old connections to die), followed by a reboot.

Shutdown shuts down the server and prevents the normal 'startup' script
from restarting it.

<<20>>
```

</details>

### Step 136: `Harnessimp: help WIZLOCK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
WIZLOCK NEWLOCK
Syntax: wizlock
	newlock

Wizlock and newlock both block login attempts to ROM. Wizlock locks
out all non-gods (i.e. level less than 51), except for link-dead players who
are returning.  Newlock only locks out new character generation, typically
used for preventing a spammer from returning.  Wizlocking should be avoided,
and newlocking should be accompanied by mail or a note to the imps.

A god must be at least Supreme level to wizlock the game.

<<20>>
```

</details>

### Step 137: `Harnessimp: help NEWLOCK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
WIZLOCK NEWLOCK
Syntax: wizlock
	newlock

Wizlock and newlock both block login attempts to ROM. Wizlock locks
out all non-gods (i.e. level less than 51), except for link-dead players who
are returning.  Newlock only locks out new character generation, typically
used for preventing a spammer from returning.  Wizlocking should be avoided,
and newlocking should be accompanied by mail or a note to the imps.

A god must be at least Supreme level to wizlock the game.

<<20>>
```

</details>

### Step 138: `Harnessimp: help DENY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
DENY
Syntax: deny <name>

Deny locks a character out of a game permanently, rendering their character
name unusable.  It may only be removed by editing the file, for this reason
freeze is usually preferred.

<<20>>
```

</details>

### Step 139: `Harnessimp: help DISCONNECT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
DISCONNECT
Syntax: disconnect <name>

Disconnect breaks a player's link to the game, dumping them back to the telnet
prompt.  This is a non-lethal way of getting rid of spammers and annoying
players.

<<20>>
```

</details>

### Step 140: `Harnessimp: help FREEZE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
FREEZE
Syntax: freeze <name>

FREEZE <character> is a toggle which prevents a character from issuing any
commands at all. It can be removed from within the game, so freezing a
troublemaker is usually a better option than they deny command.

<<20>>
```

</details>

### Step 141: `Harnessimp: help FORCE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
FORCE
Syntax: force <character> <command>
Syntax: force all <command>

FORCE forces one character to execute a command, except of course delete.

Below level 57 (Deity) force can only be used on mobiles, and force all is
unavailable.  You also cannot 'force orc murder hugo', for example.

FORCE 'all' forces all player characters to execute a command.
This is typically used for 'force all save'.

<<20>>
```

</details>

### Step 142: `Harnessimp: help SOCKETS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
SOCKETS
Syntax: sockets
	sockets <name>

SOCKETS reports all of the visible users connected to the server, including
users in the process of logging in.  The two numbers inside brackets are the
channel number and the 'connected' state.  The 'connected' states are listed in
merc.h: 0 is CON_PLAYING; non-zero values are various states of logging in.

The optional name argument shows the site of a player, or optional can be used
to identify switched gods (i.e. socket orc shows the name of anyone switched
into an orc).

<<20>>
```

</details>

### Step 143: `Harnessimp: help LOAD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
LOAD
Syntax: load mob <vnum>
	load obj <vnum> <level>

The load command is used to load new objects or mobiles (use clone to
duplicate strung items and mobs).  The vnums can be found with the vnum
command, or by stat'ing an existing mob or object.

Load puts objects in inventory if they can be carried, otherwise they are
put in the room.  Mobiles are always put into the same room as the god. Old
format objects must be given a level argument to determine their power, new
format objects have a preset level that cannot be changed without set.
(see also clone, vnum, stat)

<<20>>
```

</details>

### Step 144: `Harnessimp: help SET`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
SET
Syntax: set mob   <mobile> <field> <value>
	set obj   <object> <field> <value>
	set room  <number> <field> <value>
	set skill <char>   <name>  <rating>
	set skill <char>   all     <rating>

The set command is used to change the numerical values of the various data
structures. Type set <class> without an argument to see a listing of options.
Set skill all (pc's only) will set all the character's skills to the value
given.  Use string to change the strings on an object or mobile.
(see also string, stat)

<<20>>
```

</details>

### Step 145: `Harnessimp: help STRING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
STRING
Syntax: string obj <field> <string>
	string mob <field> <string>

The string command changes the various strings associated with an object or
mobile.  A full list of fields can be viewed by typing string obj or string
mob.  Sorry, multi-line strings are not yet supported.

<<20>>
```

</details>

### Step 146: `Harnessimp: help NOCHANNEL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
NOCHANNEL NOEMOTE NOSHOUT NOTELL
Syntax: nochannel <character>
	noemote   <character>
	noshout   <character>
	notell    <character>

Noemote, noshout, and notell are used to muffle other characters, by
preventing them from emoting, shouting, and telling, respectively.
Characters who are noshout'ed or no'telled will also not receive those
forms of communication.

The nochannel command is similar, but more drastic. It prevents the victim
from using any of the channels (gossip, cgossip, Q/A, music) on the game.
Nochannels usually result from swearing or spamming on public channels.

<<20>>
```

</details>

### Step 147: `Harnessimp: help NOEMOTE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
NOCHANNEL NOEMOTE NOSHOUT NOTELL
Syntax: nochannel <character>
	noemote   <character>
	noshout   <character>
	notell    <character>

Noemote, noshout, and notell are used to muffle other characters, by
preventing them from emoting, shouting, and telling, respectively.
Characters who are noshout'ed or no'telled will also not receive those
forms of communication.

The nochannel command is similar, but more drastic. It prevents the victim
from using any of the channels (gossip, cgossip, Q/A, music) on the game.
Nochannels usually result from swearing or spamming on public channels.

<<20>>
```

</details>

### Step 148: `Harnessimp: help NOSHOUT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
NOCHANNEL NOEMOTE NOSHOUT NOTELL
Syntax: nochannel <character>
	noemote   <character>
	noshout   <character>
	notell    <character>

Noemote, noshout, and notell are used to muffle other characters, by
preventing them from emoting, shouting, and telling, respectively.
Characters who are noshout'ed or no'telled will also not receive those
forms of communication.

The nochannel command is similar, but more drastic. It prevents the victim
from using any of the channels (gossip, cgossip, Q/A, music) on the game.
Nochannels usually result from swearing or spamming on public channels.

<<20>>
```

</details>

### Step 149: `Harnessimp: help NOTELL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
NOCHANNEL NOEMOTE NOSHOUT NOTELL
Syntax: nochannel <character>
	noemote   <character>
	noshout   <character>
	notell    <character>

Noemote, noshout, and notell are used to muffle other characters, by
preventing them from emoting, shouting, and telling, respectively.
Characters who are noshout'ed or no'telled will also not receive those
forms of communication.

The nochannel command is similar, but more drastic. It prevents the victim
from using any of the channels (gossip, cgossip, Q/A, music) on the game.
Nochannels usually result from swearing or spamming on public channels.

<<20>>
```

</details>

### Step 150: `Harnessimp: help PARDON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
PARDON
Syntax: pardon <character> killer
	pardon <character> thief

Pardon pardons a player for their crimes.  Don't pardon a player unless you
are sure they deserve it.  Being killed by Hassan acts as an automatic
pardon.

<<20>>
```

</details>

### Step 151: `Harnessimp: help PURGE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
PURGE
Syntax: purge
	purge <character>

Purge is used to clean up the world.  Purge with no arguments removes all the
NPC's and objects in the current room.  Purge with an argument purges one
character from anywhere in the world.

Purge will not get rid of PC's, or objects or mobiles with a NOPURGE flag
set (i.e. the pit, the fountain, shopkeepers, Hassan).  Mobiles may be
purged if they are called directly by name.

<<20>>
```

</details>

### Step 152: `Harnessimp: help RESTORE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
RESTORE
Syntax: restore <character>
	restore room
	restore all

Restore restores full hit points, mana points, and movement points to the
target character.  It also heals poison, plague, and blindness.

Restore room (or restore with no argument) performs a restore on every player
in the room, restore all does the same for all connected players. Restore all
is only usable by creators and implementors.  Restore should be used sparingly
or not at all.

<<20>>
```

</details>

### Step 153: `Harnessimp: help SLAY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
SLAY
Syntax: slay <character>

Slay kills a character in cold blood, no saving throw.  Best not to use this
command on players if you enjoy being a god.

<<20>>
```

</details>

### Step 154: `Harnessimp: help TRANSFER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
TRANSFER TELEPORT
Syntax: transfer <character>
	transfer all
	transfer <character> <location>
	transfer all         <location>

Transfer transfers the target character, or ALL player characters,
to your current location (default) or to a specified location. Trans all
should almost never be used, as 100 players popping into one room can have
horrible effects on slow links. Teleport is a synonym for transfer.

<<20>>
```

</details>

### Step 155: `Harnessimp: help TELEPORT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
TRANSFER TELEPORT
Syntax: transfer <character>
	transfer all
	transfer <character> <location>
	transfer all         <location>

Transfer transfers the target character, or ALL player characters,
to your current location (default) or to a specified location. Trans all
should almost never be used, as 100 players popping into one room can have
horrible effects on slow links. Teleport is a synonym for transfer.

============================================================

TELEPORT
Syntax: cast <teleport>

This spell takes you from your current location to a random location somewhere
in the world.

<<20>>
```

</details>

### Step 156: `Harnessimp: help AT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (28 lines).

<details><summary>output</summary>

```text
AT
Syntax: at <location> <command>

At executes the given command (which may have arguments) at the given
location.  The location may be specified as a vnum, as the name of
a mobile, or as the name of an object.

At works by temporarily moving you to that location, executing the
command, and then moving you back (if the command didn't change your
location).

============================================================

The attack spells are essentially powerful curses, fueled by divine energy
rather than magical power (like the combat spells are). They are less powerful
than the combat spells, but can still deal out a stinging blow.  Mages and
thieves cannot use this group.  The attack spell group consists of the
following spells:

demonfire	a powerful, but very evil, spell
dispel evil	torments evil foes
dispel good	calls down unholy power on good creatures
earthquake	brings the power of earth to bear against your foes
flamestrike	sends a column of flame from the heavens
heat metal	heats metal equipment to searing tempatures
ray of truth	sends forth a blinding ray of holy energy

<<20>>
```

</details>

### Step 157: `Harnessimp: help ECHO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
ECHO GECHO PECHO
Syntax: echo  <message>
	gecho <message>
	pecho <character> <message>

These commands all perform similar functions.  Echo sends the message to
all characters in the same room as the user, with no indication of who sent
it.  Gecho does the same for all players connected to the game, and pecho
sends the message to the player specified as the target.  Any higher-level
god will see a prompt in front of your message, informing him or her that it
is an echo.

<<20>>
```

</details>

### Step 158: `Harnessimp: help GECHO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
ECHO GECHO PECHO
Syntax: echo  <message>
	gecho <message>
	pecho <character> <message>

These commands all perform similar functions.  Echo sends the message to
all characters in the same room as the user, with no indication of who sent
it.  Gecho does the same for all players connected to the game, and pecho
sends the message to the player specified as the target.  Any higher-level
god will see a prompt in front of your message, informing him or her that it
is an echo.

<<20>>
```

</details>

### Step 159: `Harnessimp: help PECHO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
ECHO GECHO PECHO
Syntax: echo  <message>
	gecho <message>
	pecho <character> <message>

These commands all perform similar functions.  Echo sends the message to
all characters in the same room as the user, with no indication of who sent
it.  Gecho does the same for all players connected to the game, and pecho
sends the message to the player specified as the target.  Any higher-level
god will see a prompt in front of your message, informing him or her that it
is an echo.

<<20>>
```

</details>

### Step 160: `Harnessimp: help GOTO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
GOTO
Syntax: goto <location>

Goto takes you to a location.  The location may be specified as a vnum,
as the name of a mobile, or as the name of an object.

You may not Goto a room if it is PRIVATE and has two (or more) characters
already present, or if it is SOLITARY and has one (or more) characters
already present. Some other rooms are barred to players below a certain
god level.

Implementors can use the violate command to get into private rooms.

<<20>>
```

</details>

### Step 161: `Harnessimp: help HOLYLIGHT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
HOLYLIGHT INVIS WIZINVIS
Syntax: holylight
	wiznvis <level>

Holylight is a toggle that allows you to see (almost) every character and
mobile in the game.  With holy light, you can see what's in the game more
easily.  Without holy light, you can see what mortal players see.

Wizinvis takes a level argument, and will mke you invisible to all players of
a lower level than your invisibility level.  It defaults to the maximum
(your level) if no argument is given.  Wizi 60 characters are totally
invisible.

<<20>>
```

</details>

### Step 162: `Harnessimp: help INVIS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (28 lines).

<details><summary>output</summary>

```text
HOLYLIGHT INVIS WIZINVIS
Syntax: holylight
	wiznvis <level>

Holylight is a toggle that allows you to see (almost) every character and
mobile in the game.  With holy light, you can see what's in the game more
easily.  Without holy light, you can see what mortal players see.

Wizinvis takes a level argument, and will mke you invisible to all players of
a lower level than your invisibility level.  It defaults to the maximum
(your level) if no argument is given.  Wizi 60 characters are totally
invisible.

============================================================

INVIS 'MASS INVIS' INVISIBLITY
Syntax: cast 'invisibility' <character>
Syntax: cast 'invisibility' <object>
Syntax: cast 'mass invis'

The INVIS spell makes the target character invisible.  Invisible characters
will become visible when they attack. It may also be cast on an object
to render the object invisible.

The MASS INVIS spell makes all characters in the caster's group invisible,
including the caster.

<<20>>
```

</details>

### Step 163: `Harnessimp: help WIZINVIS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
HOLYLIGHT INVIS WIZINVIS
Syntax: holylight
	wiznvis <level>

Holylight is a toggle that allows you to see (almost) every character and
mobile in the game.  With holy light, you can see what's in the game more
easily.  Without holy light, you can see what mortal players see.

Wizinvis takes a level argument, and will mke you invisible to all players of
a lower level than your invisibility level.  It defaults to the maximum
(your level) if no argument is given.  Wizi 60 characters are totally
invisible.

<<20>>
```

</details>

### Step 164: `Harnessimp: help INCOGNITO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
INCOGNITO
Toggling your incognito status will hide your presence from people outside the
room you are in, but leave you visible to those who are with you.  It takes
a level argument similar to wizinvis, people at that level or higher can see
you regarless of location.

<<20>>
```

</details>

### Step 165: `Harnessimp: help MEMORY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
MEMORY
Syntax: memory

Memory reports the size of your mud.

The 'Mobs' and 'Objs' lines report the number of types of mobiles and objects,
not the number of instances currently in the game.

The 'Strings' line shows memory used by area-file strings.  These strings have
a maximum limit, which is also shown.

The 'Perms' line shows permanently allocated memory blocks.  There is no limit
on the number and size of these blocks.

<<20>>
```

</details>

### Step 166: `Harnessimp: help VNUM`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
VNUM
Syntax: vnum <name>
	vnum <obj or mob> <name>
	vnum skill <name>

Vnum finds all objects and mobiles with a particular name, and prints out
the results.  Use vnum obj or vnum mob to limit the search.  This vnum is
very useful for loading. Vnum skill returns the skill number (for set) and
the slot number (for making new zones) of a skill name.
(see also load)

<<20>>
```

</details>

### Step 167: `Harnessimp: help STAT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
STAT
Syntax: stat <name>
	stat mob  <name>
	stat obj  <name>
	stat room <number>

The stat command gives you detailed information on an object, mobile, or room
within the game.  Without a class argument, the command will return a object
(if found), a mobile (if no object exists, but a mobile does), or a room
(if a number is  given).  Stat room with no argument stats the room you are
standing in.  Stat can be used to find room vnums for goto.
(see also goto, transfer)

<<20>>
```

</details>

### Step 168: `Harnessimp: help MWHERE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
MWHERE
Syntax: mwhere <name>

Mwhere shows you the locations of all mobiles with a particular name.

<<20>>
```

</details>

### Step 169: `Harnessimp: help PEACE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
PEACE
Syntax: peace

Peace causes all characters in a room to stop fighting. It also strips the
AGGRESSIVE bit from mobiles.

<<20>>
```

</details>

### Step 170: `Harnessimp: help POOFIN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
POOFIN POOFOUT
Syntax: poofin  <message>
Syntax: pooffout <message>

The standard messages for goto are 'arrives in a swirling mist' and
'leaves in a swirling mist'.  You can replace these messages with messages of
your own choosing using the poofin and poofout commands.  These messages
must include your name somewhere in the string.

Poofin and poofout only show to characters who can see you.
(see also goto)

<<20>>
```

</details>

### Step 171: `Harnessimp: help POOFOUT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
POOFIN POOFOUT
Syntax: poofin  <message>
Syntax: pooffout <message>

The standard messages for goto are 'arrives in a swirling mist' and
'leaves in a swirling mist'.  You can replace these messages with messages of
your own choosing using the poofin and poofout commands.  These messages
must include your name somewhere in the string.

Poofin and poofout only show to characters who can see you.
(see also goto)

<<20>>
```

</details>

### Step 172: `Harnessimp: help PROTECT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (35 lines).

<details><summary>output</summary>

```text
PROTECT
Syntax: protect <character>

Protect is used to protect a character from unwanted snooping.  Removing
protected status from a character WILL be seen by that character.

============================================================

The protective spells are used to shield against harm, whether from spells or
physical attack.  They range from the weak armor spell to the sought-after
sanctuary charm.  Also included in this group are several spells for dispeling
hostile magics. Any class may use this group, which consists of the following
spells:

armor		provides the target with an extra layer of defense
cancellation	a powerful dispel, used for removing spells from friends
dispel magic	removes spells from enemies, not as effective as cancel
fireproof	shields items from the harmful effects of fire and acid
protection evil	provides defense from the attacks of evil creatures
protection good protects from the attacks of good beings
sanctuary	reduces all damage taken by the recipient by half
shield		puts a shimmering shield between you and your enemies
stoneskin	turns skin hard as stone, providing a huge armor boost

============================================================

Syntax: cast 'protection evil' <target>
	cast 'protection good' <target>

The protection spells reduce damage taken from attackers of the appropriate
ethos, and improve saving throws against all forms of magic. They may not
be cast on others, and one person cannot carry both defenses at the same
time.

<<20>>
```

</details>

### Step 173: `Harnessimp: help LOG`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
LOG SNOOP
Syntax: log   <character>
	log   all
	snoop <character>

Log <character> causes all of a character's commands to be logged into
the server's log file.  Like Freeze, it is a permanent character toggle.
Logs may only be used by creators and implementors, and should be accompanied
by mail to the implementors.

Certain commands (Password) are protected against log.  Conversely, certain
commands (especially immortal commands) are always logged.

Log all logs all character commands.  It is a server-wide toggle; it does not
persist across reboots. Please do not use this unless you tell the imps.

Snoop shows you a copy of all the input and output going to a character.
The character must have an open channel.  You may snoop more than one
character at a time. Try to respect privacy.

Snoop yourself to cancel all outstanding snoops.

<<20>>
```

</details>

### Step 174: `Harnessimp: help SNOOP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
LOG SNOOP
Syntax: log   <character>
	log   all
	snoop <character>

Log <character> causes all of a character's commands to be logged into
the server's log file.  Like Freeze, it is a permanent character toggle.
Logs may only be used by creators and implementors, and should be accompanied
by mail to the implementors.

Certain commands (Password) are protected against log.  Conversely, certain
commands (especially immortal commands) are always logged.

Log all logs all character commands.  It is a server-wide toggle; it does not
persist across reboots. Please do not use this unless you tell the imps.

Snoop shows you a copy of all the input and output going to a character.
The character must have an open channel.  You may snoop more than one
character at a time. Try to respect privacy.

Snoop yourself to cancel all outstanding snoops.

<<20>>
```

</details>

### Step 175: `Harnessimp: help SWITCH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
SWITCH RETURN
Syntax: switch <character>
	return

Switch switches you into the body of another character (who must not
already have a descriptor, e.g. you can't switch into a PC). You also cannot
switch into link-dead PCs.

Return returns you to your original body.

<<20>>
```

</details>

### Step 176: `Harnessimp: help RETURN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
SWITCH RETURN
Syntax: switch <character>
	return

Switch switches you into the body of another character (who must not
already have a descriptor, e.g. you can't switch into a PC). You also cannot
switch into link-dead PCs.

Return returns you to your original body.

<<20>>
```

</details>

### Step 177: `Harnessimp: help IMMTALK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
IMMTALK :
Syntax: immtalk <message>
	immtalk

Immtalk sends a message to all immortals.  : is a synonym for immtalk.
Using this command with no argument turns off the immortal channel (or
turns it back on).

<<20>>
```

</details>

### Step 178: `Harnessimp: help :`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
IMMTALK :
Syntax: immtalk <message>
	immtalk

Immtalk sends a message to all immortals.  : is a synonym for immtalk.
Using this command with no argument turns off the immortal channel (or
turns it back on).

<<20>>
```

</details>

### Step 179: `Harnessimp: help WIZNET`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
WIZNET
Syntax: wiznet
	wiznet show
	wiznet status
	wiznet <field>

Wiznet is sort of an immortal news service, to show important events to
the wiznetted immoral.  Wiznet by itself turns wiznet on and off,
wiznet show lists all settable flags (they are not detailed here),
wiznet status shows your current wiznet settings, and wiznet <field> toggles
a field on and off.  The events should be self-explanatory, if they are not,
fiddle with them a while.  More events are available at higher levels.

<<20>>
```

</details>

### Step 180: `Harnessimp: help WIZHELP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
WIZHELP
Syntax: wizhelp

Wizhelp provides a list of all the immortal commands.

<<20>>
```

</details>

### Step 181: `Harnessimp: help ARMOR`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
ARMOR
Syntax: cast armor <character>

This spell decreases (improves) the armor class of the target character
by 20 points.

<<20>>
```

</details>

### Step 182: `Harnessimp: help BLESS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
BLESS
Syntax: cast bless <character>
Syntax: cast bless <object>

This spell improves the to-hit roll and saving throw versus spell of the
target character by 1 for every 8 levels of the caster. It may also be
cast on an object to temporarily bless it (blessed weapons, for example,
are more effective against demonic beings).

<<20>>
```

</details>

### Step 183: `Harnessimp: help BLINDNESS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
BLINDNESS
Syntax: cast blindness <victim>

This spell renders the target character blind.

<<20>>
```

</details>

### Step 184: `Harnessimp: help ACID BLAST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BLAST' 'BURNING HANDS' 'COLOUR SPRAY' FIREBALL 'LIGHTNING BOLT'
  'MAGIC MISSILE' 'SHOCKING GRASP'
Syntax: cast 'acid blast'     <victim>
Syntax: cast 'burning hands'  <victim>
Syntax: cast 'colour spray'   <victim>
Syntax: cast 'fireball'       <victim>
Syntax: cast 'lightning bolt' <victim>
Syntax: cast 'magic missile'  <victim>
Syntax: cast 'shocking grasp' <victim>

These spells inflict damage on the victim.  The higher-level spells do
more damage.

<<20>>
```

</details>

### Step 185: `Harnessimp: help BURNING HANDS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BLAST' 'BURNING HANDS' 'COLOUR SPRAY' FIREBALL 'LIGHTNING BOLT'
  'MAGIC MISSILE' 'SHOCKING GRASP'
Syntax: cast 'acid blast'     <victim>
Syntax: cast 'burning hands'  <victim>
Syntax: cast 'colour spray'   <victim>
Syntax: cast 'fireball'       <victim>
Syntax: cast 'lightning bolt' <victim>
Syntax: cast 'magic missile'  <victim>
Syntax: cast 'shocking grasp' <victim>

These spells inflict damage on the victim.  The higher-level spells do
more damage.

<<20>>
```

</details>

### Step 186: `Harnessimp: help COLOUR SPRAY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BLAST' 'BURNING HANDS' 'COLOUR SPRAY' FIREBALL 'LIGHTNING BOLT'
  'MAGIC MISSILE' 'SHOCKING GRASP'
Syntax: cast 'acid blast'     <victim>
Syntax: cast 'burning hands'  <victim>
Syntax: cast 'colour spray'   <victim>
Syntax: cast 'fireball'       <victim>
Syntax: cast 'lightning bolt' <victim>
Syntax: cast 'magic missile'  <victim>
Syntax: cast 'shocking grasp' <victim>

These spells inflict damage on the victim.  The higher-level spells do
more damage.

<<20>>
```

</details>

### Step 187: `Harnessimp: help FIREBALL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BLAST' 'BURNING HANDS' 'COLOUR SPRAY' FIREBALL 'LIGHTNING BOLT'
  'MAGIC MISSILE' 'SHOCKING GRASP'
Syntax: cast 'acid blast'     <victim>
Syntax: cast 'burning hands'  <victim>
Syntax: cast 'colour spray'   <victim>
Syntax: cast 'fireball'       <victim>
Syntax: cast 'lightning bolt' <victim>
Syntax: cast 'magic missile'  <victim>
Syntax: cast 'shocking grasp' <victim>

These spells inflict damage on the victim.  The higher-level spells do
more damage.

<<20>>
```

</details>

### Step 188: `Harnessimp: help LIGHTNING BOLT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BLAST' 'BURNING HANDS' 'COLOUR SPRAY' FIREBALL 'LIGHTNING BOLT'
  'MAGIC MISSILE' 'SHOCKING GRASP'
Syntax: cast 'acid blast'     <victim>
Syntax: cast 'burning hands'  <victim>
Syntax: cast 'colour spray'   <victim>
Syntax: cast 'fireball'       <victim>
Syntax: cast 'lightning bolt' <victim>
Syntax: cast 'magic missile'  <victim>
Syntax: cast 'shocking grasp' <victim>

These spells inflict damage on the victim.  The higher-level spells do
more damage.

<<20>>
```

</details>

### Step 189: `Harnessimp: help MAGIC MISSILE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BLAST' 'BURNING HANDS' 'COLOUR SPRAY' FIREBALL 'LIGHTNING BOLT'
  'MAGIC MISSILE' 'SHOCKING GRASP'
Syntax: cast 'acid blast'     <victim>
Syntax: cast 'burning hands'  <victim>
Syntax: cast 'colour spray'   <victim>
Syntax: cast 'fireball'       <victim>
Syntax: cast 'lightning bolt' <victim>
Syntax: cast 'magic missile'  <victim>
Syntax: cast 'shocking grasp' <victim>

These spells inflict damage on the victim.  The higher-level spells do
more damage.

<<20>>
```

</details>

### Step 190: `Harnessimp: help SHOCKING GRASP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BLAST' 'BURNING HANDS' 'COLOUR SPRAY' FIREBALL 'LIGHTNING BOLT'
  'MAGIC MISSILE' 'SHOCKING GRASP'
Syntax: cast 'acid blast'     <victim>
Syntax: cast 'burning hands'  <victim>
Syntax: cast 'colour spray'   <victim>
Syntax: cast 'fireball'       <victim>
Syntax: cast 'lightning bolt' <victim>
Syntax: cast 'magic missile'  <victim>
Syntax: cast 'shocking grasp' <victim>

These spells inflict damage on the victim.  The higher-level spells do
more damage.

<<20>>
```

</details>

### Step 191: `Harnessimp: help CALL LIGHTNING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
'CALL LIGHTNING'
Syntax: cast 'call lightning'

This spell works only out of doors, and only when the weather is bad.
It calls down lightning bolts from Mota.

<<20>>
```

</details>

### Step 192: `Harnessimp: help CAUSE LIGHT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
'CAUSE LIGHT' 'CAUSE SERIOUS' 'CAUSE CRITICAL' HARM
Syntax: cast 'cause light'    <victim>
Syntax: cast 'cause serious'  <victim>
Syntax: cast 'cause critical' <victim>
Syntax: cast harm             <victim>

These spells inflict damage on the victim.  The higher-level spells do
more damage.

<<20>>
```

</details>

### Step 193: `Harnessimp: help CAUSE SERIOUS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
'CAUSE LIGHT' 'CAUSE SERIOUS' 'CAUSE CRITICAL' HARM
Syntax: cast 'cause light'    <victim>
Syntax: cast 'cause serious'  <victim>
Syntax: cast 'cause critical' <victim>
Syntax: cast harm             <victim>

These spells inflict damage on the victim.  The higher-level spells do
more damage.

<<20>>
```

</details>

### Step 194: `Harnessimp: help CAUSE CRITICAL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
'CAUSE LIGHT' 'CAUSE SERIOUS' 'CAUSE CRITICAL' HARM
Syntax: cast 'cause light'    <victim>
Syntax: cast 'cause serious'  <victim>
Syntax: cast 'cause critical' <victim>
Syntax: cast harm             <victim>

These spells inflict damage on the victim.  The higher-level spells do
more damage.

<<20>>
```

</details>

### Step 195: `Harnessimp: help HARM`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
'CAUSE LIGHT' 'CAUSE SERIOUS' 'CAUSE CRITICAL' HARM
Syntax: cast 'cause light'    <victim>
Syntax: cast 'cause serious'  <victim>
Syntax: cast 'cause critical' <victim>
Syntax: cast harm             <victim>

These spells inflict damage on the victim.  The higher-level spells do
more damage.

============================================================

This spell group is the opposite of healing.  The harmful spells are designed
to tear flesh from bone, rupture arteries, and generally turn the body against
itself.  Only priests and warriors may use this spell group.
In order of power, the harmful spells are:

cause light	inflicts minor wounds on an enemy
cause serious	inflicts wounds on a foe
cause critical  causes major damage to the target
harm		the most deadly harmful spell

<<20>>
```

</details>

### Step 196: `Harnessimp: help CHANGE SEX`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
'CHANGE SEX'
Syntax: cast 'change sex' <victim>

This spell changes the sex of the victim (temporarily).

<<20>>
```

</details>

### Step 197: `Harnessimp: help CHARM PERSON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
'CHARM PERSON'
Syntax: cast 'charm person' <victim>

This spell, if successful, causes the victim to follow you and to take orders
from you.  Use ORDER to order your charmed followers.

You are responsible for the actions of your followers.  Conversely, other
people who attack your followers will be penalized as if they attacked you.

<<20>>
```

</details>

### Step 198: `Harnessimp: help CHILL TOUCH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
'CHILL TOUCH'
Syntax: cast 'chill touch' <victim>

This spell inflicts damage on the victim and also reduces the victim's
strength by one.

<<20>>
```

</details>

### Step 199: `Harnessimp: help CONTINUAL LIGHT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
'CONTINUAL LIGHT'
Syntax: cast 'continual light'
Syntax: cast 'continual light' <object>

This spell creates a ball of light, which you can hold as a light source.
The ball of light will last indefinitely. It may also be used on an object
to give it an enchanted glow.

<<20>>
```

</details>

### Step 200: `Harnessimp: help CONTROL WEATHER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
'CONTROL WEATHER'
Syntax: cast 'control weather' better
Syntax: cast 'control weather' worse

This spell makes the weather either better or worse.

<<20>>
```

</details>

### Step 201: `Harnessimp: help CREATE FOOD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
'CREATE FOOD'
Syntax: cast 'create food'

This spell creates a Magic Mushroom, which you or anyone else can eat.

<<20>>
```

</details>

### Step 202: `Harnessimp: help CREATE SPRING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
'CREATE SPRING'
Syntax: cast 'create spring'

This spell brings forth a magical spring from the ground, which has the
same properties as a fountain.

<<20>>
```

</details>

### Step 203: `Harnessimp: help CREATE WATER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
'CREATE WATER'
Syntax: cast 'create water' <drink-container>

This spell replenishes a drink container with water.

<<20>>
```

</details>

### Step 204: `Harnessimp: help CURE BLINDNESS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
'CURE BLINDNESS'
Syntax: cast 'cure blindness' <character>

This spell cures blindness in one so unfortunate.

<<20>>
```

</details>

### Step 205: `Harnessimp: help CURE POISON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
'CURE POISON'
Syntax: cast 'cure poison' <character>

This spell cures poison in one so unfortunate.

<<20>>
```

</details>

### Step 206: `Harnessimp: help CURE LIGHT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
'CURE LIGHT' 'CURE SERIOUS' 'CURE CRITICAL' HEAL
Syntax: cast 'cure light'    <character>
Syntax: cast 'cure serious'  <character>
Syntax: cast 'cure critical' <character>
Syntax: cast 'heal'          <character>

These spells cure damage on the target character.  The higher-level spells
heal more damage.

(see 'help healer' for details on the heal command)

<<20>>
```

</details>

### Step 207: `Harnessimp: help CURE SERIOUS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
'CURE LIGHT' 'CURE SERIOUS' 'CURE CRITICAL' HEAL
Syntax: cast 'cure light'    <character>
Syntax: cast 'cure serious'  <character>
Syntax: cast 'cure critical' <character>
Syntax: cast 'heal'          <character>

These spells cure damage on the target character.  The higher-level spells
heal more damage.

(see 'help healer' for details on the heal command)

<<20>>
```

</details>

### Step 208: `Harnessimp: help CURE CRITICAL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
'CURE LIGHT' 'CURE SERIOUS' 'CURE CRITICAL' HEAL
Syntax: cast 'cure light'    <character>
Syntax: cast 'cure serious'  <character>
Syntax: cast 'cure critical' <character>
Syntax: cast 'heal'          <character>

These spells cure damage on the target character.  The higher-level spells
heal more damage.

(see 'help healer' for details on the heal command)

<<20>>
```

</details>

### Step 209: `Harnessimp: help HEAL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (42 lines).

<details><summary>output</summary>

```text
'CURE LIGHT' 'CURE SERIOUS' 'CURE CRITICAL' HEAL
Syntax: cast 'cure light'    <character>
Syntax: cast 'cure serious'  <character>
Syntax: cast 'cure critical' <character>
Syntax: cast 'heal'          <character>

These spells cure damage on the target character.  The higher-level spells
heal more damage.

(see 'help healer' for details on the heal command)

============================================================

HEALER
The healer decided to grab a quick buck, and now charges for his heals.  Some
services are still free to players of level 10 or below, however.  To see
a full listing of the healer's services, type 'heal' at his residence. To
receive healing, bring plenty of money, and type 'heal <spell>'.

============================================================

The healing spells are used to cure the wounds that adventurers inevitably
suffer in battle.  For curing other conditions, such as poison, see the
curative spell group.  Only warriors and priests have access to this group.
In order of power, the healing spells are:

cure light	heals minor wounds
refresh		restores vigor to a tired adventurer
cure serious	heals wounds
cure critical	closes all but the worst wounds
heal		the most powerful healing spell
mass healing	casts a heal spell on each player in the room

============================================================

Syntax: cast 'mass healing'

The mass healing spell, as its name might suggest, performs a healing spell
on all players in the room.  It also throws in a refresh spell for good
measure.

<<20>>
```

</details>

### Step 210: `Harnessimp: help CURSE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
CURSE
Syntax: cast 'curse' <character>

This spell reduces the character's to-hit roll and save versus spells.
It also renders the character unclean in the eyes of Mota and
unable to RECALL. Curse may be used to fill equipment with evil power,
allowing (for example) weapons to do more damage to particularly holy
opponents.

<<20>>
```

</details>

### Step 211: `Harnessimp: help DETECT EVIL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
'DETECT EVIL'
Syntax: cast 'detect evil'

This spell enables the caster to detect evil characters, which will
reveal a characteristic red aura.

<<20>>
```

</details>

### Step 212: `Harnessimp: help DETECT HIDDEN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
'DETECT HIDDEN'
Syntax: cast 'detect hidden'

This spell enables the caster to detect hidden creatures.

<<20>>
```

</details>

### Step 213: `Harnessimp: help DETECT INVIS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
'DETECT INVIS'
Syntax: cast 'detect invis'

This spell enables the caster to detect invisible objects and characters.

<<20>>
```

</details>

### Step 214: `Harnessimp: help DETECT MAGIC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
'DETECT MAGIC'
Syntax: cast 'detect magic'

This spell enables the caster to detect magical objects.

<<20>>
```

</details>

### Step 215: `Harnessimp: help DETECT POISON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
'DETECT POISON'
Syntax: cast 'detect poison' <object>

This spell detects the presence of poison in food or drink.

<<20>>
```

</details>

### Step 216: `Harnessimp: help DISPEL EVIL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
'DISPEL EVIL'
Syntax: cast 'dispel evil' <victim>

This spell invokes the wrath of Mota on an evil victim. It can be very
dangerous for casters who are not pure of heart.

<<20>>
```

</details>

### Step 217: `Harnessimp: help DISPEL MAGIC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
'DISPEL MAGIC' CANCELLATION
Syntax: cast 'dispel magic' <character>
        cast 'cancellation' <characte>

Both of these spells remove magical effects from the target.  Dispel magic
has a reduced chance of working, and is considering an attack spell.
Cancellation can only be used on allies, but is much more effective and does
not provoke attack.  Unfortunately, the spells do not discriminate between
harmful and benign spells.

The chance of dispelling is based on the level of the spell. Permanent spells
(such as mobile sanctuary) are much harder to remove.  Not all spells may
be dispelled, notable examples are poison and plague.

<<20>>
```

</details>

### Step 218: `Harnessimp: help CANCELLATION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
'DISPEL MAGIC' CANCELLATION
Syntax: cast 'dispel magic' <character>
        cast 'cancellation' <characte>

Both of these spells remove magical effects from the target.  Dispel magic
has a reduced chance of working, and is considering an attack spell.
Cancellation can only be used on allies, but is much more effective and does
not provoke attack.  Unfortunately, the spells do not discriminate between
harmful and benign spells.

The chance of dispelling is based on the level of the spell. Permanent spells
(such as mobile sanctuary) are much harder to remove.  Not all spells may
be dispelled, notable examples are poison and plague.

<<20>>
```

</details>

### Step 219: `Harnessimp: help EARTHQUAKE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
EARTHQUAKE
Syntax: cast 'earthquake'

This spell inflicts damage on every enemy character in the room.
Beware that other characters who are not yet fighting may attack
you as a result!

<<20>>
```

</details>

### Step 220: `Harnessimp: help ENCHANT WEAPON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
'ENCHANT WEAPON'
Syntax: cast 'enchant weapon' <weapon>

This spell magically enchants a weapon, increasing its to-hit and to-dam
bonuses by one or two points.  Multiple enchants may be cast, but as the
weapon grows more and more powerful, it is more likely to be drained or
destroyed by the magic.  Also, every successful enchant increases the level
of the weapon by one...and there is no turning back.

<<20>>
```

</details>

### Step 221: `Harnessimp: help ENCHANT ARMOR`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The enchant armor spell imbues armor with powerful protective magics. It is
not nearly as reliable as enchant weapon, being far more prone to destructive
effects.  Each succesful enchant increases the plus of the armor by 1 or 2
points, and raises its level by one.

<<20>>
```

</details>

### Step 222: `Harnessimp: help ENERGY DRAIN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
'ENERGY DRAIN'
Syntax: cast 'energy drain' <victim>

This spell saps the experience points, mana, and movement points of its
target.

<<20>>
```

</details>

### Step 223: `Harnessimp: help FAERIE FIRE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
'FAERIE FIRE'
Syntax: cast 'faerie fire' <victim>

This spell increases (makes worse) the armor class of its victim.  For each
level of the caster, the victim's armor class is increased by two points.

<<20>>
```

</details>

### Step 224: `Harnessimp: help FAERIE FOG`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
'FAERIE FOG'
Syntax: cast 'faerie fog'

This spell reveals all manner of invisible, hidden, and sneaking creatures in
the same room as you.

<<20>>
```

</details>

### Step 225: `Harnessimp: help FLAMESTRIKE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
FLAMESTRIKE
Syntax: cast 'flamestrike' <victim>

This spell inflicts damage on the victim.

<<20>>
```

</details>

### Step 226: `Harnessimp: help FLY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
FLY
Syntax: cast 'fly' <character>

This spell enables the target character to fly.

<<20>>
```

</details>

### Step 227: `Harnessimp: help IDENTIFY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
IDENTIFY
Syntax: cast identify <object>

This spell reveals information about the object.

<<20>>
```

</details>

### Step 228: `Harnessimp: help INFRAVISION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
INFRAVISION
Syntax: cast infravision <character>

This spell enables the target character to see warm-blooded creatures even
while in the dark, and exits of a room as well.

<<20>>
```

</details>

### Step 229: `Harnessimp: help MASS INVIS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
INVIS 'MASS INVIS' INVISIBLITY
Syntax: cast 'invisibility' <character>
Syntax: cast 'invisibility' <object>
Syntax: cast 'mass invis'

The INVIS spell makes the target character invisible.  Invisible characters
will become visible when they attack. It may also be cast on an object
to render the object invisible.

The MASS INVIS spell makes all characters in the caster's group invisible,
including the caster.

<<20>>
```

</details>

### Step 230: `Harnessimp: help INVISIBLITY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
INVIS 'MASS INVIS' INVISIBLITY
Syntax: cast 'invisibility' <character>
Syntax: cast 'invisibility' <object>
Syntax: cast 'mass invis'

The INVIS spell makes the target character invisible.  Invisible characters
will become visible when they attack. It may also be cast on an object
to render the object invisible.

The MASS INVIS spell makes all characters in the caster's group invisible,
including the caster.

<<20>>
```

</details>

### Step 231: `Harnessimp: help KNOW ALIGNMENT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
'KNOW ALIGNMENT'
Syntax: cast 'know alignment' <character>

This spell reveals the alignment of the target character.

<<20>>
```

</details>

### Step 232: `Harnessimp: help LOCATE OBJECT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
'LOCATE OBJECT'
Syntax: cast 'locate object' <name>

This spell reveals the location of all objects with the given name.

<<20>>
```

</details>

### Step 233: `Harnessimp: help PASS DOOR`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
'PASS DOOR'
Syntax: cast 'pass door'

This spell enables the caster to pass through closed doors.

<<20>>
```

</details>

### Step 234: `Harnessimp: help POISON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
POISON
Syntax: cast poison <victim>
Syntax: cast poison <object>

This spell reduces the strength of the victim by two, as well as reducing the
victim's regeneration rate. It may also be used to poison food, drink, or
a weapon in a fashion similar to envenom ('help envenom'), but with
drastically reduced effectiveness.

<<20>>
```

</details>

### Step 235: `Harnessimp: help SANCTUARY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
SANCTUARY
Syntax: cast sanctuary  <character>

The SANCTUARY spell reduces the damage taken by the character from any attack
by one half.

<<20>>
```

</details>

### Step 236: `Harnessimp: help REFRESH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
REFRESH
Syntax: cast refresh <character>

This spell refreshes the movement points of a character who is out of movement
points.

<<20>>
```

</details>

### Step 237: `Harnessimp: help REMOVE CURSE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
'REMOVE CURSE'
Syntax: cast 'remove curse' <character>
Syntax: cast 'remove curse' <object>

This spell removes a curse from a character, and might possibly uncurse
a cursed object.  It may also be targeted on an object in the caster's
inventory, in which case it's chance of success is significantly higher.

<<20>>
```

</details>

### Step 238: `Harnessimp: help SHIELD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
SHIELD 'STONE SKIN'
Syntax: cast shield
Syntax: cast 'stone skin'

These spells protect the caster by decreasing (improving) the caster's armor
class.  SHIELD provides 20 points of armor.  STONE SKIN provides 40 points of
armor.

============================================================

Shield block is a rather fancy name for the art of parrying with a shield.
Characters with no shield block skill will not be able to defend themselves
well with a shield.  All classes may learn shield block, but only warriors and
clerics are good at it.  Beware, flails ignore shield blocking attempts, and
whips have an easier time getting around them.  Axes may split shields in two.

<<20>>
```

</details>

### Step 239: `Harnessimp: help STONE SKIN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
SHIELD 'STONE SKIN'
Syntax: cast shield
Syntax: cast 'stone skin'

These spells protect the caster by decreasing (improving) the caster's armor
class.  SHIELD provides 20 points of armor.  STONE SKIN provides 40 points of
armor.

<<20>>
```

</details>

### Step 240: `Harnessimp: help SUMMON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
SUMMON
Syntax: cast summon <character>

This spell summons a character from anywhere else in the world into your room.
Characters who are fighting may not be summoned.

<<20>>
```

</details>

### Step 241: `Harnessimp: help VENTRILOQUATE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
VENTRILOQUATE
Syntax: cast ventriloquate <speaker> <message>

This spell throws your voice, making it appear that some other object or
character in the room is saying your message.  Victims who make their saving
throw will know that someone is using ventriloquism, but not who.  Victims who
fail their saving throw will think that the object or character really did say
your message.

<<20>>
```

</details>

### Step 242: `Harnessimp: help WEAKEN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
WEAKEN
Syntax: cast weaken <victim>

This spell reduces the strength of the victim by two points.

<<20>>
```

</details>

### Step 243: `Harnessimp: help WORD OF RECALL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
'WORD OF RECALL'
Syntax: cast 'word of recall'

This spell duplicates the built-in RECALL ability.  It is provided solely for
Merc-based muds which wish to eliminate the built-in ability while still
providing the spell.

<<20>>
```

</details>

### Step 244: `Harnessimp: help ACID BREATH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BREATH' 'FIRE BREATH' 'FROST BREATH' 'GAS BREATH' 'LIGHTNING BREATH'
Syntax: cast 'acid breath'      <victim>
Syntax: cast 'fire breath'      <victim>
Syntax: cast 'frost breath'     <victim>
Syntax: cast 'gas breath'
Syntax: cast 'lightning breath' <victim>

These spells are for the use of dragons.  Acid, fire, frost, and lightning
damage one victim, whereas gas damages every PC in the room.  Fire and
frost can break objects, and acid can damage armor.

High level mages may learn and cast these spells as well.

<<20>>
```

</details>

### Step 245: `Harnessimp: help FIRE BREATH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BREATH' 'FIRE BREATH' 'FROST BREATH' 'GAS BREATH' 'LIGHTNING BREATH'
Syntax: cast 'acid breath'      <victim>
Syntax: cast 'fire breath'      <victim>
Syntax: cast 'frost breath'     <victim>
Syntax: cast 'gas breath'
Syntax: cast 'lightning breath' <victim>

These spells are for the use of dragons.  Acid, fire, frost, and lightning
damage one victim, whereas gas damages every PC in the room.  Fire and
frost can break objects, and acid can damage armor.

High level mages may learn and cast these spells as well.

<<20>>
```

</details>

### Step 246: `Harnessimp: help FROST BREATH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BREATH' 'FIRE BREATH' 'FROST BREATH' 'GAS BREATH' 'LIGHTNING BREATH'
Syntax: cast 'acid breath'      <victim>
Syntax: cast 'fire breath'      <victim>
Syntax: cast 'frost breath'     <victim>
Syntax: cast 'gas breath'
Syntax: cast 'lightning breath' <victim>

These spells are for the use of dragons.  Acid, fire, frost, and lightning
damage one victim, whereas gas damages every PC in the room.  Fire and
frost can break objects, and acid can damage armor.

High level mages may learn and cast these spells as well.

<<20>>
```

</details>

### Step 247: `Harnessimp: help GAS BREATH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BREATH' 'FIRE BREATH' 'FROST BREATH' 'GAS BREATH' 'LIGHTNING BREATH'
Syntax: cast 'acid breath'      <victim>
Syntax: cast 'fire breath'      <victim>
Syntax: cast 'frost breath'     <victim>
Syntax: cast 'gas breath'
Syntax: cast 'lightning breath' <victim>

These spells are for the use of dragons.  Acid, fire, frost, and lightning
damage one victim, whereas gas damages every PC in the room.  Fire and
frost can break objects, and acid can damage armor.

High level mages may learn and cast these spells as well.

<<20>>
```

</details>

### Step 248: `Harnessimp: help LIGHTNING BREATH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BREATH' 'FIRE BREATH' 'FROST BREATH' 'GAS BREATH' 'LIGHTNING BREATH'
Syntax: cast 'acid breath'      <victim>
Syntax: cast 'fire breath'      <victim>
Syntax: cast 'frost breath'     <victim>
Syntax: cast 'gas breath'
Syntax: cast 'lightning breath' <victim>

These spells are for the use of dragons.  Acid, fire, frost, and lightning
damage one victim, whereas gas damages every PC in the room.  Fire and
frost can break objects, and acid can damage armor.

High level mages may learn and cast these spells as well.

<<20>>
```

</details>

### Step 249: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 285, port 285.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 250: `Harnessimp: help NEWBIE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Ah! Another mortal, seeking adventure.  You should go through mudschool first,
to gain experience to face the trials outside.  Be sure to practice a weapon
in the guild room, or your stay with us shall be very short indeed.  Type
'equipment' to see what your are wielding, 'spells' to see your spells,
'skills' to see your skills, and 'commands' for a list of commands. Help is
available on most commands and abilities.

Please type 'help rules' to see the Rules of ROM.

<<20>>
```

</details>

### Step 251: `Harnessimp: help INFO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (33 lines).

<details><summary>output</summary>

```text
Ah! Another mortal, seeking adventure.  You should go through mudschool first,
to gain experience to face the trials outside.  Be sure to practice a weapon
in the guild room, or your stay with us shall be very short indeed.  Type
'equipment' to see what your are wielding, 'spells' to see your spells,
'skills' to see your skills, and 'commands' for a list of commands. Help is
available on most commands and abilities.

Please type 'help rules' to see the Rules of ROM.

============================================================

The ROM skill system allows you to fully customize your new character, making
him or her skilled in the skills you choose.  But beware, the skills you pick
at character creation are the only skills you will ever learn.  Skills are
paid for with creation points, and the more creation points you have, the
harder it is to gain a level.  Furthermore, higher-cost skills are harder to
practice.

Skill groups are like package deals for characters -- sets of skills or spells
that are closely related, and hence can be learned as a unit.  There is a
default skill group for each class, which can be selected for a balanced
selection of skills at a somewhat reduced cost.

The experience breakdown is as follows:
points   exp/level     points   exp/level
40        1000         90        6000
50        1500         100       8000
60	  2000         110      12000
70        3000         120      16000
80        4000         130      24000
The table continues in a similar manner for higher point totals.

<<20>>
```

</details>

### Step 252: `Harnessimp: help LAG`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Twas dial-up, and the failing mudders did toil and struggle in the fray
All checksummed were the compressed files
And the man pages, outdate
Beware the Internet my son,
The noise that hangs, the lag that kills
Beware the Usenet news, and shun the frivolous mud with frills
So took his his mudding client in hand
Longtime the virtual foe he sought
So rested he by the T1s three and paused a while in swap
And as in disk-drive swap he stayed,
The Internet, with lags of fame
Came packetwise through the T1 line
And error-checked as it came
One two one two and through and through, the mudding client went kill -9
He left it dead and with it's core he went a tracing back
And hath thou slain the Internet?
Come to my arms my disk-based bot!
Oh lag-free day, callooh callay, he chortled in his joy
Twas dial-up, and the failing mudders did toil and struggle in the fray
All checksummed were the compressed files
And the man pages, outdate.

<<20>>
```

</details>

### Step 253: `Harnessimp: help WIZLIST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (52 lines).

<details><summary>output</summary>

```text

        ________            *********************           ________
      /+_+_+_+_+_\          ** The Gods of ROM **         /+_+_+_+_+_\
      \__________/          *********************         \__________/
        |::XXXX|                                            |::XXXX|
        |X::XXX|              Implementors [60]             |X::XXX|
        |XX::XX|              *****************             |XX::XX|
        |XXX::X|     				            |XXX::X|
        |XXXX::|                                            |XXXX::|
        |::XXXX|                                            |::XXXX|
        |X::XXX|                Creators [59]               |X::XXX|
        |XX::XX|                *************               |XX::XX|
        |XXXX::|         			            |XXXX::|
        |::XXXX|                                            |::XXXX|
/<<>>\/<<>>\/<<>>\/<<>>\                            /<<>>\/<<>>\/<<>>\/<<>>\
\<<>>/\<<>>/\<<>>/\<<>>/      Supremacies [58]      \<<>>/\<<>>/\<<>>/\<<>>/
       |.  /  . |             ****************             |.  /  . |
       | .//\.  |            		                   | .//\.  |
       |.  /  . |            		                   |.  /  . |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               Deities [57]               |.  /  . |
       | .//\.  |               ************               | .//\.  |
       |.  /  . |           		      	           |.  /  . |
       | .//\.  |                                          | .//\.  |
       | .//\.  |                Gods [56]                 | .//\.  |
       |.  /  . |                *********                 |.  /  . |
       | .//\.  |              	                           | .//\.  |
       | .//\.  |                                          | .//\.  |
       |.  /\ . |              Immortals [55]              |.  /  . |
       | .//\.  |              **************              | .//\.  |
       |.  /  . |              		                   |.  /  . |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               DemiGods [54]              |.  /  . |
       | .//\.  |               *************              | .//\.  |
       |.  /\ . |                  	  	           |.  /  . |
       |.  /  . |                                          |.  /  . |
       | .//\.  |               Angels [53]                | .//\.  |
       |.  /  . |               ***********                |.  /  . |
       |.  /  . |             	   	                   |.  /  . |
       | .//\.  |             		                   | .//\.  |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               Avatars [52]               |.  /  . |
       | .//\.  |               ************               | .//\.  |
       |.  /  . |                 	                   |.  /  . |
       |.  /  . |                  	                   |.  /  . |
        \ //\. /                                            \ //\. /
         \ /. /                                              \ /. /
          \ //                                                \ //
           \/                                                  \/
-By Liralen

<<20>>
```

</details>

### Step 254: `Harnessimp: help ROM`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (79 lines).

<details><summary>output</summary>

```text
ROM started in early February 1993, using Merc 1.0 code. In July of 1993,
ROM II was started, eventually replacing the original ROM.  ROM was up for
a little over a year, after which the code (version 2.3) was released,
and various other ROM muds were started, including Rivers of Mud under
a new management (Zump's ROM), at rom.org 9000.

Alander's current project is Athen, the sequel to the ROM code. It can
be found on Rehobaom's Legacy, at hypercube.org 9000.

The following people contributed to the ROM flavor of the merc base code:

Socials --
    Kelsey and Liralen

New, Improved Valhalla --
    Liralen

Puff's new special proc and improved poofin/poofout code --
    Seth

Maps and map shop --
    Ezra, Regnan (Olympus)

Nirvana zone --
    Forstall (mobiles rewritten by Alander)

Mob Factory --
    Pinkfloyd (originally written for ROM, mobiles rewritten by Alander)

Geographically correct Midgaard (tm) --
    Alander

Ideas and playtesting --
    Thousands of dedicated mudders around the world

The New Thalos area was donated by Onivel of Jedi, who was also the originator
of the ASCII flags used in the zone files

Beta testing --
    Ken Blosser, Doug Araya, and Sherene Neil all helped with bugs reports
    and suggestions, saving a lot of headaches

Bug reports --
    Thanks to Shad Muegge, Jerome Despret, Phoenix, Will Hongach,
    Erwin S. Andreasen, Adam Debus and especially Gary Turkington
    (author of the ROM FAQ) for help spotting bugs

ROM 2.4 was developed during my time with Moosehead mud, and the release
shares many of the features I wrote while I was there.  Additional code
was written by Seth Scott (the new poofin/poofout), and many contributions
and ideas from the Merc list were used.  Portions of Rusty's work on
Moosehead also remain.

The new features of 2.4 were largely produced in bull sessions with
Gabrielle Taylor and Brian Moore, without whom this release wouldn't
have happened.  In particular, the new privacy code, furniture, and
wiznet are the results of Gabrielle's ideas.

Changes to the standard diku mob and object format, as well as the changes
to Merc 2.1 source code, were done by Alander over many a late night of
hair-pulling. Hope you enjoy it.

(my apologies if anyone was forgotten in this list)

============================================================

The basic skills:

Every character starts with two skill groups, one for their class and a default
set that all characters receive.  The default skills are:

recall  	essential escape skill (see help recall)
scrolls		reading of scrolls and other magical volumes
staves		use of magical staves
wands		use of magical wands

for class defaults, check the classes themselves.

<<20>>
```

</details>

### Step 255: `Harnessimp: help IMMORTAL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
'Immortal' (often, simply, 'immort') refers to players who have reached
the highest attainable levels in the game.  Here, anyone of level 52
or higher is an 'immortal.'  Immortals are capable of exceeding the
usual game rules, in more drastic and pervasive ways as levels increase;
examples range from teleportation and invisibility to mortal sight to
creation of objects, removal of a player's privileges (channels,
ability to move, or even ability to log in), and ability to promote
players to immortality.

Since immortals can wreak havoc with game balance, they are (ideally)
a carefully-chosen and policed group.  An absolute rule of immortal
behavior is that no immortal can aid or assist any player without
explicit permission from the higher ranks; in other words, please
don't ask an immortal to help you kill a mob, gather EQ, etc, or
you'll likely be either politely or rudely refused, or referred to
this file.

The duties of immortals, and even the very reasons for their existence,
are topics of continual and heated debate in various MUD forums, and are
fraught with misconceptions, poor examples, and outrageous hypocrisies. :)

<<20>>
```

</details>

### Step 256: `Harnessimp: help IMMORT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
'Immortal' (often, simply, 'immort') refers to players who have reached
the highest attainable levels in the game.  Here, anyone of level 52
or higher is an 'immortal.'  Immortals are capable of exceeding the
usual game rules, in more drastic and pervasive ways as levels increase;
examples range from teleportation and invisibility to mortal sight to
creation of objects, removal of a player's privileges (channels,
ability to move, or even ability to log in), and ability to promote
players to immortality.

Since immortals can wreak havoc with game balance, they are (ideally)
a carefully-chosen and policed group.  An absolute rule of immortal
behavior is that no immortal can aid or assist any player without
explicit permission from the higher ranks; in other words, please
don't ask an immortal to help you kill a mob, gather EQ, etc, or
you'll likely be either politely or rudely refused, or referred to
this file.

The duties of immortals, and even the very reasons for their existence,
are topics of continual and heated debate in various MUD forums, and are
fraught with misconceptions, poor examples, and outrageous hypocrisies. :)

<<20>>
```

</details>

### Step 257: `Harnessimp: help GOD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (65 lines).

<details><summary>output</summary>

```text
'Immortal' (often, simply, 'immort') refers to players who have reached
the highest attainable levels in the game.  Here, anyone of level 52
or higher is an 'immortal.'  Immortals are capable of exceeding the
usual game rules, in more drastic and pervasive ways as levels increase;
examples range from teleportation and invisibility to mortal sight to
creation of objects, removal of a player's privileges (channels,
ability to move, or even ability to log in), and ability to promote
players to immortality.

Since immortals can wreak havoc with game balance, they are (ideally)
a carefully-chosen and policed group.  An absolute rule of immortal
behavior is that no immortal can aid or assist any player without
explicit permission from the higher ranks; in other words, please
don't ask an immortal to help you kill a mob, gather EQ, etc, or
you'll likely be either politely or rudely refused, or referred to
this file.

The duties of immortals, and even the very reasons for their existence,
are topics of continual and heated debate in various MUD forums, and are
fraught with misconceptions, poor examples, and outrageous hypocrisies. :)

============================================================

COMMANDMENTS LAWS 'GOD RULES' GODS

                         **********************
                         ** The Rules of ROM **
                         **********************

1)  Do not kill mortals, do not kill mortals, do not kill mortals.
    This includes transferring/summoning them to aggressive mobs.

2)  Do not cheat for ANY mortal in ANY way, especially your own.
    Unless of course you LIKE deletion. Yes this includes tanking,
    healing/restoring, casting protection spells <armor, sanct>,
    and softening up or altering mobs.

3)  Do not transfer or summon mobs to mortals or mortals to mobs.
    They have legs, if they want to kill a mob, they can easilly
    go there themselves.

4)  DO NOT kill the shopkeepers for any reason at ALL.

5)  DO NOT use reboot.  <--- Note, simple English.

6)  Do not give out free equipment.  You don't need to win brownie
    points with the mortals.  Quest are fine but handing out items
    isn't.

7)  A note on quests: Quests are a good thing, more or less, BUT
    do not give out overly extravagant prizes.  Exercise some
    common sense here folks.  Do not load items more than 4 levels
    below their normal level (i.e. no level 5 ogre gauntlets).

8)  Do not undermine the authority of a higher level god.  If you
    see that someone has been frozen or nochannelled do not restore
    their priveleges.  They are being punished for a reason.

9)  Do not try to overrule each other.

10) Trusted mortals:  Do not use your god powers to help your mortal
    character.  If you do, your trust will be taken away.


<<20>>
```

</details>

### Step 258: `Harnessimp: help WIZARD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
'Immortal' (often, simply, 'immort') refers to players who have reached
the highest attainable levels in the game.  Here, anyone of level 52
or higher is an 'immortal.'  Immortals are capable of exceeding the
usual game rules, in more drastic and pervasive ways as levels increase;
examples range from teleportation and invisibility to mortal sight to
creation of objects, removal of a player's privileges (channels,
ability to move, or even ability to log in), and ability to promote
players to immortality.

Since immortals can wreak havoc with game balance, they are (ideally)
a carefully-chosen and policed group.  An absolute rule of immortal
behavior is that no immortal can aid or assist any player without
explicit permission from the higher ranks; in other words, please
don't ask an immortal to help you kill a mob, gather EQ, etc, or
you'll likely be either politely or rudely refused, or referred to
this file.

The duties of immortals, and even the very reasons for their existence,
are topics of continual and heated debate in various MUD forums, and are
fraught with misconceptions, poor examples, and outrageous hypocrisies. :)

<<20>>
```

</details>

### Step 259: `Harnessimp: help WIZ`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (126 lines).

<details><summary>output</summary>

```text
WIZLOCK NEWLOCK
Syntax: wizlock
	newlock

Wizlock and newlock both block login attempts to ROM. Wizlock locks
out all non-gods (i.e. level less than 51), except for link-dead players who
are returning.  Newlock only locks out new character generation, typically
used for preventing a spammer from returning.  Wizlocking should be avoided,
and newlocking should be accompanied by mail or a note to the imps.

A god must be at least Supreme level to wizlock the game.

============================================================

HOLYLIGHT INVIS WIZINVIS
Syntax: holylight
	wiznvis <level>

Holylight is a toggle that allows you to see (almost) every character and
mobile in the game.  With holy light, you can see what's in the game more
easily.  Without holy light, you can see what mortal players see.

Wizinvis takes a level argument, and will mke you invisible to all players of
a lower level than your invisibility level.  It defaults to the maximum
(your level) if no argument is given.  Wizi 60 characters are totally
invisible.

============================================================

WIZNET
Syntax: wiznet
	wiznet show
	wiznet status
	wiznet <field>

Wiznet is sort of an immortal news service, to show important events to
the wiznetted immoral.  Wiznet by itself turns wiznet on and off,
wiznet show lists all settable flags (they are not detailed here),
wiznet status shows your current wiznet settings, and wiznet <field> toggles
a field on and off.  The events should be self-explanatory, if they are not,
fiddle with them a while.  More events are available at higher levels.

============================================================

WIZHELP
Syntax: wizhelp

Wizhelp provides a list of all the immortal commands.

============================================================


        ________            *********************           ________
      /+_+_+_+_+_\          ** The Gods of ROM **         /+_+_+_+_+_\
      \__________/          *********************         \__________/
        |::XXXX|                                            |::XXXX|
        |X::XXX|              Implementors [60]             |X::XXX|
        |XX::XX|              *****************             |XX::XX|
        |XXX::X|     				            |XXX::X|
        |XXXX::|                                            |XXXX::|
        |::XXXX|                                            |::XXXX|
        |X::XXX|                Creators [59]               |X::XXX|
        |XX::XX|                *************               |XX::XX|
        |XXXX::|         			            |XXXX::|
        |::XXXX|                                            |::XXXX|
/<<>>\/<<>>\/<<>>\/<<>>\                            /<<>>\/<<>>\/<<>>\/<<>>\
\<<>>/\<<>>/\<<>>/\<<>>/      Supremacies [58]      \<<>>/\<<>>/\<<>>/\<<>>/
       |.  /  . |             ****************             |.  /  . |
       | .//\.  |            		                   | .//\.  |
       |.  /  . |            		                   |.  /  . |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               Deities [57]               |.  /  . |
       | .//\.  |               ************               | .//\.  |
       |.  /  . |           		      	           |.  /  . |
       | .//\.  |                                          | .//\.  |
       | .//\.  |                Gods [56]                 | .//\.  |
       |.  /  . |                *********                 |.  /  . |
       | .//\.  |              	                           | .//\.  |
       | .//\.  |                                          | .//\.  |
       |.  /\ . |              Immortals [55]              |.  /  . |
       | .//\.  |              **************              | .//\.  |
       |.  /  . |              		                   |.  /  . |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               DemiGods [54]              |.  /  . |
       | .//\.  |               *************              | .//\.  |
       |.  /\ . |                  	  	           |.  /  . |
       |.  /  . |                                          |.  /  . |
       | .//\.  |               Angels [53]                | .//\.  |
       |.  /  . |               ***********                |.  /  . |
       |.  /  . |             	   	                   |.  /  . |
       | .//\.  |             		                   | .//\.  |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               Avatars [52]               |.  /  . |
       | .//\.  |               ************               | .//\.  |
       |.  /  . |                 	                   |.  /  . |
       |.  /  . |                  	                   |.  /  . |
        \ //\. /                                            \ //\. /
         \ /. /                                              \ /. /
          \ //                                                \ //
           \/                                                  \/
-By Liralen

============================================================

'Immortal' (often, simply, 'immort') refers to players who have reached
the highest attainable levels in the game.  Here, anyone of level 52
or higher is an 'immortal.'  Immortals are capable of exceeding the
usual game rules, in more drastic and pervasive ways as levels increase;
examples range from teleportation and invisibility to mortal sight to
creation of objects, removal of a player's privileges (channels,
ability to move, or even ability to log in), and ability to promote
players to immortality.

Since immortals can wreak havoc with game balance, they are (ideally)
a carefully-chosen and policed group.  An absolute rule of immortal
behavior is that no immortal can aid or assist any player without
explicit permission from the higher ranks; in other words, please
don't ask an immortal to help you kill a mob, gather EQ, etc, or
you'll likely be either politely or rudely refused, or referred to
this file.

The duties of immortals, and even the very reasons for their existence,
are topics of continual and heated debate in various MUD forums, and are
fraught with misconceptions, poor examples, and outrageous hypocrisies. :)

<<20>>
```

</details>

### Step 260: `Harnessimp: help SOCIALS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (40 lines).

<details><summary>output</summary>

```text
This is a complete list of socials for this MUD:
Compiled originally by: Sara
accuse       adjust      air          apologize     applaud     babble
bark         bcatch      beckon       beer          bearhug     beg
bird         bkiss       bleed        blink         blush       boast
boggle       bonk        bounce       bow           brb         burp
cackle       caress      charge       cheer         chuckle     clap
claw         collapse    comfort      comb          cough       cover
cower        cringe      criticize    cry           cuddle      curse
curtsey      dance       daydream     drool         duck        embrace
explode      eyebrow     faint        fart          flare       flash
flex         flinch      flip         flirt         flutter     fondle
french       frown       fume         gasp          giggle      glare
goose        grimace     grin         groan         grope       grovel
growl        grumble     hand         head          hiccup      highfive
hop          howl        hug          hush          ignore      innocent
insane       judge       kiss         knee          laugh       lick
love         lust        massage      meditate      moan        moon
mosh         mutter      nibble       nod           nudge       nuzzle
pant         passout     pat          peck          pie         pinch
pissed       plead       point        poke          ponder      pout
pray         propose     puke         punch         purr        ramble
raspberry    rofl        roll         rub           ruffle      run
scratch      scream      serenade     shake         shiver      shrug
sigh         sing        slap         slobber       smile       smirk
snap         snarl       sneeze       snicker       sniff       snore
snort        snowball    snuggle      sob           spam        spank
spit         squeal      squeeze      squirm        stare       stretch
strip        stroke      strut        sulk          swoon       tackle
tease        thank       threaten     tickle        tip         tongue
twiddle      type        undress      view          wave        whine
whistle      wiggle      wince        wink          wonder      worry
worship      yawn        yeehaw       yodel         rose	laces
tank	     starve	 aargh	      homework	    puff	differ
yae	     lightbulb   voodoo       ogg	    confused	beam
bite	     discodance  scuff        whap	    lag		chortle
zerbert      twitch


<<20>>
```

</details>

### Step 261: `Harnessimp: help MERC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
This mud is based on Merc 2.1, created by Furey, Hatchet, and Kahn.
Merc 2.1 is available as Merc_21.tar.gz from ftp.tcp.com and
ftp.math.okstate.edu.
E-mail to 'majordomo@webnexus.com' to join the merc mailing list.

Thanks to ...
  ... Diku Mud for starting it all.
  ... The Free Software Foundation and DJ Delorie for kick-ass tools.
  ... Copper Mud and Alfa Mud for releasing their code and worlds.
  ... Aod of Generic for ... well, everything.  You're a hoopy frood, Aod.
  ... Alander for many ideas and contributions.
  ... John Brothers of Silly for permission to use Silly code and worlds.
  ... Zrin for administering the mailing list.
  ... Abaddon for proofreading our comm.c.
  ... Hind, Quin, Vic, Diavolo, Oleg, Trienne, and others for porting help.
  ... Diavolo, Grodyn, Morgenes, and others for code and bug fixes.
  ... Raff, Doctor, VampLestat, Nirrad, Tyrst, PinkF, Chris, Glop for worlds.
  ... the players and imps of Mud Dome, Final Mud, Mud Lite, Vego Mud, Rivers
      of Mud, Ruhr Mud, and Mystic Realms for bug reports, ideas, new code,
      and hours of enjoyment.

Also see "help ROM" for information about the Rivers of Mud code base.

<<20>>
```

</details>

### Step 262: `Harnessimp: help MAP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Thanks to Ezra for drawing the originals of several maps on ROM.

<<20>>
```

</details>

### Step 263: `Harnessimp: help MAPS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Thanks to Ezra for drawing the originals of several maps on ROM.

<<20>>
```

</details>

### Step 264: `Harnessimp: help GREETING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text

THIS IS A MUD BASED ON.....

                                ROM Version 2.4 beta

               Original DikuMUD by Hans Staerfeldt, Katja Nyboe,
               Tom Madsen, Michael Seifert, and Sebastian Hammer
               Based on MERC 2.1 code by Hatchet, Furey, and Kahn
               ROM 2.4 copyright (c) 1993-1998 Russ Taylor

By what name do you wish to be known?
<<20>>
```

</details>

### Step 265: `Harnessimp: help MOTD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

<<20>>
```

</details>

### Step 266: `Harnessimp: help IMOTD`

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

### Step 267: `Harnessimp: help JOBS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (30 lines).

<details><summary>output</summary>

```text
JOBS
This is a partial list of what a god of any given level should be doing. It is
not complete yet.

Angels:(52-54)
Angels and higher level gods may not assist mortals directly in any way.
An Angel's main job is to help with quests (via switch), or possibly run
small quest of their own -- but the rewards should be minimal.

Deities:(55-56)
Deities have two main roles: reimbursement and quest running.  Be skeptical
on reimburses, don't just hand out every piece of gear.  I suggest limiting
reimbursements to 10 items at a time, and make sure that you do not load things
at too high a level (new format items have hard-coded levels, so are not a
problem).  vnum and stat are useful for this.  You can draft Angels to help you
run a quest, and please note that quests should NOT have huge rewards -- the
main point should be to have fun.  Deities have no business trying to enforce
rules -- the most you should do to a player is a NOCHANNEL or similar light
punishment.

Gods:(57-59)
Gods can run quests just like Deities, and it's nice to do reimbursements too.
However, the main role of a God is keeping the peace.  Gods can enforce (but
not create rules), using the various NOTELL-class commands, as well as deny,
purge, freeze, and ban (but be careful with these commands!)  Gods are expected
to help make the mud run more smoothly, power trips are strictly verbotten.

Not fufilling the roles of your office can result in demotion or deletion.

<<20>>
```

</details>

### Step 268: `Harnessimp: help PKILL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Player killing and player stealing are allowed to all clan members
(including loners), provided the victim is is within 8 levels of the
character and is also in a clan.  This will flag you as a "killer" or
"thief", allowing any character to attack, and also provoking action
from the city guard.

<<20>>
```

</details>

### Step 269: `Harnessimp: help PKILLING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Player killing and player stealing are allowed to all clan members
(including loners), provided the victim is is within 8 levels of the
character and is also in a clan.  This will flag you as a "killer" or
"thief", allowing any character to attack, and also provoking action
from the city guard.

<<20>>
```

</details>

### Step 270: `Harnessimp: help PKILLER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Player killing and player stealing are allowed to all clan members
(including loners), provided the victim is is within 8 levels of the
character and is also in a clan.  This will flag you as a "killer" or
"thief", allowing any character to attack, and also provoking action
from the city guard.

<<20>>
```

</details>

### Step 271: `Harnessimp: help PLAYER KILLING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Player killing and player stealing are allowed to all clan members
(including loners), provided the victim is is within 8 levels of the
character and is also in a clan.  This will flag you as a "killer" or
"thief", allowing any character to attack, and also provoking action
from the city guard.

<<20>>
```

</details>

### Step 272: `Harnessimp: help PSTEAL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Player killing and player stealing are allowed to all clan members
(including loners), provided the victim is is within 8 levels of the
character and is also in a clan.  This will flag you as a "killer" or
"thief", allowing any character to attack, and also provoking action
from the city guard.

<<20>>
```

</details>

### Step 273: `Harnessimp: help PSTEALING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Player killing and player stealing are allowed to all clan members
(including loners), provided the victim is is within 8 levels of the
character and is also in a clan.  This will flag you as a "killer" or
"thief", allowing any character to attack, and also provoking action
from the city guard.

<<20>>
```

</details>

### Step 274: `Harnessimp: help PLAYER STEALING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Player killing and player stealing are allowed to all clan members
(including loners), provided the victim is is within 8 levels of the
character and is also in a clan.  This will flag you as a "killer" or
"thief", allowing any character to attack, and also provoking action
from the city guard.

<<20>>
```

</details>

### Step 275: `Harnessimp: help COMMANDMENTS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (42 lines).

<details><summary>output</summary>

```text
COMMANDMENTS LAWS 'GOD RULES' GODS

                         **********************
                         ** The Rules of ROM **
                         **********************

1)  Do not kill mortals, do not kill mortals, do not kill mortals.
    This includes transferring/summoning them to aggressive mobs.

2)  Do not cheat for ANY mortal in ANY way, especially your own.
    Unless of course you LIKE deletion. Yes this includes tanking,
    healing/restoring, casting protection spells <armor, sanct>,
    and softening up or altering mobs.

3)  Do not transfer or summon mobs to mortals or mortals to mobs.
    They have legs, if they want to kill a mob, they can easilly
    go there themselves.

4)  DO NOT kill the shopkeepers for any reason at ALL.

5)  DO NOT use reboot.  <--- Note, simple English.

6)  Do not give out free equipment.  You don't need to win brownie
    points with the mortals.  Quest are fine but handing out items
    isn't.

7)  A note on quests: Quests are a good thing, more or less, BUT
    do not give out overly extravagant prizes.  Exercise some
    common sense here folks.  Do not load items more than 4 levels
    below their normal level (i.e. no level 5 ogre gauntlets).

8)  Do not undermine the authority of a higher level god.  If you
    see that someone has been frozen or nochannelled do not restore
    their priveleges.  They are being punished for a reason.

9)  Do not try to overrule each other.

10) Trusted mortals:  Do not use your god powers to help your mortal
    character.  If you do, your trust will be taken away.


<<20>>
```

</details>

### Step 276: `Harnessimp: help LAWS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (42 lines).

<details><summary>output</summary>

```text
COMMANDMENTS LAWS 'GOD RULES' GODS

                         **********************
                         ** The Rules of ROM **
                         **********************

1)  Do not kill mortals, do not kill mortals, do not kill mortals.
    This includes transferring/summoning them to aggressive mobs.

2)  Do not cheat for ANY mortal in ANY way, especially your own.
    Unless of course you LIKE deletion. Yes this includes tanking,
    healing/restoring, casting protection spells <armor, sanct>,
    and softening up or altering mobs.

3)  Do not transfer or summon mobs to mortals or mortals to mobs.
    They have legs, if they want to kill a mob, they can easilly
    go there themselves.

4)  DO NOT kill the shopkeepers for any reason at ALL.

5)  DO NOT use reboot.  <--- Note, simple English.

6)  Do not give out free equipment.  You don't need to win brownie
    points with the mortals.  Quest are fine but handing out items
    isn't.

7)  A note on quests: Quests are a good thing, more or less, BUT
    do not give out overly extravagant prizes.  Exercise some
    common sense here folks.  Do not load items more than 4 levels
    below their normal level (i.e. no level 5 ogre gauntlets).

8)  Do not undermine the authority of a higher level god.  If you
    see that someone has been frozen or nochannelled do not restore
    their priveleges.  They are being punished for a reason.

9)  Do not try to overrule each other.

10) Trusted mortals:  Do not use your god powers to help your mortal
    character.  If you do, your trust will be taken away.


<<20>>
```

</details>

### Step 277: `Harnessimp: help GOD RULES`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (42 lines).

<details><summary>output</summary>

```text
COMMANDMENTS LAWS 'GOD RULES' GODS

                         **********************
                         ** The Rules of ROM **
                         **********************

1)  Do not kill mortals, do not kill mortals, do not kill mortals.
    This includes transferring/summoning them to aggressive mobs.

2)  Do not cheat for ANY mortal in ANY way, especially your own.
    Unless of course you LIKE deletion. Yes this includes tanking,
    healing/restoring, casting protection spells <armor, sanct>,
    and softening up or altering mobs.

3)  Do not transfer or summon mobs to mortals or mortals to mobs.
    They have legs, if they want to kill a mob, they can easilly
    go there themselves.

4)  DO NOT kill the shopkeepers for any reason at ALL.

5)  DO NOT use reboot.  <--- Note, simple English.

6)  Do not give out free equipment.  You don't need to win brownie
    points with the mortals.  Quest are fine but handing out items
    isn't.

7)  A note on quests: Quests are a good thing, more or less, BUT
    do not give out overly extravagant prizes.  Exercise some
    common sense here folks.  Do not load items more than 4 levels
    below their normal level (i.e. no level 5 ogre gauntlets).

8)  Do not undermine the authority of a higher level god.  If you
    see that someone has been frozen or nochannelled do not restore
    their priveleges.  They are being punished for a reason.

9)  Do not try to overrule each other.

10) Trusted mortals:  Do not use your god powers to help your mortal
    character.  If you do, your trust will be taken away.


<<20>>
```

</details>

### Step 278: `Harnessimp: help GODS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (42 lines).

<details><summary>output</summary>

```text
COMMANDMENTS LAWS 'GOD RULES' GODS

                         **********************
                         ** The Rules of ROM **
                         **********************

1)  Do not kill mortals, do not kill mortals, do not kill mortals.
    This includes transferring/summoning them to aggressive mobs.

2)  Do not cheat for ANY mortal in ANY way, especially your own.
    Unless of course you LIKE deletion. Yes this includes tanking,
    healing/restoring, casting protection spells <armor, sanct>,
    and softening up or altering mobs.

3)  Do not transfer or summon mobs to mortals or mortals to mobs.
    They have legs, if they want to kill a mob, they can easilly
    go there themselves.

4)  DO NOT kill the shopkeepers for any reason at ALL.

5)  DO NOT use reboot.  <--- Note, simple English.

6)  Do not give out free equipment.  You don't need to win brownie
    points with the mortals.  Quest are fine but handing out items
    isn't.

7)  A note on quests: Quests are a good thing, more or less, BUT
    do not give out overly extravagant prizes.  Exercise some
    common sense here folks.  Do not load items more than 4 levels
    below their normal level (i.e. no level 5 ogre gauntlets).

8)  Do not undermine the authority of a higher level god.  If you
    see that someone has been frozen or nochannelled do not restore
    their priveleges.  They are being punished for a reason.

9)  Do not try to overrule each other.

10) Trusted mortals:  Do not use your god powers to help your mortal
    character.  If you do, your trust will be taken away.


<<20>>
```

</details>

### Step 279: `Harnessimp: help RULES`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
These are the rules of ROM.  For other matters, use common sense.

* Limited player stealing or player killing.

* Your presence here is a privilege not a right. Obey any orders from gods, and
  you will be fine.  Deletion does not require a reason, appeals are to be sent
  to the implementors.

* Sitting around idle with a client is hazardous to your health. If we catch
  you doing it, you will lose half your playing time.

* No multiple logins, multiple playing, or helping your own characters with
  other characters you own -- by any arrangment.

* No kill stealing.  This means you cannot attack a mob someone else is
  fighting, unless they ask you to. Also avoid attacking fleeing mobs.

* Cheating will not be tolerated.  This includes accepting favors from gods
  and exploiting bugs. If you find a bug, report it, then do not use it.

* Changes to these rules are at the discretion of the immortals, and may be
done without warning, notice, or even evidence of sanity. Walk softly,
and carry a black stick.

<<20>>
```

</details>

### Step 280: `Harnessimp: help SUICIDE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
SUICIDE DELETE
Use the delete command to erase unwanted characters, so the name will be
available for use.  This command must be typed twice to delete a character,
and you cannot be forced to delete.  Typing delete with an argument will
return your character to 'safe' status if you change your mind after the
first delete.

<<20>>
```

</details>

### Step 281: `Harnessimp: help DELETE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
SUICIDE DELETE
Use the delete command to erase unwanted characters, so the name will be
available for use.  This command must be typed twice to delete a character,
and you cannot be forced to delete.  Typing delete with an argument will
return your character to 'safe' status if you change your mind after the
first delete.

<<20>>
```

</details>

### Step 282: `Harnessimp: help HEALER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
HEALER
The healer decided to grab a quick buck, and now charges for his heals.  Some
services are still free to players of level 10 or below, however.  To see
a full listing of the healer's services, type 'heal' at his residence. To
receive healing, bring plenty of money, and type 'heal <spell>'.

<<20>>
```

</details>

### Step 283: `Harnessimp: help GAIN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The gain command is used to learn new skills, once the proper trainer has
been found. (Check New Thalos) The following options can be used with gain:

gain list:    list all groups and skills that can be learned
gain points:  lower your creation points by 1 (costs two sessions)
gain <name>:  add a skill or skill group, at the listed cost
gain convert: turns 10 practices into one training session

Gain uses training sessions, not practices. (see 'help train')
Gained skills and groups do NOT increase your experience per level or total
number of creation points.

<<20>>
```

</details>

### Step 284: `Harnessimp: help CLONE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
CLONE
Syntax:
  clone obj <object>
  clone mob <mobile>
  clone <name>

The clone command duplicates an object or mobile.  The level of item or mobile
that may be cloned depends on your level.  The target object or mob must be in
the same room as you, or in your posession.  Strung and set information is
preserved by clone, as well as any spell effects and container contents or
mobile inventory, except for items which are too high for you to clone.
Strung extended descriptions on objects are not kept, however.

<<20>>
```

</details>

### Step 285: `Harnessimp: help SKILLS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
SKILLS SPELLS
The skills and spells commands are used to display your character's list
of available skills (or spells, as the case may be).  They are listed in
order of level, with mana cost (for spells) or percentage (for skills)
listed where applicable.

<<20>>
```

</details>

### Step 286: `Harnessimp: help SPELLS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
SKILLS SPELLS
The skills and spells commands are used to display your character's list
of available skills (or spells, as the case may be).  They are listed in
order of level, with mana cost (for spells) or percentage (for skills)
listed where applicable.

<<20>>
```

</details>

### Step 287: `Harnessimp: help OUTFIT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
OUTFIT
The outfit command, usable by levels 5 and below, equips your character with
a new set of sub issue gear (banner, weapon, helmet, shield, and vest),
courtesy of the Mayor's warehouses.  Only empty equipment slots are affected.

<<20>>
```

</details>

### Step 288: `Harnessimp: help AUTO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
AUTO AUTOLIST AUTOLOOT AUTOGOLD AUTOSAC AUTOEXIT AUTOASSIST AUTOSPLIT
ROM uses varies automatic actions, to ease the boredom of always splitting
gold and sacrificing corpses.  The commands are as follows:

autolist  : list all automatic actions
autoloot  : take all equipment from dead mobiles
autogold  : take all gold from dead mobiles
autosac	  : sacrifice dead monsters (if autoloot is on, only empty corpes)
autoexit  : display room exits upon entering a room
autosplit : split up spoils from combat among your group members
autoassit : makes you help group members in combat

Typing a command sets the action , typing it again removes it.

<<20>>
```

</details>

### Step 289: `Harnessimp: help AUTOLIST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
AUTO AUTOLIST AUTOLOOT AUTOGOLD AUTOSAC AUTOEXIT AUTOASSIST AUTOSPLIT
ROM uses varies automatic actions, to ease the boredom of always splitting
gold and sacrificing corpses.  The commands are as follows:

autolist  : list all automatic actions
autoloot  : take all equipment from dead mobiles
autogold  : take all gold from dead mobiles
autosac	  : sacrifice dead monsters (if autoloot is on, only empty corpes)
autoexit  : display room exits upon entering a room
autosplit : split up spoils from combat among your group members
autoassit : makes you help group members in combat

Typing a command sets the action , typing it again removes it.

<<20>>
```

</details>

### Step 290: `Harnessimp: help AUTOLOOT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
AUTO AUTOLIST AUTOLOOT AUTOGOLD AUTOSAC AUTOEXIT AUTOASSIST AUTOSPLIT
ROM uses varies automatic actions, to ease the boredom of always splitting
gold and sacrificing corpses.  The commands are as follows:

autolist  : list all automatic actions
autoloot  : take all equipment from dead mobiles
autogold  : take all gold from dead mobiles
autosac	  : sacrifice dead monsters (if autoloot is on, only empty corpes)
autoexit  : display room exits upon entering a room
autosplit : split up spoils from combat among your group members
autoassit : makes you help group members in combat

Typing a command sets the action , typing it again removes it.

<<20>>
```

</details>

### Step 291: `Harnessimp: help AUTOGOLD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
AUTO AUTOLIST AUTOLOOT AUTOGOLD AUTOSAC AUTOEXIT AUTOASSIST AUTOSPLIT
ROM uses varies automatic actions, to ease the boredom of always splitting
gold and sacrificing corpses.  The commands are as follows:

autolist  : list all automatic actions
autoloot  : take all equipment from dead mobiles
autogold  : take all gold from dead mobiles
autosac	  : sacrifice dead monsters (if autoloot is on, only empty corpes)
autoexit  : display room exits upon entering a room
autosplit : split up spoils from combat among your group members
autoassit : makes you help group members in combat

Typing a command sets the action , typing it again removes it.

<<20>>
```

</details>

### Step 292: `Harnessimp: help AUTOSAC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
AUTO AUTOLIST AUTOLOOT AUTOGOLD AUTOSAC AUTOEXIT AUTOASSIST AUTOSPLIT
ROM uses varies automatic actions, to ease the boredom of always splitting
gold and sacrificing corpses.  The commands are as follows:

autolist  : list all automatic actions
autoloot  : take all equipment from dead mobiles
autogold  : take all gold from dead mobiles
autosac	  : sacrifice dead monsters (if autoloot is on, only empty corpes)
autoexit  : display room exits upon entering a room
autosplit : split up spoils from combat among your group members
autoassit : makes you help group members in combat

Typing a command sets the action , typing it again removes it.

<<20>>
```

</details>

### Step 293: `Harnessimp: help AUTOEXIT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
AUTO AUTOLIST AUTOLOOT AUTOGOLD AUTOSAC AUTOEXIT AUTOASSIST AUTOSPLIT
ROM uses varies automatic actions, to ease the boredom of always splitting
gold and sacrificing corpses.  The commands are as follows:

autolist  : list all automatic actions
autoloot  : take all equipment from dead mobiles
autogold  : take all gold from dead mobiles
autosac	  : sacrifice dead monsters (if autoloot is on, only empty corpes)
autoexit  : display room exits upon entering a room
autosplit : split up spoils from combat among your group members
autoassit : makes you help group members in combat

Typing a command sets the action , typing it again removes it.

<<20>>
```

</details>

### Step 294: `Harnessimp: help AUTOASSIST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
AUTO AUTOLIST AUTOLOOT AUTOGOLD AUTOSAC AUTOEXIT AUTOASSIST AUTOSPLIT
ROM uses varies automatic actions, to ease the boredom of always splitting
gold and sacrificing corpses.  The commands are as follows:

autolist  : list all automatic actions
autoloot  : take all equipment from dead mobiles
autogold  : take all gold from dead mobiles
autosac	  : sacrifice dead monsters (if autoloot is on, only empty corpes)
autoexit  : display room exits upon entering a room
autosplit : split up spoils from combat among your group members
autoassit : makes you help group members in combat

Typing a command sets the action , typing it again removes it.

<<20>>
```

</details>

### Step 295: `Harnessimp: help AUTOSPLIT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
AUTO AUTOLIST AUTOLOOT AUTOGOLD AUTOSAC AUTOEXIT AUTOASSIST AUTOSPLIT
ROM uses varies automatic actions, to ease the boredom of always splitting
gold and sacrificing corpses.  The commands are as follows:

autolist  : list all automatic actions
autoloot  : take all equipment from dead mobiles
autogold  : take all gold from dead mobiles
autosac	  : sacrifice dead monsters (if autoloot is on, only empty corpes)
autoexit  : display room exits upon entering a room
autosplit : split up spoils from combat among your group members
autoassit : makes you help group members in combat

Typing a command sets the action , typing it again removes it.

<<20>>
```

</details>

### Step 296: `Harnessimp: help CLAN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
A Clan is a collection of players, united to  follow and further
a common cause.   Each clan has rules and  regulations, to find out
more about clans and their 'beliefs' type "help <clan name>".  Only
Clan  members can kill or steal from other players.  To join a Clan
you  must be level 5 or above and level 25 or below.   Speak to the
Clan Leader about joining.  If you go Loner before level 25 you may
join a Clan later.
   Joining  a  Clan is a dangerous step.   Many adventurers live to
kill and torture others and chances are that your paths will cross.
Remember, attacking or killing fellow clan members *IS* illegal except to
mutiny your Clan leader.
   Existing  Clans may buy  special rooms and  mobiles by acquiring
diamonds as payment.   To see room prices, type "help prices".  New
Clans  may be formed by  petitioning the immortals.   Please  remember that
their word is final on all matters not covered by this help.

<<20>>
```

</details>

### Step 297: `Harnessimp: help PRICES`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
New Clan Hall Rooms cost 50 diamonds.
Boosting the mana or healing gains for a room costs 250 diamonds.
Both in the same room costs double.
Making the Healer or Store prices lower costs 1,000 diamonds.

<<20>>
```

</details>

### Step 298: `Harnessimp: help PRICE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
New Clan Hall Rooms cost 50 diamonds.
Boosting the mana or healing gains for a room costs 250 diamonds.
Both in the same room costs double.
Making the Healer or Store prices lower costs 1,000 diamonds.

<<20>>
```

</details>

### Step 299: `Harnessimp: help COUNT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The count command displays the number of people (that you can see) logged
into the mud.  It also displays the highest number observed that day, if
it is higher.

<<20>>
```

</details>

### Step 300: `Harnessimp: help GATE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The gate spell is a powerful transportation magic that opens up a portal
between your character and another person or creature somewhere else in the
world.  This portal will transport you and any pet you might have, but not
other members of your group.  Monsters recieve a save against gate, and
monster or players more than 3 levels higher than you can not be gated to at
all.  God rooms, private rooms, and no recall rooms cannot be gated to, and
no recall rooms cannot be gated out of.  Finally, any god or hero is also
immune to gate, as well as in player who has no summon set.  Clan members
may not be gated to except by their fellow Clan members.

<<20>>
```

</details>

### Step 301: `Harnessimp: help AFFECTS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This command is used to show all the spells affecting your character. At
low levels, only the spell name will be displayed, at higher levels the
effects and duration of the spell will also be shown.  Spell effects
are no longer shown on score (this can be changed by using 'show' command).

<<20>>
```

</details>

### Step 302: `Harnessimp: help AFFECT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This command is used to show all the spells affecting your character. At
low levels, only the spell name will be displayed, at higher levels the
effects and duration of the spell will also be shown.  Spell effects
are no longer shown on score (this can be changed by using 'show' command).

<<20>>
```

</details>

### Step 303: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 338, port 338.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 304: `Harnessimp: help RACE HELP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
ROM has the following races for player characters:
  Human  the standard race
  Dwarf  good warriors and priests, cost 8 creation points
  Elf    good thieves and mages, cost 5 creation points
  Giant  huge, tough warriors, cost 6 creation points

Different races have different starting statistics, and also different
stat maximums for magic items and training.

Creation points increase the amount of experience it takes to gain a level.
For more information, see the help files for each race (i.e. 'help dwarf')

<<20>>
```

</details>

### Step 305: `Harnessimp: help RACE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
ROM has the following races for player characters:
  Human  the standard race
  Dwarf  good warriors and priests, cost 8 creation points
  Elf    good thieves and mages, cost 5 creation points
  Giant  huge, tough warriors, cost 6 creation points

Different races have different starting statistics, and also different
stat maximums for magic items and training.

Creation points increase the amount of experience it takes to gain a level.
For more information, see the help files for each race (i.e. 'help dwarf')

<<20>>
```

</details>

### Step 306: `Harnessimp: help RACES`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
ROM has the following races for player characters:
  Human  the standard race
  Dwarf  good warriors and priests, cost 8 creation points
  Elf    good thieves and mages, cost 5 creation points
  Giant  huge, tough warriors, cost 6 creation points

Different races have different starting statistics, and also different
stat maximums for magic items and training.

Creation points increase the amount of experience it takes to gain a level.
For more information, see the help files for each race (i.e. 'help dwarf')

<<20>>
```

</details>

### Step 307: `Harnessimp: help DWARF`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Dwarves are short, stocky demi-humans, known for foul temper and great
stamina.  Dwarves have high strength and constitution, but poor dexterity.
They are not as smart as humans, but are usually wiser due to their long
lifespans.  Dwarves make excellent fighters and priests, but are very poor
mages or thieves.

Dwarves are very resistant to poison and disease, but cannot swim, and so
are very vulnerable to drowning.  They recieve the berserk skill for free
(if warriors), and can see in the dark with infravision.

<<20>>
```

</details>

### Step 308: `Harnessimp: help DWARVES`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Dwarves are short, stocky demi-humans, known for foul temper and great
stamina.  Dwarves have high strength and constitution, but poor dexterity.
They are not as smart as humans, but are usually wiser due to their long
lifespans.  Dwarves make excellent fighters and priests, but are very poor
mages or thieves.

Dwarves are very resistant to poison and disease, but cannot swim, and so
are very vulnerable to drowning.  They recieve the berserk skill for free
(if warriors), and can see in the dark with infravision.

<<20>>
```

</details>

### Step 309: `Harnessimp: help ELF`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Elves are slightly taller than humans, but have a much lighter build.  They
lack the strength and stamina of the other races, but are for more agile,
both in body and mind.  Elves are superb mages and thieves, but have at
best fair talent as warriors or priests.

Elves resist charm spells most effectively, due to their magical nature.
However, they are burned by the touch of iron, and so are barred from the
use of iron or steel in their adventuring careers.  Elves are notoriously
hard to spot, and so elven warriors and thieves recieve the sneak and hiding
automatically. They may see in the dark with infravision.

<<20>>
```

</details>

### Step 310: `Harnessimp: help ELVES`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Elves are slightly taller than humans, but have a much lighter build.  They
lack the strength and stamina of the other races, but are for more agile,
both in body and mind.  Elves are superb mages and thieves, but have at
best fair talent as warriors or priests.

Elves resist charm spells most effectively, due to their magical nature.
However, they are burned by the touch of iron, and so are barred from the
use of iron or steel in their adventuring careers.  Elves are notoriously
hard to spot, and so elven warriors and thieves recieve the sneak and hiding
automatically. They may see in the dark with infravision.

<<20>>
```

</details>

### Step 311: `Harnessimp: help HUMAN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Humans are the most common race in the world, and make up the majority of
adventurers. Although they have no special talents like the other races,
they are more versitile, being skilled in all four classes. Humans may
also train their primary stat higher than any other race, and are able to
gain more benefit from magical devices.

<<20>>
```

</details>

### Step 312: `Harnessimp: help HUMANS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Humans are the most common race in the world, and make up the majority of
adventurers. Although they have no special talents like the other races,
they are more versitile, being skilled in all four classes. Humans may
also train their primary stat higher than any other race, and are able to
gain more benefit from magical devices.

<<20>>
```

</details>

### Step 313: `Harnessimp: help MAN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Humans are the most common race in the world, and make up the majority of
adventurers. Although they have no special talents like the other races,
they are more versitile, being skilled in all four classes. Humans may
also train their primary stat higher than any other race, and are able to
gain more benefit from magical devices.

<<20>>
```

</details>

### Step 314: `Harnessimp: help GIANT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Giants are the largest of the races, ranging from 9-12 feet in height.  They
are stronger than any other race, and almost as durable as the dwarves.
They aren't too bright, however, and their huge size makes them more clumsy
than the other races.  Giants make the best warriors of any race, but are
ill-suited for any other profession.

Giants resist heat and cold with nary a mark, due to their huge mass.  However,
their slow minds make them extremely vulnerable to mental attacks.  Giants,
due to their size and stamina, receive the fast healing and bash skills for
free. (Only giant warriors recive bash).

============================================================

'GIANT STRENGTH'
Syntax: cast 'giant strength' <character>

This spell increases the strength of the target character.

<<20>>
```

</details>

### Step 315: `Harnessimp: help GIANTS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Giants are the largest of the races, ranging from 9-12 feet in height.  They
are stronger than any other race, and almost as durable as the dwarves.
They aren't too bright, however, and their huge size makes them more clumsy
than the other races.  Giants make the best warriors of any race, but are
ill-suited for any other profession.

Giants resist heat and cold with nary a mark, due to their huge mass.  However,
their slow minds make them extremely vulnerable to mental attacks.  Giants,
due to their size and stamina, receive the fast healing and bash skills for
free. (Only giant warriors recive bash).

<<20>>
```

</details>

### Step 316: `Harnessimp: help WANDS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Magical items require training to use properly.  If your character lacks the
necessary skill to use an item, he will fail, possibly destroying it.  The
item skills are as follows:

scrolls		The reading of magical scrolls and books (see 'help recite')
staves		The use of staves and similar devices (see 'help brandish')
wands		The use of wands and similar items (see 'help zap')

<<20>>
```

</details>

### Step 317: `Harnessimp: help STAVES`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Magical items require training to use properly.  If your character lacks the
necessary skill to use an item, he will fail, possibly destroying it.  The
item skills are as follows:

scrolls		The reading of magical scrolls and books (see 'help recite')
staves		The use of staves and similar devices (see 'help brandish')
wands		The use of wands and similar items (see 'help zap')

<<20>>
```

</details>

### Step 318: `Harnessimp: help SCROLLS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Magical items require training to use properly.  If your character lacks the
necessary skill to use an item, he will fail, possibly destroying it.  The
item skills are as follows:

scrolls		The reading of magical scrolls and books (see 'help recite')
staves		The use of staves and similar devices (see 'help brandish')
wands		The use of wands and similar items (see 'help zap')

<<20>>
```

</details>

### Step 319: `Harnessimp: help GROUP HEADER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The following skills and groups are available to your chacter:
(this list may be seen again by typing list)

<<20>>
```

</details>

### Step 320: `Harnessimp: help GROUP HELP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The following commands are available:
list         display all groups and skills not yet bought
learned      show all groups and skills bought
premise      brief explanation of creation points and skill groups
add <name>   buy a skill or group
drop <name>  discard a skill or group
info <name>  list the skills or spells contained within a group
help <name>  help on skills and groups, or other help topics
done	     exit the character generation process

<<20>>
```

</details>

### Step 321: `Harnessimp: help MENU CHOICE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text
Choice (add,drop,list,help)?
<<20>>
```

</details>

### Step 322: `Harnessimp: help GROUPS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
The ROM skill system allows you to fully customize your new character, making
him or her skilled in the skills you choose.  But beware, the skills you pick
at character creation are the only skills you will ever learn.  Skills are
paid for with creation points, and the more creation points you have, the
harder it is to gain a level.  Furthermore, higher-cost skills are harder to
practice.

Skill groups are like package deals for characters -- sets of skills or spells
that are closely related, and hence can be learned as a unit.  There is a
default skill group for each class, which can be selected for a balanced
selection of skills at a somewhat reduced cost.

The experience breakdown is as follows:
points   exp/level     points   exp/level
40        1000         90        6000
50        1500         100       8000
60	  2000         110      12000
70        3000         120      16000
80        4000         130      24000
The table continues in a similar manner for higher point totals.

<<20>>
```

</details>

### Step 323: `Harnessimp: help PREMISE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
The ROM skill system allows you to fully customize your new character, making
him or her skilled in the skills you choose.  But beware, the skills you pick
at character creation are the only skills you will ever learn.  Skills are
paid for with creation points, and the more creation points you have, the
harder it is to gain a level.  Furthermore, higher-cost skills are harder to
practice.

Skill groups are like package deals for characters -- sets of skills or spells
that are closely related, and hence can be learned as a unit.  There is a
default skill group for each class, which can be selected for a balanced
selection of skills at a somewhat reduced cost.

The experience breakdown is as follows:
points   exp/level     points   exp/level
40        1000         90        6000
50        1500         100       8000
60	  2000         110      12000
70        3000         120      16000
80        4000         130      24000
The table continues in a similar manner for higher point totals.

<<20>>
```

</details>

### Step 324: `Harnessimp: help BASICS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The basic skills:

Every character starts with two skill groups, one for their class and a default
set that all characters receive.  The default skills are:

recall  	essential escape skill (see help recall)
scrolls		reading of scrolls and other magical volumes
staves		use of magical staves
wands		use of magical wands

for class defaults, check the classes themselves.

<<20>>
```

</details>

### Step 325: `Harnessimp: help ROM BASICS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The basic skills:

Every character starts with two skill groups, one for their class and a default
set that all characters receive.  The default skills are:

recall  	essential escape skill (see help recall)
scrolls		reading of scrolls and other magical volumes
staves		use of magical staves
wands		use of magical wands

for class defaults, check the classes themselves.

<<20>>
```

</details>

### Step 326: `Harnessimp: help MAGE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Mages specialize in the casting of spells, offensive ones in particular.
Mages have the highest-powered magic of any class, and are the only classes
able to use the draconian and enchanting spell groups.  They are also very
skilled at the use of magical items, though their combat skills are the
weakest of any class.

All mages begin with skill in the dagger. Any other weapon skills must be
purchased, at a very high rate.  The default skill selection for mages is
as follows:

skills:
lore		the lore of magical items

spell groups:
beguiling	spells that control the mind
combat		offensive magics, such as fireball and chill touch
detection	informational magics, such as detect magic and identify
enhancement	spells that maximize physical potential, such as haste
illusion	magics for concealing and deceiving
maladictions	a selection of curses fit for any witch
protective	defensive magics, ranging from armor to stone skin
transporation	spells for getting from here to there
weather		spells for conjuring and mastering the elements

<<20>>
```

</details>

### Step 327: `Harnessimp: help MAGIC-USER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Mages specialize in the casting of spells, offensive ones in particular.
Mages have the highest-powered magic of any class, and are the only classes
able to use the draconian and enchanting spell groups.  They are also very
skilled at the use of magical items, though their combat skills are the
weakest of any class.

All mages begin with skill in the dagger. Any other weapon skills must be
purchased, at a very high rate.  The default skill selection for mages is
as follows:

skills:
lore		the lore of magical items

spell groups:
beguiling	spells that control the mind
combat		offensive magics, such as fireball and chill touch
detection	informational magics, such as detect magic and identify
enhancement	spells that maximize physical potential, such as haste
illusion	magics for concealing and deceiving
maladictions	a selection of curses fit for any witch
protective	defensive magics, ranging from armor to stone skin
transporation	spells for getting from here to there
weather		spells for conjuring and mastering the elements

<<20>>
```

</details>

### Step 328: `Harnessimp: help MAGE BASICS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Mages specialize in the casting of spells, offensive ones in particular.
Mages have the highest-powered magic of any class, and are the only classes
able to use the draconian and enchanting spell groups.  They are also very
skilled at the use of magical items, though their combat skills are the
weakest of any class.

All mages begin with skill in the dagger. Any other weapon skills must be
purchased, at a very high rate.  The default skill selection for mages is
as follows:

skills:
lore		the lore of magical items

spell groups:
beguiling	spells that control the mind
combat		offensive magics, such as fireball and chill touch
detection	informational magics, such as detect magic and identify
enhancement	spells that maximize physical potential, such as haste
illusion	magics for concealing and deceiving
maladictions	a selection of curses fit for any witch
protective	defensive magics, ranging from armor to stone skin
transporation	spells for getting from here to there
weather		spells for conjuring and mastering the elements

<<20>>
```

</details>

### Step 329: `Harnessimp: help MAGE DEFAULT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Mages specialize in the casting of spells, offensive ones in particular.
Mages have the highest-powered magic of any class, and are the only classes
able to use the draconian and enchanting spell groups.  They are also very
skilled at the use of magical items, though their combat skills are the
weakest of any class.

All mages begin with skill in the dagger. Any other weapon skills must be
purchased, at a very high rate.  The default skill selection for mages is
as follows:

skills:
lore		the lore of magical items

spell groups:
beguiling	spells that control the mind
combat		offensive magics, such as fireball and chill touch
detection	informational magics, such as detect magic and identify
enhancement	spells that maximize physical potential, such as haste
illusion	magics for concealing and deceiving
maladictions	a selection of curses fit for any witch
protective	defensive magics, ranging from armor to stone skin
transporation	spells for getting from here to there
weather		spells for conjuring and mastering the elements

<<20>>
```

</details>

### Step 330: `Harnessimp: help CLERIC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Clerics are the most defensively orientated of all the classes.  Most of their
spells focus on healing or defending the faithful, with their few combat spells
being far less powerful than those of mages. However, clerics are the best
class by far at healing magics, and they posess an impressive area of
protective magics, as well as fair combat prowess.

All clerics begin with skill in the mace.  Other weapon or shield skills must
be purchased, many at a very dear cost.  The default skill selection for
clerics is as follows:

skills:
flail		the proper use of flails

spell groups:
attack		a selection of offensive magics
creation	the making of physical objects, such as food and water
curative	spells that cure the sick and feeble of their ailments
benedictions	powerful magics that grant the blessings of the gods
detection	informational magics, such as detect magic and identify
healing		spells for treating wounds, from scratches to death blows
maladictions	an assortment of curses
protective	defensive magics, including the powerful sanctuary spell
transportation	spells for getting from here to there
weather         spells for conjuring and mastering the elements

<<20>>
```

</details>

### Step 331: `Harnessimp: help CLERIC BASICS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Clerics are the most defensively orientated of all the classes.  Most of their
spells focus on healing or defending the faithful, with their few combat spells
being far less powerful than those of mages. However, clerics are the best
class by far at healing magics, and they posess an impressive area of
protective magics, as well as fair combat prowess.

All clerics begin with skill in the mace.  Other weapon or shield skills must
be purchased, many at a very dear cost.  The default skill selection for
clerics is as follows:

skills:
flail		the proper use of flails

spell groups:
attack		a selection of offensive magics
creation	the making of physical objects, such as food and water
curative	spells that cure the sick and feeble of their ailments
benedictions	powerful magics that grant the blessings of the gods
detection	informational magics, such as detect magic and identify
healing		spells for treating wounds, from scratches to death blows
maladictions	an assortment of curses
protective	defensive magics, including the powerful sanctuary spell
transportation	spells for getting from here to there
weather         spells for conjuring and mastering the elements

<<20>>
```

</details>

### Step 332: `Harnessimp: help CLERIC DEFAULT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Clerics are the most defensively orientated of all the classes.  Most of their
spells focus on healing or defending the faithful, with their few combat spells
being far less powerful than those of mages. However, clerics are the best
class by far at healing magics, and they posess an impressive area of
protective magics, as well as fair combat prowess.

All clerics begin with skill in the mace.  Other weapon or shield skills must
be purchased, many at a very dear cost.  The default skill selection for
clerics is as follows:

skills:
flail		the proper use of flails

spell groups:
attack		a selection of offensive magics
creation	the making of physical objects, such as food and water
curative	spells that cure the sick and feeble of their ailments
benedictions	powerful magics that grant the blessings of the gods
detection	informational magics, such as detect magic and identify
healing		spells for treating wounds, from scratches to death blows
maladictions	an assortment of curses
protective	defensive magics, including the powerful sanctuary spell
transportation	spells for getting from here to there
weather         spells for conjuring and mastering the elements

<<20>>
```

</details>

### Step 333: `Harnessimp: help THIEF`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Thieves are a marginal class. They do few things better than any other class,
but have the widest range of skills available.  Thieves are specialists at
thievery and covert actions, being capable of entering areas undetected where
more powerful adventurers would fear to tread.  They are better fighters than
clerics, but lack the wide weapon selection of warriors.

All thieves begin with the dagger combat skill, and are learned in steal as
well.  Any other weapon skills must be purchased, unless the default selection
is chosen.  This default skill package includes:

skills:
mace		the use of maces and other blunt weapons
sword		swordplay and fencing
backstab	the art of hitting your opponent by surprise
disarm		used to deprive your opponent of his weapon
dodge		the best way to take a punch is not to be there
second attack	with training, the skilled thief can hit twice as fast
trip		a good way to introduce an opponent to the floor
hide		the art of remaining undetected in a room
peek		used to look into a person's belongings
pick lock	a useful skill for breaking and entering
sneak		with this skill, a thief can walk into a room undetected

<<20>>
```

</details>

### Step 334: `Harnessimp: help THIEF BASICS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Thieves are a marginal class. They do few things better than any other class,
but have the widest range of skills available.  Thieves are specialists at
thievery and covert actions, being capable of entering areas undetected where
more powerful adventurers would fear to tread.  They are better fighters than
clerics, but lack the wide weapon selection of warriors.

All thieves begin with the dagger combat skill, and are learned in steal as
well.  Any other weapon skills must be purchased, unless the default selection
is chosen.  This default skill package includes:

skills:
mace		the use of maces and other blunt weapons
sword		swordplay and fencing
backstab	the art of hitting your opponent by surprise
disarm		used to deprive your opponent of his weapon
dodge		the best way to take a punch is not to be there
second attack	with training, the skilled thief can hit twice as fast
trip		a good way to introduce an opponent to the floor
hide		the art of remaining undetected in a room
peek		used to look into a person's belongings
pick lock	a useful skill for breaking and entering
sneak		with this skill, a thief can walk into a room undetected

<<20>>
```

</details>

### Step 335: `Harnessimp: help THIEF DEFAULT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Thieves are a marginal class. They do few things better than any other class,
but have the widest range of skills available.  Thieves are specialists at
thievery and covert actions, being capable of entering areas undetected where
more powerful adventurers would fear to tread.  They are better fighters than
clerics, but lack the wide weapon selection of warriors.

All thieves begin with the dagger combat skill, and are learned in steal as
well.  Any other weapon skills must be purchased, unless the default selection
is chosen.  This default skill package includes:

skills:
mace		the use of maces and other blunt weapons
sword		swordplay and fencing
backstab	the art of hitting your opponent by surprise
disarm		used to deprive your opponent of his weapon
dodge		the best way to take a punch is not to be there
second attack	with training, the skilled thief can hit twice as fast
trip		a good way to introduce an opponent to the floor
hide		the art of remaining undetected in a room
peek		used to look into a person's belongings
pick lock	a useful skill for breaking and entering
sneak		with this skill, a thief can walk into a room undetected

<<20>>
```

</details>

### Step 336: `Harnessimp: help WARRIOR`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Warriors live for combat and the thrill of battle. They are the best fighters
of all the classes, but lack the subtle skills of thieves and the magical
talents of mages and priests.  Warriors are best for those who don't mind
taking the direct approach, even when another method might be called for.

Warriors begin with skill in the sword, and gain a second attack in combat.
Other weapon skills may be purchased cheaply, or gained in the default skill
package, which includes the following:

skills:
weaponsmaster	this group provides knowledge of all weapon types
shield block	the art of parrying with a shield
bash		a forceful rush with the body, designed to flatten your foes
enhanced damage	this skill multiplies your damage in battle
parry		the art of parrying with weapons
rescue		allows you to take the blows aimed for a companion
third attack	allows the skilled warrior to land three blows in one round

<<20>>
```

</details>

### Step 337: `Harnessimp: help WARRIOR BASICS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Warriors live for combat and the thrill of battle. They are the best fighters
of all the classes, but lack the subtle skills of thieves and the magical
talents of mages and priests.  Warriors are best for those who don't mind
taking the direct approach, even when another method might be called for.

Warriors begin with skill in the sword, and gain a second attack in combat.
Other weapon skills may be purchased cheaply, or gained in the default skill
package, which includes the following:

skills:
weaponsmaster	this group provides knowledge of all weapon types
shield block	the art of parrying with a shield
bash		a forceful rush with the body, designed to flatten your foes
enhanced damage	this skill multiplies your damage in battle
parry		the art of parrying with weapons
rescue		allows you to take the blows aimed for a companion
third attack	allows the skilled warrior to land three blows in one round

<<20>>
```

</details>

### Step 338: `Harnessimp: help WARRIOR DEFAULT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Warriors live for combat and the thrill of battle. They are the best fighters
of all the classes, but lack the subtle skills of thieves and the magical
talents of mages and priests.  Warriors are best for those who don't mind
taking the direct approach, even when another method might be called for.

Warriors begin with skill in the sword, and gain a second attack in combat.
Other weapon skills may be purchased cheaply, or gained in the default skill
package, which includes the following:

skills:
weaponsmaster	this group provides knowledge of all weapon types
shield block	the art of parrying with a shield
bash		a forceful rush with the body, designed to flatten your foes
enhanced damage	this skill multiplies your damage in battle
parry		the art of parrying with weapons
rescue		allows you to take the blows aimed for a companion
third attack	allows the skilled warrior to land three blows in one round

<<20>>
```

</details>

### Step 339: `Harnessimp: help EXOTIC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Each weapon skill applies to a specific group of armaments, and determines how
well a character fights with a particular weapon.  The weaponsmaster group
provides talent in all weapons (save exotics), from chair legs to halberds.
If the character has the parry skill as well, he can parry incoming attacks.
The chance of parrying is best if the character in question is skilled at
both his weapon and his opponent's.

The weapon skills consist of the following:

weaponsmaster	skill group of all weapons listed below (save exotic weaponry)
axe		the use of axes, ranging from hand to great (but not halberds)
dagger		the use of knives and daggers, and other stabbing weapons
flail		skill in ball-and-chain type weapons
mace		this skill includes clubs and hammers as well as maces
polearm		the use of pole weapons (except spears), including halberds
spear		this skill covers both spears and staves, but not polearms
sword		the warrior's standby, from rapier to claymore
whip		the use of whips, chains, and bullwhips
exotic		the use of strange magical weapons

The exotic skill cannot be purchased, and is dependent solely upon level.

<<20>>
```

</details>

### Step 340: `Harnessimp: help WEAPONS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Each weapon skill applies to a specific group of armaments, and determines how
well a character fights with a particular weapon.  The weaponsmaster group
provides talent in all weapons (save exotics), from chair legs to halberds.
If the character has the parry skill as well, he can parry incoming attacks.
The chance of parrying is best if the character in question is skilled at
both his weapon and his opponent's.

The weapon skills consist of the following:

weaponsmaster	skill group of all weapons listed below (save exotic weaponry)
axe		the use of axes, ranging from hand to great (but not halberds)
dagger		the use of knives and daggers, and other stabbing weapons
flail		skill in ball-and-chain type weapons
mace		this skill includes clubs and hammers as well as maces
polearm		the use of pole weapons (except spears), including halberds
spear		this skill covers both spears and staves, but not polearms
sword		the warrior's standby, from rapier to claymore
whip		the use of whips, chains, and bullwhips
exotic		the use of strange magical weapons

The exotic skill cannot be purchased, and is dependent solely upon level.

<<20>>
```

</details>

### Step 341: `Harnessimp: help WEAPON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Each weapon skill applies to a specific group of armaments, and determines how
well a character fights with a particular weapon.  The weaponsmaster group
provides talent in all weapons (save exotics), from chair legs to halberds.
If the character has the parry skill as well, he can parry incoming attacks.
The chance of parrying is best if the character in question is skilled at
both his weapon and his opponent's.

The weapon skills consist of the following:

weaponsmaster	skill group of all weapons listed below (save exotic weaponry)
axe		the use of axes, ranging from hand to great (but not halberds)
dagger		the use of knives and daggers, and other stabbing weapons
flail		skill in ball-and-chain type weapons
mace		this skill includes clubs and hammers as well as maces
polearm		the use of pole weapons (except spears), including halberds
spear		this skill covers both spears and staves, but not polearms
sword		the warrior's standby, from rapier to claymore
whip		the use of whips, chains, and bullwhips
exotic		the use of strange magical weapons

The exotic skill cannot be purchased, and is dependent solely upon level.

<<20>>
```

</details>

### Step 342: `Harnessimp: help WEAPONSMASTER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Each weapon skill applies to a specific group of armaments, and determines how
well a character fights with a particular weapon.  The weaponsmaster group
provides talent in all weapons (save exotics), from chair legs to halberds.
If the character has the parry skill as well, he can parry incoming attacks.
The chance of parrying is best if the character in question is skilled at
both his weapon and his opponent's.

The weapon skills consist of the following:

weaponsmaster	skill group of all weapons listed below (save exotic weaponry)
axe		the use of axes, ranging from hand to great (but not halberds)
dagger		the use of knives and daggers, and other stabbing weapons
flail		skill in ball-and-chain type weapons
mace		this skill includes clubs and hammers as well as maces
polearm		the use of pole weapons (except spears), including halberds
spear		this skill covers both spears and staves, but not polearms
sword		the warrior's standby, from rapier to claymore
whip		the use of whips, chains, and bullwhips
exotic		the use of strange magical weapons

The exotic skill cannot be purchased, and is dependent solely upon level.

<<20>>
```

</details>

### Step 343: `Harnessimp: help AXE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Each weapon skill applies to a specific group of armaments, and determines how
well a character fights with a particular weapon.  The weaponsmaster group
provides talent in all weapons (save exotics), from chair legs to halberds.
If the character has the parry skill as well, he can parry incoming attacks.
The chance of parrying is best if the character in question is skilled at
both his weapon and his opponent's.

The weapon skills consist of the following:

weaponsmaster	skill group of all weapons listed below (save exotic weaponry)
axe		the use of axes, ranging from hand to great (but not halberds)
dagger		the use of knives and daggers, and other stabbing weapons
flail		skill in ball-and-chain type weapons
mace		this skill includes clubs and hammers as well as maces
polearm		the use of pole weapons (except spears), including halberds
spear		this skill covers both spears and staves, but not polearms
sword		the warrior's standby, from rapier to claymore
whip		the use of whips, chains, and bullwhips
exotic		the use of strange magical weapons

The exotic skill cannot be purchased, and is dependent solely upon level.

<<20>>
```

</details>

### Step 344: `Harnessimp: help DAGGER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Each weapon skill applies to a specific group of armaments, and determines how
well a character fights with a particular weapon.  The weaponsmaster group
provides talent in all weapons (save exotics), from chair legs to halberds.
If the character has the parry skill as well, he can parry incoming attacks.
The chance of parrying is best if the character in question is skilled at
both his weapon and his opponent's.

The weapon skills consist of the following:

weaponsmaster	skill group of all weapons listed below (save exotic weaponry)
axe		the use of axes, ranging from hand to great (but not halberds)
dagger		the use of knives and daggers, and other stabbing weapons
flail		skill in ball-and-chain type weapons
mace		this skill includes clubs and hammers as well as maces
polearm		the use of pole weapons (except spears), including halberds
spear		this skill covers both spears and staves, but not polearms
sword		the warrior's standby, from rapier to claymore
whip		the use of whips, chains, and bullwhips
exotic		the use of strange magical weapons

The exotic skill cannot be purchased, and is dependent solely upon level.

<<20>>
```

</details>

### Step 345: `Harnessimp: help FLAIL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Each weapon skill applies to a specific group of armaments, and determines how
well a character fights with a particular weapon.  The weaponsmaster group
provides talent in all weapons (save exotics), from chair legs to halberds.
If the character has the parry skill as well, he can parry incoming attacks.
The chance of parrying is best if the character in question is skilled at
both his weapon and his opponent's.

The weapon skills consist of the following:

weaponsmaster	skill group of all weapons listed below (save exotic weaponry)
axe		the use of axes, ranging from hand to great (but not halberds)
dagger		the use of knives and daggers, and other stabbing weapons
flail		skill in ball-and-chain type weapons
mace		this skill includes clubs and hammers as well as maces
polearm		the use of pole weapons (except spears), including halberds
spear		this skill covers both spears and staves, but not polearms
sword		the warrior's standby, from rapier to claymore
whip		the use of whips, chains, and bullwhips
exotic		the use of strange magical weapons

The exotic skill cannot be purchased, and is dependent solely upon level.

<<20>>
```

</details>

### Step 346: `Harnessimp: help MACE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Each weapon skill applies to a specific group of armaments, and determines how
well a character fights with a particular weapon.  The weaponsmaster group
provides talent in all weapons (save exotics), from chair legs to halberds.
If the character has the parry skill as well, he can parry incoming attacks.
The chance of parrying is best if the character in question is skilled at
both his weapon and his opponent's.

The weapon skills consist of the following:

weaponsmaster	skill group of all weapons listed below (save exotic weaponry)
axe		the use of axes, ranging from hand to great (but not halberds)
dagger		the use of knives and daggers, and other stabbing weapons
flail		skill in ball-and-chain type weapons
mace		this skill includes clubs and hammers as well as maces
polearm		the use of pole weapons (except spears), including halberds
spear		this skill covers both spears and staves, but not polearms
sword		the warrior's standby, from rapier to claymore
whip		the use of whips, chains, and bullwhips
exotic		the use of strange magical weapons

The exotic skill cannot be purchased, and is dependent solely upon level.

<<20>>
```

</details>

### Step 347: `Harnessimp: help POLEARM`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Each weapon skill applies to a specific group of armaments, and determines how
well a character fights with a particular weapon.  The weaponsmaster group
provides talent in all weapons (save exotics), from chair legs to halberds.
If the character has the parry skill as well, he can parry incoming attacks.
The chance of parrying is best if the character in question is skilled at
both his weapon and his opponent's.

The weapon skills consist of the following:

weaponsmaster	skill group of all weapons listed below (save exotic weaponry)
axe		the use of axes, ranging from hand to great (but not halberds)
dagger		the use of knives and daggers, and other stabbing weapons
flail		skill in ball-and-chain type weapons
mace		this skill includes clubs and hammers as well as maces
polearm		the use of pole weapons (except spears), including halberds
spear		this skill covers both spears and staves, but not polearms
sword		the warrior's standby, from rapier to claymore
whip		the use of whips, chains, and bullwhips
exotic		the use of strange magical weapons

The exotic skill cannot be purchased, and is dependent solely upon level.

<<20>>
```

</details>

### Step 348: `Harnessimp: help SPEAR`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Each weapon skill applies to a specific group of armaments, and determines how
well a character fights with a particular weapon.  The weaponsmaster group
provides talent in all weapons (save exotics), from chair legs to halberds.
If the character has the parry skill as well, he can parry incoming attacks.
The chance of parrying is best if the character in question is skilled at
both his weapon and his opponent's.

The weapon skills consist of the following:

weaponsmaster	skill group of all weapons listed below (save exotic weaponry)
axe		the use of axes, ranging from hand to great (but not halberds)
dagger		the use of knives and daggers, and other stabbing weapons
flail		skill in ball-and-chain type weapons
mace		this skill includes clubs and hammers as well as maces
polearm		the use of pole weapons (except spears), including halberds
spear		this skill covers both spears and staves, but not polearms
sword		the warrior's standby, from rapier to claymore
whip		the use of whips, chains, and bullwhips
exotic		the use of strange magical weapons

The exotic skill cannot be purchased, and is dependent solely upon level.

<<20>>
```

</details>

### Step 349: `Harnessimp: help SWORD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Each weapon skill applies to a specific group of armaments, and determines how
well a character fights with a particular weapon.  The weaponsmaster group
provides talent in all weapons (save exotics), from chair legs to halberds.
If the character has the parry skill as well, he can parry incoming attacks.
The chance of parrying is best if the character in question is skilled at
both his weapon and his opponent's.

The weapon skills consist of the following:

weaponsmaster	skill group of all weapons listed below (save exotic weaponry)
axe		the use of axes, ranging from hand to great (but not halberds)
dagger		the use of knives and daggers, and other stabbing weapons
flail		skill in ball-and-chain type weapons
mace		this skill includes clubs and hammers as well as maces
polearm		the use of pole weapons (except spears), including halberds
spear		this skill covers both spears and staves, but not polearms
sword		the warrior's standby, from rapier to claymore
whip		the use of whips, chains, and bullwhips
exotic		the use of strange magical weapons

The exotic skill cannot be purchased, and is dependent solely upon level.

<<20>>
```

</details>

### Step 350: `Harnessimp: help WHIP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Each weapon skill applies to a specific group of armaments, and determines how
well a character fights with a particular weapon.  The weaponsmaster group
provides talent in all weapons (save exotics), from chair legs to halberds.
If the character has the parry skill as well, he can parry incoming attacks.
The chance of parrying is best if the character in question is skilled at
both his weapon and his opponent's.

The weapon skills consist of the following:

weaponsmaster	skill group of all weapons listed below (save exotic weaponry)
axe		the use of axes, ranging from hand to great (but not halberds)
dagger		the use of knives and daggers, and other stabbing weapons
flail		skill in ball-and-chain type weapons
mace		this skill includes clubs and hammers as well as maces
polearm		the use of pole weapons (except spears), including halberds
spear		this skill covers both spears and staves, but not polearms
sword		the warrior's standby, from rapier to claymore
whip		the use of whips, chains, and bullwhips
exotic		the use of strange magical weapons

The exotic skill cannot be purchased, and is dependent solely upon level.

<<20>>
```

</details>

### Step 351: `Harnessimp: help SHIELD BLOCK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Shield block is a rather fancy name for the art of parrying with a shield.
Characters with no shield block skill will not be able to defend themselves
well with a shield.  All classes may learn shield block, but only warriors and
clerics are good at it.  Beware, flails ignore shield blocking attempts, and
whips have an easier time getting around them.  Axes may split shields in two.

<<20>>
```

</details>

### Step 352: `Harnessimp: help ATTACK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
The attack spells are essentially powerful curses, fueled by divine energy
rather than magical power (like the combat spells are). They are less powerful
than the combat spells, but can still deal out a stinging blow.  Mages and
thieves cannot use this group.  The attack spell group consists of the
following spells:

demonfire	a powerful, but very evil, spell
dispel evil	torments evil foes
dispel good	calls down unholy power on good creatures
earthquake	brings the power of earth to bear against your foes
flamestrike	sends a column of flame from the heavens
heat metal	heats metal equipment to searing tempatures
ray of truth	sends forth a blinding ray of holy energy

<<20>>
```

</details>

### Step 353: `Harnessimp: help BEGUILING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
This insideous spell group is used to invade the minds of others.  It consists
of various charming magics, well suited for turning your foes to your cause.
Only mages and thieves have access to the beguiling magics, which consist of
the following:

calm            if successful, stops all fighting in the room
charm person	turns an enemy into a trusted friend
sleep		puts a foe into enchanted slumber

<<20>>
```

</details>

### Step 354: `Harnessimp: help BENEDICTIONS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Benedictions are priestly spells, used to bestow divine favor upon your allies.
They are often restricted to those of like alignment.  Only clerics and
warriors may use these spells.  The benedictions spell group consists of the
following:

bless		bestows divine favor upon the target
calm		if successful, stops all fighting in the room
frenzy		puts the recipient into beserker rage
holy word	aids your allies while calling divine wrath upon your foes
remove curse	removes malevolent magic from players and items

<<20>>
```

</details>

### Step 355: `Harnessimp: help COMBAT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
These sorcerous spells are, in the words of one famous mage, just 'more ways to
toss energy around'.  They are the most powerful of the damaging spells, and
considered an essential part of most wizards' collections. Clerics and thieves
do not have access to these spells.  In order of power, the combat spell group
contains the following magics:

magic missile	send a weak energy bolt into a foe
chill touch	weakens your enemy with a frigid grasp
burning hands	sends a blast of fire into your foe
shocking grasp	sends a powerful jolt into a foe
lightning bolt	sends forth a single bolt of lightning into an enemy
colour spray	blasts your opponent with a rainbow spray, which may blind him
fireball	a powerful spell, great for burning your enemy to ashes
acid blast	sends forth a stream of acid to eradicate your foes
chain lightning	sends lightning bolts arcing through foes

<<20>>
```

</details>

### Step 356: `Harnessimp: help CREATION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The creation spell group is used to create objects, of temporary or permanent
duration.  Skill creators can travel without food or drink, and use their
powers to create nourishment as required.  All classes may become learned in
this group, which contains these spells:

continual light	creates an eternal light source
create food	produces a nourishing mushroom
create rose	creates a beautiful red rose
create spring	calls forth a small but pure spring from the ground
create water	fills any available container with water
floating disc	creates a floating disc of force perfect for hauling treasure

<<20>>
```

</details>

### Step 357: `Harnessimp: help CURATIVE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The curative spells are used to heal various unpleasant conditions that can
befall an adventurer.   For healing of damage, see the healing spell group.
Curative spells cannot be used by mages or thieves.

cure blindness	restored sight to the blind
cure disease	heals the plague
cure poison	removes the harmful effects of poison

<<20>>
```

</details>

### Step 358: `Harnessimp: help DETECTION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
The detection spells have may uses, all related to gathering information. They
can be used to see hidden objects, give information about treasure, or even
scry out the true nature of your foe.  All classes except warriors can use
detection spells.

detect evil	reveals the aura of evil monsters
detect good	similar to above, only for good monsters
detect hidden	shows the whereabouts of hidden foes
detect invis	allows the caster to see the unseeable
detect magic	reveals magical auras to the caster
detect poison	determines if food is safe to eat
farsight	searches for living beings near the caster
identify	gives information about the nature of an object
know alignment	determines the moral character of a monster or person
locate object	finds a specific item

<<20>>
```

</details>

### Step 359: `Harnessimp: help DRACONIAN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The Draconian spell group deals with the magic of dragons -- in this case,
bringing forth the devastating power of their breath weapons upon your foes.
Only mages have the mental training necessary to cast these spells, and few
of them ever reach the level of mastery required to use them.

acid breath	 uses the black dragon's attack upon an enemy
fire breath	 calls forth the flames of a red dragon
frost breath	 drains the life from a foe with the power a white dragon
gas breath	 suffocates your enemies with poison gas
lightning breath summons the electrical fury of a blue dragon

<<20>>
```

</details>

### Step 360: `Harnessimp: help ENCHANTMENT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The enchantment spell group is used to imbue items with magical properties.
Currently, this spell group consists of enchant weapon and enchant armor,
although more will be added in the future.  Only mages may enchant.

enchant weapon	increases the hit and damage bonuses of a weapon
enchant armor	increases the protective value of armor
fireproof       shields items from the harmful effects of fire and acid
recharge	restores power to a depleted wand or staff

<<20>>
```

</details>

### Step 361: `Harnessimp: help ENHANCEMENT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The enhancement spells improve upon the body's pontential, allowing feats of
superhuman strength and speed.  However, these spells may often have harmful
effects upon the recipient.

giant strength	grants increased strength
haste		doubles the speed of the target, but slows down healing
infravision	allows monsters to be seen in the dark
refresh		restores energy to tired adventurers

<<20>>
```

</details>

### Step 362: `Harnessimp: help HARMFUL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
This spell group is the opposite of healing.  The harmful spells are designed
to tear flesh from bone, rupture arteries, and generally turn the body against
itself.  Only priests and warriors may use this spell group.
In order of power, the harmful spells are:

cause light	inflicts minor wounds on an enemy
cause serious	inflicts wounds on a foe
cause critical  causes major damage to the target
harm		the most deadly harmful spell

<<20>>
```

</details>

### Step 363: `Harnessimp: help HEALING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
The healing spells are used to cure the wounds that adventurers inevitably
suffer in battle.  For curing other conditions, such as poison, see the
curative spell group.  Only warriors and priests have access to this group.
In order of power, the healing spells are:

cure light	heals minor wounds
refresh		restores vigor to a tired adventurer
cure serious	heals wounds
cure critical	closes all but the worst wounds
heal		the most powerful healing spell
mass healing	casts a heal spell on each player in the room

============================================================

Syntax: cast 'mass healing'

The mass healing spell, as its name might suggest, performs a healing spell
on all players in the room.  It also throws in a refresh spell for good
measure.

<<20>>
```

</details>

### Step 364: `Harnessimp: help ILLUSION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The illusions spells are dedicated to deception and trickery.  They can be
used to mask appearances, or create distractions for the party.  Currently,
the illusion group is very small, but it will be expanded in the future.
Only thieves and mages can cast illusion spells, which consist of the
following:

invis		turns the target invisible
mass invis	turns the caster's group invisible
ventriloquate	allows the caster to put words in someone's mouth

<<20>>
```

</details>

### Step 365: `Harnessimp: help MALADICTIONS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Maladictions are a group of curses and other baneful spells, designed to
cripple, inconvenience, or torture, rather than kill outright.  These spells
may be cast by any class.

blindess	strikes the target blind
curse		prevents recalling and weakens the target in combat
energy drain	drains experience and mana, while strengthening the caster
plague		causes the target to suffer a slow, painful death from plague
poison		weaker than plague, but often fatal
slow		slows your enemies down, reducing their rate of attack	
weaken		drains the strength of the target

<<20>>
```

</details>

### Step 366: `Harnessimp: help PROTECTIVE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
The protective spells are used to shield against harm, whether from spells or
physical attack.  They range from the weak armor spell to the sought-after
sanctuary charm.  Also included in this group are several spells for dispeling
hostile magics. Any class may use this group, which consists of the following
spells:

armor		provides the target with an extra layer of defense
cancellation	a powerful dispel, used for removing spells from friends
dispel magic	removes spells from enemies, not as effective as cancel
fireproof	shields items from the harmful effects of fire and acid
protection evil	provides defense from the attacks of evil creatures
protection good protects from the attacks of good beings
sanctuary	reduces all damage taken by the recipient by half
shield		puts a shimmering shield between you and your enemies
stoneskin	turns skin hard as stone, providing a huge armor boost

<<20>>
```

</details>

### Step 367: `Harnessimp: help TRANSPORTATION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
The transportation group is used for travel, whether by flight, magical
teleportation, or walking through walls.  All classes may learn these spells,
which are among the most useful in the game.

fly		allows the target to fly over nearly all obstacles
gate		transports the caster to the target
nexus		forms a two-way portal to a far off destination
pass door	allows the caster to walk through walls
portal		creates a one-way portal to a destination
summon		transports the target to the caster
teleport	sends the target to a random location
word of recall	transports the caster to safety in Midgaard

<<20>>
```

</details>

### Step 368: `Harnessimp: help WEATHER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
These spells allow the caster to manipulate local weather conditions, as well
as summon fog clouds, lightning, or even electrical glows.  This group is
usable by all classes.

call lightning	summons a huge bolt from the heavens, if the weather is right
control weather	changes the weather in the manner desired by the caster
faerie fire	surrounds the target in a glowing aura
faerie fog	reveals all hidden creatures in the room
lightning bolt	sends a bolt of electricity into the target

(the weather command, unrelated to this group, shows local weather conditions)

<<20>>
```

</details>

### Step 369: `Harnessimp: help BACKSTAB`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Backstab is the favored attack of  thieves, murderers, and other rogues.  It
can be used with any weapon type, but is most effective with piercing weapons.
The damage inflicted by a backstab is determined by the attacker's level, his
weapon skill, his backstab skill, and the power of his opponent.
Only thieves may learn the backstab.

<<20>>
```

</details>

### Step 370: `Harnessimp: help BASH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The bash skill is a warrior talent, a brute-force attack designed to knock
your foe to his knees.  Its success depends on many factors, including the
bash rating, your weight, and the size of your opponent.  Bashing a dragon
is not generally a wise idea.

<<20>>
```

</details>

### Step 371: `Harnessimp: help BERSERK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Only powerful warriors can master berserking, the ability to enter insane rage
in combat.  Its effects are not altogether unlike the frenzy spell -- a huge
surge of combat prowess, coupled with a disregard for personal safety.
Berserking warriors are more resistant to the effects of magic.

<<20>>
```

</details>

### Step 372: `Harnessimp: help DIRT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Consider by some to be a cowardly skill, dirt kicking gives the clever
combatant a chance to blind his opponent by casting dirt into his eyes.  The
blindness does not last long, but can provide an edge in combat.  Dexterity
helps in hitting or avoiding a dirt kick.  Only warriors and thieves may
learn this skill.

<<20>>
```

</details>

### Step 373: `Harnessimp: help DIRT KICKING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Consider by some to be a cowardly skill, dirt kicking gives the clever
combatant a chance to blind his opponent by casting dirt into his eyes.  The
blindness does not last long, but can provide an edge in combat.  Dexterity
helps in hitting or avoiding a dirt kick.  Only warriors and thieves may
learn this skill.

<<20>>
```

</details>

### Step 374: `Harnessimp: help DISARM`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Disarm is a somewhat showy and unreliable skill, designed to relieve your
opponent of his weapon.  The best possible chance of disarming occurs when you
are skilled both your own and your opponent's weapon. Only talented thieves
and warriors may learn this skill.

<<20>>
```

</details>

### Step 375: `Harnessimp: help DODGE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
In the words of one wise warrior, 'the best way to block a blow is to not
be where it lands'.  The dodge skill honors this tradition, by improving the
character's natural agility to the point where many blows will miss the
target. The chance of dodging is also affected by the dexterity of the
attacker and the target.  Any class may learn dodging.

<<20>>
```

</details>

### Step 376: `Harnessimp: help ENHANCED DAMAGE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Warriors and skilled thieves can become skilled enough in combat that they are
able to inflict more damage than other classes.  Enhanced damage is checked
for with each hit, although with a low skill, the chance of receiving a bonus
is very low indeed.

<<20>>
```

</details>

### Step 377: `Harnessimp: help ENVENOM`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The envenom skill is a cowardly skill practiced only by thieves, designed to
win a battle through alchemy and treachery rather than skill or strength.
Or, put another way, it's a skill used by the smart to kill the foolish.
Food, drink, and weapons may be envenomed, with varying effects. Poisoned
food or drink puts a mild poison spell on the consumer, and is unlikely to
be more than a minor inconvience (after all, the typical adventurer could
drink sewer water with only a trace of the runs).  A poisoned weapon, on
the other hand, can inflict serious damage on an opponent as the poison
burns through his bloodstream.  But be careful, blade venom evaporates
quickly and is rendered almost powerless by repeated blows in combat.

<<20>>
```

</details>

### Step 378: `Harnessimp: help HAND TO HAND`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Hand to hand combat is a rare skill in the lands of Midgaard.  Learning this
style of fighting gives the player a weapon even when disarmed -- bare hands.
Trained hand to hand experts are far more effective than many swordsmen.
Clerics and warriors are the best at this skill, although thieves and mages
may also learn it.

<<20>>
```

</details>

### Step 379: `Harnessimp: help KICK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Kicking allows the adventurer to receive an extra attack in combat, a powerful
kick. However, a failed kick may throw an unwary fighter off balance.  Fighters
and clerics are the most skilled at kicking, although thieves may also learn
it.

<<20>>
```

</details>

### Step 380: `Harnessimp: help PARRY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
If at first you fail to dodge, block it.  Parry is useful for deflecting
attacks, and is succesful more often than dodge.  Parry requires a weapon for
full success, the hand-to-hand skill may also be used, but results in reduced
damage instead of no damage.  The best chance of parrying occurs when the
defender is skilled in both his and his opponent's weapon type.

<<20>>
```

</details>

### Step 381: `Harnessimp: help RESCUE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A friend in need is a friend indeed.  And when in combat, a warrior with
the rescue skill is just the friend you need.  Rescue allows you to intercede
in combat, protecting weaker characters from bodily harm. Hopefully the
favor will be returned.  Success in rescuing depends on the skill rating, as
well as a comparision of level, dexterity, and speed between the character and
the target. (note: you rescue a friend, not the monster)

<<20>>
```

</details>

### Step 382: `Harnessimp: help TRIP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Back by popular demand.  Trip is a somewhat dastardly attack, and involves
using any one of a number of methods to bring your opponent down to the ground.
Tripping large monsters is generally not a good idea, and agile ones will
find the attack easy to avoid.  Thieves and warriors may learn trip.

<<20>>
```

</details>

### Step 383: `Harnessimp: help SECOND ATTACK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Training in second attack allows the character a chance at additional strikes
in combat -- allow a 100% second attack does NOT guarantee 2 attacks every
round.  Any class may learn this skill, although clerics and mages have a
very hard time with it.

<<20>>
```

</details>

### Step 384: `Harnessimp: help THIRD ATTACK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Training in third attack allows the character a chance at an additional strike
in a combat, and increases the chance of a second attack as well.  Perfect
third attack does NOT assure three attacks per round.  Only warriors and highly
skilled thieves may learn this skill.

<<20>>
```

</details>

### Step 385: `Harnessimp: help HIDE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Hide and sneak are similar skills, both related to remaining undetected.
Hide has a very high chance of success, but only works for as long as the
character remains stationary.  Sneak may be used when moving (including to
sneak by monsters), but has a lower chance of success.  Only warriors and
thieves may learn these skills.

<<20>>
```

</details>

### Step 386: `Harnessimp: help SNEAK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Hide and sneak are similar skills, both related to remaining undetected.
Hide has a very high chance of success, but only works for as long as the
character remains stationary.  Sneak may be used when moving (including to
sneak by monsters), but has a lower chance of success.  Only warriors and
thieves may learn these skills.

<<20>>
```

</details>

### Step 387: `Harnessimp: help FAST HEALING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The fast healing skill improves wound healing rates, whether walking, resting,
or sleeping. It represents knowledge of healing herbs or just general
toughness and stamina.  Fast healing is checked every tick, and it is
possible for it to fail.  All class may learn this skill, but mages find it
very difficult to master, due to their bookish lifestyle.

<<20>>
```

</details>

### Step 388: `Harnessimp: help LORE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Lore is a general skill, consisting of knowledge of myths and legends. Use
of the lore skill gives a chance of obtaining information on an object,
concerning its power and uses.  It also may occasionally increase the value
of an object, because more will be known about its worth.  All classes may
learn lore, although thieves are best at it, and warriors find it very hard
to use.

<<20>>
```

</details>

### Step 389: `Harnessimp: help HAGGLE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Haggling is an indispensable skill to the trader.  It allows a character to
match wits with a merchant, seeking to get a better price for merchandise,
or to buy at the lowest possible cost.  Unfortunately, most merchants are
already very skilled at haggling, so the untrainined adventurer had best
guard his treasure closely.  Thieves are natural masters at haggling,
although other classes may learn it as well.

<<20>>
```

</details>

### Step 390: `Harnessimp: help HAGGLING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Haggling is an indispensable skill to the trader.  It allows a character to
match wits with a merchant, seeking to get a better price for merchandise,
or to buy at the lowest possible cost.  Unfortunately, most merchants are
already very skilled at haggling, so the untrainined adventurer had best
guard his treasure closely.  Thieves are natural masters at haggling,
although other classes may learn it as well.

<<20>>
```

</details>

### Step 391: `Harnessimp: help PEEK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The peek skill is useful for seeing what a player or monster is carrying,
the better to use the steal command with.  More intelligent characters are
harder to peek at.  All characters may learn peek, but thieves are the most
common practicioners.

<<20>>
```

</details>

### Step 392: `Harnessimp: help PICK LOCK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
OPEN CLOSE LOCK UNLOCK PICK
Syntax: open   <object|direction>
Syntax: close  <object|direction>
Syntax: lock   <object|direction>
Syntax: unlock <object|direction>
Syntax: pick   <object|direction>

OPEN and CLOSE open and close an object or a door.

LOCK and UNLOCK lock and unlock a closed object or door.  You must have
the requisite key to LOCK or UNLOCK.

PICK can open a lock without having the key.  In order to PICK successfully,
you must practice the appropriate skill.

============================================================

Lock picking is one of the prime skills of thieves, allowing them to gain
access to many secured areas.  Lock picking chances are improved by
intelligence, and hindered by the difficulty of the lock. Other classes may
learn to pick locks, but they will never find it easy.

<<20>>
```

</details>

### Step 393: `Harnessimp: help MEDITATION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This skill is similar to fast healing, but relies on the concentration and
mantras to increase mana recovery when the character is sleeping or resting.
Thieves and warriors, with their troubled minds and violent attitudes, have
much trouble learning to meditate.

<<20>>
```

</details>

### Step 394: `Harnessimp: help DETECT GOOD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Syntax: cast 'detect good'

This spell enables the caster to detect good characters, which will
reveal a characteristic golden aura.

<<20>>
```

</details>

### Step 395: `Harnessimp: help DISPEL GOOD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax: cast 'dispel good' <victim>

Dispel good brings forth evil energies that inflict horrific torment on
the pure of heart.  Good-aligned characters use this dark magic at their
peril.

<<20>>
```

</details>

### Step 396: `Harnessimp: help RECHARGE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Syntax: cast 'recharge' <item>

The recharge spell is used to restore energy to depleted wands and staves.
Fully exhausted items cannot be recharged, and the difficulty of the spell
is proportional to the number of charges used.  Magic items can only be
recharged one time successfully.

<<20>>
```

</details>

### Step 397: `Harnessimp: help DEMONFIRE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax: cast 'demonfire' <target>

Demonfire is a spell of blackest evil, and as such can only be used by those
who follow the paths of darkness.  It conjures forth demonic spirits to
inflict terrible wounds on the enemies of the caster.

<<20>>
```

</details>

### Step 398: `Harnessimp: help RAY OF TRUTH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Syntax: cast 'ray of truth' <target>

Ray of truth opens a portal to the planes of positive energy, bringing forth
a beam of light of sufficient purity to harm or or annihilate the servants
of evil.  It cannot harm the pure of heart, and will turn and strike
casters who are tainted by evil.

<<20>>
```

</details>

### Step 399: `Harnessimp: help PORTAL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Syntax: cast 'portal' <target>

The portal spell is similar to gate, but creates a lasting one-way portal
to the target creature, instead of transporting the caster.  Portals are
entered using 'enter' or 'go' command, as in 'go portal'.  Portals cannot
be made to certain destinations, nor used to escape from gate-proof rooms.
Portal requires a special source of power to be used, unfortunately the
secret of this material component has been lost...

<<20>>
```

</details>

### Step 400: `Harnessimp: help NEXUS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Syntax: cast 'nexus' <target>

This spell is virtually identical to portal (see 'help portal'), with the
only difference being that while portal creates a one-way gate, a nexus
spell makes a two-sided gate.  It also lasts longer than the lower-powered
portal spell.  Both spells require an additional power source, the secret
of which has been lost...

<<20>>
```

</details>

### Step 401: `Harnessimp: help HEAT METAL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Syntax: cast 'heat metal' <target>

Heat metal is a powerful clerical attack spell, with effects that vary
according to the armor of the victim.  It heats up the metal equipment
(assumed to be all weapons and armor at this point in time) on the target,
causing him or her to drop them if possible, taking serious burns in the
process (possibly fatal if the equipment is too heavy to remove easily).
This spell does no damage to creatures who are immune to fire.

<<20>>
```

</details>

### Step 402: `Harnessimp: help HOLY WORD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Syntax: cast 'holy word'

Holy word involves the invocation of the full power of a cleric's god, with
disasterous effects upon the enemies of the priest coupled with powerful
blessings on the priest's allies.  All creatures of like alignment in the
room are blessed and filled with righteous divine wrath, while those of
opposite morals (or both good and evil in the case of neutral priests)
are struck down by holy (or unholy might) and cursed.  The cleric suffers
greatly from the strain of this spell, being left unable to move and
drained of vitality.  Experience loss is no longer associated with the spell.

<<20>>
```

</details>

### Step 403: `Harnessimp: help FRENZY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Syntax: cast 'frenzy' <target>

The frenzy spell fills the target with righteous fury, greatly increasing
his or her attack skill and damaging capacity.  Unfortunately, this divine
wrath is coupled with a tendency to ignore threats to personal safety,
making the character easier to hit.  Frenzy provides immunity to the calm
spell (see 'help calm'), and may only be used on those of the caster's
alignment.

<<20>>
```

</details>

### Step 404: `Harnessimp: help CALM`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Syntax: cast 'calm'

One of the most useful and often overlooked abilities of the master cleric is
the calm spell, which can put an end to all violence in a room.  Calmed
creatures will not attack of their own volition, and are at a disadvantage
in combat as long as the spell soothes their minds.  The more violence
activity there is in a room, the harder the spell, and it is all or nothing --
either all combat in the room is ended (with the exception of those who
are immune to magic) or none is.

<<20>>
```

</details>

### Step 405: `Harnessimp: help HASTE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Syntax: cast 'haste' <target>

The haste spell increases the speed and agility of the recipient, allowing
an extra attack (or even a backstab) in combat, and improving evasive
abilities in combat.  However, it produces a great strain on the system,
such that recuperative abilities are halved.  Haste is capable of negating
the slow spell. (see 'help slow').

<<20>>
```

</details>

### Step 406: `Harnessimp: help SLOW`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Syntax: cast 'slow' <target>

Despite popular mythology, slow is not the opposite of haste, but is a spell
with it's own unique set of effects.  When cast on an unfortunate victim,
it slows its movements, making it easier to hit and reducing its rate
of attack.  The effect of slow also double movement costs and halve healing
rates, due to reduced metabolism.

<<20>>
```

</details>

### Step 407: `Harnessimp: help PLAGUE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Syntax: cast 'plague' <target>

The plague spell infests the target with a magical disease of great virulence,
sapping its strength and causing horrific suffering, possibly leading to
death.  It is a risky spell to use, as the contagion can spread like
wildfire if the victim makes it to a populated area.

<<20>>
```

</details>

### Step 408: `Harnessimp: help CREATE ROSE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Syntax: cast 'create rose'

A romantic spell that creates a fragrant red rose, with utterly no game
use whatsoever.

<<20>>
```

</details>

### Step 409: `Harnessimp: help PROTECTION GOOD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Syntax: cast 'protection evil' <target>
	cast 'protection good' <target>

The protection spells reduce damage taken from attackers of the appropriate
ethos, and improve saving throws against all forms of magic. They may not
be cast on others, and one person cannot carry both defenses at the same
time.

<<20>>
```

</details>

### Step 410: `Harnessimp: help PROTECTION EVIL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Syntax: cast 'protection evil' <target>
	cast 'protection good' <target>

The protection spells reduce damage taken from attackers of the appropriate
ethos, and improve saving throws against all forms of magic. They may not
be cast on others, and one person cannot carry both defenses at the same
time.

<<20>>
```

</details>

### Step 411: `Harnessimp: help GIANT STRENGTH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
'GIANT STRENGTH'
Syntax: cast 'giant strength' <character>

This spell increases the strength of the target character.

<<20>>
```

</details>

### Step 412: `Harnessimp: help CHAIN LIGHTNING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Syntax : cast 'chain lightning' <target>

Chain lightning is a deadly spell, producing a powerful bolt of lightning
that arcs from target to target in the room, until its force is fully
expended.  Allies of the caster may be hit by this spell if they are members
of a clan, while the caster himself will not be struck unless no other
viable target remains.  Chain lightning is most effective when used on
groups of creatures.

<<20>>
```

</details>

### Step 413: `Harnessimp: help FARSIGHT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Syntax: cast 'farsight'
	cast 'farsight' <direction>

The farsight spell expands the caster's consciousness, allowing him or her
to see far away beings like they were in the same room.  It takes intense
concentration, often leaving the caster helpless for several minutes.
The spell may be used for a general scan that reaches a short distance in
all directions, or with a directional component to see creatures much
farther away.

<<20>>
```

</details>

### Step 414: `Harnessimp: help MASS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
INVIS 'MASS INVIS' INVISIBLITY
Syntax: cast 'invisibility' <character>
Syntax: cast 'invisibility' <object>
Syntax: cast 'mass invis'

The INVIS spell makes the target character invisible.  Invisible characters
will become visible when they attack. It may also be cast on an object
to render the object invisible.

The MASS INVIS spell makes all characters in the caster's group invisible,
including the caster.

============================================================

Syntax: cast 'mass healing'

The mass healing spell, as its name might suggest, performs a healing spell
on all players in the room.  It also throws in a refresh spell for good
measure.

<<20>>
```

</details>

### Step 415: `Harnessimp: help FLOATING DISC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Syntax: cast 'floating disc'

This useful spell creates a floating field of force which follows the caser
around, allowing him or her to pile treasure high with no fear of weight
penalties.  It lasts no more than twice the casters level in hours, and
usually less.  It can hold 10 pounds per level of the caster, with a
maximum of five pounds per item.  The spell requires an open float location
on the character, and the only way to remove the disc is to die or allow it
to run out of energy.

<<20>>
```

</details>

### Step 416: `Harnessimp: help FIREPROOF`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Syntax: cast 'fireproof' <object>

The fireproof spell creates a short-lived protective aura around an object,
to protect it from the harmful effects of acid and flame.  Items protected
by this spell are not harmed by acid, fire, or the heat metal spell.
Although inexpensive to use, the spell's short duration makes it impractical
for protecting large numbers of objects.

<<20>>
```

</details>

### Step 417: `Harnessimp: help ALIAS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Syntax: alias
	alias <word>
	alias <word> <substitution>
	unalias <word>

The alias command allows limited shortening of command names.  At this time,
aliases cannot call other aliases, and cannot generate more than one command.
Alias by itself lists your current aliases, Alias <word> lists the alias with
that name (if such exist), and alias with both a word and and argument
produces a new alias.  You cannot alias either alias or unalias to a new
command.  Examples of use:

alias gc get all corpse --> typing gc will equal typing 'get all corpse'
alias ff cast 'fireball' --> ff orc will equal 'cast 'fireball' orc'

Only the first word on the line will be subsituted at this time.

<<20>>
```

</details>

### Step 418: `Harnessimp: help UNALIAS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Syntax: alias
	alias <word>
	alias <word> <substitution>
	unalias <word>

The alias command allows limited shortening of command names.  At this time,
aliases cannot call other aliases, and cannot generate more than one command.
Alias by itself lists your current aliases, Alias <word> lists the alias with
that name (if such exist), and alias with both a word and and argument
produces a new alias.  You cannot alias either alias or unalias to a new
command.  Examples of use:

alias gc get all corpse --> typing gc will equal typing 'get all corpse'
alias ff cast 'fireball' --> ff orc will equal 'cast 'fireball' orc'

Only the first word on the line will be subsituted at this time.

<<20>>
```

</details>

### Step 419: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 456, port 456.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 420: `Helpmort: help DIKU`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (15 lines).

<details><summary>output</summary>

```text
                    Original game idea, concept, and design:

          Katja Nyboe               [Superwoman] (katz@freja.diku.dk)
          Tom Madsen              [Stormbringer] (noop@freja.diku.dk)
          Hans Henrik Staerfeldt           [God] (bombman@freja.diku.dk)
          Michael Seifert                 [Papi] (seifert@freja.diku.dk)
          Sebastian Hammer               [Quinn] (quinn@freja.diku.dk)


Developed at: DIKU -- The Department of Computer Science
                      at the University of Copenhagen.



<<20>>
```

</details>

### Step 421: `Helpmort: help GOLD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (9 lines).

<details><summary>output</summary>

```text
Midgaard's economy is based on gold and silver coinage (and the lowly copper,
which you as an adventurer are far too proud to carry).  Gold coins are worth
100 silver coins, but are also four times as heavy (25 to the pound, as
opposed to 100 to the pound for silver). Gems can be bought to alleviate weight problems
from the Midgaard jeweller, he charges a mere 10% more than they are worth.
10 gems weigh one pound, and they can be worth more than 100 gold pieces for
the highest quality stones.

<<20>>
```

</details>

### Step 422: `Helpmort: help BRIEF`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
BRIEF COMPACT
Brief and compact help set your display options for the game. Typing brief
toggles on and off the showing of room descriptions when you move around
(considerably reducing the text to be processed), and typing compact
removes the extra blank line before your prompt.

<<20>>
```

</details>

### Step 423: `Helpmort: help DEAF`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
The deaf toggle turns off incoming tells, helpfull if you are being bombarded
by messages from other players.  You can still use reply (see 'help reply') to
reply to people who were telling you before you went deaf, although you
cannot reply to a deaf person unless you or they are a diety (it's mostly
useful for sending a quick "I'm being spammed so I went deaf" message to
a person).

<<20>>
```

</details>

### Step 424: `Helpmort: help AFK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (11 lines).

<details><summary>output</summary>

```text
Typing AFK puts your character in a tell-saving mode as follows: any tell
to you is stored in a special buffer, and can be seen later by typing
recall.  This is useful when you need to leave the mud for 5 or 10 minutes,
but don't want to miss tells.  AFK shows up in your prompt until it is
turned off.

Tells to link-dead players are stored in a similar fashion, and can also be
seen by typing replay (unless, of course, the character logs off before
reading them).

<<20>>
```

</details>

### Step 425: `Helpmort: help PROMPT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (32 lines).

<details><summary>output</summary>

```text
Syntax: prompt
Syntax: prompt all
Syntax: prompt <%*>

PROMPT with out an argument will turn your prompt on or off.

PROMPT ALL will give you the standard "<hits mana moves>" prompt.

PROMPT <%*> where the %* are the various variables you may set yourself.

        %h :  Display your current hits
        %H :  Display your maximum hits
        %m :  Display your current mana
        %M :  Display your maximum mana
        %v :  Display your current moves
        %V :  Display your maximum moves
        %x :  Display your current experience
	%X :  Display experience to level
        %g :  Display your gold held
	%s :  Display silver carried
        %a :  Display your alignment
        %r :  Display the room name you are in
	%e :  Display the exits from the room in NESWDU style
	%c :  Display a carriage return (useful for multi-line prompts)
        %R :  Display the vnum you are in (IMMORTAL ONLY)
        %z :  Display the area name you are in (IMMORTAL ONLY)

Example:  PROMPT <%hhp %mm %vmv>
        Will set your prompt to "<10hp 100m 100mv>"


<<20>>
```

</details>

### Step 426: `Helpmort: help SUMMARY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 427: `Helpmort: help DEATH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (19 lines).

<details><summary>output</summary>

```text
DEATH
When your character dies, you are reincarnated back at the Altar of the Temple
of Midgaard.  Your corpse is left behind in the room where you were killed,
together with all of your equipment.

Any spells which were affecting you are canceled by death.

Following and groups are not affected by death.

You lose experience points for dying.  The amount you lose is two-thirds of
the way back to the beginning of your level.

Corpses decay after time, and the objects inside corpses decay with them.
Player corpses last *roughly* 30 hours of game time (15 minutes of real time).
Only the player who died, or someone in the same group, can retrieve objects
from a player's corpse.


<<20>>
```

</details>

### Step 428: `Helpmort: help EXPERIENCE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (21 lines).

<details><summary>output</summary>

```text
EXPERIENCE LEVEL XP
Your character advances in power by gaining experience.  You need a set
amount of experience points for each level based on your creation points.

You gain experience by:

    being part of a group that kills a monster

You lose experience by:

    fleeing from combat
    recalling out of combat
    being the target of certain spells
    dying

The experience you get from a kill depends on several things: how many players
are in your group; your level versus the level of the monster; your alignment
versus the monster's alignment; how many of this monster have been killed
lately; and some random variation.

<<20>>
```

</details>

### Step 429: `Helpmort: help PET`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
PET PETS
You can buy pets in the pet shop.  You may own only one pet at a time, after
the old one dies you may purchase a replacement.

New pets are planned for a shop in New Thalos.

<<20>>
```

</details>

### Step 430: `Helpmort: help TICK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (14 lines).

<details><summary>output</summary>

```text
TICK
Many of the game actions are based upon interval timers, including combat,
most autonomous monster actions, hp/mana/move regeneration, spell duration,
weather, and area resetting.

Of these timers, the hp/mana/move regeneration timer is popularly called the
'tick'.  Ticks on this mud average 30 seconds of real time, but the actual
amount varies randomly from 15 seconds to 45 seconds.

Area resetting happens roughly every 3 minutes if no one is in the area; less
often (15 minutes) if some one is.  Also note that objects lying on the ground
will not be regenerated if anyone is in the area when it resets.

<<20>>
```

</details>

### Step 431: `Helpmort: help !`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
!
Syntax: !

! repeats the last command you typed.

<<20>>
```

</details>

### Step 432: `Helpmort: help NORTH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (11 lines).

<details><summary>output</summary>

```text
NORTH SOUTH EAST WEST UP DOWN
Syntax: north
Syntax: south
Syntax: east
Syntax: west
Syntax: up
Syntax: down

Use these commands to walk in a particular direction.

<<20>>
```

</details>

### Step 433: `Helpmort: help CAST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (21 lines).

<details><summary>output</summary>

```text
CAST
Syntax: cast <spell> <target>

Before you can cast a spell, you have to practice it.  The more you practice,
the higher chance you have of success when casting.  Casting spells costs mana.
The mana cost decreases as your level increases.

The <target> is optional.  Many spells which need targets will use an
appropriate default target, especially during combat.

If the spell name is more than one word, then you must quote the spell name.
Example: cast 'cure critic' frag.  Quoting is optional for single-word spells.
You can abbreviate the spell name.

When you cast an offensive spell, the victim usually gets a saving throw.
The effect of the spell is reduced or eliminated if the victim makes the
saving throw successfully.

See also the help sections for individual spells.

<<20>>
```

</details>

### Step 434: `Helpmort: help EXITS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
EXITS
Syntax: exits

Tells you the visible exits of the room you are in.  Not all exits are visible.
You can use the 'bump' technique to find hidden exits.  (Try to walk in a
certain direction and see what you bump into).

<<20>>
```

</details>

### Step 435: `Helpmort: help DROP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (22 lines).

<details><summary>output</summary>

```text
DROP GET GIVE PUT TAKE
Syntax: drop <object>
Syntax: drop <amount> coins
Syntax: get  <object>
Syntax: get  <object> <container>
Syntax: give <object> <character>
Syntax: give <amount> coins <character>
Syntax: put  <object> <container>

DROP drops an object, or some coins, on the ground.

GET gets an object, either lying on the ground, or from a container, or even
from a corpse.  TAKE is a synonym for get.

GIVE gives an object, or some coins, to another character.

PUT puts an object into a container.

DROP, GET and PUT understand the object names 'ALL' for all objects and
'ALL.object' for all objects with the same name.

<<20>>
```

</details>

### Step 436: `Helpmort: help EQUIPMENT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
EQUIPMENT INVENTORY
Syntax: equipment
Syntax: inventory

EQUIPMENT lists your equipment (armor, weapons, and held items).
INVENTORY lists your inventory.

<<20>>
```

</details>

### Step 437: `Helpmort: help COMPARE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (14 lines).

<details><summary>output</summary>

```text
COMPARE
Syntax: compare <object-1> <object-2>
Syntax: compare <object>

COMPARE compares two objects in your inventory.  If both objects are weapons,
it will report the one with the better average damage.  If both objects are
armor, it will report the one with the better armor class.

COMPARE with one argument compares an object in your inventory to the object
you are currently wearing or wielding of the same type.

COMPARE doesn't consider any special modifiers of the objects.

<<20>>
```

</details>

### Step 438: `Helpmort: help FLEE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (14 lines).

<details><summary>output</summary>

```text
FLEE
Syntax: flee
Syntax: rescue   <character>

Once you start a fight, you can't just walk away from it.  If the fight
is not going well, you can attempt to FLEE, or another character can
RESCUE you.  (You can also RECALL, but this is less likely to work,
and costs more experience points, then fleeing).

If you lose your link during a fight, then your character will keep
fighting, and will attempt to RECALL from time to time.  Your chances
of making the recall are reduced, and you will lose much more experience.

<<20>>
```

</details>

### Step 439: `Helpmort: help EXAMINE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (16 lines).

<details><summary>output</summary>

```text
EXAMINE LOOK
Syntax: look
Syntax: look    <object>
Syntax: look    <character>
Syntax: look    <direction>
Syntax: look    <keyword>
Syntax: look in <container>
Syntax: look in <corpse>
Syntax: examine <container>
Syntax: examine <corpse>

LOOK looks at something and sees what you can see.

EXAMINE is short for 'LOOK container' followed by 'LOOK IN container'.

<<20>>
```

</details>

### Step 440: `Helpmort: help ORDER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (14 lines).

<details><summary>output</summary>

```text
ORDER
Syntax: order <character> command
Syntax: order all command

ORDER orders one or all of your charmed followers (including pets) to
perform any command.  The command may have arguments.  You are responsible
for the actions of your followers, and others who attack your followers
will incur the same penalty as if they attacked you directly.

Most charmed creatures lose their aggresive nature (while charmed).

If your charmed creature engages in combat, that will break the charm.

<<20>>
```

</details>

### Step 441: `Helpmort: help REST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (15 lines).

<details><summary>output</summary>

```text
REST SLEEP STAND WAKE
Syntax: rest
Syntax: sleep
Syntax: stand
Syntax: wake

These commands change your position.  When you REST or SLEEP, you
regenerate hit points, mana points, and movement points faster.
However, you are more vulnerable to attack, and if you SLEEP,
you won't hear many things happen.

Use STAND or WAKE to come back to a standing position.  You can
also WAKE other sleeping characters.

<<20>>
```

</details>

### Step 442: `Helpmort: help GTELL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (19 lines).

<details><summary>output</summary>

```text
GTELL ; REPLY SAY TELL
Syntax: gtell <message>
Syntax: say   <message>
Syntax: tell  <character> <message>

All of these commands send messages to other players.  GTELL sends a message to
all of the characters in your group, wherever they are, even if they are
sleeping or stunned or dying.  ';' is a synonym for GTELL.

SAY sends a message to all awake players in your room.  The single quote '''
is a synonym for SAY.

TELL sends a message to one awake player anywhere in the world.

REPLY sends a message to the last player who sent you a TELL.  REPLY will work
even if you can't see the player, and without revealing their identity.  This
is handy for talking to invisible or switched immortal players.

<<20>>
```

</details>

### Step 443: `Helpmort: help NOTE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (28 lines).

<details><summary>output</summary>

```text
The notes on ROM replace the bulletin boards and mail systems found on many
other mud.  The following options are usable:

reading notes:
note list	: show all notes (unread notes are marked with an N)
note read	: either by number, or read next to read unread notes
note remove	: removes a note that you wrote or are the target of
note catchup	: markes all notes as read

writing new notes:
note to		: sets the to line (playername, clanname, immortal, or all)
note subject	: sets the subject for a new note
note +		: adds a line to a new note (i.e. note + hi guys!)
note -		: remove a line from a note in progress
note clear	: erase a note in progress
note show	: shows the note you are working on
note post	: posts a new note. This MUST be done to post a note.

When you log in, you will be informed if there are unread notes waiting. Type
note read to scroll through them one at a time.

Four other note directories exist, these are ideas, news, changes, and
penalties (gods only).  They are used the exact same way, for example
idea read 5 will read idea #5.  Posting to the news and changes boards is
restricted. The 'unread' command can be used to show your unread notes on
all the note spools.

<<20>>
```

</details>

### Step 444: `Helpmort: help GOSSIP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (17 lines).

<details><summary>output</summary>

```text
GOSSIP CGOSSIP . SHOUT YELL
Syntax: gossip  <message>
Syntax: cgossip <message>
Syntax: shout   <message>
Syntax: yell    <message>

SHOUT sends a message to all awake players in the world.  To curb excessive
shouting, SHOUT imposes a three-second delay on the shouter.

GOSSIP and CGOSSIP are variants of SHOUT (without the delay).  '.' is a
synonym for GOSSIP.

YELL sends a message to all awake players within your area.

Type a channel name by itself to turn it off.

<<20>>
```

</details>

### Step 445: `Helpmort: help EMOTE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (15 lines).

<details><summary>output</summary>

```text
EMOTE PMOTE POSE SOCIAL
Syntax: emote <action>
Syntax: pose

EMOTE is used to express emotions or actions.  Besides EMOTE, there are
several dozen built-in social commands, such as CACKLE, HUG, and THANK
(type socials or help socials for a listing).

PMOTE is similar to emote, but will substitute you and your for a target's
name (i.e. pmote bonks Alander will be read as bonks you by Alander, and
as bonks Alander by everyone else).

POSE produces a random message depending on your class and level.

<<20>>
```

</details>

### Step 446: `Helpmort: help SMOTE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 447: `Helpmort: help HOLD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (22 lines).

<details><summary>output</summary>

```text
HOLD REMOVE WEAR WIELD
Syntax: hold   <object>
Syntax: remove <object>
Syntax: wear   <object>
Syntax: wear   all
Syntax: wield  <object>

Three of these commands will take an object from your inventory and start using
it as equipment.  HOLD is for light sources, wands, and staves.  WEAR is for
armor.  WIELD is for weapons.

WEAR ALL will attempt to HOLD, WEAR, or WIELD each suitable item in your
inventory.

You may not be able to HOLD, WEAR, or WIELD an item if its alignment does not
match yours, if it is too heavy for you, or if you are not experienced enough
to use it properly.

REMOVE will take any object from your equipment and put it back into your
inventory.

<<20>>
```

</details>

### Step 448: `Helpmort: help BUG`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (9 lines).

<details><summary>output</summary>

```text
BUG TYPO
Syntax: bug <message>
Syntax: idea <message>
Syntax: typo <message>

These commands will take your message and record it into a file as feedback
to the mud implementors.

<<20>>
```

</details>

### Step 449: `Helpmort: help CREDITS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
CREDITS
Syntax: credits

This command shows the list of the original Diku Mud implementors.

<<20>>
```

</details>

### Step 450: `Helpmort: help AREAS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (24 lines).

<details><summary>output</summary>

```text
AREAS COMMANDS REPORT SCORE TIME
Syntax: areas
Syntax: commands
Syntax: report
Syntax: score
Syntax: time
Syntax: weather

AREAS shows you a list of areas in the game.

COMMANDS shows you all the commands in the game.

REPORT shows your current statistics to you and also announces them to other
players in the room.  SCORE shows much more detailed statistics to you only.
Your ability scores are shown as true value(current value), so for example
Str: 15(23) means you have a 15 strength from training, but a 23 strength
from other factors (spells or items).

TIME shows the game time, as well as the time the mud was last started,
and the current local time for the host computer.

WEATHER shows the current game weather.

<<20>>
```

</details>

### Step 451: `Helpmort: help WHO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (31 lines).

<details><summary>output</summary>

```text
Syntax: who
Syntax: who <level-range>
Syntax: who <class or race>
Syntax: who <clan name>
Syntax: who <class or race> <level-range> <clan name>

WHO shows the people currently in the game.  Some people may choose to
remain unseen and won't appear on the WHO

WHO without any arguments shows all of the (visible) people currently playing.

With arguments, WHO can show players of certain classes or levels.
For example:

who 10          lists all players of level 10 or above
who 15 20       lists all players between level 15 and 20
who cleric      lists all clerics playing
who immortal    lists all immortals playing
who cleric 1 5  lists all clerics between levels 1 and 5
who elf cleric  lists all elven clerics
who demise e m  lists all elven mages in Demise (hi Alander!)

Classes and races may be abbreviated.

============================================================

Syntax: whois <name>
The whois command identifies any user who matches the name given. For
example, 'whois a' shows all characters whose name begins with A.

<<20>>
```

</details>

### Step 452: `Helpmort: help WHOIS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (5 lines).

<details><summary>output</summary>

```text
Syntax: whois <name>
The whois command identifies any user who matches the name given. For
example, 'whois a' shows all characters whose name begins with A.

<<20>>
```

</details>

### Step 453: `Helpmort: help WHERE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (11 lines).

<details><summary>output</summary>

```text
WHERE
Syntax: where
Syntax: where <character>

WHERE without an argument tells you the location of visible players in the same
area as you are.

WHERE with an argument tells you the location of one character with that name
within your area, including monsters.

<<20>>
```

</details>

### Step 454: `Helpmort: help HELP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
HELP
Syntax: help
Syntax: help <keyword>

HELP without any arguments shows a one-page command summary.

HELP <keyword> shows a page of help on that keyword.  The keywords include
all the commands, spells, and skills listed in the game.

<<20>>
```

</details>

### Step 455: `Helpmort: help DESCRIPTION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (11 lines).

<details><summary>output</summary>

```text
DESCRIPTION DESC
Syntax: description <string>
Syntax: description + <string>
Syntax: description -

Sets your long description to the given string.  If the description string
starts with a '+', the part after the '+' is appended to your current
description, so that you can make multi-line descriptions. You can delete
lines by uses description -.

<<20>>
```

</details>

### Step 456: `Helpmort: help PASSWORD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (9 lines).

<details><summary>output</summary>

```text
PASSWORD
Syntax: password <old-password> <new-password>

PASSWORD changes your character's password.  The first argument must be
your old password.  The second argument is your new password.

The PASSWORD command is protected against being snooped or logged.

<<20>>
```

</details>

### Step 457: `Helpmort: help TITLE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (9 lines).

<details><summary>output</summary>

```text
TITLE
Syntax: title <string>

Sets your title to a given string.

The game supplies a title when your character is created and when you
advance a level.  You can use TITLE to set your title to something else.

<<20>>
```

</details>

### Step 458: `Helpmort: help WIMPY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (15 lines).

<details><summary>output</summary>

```text
WIMPY
Syntax: wimpy
Syntax: wimpy <number>

WIMPY sets your wimpy value.  When your character takes damage that reduces
your hit points below your wimpy value, you will automatically attempt to flee.
You will only flee if your character is not in a wait state -- i.e. has not
been using combat commands like cast, trip and bash, and has not been
tripped or bash by an enemy.

WIMPY with no argument sets your wimpy value to 20% of your maximum hit points.

Some monsters are wimpy.

<<20>>
```

</details>

### Step 459: `Helpmort: help OPEN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (16 lines).

<details><summary>output</summary>

```text
OPEN CLOSE LOCK UNLOCK PICK
Syntax: open   <object|direction>
Syntax: close  <object|direction>
Syntax: lock   <object|direction>
Syntax: unlock <object|direction>
Syntax: pick   <object|direction>

OPEN and CLOSE open and close an object or a door.

LOCK and UNLOCK lock and unlock a closed object or door.  You must have
the requisite key to LOCK or UNLOCK.

PICK can open a lock without having the key.  In order to PICK successfully,
you must practice the appropriate skill.

<<20>>
```

</details>

### Step 460: `Helpmort: help DRINK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (18 lines).

<details><summary>output</summary>

```text
DRINK EAT FILL POUR
Syntax: drink <object>
Syntax: eat   <object>
Syntax: fill  <object>
Syntax: pour  <object> out
Syntax: pour  <object> <object>
Syntax: pour  <object> <character>

When you are thirsty, DRINK something.

When you are hungry, EAT something.

FILL fills a drink container with water.

POUR transfers a liquid to a container, or empties one.
You can also pour from an object into something a character is holding.

<<20>>
```

</details>

### Step 461: `Helpmort: help BUY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (21 lines).

<details><summary>output</summary>

```text
BUY LIST SELL VALUE
Syntax: buy   <object>
Syntax: list
Syntax: sell  <object>
Syntax: value <object>

BUY buys an object from a shop keeper.
When multiple items of the same name are listed, type 'buy n.item', where n
is the position of the item in a list of that name.  So if there are two
swords, buy 2.sword will buy the second. If you want to buy multiples of
an item, use an * (buy 5*pie will buy 5 pies).  These can be combined into
(for example) buy 2*2.shield, as long as the * is first.

LIST lists the objects the shop keeper will sell you.
List <name> shows you only objects of that name.

SELL sells an object to a shop keeper.

VALUE asks the shop keeper how much he, she, or it will buy the item for.

<<20>>
```

</details>

### Step 462: `Helpmort: help SACRIFICE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
SACRIFICE
Syntax: sacrifice <object>

SACRIFICE offers an object to Mota, who may reward you.
The nature of the reward depends upon the type of object.

<<20>>
```

</details>

### Step 463: `Helpmort: help SCROLL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (19 lines).

<details><summary>output</summary>

```text
SCROLL
Syntax: scroll
Syntax: scroll <number>

This command changes the number of lines the mud sends you in a page (the
default is 24 lines).  Change this to a higher number for larger screen
sizes, or to 0 to disabling paging.

============================================================

Magical items require training to use properly.  If your character lacks the
necessary skill to use an item, he will fail, possibly destroying it.  The
item skills are as follows:

scrolls		The reading of magical scrolls and books (see 'help recite')
staves		The use of staves and similar devices (see 'help brandish')
wands		The use of wands and similar items (see 'help zap')

<<20>>
```

</details>

### Step 464: `Helpmort: help BRANDISH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (23 lines).

<details><summary>output</summary>

```text
BRANDISH QUAFF RECITE ZAP
Syntax: brandish
Syntax: quaff    <potion>
Syntax: recite   <scroll> <target>
Syntax: zap      <target>
Syntax: zap

BRANDISH brandishes a magical staff.  QUAFF quaffs a magical potion (as opposed
to DRINK, which drinks mundane liquids).  RECITE recites a magical scroll; the
<target> is optional, depending on the nature of the scroll.  ZAP zaps a
magical wand at a target.  If the target is not specified, and you are fighting
someone, then that character is used for a target.

You must HOLD a wand or a staff before using BRANDISH or ZAP.

All of these commands use up their objects.  Potions and scrolls have a single
charge.  Wands and staves have multiple charges.  When a magical object has no
more charges, it will be consumed.

These commands may require an item skill to be succesful, see the help entries
on the skills scrolls, staves, and wands for more information.

<<20>>
```

</details>

### Step 465: `Helpmort: help CONSIDER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
CONSIDER
Syntax: consider <character>

CONSIDER tells you what your chances are of killing a character.
Of course, it's only a rough estimate.

<<20>>
```

</details>

### Step 466: `Helpmort: help FOLLOW`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (23 lines).

<details><summary>output</summary>

```text
FOLLOW GROUP
Syntax: follow <character>
Syntax: group
Syntax: group <character>

FOLLOW starts you following another character.  To stop following anyone else,
just FOLLOW <yourself>.

GROUP <character> makes someone who is following you a member of your group.
Group members share experience points from kills and may use the GTELL and
SPLIT commands.  If anyone in your group is attacked, you will automatically
join the fight.

If the <character> is already a member of your group, then GROUP will
kick out the <character> from your group.  Characters can also leave your
group by using a FOLLOW command to stop following you.

GROUP with no argument shows statistics for each character in your group.

You may FOLLOW and GROUP only with characters who are within five levels of
your own.

<<20>>
```

</details>

### Step 467: `Helpmort: help VISIBLE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (5 lines).

<details><summary>output</summary>

```text
VISIBLE
VISIBLE cancels your hiding and sneaking, as well as any invisibility,
making you visible again.

<<20>>
```

</details>

### Step 468: `Helpmort: help QUIT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (23 lines).

<details><summary>output</summary>

```text
QUIT RENT SAVE
Syntax: QUIT
Syntax: RENT ... not!
Syntax: SAVE

SAVE saves your character and object.  The game saves your character every
15 minutes regardless, and is the preferred method of saving.  Typing save
will block all other command for about 20 seconds, so use it sparingly.
(90+ players all typing save every 30 seconds just generated too much lag)

Some objects, such as keys and potions, may not be saved.

QUIT leaves the game.  You may QUIT anywhere.  When you re-enter the game
you will be back in the same room.

QUIT automatically does a SAVE, so you can safely leave the game with just one
command.  Nevertheless it's a good idea to SAVE before QUIT.  If you get into
the habit of using QUIT without SAVE, and then you play some other mud that
doesn't save before quitting, you're going to regret it.

There is no RENT in this mud.  Just SAVE and QUIT whenever you want to leave.

<<20>>
```

</details>

### Step 469: `Helpmort: help RECALL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (17 lines).

<details><summary>output</summary>

```text
RECALL /
Syntax: RECALL

RECALL prays to Mota for miraculous transportation from where you are
back to the Temple of Midgaard.  '/' is a synonym for RECALL.

If you RECALL during combat, you will lose experience (more than for fleeing),
and you will have a chance of failing (again, more than for fleeing).  This
chance is based on your recall skill, although a 100% recall does not
insure success.

RECALL costs half of your movement points.

RECALL doesn't work in certain god-forsaken rooms.  Characters afflicted by a
curse may not recall at all.

<<20>>
```

</details>

### Step 470: `Helpmort: help SPLIT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (12 lines).

<details><summary>output</summary>

```text
Syntax: SPLIT <silver> <gold>

SPLIT splits some coins  between you and all the members of your
group who are in the same room as you.  It's customary to SPLIT
the loot after a kill.  The first argument is the amount of silver
the split (0 is acceptable), and the second gold (optional).
Examples:
split 30 	--> split 30 silver
split 20 50	--> split 20 silver, 50 gold
split  0 10	--> split 10 gold

<<20>>
```

</details>

### Step 471: `Helpmort: help STEAL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (19 lines).

<details><summary>output</summary>

```text
STEAL
Syntax: STEAL coins <character>
Syntax: STEAL <object> <character>

STEAL attempts to steal coins, or an object, from a character.

There are penalties for using STEAL on other players.

In order to STEAL successfully, you must practice the appropriate skill.

============================================================

Theft is the defining skill of the thief, and is only available to that class.
It allows items to be stolen from the inventory of monsters and characters,
and even from shops!  But beware, shop keepers gaurd their merchandise
carefully, and attempting to steal from a character earns you a THIEF flag
if you are caught (making you free game for killing).

<<20>>
```

</details>

### Step 472: `Helpmort: help PRACTICE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (17 lines).

<details><summary>output</summary>

```text
PRACTICE
Syntax: PRACTICE
Syntax: PRACTICE <skill|spell>

PRACTICE without an argument tells you your current ability level in all
the skills and spells available to you.  You can check this anywhere.

PRACTICE with an argument practice that skill or spell.  Your learning
percentage varies from 0% (unlearned) to a some maximum between 80% and 100%,
depending on your class.  You must be at a guild master to practice.

The higher your intelligence, the more you will learn at each practice
session.  The higher your wisdom, the more practice sessions you will
have each time you gain a level.  Unused sessions are saved until you
do use them.

<<20>>
```

</details>

### Step 473: `Helpmort: help TRAIN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (17 lines).

<details><summary>output</summary>

```text
TRAIN
Syntax: train <str int wis dex con hp mana>

TRAIN increases one of your attributes.  When you start the game, your
character has standard attributes based on your class, and several
initial training sessions.  You can increase your attributes by
using these sessions at a trainer (there are several in town).

It takes one training session to improve an attribute, or to increase
mana or hp by 10.  You receive one session per level.

The best attributes to train first are WIS and CON.  WIS gives you more
practice when you gain a level.  CON gives you more hit points.
In the long run, your character will be most powerful if you train
WIS and CON both to 18 before practising or training anything else.

<<20>>
```

</details>

### Step 474: `Helpmort: help ADVANCE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 475: `Helpmort: help TRUST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 476: `Helpmort: help ALLOW`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 477: `Helpmort: help REBOOT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 478: `Helpmort: help WIZLOCK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 479: `Helpmort: help DENY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 480: `Helpmort: help DISCONNECT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 481: `Helpmort: help FREEZE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 482: `Helpmort: help FORCE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 483: `Helpmort: help SOCKETS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 484: `Helpmort: help LOAD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 485: `Helpmort: help SET`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 486: `Helpmort: help STRING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 487: `Helpmort: help NOCHANNEL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 488: `Helpmort: help PARDON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 489: `Helpmort: help PURGE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 490: `Helpmort: help RESTORE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 491: `Helpmort: help SLAY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 492: `Helpmort: help TRANSFER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 493: `Helpmort: help AT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (15 lines).

<details><summary>output</summary>

```text
The attack spells are essentially powerful curses, fueled by divine energy
rather than magical power (like the combat spells are). They are less powerful
than the combat spells, but can still deal out a stinging blow.  Mages and
thieves cannot use this group.  The attack spell group consists of the
following spells:

demonfire	a powerful, but very evil, spell
dispel evil	torments evil foes
dispel good	calls down unholy power on good creatures
earthquake	brings the power of earth to bear against your foes
flamestrike	sends a column of flame from the heavens
heat metal	heats metal equipment to searing tempatures
ray of truth	sends forth a blinding ray of holy energy

<<20>>
```

</details>

### Step 494: `Helpmort: help ECHO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 495: `Helpmort: help GOTO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 496: `Helpmort: help HOLYLIGHT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 497: `Helpmort: help INCOGNITO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 498: `Helpmort: help MEMORY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 499: `Helpmort: help VNUM`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 500: `Helpmort: help STAT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 501: `Helpmort: help MWHERE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 502: `Helpmort: help PEACE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 503: `Helpmort: help POOFIN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 504: `Helpmort: help PROTECT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (27 lines).

<details><summary>output</summary>

```text
The protective spells are used to shield against harm, whether from spells or
physical attack.  They range from the weak armor spell to the sought-after
sanctuary charm.  Also included in this group are several spells for dispeling
hostile magics. Any class may use this group, which consists of the following
spells:

armor		provides the target with an extra layer of defense
cancellation	a powerful dispel, used for removing spells from friends
dispel magic	removes spells from enemies, not as effective as cancel
fireproof	shields items from the harmful effects of fire and acid
protection evil	provides defense from the attacks of evil creatures
protection good protects from the attacks of good beings
sanctuary	reduces all damage taken by the recipient by half
shield		puts a shimmering shield between you and your enemies
stoneskin	turns skin hard as stone, providing a huge armor boost

============================================================

Syntax: cast 'protection evil' <target>
	cast 'protection good' <target>

The protection spells reduce damage taken from attackers of the appropriate
ethos, and improve saving throws against all forms of magic. They may not
be cast on others, and one person cannot carry both defenses at the same
time.

<<20>>
```

</details>

### Step 505: `Helpmort: help LOG`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 506: `Helpmort: help SWITCH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 507: `Helpmort: help IMMTALK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 508: `Helpmort: help WIZNET`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 509: `Helpmort: help WIZHELP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 510: `Helpmort: help ARMOR`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
ARMOR
Syntax: cast armor <character>

This spell decreases (improves) the armor class of the target character
by 20 points.

<<20>>
```

</details>

### Step 511: `Helpmort: help BLESS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
BLESS
Syntax: cast bless <character>
Syntax: cast bless <object>

This spell improves the to-hit roll and saving throw versus spell of the
target character by 1 for every 8 levels of the caster. It may also be
cast on an object to temporarily bless it (blessed weapons, for example,
are more effective against demonic beings).

<<20>>
```

</details>

### Step 512: `Helpmort: help BLINDNESS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
BLINDNESS
Syntax: cast blindness <victim>

This spell renders the target character blind.

<<20>>
```

</details>

### Step 513: `Helpmort: help ACID BLAST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BLAST' 'BURNING HANDS' 'COLOUR SPRAY' FIREBALL 'LIGHTNING BOLT'
  'MAGIC MISSILE' 'SHOCKING GRASP'
Syntax: cast 'acid blast'     <victim>
Syntax: cast 'burning hands'  <victim>
Syntax: cast 'colour spray'   <victim>
Syntax: cast 'fireball'       <victim>
Syntax: cast 'lightning bolt' <victim>
Syntax: cast 'magic missile'  <victim>
Syntax: cast 'shocking grasp' <victim>

These spells inflict damage on the victim.  The higher-level spells do
more damage.

<<20>>
```

</details>

### Step 514: `Helpmort: help CALL LIGHTNING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
'CALL LIGHTNING'
Syntax: cast 'call lightning'

This spell works only out of doors, and only when the weather is bad.
It calls down lightning bolts from Mota.

<<20>>
```

</details>

### Step 515: `Helpmort: help CAUSE LIGHT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
'CAUSE LIGHT' 'CAUSE SERIOUS' 'CAUSE CRITICAL' HARM
Syntax: cast 'cause light'    <victim>
Syntax: cast 'cause serious'  <victim>
Syntax: cast 'cause critical' <victim>
Syntax: cast harm             <victim>

These spells inflict damage on the victim.  The higher-level spells do
more damage.

<<20>>
```

</details>

### Step 516: `Helpmort: help CHANGE SEX`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 517: `Helpmort: help CHARM PERSON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
'CHARM PERSON'
Syntax: cast 'charm person' <victim>

This spell, if successful, causes the victim to follow you and to take orders
from you.  Use ORDER to order your charmed followers.

You are responsible for the actions of your followers.  Conversely, other
people who attack your followers will be penalized as if they attacked you.

<<20>>
```

</details>

### Step 518: `Helpmort: help CHILL TOUCH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
'CHILL TOUCH'
Syntax: cast 'chill touch' <victim>

This spell inflicts damage on the victim and also reduces the victim's
strength by one.

<<20>>
```

</details>

### Step 519: `Helpmort: help CONTINUAL LIGHT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (9 lines).

<details><summary>output</summary>

```text
'CONTINUAL LIGHT'
Syntax: cast 'continual light'
Syntax: cast 'continual light' <object>

This spell creates a ball of light, which you can hold as a light source.
The ball of light will last indefinitely. It may also be used on an object
to give it an enchanted glow.

<<20>>
```

</details>

### Step 520: `Helpmort: help CONTROL WEATHER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
'CONTROL WEATHER'
Syntax: cast 'control weather' better
Syntax: cast 'control weather' worse

This spell makes the weather either better or worse.

<<20>>
```

</details>

### Step 521: `Helpmort: help CREATE FOOD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
'CREATE FOOD'
Syntax: cast 'create food'

This spell creates a Magic Mushroom, which you or anyone else can eat.

<<20>>
```

</details>

### Step 522: `Helpmort: help CREATE SPRING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
'CREATE SPRING'
Syntax: cast 'create spring'

This spell brings forth a magical spring from the ground, which has the
same properties as a fountain.

<<20>>
```

</details>

### Step 523: `Helpmort: help CREATE WATER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
'CREATE WATER'
Syntax: cast 'create water' <drink-container>

This spell replenishes a drink container with water.

<<20>>
```

</details>

### Step 524: `Helpmort: help CURE BLINDNESS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
'CURE BLINDNESS'
Syntax: cast 'cure blindness' <character>

This spell cures blindness in one so unfortunate.

<<20>>
```

</details>

### Step 525: `Helpmort: help CURE POISON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
'CURE POISON'
Syntax: cast 'cure poison' <character>

This spell cures poison in one so unfortunate.

<<20>>
```

</details>

### Step 526: `Helpmort: help CURE LIGHT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (12 lines).

<details><summary>output</summary>

```text
'CURE LIGHT' 'CURE SERIOUS' 'CURE CRITICAL' HEAL
Syntax: cast 'cure light'    <character>
Syntax: cast 'cure serious'  <character>
Syntax: cast 'cure critical' <character>
Syntax: cast 'heal'          <character>

These spells cure damage on the target character.  The higher-level spells
heal more damage.

(see 'help healer' for details on the heal command)

<<20>>
```

</details>

### Step 527: `Helpmort: help CURSE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
CURSE
Syntax: cast 'curse' <character>

This spell reduces the character's to-hit roll and save versus spells.
It also renders the character unclean in the eyes of Mota and
unable to RECALL. Curse may be used to fill equipment with evil power,
allowing (for example) weapons to do more damage to particularly holy
opponents.

<<20>>
```

</details>

### Step 528: `Helpmort: help DETECT EVIL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
'DETECT EVIL'
Syntax: cast 'detect evil'

This spell enables the caster to detect evil characters, which will
reveal a characteristic red aura.

<<20>>
```

</details>

### Step 529: `Helpmort: help DETECT HIDDEN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
'DETECT HIDDEN'
Syntax: cast 'detect hidden'

This spell enables the caster to detect hidden creatures.

<<20>>
```

</details>

### Step 530: `Helpmort: help DETECT INVIS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
'DETECT INVIS'
Syntax: cast 'detect invis'

This spell enables the caster to detect invisible objects and characters.

<<20>>
```

</details>

### Step 531: `Helpmort: help DETECT MAGIC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
'DETECT MAGIC'
Syntax: cast 'detect magic'

This spell enables the caster to detect magical objects.

<<20>>
```

</details>

### Step 532: `Helpmort: help DETECT POISON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
'DETECT POISON'
Syntax: cast 'detect poison' <object>

This spell detects the presence of poison in food or drink.

<<20>>
```

</details>

### Step 533: `Helpmort: help DISPEL EVIL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
'DISPEL EVIL'
Syntax: cast 'dispel evil' <victim>

This spell invokes the wrath of Mota on an evil victim. It can be very
dangerous for casters who are not pure of heart.

<<20>>
```

</details>

### Step 534: `Helpmort: help DISPEL MAGIC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (15 lines).

<details><summary>output</summary>

```text
'DISPEL MAGIC' CANCELLATION
Syntax: cast 'dispel magic' <character>
        cast 'cancellation' <characte>

Both of these spells remove magical effects from the target.  Dispel magic
has a reduced chance of working, and is considering an attack spell.
Cancellation can only be used on allies, but is much more effective and does
not provoke attack.  Unfortunately, the spells do not discriminate between
harmful and benign spells.

The chance of dispelling is based on the level of the spell. Permanent spells
(such as mobile sanctuary) are much harder to remove.  Not all spells may
be dispelled, notable examples are poison and plague.

<<20>>
```

</details>

### Step 535: `Helpmort: help EARTHQUAKE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
EARTHQUAKE
Syntax: cast 'earthquake'

This spell inflicts damage on every enemy character in the room.
Beware that other characters who are not yet fighting may attack
you as a result!

<<20>>
```

</details>

### Step 536: `Helpmort: help ENCHANT WEAPON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
'ENCHANT WEAPON'
Syntax: cast 'enchant weapon' <weapon>

This spell magically enchants a weapon, increasing its to-hit and to-dam
bonuses by one or two points.  Multiple enchants may be cast, but as the
weapon grows more and more powerful, it is more likely to be drained or
destroyed by the magic.  Also, every successful enchant increases the level
of the weapon by one...and there is no turning back.

<<20>>
```

</details>

### Step 537: `Helpmort: help ENCHANT ARMOR`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
The enchant armor spell imbues armor with powerful protective magics. It is
not nearly as reliable as enchant weapon, being far more prone to destructive
effects.  Each succesful enchant increases the plus of the armor by 1 or 2
points, and raises its level by one.

<<20>>
```

</details>

### Step 538: `Helpmort: help ENERGY DRAIN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
'ENERGY DRAIN'
Syntax: cast 'energy drain' <victim>

This spell saps the experience points, mana, and movement points of its
target.

<<20>>
```

</details>

### Step 539: `Helpmort: help FAERIE FIRE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
'FAERIE FIRE'
Syntax: cast 'faerie fire' <victim>

This spell increases (makes worse) the armor class of its victim.  For each
level of the caster, the victim's armor class is increased by two points.

<<20>>
```

</details>

### Step 540: `Helpmort: help FAERIE FOG`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
'FAERIE FOG'
Syntax: cast 'faerie fog'

This spell reveals all manner of invisible, hidden, and sneaking creatures in
the same room as you.

<<20>>
```

</details>

### Step 541: `Helpmort: help FLAMESTRIKE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
FLAMESTRIKE
Syntax: cast 'flamestrike' <victim>

This spell inflicts damage on the victim.

<<20>>
```

</details>

### Step 542: `Helpmort: help FLY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
FLY
Syntax: cast 'fly' <character>

This spell enables the target character to fly.

<<20>>
```

</details>

### Step 543: `Helpmort: help IDENTIFY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
IDENTIFY
Syntax: cast identify <object>

This spell reveals information about the object.

<<20>>
```

</details>

### Step 544: `Helpmort: help INFRAVISION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
INFRAVISION
Syntax: cast infravision <character>

This spell enables the target character to see warm-blooded creatures even
while in the dark, and exits of a room as well.

<<20>>
```

</details>

### Step 545: `Helpmort: help INVIS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (13 lines).

<details><summary>output</summary>

```text
INVIS 'MASS INVIS' INVISIBLITY
Syntax: cast 'invisibility' <character>
Syntax: cast 'invisibility' <object>
Syntax: cast 'mass invis'

The INVIS spell makes the target character invisible.  Invisible characters
will become visible when they attack. It may also be cast on an object
to render the object invisible.

The MASS INVIS spell makes all characters in the caster's group invisible,
including the caster.

<<20>>
```

</details>

### Step 546: `Helpmort: help KNOW ALIGNMENT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
'KNOW ALIGNMENT'
Syntax: cast 'know alignment' <character>

This spell reveals the alignment of the target character.

<<20>>
```

</details>

### Step 547: `Helpmort: help LOCATE OBJECT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
'LOCATE OBJECT'
Syntax: cast 'locate object' <name>

This spell reveals the location of all objects with the given name.

<<20>>
```

</details>

### Step 548: `Helpmort: help PASS DOOR`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
'PASS DOOR'
Syntax: cast 'pass door'

This spell enables the caster to pass through closed doors.

<<20>>
```

</details>

### Step 549: `Helpmort: help POISON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
POISON
Syntax: cast poison <victim>
Syntax: cast poison <object>

This spell reduces the strength of the victim by two, as well as reducing the
victim's regeneration rate. It may also be used to poison food, drink, or
a weapon in a fashion similar to envenom ('help envenom'), but with
drastically reduced effectiveness.

<<20>>
```

</details>

### Step 550: `Helpmort: help SANCTUARY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
SANCTUARY
Syntax: cast sanctuary  <character>

The SANCTUARY spell reduces the damage taken by the character from any attack
by one half.

<<20>>
```

</details>

### Step 551: `Helpmort: help REFRESH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
REFRESH
Syntax: cast refresh <character>

This spell refreshes the movement points of a character who is out of movement
points.

<<20>>
```

</details>

### Step 552: `Helpmort: help REMOVE CURSE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (9 lines).

<details><summary>output</summary>

```text
'REMOVE CURSE'
Syntax: cast 'remove curse' <character>
Syntax: cast 'remove curse' <object>

This spell removes a curse from a character, and might possibly uncurse
a cursed object.  It may also be targeted on an object in the caster's
inventory, in which case it's chance of success is significantly higher.

<<20>>
```

</details>

### Step 553: `Helpmort: help SHIELD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (17 lines).

<details><summary>output</summary>

```text
SHIELD 'STONE SKIN'
Syntax: cast shield
Syntax: cast 'stone skin'

These spells protect the caster by decreasing (improving) the caster's armor
class.  SHIELD provides 20 points of armor.  STONE SKIN provides 40 points of
armor.

============================================================

Shield block is a rather fancy name for the art of parrying with a shield.
Characters with no shield block skill will not be able to defend themselves
well with a shield.  All classes may learn shield block, but only warriors and
clerics are good at it.  Beware, flails ignore shield blocking attempts, and
whips have an easier time getting around them.  Axes may split shields in two.

<<20>>
```

</details>

### Step 554: `Helpmort: help SLEEP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (22 lines).

<details><summary>output</summary>

```text
REST SLEEP STAND WAKE
Syntax: rest
Syntax: sleep
Syntax: stand
Syntax: wake

These commands change your position.  When you REST or SLEEP, you
regenerate hit points, mana points, and movement points faster.
However, you are more vulnerable to attack, and if you SLEEP,
you won't hear many things happen.

Use STAND or WAKE to come back to a standing position.  You can
also WAKE other sleeping characters.

============================================================

SLEEP
Syntax: cast sleep <victim>

This spell puts its victim to sleep.

<<20>>
```

</details>

### Step 555: `Helpmort: help SUMMON`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
SUMMON
Syntax: cast summon <character>

This spell summons a character from anywhere else in the world into your room.
Characters who are fighting may not be summoned.

<<20>>
```

</details>

### Step 556: `Helpmort: help TELEPORT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
TELEPORT
Syntax: cast <teleport>

This spell takes you from your current location to a random location somewhere
in the world.

<<20>>
```

</details>

### Step 557: `Helpmort: help VENTRILOQUATE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
VENTRILOQUATE
Syntax: cast ventriloquate <speaker> <message>

This spell throws your voice, making it appear that some other object or
character in the room is saying your message.  Victims who make their saving
throw will know that someone is using ventriloquism, but not who.  Victims who
fail their saving throw will think that the object or character really did say
your message.

<<20>>
```

</details>

### Step 558: `Helpmort: help WEAKEN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
WEAKEN
Syntax: cast weaken <victim>

This spell reduces the strength of the victim by two points.

<<20>>
```

</details>

### Step 559: `Helpmort: help WORD OF RECALL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
'WORD OF RECALL'
Syntax: cast 'word of recall'

This spell duplicates the built-in RECALL ability.  It is provided solely for
Merc-based muds which wish to eliminate the built-in ability while still
providing the spell.

<<20>>
```

</details>

### Step 560: `Helpmort: help ACID BREATH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (14 lines).

<details><summary>output</summary>

```text
'ACID BREATH' 'FIRE BREATH' 'FROST BREATH' 'GAS BREATH' 'LIGHTNING BREATH'
Syntax: cast 'acid breath'      <victim>
Syntax: cast 'fire breath'      <victim>
Syntax: cast 'frost breath'     <victim>
Syntax: cast 'gas breath'
Syntax: cast 'lightning breath' <victim>

These spells are for the use of dragons.  Acid, fire, frost, and lightning
damage one victim, whereas gas damages every PC in the room.  Fire and
frost can break objects, and acid can damage armor.

High level mages may learn and cast these spells as well.

<<20>>
```

</details>

### Step 561: `Helpmort: help NEWBIE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
Ah! Another mortal, seeking adventure.  You should go through mudschool first,
to gain experience to face the trials outside.  Be sure to practice a weapon
in the guild room, or your stay with us shall be very short indeed.  Type
'equipment' to see what your are wielding, 'spells' to see your spells,
'skills' to see your skills, and 'commands' for a list of commands. Help is
available on most commands and abilities.

Please type 'help rules' to see the Rules of ROM.

<<20>>
```

</details>

### Step 562: `Helpmort: help LAG`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (23 lines).

<details><summary>output</summary>

```text
Twas dial-up, and the failing mudders did toil and struggle in the fray
All checksummed were the compressed files
And the man pages, outdate
Beware the Internet my son,
The noise that hangs, the lag that kills
Beware the Usenet news, and shun the frivolous mud with frills
So took his his mudding client in hand
Longtime the virtual foe he sought
So rested he by the T1s three and paused a while in swap
And as in disk-drive swap he stayed,
The Internet, with lags of fame
Came packetwise through the T1 line
And error-checked as it came
One two one two and through and through, the mudding client went kill -9
He left it dead and with it's core he went a tracing back
And hath thou slain the Internet?
Come to my arms my disk-based bot!
Oh lag-free day, callooh callay, he chortled in his joy
Twas dial-up, and the failing mudders did toil and struggle in the fray
All checksummed were the compressed files
And the man pages, outdate.

<<20>>
```

</details>

### Step 563: `Helpmort: help WIZLIST`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (52 lines).

<details><summary>output</summary>

```text

        ________            *********************           ________
      /+_+_+_+_+_\          ** The Gods of ROM **         /+_+_+_+_+_\
      \__________/          *********************         \__________/
        |::XXXX|                                            |::XXXX|
        |X::XXX|              Implementors [60]             |X::XXX|
        |XX::XX|              *****************             |XX::XX|
        |XXX::X|     				            |XXX::X|
        |XXXX::|                                            |XXXX::|
        |::XXXX|                                            |::XXXX|
        |X::XXX|                Creators [59]               |X::XXX|
        |XX::XX|                *************               |XX::XX|
        |XXXX::|         			            |XXXX::|
        |::XXXX|                                            |::XXXX|
/<<>>\/<<>>\/<<>>\/<<>>\                            /<<>>\/<<>>\/<<>>\/<<>>\
\<<>>/\<<>>/\<<>>/\<<>>/      Supremacies [58]      \<<>>/\<<>>/\<<>>/\<<>>/
       |.  /  . |             ****************             |.  /  . |
       | .//\.  |            		                   | .//\.  |
       |.  /  . |            		                   |.  /  . |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               Deities [57]               |.  /  . |
       | .//\.  |               ************               | .//\.  |
       |.  /  . |           		      	           |.  /  . |
       | .//\.  |                                          | .//\.  |
       | .//\.  |                Gods [56]                 | .//\.  |
       |.  /  . |                *********                 |.  /  . |
       | .//\.  |              	                           | .//\.  |
       | .//\.  |                                          | .//\.  |
       |.  /\ . |              Immortals [55]              |.  /  . |
       | .//\.  |              **************              | .//\.  |
       |.  /  . |              		                   |.  /  . |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               DemiGods [54]              |.  /  . |
       | .//\.  |               *************              | .//\.  |
       |.  /\ . |                  	  	           |.  /  . |
       |.  /  . |                                          |.  /  . |
       | .//\.  |               Angels [53]                | .//\.  |
       |.  /  . |               ***********                |.  /  . |
       |.  /  . |             	   	                   |.  /  . |
       | .//\.  |             		                   | .//\.  |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               Avatars [52]               |.  /  . |
       | .//\.  |               ************               | .//\.  |
       |.  /  . |                 	                   |.  /  . |
       |.  /  . |                  	                   |.  /  . |
        \ //\. /                                            \ //\. /
         \ /. /                                              \ /. /
          \ //                                                \ //
           \/                                                  \/
-By Liralen

<<20>>
```

</details>

### Step 564: `Helpmort: help ROM`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (79 lines).

<details><summary>output</summary>

```text
ROM started in early February 1993, using Merc 1.0 code. In July of 1993,
ROM II was started, eventually replacing the original ROM.  ROM was up for
a little over a year, after which the code (version 2.3) was released,
and various other ROM muds were started, including Rivers of Mud under
a new management (Zump's ROM), at rom.org 9000.

Alander's current project is Athen, the sequel to the ROM code. It can
be found on Rehobaom's Legacy, at hypercube.org 9000.

The following people contributed to the ROM flavor of the merc base code:

Socials --
    Kelsey and Liralen

New, Improved Valhalla --
    Liralen

Puff's new special proc and improved poofin/poofout code --
    Seth

Maps and map shop --
    Ezra, Regnan (Olympus)

Nirvana zone --
    Forstall (mobiles rewritten by Alander)

Mob Factory --
    Pinkfloyd (originally written for ROM, mobiles rewritten by Alander)

Geographically correct Midgaard (tm) --
    Alander

Ideas and playtesting --
    Thousands of dedicated mudders around the world

The New Thalos area was donated by Onivel of Jedi, who was also the originator
of the ASCII flags used in the zone files

Beta testing --
    Ken Blosser, Doug Araya, and Sherene Neil all helped with bugs reports
    and suggestions, saving a lot of headaches

Bug reports --
    Thanks to Shad Muegge, Jerome Despret, Phoenix, Will Hongach,
    Erwin S. Andreasen, Adam Debus and especially Gary Turkington
    (author of the ROM FAQ) for help spotting bugs

ROM 2.4 was developed during my time with Moosehead mud, and the release
shares many of the features I wrote while I was there.  Additional code
was written by Seth Scott (the new poofin/poofout), and many contributions
and ideas from the Merc list were used.  Portions of Rusty's work on
Moosehead also remain.

The new features of 2.4 were largely produced in bull sessions with
Gabrielle Taylor and Brian Moore, without whom this release wouldn't
have happened.  In particular, the new privacy code, furniture, and
wiznet are the results of Gabrielle's ideas.

Changes to the standard diku mob and object format, as well as the changes
to Merc 2.1 source code, were done by Alander over many a late night of
hair-pulling. Hope you enjoy it.

(my apologies if anyone was forgotten in this list)

============================================================

The basic skills:

Every character starts with two skill groups, one for their class and a default
set that all characters receive.  The default skills are:

recall  	essential escape skill (see help recall)
scrolls		reading of scrolls and other magical volumes
staves		use of magical staves
wands		use of magical wands

for class defaults, check the classes themselves.

<<20>>
```

</details>

### Step 565: `Helpmort: help IMMORTAL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (22 lines).

<details><summary>output</summary>

```text
'Immortal' (often, simply, 'immort') refers to players who have reached
the highest attainable levels in the game.  Here, anyone of level 52
or higher is an 'immortal.'  Immortals are capable of exceeding the
usual game rules, in more drastic and pervasive ways as levels increase;
examples range from teleportation and invisibility to mortal sight to
creation of objects, removal of a player's privileges (channels,
ability to move, or even ability to log in), and ability to promote
players to immortality.

Since immortals can wreak havoc with game balance, they are (ideally)
a carefully-chosen and policed group.  An absolute rule of immortal
behavior is that no immortal can aid or assist any player without
explicit permission from the higher ranks; in other words, please
don't ask an immortal to help you kill a mob, gather EQ, etc, or
you'll likely be either politely or rudely refused, or referred to
this file.

The duties of immortals, and even the very reasons for their existence,
are topics of continual and heated debate in various MUD forums, and are
fraught with misconceptions, poor examples, and outrageous hypocrisies. :)

<<20>>
```

</details>

### Step 566: `Helpmort: help SOCIALS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (40 lines).

<details><summary>output</summary>

```text
This is a complete list of socials for this MUD:
Compiled originally by: Sara
accuse       adjust      air          apologize     applaud     babble
bark         bcatch      beckon       beer          bearhug     beg
bird         bkiss       bleed        blink         blush       boast
boggle       bonk        bounce       bow           brb         burp
cackle       caress      charge       cheer         chuckle     clap
claw         collapse    comfort      comb          cough       cover
cower        cringe      criticize    cry           cuddle      curse
curtsey      dance       daydream     drool         duck        embrace
explode      eyebrow     faint        fart          flare       flash
flex         flinch      flip         flirt         flutter     fondle
french       frown       fume         gasp          giggle      glare
goose        grimace     grin         groan         grope       grovel
growl        grumble     hand         head          hiccup      highfive
hop          howl        hug          hush          ignore      innocent
insane       judge       kiss         knee          laugh       lick
love         lust        massage      meditate      moan        moon
mosh         mutter      nibble       nod           nudge       nuzzle
pant         passout     pat          peck          pie         pinch
pissed       plead       point        poke          ponder      pout
pray         propose     puke         punch         purr        ramble
raspberry    rofl        roll         rub           ruffle      run
scratch      scream      serenade     shake         shiver      shrug
sigh         sing        slap         slobber       smile       smirk
snap         snarl       sneeze       snicker       sniff       snore
snort        snowball    snuggle      sob           spam        spank
spit         squeal      squeeze      squirm        stare       stretch
strip        stroke      strut        sulk          swoon       tackle
tease        thank       threaten     tickle        tip         tongue
twiddle      type        undress      view          wave        whine
whistle      wiggle      wince        wink          wonder      worry
worship      yawn        yeehaw       yodel         rose	laces
tank	     starve	 aargh	      homework	    puff	differ
yae	     lightbulb   voodoo       ogg	    confused	beam
bite	     discodance  scuff        whap	    lag		chortle
zerbert      twitch


<<20>>
```

</details>

### Step 567: `Helpmort: help MERC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (24 lines).

<details><summary>output</summary>

```text
This mud is based on Merc 2.1, created by Furey, Hatchet, and Kahn.
Merc 2.1 is available as Merc_21.tar.gz from ftp.tcp.com and
ftp.math.okstate.edu.
E-mail to 'majordomo@webnexus.com' to join the merc mailing list.

Thanks to ...
  ... Diku Mud for starting it all.
  ... The Free Software Foundation and DJ Delorie for kick-ass tools.
  ... Copper Mud and Alfa Mud for releasing their code and worlds.
  ... Aod of Generic for ... well, everything.  You're a hoopy frood, Aod.
  ... Alander for many ideas and contributions.
  ... John Brothers of Silly for permission to use Silly code and worlds.
  ... Zrin for administering the mailing list.
  ... Abaddon for proofreading our comm.c.
  ... Hind, Quin, Vic, Diavolo, Oleg, Trienne, and others for porting help.
  ... Diavolo, Grodyn, Morgenes, and others for code and bug fixes.
  ... Raff, Doctor, VampLestat, Nirrad, Tyrst, PinkF, Chris, Glop for worlds.
  ... the players and imps of Mud Dome, Final Mud, Mud Lite, Vego Mud, Rivers
      of Mud, Ruhr Mud, and Mystic Realms for bug reports, ideas, new code,
      and hours of enjoyment.

Also see "help ROM" for information about the Rivers of Mud code base.

<<20>>
```

</details>

### Step 568: `Helpmort: help MAP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Thanks to Ezra for drawing the originals of several maps on ROM.

<<20>>
```

</details>

### Step 569: `Helpmort: help GREETING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (12 lines).

<details><summary>output</summary>

```text

THIS IS A MUD BASED ON.....

                                ROM Version 2.4 beta

               Original DikuMUD by Hans Staerfeldt, Katja Nyboe,
               Tom Madsen, Michael Seifert, and Sebastian Hammer
               Based on MERC 2.1 code by Hatchet, Furey, and Kahn
               ROM 2.4 copyright (c) 1993-1998 Russ Taylor

By what name do you wish to be known?
<<20>>
```

</details>

### Step 570: `Helpmort: help MOTD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

<<20>>
```

</details>

### Step 571: `Helpmort: help IMOTD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 572: `Helpmort: help JOBS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 573: `Helpmort: help PKILL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
Player killing and player stealing are allowed to all clan members
(including loners), provided the victim is is within 8 levels of the
character and is also in a clan.  This will flag you as a "killer" or
"thief", allowing any character to attack, and also provoking action
from the city guard.

<<20>>
```

</details>

### Step 574: `Helpmort: help COMMANDMENTS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 575: `Helpmort: help RULES`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (25 lines).

<details><summary>output</summary>

```text
These are the rules of ROM.  For other matters, use common sense.

* Limited player stealing or player killing.

* Your presence here is a privilege not a right. Obey any orders from gods, and
  you will be fine.  Deletion does not require a reason, appeals are to be sent
  to the implementors.

* Sitting around idle with a client is hazardous to your health. If we catch
  you doing it, you will lose half your playing time.

* No multiple logins, multiple playing, or helping your own characters with
  other characters you own -- by any arrangment.

* No kill stealing.  This means you cannot attack a mob someone else is
  fighting, unless they ask you to. Also avoid attacking fleeing mobs.

* Cheating will not be tolerated.  This includes accepting favors from gods
  and exploiting bugs. If you find a bug, report it, then do not use it.

* Changes to these rules are at the discretion of the immortals, and may be
done without warning, notice, or even evidence of sanity. Walk softly,
and carry a black stick.

<<20>>
```

</details>

### Step 576: `Helpmort: help SUICIDE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
SUICIDE DELETE
Use the delete command to erase unwanted characters, so the name will be
available for use.  This command must be typed twice to delete a character,
and you cannot be forced to delete.  Typing delete with an argument will
return your character to 'safe' status if you change your mind after the
first delete.

<<20>>
```

</details>

### Step 577: `Helpmort: help HEALER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
HEALER
The healer decided to grab a quick buck, and now charges for his heals.  Some
services are still free to players of level 10 or below, however.  To see
a full listing of the healer's services, type 'heal' at his residence. To
receive healing, bring plenty of money, and type 'heal <spell>'.

<<20>>
```

</details>

### Step 578: `Helpmort: help GAIN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (13 lines).

<details><summary>output</summary>

```text
The gain command is used to learn new skills, once the proper trainer has
been found. (Check New Thalos) The following options can be used with gain:

gain list:    list all groups and skills that can be learned
gain points:  lower your creation points by 1 (costs two sessions)
gain <name>:  add a skill or skill group, at the listed cost
gain convert: turns 10 practices into one training session

Gain uses training sessions, not practices. (see 'help train')
Gained skills and groups do NOT increase your experience per level or total
number of creation points.

<<20>>
```

</details>

### Step 579: `Helpmort: help CLONE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 580: `Helpmort: help SKILLS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
SKILLS SPELLS
The skills and spells commands are used to display your character's list
of available skills (or spells, as the case may be).  They are listed in
order of level, with mana cost (for spells) or percentage (for skills)
listed where applicable.

<<20>>
```

</details>

### Step 581: `Helpmort: help OUTFIT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
OUTFIT
The outfit command, usable by levels 5 and below, equips your character with
a new set of sub issue gear (banner, weapon, helmet, shield, and vest),
courtesy of the Mayor's warehouses.  Only empty equipment slots are affected.

<<20>>
```

</details>

### Step 582: `Helpmort: help AUTO`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (15 lines).

<details><summary>output</summary>

```text
AUTO AUTOLIST AUTOLOOT AUTOGOLD AUTOSAC AUTOEXIT AUTOASSIST AUTOSPLIT
ROM uses varies automatic actions, to ease the boredom of always splitting
gold and sacrificing corpses.  The commands are as follows:

autolist  : list all automatic actions
autoloot  : take all equipment from dead mobiles
autogold  : take all gold from dead mobiles
autosac	  : sacrifice dead monsters (if autoloot is on, only empty corpes)
autoexit  : display room exits upon entering a room
autosplit : split up spoils from combat among your group members
autoassit : makes you help group members in combat

Typing a command sets the action , typing it again removes it.

<<20>>
```

</details>

### Step 583: `Helpmort: help CLAN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (17 lines).

<details><summary>output</summary>

```text
A Clan is a collection of players, united to  follow and further
a common cause.   Each clan has rules and  regulations, to find out
more about clans and their 'beliefs' type "help <clan name>".  Only
Clan  members can kill or steal from other players.  To join a Clan
you  must be level 5 or above and level 25 or below.   Speak to the
Clan Leader about joining.  If you go Loner before level 25 you may
join a Clan later.
   Joining  a  Clan is a dangerous step.   Many adventurers live to
kill and torture others and chances are that your paths will cross.
Remember, attacking or killing fellow clan members *IS* illegal except to
mutiny your Clan leader.
   Existing  Clans may buy  special rooms and  mobiles by acquiring
diamonds as payment.   To see room prices, type "help prices".  New
Clans  may be formed by  petitioning the immortals.   Please  remember that
their word is final on all matters not covered by this help.

<<20>>
```

</details>

### Step 584: `Helpmort: help PRICES`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
New Clan Hall Rooms cost 50 diamonds.
Boosting the mana or healing gains for a room costs 250 diamonds.
Both in the same room costs double.
Making the Healer or Store prices lower costs 1,000 diamonds.

<<20>>
```

</details>

### Step 585: `Helpmort: help COUNT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (5 lines).

<details><summary>output</summary>

```text
The count command displays the number of people (that you can see) logged
into the mud.  It also displays the highest number observed that day, if
it is higher.

<<20>>
```

</details>

### Step 586: `Helpmort: help GATE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (11 lines).

<details><summary>output</summary>

```text
The gate spell is a powerful transportation magic that opens up a portal
between your character and another person or creature somewhere else in the
world.  This portal will transport you and any pet you might have, but not
other members of your group.  Monsters recieve a save against gate, and
monster or players more than 3 levels higher than you can not be gated to at
all.  God rooms, private rooms, and no recall rooms cannot be gated to, and
no recall rooms cannot be gated out of.  Finally, any god or hero is also
immune to gate, as well as in player who has no summon set.  Clan members
may not be gated to except by their fellow Clan members.

<<20>>
```

</details>

### Step 587: `Helpmort: help AFFECTS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
This command is used to show all the spells affecting your character. At
low levels, only the spell name will be displayed, at higher levels the
effects and duration of the spell will also be shown.  Spell effects
are no longer shown on score (this can be changed by using 'show' command).

<<20>>
```

</details>

### Step 588: `Helpmort: help RACE HELP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (13 lines).

<details><summary>output</summary>

```text
ROM has the following races for player characters:
  Human  the standard race
  Dwarf  good warriors and priests, cost 8 creation points
  Elf    good thieves and mages, cost 5 creation points
  Giant  huge, tough warriors, cost 6 creation points

Different races have different starting statistics, and also different
stat maximums for magic items and training.

Creation points increase the amount of experience it takes to gain a level.
For more information, see the help files for each race (i.e. 'help dwarf')

<<20>>
```

</details>

### Step 589: `Helpmort: help DWARF`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (11 lines).

<details><summary>output</summary>

```text
Dwarves are short, stocky demi-humans, known for foul temper and great
stamina.  Dwarves have high strength and constitution, but poor dexterity.
They are not as smart as humans, but are usually wiser due to their long
lifespans.  Dwarves make excellent fighters and priests, but are very poor
mages or thieves.

Dwarves are very resistant to poison and disease, but cannot swim, and so
are very vulnerable to drowning.  They recieve the berserk skill for free
(if warriors), and can see in the dark with infravision.

<<20>>
```

</details>

### Step 590: `Helpmort: help ELF`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (12 lines).

<details><summary>output</summary>

```text
Elves are slightly taller than humans, but have a much lighter build.  They
lack the strength and stamina of the other races, but are for more agile,
both in body and mind.  Elves are superb mages and thieves, but have at
best fair talent as warriors or priests.

Elves resist charm spells most effectively, due to their magical nature.
However, they are burned by the touch of iron, and so are barred from the
use of iron or steel in their adventuring careers.  Elves are notoriously
hard to spot, and so elven warriors and thieves recieve the sneak and hiding
automatically. They may see in the dark with infravision.

<<20>>
```

</details>

### Step 591: `Helpmort: help HUMAN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
Humans are the most common race in the world, and make up the majority of
adventurers. Although they have no special talents like the other races,
they are more versitile, being skilled in all four classes. Humans may
also train their primary stat higher than any other race, and are able to
gain more benefit from magical devices.

<<20>>
```

</details>

### Step 592: `Helpmort: help GIANT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (19 lines).

<details><summary>output</summary>

```text
Giants are the largest of the races, ranging from 9-12 feet in height.  They
are stronger than any other race, and almost as durable as the dwarves.
They aren't too bright, however, and their huge size makes them more clumsy
than the other races.  Giants make the best warriors of any race, but are
ill-suited for any other profession.

Giants resist heat and cold with nary a mark, due to their huge mass.  However,
their slow minds make them extremely vulnerable to mental attacks.  Giants,
due to their size and stamina, receive the fast healing and bash skills for
free. (Only giant warriors recive bash).

============================================================

'GIANT STRENGTH'
Syntax: cast 'giant strength' <character>

This spell increases the strength of the target character.

<<20>>
```

</details>

### Step 593: `Helpmort: help WANDS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (9 lines).

<details><summary>output</summary>

```text
Magical items require training to use properly.  If your character lacks the
necessary skill to use an item, he will fail, possibly destroying it.  The
item skills are as follows:

scrolls		The reading of magical scrolls and books (see 'help recite')
staves		The use of staves and similar devices (see 'help brandish')
wands		The use of wands and similar items (see 'help zap')

<<20>>
```

</details>

### Step 594: `Helpmort: help GROUP HEADER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (4 lines).

<details><summary>output</summary>

```text
The following skills and groups are available to your chacter:
(this list may be seen again by typing list)

<<20>>
```

</details>

### Step 595: `Helpmort: help GROUP HELP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (11 lines).

<details><summary>output</summary>

```text
The following commands are available:
list         display all groups and skills not yet bought
learned      show all groups and skills bought
premise      brief explanation of creation points and skill groups
add <name>   buy a skill or group
drop <name>  discard a skill or group
info <name>  list the skills or spells contained within a group
help <name>  help on skills and groups, or other help topics
done	     exit the character generation process

<<20>>
```

</details>

### Step 596: `Helpmort: help MENU CHOICE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (2 lines).

<details><summary>output</summary>

```text
Choice (add,drop,list,help)?
<<20>>
```

</details>

### Step 597: `Helpmort: help GROUPS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (22 lines).

<details><summary>output</summary>

```text
The ROM skill system allows you to fully customize your new character, making
him or her skilled in the skills you choose.  But beware, the skills you pick
at character creation are the only skills you will ever learn.  Skills are
paid for with creation points, and the more creation points you have, the
harder it is to gain a level.  Furthermore, higher-cost skills are harder to
practice.

Skill groups are like package deals for characters -- sets of skills or spells
that are closely related, and hence can be learned as a unit.  There is a
default skill group for each class, which can be selected for a balanced
selection of skills at a somewhat reduced cost.

The experience breakdown is as follows:
points   exp/level     points   exp/level
40        1000         90        6000
50        1500         100       8000
60	  2000         110      12000
70        3000         120      16000
80        4000         130      24000
The table continues in a similar manner for higher point totals.

<<20>>
```

</details>

### Step 598: `Helpmort: help BASICS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (13 lines).

<details><summary>output</summary>

```text
The basic skills:

Every character starts with two skill groups, one for their class and a default
set that all characters receive.  The default skills are:

recall  	essential escape skill (see help recall)
scrolls		reading of scrolls and other magical volumes
staves		use of magical staves
wands		use of magical wands

for class defaults, check the classes themselves.

<<20>>
```

</details>

### Step 599: `Helpmort: help MAGE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (25 lines).

<details><summary>output</summary>

```text
Mages specialize in the casting of spells, offensive ones in particular.
Mages have the highest-powered magic of any class, and are the only classes
able to use the draconian and enchanting spell groups.  They are also very
skilled at the use of magical items, though their combat skills are the
weakest of any class.

All mages begin with skill in the dagger. Any other weapon skills must be
purchased, at a very high rate.  The default skill selection for mages is
as follows:

skills:
lore		the lore of magical items

spell groups:
beguiling	spells that control the mind
combat		offensive magics, such as fireball and chill touch
detection	informational magics, such as detect magic and identify
enhancement	spells that maximize physical potential, such as haste
illusion	magics for concealing and deceiving
maladictions	a selection of curses fit for any witch
protective	defensive magics, ranging from armor to stone skin
transporation	spells for getting from here to there
weather		spells for conjuring and mastering the elements

<<20>>
```

</details>

### Step 600: `Helpmort: help CLERIC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (26 lines).

<details><summary>output</summary>

```text
Clerics are the most defensively orientated of all the classes.  Most of their
spells focus on healing or defending the faithful, with their few combat spells
being far less powerful than those of mages. However, clerics are the best
class by far at healing magics, and they posess an impressive area of
protective magics, as well as fair combat prowess.

All clerics begin with skill in the mace.  Other weapon or shield skills must
be purchased, many at a very dear cost.  The default skill selection for
clerics is as follows:

skills:
flail		the proper use of flails

spell groups:
attack		a selection of offensive magics
creation	the making of physical objects, such as food and water
curative	spells that cure the sick and feeble of their ailments
benedictions	powerful magics that grant the blessings of the gods
detection	informational magics, such as detect magic and identify
healing		spells for treating wounds, from scratches to death blows
maladictions	an assortment of curses
protective	defensive magics, including the powerful sanctuary spell
transportation	spells for getting from here to there
weather         spells for conjuring and mastering the elements

<<20>>
```

</details>

### Step 601: `Helpmort: help THIEF`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (24 lines).

<details><summary>output</summary>

```text
Thieves are a marginal class. They do few things better than any other class,
but have the widest range of skills available.  Thieves are specialists at
thievery and covert actions, being capable of entering areas undetected where
more powerful adventurers would fear to tread.  They are better fighters than
clerics, but lack the wide weapon selection of warriors.

All thieves begin with the dagger combat skill, and are learned in steal as
well.  Any other weapon skills must be purchased, unless the default selection
is chosen.  This default skill package includes:

skills:
mace		the use of maces and other blunt weapons
sword		swordplay and fencing
backstab	the art of hitting your opponent by surprise
disarm		used to deprive your opponent of his weapon
dodge		the best way to take a punch is not to be there
second attack	with training, the skilled thief can hit twice as fast
trip		a good way to introduce an opponent to the floor
hide		the art of remaining undetected in a room
peek		used to look into a person's belongings
pick lock	a useful skill for breaking and entering
sneak		with this skill, a thief can walk into a room undetected

<<20>>
```

</details>

### Step 602: `Helpmort: help WARRIOR`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (19 lines).

<details><summary>output</summary>

```text
Warriors live for combat and the thrill of battle. They are the best fighters
of all the classes, but lack the subtle skills of thieves and the magical
talents of mages and priests.  Warriors are best for those who don't mind
taking the direct approach, even when another method might be called for.

Warriors begin with skill in the sword, and gain a second attack in combat.
Other weapon skills may be purchased cheaply, or gained in the default skill
package, which includes the following:

skills:
weaponsmaster	this group provides knowledge of all weapon types
shield block	the art of parrying with a shield
bash		a forceful rush with the body, designed to flatten your foes
enhanced damage	this skill multiplies your damage in battle
parry		the art of parrying with weapons
rescue		allows you to take the blows aimed for a companion
third attack	allows the skilled warrior to land three blows in one round

<<20>>
```

</details>

### Step 603: `Helpmort: help EXOTIC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (23 lines).

<details><summary>output</summary>

```text
Each weapon skill applies to a specific group of armaments, and determines how
well a character fights with a particular weapon.  The weaponsmaster group
provides talent in all weapons (save exotics), from chair legs to halberds.
If the character has the parry skill as well, he can parry incoming attacks.
The chance of parrying is best if the character in question is skilled at
both his weapon and his opponent's.

The weapon skills consist of the following:

weaponsmaster	skill group of all weapons listed below (save exotic weaponry)
axe		the use of axes, ranging from hand to great (but not halberds)
dagger		the use of knives and daggers, and other stabbing weapons
flail		skill in ball-and-chain type weapons
mace		this skill includes clubs and hammers as well as maces
polearm		the use of pole weapons (except spears), including halberds
spear		this skill covers both spears and staves, but not polearms
sword		the warrior's standby, from rapier to claymore
whip		the use of whips, chains, and bullwhips
exotic		the use of strange magical weapons

The exotic skill cannot be purchased, and is dependent solely upon level.

<<20>>
```

</details>

### Step 604: `Helpmort: help SHIELD BLOCK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
Shield block is a rather fancy name for the art of parrying with a shield.
Characters with no shield block skill will not be able to defend themselves
well with a shield.  All classes may learn shield block, but only warriors and
clerics are good at it.  Beware, flails ignore shield blocking attempts, and
whips have an easier time getting around them.  Axes may split shields in two.

<<20>>
```

</details>

### Step 605: `Helpmort: help ATTACK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (15 lines).

<details><summary>output</summary>

```text
The attack spells are essentially powerful curses, fueled by divine energy
rather than magical power (like the combat spells are). They are less powerful
than the combat spells, but can still deal out a stinging blow.  Mages and
thieves cannot use this group.  The attack spell group consists of the
following spells:

demonfire	a powerful, but very evil, spell
dispel evil	torments evil foes
dispel good	calls down unholy power on good creatures
earthquake	brings the power of earth to bear against your foes
flamestrike	sends a column of flame from the heavens
heat metal	heats metal equipment to searing tempatures
ray of truth	sends forth a blinding ray of holy energy

<<20>>
```

</details>

### Step 606: `Helpmort: help BEGUILING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
This insideous spell group is used to invade the minds of others.  It consists
of various charming magics, well suited for turning your foes to your cause.
Only mages and thieves have access to the beguiling magics, which consist of
the following:

calm            if successful, stops all fighting in the room
charm person	turns an enemy into a trusted friend
sleep		puts a foe into enchanted slumber

<<20>>
```

</details>

### Step 607: `Helpmort: help BENEDICTIONS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (12 lines).

<details><summary>output</summary>

```text
Benedictions are priestly spells, used to bestow divine favor upon your allies.
They are often restricted to those of like alignment.  Only clerics and
warriors may use these spells.  The benedictions spell group consists of the
following:

bless		bestows divine favor upon the target
calm		if successful, stops all fighting in the room
frenzy		puts the recipient into beserker rage
holy word	aids your allies while calling divine wrath upon your foes
remove curse	removes malevolent magic from players and items

<<20>>
```

</details>

### Step 608: `Helpmort: help COMBAT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (17 lines).

<details><summary>output</summary>

```text
These sorcerous spells are, in the words of one famous mage, just 'more ways to
toss energy around'.  They are the most powerful of the damaging spells, and
considered an essential part of most wizards' collections. Clerics and thieves
do not have access to these spells.  In order of power, the combat spell group
contains the following magics:

magic missile	send a weak energy bolt into a foe
chill touch	weakens your enemy with a frigid grasp
burning hands	sends a blast of fire into your foe
shocking grasp	sends a powerful jolt into a foe
lightning bolt	sends forth a single bolt of lightning into an enemy
colour spray	blasts your opponent with a rainbow spray, which may blind him
fireball	a powerful spell, great for burning your enemy to ashes
acid blast	sends forth a stream of acid to eradicate your foes
chain lightning	sends lightning bolts arcing through foes

<<20>>
```

</details>

### Step 609: `Helpmort: help CREATION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (13 lines).

<details><summary>output</summary>

```text
The creation spell group is used to create objects, of temporary or permanent
duration.  Skill creators can travel without food or drink, and use their
powers to create nourishment as required.  All classes may become learned in
this group, which contains these spells:

continual light	creates an eternal light source
create food	produces a nourishing mushroom
create rose	creates a beautiful red rose
create spring	calls forth a small but pure spring from the ground
create water	fills any available container with water
floating disc	creates a floating disc of force perfect for hauling treasure

<<20>>
```

</details>

### Step 610: `Helpmort: help CURATIVE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (9 lines).

<details><summary>output</summary>

```text
The curative spells are used to heal various unpleasant conditions that can
befall an adventurer.   For healing of damage, see the healing spell group.
Curative spells cannot be used by mages or thieves.

cure blindness	restored sight to the blind
cure disease	heals the plague
cure poison	removes the harmful effects of poison

<<20>>
```

</details>

### Step 611: `Helpmort: help DETECTION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (17 lines).

<details><summary>output</summary>

```text
The detection spells have may uses, all related to gathering information. They
can be used to see hidden objects, give information about treasure, or even
scry out the true nature of your foe.  All classes except warriors can use
detection spells.

detect evil	reveals the aura of evil monsters
detect good	similar to above, only for good monsters
detect hidden	shows the whereabouts of hidden foes
detect invis	allows the caster to see the unseeable
detect magic	reveals magical auras to the caster
detect poison	determines if food is safe to eat
farsight	searches for living beings near the caster
identify	gives information about the nature of an object
know alignment	determines the moral character of a monster or person
locate object	finds a specific item

<<20>>
```

</details>

### Step 612: `Helpmort: help DRACONIAN`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (12 lines).

<details><summary>output</summary>

```text
The Draconian spell group deals with the magic of dragons -- in this case,
bringing forth the devastating power of their breath weapons upon your foes.
Only mages have the mental training necessary to cast these spells, and few
of them ever reach the level of mastery required to use them.

acid breath	 uses the black dragon's attack upon an enemy
fire breath	 calls forth the flames of a red dragon
frost breath	 drains the life from a foe with the power a white dragon
gas breath	 suffocates your enemies with poison gas
lightning breath summons the electrical fury of a blue dragon

<<20>>
```

</details>

### Step 613: `Helpmort: help ENCHANTMENT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
The enchantment spell group is used to imbue items with magical properties.
Currently, this spell group consists of enchant weapon and enchant armor,
although more will be added in the future.  Only mages may enchant.

enchant weapon	increases the hit and damage bonuses of a weapon
enchant armor	increases the protective value of armor
fireproof       shields items from the harmful effects of fire and acid
recharge	restores power to a depleted wand or staff

<<20>>
```

</details>

### Step 614: `Helpmort: help ENHANCEMENT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
The enhancement spells improve upon the body's pontential, allowing feats of
superhuman strength and speed.  However, these spells may often have harmful
effects upon the recipient.

giant strength	grants increased strength
haste		doubles the speed of the target, but slows down healing
infravision	allows monsters to be seen in the dark
refresh		restores energy to tired adventurers

<<20>>
```

</details>

### Step 615: `Helpmort: help HARMFUL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (11 lines).

<details><summary>output</summary>

```text
This spell group is the opposite of healing.  The harmful spells are designed
to tear flesh from bone, rupture arteries, and generally turn the body against
itself.  Only priests and warriors may use this spell group.
In order of power, the harmful spells are:

cause light	inflicts minor wounds on an enemy
cause serious	inflicts wounds on a foe
cause critical  causes major damage to the target
harm		the most deadly harmful spell

<<20>>
```

</details>

### Step 616: `Helpmort: help HEALING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (21 lines).

<details><summary>output</summary>

```text
The healing spells are used to cure the wounds that adventurers inevitably
suffer in battle.  For curing other conditions, such as poison, see the
curative spell group.  Only warriors and priests have access to this group.
In order of power, the healing spells are:

cure light	heals minor wounds
refresh		restores vigor to a tired adventurer
cure serious	heals wounds
cure critical	closes all but the worst wounds
heal		the most powerful healing spell
mass healing	casts a heal spell on each player in the room

============================================================

Syntax: cast 'mass healing'

The mass healing spell, as its name might suggest, performs a healing spell
on all players in the room.  It also throws in a refresh spell for good
measure.

<<20>>
```

</details>

### Step 617: `Helpmort: help ILLUSION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (11 lines).

<details><summary>output</summary>

```text
The illusions spells are dedicated to deception and trickery.  They can be
used to mask appearances, or create distractions for the party.  Currently,
the illusion group is very small, but it will be expanded in the future.
Only thieves and mages can cast illusion spells, which consist of the
following:

invis		turns the target invisible
mass invis	turns the caster's group invisible
ventriloquate	allows the caster to put words in someone's mouth

<<20>>
```

</details>

### Step 618: `Helpmort: help MALADICTIONS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (13 lines).

<details><summary>output</summary>

```text
Maladictions are a group of curses and other baneful spells, designed to
cripple, inconvenience, or torture, rather than kill outright.  These spells
may be cast by any class.

blindess	strikes the target blind
curse		prevents recalling and weakens the target in combat
energy drain	drains experience and mana, while strengthening the caster
plague		causes the target to suffer a slow, painful death from plague
poison		weaker than plague, but often fatal
slow		slows your enemies down, reducing their rate of attack	
weaken		drains the strength of the target

<<20>>
```

</details>

### Step 619: `Helpmort: help PROTECTIVE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (17 lines).

<details><summary>output</summary>

```text
The protective spells are used to shield against harm, whether from spells or
physical attack.  They range from the weak armor spell to the sought-after
sanctuary charm.  Also included in this group are several spells for dispeling
hostile magics. Any class may use this group, which consists of the following
spells:

armor		provides the target with an extra layer of defense
cancellation	a powerful dispel, used for removing spells from friends
dispel magic	removes spells from enemies, not as effective as cancel
fireproof	shields items from the harmful effects of fire and acid
protection evil	provides defense from the attacks of evil creatures
protection good protects from the attacks of good beings
sanctuary	reduces all damage taken by the recipient by half
shield		puts a shimmering shield between you and your enemies
stoneskin	turns skin hard as stone, providing a huge armor boost

<<20>>
```

</details>

### Step 620: `Helpmort: help TRANSPORTATION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (14 lines).

<details><summary>output</summary>

```text
The transportation group is used for travel, whether by flight, magical
teleportation, or walking through walls.  All classes may learn these spells,
which are among the most useful in the game.

fly		allows the target to fly over nearly all obstacles
gate		transports the caster to the target
nexus		forms a two-way portal to a far off destination
pass door	allows the caster to walk through walls
portal		creates a one-way portal to a destination
summon		transports the target to the caster
teleport	sends the target to a random location
word of recall	transports the caster to safety in Midgaard

<<20>>
```

</details>

### Step 621: `Helpmort: help WEATHER`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (13 lines).

<details><summary>output</summary>

```text
These spells allow the caster to manipulate local weather conditions, as well
as summon fog clouds, lightning, or even electrical glows.  This group is
usable by all classes.

call lightning	summons a huge bolt from the heavens, if the weather is right
control weather	changes the weather in the manner desired by the caster
faerie fire	surrounds the target in a glowing aura
faerie fog	reveals all hidden creatures in the room
lightning bolt	sends a bolt of electricity into the target

(the weather command, unrelated to this group, shows local weather conditions)

<<20>>
```

</details>

### Step 622: `Helpmort: help BACKSTAB`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
Backstab is the favored attack of  thieves, murderers, and other rogues.  It
can be used with any weapon type, but is most effective with piercing weapons.
The damage inflicted by a backstab is determined by the attacker's level, his
weapon skill, his backstab skill, and the power of his opponent.
Only thieves may learn the backstab.

<<20>>
```

</details>

### Step 623: `Helpmort: help BASH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
The bash skill is a warrior talent, a brute-force attack designed to knock
your foe to his knees.  Its success depends on many factors, including the
bash rating, your weight, and the size of your opponent.  Bashing a dragon
is not generally a wise idea.

<<20>>
```

</details>

### Step 624: `Helpmort: help BERSERK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
Only powerful warriors can master berserking, the ability to enter insane rage
in combat.  Its effects are not altogether unlike the frenzy spell -- a huge
surge of combat prowess, coupled with a disregard for personal safety.
Berserking warriors are more resistant to the effects of magic.

<<20>>
```

</details>

### Step 625: `Helpmort: help DIRT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
Consider by some to be a cowardly skill, dirt kicking gives the clever
combatant a chance to blind his opponent by casting dirt into his eyes.  The
blindness does not last long, but can provide an edge in combat.  Dexterity
helps in hitting or avoiding a dirt kick.  Only warriors and thieves may
learn this skill.

<<20>>
```

</details>

### Step 626: `Helpmort: help DISARM`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
Disarm is a somewhat showy and unreliable skill, designed to relieve your
opponent of his weapon.  The best possible chance of disarming occurs when you
are skilled both your own and your opponent's weapon. Only talented thieves
and warriors may learn this skill.

<<20>>
```

</details>

### Step 627: `Helpmort: help DODGE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
In the words of one wise warrior, 'the best way to block a blow is to not
be where it lands'.  The dodge skill honors this tradition, by improving the
character's natural agility to the point where many blows will miss the
target. The chance of dodging is also affected by the dexterity of the
attacker and the target.  Any class may learn dodging.

<<20>>
```

</details>

### Step 628: `Helpmort: help ENHANCED DAMAGE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
Warriors and skilled thieves can become skilled enough in combat that they are
able to inflict more damage than other classes.  Enhanced damage is checked
for with each hit, although with a low skill, the chance of receiving a bonus
is very low indeed.

<<20>>
```

</details>

### Step 629: `Helpmort: help ENVENOM`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (12 lines).

<details><summary>output</summary>

```text
The envenom skill is a cowardly skill practiced only by thieves, designed to
win a battle through alchemy and treachery rather than skill or strength.
Or, put another way, it's a skill used by the smart to kill the foolish.
Food, drink, and weapons may be envenomed, with varying effects. Poisoned
food or drink puts a mild poison spell on the consumer, and is unlikely to
be more than a minor inconvience (after all, the typical adventurer could
drink sewer water with only a trace of the runs).  A poisoned weapon, on
the other hand, can inflict serious damage on an opponent as the poison
burns through his bloodstream.  But be careful, blade venom evaporates
quickly and is rendered almost powerless by repeated blows in combat.

<<20>>
```

</details>

### Step 630: `Helpmort: help HAND TO HAND`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
Hand to hand combat is a rare skill in the lands of Midgaard.  Learning this
style of fighting gives the player a weapon even when disarmed -- bare hands.
Trained hand to hand experts are far more effective than many swordsmen.
Clerics and warriors are the best at this skill, although thieves and mages
may also learn it.

<<20>>
```

</details>

### Step 631: `Helpmort: help KICK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
Kicking allows the adventurer to receive an extra attack in combat, a powerful
kick. However, a failed kick may throw an unwary fighter off balance.  Fighters
and clerics are the most skilled at kicking, although thieves may also learn
it.

<<20>>
```

</details>

### Step 632: `Helpmort: help PARRY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
If at first you fail to dodge, block it.  Parry is useful for deflecting
attacks, and is succesful more often than dodge.  Parry requires a weapon for
full success, the hand-to-hand skill may also be used, but results in reduced
damage instead of no damage.  The best chance of parrying occurs when the
defender is skilled in both his and his opponent's weapon type.

<<20>>
```

</details>

### Step 633: `Helpmort: help RESCUE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
A friend in need is a friend indeed.  And when in combat, a warrior with
the rescue skill is just the friend you need.  Rescue allows you to intercede
in combat, protecting weaker characters from bodily harm. Hopefully the
favor will be returned.  Success in rescuing depends on the skill rating, as
well as a comparision of level, dexterity, and speed between the character and
the target. (note: you rescue a friend, not the monster)

<<20>>
```

</details>

### Step 634: `Helpmort: help TRIP`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
Back by popular demand.  Trip is a somewhat dastardly attack, and involves
using any one of a number of methods to bring your opponent down to the ground.
Tripping large monsters is generally not a good idea, and agile ones will
find the attack easy to avoid.  Thieves and warriors may learn trip.

<<20>>
```

</details>

### Step 635: `Helpmort: help SECOND ATTACK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
Training in second attack allows the character a chance at additional strikes
in combat -- allow a 100% second attack does NOT guarantee 2 attacks every
round.  Any class may learn this skill, although clerics and mages have a
very hard time with it.

<<20>>
```

</details>

### Step 636: `Helpmort: help THIRD ATTACK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
Training in third attack allows the character a chance at an additional strike
in a combat, and increases the chance of a second attack as well.  Perfect
third attack does NOT assure three attacks per round.  Only warriors and highly
skilled thieves may learn this skill.

<<20>>
```

</details>

### Step 637: `Helpmort: help HIDE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
Hide and sneak are similar skills, both related to remaining undetected.
Hide has a very high chance of success, but only works for as long as the
character remains stationary.  Sneak may be used when moving (including to
sneak by monsters), but has a lower chance of success.  Only warriors and
thieves may learn these skills.

<<20>>
```

</details>

### Step 638: `Helpmort: help FAST HEALING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
The fast healing skill improves wound healing rates, whether walking, resting,
or sleeping. It represents knowledge of healing herbs or just general
toughness and stamina.  Fast healing is checked every tick, and it is
possible for it to fail.  All class may learn this skill, but mages find it
very difficult to master, due to their bookish lifestyle.

<<20>>
```

</details>

### Step 639: `Helpmort: help LORE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
Lore is a general skill, consisting of knowledge of myths and legends. Use
of the lore skill gives a chance of obtaining information on an object,
concerning its power and uses.  It also may occasionally increase the value
of an object, because more will be known about its worth.  All classes may
learn lore, although thieves are best at it, and warriors find it very hard
to use.

<<20>>
```

</details>

### Step 640: `Helpmort: help HAGGLE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
Haggling is an indispensable skill to the trader.  It allows a character to
match wits with a merchant, seeking to get a better price for merchandise,
or to buy at the lowest possible cost.  Unfortunately, most merchants are
already very skilled at haggling, so the untrainined adventurer had best
guard his treasure closely.  Thieves are natural masters at haggling,
although other classes may learn it as well.

<<20>>
```

</details>

### Step 641: `Helpmort: help PEEK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
The peek skill is useful for seeing what a player or monster is carrying,
the better to use the steal command with.  More intelligent characters are
harder to peek at.  All characters may learn peek, but thieves are the most
common practicioners.

<<20>>
```

</details>

### Step 642: `Helpmort: help PICK`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (23 lines).

<details><summary>output</summary>

```text
OPEN CLOSE LOCK UNLOCK PICK
Syntax: open   <object|direction>
Syntax: close  <object|direction>
Syntax: lock   <object|direction>
Syntax: unlock <object|direction>
Syntax: pick   <object|direction>

OPEN and CLOSE open and close an object or a door.

LOCK and UNLOCK lock and unlock a closed object or door.  You must have
the requisite key to LOCK or UNLOCK.

PICK can open a lock without having the key.  In order to PICK successfully,
you must practice the appropriate skill.

============================================================

Lock picking is one of the prime skills of thieves, allowing them to gain
access to many secured areas.  Lock picking chances are improved by
intelligence, and hindered by the difficulty of the lock. Other classes may
learn to pick locks, but they will never find it easy.

<<20>>
```

</details>

### Step 643: `Helpmort: help MEDITATION`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
This skill is similar to fast healing, but relies on the concentration and
mantras to increase mana recovery when the character is sleeping or resting.
Thieves and warriors, with their troubled minds and violent attitudes, have
much trouble learning to meditate.

<<20>>
```

</details>

### Step 644: `Helpmort: help DETECT GOOD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
Syntax: cast 'detect good'

This spell enables the caster to detect good characters, which will
reveal a characteristic golden aura.

<<20>>
```

</details>

### Step 645: `Helpmort: help DISPEL GOOD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax: cast 'dispel good' <victim>

Dispel good brings forth evil energies that inflict horrific torment on
the pure of heart.  Good-aligned characters use this dark magic at their
peril.

<<20>>
```

</details>

### Step 646: `Helpmort: help RECHARGE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
Syntax: cast 'recharge' <item>

The recharge spell is used to restore energy to depleted wands and staves.
Fully exhausted items cannot be recharged, and the difficulty of the spell
is proportional to the number of charges used.  Magic items can only be
recharged one time successfully.

<<20>>
```

</details>

### Step 647: `Helpmort: help DEMONFIRE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (7 lines).

<details><summary>output</summary>

```text
Syntax: cast 'demonfire' <target>

Demonfire is a spell of blackest evil, and as such can only be used by those
who follow the paths of darkness.  It conjures forth demonic spirits to
inflict terrible wounds on the enemies of the caster.

<<20>>
```

</details>

### Step 648: `Helpmort: help RAY OF TRUTH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
Syntax: cast 'ray of truth' <target>

Ray of truth opens a portal to the planes of positive energy, bringing forth
a beam of light of sufficient purity to harm or or annihilate the servants
of evil.  It cannot harm the pure of heart, and will turn and strike
casters who are tainted by evil.

<<20>>
```

</details>

### Step 649: `Helpmort: help PORTAL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
Syntax: cast 'portal' <target>

The portal spell is similar to gate, but creates a lasting one-way portal
to the target creature, instead of transporting the caster.  Portals are
entered using 'enter' or 'go' command, as in 'go portal'.  Portals cannot
be made to certain destinations, nor used to escape from gate-proof rooms.
Portal requires a special source of power to be used, unfortunately the
secret of this material component has been lost...

<<20>>
```

</details>

### Step 650: `Helpmort: help NEXUS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (9 lines).

<details><summary>output</summary>

```text
Syntax: cast 'nexus' <target>

This spell is virtually identical to portal (see 'help portal'), with the
only difference being that while portal creates a one-way gate, a nexus
spell makes a two-sided gate.  It also lasts longer than the lower-powered
portal spell.  Both spells require an additional power source, the secret
of which has been lost...

<<20>>
```

</details>

### Step 651: `Helpmort: help HEAT METAL`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
Syntax: cast 'heat metal' <target>

Heat metal is a powerful clerical attack spell, with effects that vary
according to the armor of the victim.  It heats up the metal equipment
(assumed to be all weapons and armor at this point in time) on the target,
causing him or her to drop them if possible, taking serious burns in the
process (possibly fatal if the equipment is too heavy to remove easily).
This spell does no damage to creatures who are immune to fire.

<<20>>
```

</details>

### Step 652: `Helpmort: help HOLY WORD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (12 lines).

<details><summary>output</summary>

```text
Syntax: cast 'holy word'

Holy word involves the invocation of the full power of a cleric's god, with
disasterous effects upon the enemies of the priest coupled with powerful
blessings on the priest's allies.  All creatures of like alignment in the
room are blessed and filled with righteous divine wrath, while those of
opposite morals (or both good and evil in the case of neutral priests)
are struck down by holy (or unholy might) and cursed.  The cleric suffers
greatly from the strain of this spell, being left unable to move and
drained of vitality.  Experience loss is no longer associated with the spell.

<<20>>
```

</details>

### Step 653: `Helpmort: help FRENZY`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
Syntax: cast 'frenzy' <target>

The frenzy spell fills the target with righteous fury, greatly increasing
his or her attack skill and damaging capacity.  Unfortunately, this divine
wrath is coupled with a tendency to ignore threats to personal safety,
making the character easier to hit.  Frenzy provides immunity to the calm
spell (see 'help calm'), and may only be used on those of the caster's
alignment.

<<20>>
```

</details>

### Step 654: `Helpmort: help CALM`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (11 lines).

<details><summary>output</summary>

```text
Syntax: cast 'calm'

One of the most useful and often overlooked abilities of the master cleric is
the calm spell, which can put an end to all violence in a room.  Calmed
creatures will not attack of their own volition, and are at a disadvantage
in combat as long as the spell soothes their minds.  The more violence
activity there is in a room, the harder the spell, and it is all or nothing --
either all combat in the room is ended (with the exception of those who
are immune to magic) or none is.

<<20>>
```

</details>

### Step 655: `Helpmort: help HASTE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (9 lines).

<details><summary>output</summary>

```text
Syntax: cast 'haste' <target>

The haste spell increases the speed and agility of the recipient, allowing
an extra attack (or even a backstab) in combat, and improving evasive
abilities in combat.  However, it produces a great strain on the system,
such that recuperative abilities are halved.  Haste is capable of negating
the slow spell. (see 'help slow').

<<20>>
```

</details>

### Step 656: `Helpmort: help SLOW`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (9 lines).

<details><summary>output</summary>

```text
Syntax: cast 'slow' <target>

Despite popular mythology, slow is not the opposite of haste, but is a spell
with it's own unique set of effects.  When cast on an unfortunate victim,
it slows its movements, making it easier to hit and reducing its rate
of attack.  The effect of slow also double movement costs and halve healing
rates, due to reduced metabolism.

<<20>>
```

</details>

### Step 657: `Helpmort: help PLAGUE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
Syntax: cast 'plague' <target>

The plague spell infests the target with a magical disease of great virulence,
sapping its strength and causing horrific suffering, possibly leading to
death.  It is a risky spell to use, as the contagion can spread like
wildfire if the victim makes it to a populated area.

<<20>>
```

</details>

### Step 658: `Helpmort: help CREATE ROSE`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
Syntax: cast 'create rose'

A romantic spell that creates a fragrant red rose, with utterly no game
use whatsoever.

<<20>>
```

</details>

### Step 659: `Helpmort: help PROTECTION GOOD`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (9 lines).

<details><summary>output</summary>

```text
Syntax: cast 'protection evil' <target>
	cast 'protection good' <target>

The protection spells reduce damage taken from attackers of the appropriate
ethos, and improve saving throws against all forms of magic. They may not
be cast on others, and one person cannot carry both defenses at the same
time.

<<20>>
```

</details>

### Step 660: `Helpmort: help GIANT STRENGTH`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (6 lines).

<details><summary>output</summary>

```text
'GIANT STRENGTH'
Syntax: cast 'giant strength' <character>

This spell increases the strength of the target character.

<<20>>
```

</details>

### Step 661: `Helpmort: help CHAIN LIGHTNING`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (10 lines).

<details><summary>output</summary>

```text
Syntax : cast 'chain lightning' <target>

Chain lightning is a deadly spell, producing a powerful bolt of lightning
that arcs from target to target in the room, until its force is fully
expended.  Allies of the caster may be hit by this spell if they are members
of a clan, while the caster himself will not be struck unless no other
viable target remains.  Chain lightning is most effective when used on
groups of creatures.

<<20>>
```

</details>

### Step 662: `Helpmort: help FARSIGHT`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (11 lines).

<details><summary>output</summary>

```text
Syntax: cast 'farsight'
	cast 'farsight' <direction>

The farsight spell expands the caster's consciousness, allowing him or her
to see far away beings like they were in the same room.  It takes intense
concentration, often leaving the caster helpless for several minutes.
The spell may be used for a general scan that reaches a short distance in
all directions, or with a directional component to see creatures much
farther away.

<<20>>
```

</details>

### Step 663: `Helpmort: help MASS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (21 lines).

<details><summary>output</summary>

```text
INVIS 'MASS INVIS' INVISIBLITY
Syntax: cast 'invisibility' <character>
Syntax: cast 'invisibility' <object>
Syntax: cast 'mass invis'

The INVIS spell makes the target character invisible.  Invisible characters
will become visible when they attack. It may also be cast on an object
to render the object invisible.

The MASS INVIS spell makes all characters in the caster's group invisible,
including the caster.

============================================================

Syntax: cast 'mass healing'

The mass healing spell, as its name might suggest, performs a healing spell
on all players in the room.  It also throws in a refresh spell for good
measure.

<<20>>
```

</details>

### Step 664: `Helpmort: help FLOATING DISC`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (11 lines).

<details><summary>output</summary>

```text
Syntax: cast 'floating disc'

This useful spell creates a floating field of force which follows the caser
around, allowing him or her to pile treasure high with no fear of weight
penalties.  It lasts no more than twice the casters level in hours, and
usually less.  It can hold 10 pounds per level of the caster, with a
maximum of five pounds per item.  The spell requires an open float location
on the character, and the only way to remove the disc is to die or allow it
to run out of energy.

<<20>>
```

</details>

### Step 665: `Helpmort: help FIREPROOF`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (9 lines).

<details><summary>output</summary>

```text
Syntax: cast 'fireproof' <object>

The fireproof spell creates a short-lived protective aura around an object,
to protect it from the harmful effects of acid and flame.  Items protected
by this spell are not harmed by acid, fire, or the heat metal spell.
Although inexpensive to use, the spell's short duration makes it impractical
for protecting large numbers of objects.

<<20>>
```

</details>

### Step 666: `Helpmort: help ALIAS`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (18 lines).

<details><summary>output</summary>

```text
Syntax: alias
	alias <word>
	alias <word> <substitution>
	unalias <word>

The alias command allows limited shortening of command names.  At this time,
aliases cannot call other aliases, and cannot generate more than one command.
Alias by itself lists your current aliases, Alias <word> lists the alias with
that name (if such exist), and alias with both a word and and argument
produces a new alias.  You cannot alias either alias or unalias to a new
command.  Examples of use:

alias gc get all corpse --> typing gc will equal typing 'get all corpse'
alias ff cast 'fireball' --> ff orc will equal 'cast 'fireball' orc'

Only the first word on the line will be subsituted at this time.

<<20>>
```

</details>

### Step 667: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 740, port 740.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 668: `Harnessimp: help debug`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>No help on that word.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>DEBUG
Syntax: debug &lt;command&gt; &lt;arguments&gt;

Safely execute commands and get valuable debugging information.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 668.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The immortal tools `apickle`, `debug`, `freset`" ... "`sset`". The help entry documents the kept tool; stock has no such help. @@
-No help on that word.
+DEBUG
+Syntax: debug <command> <arguments>
+
+Safely execute commands and get valuable debugging information.
```

### Step 669: `Harnessimp: help doat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>No help on that word.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>DOAT
Syntax: doat &lt;location&gt; &lt;command&gt;

At executes the given command (which may have arguments) at the given
location.  The location may be specified as a vnum, as the name of
a mobile, or as the name of an object.

At works by temporarily moving you to that location, executing the
command, and then moving you back (if the command didn't change your
location).

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 669.1 (changed) NOT ALLOWED @@
-No help on that word.
+DOAT
+Syntax: doat <location> <command>
+
+At executes the given command (which may have arguments) at the given
+location.  The location may be specified as a vnum, as the name of
+a mobile, or as the name of an object.
+
+At works by temporarily moving you to that location, executing the
+command, and then moving you back (if the command didn't change your
+location).
```

### Step 670: `Harnessimp: help owhere`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>No help on that word.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>OWHERE
Syntax: owhere &lt;key word&gt;

owhere command will allow you to find the vnum and location of keywords.  The
result is the short description, vnum, and then the room or mob that carries It
along with the room vnum.

&lt;551hp 218m 454mv&gt; owhere vorpal
  1) the Vorpal Blade (10407) is carried by skeletal warrior [Room 10426]
  2) the Vorpal Blade (10407) is carried by skeletal warrior [Room 10428]

see also: OLOAD

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 670.1 (changed) NOT ALLOWED @@
-No help on that word.
+OWHERE
+Syntax: owhere <key word>
+
+owhere command will allow you to find the vnum and location of keywords.  The
+result is the short description, vnum, and then the room or mob that carries It
+along with the room vnum.
+
+<551hp 218m 454mv> owhere vorpal
+  1) the Vorpal Blade (10407) is carried by skeletal warrior [Room 10426]
+  2) the Vorpal Blade (10407) is carried by skeletal warrior [Room 10428]
+
+see also: OLOAD
```

### Step 671: `Harnessimp: help sset`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>No help on that word.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>SSET
Syntax: sset mob   &lt;mobile&gt; &lt;field&gt; &lt;value&gt;
	sset &lt;char&gt; &lt;name&gt; &lt;rating&gt;
	sset &lt;char&gt; all &lt;rating&gt;

The sset command is a shortcut for `set skill`.
(see also set)

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 671.1 (changed) allowed: PORT-DESIGN. Port extras kept: "The immortal tools `apickle`, `debug`, `freset`" ... "`sset`". The help entry documents the kept tool; stock has no such help. @@
-No help on that word.
+SSET
+Syntax: sset mob   <mobile> <field> <value>
+	sset <char> <name> <rating>
+	sset <char> all <rating>
+
+The sset command is a shortcut for `set skill`.
+(see also set)
```

### Step 672: `Harnessimp: help xyzzyplugh`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 673: `Helpmort: help xyzzyplugh`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 674: `Harnessimp: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 675: `Harnessimp: motd`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

<<20>>
```

</details>

### Step 676: `Harnessimp: imotd`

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

### Step 677: `Harnessimp: rules`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
These are the rules of ROM.  For other matters, use common sense.

* Limited player stealing or player killing.

* Your presence here is a privilege not a right. Obey any orders from gods, and
  you will be fine.  Deletion does not require a reason, appeals are to be sent
  to the implementors.

* Sitting around idle with a client is hazardous to your health. If we catch
  you doing it, you will lose half your playing time.

* No multiple logins, multiple playing, or helping your own characters with
  other characters you own -- by any arrangment.

* No kill stealing.  This means you cannot attack a mob someone else is
  fighting, unless they ask you to. Also avoid attacking fleeing mobs.

* Cheating will not be tolerated.  This includes accepting favors from gods
  and exploiting bugs. If you find a bug, report it, then do not use it.

* Changes to these rules are at the discretion of the immortals, and may be
done without warning, notice, or even evidence of sanity. Walk softly,
and carry a black stick.

<<20>>
```

</details>

### Step 678: `Harnessimp: story`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 679: `Harnessimp: wizlist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (52 lines).

<details><summary>output</summary>

```text

        ________            *********************           ________
      /+_+_+_+_+_\          ** The Gods of ROM **         /+_+_+_+_+_\
      \__________/          *********************         \__________/
        |::XXXX|                                            |::XXXX|
        |X::XXX|              Implementors [60]             |X::XXX|
        |XX::XX|              *****************             |XX::XX|
        |XXX::X|     				            |XXX::X|
        |XXXX::|                                            |XXXX::|
        |::XXXX|                                            |::XXXX|
        |X::XXX|                Creators [59]               |X::XXX|
        |XX::XX|                *************               |XX::XX|
        |XXXX::|         			            |XXXX::|
        |::XXXX|                                            |::XXXX|
/<<>>\/<<>>\/<<>>\/<<>>\                            /<<>>\/<<>>\/<<>>\/<<>>\
\<<>>/\<<>>/\<<>>/\<<>>/      Supremacies [58]      \<<>>/\<<>>/\<<>>/\<<>>/
       |.  /  . |             ****************             |.  /  . |
       | .//\.  |            		                   | .//\.  |
       |.  /  . |            		                   |.  /  . |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               Deities [57]               |.  /  . |
       | .//\.  |               ************               | .//\.  |
       |.  /  . |           		      	           |.  /  . |
       | .//\.  |                                          | .//\.  |
       | .//\.  |                Gods [56]                 | .//\.  |
       |.  /  . |                *********                 |.  /  . |
       | .//\.  |              	                           | .//\.  |
       | .//\.  |                                          | .//\.  |
       |.  /\ . |              Immortals [55]              |.  /  . |
       | .//\.  |              **************              | .//\.  |
       |.  /  . |              		                   |.  /  . |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               DemiGods [54]              |.  /  . |
       | .//\.  |               *************              | .//\.  |
       |.  /\ . |                  	  	           |.  /  . |
       |.  /  . |                                          |.  /  . |
       | .//\.  |               Angels [53]                | .//\.  |
       |.  /  . |               ***********                |.  /  . |
       |.  /  . |             	   	                   |.  /  . |
       | .//\.  |             		                   | .//\.  |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               Avatars [52]               |.  /  . |
       | .//\.  |               ************               | .//\.  |
       |.  /  . |                 	                   |.  /  . |
       |.  /  . |                  	                   |.  /  . |
        \ //\. /                                            \ //\. /
         \ /. /                                              \ /. /
          \ //                                                \ //
           \/                                                  \/
-By Liralen

<<20>>
```

</details>

### Step 680: `Harnessimp: credits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
                    Original game idea, concept, and design:

          Katja Nyboe               [Superwoman] (katz@freja.diku.dk)
          Tom Madsen              [Stormbringer] (noop@freja.diku.dk)
          Hans Henrik Staerfeldt           [God] (bombman@freja.diku.dk)
          Michael Seifert                 [Papi] (seifert@freja.diku.dk)
          Sebastian Hammer               [Quinn] (quinn@freja.diku.dk)


Developed at: DIKU -- The Department of Computer Science
                      at the University of Copenhagen.



<<20>>
```

</details>

### Step 681: `Helpmort: help`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (23 lines).

<details><summary>output</summary>

```text
MOVEMENT                            GROUP
north south east west up down       follow group gtell split
exits recall
sleep wake rest stand

OBJECTS                             INFORMATION / COMMUNICATION
get put drop give sacrifice         help credits commands areas
wear wield hold                     report score time weather where who
recite quaff zap brandish           description password title
lock unlock open close pick         bug idea typo
inventory equipment look compare    gossip cgossip say shout tell yell
eat drink fill                      emote pose
list buy sell value                 note

COMBAT                              OTHER
kill flee kick rescue disarm        ! save quit
backstab cast wimpy                 practice train


For more help, type 'help <topic>' for any command, skill, or spell.
Also help on: DAMAGE DEATH EXPERIENCE NEWS STORY TICK WIZLIST

<<20>>
```

</details>

### Step 682: `Helpmort: motd`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (8 lines).

<details><summary>output</summary>

```text
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

<<20>>
```

</details>

### Step 683: `Helpmort: imotd`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Huh?

<<20>>
```

</details>

### Step 684: `Helpmort: rules`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (25 lines).

<details><summary>output</summary>

```text
These are the rules of ROM.  For other matters, use common sense.

* Limited player stealing or player killing.

* Your presence here is a privilege not a right. Obey any orders from gods, and
  you will be fine.  Deletion does not require a reason, appeals are to be sent
  to the implementors.

* Sitting around idle with a client is hazardous to your health. If we catch
  you doing it, you will lose half your playing time.

* No multiple logins, multiple playing, or helping your own characters with
  other characters you own -- by any arrangment.

* No kill stealing.  This means you cannot attack a mob someone else is
  fighting, unless they ask you to. Also avoid attacking fleeing mobs.

* Cheating will not be tolerated.  This includes accepting favors from gods
  and exploiting bugs. If you find a bug, report it, then do not use it.

* Changes to these rules are at the discretion of the immortals, and may be
done without warning, notice, or even evidence of sanity. Walk softly,
and carry a black stick.

<<20>>
```

</details>

### Step 685: `Helpmort: story`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (3 lines).

<details><summary>output</summary>

```text
No help on that word.

<<20>>
```

</details>

### Step 686: `Helpmort: wizlist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (52 lines).

<details><summary>output</summary>

```text

        ________            *********************           ________
      /+_+_+_+_+_\          ** The Gods of ROM **         /+_+_+_+_+_\
      \__________/          *********************         \__________/
        |::XXXX|                                            |::XXXX|
        |X::XXX|              Implementors [60]             |X::XXX|
        |XX::XX|              *****************             |XX::XX|
        |XXX::X|     				            |XXX::X|
        |XXXX::|                                            |XXXX::|
        |::XXXX|                                            |::XXXX|
        |X::XXX|                Creators [59]               |X::XXX|
        |XX::XX|                *************               |XX::XX|
        |XXXX::|         			            |XXXX::|
        |::XXXX|                                            |::XXXX|
/<<>>\/<<>>\/<<>>\/<<>>\                            /<<>>\/<<>>\/<<>>\/<<>>\
\<<>>/\<<>>/\<<>>/\<<>>/      Supremacies [58]      \<<>>/\<<>>/\<<>>/\<<>>/
       |.  /  . |             ****************             |.  /  . |
       | .//\.  |            		                   | .//\.  |
       |.  /  . |            		                   |.  /  . |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               Deities [57]               |.  /  . |
       | .//\.  |               ************               | .//\.  |
       |.  /  . |           		      	           |.  /  . |
       | .//\.  |                                          | .//\.  |
       | .//\.  |                Gods [56]                 | .//\.  |
       |.  /  . |                *********                 |.  /  . |
       | .//\.  |              	                           | .//\.  |
       | .//\.  |                                          | .//\.  |
       |.  /\ . |              Immortals [55]              |.  /  . |
       | .//\.  |              **************              | .//\.  |
       |.  /  . |              		                   |.  /  . |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               DemiGods [54]              |.  /  . |
       | .//\.  |               *************              | .//\.  |
       |.  /\ . |                  	  	           |.  /  . |
       |.  /  . |                                          |.  /  . |
       | .//\.  |               Angels [53]                | .//\.  |
       |.  /  . |               ***********                |.  /  . |
       |.  /  . |             	   	                   |.  /  . |
       | .//\.  |             		                   | .//\.  |
       | .//\.  |                                          | .//\.  |
       |.  /  . |               Avatars [52]               |.  /  . |
       | .//\.  |               ************               | .//\.  |
       |.  /  . |                 	                   |.  /  . |
       |.  /  . |                  	                   |.  /  . |
        \ //\. /                                            \ //\. /
         \ /. /                                              \ /. /
          \ //                                                \ //
           \/                                                  \/
-By Liralen

<<20>>
```

</details>

### Step 687: `Helpmort: credits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Helpmort

Same on both (15 lines).

<details><summary>output</summary>

```text
                    Original game idea, concept, and design:

          Katja Nyboe               [Superwoman] (katz@freja.diku.dk)
          Tom Madsen              [Stormbringer] (noop@freja.diku.dk)
          Hans Henrik Staerfeldt           [God] (bombman@freja.diku.dk)
          Michael Seifert                 [Papi] (seifert@freja.diku.dk)
          Sebastian Hammer               [Quinn] (quinn@freja.diku.dk)


Developed at: DIKU -- The Department of Computer Science
                      at the University of Copenhagen.



<<20>>
```

</details>

### Step 688: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 759, port 759.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 689: `final drain`

Passes: stock 60, port 60 (ran 60).
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| 669.1 | Harnessimp: help doat | changed | No help on that word. | DOAT / Syntax: doat <location> <command> /  / At executes t… | DIVERGENCE, held for an owner ruling | owner | A help only the port has (level 54, helps.json entry 249). It documents a "doat" command that does not exist: the port registers the stock command as "at" (do_doat.py, interp.c 80), and stock has no DOAT help. No Global Constraints ruling covers it. If it is ruled a divergence, the fix is to delete the entry; if the owner keeps it, an Allow quoting that ruling. |
| 670.1 | Harnessimp: help owhere | changed | No help on that word. | OWHERE / Syntax: owhere <key word> /  / owhere command will… | DIVERGENCE, held for an owner ruling | owner | A help only the port has (level 57, helps.json entry 250) for stock's own `owhere` command (interp.c 331); stock ships no OWHERE help. No ruling covers it. Delete it, or keep it with an Allow quoting a new ruling. |

### Allowed in this run

- 668.1 (DEBUG) and 671.1 (SSET): the helps of two kept port tools, PORT-DESIGN under "The immortal tools `apickle`, `debug`, `freset`, ... `sset` ..." (tools/difftest/allowlist.py).

### Fixed before this run (Task 12)

The first run (port 048a42e) had 18 hunks that are gone now:

| Hunk then | Step | Stock | Port | Class | Fix |
|---|---|---|---|---|---|
| 1.1, 4.1, 4.2, 8.1 | logins | [Hit Return to continue] | it Return to continue] | DIVERGENCE | The colour pass read "[H" in the MOTD and IMOTD helps (rom.are 259-275) as cursor home. Stock has no colour codes. Commit 9074168: settings.COLOR_CODES (off by default) makes the pass read only the port's "[[" and "]]" escapes; the four stock helps with brackets store them escaped, so they print as written with colour codes on too. Test tests/gameplay/test_diff_help_keywords.py. |
| 12.1, 420.1, 680.1, 687.1 | help DIKU, credits | Hans Henrik Staerfeldt           [God] (...) | ...           od] (...) | DIVERGENCE | "[G" in the DIKU help (help.are) read as bold green. Same fix. |
| 265.1, 266.1, 570.1, 675.1, 676.1, 682.1 | help MOTD, help IMOTD, motd, imotd | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Same fix. |
| 668.1, 671.1 | help debug, help sset | No help on that word. | the DEBUG / SSET help | PORT-DESIGN | Allowed (above). |
| 669.1, 670.1 | help doat, help owhere | No help on that word. | the DOAT / OWHERE help | held | Owner ruling asked (rows above). |

